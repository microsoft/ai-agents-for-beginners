[Se undervisningsvideoen: Sikring af AI-agenter med kryptografiske kvitteringer](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Undervisningsvideo og miniaturebillede tilføjes af Microsofts indholdsteam efter sammenfletning i overensstemmelse med mønsteret for lektion 14 / 15.)_

# Sikring af AI-agenter med kryptografiske kvitteringer

## Introduktion

Denne lektion gennemgår:

- Hvorfor revisionsspor for AI-agenter er vigtige for overholdelse, fejlfinding og tillid.
- Hvad en kryptografisk kvittering er, og hvordan den adskiller sig fra en usigneret loglinje.
- Hvordan man producerer en signeret kvittering for en agents værktøjskald i almindelig Python.
- Hvordan man verificerer en kvittering offline og opdager manipulation.
- Hvordan man kæder kvitteringer sammen, så fjernelse eller omarrangering af én bryder kæden.
- Hvad kvitteringer beviser, og hvad de udtrykkeligt ikke beviser.

## Læringsmål

Når du har gennemført denne lektion, ved du, hvordan du:

- Identificerer fejltilstande, der gør kryptografisk proveniens for agenthandlinger nødvendig.
- Producerer en Ed25519-signeret kvittering over en kanonisk JSON-nyttedata.
- Verificerer en kvittering uafhængigt ved kun at bruge underskriverens offentlige nøgle.
- Opdager manipulation ved at køre verifikation igen på en ændret kvittering.
- Opbygger en hashkædet sekvens af kvitteringer og forklarer, hvorfor kæden er vigtig.
- Genkender grænsen mellem det, kvitteringer beviser (tilskrivning, integritet, rækkefølge), og det, de ikke beviser (handlingens korrekthed, politikkens holdbarhed).

## Problemet: Din agents revisionsspor

Forestil dig, at du har implementeret en AI-agent for Contoso Travel. Agenten læser kundehenvendelser, kalder et fly-API for at finde muligheder og bestiller pladser på kundens vegne. I sidste kvartal behandlede agenten 50.000 bookinger.

I dag kommer en revisor på besøg. De stiller et enkelt spørgsmål: "Vis mig, hvad din agent gjorde."

Du udleverer dine logfiler. Revisoren ser på dem og stiller det sværere spørgsmål: "Hvordan ved jeg, at disse logfiler ikke er blevet redigeret?"

Dette er problemet med revisionsspor. De fleste agentimplementeringer i dag baserer sig på:

- **Applikationslogfiler**: skrevet af agenten selv og kan redigeres af alle med adgang til filsystemet.
- **Cloud-logningstjenester**: manipulationssikre på platformniveau, men kun hvis revisoren stoler på platformens operatør.
- **Databasetransaktionslogfiler**: velegnede til databaseændringer, men ikke til vilkårlige værktøjskald.

