[Se leksjonsvideoen: Sikring av AI-agenter med kryptografiske kvitteringer](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Leksjonsvideo og miniatyrbilde legges til av Microsofts innholdsteam etter sammenslåing, i tråd med mønsteret for leksjon 14 / 15.)_

# Sikring av AI-agenter med kryptografiske kvitteringer

## Introduksjon

Denne leksjonen dekker:

- Hvorfor revisjonsspor for AI-agenter er viktige for samsvar, feilsøking og tillit.
- Hva en kryptografisk kvittering er, og hvordan den skiller seg fra en usignert logglinje.
- Hvordan du lager en signert kvittering for et verktøykall fra en agent i vanlig Python.
- Hvordan du verifiserer en kvittering frakoblet og oppdager manipulering.
- Hvordan du lenker sammen kvitteringer, slik at det å fjerne eller omorganisere én bryter lenken.
- Hva kvitteringer beviser, og hva de uttrykkelig ikke beviser.

## Læringsmål

Når du har fullført denne leksjonen, vet du hvordan du:

- Identifiserer feilmodiene som gjør kryptografisk proveniens for agenthandlinger nødvendig.
- Lager en Ed25519-signert kvittering over en kanonisk JSON-nyttelast.
- Verifiserer en kvittering uavhengig, kun ved hjelp av signererens offentlige nøkkel.
- Oppdager manipulering ved å kjøre verifiseringen på nytt med en endret kvittering.
- Bygger en hash-lenket sekvens av kvitteringer og forklarer hvorfor lenken er viktig.
- Skiller mellom hva kvitteringer beviser (tilskrivning, integritet, rekkefølge), og hva de ikke beviser (handlingens riktighet, policyens forsvarlighet).

## Problemet: Agentens revisjonsspor

Tenk deg at du har distribuert en AI-agent for Contoso Travel. Agenten leser kundeforespørsler, kaller et fly-API for å slå opp alternativer og bestiller seter på vegne av kunden. I forrige kvartal behandlet agenten 50 000 bestillinger.

I dag kommer det en revisor. De stiller et enkelt spørsmål: «Vis meg hva agenten din gjorde.»

Du gir dem loggfilene dine. Revisoren ser på dem og stiller det vanskeligere spørsmålet: «Hvordan vet jeg at disse loggene ikke er redigert?»

Dette er problemet med revisjonsspor. De fleste agentdistribusjoner baserer seg i dag på:

- **Applikasjonslogger**: skrives av agenten selv og kan redigeres av alle med tilgang til filsystemet.
- **Skytjenester for logging**: manipuleringssikre på plattformnivå, men bare hvis revisoren stoler på plattformoperatøren.
- **Transaksjonslogger for databaser**: godt egnet for databaseendringer, men ikke for vilkårlige verktøykall.

Ingen av disse kan besvare revisorens spørsmål uten at revisoren må stole på noen (deg, skyleverandøren din eller databaseleverandøren din). For intern bruk er denne tilliten ofte akseptabel. For regulerte arbeidsbelastninger (finans, helsevesen og alt som omfattes av EUs AI-forordning) er den ikke det.

Kryptografiske kvitteringer avgrenser dette problemet ved å gjøre en signert uttalelse uavhengig
verifiserbar. Revisoren trenger fortsatt en grunn, utenfor selve uttalelsen, til å stole på signeringsnøkkelen og
komponenten som produserte uttalelsen. En innebygd nøkkel beviser intern konsistens,
ikke utstederens identitet eller hvor håndhevingen ble plassert.

## Hva er en kryptografisk kvittering?

En kvittering er et JSON-objekt som registrerer hva en agent gjorde, signert med en digital signatur.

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

En minimal kvittering ser slik ut:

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

Tre egenskaper gjør jobben:

1. **Signaturen**. Kvitteringen signeres av agentens gateway med en privat Ed25519-nøkkel. Alle som har den tilhørende offentlige nøkkelen, kan verifisere signaturen frakoblet. En part som baserer seg på nøkkelen, må feste den eller hente den fra et klarert register utenfor kvitteringen. Manipulering av et hvilket som helst signert felt gjør signaturen ugyldig.

