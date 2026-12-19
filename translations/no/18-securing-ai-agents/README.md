[Se undervisningsvideoen: Sikring av KI-agenter med kryptografiske kvitteringer](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Undervisningsvideo og miniatyrbilde legges til av Microsofts innholdsteam etter sammenslåing, i tråd med mønsteret for leksjon 14 / 15.)_

# Sikring av KI-agenter med kryptografiske kvitteringer

## Introduksjon

Denne leksjonen dekker:

- Hvorfor revisjonsspor for KI-agenter er viktige for etterlevelse, feilsøking og tillit.
- Hva en kryptografisk kvittering er, og hvordan den skiller seg fra en usignert logglinje.
- Hvordan du produserer en signert kvittering for et verktøykall fra en agent i vanlig Python.
- Hvordan du verifiserer en kvittering frakoblet og oppdager manipulering.
- Hvordan du kjeder sammen kvitteringer slik at det å fjerne eller omorganisere én bryter kjeden.
- Hva kvitteringer beviser, og hva de uttrykkelig ikke beviser.

## Læringsmål

Når du har fullført denne leksjonen, vet du hvordan du kan:

- Identifisere feilmodiene som gjør kryptografisk proveniens for agenthandlinger nødvendig.
- Produsere en Ed25519-signert kvittering over en kanonisk JSON-nyttelast.
- Verifisere en kvittering uavhengig, kun ved hjelp av signererens offentlige nøkkel.
- Oppdage manipulering ved å kjøre verifisering på nytt på en endret kvittering.
- Bygge en hash-kjedet sekvens av kvitteringer og forklare hvorfor kjeden er viktig.
- Forstå grensen mellom det kvitteringer beviser (tilskrivning, integritet, rekkefølge) og det de ikke beviser (at handlingen er korrekt, at policyen er forsvarlig).

## Problemet: Revisjonssporet til agenten din

Tenk deg at du har tatt i bruk en KI-agent for Contoso Travel. Agenten leser kundeforespørsler, kaller et fly-API for å finne alternativer og bestiller seter på vegne av kunden. I forrige kvartal behandlet agenten 50 000 bestillinger.

I dag kommer en revisor. De stiller et enkelt spørsmål: «Vis meg hva agenten din gjorde.»

Du overleverer loggfilene dine. Revisoren ser på dem og stiller det vanskeligere spørsmålet: «Hvordan vet jeg at disse loggene ikke er redigert?»

Dette er problemet med revisjonsspor. De fleste agentinstallasjoner i dag baserer seg på:

- **Programlogger**: skrevet av agenten selv, og redigerbare for alle med tilgang til filsystemet.
- **Skytjenester for logging**: manipulasjonssikre på plattformnivå, men bare hvis revisoren stoler på plattformoperatøren.
- **Transaksjonslogger for databaser**: godt egnet for databaseendringer, men ikke for vilkårlige verktøykall.

Ingen av disse kan besvare revisors spørsmål uten at revisoren må stole på noen (deg, skyleverandøren din, databaseleverandøren din). For intern bruk er slik tillit ofte akseptabel. For regulerte arbeidsbelastninger (finans, helsevesen, alt som omfattes av EUs KI-forordning)er den det ikke.

Kryptografiske kvitteringer avgrenser dette problemet ved å gjøre en signert erklæring uavhengig
verifiserbar. Revisoren trenger fortsatt en grunn utenfor båndet til å stole på signeringsnøkkelen og
komponenten som produserte erklæringen. En innebygd nøkkel beviser intern konsistens,
ikke utstederens identitet eller hvor håndhevingen skjer.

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

1. **Signaturen**. Kvitteringen signeres av agentens gateway ved hjelp av en privat Ed25519-nøkkel. Alle med den tilhørende offentlige nøkkelen kan verifisere signaturen frakoblet. En part som baserer seg på signaturen, må feste denne nøkkelen eller finne den i et klarert register utenfor kvitteringen. Manipulering av et hvilket som helst signert felt gjør signaturen ugyldig.

