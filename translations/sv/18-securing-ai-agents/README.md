[Se lektionsvideon: Skydda AI-agenter med kryptografiska kvittenser](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Lektionsvideo och miniatyrbild läggs till av Microsofts innehållsteam efter sammanfogning, enligt mönstret för lektion 14 / 15.)_

# Skydda AI-agenter med kryptografiska kvittenser

## Introduktion

Den här lektionen behandlar:

- Varför granskningsspår för AI-agenter är viktiga för efterlevnad, felsökning och förtroende.
- Vad en kryptografisk kvittens är och hur den skiljer sig från en osignerad loggrad.
- Hur man skapar en signerad kvittens för ett verktygsanrop från en agent i vanlig Python.
- Hur man verifierar en kvittens offline och upptäcker manipulering.
- Hur man kedjar kvittenser så att det bryter kedjan om en kvittens tas bort eller flyttas.
- Vad kvittenser bevisar och vad de uttryckligen inte bevisar.

## Lärandemål

När du har slutfört den här lektionen kan du:

- Identifiera de felmoder som motiverar kryptografisk proveniens för agentåtgärder.
- Skapa en Ed25519-signerad kvittens för en kanonisk JSON-nyttolast.
- Verifiera en kvittens självständigt med enbart signerarens offentliga nyckel.
- Upptäcka manipulering genom att köra verifieringen igen på en ändrad kvittens.
- Bygga en hashkedjad sekvens av kvittenser och förklara varför kedjan är viktig.
- Känna igen gränsen mellan vad kvittenser bevisar (attribuering, integritet, ordning) och vad de inte bevisar (åtgärdens korrekthet, policyföljsamhetens riktighet).

## Problemet: agentens granskningsspår

Föreställ dig att du har distribuerat en AI-agent för Contoso Travel. Agenten läser kundförfrågningar, anropar ett flyg-API för att söka efter alternativ och bokar platser åt kunden. Förra kvartalet hanterade agenten 50 000 bokningar.

I dag dyker en revisor upp. Hen ställer en enkel fråga: "Visa mig vad agenten har gjort."

Du lämnar över loggfilerna. Revisorn tittar på dem och ställer den svårare frågan: "Hur vet jag att de här loggarna inte har redigerats?"

Det här är problemet med granskningsspår. De flesta agentdistributioner förlitar sig i dag på:

- **Applikationsloggar**: skrivs av agenten själv och kan redigeras av alla med åtkomst till filsystemet.
- **Molnloggtjänster**: manipulationssäkra på plattformsnivå, men bara om revisorn litar på plattformsoperatören.
- **Databastransaktionsloggar**: väl lämpade för databasändringar, men inte för godtyckliga verktygsanrop.

Ingen av dessa kan besvara revisorns fråga utan att kräva att revisorn litar på någon (dig, din molnleverantör, din databasleverantör). För internt bruk är den tilliten ofta acceptabel. För reglerade arbetsbelastningar (finans, hälso- och sjukvård, allt som omfattas av EU:s AI-förordning) är den inte det.

Kryptografiska kvittenser begränsar problemet genom att göra ett signerat uttalande oberoende
verifierbart. Revisorn behöver fortfarande ett skäl utanför bandet att lita på signeringsnyckeln och
den komponent som skapade uttalandet. En inbäddad nyckel bevisar intern konsekvens,
inte utfärdarens identitet eller var verkställigheten sker.

## Vad är en kryptografisk kvittens?

En kvittens är ett JSON-objekt som dokumenterar vad en agent gjorde, signerat med en digital signatur.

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

1. **Signaturen**. Kvittensen signeras av agentens gateway med en privat Ed25519-nyckel. Alla med motsvarande offentliga nyckel kan verifiera signaturen offline. En förlitande part måste låsa fast den nyckeln eller hämta den från ett betrott register utanför kvittensen. Manipulering av något signerat fält gör signaturen ogiltig.

2. **Kanonisk kodning**. Före signering serialiseras kvittensen med JSON Canonicalization Scheme (JCS, RFC 8785). Detta säkerställer att två implementationer som skapar samma logiska kvittens ger identisk utdata på bytenivå. Utan kanonisering skulle olika JSON-serialiserare skapa olika signaturer för samma innehåll.