Ingen af disse kan besvare revisorens spørgsmål uden at kræve, at revisoren stoler på nogen (dig, din cloududbyder, din databaseleverandør). Til intern brug er den tillid ofte acceptabel. For regulerede arbejdsbelastninger (finans, sundhedsvæsen, alt, der er underlagt EU's AI-forordning) er den ikke.

Kryptografiske kvitteringer indsnævrer dette problem ved at gøre en signeret erklæring
uafhængigt verificerbar. Revisoren har stadig brug for en grund uden for selve erklæringen til at stole på signeringsnøglen og
den komponent, der producerede erklæringen. En indlejret nøgle beviser intern konsistens,
ikke udstederens identitet eller hvor håndhævelsen sker.

## Hvad er en kryptografisk kvittering?

En kvittering er et JSON-objekt, der registrerer, hvad en agent gjorde, signeret med en digital signatur.

```mermaid
flowchart LR
    A[Agent invokes a tool] --> B[Build receipt payload]
    B --> C[Canonicalize JSON RFC 8785]
    C --> E[Ed25519 sign canonical bytes]
    E --> F[Receipt with signature]
    F --> G[Auditor verifies offline]
    G --> H{Signature valid?}
    H -- yes --> I[Signed statement is intact]
    H -- no --> J[Receipt rejected]
```

En minimal kvittering ser sådan ud:

```json
{
  "type": "agent.tool_call.v1",
  "agent_id": "contoso-travel-bot",
  "tool_name": "lookup_flights",
  "tool_args_hash": "sha256:a3f9c1...",
  "result_hash": "sha256:7b2e1d...",
  "policy_id": "contoso-travel-policy-v3",
  "timestamp": "2026-04-25T14:30:00Z",
  "sequence": 47,
  "previous_receipt_hash": "sha256:9d4e6a...",
  "signature": {
    "alg": "EdDSA",
    "sig": "c5af83...",
    "public_key": "8f3b2c..."
  }
}
```

Tre egenskaber udfører arbejdet:

1. **Signaturen**. Kvitteringen signeres af agentens gateway med en privat Ed25519-nøgle. Alle med den tilsvarende offentlige nøgle kan verificere signaturen offline. En part, der baserer sig på kvitteringen, skal fastlåse denne nøgle eller slå den op i et betroet register uden for kvitteringen. Manipulation af et hvilket som helst signeret felt gør signaturen ugyldig.

2. **Kanonisk kodning**. Før signering serialiseres kvitteringen ved hjælp af JSON Canonicalization Scheme (JCS, RFC 8785). Det sikrer, at to implementeringer, der producerer den samme logiske kvittering, giver byte-identisk output. Uden kanonisering ville forskellige JSON-serialisatorer producere forskellige signaturer for det samme indhold.

3. **Hashkædning**. Feltet `previous_receipt_hash` forbinder hver kvittering med den foregående. Fjernelse eller omarrangering af en kvittering bryder den fremlagte sekvens. Det kræver også et fastlåst aktuelt kædehoved, et uafhængigt bevidnet kontrolpunkt eller en autentificeret forpligtelse til en lukket population at opdage afkortning eller en omskrivning foretaget af underskriveren.

Tilsammen giver disse egenskaber tre garantier:

- **Tilskrivning til en nøgle**: denne nøgle signerede dette indhold. Organisatorisk eller menneskelig identitet kræver en betroet nøglebinding.
- **Integritet**: indholdet er ikke blevet ændret siden signeringen.
- **Rækkefølge i den verificerede sekvens**: denne kvittering linker til den foregående.

## Produktion af en kvittering i Python

Du behøver ikke et særligt bibliotek for at producere en kvittering. De kryptografiske primitiver er bredt tilgængelige, og logikken fylder kun et par dusin linjer Python.

De praktiske øvelser i `code_samples/18-signed-receipts.ipynb` gennemgår hele forløbet. Den kildestyrede `code_samples/18-signed-receipts.execution-receipt.json` registrerer den nøjagtige notebook-hash, Python-miljøet, celleantallet og kontrollerne fra den seneste rene kørsel uden at ændre lektionens gemte output. Her er en opsummeret version:

```python
import json
import hashlib
import base64
from nacl import signing
from jcs import canonicalize  # RFC 8785 canonical JSON

def b64url_nopad(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).decode("ascii").rstrip("=")

def sha256_canonical(obj) -> str:
    """SHA-256 of a Python object's JCS-canonical JSON form."""
    return f"sha256:{hashlib.sha256(canonicalize(obj)).hexdigest()}"

# Generate or load a signing key (in production, store in a key vault)
signing_key = signing.SigningKey.generate()
verify_key = signing_key.verify_key
TRUSTED_PUBLIC_KEYS = {b64url_nopad(bytes(verify_key))}  # pinned out of band by the verifier

# Build the receipt payload (no signature yet)
tool_args = {"origin": "SYD", "destination": "LAX"}
tool_result = [{"flight": "QF11", "price": 1850, "stops": 0}]

payload = {
    "type": "agent.tool_call.v1",
    "agent_id": "contoso-travel-bot",
    "tool_name": "lookup_flights",
    "tool_args_hash": sha256_canonical(tool_args),
    "result_hash": sha256_canonical(tool_result),
    "policy_id": "contoso-travel-policy-v3",
    "timestamp": "2026-04-25T14:30:00Z",
    "sequence": 0,
    "previous_receipt_hash": None,
}

# Canonicalize and sign the JCS bytes directly. PureEdDSA hashes internally.
canonical_bytes = canonicalize(payload)
signature_bytes = signing_key.sign(canonical_bytes).signature

# Attach a structured signature object.
receipt = {
    **payload,
    "signature": {
        "alg": "EdDSA",
        "sig": b64url_nopad(signature_bytes),
        "public_key": b64url_nopad(bytes(verify_key)),
    },
}
```

Det er hele signeringsforløbet. Øvelserne i notebooken gennemgår hvert trin.

## Verificering af en kvittering og opdagelse af manipulation

Verifikation er den omvendte operation:

```python
import base64
import hashlib
from nacl import signing
from nacl.exceptions import CryptoError
from jcs import canonicalize

def b64url_decode(s: str) -> bytes:
    # Strict: Python's decoder skips characters outside the alphabet and also
    # accepts padding, the standard +/ alphabet and non-zero spare bits.
    # Re-encoding and comparing accepts only the one unpadded base64url form.
    padding = "=" * ((4 - len(s) % 4) % 4)
    data = base64.urlsafe_b64decode(s + padding)
    if base64.urlsafe_b64encode(data).decode("ascii").rstrip("=") != s:
        raise ValueError("not canonical unpadded base64url")
    return data

def verify_receipt(receipt: dict, trusted_public_key: str) -> bool:
    # trusted_public_key is the issuer's key, obtained from somewhere other
    # than this receipt. Never use receipt["signature"]["public_key"] here:
    # see "What Receipts Prove (and What They Do Not)" below.
    # Fails closed: anything malformed returns False instead of raising.
    if not isinstance(receipt, dict) or not isinstance(trusted_public_key, str):
        return False
    sig_obj = receipt.get("signature")
    if not isinstance(sig_obj, dict) or sig_obj.get("alg") != "EdDSA":
        return False
    sig_b64 = sig_obj.get("sig")
    if not isinstance(sig_b64, str):
        return False

    try:
        # Reconstruct the payload that was actually signed (everything except signature).
        payload = {k: v for k, v in receipt.items() if k != "signature"}
        canonical_bytes = canonicalize(payload)
        verify_key = signing.VerifyKey(b64url_decode(trusted_public_key))
        verify_key.verify(canonical_bytes, b64url_decode(sig_b64))
        return True
    except (CryptoError, TypeError, ValueError, KeyError, OverflowError):
        return False
    except Exception:
        # An undecodable key or signature, or a payload that cannot be
        # canonicalized: fail closed rather than raise.
        return False
```

Denne funktion tager en kvittering og udstederens offentlige nøgle og returnerer `True`, hvis signaturen er gyldig, og `False` ellers, også hvis inputtet er forkert formateret. Intet netværkskald og ingen verifikationstjeneste: Når du først har udstederens nøgle, foregår verifikationen helt lokalt og offline. Det, den stadig kræver, er den pågældende nøgle, som skal hentes et andet sted fra end selve kvitteringen.

Notebooken demonstrerer opdagelse af manipulation ved at gennemgå:

1. Produktion af en gyldig kvittering og bekræftelse af, at den kan verificeres.
2. Ændring af én byte i feltet `tool_args_hash`.
3. Kørsel af verifikationen igen og konstatering af, at den fejler.
4. Ny manipulation, men denne gang med ny signering med en nøgle, som angriberen har genereret, og indlejring af denne nøgle i kvitteringen.

Trin 4 er det, der er værd at dvæle ved. Den kvittering er internt konsistent: dens signatur er ægte for dens indhold og for den nøgle, den indeholder, så den kan verificeres mod nøglen i den. Den fejler kun, når den kontrolleres mod udstederens rigtige nøgle. Trin 2 og 3 fanger en angriber, der ikke tog sig besværet med at signere igen; trin 4 fanger den, der gjorde.

Dette er den praktiske demonstration af, at kvitteringer gør manipulation synlig: enhver ændring af et signeret felt bryder signaturen, forudsat at du verificerer mod en nøgle, som angriberen ikke har leveret. Selve objektet `signature` ligger uden for de signerede byte, og derfor skal den nøgle, du verificerer mod, komme et andet sted fra end kvitteringen.

## Kædning af kvitteringer for agenter med flere trin

En enkelt signeret kvittering beskytter én handling. En kæde af kvitteringer beskytter en sekvens.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Hver kvittering registrerer hashværdien af den foregående kvittering. For at fjerne kvittering 2 uden at det opdages skulle en angriber enten:

- Ændre feltet `previous_receipt_hash` i kvittering 3 (hvilket bryder signaturen på kvittering 3), ELLER
- Forfalske en ny signatur på en ændret kvittering 3 (hvilket kræver agentens private nøgle).

Hvis den private nøgle ligger i et hardwarebaseret nøgleskab, og verificerende parter kontrollerer hver kvittering mod udstederens offentlige nøgle, som er indhentet uafhængigt (et offentliggjort JWK-sæt eller en fastlåst konfigurationsværdi), er ingen af angrebene mulige uden at blive opdaget. Det er ikke nok at offentliggøre nøglen i hver kvittering: en angriber kan signere igen med sin egen nøgle og indlejre den i stedet, hvilket er fixture `04_resigned_receipt.json`.

Notebooken gennemgår:

1. Opbygning af en kæde med tre kvitteringer.
2. Verificering af, at `previous_receipt_hash` for hver kvittering svarer til den faktiske hashværdi af den foregående kvittering.
3. Manipulation af en kvittering midt i kæden og konstatering af, at kæden brydes netop dér.

Sådan producerer du et revisionsspor, som en ekstern revisor kan verificere under sine
egne fastlåste udstedernøgler og kædekontrolpunkter, uden at stole på dit ændringsbare loglager.

## Hvad kvitteringer beviser (og hvad de ikke beviser)

Dette er den vigtigste del af denne lektion. Kvitteringer er effektive, men deres anvendelsesområde er begrænset.

**Kvitteringer beviser tre ting:**

1. **Tilskrivning**: en bestemt nøgle signerede en bestemt nyttedata.
2. **Integritet**: nyttedataene er ikke blevet ændret siden signeringen.
3. **Rækkefølge i en fremlagt, verificeret sekvens**: denne kvittering linker til den foregående.

**Kvitteringer beviser IKKE:**

1. **Korrekthed**: at agentens handling var den rigtige handling. En kvittering kan signeres for et forkert svar lige så nemt som for et rigtigt svar.
2. **Overholdelse af politikker**: at politikken, der henvises til i `policy_id`, faktisk blev evalueret, eller at den ville have tilladt denne handling, hvis den var blevet kontrolleret. Kvitteringen registrerer, hvad der blev hævdet, ikke hvad der blev håndhævet.
3. **Identitet ud over nøglen**: kvitteringen siger "denne nøgle signerede dette indhold." Den siger ikke "dette menneske godkendte dette." At forbinde en nøgle med en person eller organisation kræver separat identitetsinfrastruktur (en mappe, et offentligt nøgleregister osv.).
4. **Inputtenes sandfærdighed**: hvis agenten modtager en manipuleret prompt og handler på den, registrerer kvitteringen handlingen korrekt. Kvitteringer kommer efter inputvalidering og er ikke en erstatning for den.
5. **Udførelse eller effekt i den virkelige verden**: En kvittering efter et kald registrerer, hvad dens udsteder hævder, der skete. Bevis for, at anmodningen blev accepteret, eller afstemning af en ekstern effekt kræver dokumentation fra den faktiske udfører eller udbydergrænse.
6. **Fuldstændighed**: en manglende kvittering kan betyde, at den blev blokeret, udeladt, mistet eller ikke instrumenteret. Fravær bliver kun til bevis inden for en autentificeret, lukket population.
7. **Pålidelig tid**: et signeret tidsstempel beviser, at underskriveren medtog denne værdi, ikke at værdien var korrekt. Pålidelig tid kræver en separat tidsautoritet eller et bevidnet kontrolpunkt.

**Nøglen i kvitteringen er ikke den nøgle, du verificerer med.** Dette følger af punkt 3, og det er det ene sted, hvor forskellen skal ændre din kode og ikke kun din forståelse. `public_key` i eksemplet ovenfor er der, så eksemplet er selvstændigt. En verificerende part må aldrig stole på den. Alle kan tage en kvittering, ændre den, signere den med en nøgle, de selv har genereret, og indlejre den nøgle; resultatet verificeres perfekt mod sig selv. Det er fixture `04_resigned_receipt.json` i `sample_receipts/`, og det er derfor, `verify_receipt` ovenfor tager nøglen som et argument i stedet for at læse den fra kvitteringen. Hent udstederens nøgle uafhængigt fra JWK-sættet i produktionskontrollisten nedenfor eller fra et andet anker, du har fastlåst på forhånd, og verificer mod den. En signatur, der kontrolleres med en nøgle, som kom i samme konvolut, beviser kun, at konvolutten er internt konsistent.

Denne grænse er vigtig af to årsager:

- Den fortæller dig, hvad kvitteringer er nyttige til: at gøre agentadfærd revisionsbar og manipulationssynlig, også på tværs af organisatoriske grænser.
- Den fortæller dig, hvilke yderligere lag du stadig har brug for: inputvalidering (lektion 6), håndhævelse af politikker (gennemgås kort nedenfor) og identitetsinfrastruktur (uden for denne lektions omfang).

En almindelig fejl er at antage, at "vi har kvitteringer" betyder "vi er underlagt styring." Det er ikke tilfældet. Kvitteringer er et fundament. Styring er det system, du bygger ovenpå.

## Binding af en godkenders signatur til den præcise handling

Punkt 3 ovenfor fortjener sit eget afsnit: en handlingskvittering siger "denne nøgle signerede dette indhold", aldrig "et menneske godkendte dette." Ved handlinger med høj risiko (tilbagebetalinger, sletninger, bankoverførsler) kan en separat godkendersignatur binde den præcise handling. Det er fortsat separate ansvarsområder at forbinde denne nøgle med et menneske og kontrollere, at et menneske var til stede.

Den tilhørende notebook `code_samples/human-authorization-receipts.ipynb` tilføjer en anden kvitteringstype, `human.approval.v1`, med samme konvolutstruktur som lektionens kvitteringer (en typet nyttedata signeret med Ed25519 over dens kanoniske JCS-byte, hvor objektet `signature` ligger uden for de signerede byte). En godkendernøgle signerer **hele den kanoniske handling og dens digest**; en agentnøgle signerer en påstand, der indeholder **den samme handlingsdigest** og en `parent_approval_ref`, `receipt_hash` for godkendelsen, efter samme konvention som `previous_receipt_hash` i kæden, du byggede ovenfor. Én `verify_chain` gennemgår begge artefakter ved hjælp af **separate fastlåste nøglerregistre** (godkendernøgler kontra agentnøgler), så kodeforløbet deles, men autoriteterne aldrig gør.

Den egenskab, dette giver, formuleret præcist: *den fastlåste godkendernøgle signerede denne præcise
handling, og agentnøglen signerede senere en erklæring med den samme handlingsdigest.*
Det er nyttig dokumentation, men det er ikke i sig selv bevis for, at handlingen blev udført. For at
kontrollere udførelsen skal den præcise godkendelse også reserveres og bruges én gang ved
den faktiske udførergrænse; ukendte udfald hos udbyderen skal forblive ukendte i stedet for at blive
forsøgt igen uden videre. Notebookens afvisningsfixtures afprøver kvitteringskædelaget:

- manipulation, forvirret stedfortræder, forfalskede nøgler på begge sider og forkert formateret input;
- **forældet autoritet**: en signatur, der stadig verificeres, men alligevel afvises, fordi politikversionen er ændret, godkendernøglen er fjernet fra det fastlåste register, eller godkendelsen udløb før det angivne verifikationstidspunkt;
- **udskiftning af digest**: en gyldigt signeret handlingskvittering, der henviser til en *ægte* godkendelse, som binder en *anden* kanonisk handling.

Hver fejl afvises med en særskilt årsag, så en revisor, der læser en afvisning, kan se, om autoriteten blev forældet, eller om den påståede handling blev ændret. Verifikationen er skrivebeskyttet og kan gentages: den forbruger ikke godkendelsen eller kalder en udbyder. En separat udfører har brug for varig, atomisk replay-beskyttelse og eksplicitte udfald for succes, fejl og ubestemt status. Kvitteringen for menneskelig godkendelse er en undervisningsmæssig sammensætning defineret i denne lektion, ikke en kvitteringstype defineret af `draft-farley-acta-signed-receipts`.

## Produktionsreferencer

Python-koden i denne lektion er med vilje minimal, så du kan læse hver linje og forstå præcis, hvad der sker. I produktion har du to muligheder:

1. **Byg direkte oven på de kryptografiske primitiver.** De 50 linjer, du så ovenfor, er tilstrækkelige til mange anvendelser. PyNaCl (Ed25519) og pakken `jcs` (kanonisk JSON) er velvedligeholdte og reviderede biblioteker.

2. **Brug et produktionsbibliotek til kvitteringer.** Flere open source-projekter implementerer det samme mønster med yderligere funktioner (nøglerotation, batchverifikation, distribution af JWK Set, integration med policy-motorer):
   - Signeringspipelinen bruger JCS- og signaturomfangskonventionerne i et uafhængigt IETF Internet-Draft ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), revision 02). Denne lektions flade, pædagogiske kvittering adskiller sig fra kladdenens `{payload, signature}`-kuvert og præsenteres ikke som en standardkonform implementering. Kladden offentliggør en fælles konformitetstestpakke ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) for implementeringer, der sigter mod dens wire-format.
   - Microsoft Agent Governance Toolkit sammensætter kvitteringer med Cedar-baserede policybeslutninger; se Tutorial 33 i det repository for et eksempel fra start til slut.
   - Pakkerne `protect-mcp` (npm) og `@veritasacta/verify` (npm) leverer en Node-baseret implementering af kvitteringssignering og offlineverifikation, der er beregnet til at pakke enhver MCP-server ind med et manipulationssikkert revisionsspor, herunder et afventende co-sign-flow, hvor en sat handling udsender en godkendelseskvittering, der er knyttet til handlingsdigesten (understøttet af WebAuthn i desktop-flowet), det samme mønster for godkendelseskvitteringer som i notesbogen om menneskelig autorisation ovenfor.
   - Python-SDK'et **[nobulex](https://github.com/arian-gogani/nobulex)** (`pip install nobulex`) leverer det samme Ed25519 + JCS-signaturmønster i Python med LangChain- og CrewAI-integrationer, herunder offentliggjorte krydsvalideringstestvektorer og en overensstemmelseskortlægning bidraget via [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** leverer et supplerende håndhævelseslag for præcise handlinger: offlineverificerbare godkendelseskvitteringer, fastlåst WebAuthn- eller kvorumsautoritet, engangsforbrug ved eksekveringsgrænsen og en eksplicit vej til et uafklaret udfald. Dets framework-adaptere behandler en kvittering som nødvendig dokumentation snarere end som bevis for, at en ekstern effekt indtraf.

