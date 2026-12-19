[Se lektionsvideon: Skydda AI-agenter med kryptografiska kvittenser](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Lektionsvideo och miniatyrbild läggs till av Microsofts innehållsteam efter sammanslagningen, i enlighet med lektion 14 / 15-mönstret.)_

# Skydda AI-agenter med kryptografiska kvittenser

## Introduktion

Den här lektionen går igenom:

- Varför granskningsspår för AI-agenter är viktiga för efterlevnad, felsökning och förtroende.
- Vad en kryptografisk kvittens är och hur den skiljer sig från en osignerad loggrad.
- Hur man skapar en signerad kvittens för ett verktygsanrop från en agent i vanlig Python.
- Hur man verifierar en kvittens offline och upptäcker manipulering.
- Hur man kedjar ihop kvittenser så att kedjan bryts om en kvittens tas bort eller flyttas.
- Vad kvittenser bevisar och vad de uttryckligen inte bevisar.

## Lärandemål

När du har slutfört den här lektionen kan du:

- Identifiera de fellägen som motiverar kryptografisk proveniens för agentåtgärder.
- Skapa en Ed25519-signerad kvittens över en kanonisk JSON-payload.
- Verifiera en kvittens oberoende med enbart signerarens offentliga nyckel.
- Upptäcka manipulering genom att köra verifieringen igen på en ändrad kvittens.
- Skapa en hashkedjad sekvens av kvittenser och förklara varför kedjan är viktig.
- Känna igen gränsen mellan vad kvittenser bevisar (attribuering, integritet, ordning) och vad de inte bevisar (åtgärdens korrekthet, policyns sundhet).

## Problemet: agentens granskningsspår

Föreställ dig att du har driftsatt en AI-agent för Contoso Travel. Agenten läser kundförfrågningar, anropar ett flyg-API för att hitta alternativ och bokar platser åt kunden. Förra kvartalet hanterade agenten 50 000 bokningar.

I dag kommer en revisor. Hen ställer en enkel fråga: ”Visa mig vad agenten gjorde.”

Du lämnar över dina loggfiler. Revisorn tittar på dem och ställer den svårare frågan: ”Hur vet jag att loggarna inte har redigerats?”

Det här är problemet med granskningsspår. De flesta agentdriftsättningar förlitar sig i dag på:

- **Applikationsloggar**: som agenten själv skriver och som alla med åtkomst till filsystemet kan redigera.
- **Molnloggtjänster**: som är manipuleringssäkra på plattformsnivå, men bara om revisorn litar på plattformsoperatören.
- **Databastransaktionsloggar**: som lämpar sig väl för databasändringar, men inte för godtyckliga verktygsanrop.

Inget av detta kan besvara revisorns fråga utan att revisorn måste lita på någon (dig, din molnleverantör, din databasleverantör). För internt bruk är det förtroendet ofta acceptabelt. För reglerade arbetsbelastningar (finans, sjukvård, allt som omfattas av EU:s AI-förordning)är det inte acceptabelt.

Kryptografiska kvittenser begränsar problemet genom att göra ett signerat påstående oberoende
verifierbart. Revisorn behöver fortfarande ett skäl utanför bandet för att lita på signeringsnyckeln och
komponenten som skapade påståendet. En inbäddad nyckel bevisar intern konsistens,
inte utfärdarens identitet eller var verkställigheten sker.

## Vad är en kryptografisk kvittens?

En kvittens är ett JSON-objekt som registrerar vad en agent gjorde och är signerat med en digital signatur.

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

En minimal kvittens ser ut så här:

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

Tre egenskaper gör jobbet:

1. **Signaturen**. Kvittensen signeras av agentens gateway med en privat Ed25519-nyckel. Alla som har motsvarande offentliga nyckel kan verifiera signaturen offline. En part som förlitar sig på signaturen måste fästa den nyckeln eller hämta den från ett betrott register utanför kvittensen. Manipulering av ett signerat fält gör signaturen ogiltig.

2. **Kanonisk kodning**. Före signering serialiseras kvittensen med JSON Canonicalization Scheme (JCS, RFC 8785). Det säkerställer att två implementationer som producerar samma logiska kvittens ger identisk byteutdata. Utan kanonisering skulle olika JSON-serialiserare skapa olika signaturer för samma innehåll.