3. **Hashkedjning**. Fältet `previous_receipt_hash` länkar varje kvittens till den föregående. Om en kvittens tas bort eller flyttas bryts den presenterade sekvensen. För att upptäcka trunkering eller en omskrivning som signeraren själv har gjort krävs också en fastlåst aktuell kedjeände, en oberoende bevittnad kontrollpunkt eller ett autentiserat åtagande för en sluten population.

Tillsammans ger dessa egenskaper tre garantier:

- **Attribuering till en nyckel**: den här nyckeln signerade det här innehållet. Organisatorisk eller mänsklig identitet kräver en betrodd nyckelkoppling.
- **Integritet**: innehållet har inte ändrats sedan det signerades.
- **Ordning inom den verifierade sekvensen**: den här kvittensen länkar till den föregående.

## Skapa en kvittens i Python

Du behöver inget särskilt bibliotek för att skapa en kvittens. De kryptografiska primitiverna är allmänt tillgängliga och logiken ryms på några dussin rader Python.

De praktiska övningarna i `code_samples/18-signed-receipts.ipynb` går igenom hela flödet. Den versionshanterade `code_samples/18-signed-receipts.execution-receipt.json` registrerar den exakta hashkoden för anteckningsboken, Python-miljön, antalet celler och kontrollerna från den senaste rena körningen utan att ändra lektionens sparade utdata. Sammanfattningsversionen:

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

Det är hela signeringsflödet. Övningarna i anteckningsboken går igenom varje steg.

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

Funktionen tar en kvittens och utfärdarens offentliga nyckel och returnerar `True` om signaturen är giltig och `False` annars, även om indata är felaktiga. Inget nätverksanrop och ingen verifieringstjänst behövs: när du väl har utfärdarens nyckel sker verifieringen helt lokalt och offline. Det som fortfarande krävs är nyckeln, hämtad någon annanstans än från själva kvittensen.

För att se manipulering upptäckas i praktiken går anteckningsboken igenom:

1. Skapa en giltig kvittens och bekräfta att den verifieras.
2. Ändra en byte i fältet `tool_args_hash`.
3. Kör verifieringen igen och se att den misslyckas.
4. Manipulera igen, men signera den här gången på nytt med en nyckel som angriparen har genererat och bädda in nyckeln i kvittensen.

Steg 4 är värt att fundera över. Kvittensen är internt konsekvent: dess signatur är äkta för dess innehåll och för nyckeln den innehåller, så den verifieras mot nyckeln inuti den. Den misslyckas bara när den kontrolleras mot utfärdarens verkliga nyckel. Steg 2 och 3 fångar en angripare som inte bemödade sig med att signera på nytt; steg 4 fångar den som gjorde det.

Det här är den praktiska demonstrationen av att kvittenser avslöjar manipulering: varje ändring av ett signerat fält bryter signaturen, förutsatt att du verifierar mot en nyckel som angriparen inte har tillhandahållit. Själva objektet `signature` ligger utanför de signerade byten, och därför måste nyckeln du verifierar mot komma från någon annanstans än från kvittensen.

## Kedja kvittenser för agenter med flera steg

En signerad kvittens skyddar en enskild åtgärd. En kedja av kvittenser skyddar en sekvens.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Varje kvittens registrerar hashen för den föregående kvittensen. För att i tysthet ta bort kvittens 2 måste en angripare antingen:

- Ändra fältet `previous_receipt_hash` i kvittens 3 (vilket bryter kvittens 3:s signatur), ELLER
- Förfalska en ny signatur för en ändrad kvittens 3 (vilket kräver agentens privata nyckel).

Om den privata nyckeln finns i ett hårdvarunyckelvalv och verifierare kontrollerar varje kvittens mot utfärdarens offentliga nyckel, som hämtats oberoende (en publicerad JWK Set eller ett fastlåst konfigurationsvärde), kan ingen av attackerna genomföras utan att upptäckas. Det räcker inte att publicera nyckeln inuti varje kvittens: en angripare kan signera på nytt med sin egen nyckel och bädda in den i stället, vilket är testfixtur `04_resigned_receipt.json`.

Anteckningsboken går igenom:

1. Bygga en kedja med tre kvittenser.
2. Verifiera att varje kvittens `previous_receipt_hash` matchar den faktiska hashen för den föregående kvittensen.
3. Manipulera en kvittens i mitten och se att kedjan bryts precis där.