Valget mellem at bygge sin egen og at bruge et bibliotek svarer til valget mellem at skrive sit eget JWT-bibliotek og at bruge et testet: begge dele er fornuftige; biblioteket sparer tid og reducerer revisionsomfanget; tilgangen fra bunden tvinger dig til at forstå hvert primitiv. Denne lektion lærer dig fremgangsmåden fra bunden, så du får grundlaget for begge valg.

## Vidensquiz

Test din forståelse, før du går videre til øvelsen.

**1. En kvittering er signeret med agentens private Ed25519-nøgle. Revisoren har kun den offentlige nøgle. Kan revisoren verificere kvitteringen offline?**

<details>
<summary>Svar</summary>

Ja, kryptografisk verifikation kræver kun den offentlige nøgle og de signerede bytes. Revisoren
skal stadig indhente og fastlåse den accepterede offentlige nøgle uafhængigt af kvitteringen.
Der kræves ingen netværkskald, når denne tillidskonfiguration er etableret.
</details>

**2. En angriber ændrer feltet `policy_id` i en kvittering for at hævde, at den var underlagt en mere lempelig policy. Signaturen blev beregnet over den oprindelige payload. Hvad sker der under verifikationen?**

<details>
<summary>Svar</summary>

Verifikationen mislykkes. Signaturen blev beregnet over de kanoniske bytes for den oprindelige payload; enhver ændring af et payloadfelt ændrer disse bytes, hvilket gør signaturen ugyldig. Angriberen skulle bruge den private nøgle til at fremstille en ny gyldig signatur, men den har vedkommende ikke.
</details>