3. **Hashkedjning**. Fältet `previous_receipt_hash` länkar varje kvittens till den föregående. Om en kvittens tas bort eller flyttas bryts den presenterade sekvensen. För att upptäcka trunkering eller en omskrivning som signeraren kontrollerar krävs också en fäst aktuell kedjeände, en oberoende bevittnad kontrollpunkt eller ett autentiserat åtagande för en sluten mängd.

Tillsammans ger dessa egenskaper tre garantier:

- **Attribuering till en nyckel**: den här nyckeln signerade det här innehållet. Organisatorisk eller mänsklig identitet kräver en betrodd koppling till nyckeln.
- **Integritet**: innehållet har inte ändrats sedan signeringen.
- **Ordning inom den verifierade sekvensen**: den här kvittensen länkar till den föregående.

## Skapa en kvittens i Python

Du behöver inget särskilt bibliotek för att skapa en kvittens. De kryptografiska primitiverna är brett tillgängliga och logiken ryms på några dussin Python-rader.

De praktiska övningarna i `code_samples/18-signed-receipts.ipynb` går igenom hela flödet. Den versionshanterade `code_samples/18-signed-receipts.execution-receipt.json` registrerar den exakta notebook-hashen, Python-miljön, cellantalet och kontrollerna från den senaste felfria körningen utan att ändra lektionens sparade utdata. Sammanfattningen:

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

Det är hela signeringskedjan. Övningarna i notebooken går igenom varje steg.

## Verifiera en kvittens och upptäcka manipulering

Verifiering är den omvända operationen:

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

Den här funktionen tar en kvittens och utfärdarens offentliga nyckel och returnerar `True` om signaturen är giltig och `False` annars, även om indata är felaktiga. Inget nätverksanrop och ingen verifieringstjänst behövs: när du väl har utfärdarens nyckel sker verifieringen helt lokalt och offline. Det som fortfarande krävs är själva nyckeln, hämtad någon annanstans ifrån än från kvittensen.

För att se hur upptäckt av manipulering fungerar går notebooken igenom följande:

1. Skapa en giltig kvittens och bekräfta att den verifieras.
2. Ändra en byte i fältet `tool_args_hash` .
3. Köra verifieringen igen och se att den misslyckas.
4. Manipulera igen, men den här gången signera på nytt med en nyckel som angriparen har skapat och bädda in nyckeln i kvittensen.

Steg 4 är värt att stanna upp vid. Den kvittensen är internt konsekvent: signaturen är äkta för dess innehåll och för nyckeln den innehåller, så den verifieras mot nyckeln i kvittensen. Den misslyckas endast när den kontrolleras mot utfärdarens riktiga nyckel. Steg 2 och 3 fångar en angripare som inte brydde sig om att signera på nytt; steg 4 fångar den som gjorde det.

Det här är den praktiska demonstrationen av att kvittenser avslöjar manipulering: varje ändring av ett signerat fält bryter signaturen, förutsatt att du verifierar mot en nyckel som angriparen inte har tillhandahållit. Själva `signature` objektet ligger utanför de signerade byten, vilket är anledningen till att nyckeln du verifierar mot måste komma någon annanstans ifrån än från kvittensen.

## Kedja kvittenser för agenter med flera steg

En enda signerad kvittens skyddar en åtgärd. En kedja av kvittenser skyddar en sekvens.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Varje kvittens registrerar hashen för den föregående kvittensen. För att i tysthet ta bort kvittens 2 skulle en angripare behöva antingen:

- Ändra fältet i kvittens 3 `previous_receipt_hash` ; (detta bryter signaturen för kvittens 3), ELLER
- Förfalska en ny signatur för en ändrad kvittens 3 (kräver agentens privata nyckel).

Om den privata nyckeln finns i ett maskinvarubaserat nyckelvalv och verifierare kontrollerar varje kvittens mot utfärdarens offentliga nyckel, som hämtats oberoende (en publicerad JWK Set eller ett fäst konfigurationsvärde), är ingen av attackerna genomförbar utan att upptäckas. Det räcker inte att publicera nyckeln i varje kvittens: en angripare kan signera på nytt med sin egen nyckel och bädda in den i stället, vilket är en fixture `04_resigned_receipt.json`.

Notebooken går igenom följande:

1. Skapa en kedja med tre kvittenser.
2. Verifiera att varje kvittens `previous_receipt_hash` stämmer överens med den faktiska hashen för den föregående kvittensen.
3. Manipulera en kvittens mitt i kedjan och se att kedjan bryts exakt där.