2. **Kanonisk koding**. Før signering serialiseres kvitteringen ved hjelp av JSON Canonicalization Scheme (JCS, RFC 8785). Dette sikrer at to implementasjoner som produserer den samme logiske kvitteringen, gir identisk utdata på bytenivå. Uten kanonisering ville ulike JSON-serialiserere produsert forskjellige signaturer for det samme innholdet.

3. **Hash-lenking**. Feltet `previous_receipt_hash` lenker hver kvittering til den foregående. Det å fjerne eller omorganisere en kvittering bryter den presenterte sekvensen. Å oppdage avkorting eller en omskriving kontrollert av signeren krever også et festet nåværende kjedehode, et uavhengig bevitnet kontrollpunkt eller en autentisert forpliktelse til et lukket utvalg.

Samlet gir disse egenskapene tre garantier:

- **Tilskrivning til en nøkkel**: denne nøkkelen signerte dette innholdet. Organisatorisk identitet eller menneskelig identitet krever en klarert nøkkeltilknytning.
- **Integritet**: innholdet er ikke endret siden signeringen.
- **Rekkefølge i den verifiserte sekvensen**: denne kvitteringen lenker til den foregående.

## Lage en kvittering i Python

Du trenger ikke et spesielt bibliotek for å lage en kvittering. De kryptografiske primitiver er allment tilgjengelige, og logikken består av noen titalls linjer med Python.

De praktiske øvelsene i `code_samples/18-signed-receipts.ipynb` går gjennom hele flyten. Den kildekodekontrollerte `code_samples/18-signed-receipts.execution-receipt.json` registrerer den nøyaktige hashverdien for notatblokken, Python-miljøet, celleantallet og kontrollene fra den siste rene kjøringen, uten å endre de lagrede resultatene i leksjonen. En oppsummeringsversjon:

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

Det er hele signeringsforløpet. Øvelsene i notatblokken går gjennom hvert trinn.

## Verifisere en kvittering og oppdage manipulering

Verifisering er den omvendte operasjonen:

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

Denne funksjonen tar en kvittering og utstederens offentlige nøkkel, og returnerer `True` hvis signaturen er gyldig og `False` ellers, også når inndataene er feilformet. Ingen nettverkskall og ingen verifiseringstjeneste: Når du har utstederens nøkkel, foregår verifiseringen fullstendig lokalt og frakoblet. Det krever imidlertid fortsatt at du har nøkkelen, hentet fra et annet sted enn selve kvitteringen.

For å se hvordan manipulering oppdages, går notatblokken gjennom følgende:

1. Lage en gyldig kvittering og bekrefte at den verifiseres.
2. Endre én byte i feltet `tool_args_hash`.
3. Kjøre verifiseringen på nytt og se at den mislykkes.
4. Manipulere på nytt, men denne gangen signere på nytt med en nøkkel angriperen har generert, og bygge inn nøkkelen i kvitteringen.

Trinn 4 er verdt å dvele ved. Den kvitteringen er internt konsistent: Signaturen er ekte for innholdet og nøkkelen den inneholder, så den verifiseres mot nøkkelen i kvitteringen. Den feiler bare når den kontrolleres mot utstederens virkelige nøkkel. Trinn 2 og 3 fanger opp en angriper som ikke tok seg bryet med å signere på nytt; trinn 4 fanger opp den som gjorde det.

Dette er den praktiske demonstrasjonen på at kvitteringer er manipuleringssikre: enhver endring av et signert felt bryter signaturen, forutsatt at du verifiserer mot en nøkkel angriperen ikke har oppgitt. Selve `signature`-objektet ligger utenfor de signerte bytene. Derfor må nøkkelen du verifiserer mot, komme fra et annet sted enn kvitteringen.

## Lenke sammen kvitteringer for agenter med flere trinn