**3. Hvorfor indeholder kvitteringen et `tool_args_hash` og et `result_hash` i stedet for de rå argumenter og resultatet?**

<details>
<summary>Svar</summary>

To grunde. For det første kan det være nødvendigt at arkivere eller overføre kvitteringen i miljøer, hvor det er et problem, hvis det rå indhold (personoplysninger, forretningsdata) lækkes. Hashing holder kvitteringen lille og indholdet privat; revisoren kontrollerer, at hashen stemmer overens med en separat lagret kopi af det faktiske indhold. For det andet har hasher en fast størrelse; en kvittering med hasher har en begrænset størrelse, uanset hvor store input og output var.
</details>

**4. Feltet `previous_receipt_hash` knytter hver kvittering til dens forgænger. Hvis en angriber lydløst sletter en kvittering midt i en kæde, hvad bliver så ugyldigt?**

<details>
<summary>Svar</summary>

Alle kvitteringer, der kom efter den slettede. Deres `previous_receipt_hash`-felter stemmer ikke længere overens med den faktiske kæde (fordi den kvittering, de henviste til, ikke længere findes, eller kæden nu peger på en anden forgænger). For at skjule sletningen skulle angriberen signere alle efterfølgende kvitteringer igen, hvilket kræver udstederens private nøgle. En gensignering med en hvilken som helst anden nøgle mislykkes, når den kontrolleres mod udstederens nøgle.
</details>