Så här skapar du ett granskningsspår som en extern revisor kan verifiera med sina
egna fastlåsta utfärdarnycklar och kontrollpunkter för kedjan, utan att lita på ditt ändringsbara logglager.

## Vad kvittenser bevisar (och inte bevisar)

Det här är den viktigaste delen av lektionen. Kvittenser är kraftfulla, men deras kraft har tydliga gränser.

**Kvittenser bevisar tre saker:**

1. **Attribuering**: en specifik nyckel signerade en specifik nyttolast.
2. **Integritet**: nyttolasten har inte ändrats sedan den signerades.
3. **Ordning inom en presenterad, verifierad sekvens**: den här kvittensen länkar till den föregående.

**Kvittenser bevisar INTE:**

1. **Korrekthet**: att agentens åtgärd var rätt. En kvittens kan signeras lika korrekt för ett felaktigt svar som för ett rätt svar.
2. **Efterlevnad av policy**: att policyn som refereras i `policy_id` faktiskt utvärderades, eller att den skulle ha tillåtit åtgärden om den hade kontrollerats. Kvittensen registrerar vad som påstods, inte vad som verkställdes.
3. **Identitet utöver nyckeln**: kvittensen säger "den här nyckeln signerade det här innehållet". Den säger inte "den här människan godkände detta". Att koppla en nyckel till en person eller organisation kräver separat identitetsinfrastruktur (en katalog, ett register över offentliga nycklar och så vidare).
4. **Indatas sanningsenlighet**: om agenten får en manipulerad prompt och agerar utifrån den, registrerar kvittensen åtgärden korrekt. Kvittenser kommer efter indata-validering och ersätter den inte.
5. **Utförande eller effekt i den verkliga världen**: en kvittens efter ett anrop registrerar vad dess utfärdare hävdar har hänt. För att bevisa att något togs emot eller stämma av en extern effekt krävs bevis från den faktiska exekveraren eller leverantörsgränsen.
6. **Fullständighet**: en saknad kvittens kan betyda att åtgärden blockerades, utelämnades, förlorades eller inte instrumenterades. Frånvaro blir bevis först inom en autentiserad sluten population.
7. **Betrodd tid**: en signerad tidsstämpel bevisar att signeraren angav det värdet, inte att värdet var korrekt. Betrodd tid kräver en separat tidsauktoritet eller en bevittnad kontrollpunkt.

**Nyckeln i kvittensen är inte nyckeln du verifierar med.** Detta följer av punkt 3, och det är det enda stället där skillnaden måste ändra din kod, inte bara din förståelse. `public_key` i exemplet ovan finns där för att göra exemplet fristående. En verifierare får aldrig lita på den. Vem som helst kan ta en kvittens, ändra den, signera den med en nyckel de har genererat och bädda in den nyckeln; resultatet verifieras perfekt mot sig självt. Det är testfixtur `04_resigned_receipt.json` i `sample_receipts/`, och det är därför `verify_receipt` ovan tar nyckeln som ett argument i stället för att läsa den ur kvittensen. Hämta utfärdarens nyckel oberoende, från JWK Set i produktionschecklistan nedan eller en annan förankring som du låste fast i förväg, och verifiera mot den. En signatur som kontrolleras med en nyckel som kom i samma kuvert bevisar bara att kuvertet är internt konsekvent.

Den här gränsen är viktig av två skäl:

- Den visar vad kvittenser är användbara till: att göra agentbeteenden granskningsbara och manipulationssäkra, även över organisationsgränser.
- Den visar vilka ytterligare lager du fortfarande behöver: indatavalidering (lektion 6), policytillämpning (som behandlas kort nedan) och identitetsinfrastruktur (utanför den här lektionens omfattning).

Ett vanligt misstag är att anta att "vi har kvittenser" betyder "vi har styrning". Så är det inte. Kvittenser är en grund. Styrning är systemet du bygger ovanpå den.

## Knyta en godkännares signatur till den exakta åtgärden

Punkt 3 ovan förtjänar en egen del: en åtgärdskvittens säger "den här nyckeln signerade det här innehållet", aldrig "en människa godkände detta". För åtgärder med hög risk (återbetalningar, raderingar, banköverföringar) kan en separat godkännarsignatur knytas till den exakta åtgärden. Att koppla den nyckeln till en människa och kontrollera att en människa var närvarande är fortsatt separata ansvarsområden.