Én signert kvittering beskytter én handling. En kjede av kvitteringer beskytter en sekvens.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Hver kvittering registrerer hashen til den foregående kvitteringen. For å fjerne kvittering 2 uten at det oppdages, måtte en angriper enten:

- Endre feltet `previous_receipt_hash` i kvittering 3 (noe som bryter signaturen til kvittering 3), ELLER
- Forfalske en ny signatur på en endret kvittering 3 (krever agentens private nøkkel).

Hvis den private nøkkelen ligger i et maskinvarebasert nøkkelhvelv, og verifikatorer kontrollerer hver kvittering mot utstederens offentlige nøkkel, hentet uavhengig (fra et publisert JWK-sett eller en festet konfigurasjonsverdi), kan ingen av angrepene gjennomføres uten å bli oppdaget. Det er ikke nok å publisere nøkkelen i hver kvittering: En angriper kan signere på nytt med sin egen nøkkel og bygge inn den i stedet, noe som er eksempel `04_resigned_receipt.json`.

Notatblokken går gjennom følgende:

1. Bygge en kjede med tre kvitteringer.
2. Verifisere at `previous_receipt_hash` i hver kvittering samsvarer med den faktiske hashen til den foregående kvitteringen.
3. Manipulere en kvittering midt i kjeden og se at kjeden brytes akkurat der.

Slik lager du et revisjonsspor som en ekstern revisor kan verifisere med sine
egne festede utstedernøkler og kjedekontrollpunkter, uten å stole på det endringsbare logglageret ditt.

## Hva kvitteringer beviser (og ikke beviser)

Dette er den viktigste delen av denne leksjonen. Kvitteringer er kraftige, men bruksområdet deres er avgrenset.

**Kvitteringer beviser tre ting:**

1. **Tilskrivning**: en bestemt nøkkel signerte en bestemt nyttelast.
2. **Integritet**: nyttelasten er ikke endret siden signeringen.
3. **Rekkefølge i en presentert, verifisert sekvens**: denne kvitteringen lenker til den foregående.

**Kvitteringer beviser IKKE:**

1. **Riktighet**: at agentens handling var den riktige. En kvittering kan signeres for et feil svar like enkelt som for et riktig svar.
2. **Samsvar med policy**: at policyen det vises til i `policy_id` faktisk ble evaluert, eller at den ville ha tillatt denne handlingen hvis den var blitt kontrollert. Kvitteringen registrerer det som ble hevdet, ikke det som ble håndhevet.
3. **Identitet utover nøkkelen**: kvitteringen sier «denne nøkkelen signerte dette innholdet». Den sier ikke «dette mennesket godkjente dette». Å knytte en nøkkel til en person eller organisasjon krever separat identitetsinfrastruktur (en katalog, et register over offentlige nøkler osv.).
4. **At inndataene er sannferdige**: Hvis agenten mottar en manipulert forespørsel og handler på grunnlag av den, registrerer kvitteringen handlingen på en korrekt måte. Kvitteringer kommer etter validering av inndata; de erstatter den ikke.
5. **Utførelse eller virkning i den virkelige verden**: En kvittering etter et kall registrerer hva utstederen hevder har skjedd. For å bevise at handlingen ble tatt imot eller avstemme en ekstern virkning kreves det bevis fra selve utføreren eller leverandørgrensen.
6. **Fullstendighet**: En manglende kvittering kan bety at handlingen ble blokkert, utelatt, mistet eller ikke instrumentert. Fravær blir først bevis innenfor et autentisert lukket utvalg.
7. **Klarert tid**: Et signert tidsstempel beviser at signeren oppga denne verdien, ikke at verdien var korrekt. Klarert tid krever en separat tidsmyndighet eller et bevitnet kontrollpunkt.