2. **Kanonisk koding**. Før signering serialiseres kvitteringen ved hjelp av JSON Canonicalization Scheme (JCS, RFC 8785). Dette sikrer at to implementasjoner som produserer den samme logiske kvitteringen, lager byteidentiske utdata. Uten kanonisering ville ulike JSON-serialiserere produsert ulike signaturer for det samme innholdet.

3. **Hash-kjeding**. Feltet `previous_receipt_hash` kobler hver kvittering til den foregående. Fjerning eller omorganisering av en kvittering bryter den presenterte sekvensen. Å oppdage avkorting eller en omskriving som kontrolleres av signeren krever også et festet, gjeldende kjedehode, et uavhengig bevitnet kontrollpunkt eller en autentisert forpliktelse til en lukket mengde.

Til sammen gir disse egenskapene tre garantier:

- **Tilskrivning til en nøkkel**: denne nøkkelen signerte dette innholdet. Organisatorisk eller menneskelig identitet krever en klarert kobling til nøkkelen.
- **Integritet**: innholdet er ikke endret siden signeringen.
- **Rekkefølge i den verifiserte sekvensen**: denne kvitteringen er koblet til den foregående.

## Produsere en kvittering i Python

Du trenger ikke et spesialbibliotek for å produsere en kvittering. De kryptografiske grunnprimitivene er lett tilgjengelige, og logikken består av noen få dusin Python-linjer.

De praktiske øvelsene i `code_samples/18-signed-receipts.ipynb` går gjennom hele flyten. Den versjonskontrollerte `code_samples/18-signed-receipts.execution-receipt.json` registrerer den nøyaktige hashverdien for notatboken, Python-miljøet, antall celler og kontrollene fra den siste rene kjøringen, uten å endre leksjonens lagrede utdata. Kortversjonen:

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

Det er hele signeringsprosessen. Øvelsene i notatboken går gjennom hvert trinn.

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

Denne funksjonen tar en kvittering og utstederens offentlige nøkkel, og returnerer `True` hvis signaturen er gyldig, og `False` ellers, også når inndataene er feilformede. Ingen nettverkskall og ingen verifiseringstjeneste: Når du først har utstederens nøkkel, foregår verifiseringen helt lokalt og frakoblet. Det den fortsatt krever, er denne nøkkelen, hentet fra et annet sted enn selve kvitteringen.

For å se manipulering oppdages i praksis, går notatboken gjennom:

1. Produser en gyldig kvittering og bekreft at den verifiseres.
2. Endre én byte i `tool_args_hash` feltet.
3. Kjør verifiseringen på nytt og se at den mislykkes.
4. Manipuler på nytt, men signer denne gangen med en nøkkel angriperen har generert, og bygg inn nøkkelen i kvitteringen.

Trinn 4 er verdt å dvele ved. Kvitteringen er internt konsistent: Signaturen er ekte for innholdet og nøkkelen den inneholder, så den verifiseres mot nøkkelen i kvitteringen. Den mislykkes bare når den kontrolleres mot utstederens virkelige nøkkel. Trinn 2 og 3 avslører en angriper som ikke gadd å signere på nytt; trinn 4 avslører den som gjorde det.

Dette er den praktiske demonstrasjonen av at kvitteringer er manipulasjonssikre: Enhver endring av et signert felt bryter signaturen, forutsatt at du verifiserer mot en nøkkel angriperen ikke har levert. Selve `signature` objektet er utenfor de signerte bytene, og derfor må nøkkelen du verifiserer mot, komme fra et annet sted enn kvitteringen.

## Kjede sammen kvitteringer for agenter med flere trinn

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

Hver kvittering registrerer hashen til kvitteringen før den. For å fjerne kvittering 2 uten at det merkes, må en angriper enten:

- Endre feltet i kvittering 3 `previous_receipt_hash` -feltet (det bryter kvittering 3s signatur), ELLER
- Forfalske en ny signatur på en endret kvittering 3 (det krever agentens private nøkkel).