Uppföljningsanteckningsboken `code_samples/human-authorization-receipts.ipynb` lägger till en andra typ av kvittens, `human.approval.v1`, med samma kuvertstruktur som lektionens kvittenser (en typad nyttolast signerad med Ed25519 över sina kanoniska JCS-bytes, med objektet `signature` utanför de signerade byten). En godkännarnyckel signerar **hela den kanoniska åtgärden och dess digest**; en agentnyckel signerar ett påstående som innehåller **samma åtgärdsdigest** och en `parent_approval_ref`, `receipt_hash` för godkännandet, samma konvention som `previous_receipt_hash` i kedjan du byggde ovan. En `verify_chain` går igenom båda artefakterna med **separata fastlåsta nyckelregister** (godkännarnycklar respektive agentnycklar), så kodvägen delas men auktoriteterna gör det aldrig.

Egenskapen detta ger, uttryckt noggrant: *den fastlåsta godkännarnyckeln signerade den här exakta
åtgärden, och agentnyckeln signerade senare ett uttalande som innehöll samma åtgärdsdigest.*
Det är användbara bevis, men det är inte i sig ett bevis på att åtgärden utfördes. För att
styra utförandet måste det exakta godkännandet också reserveras och förbrukas en gång vid
den faktiska exekveringsgränsen; okända resultat från leverantören måste förbli okända i stället för att
blindt försökas igen. Anteckningsbokens vägransfixturer testar kvittenslagret:

- manipulering, förväxlad ställföreträdare, förfalskade nycklar på båda sidor och felaktiga indata;
- **inaktuell auktoritet**: en signatur som fortfarande verifieras, men ändå avvisas eftersom policyversionen har ändrats, godkännarnyckeln har tagits bort från det fastlåsta registret eller godkännandet har löpt ut före den angivna verifieringstidpunkten;
- **digest-substitution**: en giltigt signerad åtgärdskvittens som pekar på ett *verkligt* godkännande som gäller en *annan* kanonisk åtgärd.

Varje fel avvisas med en egen orsak, så en revisor som läser ett avslag kan se om auktoriteten blivit inaktuell eller om den angivna åtgärden ändrats. Verifieringen är skrivskyddad och kan upprepas: den förbrukar inte godkännandet och anropar inte någon leverantör. En separat exekverare behöver varaktigt, atomärt återuppspelningsskydd och uttryckliga utfall för framgång, fel och obestämd status. Kvittensen för mänskligt godkännande är en pedagogisk sammansättning definierad av den här lektionen, inte en kvittentyp som definieras av `draft-farley-acta-signed-receipts`.

## Produktionsreferenser

Python-koden i den här lektionen är avsiktligt minimal så att du kan läsa varje rad och förstå exakt vad som händer. I produktion har du två alternativ:

1. **Bygg direkt på de kryptografiska primitiven.** De 50 raderna du såg ovan räcker för många användningsområden. PyNaCl (Ed25519) och paketet `jcs` (kanonisk JSON) är välunderhållna och granskade bibliotek.