**Nøkkelen i kvitteringen er ikke nøkkelen du verifiserer med.** Dette følger av punkt 3, og det er det ene stedet der dette skillet må endre koden din, ikke bare forståelsen din. `public_key` i eksemplet ovenfor er der for at eksemplet skal være selvstendig. En verifikator må aldri stole på den. Hvem som helst kan ta en kvittering, endre den, signere den med en nøkkel de har generert, og bygge inn den nøkkelen; resultatet verifiseres perfekt mot seg selv. Det er eksempel `04_resigned_receipt.json` i `sample_receipts/`, og derfor tar `verify_receipt` ovenfor nøkkelen som et argument i stedet for å lese den fra kvitteringen. Hent utstederens nøkkel uavhengig, fra JWK-settet i sjekklisten for produksjon nedenfor eller et annet anker du festet på forhånd, og verifiser mot den. En signatur som kontrolleres med en nøkkel som kom i samme konvolutt, beviser bare at konvolutten er internt konsistent.

Dette skillet er viktig av to grunner:

- Det viser hva kvitteringer er nyttige til: å gjøre agentatferd reviderbar og manipuleringssikker, også på tvers av organisatoriske grenser.
- Det viser hvilke ekstra lag du fortsatt trenger: validering av inndata (leksjon 6), håndheving av policy (kort omtalt nedenfor) og identitetsinfrastruktur (utenfor omfanget av denne leksjonen).

En vanlig feil er å anta at «vi har kvitteringer» betyr «vi har styring». Det stemmer ikke. Kvitteringer er et fundament. Styring er systemet du bygger oppå det.

## Knytte en godkjenneres signatur til den nøyaktige handlingen

Punkt 3 ovenfor fortjener en egen del: En handlingskvittering sier «denne nøkkelen signerte dette innholdet», aldri «et menneske godkjente dette». For handlinger med høy risiko (refusjoner, slettinger, bankoverføringer) kan en separat godkjenner-signatur knyttes til den nøyaktige handlingen. Å knytte nøkkelen til et menneske og kontrollere at et menneske var til stede, er fortsatt separate ansvarsområder.

Oppfølgingsnotatblokken `code_samples/human-authorization-receipts.ipynb` legger til en ny kvitteringstype, `human.approval.v1`, med samme konvoluttstruktur som kvitteringene i leksjonen (en typet nyttelast signert med Ed25519 over de kanoniske JCS-bytene, med `signature`-objektet utenfor de signerte bytene). En godkjennernøkkel signerer **hele den kanoniske handlingen og dens digest**; en agentnøkkel signerer en påstand som inneholder **den samme handlings-digesten** og en `parent_approval_ref`, `receipt_hash` for godkjenningen, samme konvensjon som `previous_receipt_hash` i kjeden du bygde ovenfor. Én `verify_chain` går gjennom begge artefaktene ved hjelp av **separate festede nøkkelregistre** (godkjennernøkler kontra agentnøkler), så kodebanen er felles, men myndighetene blandes aldri sammen.

Egenskapen dette gir, formulert nøye: *den festede godkjennernøkkelen signerte denne nøyaktige
handlingen, og agentnøkkelen signerte senere en erklæring som inneholder den samme handlings-digesten.*
Dette er nyttige bevis, men det beviser ikke i seg selv at handlingen ble utført. For å
kontrollere utførelsen må den nøyaktige godkjenningen også reserveres og brukes én gang ved
selve utførergrensen; ukjente utfall hos leverandøren må forbli ukjente i stedet for å bli
forsøkt på nytt ukritisk. Avslags-eksemplene i notatblokken tester kvitteringskjedelaget:

- manipulering, forvirret stedfortreder, forfalskede nøkler på begge sider og feilformede inndata;
- **foreldet autoritet**: en signatur som fortsatt verifiseres, men likevel avvises fordi policyversjonen er endret, godkjennernøkkelen er fjernet fra det festede registeret, eller godkjenningen utløp før det oppgitte verifiseringstidspunktet;
- **digest-erstatning**: en gyldig signert handlingskvittering som viser til en *ekte* godkjenning knyttet til en *annen* kanonisk handling.

