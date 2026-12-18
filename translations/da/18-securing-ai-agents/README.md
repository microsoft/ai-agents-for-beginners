[Se undervisningsvideoen: Sikring af AI-agenter med kryptografiske kvitteringer](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Undervisningsvideo og miniaturebillede tilføjes af Microsofts indholdsteam efter sammenfletning, i tråd med lektion 14 / mønsteret fra 15.)_

# Sikring af AI-agenter med kryptografiske kvitteringer

## Introduktion

Denne lektion gennemgår:

- Hvorfor revisionsspor for AI-agenter er vigtige for compliance, fejlfinding og tillid.
- Hvad en kryptografisk kvittering er, og hvordan den adskiller sig fra en usigneret loglinje.
- Sådan oprettes en signeret kvittering for et værktøjskald fra en agent i almindelig Python.
- Sådan verificeres en kvittering offline, og hvordan manipulation opdages.
- Sådan kædes kvitteringer sammen, så det bryder kæden at fjerne eller omrokere en af dem.
- Hvad kvitteringer beviser, og hvad de udtrykkeligt ikke beviser.

## Læringsmål

Når du har gennemført denne lektion, ved du, hvordan du kan:

- Identificere fejltilstande, der gør kryptografisk proveniens for agenthandlinger nødvendig.
- Oprette en Ed25519-signeret kvittering over en kanonisk JSON-payload.
- Verificere en kvittering uafhængigt ved kun at bruge underskriverens offentlige nøgle.
- Opdage manipulation ved at køre verificeringen igen på en ændret kvittering.
- Opbygge en hashkædet sekvens af kvitteringer og forklare, hvorfor kæden er vigtig.
- Forstå grænsen mellem det, kvitteringer beviser (tilskrivning, integritet, rækkefølge) og det, de ikke beviser (handlingens korrekthed, politikkens forsvarlighed).

## Problemet: agentens revisionsspor

Forestil dig, at du har implementeret en AI-agent for Contoso Travel. Agenten læser kundehenvendelser, kalder et fly-API for at finde muligheder og bestiller pladser på kundens vegne. I sidste kvartal behandlede agenten 50.000 bookinger.

I dag kommer en revisor. De stiller et enkelt spørgsmål: "Vis mig, hvad din agent gjorde."

Du afleverer dine logfiler. Revisoren kigger på dem og stiller det sværere spørgsmål: "Hvordan ved jeg, at disse logfiler ikke er blevet redigeret?"

Det er problemet med revisionssporet. De fleste agentimplementeringer er i dag afhængige af:

- **Applikationslogfiler**: skrevet af agenten selv og redigerbare for alle med adgang til filsystemet.
- **Cloud-logningstjenester**: manipulationssikre på platformsniveau, men kun hvis revisoren har tillid til platformoperatøren.
- **Databasetransaktionslogfiler**: velegnede til databaseændringer, men ikke til vilkårlige værktøjskald.