Så här skapar du ett granskningsspår som en extern revisor kan verifiera med hjälp av sina
egna fästa utfärdarnycklar och kedjekontrollpunkter, utan att lita på ditt ändringsbara logglager.

## Vad kvittenser bevisar (och inte bevisar)

Det här är den viktigaste delen av lektionen. Kvittenser är kraftfulla, men deras kraft är begränsad.

**Kvittenser bevisar tre saker:**

1. **Attribuering**: en specifik nyckel signerade en specifik payload.
2. **Integritet**: payloaden har inte ändrats sedan signeringen.
3. **Ordning inom en presenterad, verifierad sekvens**: den här kvittensen länkar till den föregående.

**Kvittenser bevisar INTE:**

1. **Korrekthet**: att agentens åtgärd var rätt åtgärd. En kvittens kan signeras för ett felaktigt svar lika enkelt som för ett korrekt svar.
2. **Efterlevnad av policy**: att policyn som refereras i `policy_id` faktiskt utvärderades, eller att den skulle ha tillåtit åtgärden om den hade kontrollerats. Kvittensen registrerar vad som påstods, inte vad som verkställdes.
3. **Identitet utöver nyckeln**: kvittensen säger ”den här nyckeln signerade det här innehållet”. Den säger inte ”den här personen godkände det här”. Att koppla en nyckel till en person eller organisation kräver separat identitetsinfrastruktur (en katalog, ett register över offentliga nycklar osv.).
4. **Indata är sanningsenliga**: om agenten får en manipulerad prompt och agerar utifrån den registrerar kvittensen åtgärden korrekt. Kvittenser kommer efter validering av indata och ersätter den inte.
5. **Körning eller effekt i verkligheten**: en kvittens efter ett anrop registrerar vad dess utfärdare påstår sig ha gjort. För att bevisa att åtgärden togs emot eller stämma av en extern effekt krävs bevis från den faktiska exekveraren eller leverantörsgränsen.
6. **Fullständighet**: en saknad kvittens kan betyda att åtgärden blockerades, utelämnades, förlorades eller inte instrumenterades. Frånvaro blir bevis först inom en autentiserad sluten mängd.
7. **Betrodd tid**: en signerad tidsstämpel bevisar att signeraren angav det värdet, inte att värdet var korrekt. Betrodd tid kräver en separat tidsauktoritet eller en bevittnad kontrollpunkt.

**Nyckeln i kvittensen är inte nyckeln du verifierar med.** Detta följer av punkt 3, och det är det enda stället där skillnaden måste påverka din kod och inte bara din förståelse. Nyckeln `public_key` i exemplet ovan finns där för att exemplet ska vara fristående. En verifierare får aldrig lita på den. Vem som helst kan ta en kvittens, ändra den, signera den med en nyckel de har skapat och bädda in den nyckeln; resultatet verifieras perfekt mot sig självt. Det är en fixture `04_resigned_receipt.json` i `sample_receipts/`, och det är därför `verify_receipt` ovan tar nyckeln som ett argument i stället för att läsa den från kvittensen. Hämta utfärdarens nyckel oberoende, från JWK Set i produktionschecklistan nedan eller en annan förankring som du har fäst i förväg, och verifiera mot den. En signatur som kontrolleras med en nyckel som kom i samma kuvert bevisar bara att kuvertet är internt konsekvent.

Den här gränsdragningen är viktig av två skäl:

- Den visar vad kvittenser är användbara för: att göra agentbeteende granskningsbart och manipuleringssäkert, även mellan organisationer.
- Den visar vilka ytterligare lager du fortfarande behöver: validering av indata (Lektion 6), policytillämpning (som behandlas kort nedan)och identitetsinfrastruktur (ligger utanför den här lektionens omfattning).

Ett vanligt misstag är att anta att ”vi har kvittenser” betyder ”vi har styrning”. Så är det inte. Kvittenser är en grund. Styrning är systemet du bygger ovanpå den.

## Koppla en godkännares signatur till den exakta åtgärden

Punkt 3 ovan förtjänar ett eget avsnitt: en åtgärdskvittens säger ”den här nyckeln signerade det här innehållet”, aldrig ”en människa godkände det här”. För åtgärder med hög risk (återbetalningar, raderingar, banköverföringar), kan en separat godkännarsignatur kopplas till den exakta åtgärden. Att koppla nyckeln till en människa och kontrollera att människan var närvarande är fortfarande separata ansvarsområden.