Hvis den private nøkkelen ligger i et maskinvarebasert nøkkelhvelv, og verifikatorer kontrollerer hver kvittering mot utstederens offentlige nøkkel, hentet uavhengig (et publisert JWK-sett eller en festet konfigurasjonsverdi), er ingen av angrepene gjennomførbare uten at det oppdages. Det er ikke nok å publisere nøkkelen i hver kvittering: En angriper kan signere på nytt med sin egen nøkkel og bygge inn den i stedet, noe som er en fixture `04_resigned_receipt.json`.

Notatboken går gjennom:

1. Bygg en kjede med tre kvitteringer.
2. Verifiser at hver kvitterings `previous_receipt_hash` samsvarer med den faktiske hashen til den foregående kvitteringen.
3. Manipuler en kvittering midt i kjeden, og se at kjeden brytes akkurat på dette punktet.

Slik lager du et revisjonsspor som en ekstern revisor kan verifisere med sine
egne festede utsteder-nøkler og kjedekontrollpunkter, uten å stole på det endringsbare logglageret ditt.

## Hva kvitteringer beviser (og ikke beviser)

Dette er den viktigste delen av denne leksjonen. Kvitteringer er kraftige, men bruksområdet deres har grenser.

**Kvitteringer beviser tre ting:**

1. **Tilskrivning**: en bestemt nøkkel signerte en bestemt nyttelast.
2. **Integritet**: nyttelasten er ikke endret siden signeringen.
3. **Rekkefølge i en presentert, verifisert sekvens**: denne kvitteringen er koblet til den foregående.

**Kvitteringer beviser IKKE:**

1. **Korrekthet**: at agentens handling var den riktige. En kvittering kan signeres for et feil svar like enkelt som for et riktig svar.
2. **Etterlevelse av policy**: at policyen det refereres til i `policy_id` faktisk ble evaluert, eller at den ville ha tillatt denne handlingen hvis den ble kontrollert. Kvitteringen registrerer det som ble hevdet, ikke det som ble håndhevet.
3. **Identitet utover nøkkelen**: kvitteringen sier «denne nøkkelen signerte dette innholdet». Den sier ikke «dette mennesket godkjente dette». Å knytte en nøkkel til en person eller organisasjon krever separat identitetsinfrastruktur (en katalog, et register over offentlige nøkler osv.).
4. **Sannhetsgehalt for inndata**: hvis agenten mottar en manipulert ledetekst og handler ut fra den, registrerer kvitteringen handlingen korrekt. Kvitteringer kommer etter validering av inndata, og er ikke en erstatning for den.
5. **Utførelse eller virkning i den virkelige verden**: En kvittering etter et kall registrerer det utstederen hevder har skjedd. For å bevise at handlingen ble godtatt eller avstemme en ekstern virkning, trengs det bevis fra den faktiske utføreren eller leverandørgrensen.
6. **Fullstendighet**: En manglende kvittering kan bety at handlingen ble blokkert, utelatt, mistet eller ikke instrumentert. Fravær blir bare et bevis innenfor en autentisert, lukket mengde.
7. **Pålitelig tid**: Et signert tidsstempel beviser at signeren hadde med denne verdien, ikke at verdien var korrekt. Pålitelig tid krever en separat tidsautoritet eller et bevitnet kontrollpunkt.

**Nøkkelen i kvitteringen er ikke nøkkelen du verifiserer med.** Dette følger av punkt 3, og det er her skillet må endre koden din, ikke bare forståelsen din. Feltet `public_key` i eksemplet ovenfor er der for at eksemplet skal være selvstendig. En verifikator må aldri stole på det. Alle kan ta en kvittering, endre den, signere den med en nøkkel de har generert og bygge inn nøkkelen; resultatet verifiseres helt korrekt mot seg selv. Det er en fixture `04_resigned_receipt.json` i `sample_receipts/`, og det er grunnen til at `verify_receipt` ovenfor tar nøkkelen som et argument i stedet for å lese den ut av kvitteringen. Hent utstederens nøkkel uavhengig, fra JWK-settet i sjekklisten for produksjon nedenfor eller fra et annet tillitspunkt du festet på forhånd, og verifiser mot den. En signatur som kontrolleres med en nøkkel som kom i den samme konvolutten, beviser bare at konvolutten er internt konsistent.