**5. En kvittering verificeres uden problemer. Beviser det, at agentens handling var korrekt, forsvarlig eller i overensstemmelse med policy?**

<details>
<summary>Svar</summary>

Nej. Med en fastlåst nøgle og kædekontekst beviser en gyldig kvittering signaturtilskrivning,
indholdsintegritet og en forbindelse til den fremlagte forgænger. Den beviser IKKE, at
handlingen var korrekt eller blev udført, at policyen blev evalueret, at tidsstemplet er
betroet, eller at postsættet er fuldstændigt. Dette er den vigtigste afgrænsning i lektionen.
</details>

## Øvelse

Åbn `code_samples/18-signed-receipts.ipynb` og gennemfør alle fire afsnit:

1. **Afsnit 1**: Signer din første kvittering, og verificer den.
2. **Afsnit 2**: Manipulér med kvitteringen, og se, at verifikationen mislykkes.
3. **Afsnit 3**: Byg en kæde med tre kvitteringer, og verificer kædens integritet.
4. **Afsnit 4**: Anvend mønsteret på en agent, der er bygget med Microsoft Agent Framework: pak et værktøjskald ind i kvitteringssignering, og verificer derefter kvitteringen uafhængigt.

**Ekstra udfordring 1:** Udvid kvitteringsskemaet med et ekstra felt efter eget valg (for eksempel et anmodnings-id til sporing), opdater den kanoniske signeringslogik til at inkludere det, og bekræft, at kvitteringen stadig kan rundtrippes gennem verifikationen. Ændr derefter feltet efter signering, og bekræft, at verifikationen mislykkes. Det tvinger dig til at forstå, hvordan hver byte i den kanoniske kodning bidrager til signaturen.