Ingen af disse kan besvare revisorens spørgsmål, uden at revisoren skal have tillid til nogen (dig, din cloududbyder, din databaseleverandør). Til intern brug er en sådan tillid ofte acceptabel. For regulerede arbejdsbelastninger (finans, sundhedspleje, alt, der er underlagt EU's AI-forordning)er det ikke tilfældet.

Kryptografiske kvitteringer indsnævrer dette problem ved at gøre en signeret erklæring uafhængigt
verificerbar. Revisoren skal stadig have en grund, der ikke kommer fra selve erklæringen, til at have tillid til signeringsnøglen og
den komponent, der producerede erklæringen. En indlejret nøgle beviser intern konsistens,
ikke udstederens identitet eller placeringen af håndhævelsen.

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

Tre egenskaber gør arbejdet:

1. **Signaturen**. Kvitteringen signeres af agentens gateway med en privat Ed25519-nøgle. Alle med den tilsvarende offentlige nøgle kan verificere signaturen offline. En part, der stoler på signaturen, skal fastlåse den nøgle eller hente den fra et betroet register uden for kvitteringen. Manipulation af et hvilket som helst signeret felt gør signaturen ugyldig.

2. **Kanonisk kodning**. Før signering serialiseres kvitteringen ved hjælp af JSON Canonicalization Scheme (JCS, RFC 8785). Dette sikrer, at to implementeringer, der producerer den samme logiske kvittering, også producerer identisk output på byte-niveau. Uden kanonisering ville forskellige JSON-serialisatorer producere forskellige signaturer for det samme indhold.

3. **Hashkædning**. Feltet `previous_receipt_hash` kæder hver kvittering sammen med den foregående. Hvis en kvittering fjernes eller omrokeres, brydes den fremlagte sekvens. Det kræver dog en fastlåst aktuel kædehovedværdi, et uafhængigt bevidnet kontrolpunkt eller en autentificeret forpligtelse til en lukket population at opdage afkortning eller en omskrivning, som underskriveren selv har foretaget.

Tilsammen giver disse egenskaber tre garantier:

- **Tilknytning til en nøgle**: denne nøgle signerede dette indhold. Organisatorisk eller menneskelig identitet kræver en betroet binding til nøglen.
- **Integritet**: indholdet er ikke blevet ændret siden signeringen.
- **Rækkefølge i den verificerede sekvens**: denne kvittering kæder sig sammen med den foregående.

## Oprettelse af en kvittering i Python

Du behøver ikke et særligt bibliotek for at oprette en kvittering. De kryptografiske primitiver er bredt tilgængelige, og logikken fylder blot nogle få dusin linjer Python.

De praktiske øvelser i `code_samples/18-signed-receipts.ipynb` gennemgår hele forløbet. Den versionsstyrede `code_samples/18-signed-receipts.execution-receipt.json` registrerer den præcise notebook-hash, Python-miljøet, antallet af celler og kontrollerne fra den seneste fejlfri kørsel uden at ændre lektionens gemte output. Kort fortalt:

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

Verificering er den omvendte operation:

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

Denne funktion tager en kvittering og udstederens offentlige nøgle og returnerer `True` hvis signaturen er gyldig og `False` ellers, også når inputtet er fejlformet. Der kræves hverken netværkskald eller verificeringstjeneste: Når du først har udstederens nøgle, foregår verificeringen helt lokalt og offline. Det kræver dog stadig, at du har nøglen fra et andet sted end selve kvitteringen.

Notebooken viser, hvordan manipulation opdages, ved at gennemgå:

1. Oprettelse af en gyldig kvittering og bekræftelse af, at den verificeres.
2. Ændring af én byte i `tool_args_hash` feltet.
3. Ny kørsel af verificeringen, hvor den fejler.
4. Ny manipulation, men denne gang med en ny signering ved hjælp af en nøgle, som angriberen har genereret og indlejret i kvitteringen.

Trin 4 er værd at dvæle ved. Kvitteringen er internt konsistent: Signaturen er ægte for dens indhold og for den nøgle, den indeholder, så den verificeres mod nøglen i kvitteringen. Den fejler kun, når den kontrolleres mod udstederens rigtige nøgle. Trin 2 og 3 fanger en angriber, der ikke ulejliger sig med at signere igen; trin 4 fanger den, der gør det.

Dette er den praktiske demonstration af, at kvitteringer afslører manipulation: Enhver ændring af et signeret felt bryder signaturen, forudsat at du verificerer mod en nøgle, som angriberen ikke har leveret. Selve `signature` objektet ligger uden for de signerede bytes, og derfor skal den nøgle, du verificerer mod, komme fra et andet sted end kvitteringen.

## Sammenkædning af kvitteringer for agenter med flere trin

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

Hver kvittering registrerer hashen af den foregående kvittering. For at fjerne kvittering 2 uden at det opdages, skulle en angriber enten:

- Ændre feltet i kvittering 3 `previous_receipt_hash` felt (hvilket bryder signaturen på kvittering 3), ELLER
- Forfalske en ny signatur på en ændret kvittering 3 (hvilket kræver agentens private nøgle).

Hvis den private nøgle opbevares i et sikkert hardwarebaseret nøglevalv, og verifikatorer kontrollerer hver kvittering mod udstederens offentlige nøgle, som er indhentet uafhængigt (et offentliggjort JWK Set eller en fastlåst konfigurationsværdi), er ingen af angrebene mulige uden at blive opdaget. Det er ikke nok at offentliggøre nøglen i hver kvittering: En angriber kan signere igen med sin egen nøgle og indlejre den i stedet, hvilket er en fixture `04_resigned_receipt.json`.

Notebooken gennemgår:

1. Opbygning af en kæde med tre kvitteringer.
2. Verificering af, at hver kvitterings `previous_receipt_hash` svarer til den faktiske hash af den foregående kvittering.
3. Manipulation af en kvittering midt i kæden og konstatering af, at kæden brydes præcis dér.

Sådan opretter du et revisionsspor, som en ekstern revisor kan verificere med sine
egne fastlåste udstedernøgler og kædekontrolpunkter uden at have tillid til dit ændringsbare loglager.

## Hvad kvitteringer beviser (og ikke beviser)

Dette er den vigtigste del af denne lektion. Kvitteringer er effektive, men deres rækkevidde er begrænset.

**Kvitteringer beviser tre ting:**

1. **Tilknytning**: en bestemt nøgle signerede en bestemt payload.
2. **Integritet**: payloaden er ikke blevet ændret siden signeringen.
3. **Rækkefølge i en fremlagt, verificeret sekvens**: denne kvittering kæder sig sammen med den foregående.

**Kvitteringer beviser IKKE:**

1. **Korrekthed**: at agentens handling var den rigtige handling. En kvittering kan signeres lige så problemfrit for et forkert svar som for et rigtigt.
2. **Overholdelse af politikker**: at politikken, der henvises til i `policy_id` faktisk blev evalueret, eller at den ville have tilladt denne handling, hvis den var blevet kontrolleret. Kvitteringen registrerer det, der blev hævdet, ikke det, der blev håndhævet.
3. **Identitet ud over nøglen**: kvitteringen siger "denne nøgle signerede dette indhold". Den siger ikke "dette menneske godkendte dette". Det kræver separat identitetsinfrastruktur at knytte en nøgle til en person eller organisation (et katalog, et offentligt nøglereregister osv.).
4. **Inputtets sandhedsværdi**: hvis agenten modtager en manipuleret prompt og handler på den, registrerer kvitteringen handlingen nøjagtigt. Kvitteringer kommer efter inputvalideringen; de erstatter den ikke.
5. **Udførelse eller virkning i den virkelige verden**: en kvittering efter et kald registrerer, hvad dens udsteder hævder, der skete. Det kræver beviser fra den faktiske udfører eller udbyderens grænseflade at bevise, at handlingen blev accepteret, eller at afstemme en ekstern virkning.
6. **Fuldstændighed**: en manglende kvittering kan betyde, at handlingen blev blokeret, udeladt, mistet eller ikke instrumenteret. Fravær bliver kun et bevis inden for en autentificeret, lukket population.
7. **Betroet tid**: et signeret tidsstempel beviser, at underskriveren angav den værdi, ikke at værdien var korrekt. Betroet tid kræver en separat tidsmyndighed eller et bevidnet kontrolpunkt.

**Nøglen i kvitteringen er ikke den nøgle, du verificerer med.** Dette følger af punkt 3, og det er det sted, hvor forskellen skal ændre din kode, ikke blot din forståelse. Feltet `public_key` i eksemplet ovenfor er med, så eksemplet kan stå alene. En verifikator må aldrig stole på det. Alle kan tage en kvittering, ændre den, signere den med en nøgle, de selv har genereret, og indlejre den nøgle; resultatet verificeres perfekt mod sig selv. Det er en fixture `04_resigned_receipt.json` i `sample_receipts/`og det er derfor, `verify_receipt` ovenfor tager nøglen som et argument i stedet for at læse den fra kvitteringen. Hent udstederens nøgle uafhængigt, fra JWK Set'et i produktionskontrollisten nedenfor eller en anden forankring, du har fastlåst på forhånd, og verificer mod den. En signatur, der kontrolleres med en nøgle fra samme indpakning, beviser kun, at indpakningen er internt konsistent.

Denne grænse er vigtig af to årsager:

- Den fortæller dig, hvad kvitteringer er nyttige til: at gøre agentadfærd reviderbar og manipulationssikker, også på tværs af organisatoriske grænser.
- Den fortæller dig, hvilke yderligere lag du stadig har brug for: inputvalidering (Lektion 6), håndhævelse af politikker (omtalt kort nedenfor)og identitetsinfrastruktur (uden for denne lektions omfang).

En almindelig fejl er at antage, at "vi har kvitteringer" betyder "vi er underlagt styring". Det gør det ikke. Kvitteringer er et fundament. Styring er det system, du bygger oven på det.

## Knytning af en godkenders signatur til den præcise handling

Punkt 3 ovenfor fortjener sit eget afsnit: En handlingskvittering siger "denne nøgle signerede dette indhold", aldrig "et menneske godkendte dette". Ved højrisikohandlinger (refusioner, sletninger, bankoverførsler)kan en separat godkendersignatur knyttes til den præcise handling. Det er fortsat separate ansvarsområder at knytte nøglen til et menneske og kontrollere, at mennesket var til stede.

Den tilhørende notebook `code_samples/human-authorization-receipts.ipynb` tilføjer en anden type kvittering, `human.approval.v1`i samme indpakningsformat som lektionens kvitteringer (en typet payload signeret med Ed25519 over dens kanoniske JCS-bytes, med `signature` objektet uden for de signerede bytes). En godkendernøgle signerer **hele den kanoniske handling og dens digest**; en agentnøgle signerer en påstand, der indeholder **den samme handlings-digest** og en `parent_approval_ref`, `receipt_hash` for godkendelsen, samme konvention som `previous_receipt_hash` i kæden, du byggede ovenfor. Én `verify_chain` gennemgår begge artefakter med **separate fastlåste nøglegistre** (godkendernøgler kontra agentnøgler), så kodeforløbet er fælles, men myndighederne aldrig er det samme.

Den egenskab, dette giver, formuleret præcist: *den fastlåste godkendernøgle signerede denne præcise
handling, og agentnøglen signerede senere en erklæring med samme handlings-digest.*
Det er nyttige beviser, men det beviser ikke i sig selv, at handlingen blev udført. For at
styre udførelsen skal den præcise godkendelse også reserveres og forbruges én gang ved
den faktiske udførergrænse; ukendte udfald hos udbyderen skal forblive ukendte i stedet for at blive
forsøgt igen uden videre. Notebookens afvisningsfixtures tester kvitteringskædelaget:

- manipulation, forvirret stedfortræder, forfalskede nøgler på begge sider og fejlformet input;
- **forældet autoritet**: en signatur, der stadig verificeres, men alligevel afvises, fordi politikversionen er ændret, godkendernøglen er fjernet fra det fastlåste register, eller godkendelsen er udløbet før det angivne verificeringstidspunkt;
- **substitution af digest**: en gyldigt signeret handlingskvittering, der henviser til en *ægte* godkendelse, som er knyttet til en *anden* kanonisk handling.

Hver fejl afvises med en særskilt årsag, så en revisor, der læser en afvisning, kan se, om autoriteten er blevet forældet, eller om den påståede handling er ændret. Verificering er skrivebeskyttet og kan gentages: Den forbruger ikke godkendelsen eller kalder en udbyder. En separat udfører skal have vedvarende, atomisk beskyttelse mod gentagelser og eksplicitte udfald for succes, fejl og uafklaret status. Kvitteringen for menneskelig godkendelse er en undervisningsmæssig sammensætning defineret i denne lektion, ikke en kvitteringstype defineret af `draft-farley-acta-signed-receipts`.

## Produktionsreferencer

Python-koden i denne lektion er bevidst minimal, så du kan læse hver linje og forstå præcis, hvad der foregår. I produktion har du to muligheder:

1. **Byg direkte oven på de kryptografiske primitiver.** De 50 linjer, du så ovenfor, er tilstrækkelige til mange anvendelsestilfælde. PyNaCl (Ed25519) og `jcs` pakken (kanonisk JSON) er velvedligeholdte og reviderede biblioteker.

2. **Brug et produktionsbibliotek til kvitteringer.** Flere open source-projekter implementerer det samme mønster med ekstra funktioner (nøglerotation, batchverifikation, distribution af JWK Set, integration med policy-motorer):
   - Signeringsflowet bruger JCS- og signaturomfangskonventionerne i et uafhængigt IETF Internet-Draft ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), revision 02). Denne lektions flade, undervisningsorienterede kvittering adskiller sig fra draftens `{payload, signature}` envelope og præsenteres ikke som en konform implementering. Draften offentliggør en fælles konformitetstestpakke ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) for implementeringer, der sigter mod dens wire-format.
   - Microsoft Agent Governance Toolkit kombinerer kvitteringer med Cedar-baserede policybeslutninger; se Tutorial 33 i dette repository for et eksempel fra ende til anden.
   - De `protect-mcp` (npm) og `@veritasacta/verify` (npm) pakker tilbyder en Node-baseret implementering af kvitteringssignering og offlineverifikation, der er beregnet til at indpakke enhver MCP-server med et manipulationssikkert revisionsspor, herunder et flow, hvor handlinger afventer medsignering, og en sat på pause-handling udsender en godkendelseskvittering bundet til handlingsdigesten (med WebAuthn i desktopflowet), det samme mønster for godkendelseskvitteringer som i notesbogen om menneskelig autorisation ovenfor.
   - Det **[nobulex](https://github.com/arian-gogani/nobulex)** Python SDK (`pip install nobulex`) tilbyder det samme Ed25519 + JCS-signeringsmønster i Python med LangChain- og CrewAI-integrationer, herunder offentliggjorte testvektorer til krydsvalidering og en compliance-tilknytning bidraget via [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** tilbyder et komplementært håndhævelseslag for præcise handlinger: offlineverificerbare godkendelseskvitteringer, fastlåst WebAuthn- eller quorum-autoritet, engangsforbrug ved eksekveringsgrænsen og en eksplicit sti for ubestemte udfald. Dets framework-adaptere behandler en kvittering som nødvendig dokumentation, ikke som bevis på, at en ekstern effekt indtraf.

Valget mellem at bygge selv og bruge et bibliotek afspejler valget mellem at skrive sit eget JWT-bibliotek og bruge et afprøvet et: Begge dele er fornuftige; biblioteket sparer tid og reducerer revisionsomfanget; tilgangen fra bunden tvinger dig til at forstå hvert primitiv. Denne lektion lærer dig tilgangen fra bunden, så du har grundlaget for begge valg.

## Videnstest

Test din forståelse, før du går videre til øvelsen.

**1. En kvittering signeres med agentens private Ed25519-nøgle. Revisoren har kun den offentlige nøgle. Kan revisoren verificere kvitteringen offline?**

<details>
<summary>Svar</summary>

Ja, kryptografisk verifikation kræver kun den offentlige nøgle og de signerede bytes. Revisoren
skal dog stadig indhente og fastlåse den accepterede offentlige nøgle uafhængigt af kvitteringen.
Der kræves intet netværkskald, når denne tillidskonfiguration er etableret.
</details>

**2. En angriber ændrer `policy_id` feltet i en kvittering for at hævde, at den var underlagt en mere lempelig policy. Signaturen blev beregnet over den oprindelige payload. Hvad sker der under verifikationen?**

<details>
<summary>Svar</summary>

Verifikationen mislykkes. Signaturen blev beregnet over de kanoniske bytes for den oprindelige payload; enhver ændring af et payloadfelt ændrer disse bytes, hvilket gør signaturen ugyldig. Angriberen skal bruge den private nøgle for at fremstille en ny gyldig signatur, men har den ikke.
</details>

**3. Hvorfor indeholder kvitteringen en `tool_args_hash` og en `result_hash` i stedet for de rå argumenter og resultatet?**

<details>
<summary>Svar</summary>

To grunde. For det første kan det være nødvendigt at arkivere eller overføre kvitteringen i miljøer, hvor læk af det rå indhold (personhenførbare oplysninger, forretningsdata) er et problem. Hashing holder kvitteringen lille og indholdet privat; revisoren kontrollerer, at hashen stemmer overens med en separat lagret kopi af det faktiske indhold. For det andet har hashe en fast størrelse; en kvittering med hashe har en begrænset størrelse, uanset hvor store input og output var.
</details>

**4. Feltet `previous_receipt_hash` forbinder hver kvittering med den foregående. Hvis en angriber i al stilhed sletter en kvittering midt i en kæde, hvad bliver så ugyldigt?**

<details>
<summary>Svar</summary>

Alle kvitteringer, der kom efter den slettede. Deres `previous_receipt_hash` felter stemmer ikke længere overens med den faktiske kæde (fordi den kvittering, de henviste til, ikke længere findes, eller fordi kæden nu peger på en anden forgænger). For at skjule sletningen skulle angriberen signere alle efterfølgende kvitteringer igen, hvilket kræver udstederens private nøgle. En omsignering med en hvilken som helst anden nøgle mislykkes, når den kontrolleres mod udstederens nøgle.
</details>

**5. En kvittering verificeres uden problemer. Beviser det, at agentens handling var korrekt, forsvarlig eller i overensstemmelse med policy?**

<details>
<summary>Svar</summary>

Nej. Med en fastlåst nøgle- og kædekontekst beviser en gyldig kvittering signaturtilskrivning,
indholdsintegritet og en forbindelse til den fremlagte forgænger. Den beviser IKKE, at
handlingen var korrekt eller blev udført, at policyen blev evalueret, at tidsstemplet er
betroet, eller at registreringssættet er komplet. Dette er den vigtigste begrænsning i lektionen.
</details>

## Øvelse

Åbn `code_samples/18-signed-receipts.ipynb` og gennemfør alle fire afsnit:

1. **Afsnit 1**: Signér din første kvittering, og verificér den.
2. **Afsnit 2**: Manipulér med kvitteringen, og se, at verifikationen mislykkes.
3. **Afsnit 3**: Byg en kæde med tre kvitteringer, og verificér kædens integritet.
4. **Afsnit 4**: Anvend mønsteret på en agent bygget med Microsoft Agent Framework: Indpak et værktøjskald i kvitteringssignering, og verificér derefter kvitteringen uafhængigt.

**Ekstra udfordring 1:** udvid kvitteringsskemaet med et ekstra felt efter eget valg (for eksempel et request-id til sporing), opdatér den kanoniske signeringslogik, så feltet medtages, og kontrollér, at kvitteringen stadig kan rundsendes gennem verifikationen. Ændr derefter feltet efter signering, og kontrollér, at verifikationen mislykkes. Det tvinger dig til at forstå, hvordan hver byte i den kanoniske kodning bidrager til signaturen.

**Ekstra udfordring 2:** Beregn SHA-256-hashværdier af to af dine kvitteringer sammen (ved at sammenkæde deres kanoniske bytes i en deterministisk rækkefølge) og indlejr den resulterende digest som et nyt felt i en tredje kvittering, før du signerer den. Kontrollér, at alle tre kvitteringer stadig kan rundsendes. Du har netop bygget et inklusionsbevis i ét trin: Alle, der har den tredje kvittering, kan bevise, at de to første fandtes, da den blev signeret, uden at afsløre deres indhold. Det er det mønster, kvitteringer med selektiv videregivelse bruger i stor skala (Merkle-commitments, RFC 6962).

## Konklusion

Kryptografiske kvitteringer giver AI-agenter et revisionsspor, der er:

- **Uafhængigt verificerbart med fastlåst tillid**: En part med accepterede offentlige nøgler og signerede bytes kan verificere uden afhængighed af en tjeneste.
- **Manipulationssikkert**: enhver ændring ugyldiggør signaturen.
- **Portabelt**: en kvittering er en lille JSON-fil; den kan arkiveres, overføres og verificeres hvor som helst.
- **I overensstemmelse med standarder**: bygget på Ed25519 (RFC 8032), JCS (RFC 8785)og SHA-256, som alle er bredt anvendte primitiver.

De erstatter ikke inputvalidering, policyhåndhævelse, adgangskontrol ved eksekvering,
dokumentation af udfald, fuldstændighedskontroller eller identitetsinfrastruktur. De danner grundlaget
for disse lag. I regulerede arbejdsgange eller arbejdsgange på tværs af organisationer gør kvitteringer bestemte
udsagn fra udstederen uafhængigt kontrollerbare ud fra revisorens egen tillidskonfiguration.

Det vigtigste at tage med: Kvitteringer beviser, at en bestemt nøgle signerede et bestemt
indhold. Et medfølgende tidsstempel er en påstand fra underskriveren, medmindre det er tidsattesteret særskilt. En
kvittering beviser ikke, at dens indhold var sandt, at en handling blev udført, eller at
registreringssættet er komplet. Hold disse skel klart for øje.

## Tjekliste til produktion

Når du er klar til at gå fra denne lektion til at udrulle kvitteringssignerede agenter i et virkeligt miljø:

- [ ] **Flyt signeringsnøglen væk fra udviklerens bærbare computer.** Brug Azure Key Vault, AWS KMS eller et hardware-sikkerhedsmodul. Den private nøgle, der signerer dine kvitteringer, må aldrig ligge i kildekontrol eller i klartekst på applikationsmaskiner.
- [ ] **Etablér tillid til verifikatørnøgler.** Offentliggør nøgler via et JWK Set eller et register, og lad derefter de afhængige parter fastlåse den accepterede udstederidentitet, nøglesættet og rotationspolitikken uden for de enkelte kvitteringer. En nøgle indlejret i kvitteringen er ikke i sig selv et tillidsanker.
- [ ] **Forankr kæden eksternt.** Skriv med jævne mellemrum hashen for det seneste kædehoved til en transparenslog (Sigstore Rekor, en RFC 3161-tidsstempelmyndighed eller et andet internt system) så en ekstern part kan bekræfte, "at denne kæde fandtes på dette tidspunkt".
- [ ] **Opbevar kvitteringer uforanderligt.** Bloblager med kun tilføjelse (Azure Storage med uforanderlighedspolitikker, AWS S3 Object Lock) forhindrer en insider i at omskrive historikken på lagerlaget.
- [ ] **Fastlæg opbevaringsperioden.** Mange compliance-regler kræver opbevaring i flere år. Planlæg efter væksten i antallet af kvitteringer (hver kvittering er ~500 bytes; en agent, der foretager 10.000 kald om dagen, producerer ~1,8 GB om året).
- [ ] **Dokumentér, hvad kvitteringer ikke dækker.** Kvitteringer beviser tilskrivning, integritet og rækkefølge. Din driftsvejledning bør udtrykkeligt angive, hvilke yderligere kontroller (inputvalidering, policyhåndhævelse, hastighedsbegrænsning, identitetsinfrastruktur) der indgår i din styringsmodel sammen med kvitteringer.

### Har du flere spørgsmål om sikring af AI-agenter?

Deltag i [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord) for at møde andre lærende, deltage i åbne spørgetimer og få svar på dine spørgsmål om AI-agenter.

## Ud over denne lektion

Denne lektion dækker signering af enkeltstående kvitteringer og hashkædede sekvenser. De samme primitiver kan kombineres til flere mere avancerede mønstre, som du kan støde på, efterhånden som din styringsmodel modnes:

- **Selektiv videregivelse.** Når en kvitterings felter committes uafhængigt (Merkle-træ i stil med RFC 6962), kan du afsløre bestemte felter for bestemte revisorer og bevise, at resten er uændret, uden at afsløre dem. Nyttigt, når den samme kvittering skal opfylde både en omfattende revision (som kræver fuldstændighed) og dataminimeringsregler som GDPR (som kræver, at revisoren kun ser det nødvendige).
- **Tilbagekaldelse af kvitteringer.** Hvis en signeringsnøgle kompromitteres, skal du kunne markere alle kvitteringer, der er signeret med den pågældende nøgle, som utroværdige fra et bestemt tidspunkt og frem. Standardmønstre: kortlivede signeringsnøgler plus en offentliggjort tilbagekaldelsesliste eller en transparenslog med tilbagekaldelsesposter.
- **Bilaterale / kvitteringer med delt signatur.** Nogle implementeringer opdeler den signerede payload i en før-eksekverings- (`authorization_*`) og en efter-eksekverings- (`result_*`) halvdel med uafhængige signaturer. Det er nyttigt, når autorisationsbeslutningen og det observerede resultat skabes af forskellige aktører eller på forskellige tidspunkter. Dette kan kombineres oven på det kvitteringsformat, der undervises i i denne lektion.
- **Sammensætning af payload.** En kvittering forsegler de bytes, du lægger i den `result_hash`. Payloads fra den virkelige verden er ofte mere omfattende end resultatet af et enkelt værktøjskald: ræsonnement før beslutningen (modelprognose, overvejede muligheder, dokumentation og dens fuldstændighed, risikoprofil, ansvarskæde, resultat af kontrolpunkt) kan alt sammen ligge i payloaden og forsegles af én enkelt kvittering. Det holder kvitteringsformatet minimalt, samtidig med at payloadskemaer kan udvikle sig fra domæne til domæne.
- **Konformitet på tværs af implementeringer.** Flere uafhængige implementeringer af det samme kvitteringsformat (Python, TypeScript, Rust, Go) krydsverificerer mod fælles testvektorer. Hvis du bygger din egen implementering, bekræfter validering mod offentliggjorte vektorer, at den er kompatibel på wire-niveau.
- **Overgang til postkvantumkryptografi.** Ed25519 er udbredt i dag, men er ikke kvantesikker. En `alg` betegnelse er ikke i sig selv en overgang: En profil skal definere ML-DSA-nøglekodning, kanoniske signerede bytes, verifikation, policy for afhængige parter, beskyttelse mod nedgradering og overgangssemantik. Planlæg og test en overgang med dobbeltsignaturer mod fælles vektorer, før du hævder kompatibilitet.

## Yderligere ressourcer

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">IETF Internet-Draft: Signed Decision Receipts for Machine-to-Machine Access Control</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Ansvarlig AI til Microsoft Foundry</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Edwards-Curve Digital Signature Algorithm (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: JSON Canonicalization Scheme (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: Certificate Transparency</a> (Merkle-træ-konstruktion anvendt af kvitteringer med selektiv videregivelse)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, Tutorial 33: Offline-Verifiable Decision Receipts</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Testvektorer til konformitet på tværs af implementeringer</a> for det kvitteringsformat, der bruges i denne lektion (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">PyNaCl-dokumentation</a> (Ed25519 i Python)

## Forrige lektion

[Oprettelse af lokale AI-agenter](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->