Denne grensen er viktig av to grunner:

- Den forteller deg hva kvitteringer er nyttige til: å gjøre agentatferd reviderbar og manipulasjonssikker, også på tvers av organisatoriske grenser.
- Den forteller deg hvilke ytterligere lag du fortsatt trenger: validering av inndata (Leksjon 6), håndheving av policy (omtalt kort nedenfor)og identitetsinfrastruktur (utenfor denne leksjonens omfang).

En vanlig feil er å anta at «vi har kvitteringer» betyr «vi har styring». Det gjør det ikke. Kvitteringer er et fundament. Styring er systemet du bygger oppå.

## Knytte en godkjenners signatur til den nøyaktige handlingen

Punkt 3 ovenfor fortjener sin egen del: En handlingskvittering sier «denne nøkkelen signerte dette innholdet», aldri «et menneske godkjente dette». For handlinger med høy risiko (refusjoner, slettinger, bankoverføringer), kan en separat godkjenner-signatur knyttes til den nøyaktige handlingen. Det er fortsatt et eget ansvar å knytte nøkkelen til et menneske og kontrollere at mennesket var til stede.

Den oppfølgende notatboken `code_samples/human-authorization-receipts.ipynb` legger til en annen type kvittering, `human.approval.v1`, med samme konvoluttformat som kvitteringene i leksjonen (en typet nyttelast signert med Ed25519 over de kanoniske JCS-bytene, med `signature` objektet utenfor de signerte bytene). En godkjennernøkkel signerer **den fullstendige kanoniske handlingen og dens sammendrag**; en agentnøkkel signerer en påstand som inneholder **det samme handlingssammendraget** og en `parent_approval_ref`, den `receipt_hash` for godkjenningen, samme konvensjon som `previous_receipt_hash` i kjeden du bygde ovenfor. Én `verify_chain` går gjennom begge artefaktene med **separate, festede nøkkelregistre** (godkjennernøkler kontra agentnøkler), slik at kodebanen er felles, men autoritetene aldri blandes.

Egenskapen dette gir, formulert presist: *den festede godkjennernøkkelen signerte denne nøyaktige
handlingen, og agentnøkkelen signerte senere en erklæring med det samme handlingssammendraget.*
Det er nyttig bevis, men det beviser ikke i seg selv at handlingen ble utført. For å
kontrollere utførelsen må den nøyaktige godkjenningen også reserveres og brukes én gang ved
den faktiske utførergrensen; ukjente leverandørutfall må fortsatt være ukjente, ikke
blindes forsøkt på nytt. Notatbokens avvisnings-fixtures tester kvitteringskjedelaget:

- manipulering, forvirret stedfortreder, forfalskede nøkler på begge sider og feilformede inndata;
- **utløpt autoritet**: en signatur som fortsatt verifiseres, men likevel avvises fordi policyversjonen er endret, godkjennernøkkelen er fjernet fra det festede registeret, eller godkjenningen utløp før det angitte verifiseringstidspunktet;
- **bytte av sammendrag**: en gyldig signert handlingskvittering som peker på en *ekte* godkjenning som gjelder en *annen* kanonisk handling.

Hver feil avvises med en egen begrunnelse, slik at en revisor som leser en avvisning, kan se om autoriteten er utløpt, eller om den påståtte handlingen er endret. Verifiseringen er skrivebeskyttet og kan gjentas: Den bruker ikke godkjenningen og kaller ikke en leverandør. En separat utfører trenger varig, atomisk beskyttelse mot gjentakelser og eksplisitte utfall for suksess, feil og uavklart resultat. Kvitteringen for menneskelig godkjenning er en pedagogisk sammensetning definert av denne leksjonen, ikke en kvitteringstype definert av `draft-farley-acta-signed-receipts`.