Den efterföljande notebooken `code_samples/human-authorization-receipts.ipynb` lägger till en andra typ av kvittens, `human.approval.v1`, med samma kuvertstruktur som lektionens kvittenser (en typad payload signerad med Ed25519 över dess kanoniska JCS-bytes, med `signature` objektet utanför de signerade byten). En godkännarnyckel signerar **hela den kanoniska åtgärden och dess digest**; en agentnyckel signerar ett påstående som innehåller **samma åtgärdsdigest** och en `parent_approval_ref`, godkännandets `receipt_hash` , enligt samma konvention som `previous_receipt_hash` i kedjan du byggde ovan. En `verify_chain` går igenom båda artefakterna med hjälp av **separata fästa nyckelregister** (godkännarnycklar kontra agentnycklar), så kodvägen är gemensam men auktoriteterna är aldrig desamma.

Den egenskap detta ger, noggrant uttryckt: *den fästa godkännarnyckeln signerade exakt den här
åtgärden, och agentnyckeln signerade senare ett påstående som innehöll samma åtgärdsdigest.*
Det är användbara bevis, men i sig är det inte ett bevis på att åtgärden utfördes. För att
styra utförandet måste det exakta godkännandet också reserveras och förbrukas en gång vid
den faktiska exekveringsgränsen; okända utfall från leverantören måste förbli okända i stället för att
blint försöka igen. Notebookens testfixturer för avvisning testar kvittenslagerkedjan:

- manipulering, förväxlad ställföreträdare, förfalskade nycklar på båda sidor och felaktiga indata;
- **inaktuell auktoritet**: en signatur som fortfarande verifieras, men ändå avvisas eftersom policyversionen har ändrats, godkännarnyckeln har tagits bort från det fästa registret eller godkännandet hade löpt ut vid den angivna verifieringstiden;
- **digestsubstitution**: en giltigt signerad åtgärdskvittens som pekar på ett *äkta* godkännande som binder en *annan* kanonisk åtgärd.

Varje fel avvisas med en särskild orsak, så en revisor som läser ett avvisande kan avgöra om auktoriteten blivit inaktuell eller om den påstådda åtgärden ändrats. Verifieringen är skrivskyddad och kan upprepas: den förbrukar inte godkännandet och anropar ingen leverantör. En separat exekverare behöver beständigt, atomiskt skydd mot återspelning och uttryckliga utfall för lyckat, misslyckat och obestämt. Kvittensen för mänskligt godkännande är en pedagogisk sammansättning som definieras i den här lektionen, inte en kvittentyp som definieras av `draft-farley-acta-signed-receipts`.

## Produktionsreferenser

Python-koden i den här lektionen är avsiktligt minimal, så att du kan läsa varje rad och förstå exakt vad som händer. I produktionsmiljö har du två alternativ:

1. **Bygg direkt på de kryptografiska primitiven.** De 50 raderna du såg ovan räcker för många användningsområden. PyNaCl (Ed25519) och `jcs` paketet (kanonisk JSON) är väl underhållna och granskade bibliotek.