**Ekstra udfordring 2:** Beregn SHA-256-hashen af to af dine kvitteringer sammen (sammenkæd deres kanoniske bytes i en deterministisk rækkefølge), og indlejr den resulterende digest som et nyt felt i en tredje kvittering, før du signerer den. Verificer, at alle tre kvitteringer stadig kan rundtrippes. Du har netop bygget et inklusionsbevis i ét trin: Alle, der har den tredje kvittering, kan bevise, at de første to eksisterede, da den blev signeret, uden at afsløre deres indhold. Dette er det mønster, som kvitteringer med selektiv videregivelse bruger i stor skala (Merkle-commitments, RFC 6962).

## Konklusion

Kryptografiske kvitteringer giver AI-agenter et revisionsspor, der er:

- **Uafhængigt verificerbart med fastlåst tillid**: En part med accepterede offentlige nøgler og signerede bytes kan verificere uden afhængighed af en tjeneste.
- **Manipulationssikkert**: Enhver ændring ugyldiggør signaturen.
- **Portabelt**: En kvittering er en lille JSON-fil; den kan arkiveres, overføres og verificeres hvor som helst.
- **I overensstemmelse med standarder**: Bygget på Ed25519 (RFC 8032), JCS (RFC 8785) og SHA-256, som alle er udbredte primitiver.