## Referanser for produksjon

Python-koden i denne leksjonen er bevisst minimal, slik at du kan lese hver linje og forstå nøyaktig hva som skjer. I produksjon har du to alternativer:

1. **Bygg direkte på de kryptografiske primitivene.** De 50 linjene du så ovenfor, er tilstrekkelige for mange bruksområder. PyNaCl (Ed25519) og `jcs` pakken (kanonisk JSON) er velholdte og reviderte biblioteker.

2. **Bruk et produksjonsklart kvitteringsbibliotek.** Flere åpen kildekode-prosjekter implementerer det samme mønsteret med flere funksjoner (nøkkelrotasjon, batchverifisering, distribusjon av JWK Set og integrasjon med policy-motorer):
   - Signeringsprosessen bruker JCS- og signaturomfangskonvensjonene i et uavhengig IETF-utkast til Internett-standard ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), revisjon 02). Denne leksjonens flate, pedagogiske kvittering skiller seg fra utkastets `{payload, signature}` konvolutt og presenteres ikke som en implementasjon som er i samsvar med standarden. Utkastet publiserer en felles samsvarstestpakke ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) for implementasjoner som tar sikte på utkastets wire-format.
   - Microsoft Agent Governance Toolkit setter sammen kvitteringer med policybeslutninger basert på Cedar. Se veiledning 33 i dette repositoriet for et eksempel fra ende til ende.
   - De `protect-mcp` (npm) og `@veritasacta/verify` (npm) pakkene tilbyr en Node-basert implementasjon av kvitteringssignering og frakoblet verifisering, beregnet på å pakke inn en hvilken som helst MCP-server med et manipulasjonssikkert revisjonsspor. Dette inkluderer en prosess der en handling settes på pause for medsignering, og sender ut en godkjenningskvittering knyttet til handlingens sammendrag (støttet av WebAuthn i skrivebordsflyten), det samme mønsteret for godkjenningskvitteringer som i notatboken om menneskelig autorisasjon ovenfor.
   - Python-SDK-en **[nobulex](https://github.com/arian-gogani/nobulex)** Python-SDK (`pip install nobulex`) tilbyr det samme Ed25519 + JCS-signaturmønsteret i Python, med integrasjoner for LangChain og CrewAI, inkludert publiserte testvektorer for kryssvalidering og en samsvarskartlegging bidratt via [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** tilbyr et supplerende lag for håndheving av nøyaktige handlinger: frakoblet verifiserbare godkjenningskvitteringer, fastlåst WebAuthn- eller kvorumsautoritet, engangsbruk ved grensen til utføreren og en eksplisitt bane for ubestemte utfall. Rammeverksadapterne behandler en kvittering som nødvendig bevis, ikke som bevis på at en ekstern effekt inntraff.

Valget mellom å lage din egen løsning og å bruke et bibliotek gjenspeiler valget mellom å skrive ditt eget JWT-bibliotek og å bruke et testet et: begge deler er rimelige. Biblioteket sparer tid og reduserer revisjonsomfanget, mens løsningen fra bunnen av tvinger deg til å forstå hvert enkelt primitiv. Denne leksjonen lærer deg å gå fram fra bunnen av, slik at du har grunnlaget for begge valgene.

## Kunnskapstest

Test forståelsen din før du går videre til øvelsen.

**1. En kvittering signeres med agentens private Ed25519-nøkkel. Revisoren har bare den offentlige nøkkelen. Kan revisoren verifisere kvitteringen frakoblet?**

<details>
<summary>Svar</summary>

Ja, kryptografisk verifisering krever bare den offentlige nøkkelen og de signerte bytene. Revisoren
må likevel innhente og fastlåse den godkjente offentlige nøkkelen uavhengig av kvitteringen.
Det er ikke nødvendig med et nettverkskall når denne tillitskonfigurasjonen først er etablert.
</details>

**2. En angriper endrer `policy_id` feltet i en kvittering for å hevde at den ble styrt av en mer tillatende policy. Signaturen ble beregnet over den opprinnelige nyttelasten. Hva skjer under verifiseringen?**

<details>
<summary>Svar</summary>

Verifiseringen mislykkes. Signaturen ble beregnet over de kanoniske bytene til den opprinnelige nyttelasten. Endring av et hvilket som helst felt i nyttelasten endrer disse bytene, noe som gjør signaturen ugyldig. Angriperen måtte hatt den private nøkkelen for å lage en ny, gyldig signatur, men har den ikke.
</details>

**3. Hvorfor inneholder kvitteringen en `tool_args_hash` og en `result_hash` i stedet for råargumentene og resultatet?**

<details>
<summary>Svar</summary>

To grunner. For det første kan det hende at kvitteringen må arkiveres eller overføres i miljøer der det er et problem å lekke råinnholdet (personopplysninger, forretningsdata) . Hashing holder kvitteringen liten og innholdet privat; revisoren kontrollerer at hashen samsvarer med en separat lagret kopi av det faktiske innholdet. For det andre har hasher en fast størrelse. En kvittering med hasher har derfor en begrenset størrelse, uansett hvor store inndataene og utdataene var.
</details>

**4. Feltet `previous_receipt_hash` kobler hver kvittering til den foregående. Hvis en angriper i stillhet sletter én kvittering midt i en kjede, hva blir ugyldig?**

<details>
<summary>Svar</summary>

Alle kvitteringene som kom etter den slettede. Feltene deres `previous_receipt_hash` samsvarer ikke lenger med den faktiske kjeden (fordi kvitteringen de viste til, ikke lenger finnes, eller fordi kjeden nå peker på en annen forgjenger). For å skjule slettingen måtte angriperen signere alle senere kvitteringer på nytt, noe som krever utstederens private nøkkel. En ny signatur med en annen nøkkel blir avvist når den kontrolleres mot utstederens nøkkel.
</details>

**5. En kvittering verifiseres uten problemer. Beviser det at agentens handling var riktig, forsvarlig eller i samsvar med policy?**

<details>
<summary>Svar</summary>

Nei. Med en fastlåst nøkkel og kjedekontekst beviser en gyldig kvittering hvem som har signert,
at innholdet er intakt, og at den er koblet til den oppgitte forgjengeren. Den beviser IKKE at
handlingen var riktig eller ble utført, at policyen ble evaluert, at tidsstempelet er
til å stole på, eller at oppføringssettet er komplett. Dette er den viktigste avgrensningen i leksjonen.
</details>

## Praktisk øvelse

Åpne `code_samples/18-signed-receipts.ipynb` og fullfør alle fire delene:

1. **Del 1**: Signer din første kvittering og verifiser den.
2. **Del 2**: Manipuler kvitteringen og se at verifiseringen mislykkes.
3. **Del 3**: Bygg en kjede med tre kvitteringer og verifiser kjedens integritet.
4. **Del 4**: Bruk mønsteret på en agent bygget med Microsoft Agent Framework: pakk inn et verktøykall i kvitteringssignering, og verifiser deretter kvitteringen uavhengig.

**Ekstra utfordring 1:** utvid kvitteringsskjemaet med et ekstra felt du selv velger (for eksempel en forespørsels-ID for sporing), oppdater den kanoniske signeringslogikken slik at den inkluderer feltet, og bekreft at kvitteringen fortsatt kan rundturstestes gjennom verifiseringen. Endre deretter feltet etter signering og bekreft at verifiseringen mislykkes. Dette tvinger deg til å forstå hvordan hver byte i den kanoniske kodingen bidrar til signaturen.

**Ekstra utfordring 2:** Beregn SHA-256-hashen av to av kvitteringene dine sammen (ved å sette sammen de kanoniske bytene deres i en deterministisk rekkefølge) og bygg inn det resulterende sammendraget som et nytt felt i en tredje kvittering før du signerer den. Bekreft at alle tre kvitteringene fortsatt kan rundturstestes. Du har nettopp laget et inklusjonsbevis på ett trinn: Alle som har den tredje kvitteringen, kan bevise at de to første eksisterte da den ble signert, uten å måtte avsløre innholdet deres. Dette er mønsteret som kvitteringer med selektiv avsløring bruker i stor skala (Merkle-forpliktelser, RFC 6962).

## Konklusjon

Kryptografiske kvitteringer gir AI-agenter et revisjonsspor som er:

- **Uavhengig verifiserbart med fastlåst tillit**: En part med godkjente offentlige nøkler og signerte byte kan verifisere uten å være avhengig av en tjeneste.
- **Manipulasjonssikkert**: Enhver endring ugyldiggjør signaturen.
- **Portabelt**: En kvittering er en liten JSON-fil; den kan arkiveres, overføres og verifiseres hvor som helst.
- **I tråd med standarder**: bygget på Ed25519 (RFC 8032), JCS (RFC 8785)og SHA-256, som alle er utbredte primitiver.

De erstatter ikke inndatavalidering, policyhåndheving, adgangskontroll hos utføreren,
dokumentasjon av utfall, kontroller for fullstendighet eller identitetsinfrastruktur. De er et grunnlag
for disse lagene. I regulerte arbeidsflyter eller arbeidsflyter på tvers av organisasjoner gjør kvitteringer konkrete
utstederpåstander mulig å kontrollere uavhengig, med revisorens egen tillitskonfigurasjon.

Det viktigste poenget: Kvitteringer beviser at en bestemt nøkkel signerte et bestemt
innhold. Et medfølgende tidsstempel er en påstand fra signatøren, med mindre det attesteres separat av en tidsstempeltjeneste. En
kvittering beviser ikke at innholdet var sant, at en handling ble utført, eller at
oppføringssettet er komplett. Vær nøye med å holde disse skillene klare.

## Sjekkliste for produksjonssetting

Når du er klar til å gå fra denne leksjonen til å distribuere agenter som signerer kvitteringer i et faktisk miljø:

- [ ] **Flytt signeringsnøkkelen bort fra utviklerens bærbare datamaskin.** Bruk Azure Key Vault, AWS KMS eller en maskinvaresikkerhetsmodul. Den private nøkkelen som signerer kvitteringene dine, må aldri ligge i kildekontroll eller i klartekst på applikasjonsmaskiner.
- [ ] **Etabler tillit til verifikatorens nøkler.** Publiser nøkler via et JWK Set eller et register. La deretter de som stoler på utstederen, fastlåse den godkjente utstederidentiteten, nøkkelsettet og rotasjonspolicyen utenfor de enkelte kvitteringene. En nøkkel innebygd i kvitteringen alene er ikke et tillitsanker.
- [ ] **Forankre kjeden eksternt.** Skriv med jevne mellomrom den nyeste hashverdien for kjedens hode til en transparenslogg (Sigstore Rekor, en RFC 3161-tidsstempelautoritet eller et annet internt system) slik at en ekstern part kan bekrefte «denne kjeden eksisterte på dette tidspunktet».
- [ ] **Lagre kvitteringer uforanderlig.** Blob-lagring som bare tillater tillegg (Azure Storage med uforanderlighetspolicyer eller AWS S3 Object Lock) hindrer innsidere i å skrive om historikken på lagringslaget.
- [ ] **Fastsett oppbevaringstiden.** Mange regelverk krever oppbevaring i flere år. Planlegg for at antallet kvitteringer øker (hver kvittering er ~500 byte; en agent som utfører 10K kall per dag, produserer ~1,8 GB per år).
- [ ] **Dokumenter hva kvitteringer ikke dekker.** Kvitteringer beviser hvem som har signert, integritet og rekkefølge. Driftsveiledningen din bør uttrykkelig liste opp hvilke tilleggskontroller (inndatavalidering, policyhåndheving, hastighetsbegrensning og identitetsinfrastruktur) som inngår sammen med kvitteringer i styringsopplegget ditt.

### Har du flere spørsmål om sikring av AI-agenter?

Bli med i [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord) for å møte andre som lærer, delta på kontortid og få svar på spørsmålene dine om AI-agenter.

## Utover denne leksjonen

Denne leksjonen handler om signering av enkeltkvitteringer og hashkjedede sekvenser. De samme primitivene kan settes sammen til flere avanserte mønstre som du kan støte på etter hvert som styringsopplegget ditt utvikler seg:

- **Selektiv avsløring.** Når feltene i en kvittering forpliktes uavhengig av hverandre (et Merkle-tre av typen RFC 6962), kan du vise bestemte felt til bestemte revisorer og bevise at resten er uendret uten å avsløre dem. Nyttig når den samme kvitteringen må oppfylle både en omfattende revisjon (som krever fullstendighet) og personvernregler for dataminimering som GDPR (som krever at revisoren får se så lite som nødvendig).
- **Tilbakekalling av kvitteringer.** Hvis en signeringsnøkkel blir kompromittert, trenger du en måte å merke alle kvitteringer signert med den nøkkelen som ikke til å stole på fra et bestemt tidspunkt og fremover. Vanlige mønstre: kortlivede signeringsnøkler kombinert med en publisert tilbakekallingsliste, eller en transparenslogg med tilbakekallingsoppføringer.
- **Bilaterale / kvitteringer med delt signatur.** Noen implementasjoner deler den signerte nyttelasten i en del før utføring (`authorization_*`) og en del etter utføring (`result_*`) med uavhengige signaturer. Dette er nyttig når autorisasjonsbeslutningen og det observerte resultatet produseres av ulike aktører eller på ulike tidspunkter. Mønsteret kan legges til oppå kvitteringsformatet som undervises i denne leksjonen.
- **Sammensetning av nyttelast.** En kvittering forsegler hvilke byte du enn legger inn `result_hash`. Nyttelaster fra virkelige situasjoner er ofte mer innholdsrike enn resultatet av ett enkelt verktøykall: vurderinger før beslutningen (modellprediksjon, vurderte alternativer, bevis og hvor fullstendige de er, risikonivå, ansvarskjede og resultat av kontrollpunkt) kan alle inngå i nyttelasten og forsegles av én enkelt kvittering. Dette holder kvitteringsformatet minimalt, samtidig som nyttelastskjemaer kan utvikle seg fra fagområde til fagområde.
- **Samsvar mellom implementasjoner.** Flere uavhengige implementasjoner av det samme kvitteringsformatet (Python, TypeScript, Rust, Go) kryssverifiseres mot felles testvektorer. Hvis du lager din egen implementasjon, bekrefter validering mot publiserte vektorer at den er kompatibel på wire-nivå.
- **Overgang til postkvantekryptografi.** Ed25519 er utbredt i dag, men er ikke kvantesikker. En `alg` merkelapp alene er ikke en overgang: En profil må definere ML-DSA-nøkkelkoding, kanoniske signerte byte, verifisering, policy for parter som stoler på signaturen, motstand mot nedgradering og overgangssemantikk. Planlegg og test en overgang med doble signaturer mot felles vektorer før du hevder at løsningen er kompatibel.

## Flere ressurser

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">IETF-utkast til Internett-standard: Signerte beslutningskvitteringer for tilgangskontroll mellom maskiner</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Ansvarlig AI for Microsoft Foundry</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Digital signaturalgoritme med Edwards-kurver (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: Kanoniseringsskjema for JSON (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: Sertifikattransparens</a> (Merkle-trekonstruksjon brukt av kvitteringer med selektiv avsløring)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, veiledning 33: Frakoblet verifiserbare beslutningskvitteringer</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Testvektorer for samsvar mellom implementasjoner</a> for kvitteringsformatet som brukes i denne leksjonen (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">PyNaCl-dokumentasjon</a> (Ed25519 i Python)

## Forrige leksjon

[Opprette lokale AI-agenter](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->