2. **Använd ett produktionsbibliotek för kvitton.** Flera projekt med öppen källkod implementerar samma mönster med ytterligare funktioner (nyckelrotation, batchverifiering, distribution av JWK Set och integration med policyhanterare):
   - Signeringsflödet följer JCS-konventionerna och konventionerna för signaturomfång i ett fristående IETF-utkast ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), revision 02). Den här lektionens platta utbildningskvitto skiljer sig från utkastets `{payload, signature}` kuvert och presenteras inte som en konform implementation. Utkastet publicerar en gemensam testsvit för konformitet ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) för implementationer som riktar sig till dess trådformat.
   - Microsoft Agent Governance Toolkit kombinerar kvitton med policybeslut baserade på Cedar; se handledning 33 i det arkivet för ett komplett exempel.
   - Paketet `protect-mcp` (npm) och `@veritasacta/verify` (npm) paketen erbjuder en Node-baserad implementation för signering av kvitton och offlineverifiering, avsedd för att omsluta valfri MCP-server med ett manipulationssäkert granskningsspår, inklusive ett flöde där en åtgärd hålls kvar för medsignering och en pausad åtgärd avger ett godkännandekvitto kopplat till åtgärdens digest (med WebAuthn-stöd i skrivbordsflödet), samma mönster för godkännandekvitton som i anteckningsboken om mänskligt godkännande ovan.
   - SDK:t **[nobulex](https://github.com/arian-gogani/nobulex)** för Python (`pip install nobulex`) erbjuder samma signeringsmönster med Ed25519 + JCS i Python och integrationer med LangChain och CrewAI, inklusive publicerade testvektorer för korsvalidering och en efterlevnadsmappning som bidragits via [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** erbjuder ett kompletterande lager för verkställighet av exakta åtgärder: offlineverifierbara godkännandekvitton, fastställd WebAuthn- eller kvorumauktoritet, engångsanvändning vid exekveringsgränsen och en uttrycklig väg för obestämbara utfall. Dess ramverksadaptrar behandlar ett kvitto som nödvändigt underlag, inte som bevis för att en extern effekt har inträffat.

Valet mellan att bygga själv och att använda ett bibliotek motsvarar valet mellan att skriva ett eget JWT-bibliotek och att använda ett testat sådant: båda alternativen är rimliga; biblioteket sparar tid och minskar granskningsytan; att börja från grunden tvingar dig att förstå varje primitiv. Den här lektionen lär ut vägen från grunden så att du får en grund för båda valen.

## Kunskapskontroll

Testa dina kunskaper innan du går vidare till övningen.

**1. Ett kvitto signeras med agentens privata Ed25519-nyckel. Granskaren har endast den offentliga nyckeln. Kan granskaren verifiera kvittot offline?**

<details>
<summary>Svar</summary>

Ja, kryptografisk verifiering kräver endast den offentliga nyckeln och de signerade byten. Granskaren
måste ändå skaffa och fästa den godtagna offentliga nyckeln oberoende av kvittot.
Ingen nätverksbegäran krävs när den tillitskonfigurationen väl har upprättats.
</details>

**2. En angripare ändrar `policy_id` fältet i ett kvitto för att hävda att det styrdes av en mer tillåtande policy. Signaturen gällde den ursprungliga nyttolasten. Vad händer vid verifieringen?**

<details>
<summary>Svar</summary>

Verifieringen misslyckas. Signaturen beräknades över den ursprungliga nyttolastens kanoniska byte; om något fält i nyttolasten ändras ändras dessa byte, vilket gör signaturen ogiltig. Angriparen skulle behöva den privata nyckeln för att skapa en ny giltig signatur, men har inte tillgång till den.
</details>

**3. Varför innehåller kvittot en `tool_args_hash` och en `result_hash` i stället för de råa argumenten och resultatet?**

<details>
<summary>Svar</summary>

Två skäl. För det första kan kvittot behöva arkiveras eller överföras i miljöer där det är problematiskt att läcka det råa innehållet (personligt identifierbar information, affärsdata) . Hashning gör kvittot litet och innehållet privat; granskaren verifierar att hashen matchar en separat lagrad kopia av det faktiska innehållet. För det andra har hashvärden en fast storlek; ett kvitto med hashvärden har en begränsad storlek oavsett hur stora indata och utdata var.
</details>

**4. `previous_receipt_hash` fältet länkar varje kvitto till dess föregångare. Om en angripare i hemlighet tar bort ett kvitto mitt i en kedja, vad blir då ogiltigt?**

<details>
<summary>Svar</summary>

Alla kvitton som följde efter det borttagna. Deras `previous_receipt_hash` fält matchar inte längre den faktiska kedjan (eftersom kvittot de hänvisade till inte längre finns, eller eftersom kedjan nu pekar på en annan föregångare). För att dölja borttagningen skulle angriparen behöva signera om alla senare kvitton, vilket kräver utfärdarens privata nyckel. En omsignering med någon annan nyckel misslyckas när den kontrolleras mot utfärdarens nyckel.
</details>

**5. Ett kvitto verifieras utan problem. Bevisar det att agentens åtgärd var korrekt, välgrundad eller förenlig med policyn?**

<details>
<summary>Svar</summary>

Nej. Med en fastställd nyckel och kedjekontext bevisar ett giltigt kvitto signaturattribuering,
innehållsintegritet och en länk till den angivna föregångaren. Det bevisar INTE att
åtgärden var korrekt eller utfördes, att policyn utvärderades, att tidsstämpeln är
tillförlitlig eller att postuppsättningen är komplett. Detta är den viktigaste avgränsningen i lektionen.
</details>

## Övning

Öppna `code_samples/18-signed-receipts.ipynb` och slutför alla fyra avsnitt:

1. **Avsnitt 1**: Signera ditt första kvitto och verifiera det.
2. **Avsnitt 2**: Manipulera kvittot och se att verifieringen misslyckas.
3. **Avsnitt 3**: Bygg en kedja med tre kvitton och verifiera kedjans integritet.
4. **Avsnitt 4**: Tillämpa mönstret på en agent byggd med Microsoft Agent Framework: omslut ett verktygsanrop med kvittosignering och verifiera sedan kvittot oberoende.

**Utmaning 1:** utöka kvittoschemat med ett valfritt fält (till exempel ett begärande-ID för spårning), uppdatera den kanoniska signeringslogiken så att fältet inkluderas och bekräfta att kvittot fortfarande kan skickas genom verifieringen och tillbaka utan ändringar. Ändra sedan fältet efter signeringen och bekräfta att verifieringen misslyckas. Då måste du förstå hur varje byte i den kanoniska kodningen bidrar till signaturen.

**Utmaning 2:** beräkna SHA-256-hashen av två av dina kvitton tillsammans (genom att sammanfoga deras kanoniska byte i en deterministisk ordning) och bädda in den resulterande digesten som ett nytt fält i ett tredje kvitto innan du signerar det. Verifiera att alla tre kvitton fortfarande kan skickas genom verifieringen och tillbaka utan ändringar. Du har just byggt ett inklusionsbevis i ett steg: alla som har det tredje kvittot kan bevisa att de två första fanns när det signerades, utan att behöva avslöja deras innehåll. Detta är mönstret som kvitton med selektivt utlämnande använder i stor skala (Merkle-åtaganden, RFC 6962).

## Slutsats

Kryptografiska kvitton ger AI-agenter ett granskningsspår som är:

- **Oberoende verifierbart med fastställd tillit**: en part med godtagna offentliga nycklar och signerade byte kan verifiera utan beroende av en tjänst.
- **Manipulationssäkert**: varje ändring gör signaturen ogiltig.
- **Portabelt**: ett kvitto är en liten JSON-fil; det kan arkiveras, överföras och verifieras var som helst.
- **I linje med standarder**: byggt på Ed25519 (RFC 8032), JCS (RFC 8785)och SHA-256, alla allmänt använda primitiver.

De ersätter inte indatavalidering, policyverkställighet, godkännande vid exekvering,
utfallsunderlag, fullständighetskontroller eller identitetsinfrastruktur. De utgör grunden
för dessa lager. I reglerade arbetsflöden eller arbetsflöden mellan flera organisationer gör kvitton specifika
utfärdaruttalanden oberoende verifierbara utifrån granskarens egen tillitskonfiguration.

Det viktigaste att komma ihåg: kvitton bevisar att en viss nyckel signerade ett visst
innehåll. En medföljande tidsstämpel är ett påstående från signeraren, såvida den inte separat tidsattesteras. Ett
kvitto bevisar inte att innehållet var sant, att en åtgärd utfördes eller att
postuppsättningen är komplett. Håll fast vid dessa skillnader.

## Checklista för produktionsmiljö

När du är redo att gå från den här lektionen till att distribuera kvittosignerade agenter i en verklig miljö:

- [ ] **Flytta signeringsnyckeln från utvecklarens bärbara dator.** Använd Azure Key Vault, AWS KMS eller en hårdvarusäkerhetsmodul. Den privata nyckel som signerar dina kvitton får aldrig finnas i källkodskontroll eller i klartext på applikationsdatorer.
- [ ] **Etablera tillit till verifieringsnycklar.** Publicera nycklar via ett JWK Set eller register och låt sedan förlitande parter fastställa godkänd utfärdaridentitet, nyckeluppsättning och rotationspolicy utanför enskilda kvitton. En nyckel som anges direkt i kvittot är inte i sig en tillitsankare.
- [ ] **Förankra kedjan externt.** Skriv regelbundet den senaste hashvärdet för kedjehuvudet till en transparenslogg (Sigstore Rekor, en RFC 3161-tidsstämplingsauktoritet eller ett andra internt system) så att en extern part kan bekräfta ”den här kedjan fanns vid den här tidpunkten”.
- [ ] **Lagra kvitton oföränderligt.** Skrivskyddad objektlagring (Azure Storage med oföränderlighetspolicyer, AWS S3 Object Lock) hindrar en insider från att skriva om historiken på lagringslagret.
- [ ] **Bestäm lagringstiden.** Många efterlevnadsregelverk kräver lagring i flera år. Planera för att kvitton samlas på hög (varje kvitto är ~500 byte; en agent som gör 10 000 anrop per dag producerar ~1,8 GB per år).
- [ ] **Dokumentera vad kvitton inte täcker.** Kvitton bevisar attribuering, integritet och ordningsföljd. Din driftshandbok bör uttryckligen lista vilka ytterligare kontroller (indatavalidering, policyverkställighet, hastighetsbegränsning och identitetsinfrastruktur) som ingår i din styrningsmodell vid sidan av kvitton.

### Har du fler frågor om hur man säkrar AI-agenter?

Gå med i [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord) för att träffa andra som lär sig, delta i öppna frågestunder och få svar på dina frågor om AI-agenter.

## Bortom den här lektionen

Den här lektionen behandlar signering av enskilda kvitton och hashkedjade sekvenser. Samma primitiver kan kombineras till flera mer avancerade mönster som du kan stöta på när din styrningsmodell mognar:

- **Selektivt utlämnande.** När ett kvittos fält förankras oberoende (med ett Merkle-träd enligt RFC 6962), kan du visa utvalda fält för specifika granskare och bevisa att resten är oförändrat utan att avslöja dem. Användbart när samma kvitto måste uppfylla både en omfattande granskning (som kräver fullständighet) och dataminimeringsregler som GDPR (som kräver att granskaren bara får se det som är nödvändigt).
- **Återkallande av kvitton.** Om en signeringsnyckel komprometteras behöver du ett sätt att markera alla kvitton som signerats med den nyckeln som otillförlitliga från en viss tidpunkt och framåt. Standardmönster: kortlivade signeringsnycklar tillsammans med en publicerad återkallningslista, eller en transparenslogg med återkallningsposter.
- **Bilaterala / kvitton med delad signatur.** Vissa implementationer delar upp den signerade nyttolasten i en del före körning (`authorization_*`) och en efter körning (`result_*`) med oberoende signaturer, vilket är användbart när auktoriseringsbeslutet och det observerade resultatet skapas av olika aktörer eller vid olika tidpunkter. Detta kan läggas till ovanpå kvittoformatet som lärs ut i den här lektionen.
- **Sammansättning av nyttolast.** Ett kvitto förseglar de byte du lägger in `result_hash`. Verkliga nyttolaster är ofta mer innehållsrika än resultatet av ett enda verktygsanrop: resonemang före beslut (modellprediktion, övervägda alternativ, underlag och dess fullständighet, riskläge, ansvarskedja, grindutfall) kan alla ingå i nyttolasten och förseglas av ett enda kvitto. Det håller kvittoformatet minimalt och låter samtidigt nyttolastscheman utvecklas för olika domäner.
- **Konformitet mellan implementationer.** Flera oberoende implementationer av samma kvittoformat (Python, TypeScript, Rust, Go) korsverifierar mot gemensamma testvektorer. Om du bygger en egen implementation bekräftar validering mot publicerade vektorer att den är kompatibel på trådnivå.
- **Övergång till postkvantumkryptografi.** Ed25519 används brett i dag men är inte kvantresistent. En `alg` etikett räcker inte för en övergång: en profil måste definiera ML-DSA-nyckelkodning, kanoniska signerade byte, verifiering, policy för förlitande parter, skydd mot nedgradering och övergångssemantik. Planera och testa en övergång med dubbla signaturer mot gemensamma vektorer innan du gör anspråk på kompatibilitet.

## Ytterligare resurser

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">IETF-utkast: Signed Decision Receipts for Machine-to-Machine Access Control</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Ansvarsfull AI för Microsoft Foundry</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Digital signaturalgoritm med Edwards-kurvor (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: JSON-kanoniseringsschema (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: Certifikattransparens</a> (Merkle-trädskonstruktion som används av kvitton med selektivt utlämnande)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, handledning 33: Offlineverifierbara beslutsunderlag</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Testvektorer för konformitet mellan implementationer</a> för kvittoformatet som används i den här lektionen (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">PyNaCl-dokumentation</a> (Ed25519 i Python)

## Föregående lektion

[Skapa lokala AI-agenter](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->