2. **Använd ett bibliotek för produktionskvitton.** Flera projekt med öppen källkod implementerar samma mönster med ytterligare funktioner (nyckelrotation, batchverifiering, distribution av JWK Set, integrering med policymotorer):
   - Signeringspipen använder JCS- och signaturomfångskonventionerna i ett oberoende IETF Internet-Draft ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), revision 02). Den platta utbildningskvittomodellen i den här lektionen skiljer sig från utkastets `{payload, signature}`-omslag och presenteras inte som en konform implementering. Utkastet publicerar en gemensam konformitetstestsvit ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) för implementeringar som riktar in sig på dess trådformat.
   - Microsoft Agent Governance Toolkit kombinerar kvitton med Cedar-baserade policybeslut; se Tutorial 33 i det arkivet för ett exempel från början till slut.
   - Paketen `protect-mcp` (npm) och `@veritasacta/verify` (npm) tillhandahåller en Node-baserad implementering av kvittosignering och offlineverifiering, avsedd för att omsluta valfri MCP-server med ett manipuleringsdetekterande granskningsspår, inklusive ett väntande flöde för medsignering där en pausad åtgärd utfärdar ett godkännandekvitto knutet till åtgärdens digest (med WebAuthn i skrivbordsflödet), samma mönster för godkännandekvitton som i den mänskliga auktoriseringsanteckningsboken ovan.
   - Python-SDK:t **[nobulex](https://github.com/arian-gogani/nobulex)** (`pip install nobulex`) tillhandahåller samma Ed25519 + JCS-signeringsmönster i Python med LangChain- och CrewAI-integreringar, inklusive publicerade testvektorer för korsvalidering och en efterlevnadsmappning som bidragits via [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** tillhandahåller ett kompletterande lager för exakt åtgärdskontroll: offlineverifierbara godkännandekvitton, fastlåst WebAuthn- eller kvorumauktoritet, engångsanvändning vid exekveringsgränsen och en uttrycklig väg för obestämt utfall. Dess ramverksadaptrar behandlar ett kvitto som nödvändigt bevismaterial, inte som bevis för att en extern effekt inträffade.

Valet mellan att bygga en egen lösning och att använda ett bibliotek motsvarar valet mellan att skriva ett eget JWT-bibliotek och att använda ett testat sådant: båda alternativen är rimliga; biblioteket sparar tid och minskar granskningsytan; att bygga från grunden tvingar dig att förstå varje primitiv. Den här lektionen lär ut vägen från grunden så att du har grunden för båda alternativen.

## Kunskapstest

Testa din förståelse innan du går vidare till övningen.

**1. Ett kvitto signeras med agentens privata Ed25519-nyckel. Granskaren har bara den publika nyckeln. Kan granskaren verifiera kvittot offline?**

<details>
<summary>Svar</summary>

Ja, kryptografisk verifiering kräver bara den publika nyckeln och de signerade byten. Granskaren
måste fortfarande skaffa och låsa fast den godtagna publika nyckeln oberoende av kvittot.
När den tillitskonfigurationen väl har upprättats krävs inget nätverksanrop.
</details>

**2. En angripare ändrar fältet `policy_id` i ett kvitto för att hävda att det styrdes av en mer tillåtande policy. Signaturen beräknades över den ursprungliga nyttolasten. Vad händer vid verifieringen?**

<details>
<summary>Svar</summary>

Verifieringen misslyckas. Signaturen beräknades över de kanoniska byten för den ursprungliga nyttolasten; om något fält i nyttolasten ändras förändras dessa byte, vilket gör signaturen ogiltig. Angriparen skulle behöva den privata nyckeln för att skapa en ny giltig signatur, men den har angriparen inte.
</details>

**3. Varför innehåller kvittot ett `tool_args_hash` och ett `result_hash` i stället för råargumenten och resultatet?**

<details>
<summary>Svar</summary>

Två skäl. För det första kan kvittot behöva arkiveras eller överföras i miljöer där det är problematiskt att röja råinnehållet (personuppgifter, företagsdata). Hashning gör kvittot litet och innehållet privat; granskaren verifierar att hashen stämmer med en separat lagrad kopia av det faktiska innehållet. För det andra har hashar en fast storlek; ett kvitto med hashar har en begränsad storlek oavsett hur stora indata och utdata var.
</details>

**4. Fältet `previous_receipt_hash` länkar varje kvitto till dess föregångare. Om en angripare i hemlighet raderar ett kvitto mitt i en kedja, vad blir ogiltigt?**

<details>
<summary>Svar</summary>

Alla kvitton som kom efter det raderade. Deras fält `previous_receipt_hash` stämmer inte längre med den faktiska kedjan (eftersom kvittot de hänvisade till inte längre finns, eller eftersom kedjan nu pekar på en annan föregångare). För att dölja raderingen skulle angriparen behöva signera om alla efterföljande kvitton, vilket kräver utfärdarens privata nyckel. En omsignering med någon annan nyckel misslyckas när den kontrolleras mot utfärdarens nyckel.
</details>

**5. Ett kvitto verifieras utan problem. Bevisar det att agentens åtgärd var korrekt, sund eller förenlig med policy?**

<details>
<summary>Svar</summary>

Nej. Med en fastlåst nyckel och kedjekontext bevisar ett giltigt kvitto signaturattribuering,
innehållsintegritet och en länk till den angivna föregångaren. Det bevisar INTE att
åtgärden var korrekt eller utfördes, att policyn utvärderades, att tidsstämpeln är
tillförlitlig eller att registeruppsättningen är fullständig. Detta är den viktigaste begränsningen i lektionen.
</details>

## Övning

Öppna `code_samples/18-signed-receipts.ipynb` och slutför alla fyra avsnitten:

1. **Avsnitt 1**: Signera ditt första kvitto och verifiera det.
2. **Avsnitt 2**: Manipulera kvittot och se att verifieringen misslyckas.
3. **Avsnitt 3**: Bygg en kedja med tre kvitton och verifiera kedjans integritet.
4. **Avsnitt 4**: Tillämpa mönstret på en agent byggd med Microsoft Agent Framework: omslut ett verktygsanrop med kvittosignering och verifiera sedan kvittot oberoende.

**Utmaning 1:** utöka kvittoschemat med ett eget fält (till exempel ett begärande-ID för spårning), uppdatera den kanoniska signeringslogiken så att fältet ingår och bekräfta att kvittot fortfarande kan verifieras efter en tur-och-retur. Ändra sedan fältet efter signeringen och bekräfta att verifieringen misslyckas. Det här tvingar dig att förstå hur varje byte i den kanoniska kodningen bidrar till signaturen.

**Utmaning 2:** SHA-256-hasha två av dina kvitton tillsammans (sammanfoga deras kanoniska byte i en deterministisk ordning) och bädda in den resulterande digesten som ett nytt fält i ett tredje kvitto innan du signerar det. Verifiera att alla tre kvitton fortfarande kan verifieras efter en tur-och-retur. Du har just byggt ett inklusionsbevis i ett steg: alla som har det tredje kvittot kan bevisa att de två första fanns när det signerades, utan att behöva röja innehållet. Det här är mönstret som kvitton med selektivt röjande använder i stor skala (Merkle-åtaganden, RFC 6962).

## Slutsats

Kryptografiska kvitton ger AI-agenter ett granskningsspår som är:

- **Oberoende verifierbart med fastlåst tillit**: en part med godtagna publika nycklar och signerade byte kan verifiera utan att vara beroende av en tjänst.
- **Manipuleringsdetekterande**: varje ändring gör signaturen ogiltig.
- **Portabelt**: ett kvitto är en liten JSON-fil; det kan arkiveras, överföras och verifieras var som helst.
- **I linje med standarder**: byggt på Ed25519 (RFC 8032), JCS (RFC 8785) och SHA-256, som alla är vitt spridda primitiver.

De ersätter inte indatavalidering, policytillämpning, godkännande vid exekvering,
utfallsbevis, fullständighetskontroller eller identitetsinfrastruktur. De utgör grunden
för dessa lager. I reglerade arbetsflöden eller arbetsflöden mellan flera organisationer gör kvitton specifika
utfärdaruttalanden oberoende kontrollerbara med granskarens egen tillitskonfiguration.

Den viktigaste lärdomen: kvitton bevisar att en viss nyckel signerade ett visst
innehåll. En medföljande tidsstämpel är ett påstående från signeraren, om den inte tidsattesteras separat. Ett
kvitto bevisar inte att innehållet var sant, att en åtgärd utfördes eller att
registeruppsättningen är fullständig. Håll isär de här skillnaderna.

## Produktionschecklista

När du är redo att gå från den här lektionen till att driftsätta kvittosignerade agenter i en verklig miljö:

- [ ] **Flytta bort signeringsnyckeln från utvecklarens bärbara dator.** Använd Azure Key Vault, AWS KMS eller en hårdvarusäkerhetsmodul. Den privata nyckel som signerar dina kvitton får aldrig finnas i källkodshanteringen eller i klartext på applikationsmaskiner.
- [ ] **Upprätta tillit till verifieringsnycklar.** Publicera nycklar via ett JWK Set eller ett register och låt sedan förlitande parter låsa fast den godtagna utfärdaridentiteten, nyckeluppsättningen och rotationspolicyn utanför enskilda kvitton. En nyckel i själva kvittot är inte i sig en tillitsankare.
- [ ] **Förankra kedjan externt.** Skriv regelbundet den senaste kedjehuvudhashen till en transparenslogg (Sigstore Rekor, en tidsstämplingsauktoritet enligt RFC 3161 eller ett andra internt system) så att en extern part kan bekräfta ”den här kedjan fanns vid den här tidpunkten”.
- [ ] **Lagra kvitton oföränderligt.** Lägg endast till i bloblagring (Azure Storage med oföränderlighetspolicyer, AWS S3 Object Lock) för att förhindra att en insider skriver om historiken på lagringslagret.
- [ ] **Bestäm lagringstiden.** Många regelverk kräver lagring i flera år. Planera för att antalet kvitton växer (varje kvitto är cirka 500 byte; en agent som gör 10K anrop per dag producerar cirka 1,8 GB per år).
- [ ] **Dokumentera vad kvitton inte täcker.** Kvitton bevisar attribuering, integritet och ordning. Din körhandbok bör uttryckligen ange vilka ytterligare kontroller (indatavalidering, policytillämpning, hastighetsbegränsning, identitetsinfrastruktur) som kompletterar kvitton i din styrningsmodell.

### Har du fler frågor om hur man säkrar AI-agenter?

Gå med i [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord) för att träffa andra som lär sig, delta i frågestunder och få svar på dina frågor om AI-agenter.

## Bortom den här lektionen

Den här lektionen behandlar signering av enskilda kvitton och hashkedjade sekvenser. Samma primitiver kan kombineras till flera mer avancerade mönster som du kan stöta på när din styrningsmodell mognar:

- **Selektivt röjande.** När ett kvittos fält åtagas separat (Merkle-träd enligt RFC 6962) kan du visa specifika fält för specifika granskare och bevisa att resten är oförändrat utan att avslöja dem. Användbart när samma kvitto måste uppfylla både en omfattande granskning (som kräver fullständighet) och regler för dataminimering, som GDPR (som kräver att granskaren bara får se det som är nödvändigt).
- **Återkallande av kvitton.** Om en signeringsnyckel komprometteras behöver du ett sätt att markera alla kvitton som signerats med den nyckeln som otillförlitliga från och med en viss tidpunkt. Standardmönster: kortlivade signeringsnycklar och en publicerad återkallandelista, eller en transparenslogg med återkallandeposter.
- **Bilaterala kvitton/kvitton med delad signatur.** Vissa implementeringar delar upp den signerade nyttolasten i halvor före exekvering (`authorization_*`) och efter exekvering (`result_*`) med oberoende signaturer. Det är användbart när auktoriseringsbeslutet och det observerade resultatet skapas av olika aktörer eller vid olika tidpunkter. Detta kan kombineras med kvittoformatet som lärs ut i den här lektionen.
- **Sammansättning av nyttolast.** Ett kvitto förseglar vilka byte som helst som du lägger i `result_hash`. Verkliga nyttolaster är ofta rikare än ett enda verktygsanropsresultat: resonemang före beslutet (modellens förutsägelse, övervägda alternativ, bevis och deras fullständighet, riskläge, ansvarskedja, grindutfall) kan alla finnas i nyttolasten och förseglas av ett enda kvitto. Det håller kvittoformatet minimalt samtidigt som nyttolastscheman kan utvecklas inom respektive domän.
- **Konformitet mellan implementeringar.** Flera oberoende implementeringar av samma kvittoformat (Python, TypeScript, Rust, Go) korsverifieras mot gemensamma testvektorer. Om du bygger en egen implementering bekräftar validering mot publicerade vektorer kompatibilitet på trådnivå.
- **Migrering till postkvantumkryptografi.** Ed25519 används i stor utsträckning i dag men är inte kvantresistent. En `alg`-etikett är inte i sig en migrering: en profil måste definiera ML-DSA-nyckelkodning, kanoniska signerade byte, verifiering, förlitande parts policy, nedgraderingsskydd och övergångssemantik. Planera och testa en övergång med dubbla signaturer mot gemensamma vektorer innan du gör utfästelser om kompatibilitet.

## Ytterligare resurser

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">IETF Internet-Draft: signerade beslutsintyg för åtkomstkontroll mellan maskiner</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Ansvarsfull AI för Microsoft Foundry</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: digital signaturalgoritm med Edwardskurvor (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: kanoniseringsschema för JSON (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: certifikattransparens</a> (Merkle-trädkonstruktion som används av kvitton med selektivt röjande)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, Tutorial 33: offlineverifierbara beslutsintyg</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Konformitetstestvektorer för flera implementeringar</a> för kvittoformatet som används i den här lektionen (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">PyNaCl-dokumentation</a> (Ed25519 i Python)

## Föregående lektion

[Skapa lokala AI-agenter](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->