De er ikke en erstatning for inputvalidering, policyhåndhævelse, adgangskontrol ved eksekvering,
dokumentation for udfald, kontroller af fuldstændighed eller identitetsinfrastruktur. De er et fundament
for disse lag. I regulerede workflows eller workflows på tværs af flere organisationer gør kvitteringer specifikke
udstederudsagn uafhængigt kontrollerbare under revisorens egen tillidskonfiguration.

Den vigtigste pointe: Kvitteringer beviser, at en bestemt nøgle signerede et bestemt
indhold. Et medfølgende tidsstempel er en påstand fra underskriveren, medmindre det er tidsattesteret separat. En
kvittering beviser ikke, at dens indhold var sandt, at en handling blev udført, eller at
postsættet er fuldstændigt. Hold disse skel klart for øje.

## Tjekliste til produktion

Når du er klar til at gå fra denne lektion til at udrulle kvitteringssignerede agenter i et virkeligt miljø:

- [ ] **Flyt signeringsnøglen væk fra udviklerens bærbare computer.** Brug Azure Key Vault, AWS KMS eller et hardware-sikkerhedsmodul. Den private nøgle, der signerer dine kvitteringer, må aldrig ligge i kildekontrol eller i klartekst på applikationsmaskiner.
- [ ] **Etablér tillid til verifikatorens nøgler.** Offentliggør nøgler via et JWK Set eller et register, og få derefter de parter, der baserer sig på dem, til at fastlåse den accepterede udstederidentitet, nøglesættet og rotationspolitikken uden for de enkelte kvitteringer. En nøgle indlejret direkte i kvitteringen er ikke i sig selv et tillidsanker.
- [ ] **Forankr kæden eksternt.** Skriv med jævne mellemrum den seneste hash for kædehovedet til en transparenslog (Sigstore Rekor, en RFC 3161-tidsstemplingsmyndighed eller et andet internt system), så en ekstern part kan bekræfte, "at denne kæde eksisterede på dette tidspunkt."
- [ ] **Gem kvitteringer uforanderligt.** Append-only-bloblagring (Azure Storage med uforanderlighedspolitikker, AWS S3 Object Lock) forhindrer en insider i at omskrive historikken på lagringslaget.
- [ ] **Fastlæg opbevaringsperioden.** Mange complianceordninger kræver opbevaring i flere år. Planlæg efter væksten i antallet af kvitteringer (hver kvittering er ~500 bytes; en agent, der foretager 10K kald om dagen, producerer ~1.8 GB om året).
- [ ] **Dokumentér, hvad kvitteringer ikke dækker.** Kvitteringer beviser tilskrivning, integritet og rækkefølge. Din runbook bør udtrykkeligt angive, hvilke yderligere kontroller (inputvalidering, policyhåndhævelse, hastighedsbegrænsning, identitetsinfrastruktur) der indgår sammen med kvitteringer i din governance-model.