Hver feil avvises med en egen begrunnelse, slik at en revisor som leser et avslag, kan se om autoriteten ble foreldet eller om den påståtte handlingen ble endret. Verifiseringen er skrivebeskyttet og kan gjentas: Den bruker ikke godkjenningen og kaller ikke en leverandør. En separat utfører trenger varig, atomisk beskyttelse mot gjentakelse og eksplisitte utfall for suksess, feil og ubestemt tilstand. Kvitteringen for menneskelig godkjenning er en pedagogisk komposisjon definert av denne leksjonen, ikke en kvitteringstype definert av `draft-farley-acta-signed-receipts`.

## Referanser for produksjon

Python-koden i denne leksjonen er bevisst minimal, slik at du kan lese hver linje og forstå nøyaktig hva som skjer. I produksjon har du to alternativer:

1. **Bygg direkte på de kryptografiske primitiver.** De 50 linjene du så ovenfor, er tilstrekkelige for mange bruksområder. PyNaCl (Ed25519) og pakken `jcs` (kanonisk JSON) er godt vedlikeholdte og reviderte biblioteker.

2. **Bruk et produksjonsklart bibliotek for kvitteringer.** Flere åpen kildekode-prosjekter implementerer det samme mønsteret med flere funksjoner (nøkkelrotasjon, batchverifisering, distribusjon av JWK-sett, integrasjon med policy-motorer):
   - Signeringspipelinen bruker JCS- og signaturområdekonvensjonene i et uavhengig IETF Internet-Draft ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), revisjon 02). Denne leksjonens flate, pedagogiske kvittering skiller seg fra `{payload, signature}`-konvolutten i utkastet og presenteres ikke som en samsvarende implementering. Utkastet publiserer en felles samsvarstestpakke ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) for implementeringer som bruker utkastets dataformat.
   - Microsoft Agent Governance Toolkit kombinerer kvitteringer med Cedar-baserte policybeslutninger. Se veiledning 33 i dette repositoriet for et eksempel fra start til slutt.
   - Pakkene `protect-mcp` (npm) og `@veritasacta/verify` (npm) tilbyr en Node-basert implementering av signering av kvitteringer og frakoblet verifisering, beregnet på å pakke inn enhver MCP-server med et manipulasjonssikkert revisjonsspor, inkludert en ventende samsigneringsflyt der en satt handling sender ut en godkjenningskvittering knyttet til handlingens sammendrag (med WebAuthn-støtte i skrivebordsflyten), det samme mønsteret for godkjenningskvitteringer som i notatblokken om menneskelig autorisasjon ovenfor.
   - Python-SDK-en **[nobulex](https://github.com/arian-gogani/nobulex)** (`pip install nobulex`) tilbyr det samme Ed25519 + JCS-signeringsmønsteret i Python med LangChain- og CrewAI-integrasjoner, inkludert publiserte testvektorer for kryssvalidering og en samsvarstilordning bidratt via [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** tilbyr et supplerende håndhevingslag for nøyaktige handlinger: godkjenningskvitteringer som kan verifiseres frakoblet, fastlåst WebAuthn- eller kvorumautoritet, engangsbruk ved grensen til utføreren og en eksplisitt bane for uavklart utfall. Rammeverksadapterne behandler en kvittering som nødvendig dokumentasjon, ikke som bevis på at en ekstern effekt inntraff.

Valget mellom å lage sin egen løsning og å bruke et bibliotek gjenspeiler valget mellom å skrive sitt eget JWT-bibliotek og å bruke et testet et: begge deler er fornuftig; biblioteket sparer tid og reduserer omfanget som må revideres; tilnærmingen fra grunnen av tvinger deg til å forstå hvert enkelt primitiv. Denne leksjonen lærer deg tilnærmingen fra grunnen av, slik at du får grunnlaget for begge valgene.

## Kunnskapstest

Test forståelsen din før du går videre til øvingsoppgaven.

**1. En kvittering er signert med agentens private Ed25519-nøkkel. Revisoren har bare den offentlige nøkkelen. Kan revisoren verifisere kvitteringen frakoblet?**

<details>
<summary>Svar</summary>

Ja, kryptografisk verifisering krever bare den offentlige nøkkelen og de signerte bytene. Revisoren
må likevel innhente og fastlåse den godkjente offentlige nøkkelen uavhengig av kvitteringen.
Ingen nettverkskall er nødvendig etter at denne tillitskonfigurasjonen er etablert.
</details>

**2. En angriper endrer feltet `policy_id` i en kvittering for å påstå at den var underlagt en mer tillatende policy. Signaturen ble laget over den opprinnelige nyttelasten. Hva skjer under verifiseringen?**

<details>
<summary>Svar</summary>

Verifiseringen mislykkes. Signaturen ble beregnet over de kanoniske bytene i den opprinnelige nyttelasten. Hvis et hvilket som helst felt i nyttelasten endres, endres disse bytene, noe som gjør signaturen ugyldig. Angriperen måtte ha den private nøkkelen for å lage en ny, gyldig signatur, men den har de ikke.
</details>

**3. Hvorfor inneholder kvitteringen en `tool_args_hash` og en `result_hash` i stedet for råargumentene og resultatet?**

<details>
<summary>Svar</summary>

To grunner. For det første kan det hende at kvitteringen må arkiveres eller overføres i miljøer der det er et problem å lekke råinnholdet (personopplysninger, forretningsdata). Hashing holder kvitteringen liten og innholdet privat; revisoren kontrollerer at hashen samsvarer med en separat lagret kopi av det faktiske innholdet. For det andre har hasher en fast størrelse; en kvittering med hasher har derfor en begrenset størrelse, uansett hvor store inndataene og utdataene var.
</details>

**4. Feltet `previous_receipt_hash` knytter hver kvittering til forgjengeren. Hvis en angriper i det stille sletter én kvittering midt i en kjede, hva blir ugyldig?**

<details>
<summary>Svar</summary>

Alle kvitteringene som kom etter den slettede. Feltene `previous_receipt_hash` samsvarer ikke lenger med den faktiske kjeden (fordi kvitteringen de viste til, ikke lenger finnes, eller fordi kjeden nå peker på en annen forgjenger). For å skjule slettingen måtte angriperen signere alle senere kvitteringer på nytt, noe som krever utstederens private nøkkel. En ny signatur med en annen nøkkel mislykkes når den kontrolleres mot utstederens nøkkel.
</details>

**5. En kvittering verifiseres uten problemer. Beviser det at agentens handling var riktig, forsvarlig eller i samsvar med policyen?**

<details>
<summary>Svar</summary>

Nei. Med en fastlåst nøkkel og kjedekontekst beviser en gyldig kvittering hvem signaturen tilhører,
at innholdet er intakt, og en kobling til den fremlagte forgjengeren. Den beviser IKKE at
handlingen var riktig eller ble utført, at policyen ble evaluert, at tidsstempelet er
pålitelig, eller at postsettet er fullstendig. Dette er den viktigste avgrensningen i leksjonen.
</details>

## Øvingsoppgave

Åpne `code_samples/18-signed-receipts.ipynb` og fullfør alle fire delene:

1. **Del 1**: Signer din første kvittering og verifiser den.
2. **Del 2**: Manipuler kvitteringen og se at verifiseringen mislykkes.
3. **Del 3**: Bygg en kjede med tre kvitteringer og verifiser kjedens integritet.
4. **Del 4**: Bruk mønsteret på en agent som er bygget med Microsoft Agent Framework: pakk et verktøykall inn i kvitteringssignering, og verifiser deretter kvitteringen uavhengig.

**Ekstra utfordring 1:** Utvid kvitteringsskjemaet med et ekstra felt du selv velger (for eksempel en forespørsels-ID for sporing), oppdater den kanoniske signeringslogikken slik at den inkluderer feltet, og bekreft at kvitteringen fortsatt kan rundturbehandles gjennom verifisering. Endre deretter feltet etter signering og bekreft at verifiseringen mislykkes. Dette tvinger deg til å forstå hvordan hver byte i den kanoniske kodingen bidrar til signaturen.

**Ekstra utfordring 2:** Lag SHA-256-hasher av to av kvitteringene dine sammen (sett sammen de kanoniske bytene i en deterministisk rekkefølge), og bygg inn det resulterende sammendraget som et nytt felt i en tredje kvittering før du signerer den. Verifiser at alle tre kvitteringene fortsatt kan rundturbehandles. Du har nettopp bygget et inklusjonsbevis med ett trinn: Alle som har den tredje kvitteringen, kan bevise at de to første eksisterte da den ble signert, uten å måtte avsløre innholdet. Dette er mønsteret som kvitteringer med selektiv avsløring bruker i stor skala (Merkle-forpliktelser, RFC 6962).

## Konklusjon

Kryptografiske kvitteringer gir AI-agenter et revisjonsspor som er:

- **Uavhengig verifiserbart med fastlåst tillit**: En part med godkjente offentlige nøkler og signerte byte kan verifisere uten å være avhengig av en tjeneste.
- **Manipulasjonssikkert**: Enhver endring ugyldiggjør signaturen.
- **Portabelt**: En kvittering er en liten JSON-fil; den kan arkiveres, overføres og verifiseres hvor som helst.
- **I tråd med standarder**: Bygger på Ed25519 (RFC 8032), JCS (RFC 8785) og SHA-256, som alle er mye brukte primitiver.

De er ikke en erstatning for inndatavalidering, håndheving av policy, adgangskontroll hos utføreren,
dokumentasjon av utfall, kontroller for fullstendighet eller identitetsinfrastruktur. De er et grunnlag
for disse lagene. I regulerte arbeidsflyter eller arbeidsflyter på tvers av organisasjoner gjør kvitteringer
konkrete uttalelser fra utstedere uavhengig etterprøvbare med revisors egen tillitskonfigurasjon.

Det viktigste å ta med seg: Kvitteringer beviser at en bestemt nøkkel signerte et bestemt
innhold. Et medfølgende tidsstempel er en påstand fra signatøren, med mindre det attesteres separat. En
kvittering beviser ikke at innholdet var sant, at en handling ble utført, eller at
postsettet er fullstendig. Hold disse skillene klart for deg.

## Sjekkliste for produksjon

Når du er klar til å gå fra denne leksjonen til å ta i bruk agenter med signerte kvitteringer i et reelt miljø:

- [ ] **Flytt signeringsnøkkelen bort fra utviklerens bærbare datamaskin.** Bruk Azure Key Vault, AWS KMS eller en maskinvaresikkerhetsmodul. Den private nøkkelen som signerer kvitteringene dine, må aldri ligge i kildekodekontroll eller i klartekst på applikasjonsmaskiner.
- [ ] **Etabler tillit til verifikatornøklene.** Publiser nøkler gjennom et JWK-sett eller et register, og la deretter avhengige parter fastlåse den godkjente utstederidentiteten, nøkkelsettet og rotasjonspolicyen utenfor individuelle kvitteringer. En nøkkel innebygd i kvitteringen alene er ikke et tillitsanker.
- [ ] **Forankre kjeden eksternt.** Skriv jevnlig hashen til kjedens nyeste hode til en transparenslogg (Sigstore Rekor, en tidsstempelmyndighet som følger RFC 3161, eller et annet internt system), slik at en ekstern part kan bekrefte «denne kjeden fantes på dette tidspunktet».
- [ ] **Lagre kvitteringer uforanderlig.** Bloblagring som bare tillater tilføyelser (Azure Storage med uforanderlighetspolicyer, AWS S3 Object Lock) hindrer en innsider i å skrive om historikken på lagringsnivå.
- [ ] **Bestem oppbevaringstiden.** Mange regelverk krever oppbevaring i flere år. Planlegg for vekst i antall kvitteringer (hver kvittering er omtrent 500 byte; en agent som gjør 10K kall om dagen, produserer omtrent 1,8 GB per år).
- [ ] **Dokumenter hva kvitteringer ikke dekker.** Kvitteringer beviser hvem noe tilhører, integritet og rekkefølge. Driftsveiledningen din bør eksplisitt liste opp hvilke tilleggskontroller (inndatavalidering, håndheving av policy, hastighetsbegrensning, identitetsinfrastruktur) som inngår i styringsopplegget sammen med kvitteringene.

### Har du flere spørsmål om sikring av AI-agenter?

Bli med i [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord) for å møte andre som lærer, delta på åpne kontortimer og få svar på spørsmålene dine om AI-agenter.

## Utover denne leksjonen

Denne leksjonen dekker signering av enkeltkvitteringer og hashkjede-sekvenser. De samme primitivene kan settes sammen til flere avanserte mønstre du kan møte etter hvert som styringsopplegget ditt modnes:

- **Selektiv avsløring.** Når feltene i en kvittering er forpliktet separat (Merkle-tre av typen RFC 6962), kan du avsløre bestemte felt for bestemte revisorer og bevise at resten er uendret uten å eksponere dem. Nyttig når den samme kvitteringen må oppfylle både kravene til en omfattende revisjon (som krever fullstendighet) og regler for dataminimering, som GDPR (som krever at revisoren bare ser det som er nødvendig).
- **Tilbakekalling av kvitteringer.** Hvis en signeringsnøkkel blir kompromittert, trenger du en måte å markere alle kvitteringer som er signert med den nøkkelen, som ikke-betrodd fra et bestemt tidspunkt og fremover. Standardmønstre: kortlivede signeringsnøkler kombinert med en publisert tilbakekallingsliste, eller en transparenslogg med tilbakekallingsoppføringer.
- **Bilaterale kvitteringer / kvitteringer med delt signatur.** Noen implementeringer deler den signerte nyttelasten i en halvdel før utføring (`authorization_*`) og en halvdel etter utføring (`result_*`), med uavhengige signaturer. Dette er nyttig når autorisasjonsbeslutningen og det observerte resultatet produseres av ulike aktører eller på ulike tidspunkter. Dette bygger videre på kvitteringsformatet som undervises i denne leksjonen.
- **Sammensetning av nyttelaster.** En kvittering forsegler hvilke som helst byte du legger i `result_hash`. Nyttelaster i den virkelige verden er ofte rikere enn resultatet av ett enkelt verktøykall: resonnering før beslutningen (modellens prediksjon, vurderte alternativer, dokumentasjon og hvor fullstendig den er, risikoprofil, ansvarskjede, resultat av kontrollpunkt) kan alt ligge i nyttelasten og forsegles av én enkelt kvittering. Dette holder kvitteringsformatet minimalt, samtidig som skjemaene for nyttelaster kan utvikles for hvert domene.
- **Samsvar mellom implementeringer.** Flere uavhengige implementeringer av det samme kvitteringsformatet (Python, TypeScript, Rust, Go) verifiserer hverandre mot felles testvektorer. Hvis du bygger din egen implementering, bekrefter validering mot publiserte vektorer kompatibilitet i dataformatet.
- **Overgang til postkvantekryptografi.** Ed25519 er mye brukt i dag, men er ikke kvantesikker. En `alg`-etikett alene utgjør ikke en overgang: En profil må definere ML-DSA-nøkkelkoding, kanoniske signerte byte, verifisering, policy for avhengige parter, motstand mot nedgradering og overgangssemantikk. Planlegg og test en overgang med doble signaturer mot felles vektorer før du hevder at løsningen er kompatibel.

## Flere ressurser

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">IETF Internet-Draft: Signerte beslutningskvitteringer for tilgangskontroll mellom maskiner</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Ansvarlig KI for Microsoft Foundry</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Digital signaturalgoritme med Edwards-kurver (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: JCS (JSON Canonicalization Scheme)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: Sertifikattransparens</a> (Merkle-trekonstruksjon brukt av kvitteringer med selektiv avsløring)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, veiledning 33: Frakoblet verifiserbare beslutningskvitteringer</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Testvektorer for samsvar mellom implementeringer</a> for kvitteringsformatet som brukes i denne leksjonen (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">Dokumentasjon for PyNaCl</a> (Ed25519 i Python)

## Forrige leksjon

[Opprette lokale AI-agenter](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->