### Har du flere spørgsmål om sikring af AI-agenter?

Deltag i [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord) for at møde andre, der lærer, deltage i åbne spørgetimer og få svar på dine spørgsmål om AI-agenter.

## Ud over denne lektion

Denne lektion dækker signering af enkeltkvitteringer og hashkædede sekvenser. De samme primitiver kan sammensættes til flere mere avancerede mønstre, som du kan støde på, efterhånden som din governance-model modnes:

- **Selektiv videregivelse.** Når en kvitterings felter er forpligtet til uafhængigt (Merkle-træ i RFC 6962-stil), kan du afsløre bestemte felter for bestemte revisorer og bevise, at resten er uændret, uden at eksponere dem. Nyttigt, når den samme kvittering skal opfylde både en omfattende revision (der kræver fuldstændighed) og regler om dataminimering som GDPR (der kræver, at revisoren kun ser det nødvendige).
- **Tilbagekaldelse af kvitteringer.** Hvis en signeringsnøgle kompromitteres, har du brug for en måde at markere alle kvitteringer, der er signeret med den nøgle, som ikke-betroede fra et bestemt tidspunkt og frem. Standardmønstre: kortlivede signeringsnøgler plus en offentliggjort tilbagekaldelsesliste eller en transparenslog med tilbagekaldelsesposter.
- **Bilaterale kvitteringer / kvitteringer med opdelt signatur.** Nogle implementeringer opdeler den signerede payload i halvdele før eksekvering (`authorization_*`) og efter eksekvering (`result_*`) med uafhængige signaturer; det er nyttigt, når autorisationsbeslutningen og det observerede resultat produceres af forskellige aktører eller på forskellige tidspunkter. Dette føjes oven i kvitteringsformatet, der undervises i denne lektion.
- **Sammensætning af payloads.** En kvittering forsegler de bytes, du lægger i `result_hash`. Payloads fra den virkelige verden er ofte mere omfattende end resultatet af et enkelt værktøjskald: ræsonnement før beslutningen (modelprædiktion, overvejede muligheder, dokumentation og dens fuldstændighed, risikoprofil, ansvarskæde, udfald af kontrolpunkt) kan alt sammen ligge i payloaden, forseglet af én enkelt kvittering. Det holder kvitteringsformatet minimalt, samtidig med at payloadskemaer kan udvikles fra domæne til domæne.
- **Konformitet på tværs af implementeringer.** Flere uafhængige implementeringer af det samme kvitteringsformat (Python, TypeScript, Rust, Go) krydsverificerer mod fælles testvektorer. Hvis du bygger din egen implementering, bekræfter validering mod offentliggjorte vektorer kompatibilitet på wire-niveau.
- **Overgang til postkvantekryptografi.** Ed25519 er udbredt i dag, men er ikke kvantesikker. En `alg`-etiket alene er ikke en overgang: En profil skal definere ML-DSA-nøglekodning, kanoniske signerede bytes, verifikation, policy for parter, der baserer sig på signaturen, beskyttelse mod nedgradering og overgangssemantik. Planlæg og test en overgang med dobbeltsignatur mod fælles vektorer, før du fremsætter påstande om kompatibilitet.

## Yderligere ressourcer

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">IETF Internet-Draft: signerede beslutningskvitteringer til maskine-til-maskine-adgangskontrol</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Ansvarlig AI til Microsoft Foundry</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Digital signaturalgoritme med Edwards-kurver (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: Skema til kanonisering af JSON (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: Certifikattransparens</a> (Merkle-trækonstruktion brugt af kvitteringer med selektiv videregivelse)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, Tutorial 33: Offlineverificerbare beslutningskvitteringer</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Konformitetstestvektorer på tværs af implementeringer</a> for kvitteringsformatet brugt i denne lektion (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">PyNaCl-dokumentation</a> (Ed25519 i Python)

## Forrige lektion

[Oprettelse af lokale AI-agenter](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->