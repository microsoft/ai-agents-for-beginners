[Bekijk de lesvideo: AI-agents beveiligen met cryptografische ontvangstbewijzen](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(De lesvideo en miniatuurafbeelding worden na het mergen toegevoegd door het Microsoft-contentteam, overeenkomstig les 14 / 15-patroon.)_

# AI-agents beveiligen met cryptografische ontvangstbewijzen

## Inleiding

In deze les komen de volgende onderwerpen aan bod:

- Waarom audittrails voor AI-agents belangrijk zijn voor naleving, foutopsporing en vertrouwen.
- Wat een cryptografisch ontvangstbewijs is en hoe het verschilt van een niet-ondertekende logregel.
- Hoe je in gewone Python een ondertekend ontvangstbewijs maakt voor een toolaanroep van een agent.
- Hoe je een ontvangstbewijs offline verifieert en manipulatie detecteert.
- Hoe je ontvangstbewijzen aan elkaar koppelt, zodat het verwijderen of verplaatsen van een ontvangstbewijs de keten verbreekt.
- Wat ontvangstbewijzen bewijzen en wat ze uitdrukkelijk niet bewijzen.

## Leerdoelen

Na afloop van deze les weet je hoe je:

- De foutscenario's herkent die cryptografische herkomstregistratie voor acties van agents noodzakelijk maken.
- Een met Ed25519 ondertekend ontvangstbewijs maakt op basis van een canonieke JSON-payload.
- Een ontvangstbewijs onafhankelijk verifieert met alleen de openbare sleutel van de ondertekenaar.
- Manipulatie detecteert door de verificatie opnieuw uit te voeren op een gewijzigd ontvangstbewijs.
- Een hashgekoppelde reeks ontvangstbewijzen opbouwt en uitlegt waarom de keten belangrijk is.
- De grens herkent tussen wat ontvangstbewijzen bewijzen (toeschrijving, integriteit, volgorde) en wat ze niet bewijzen (juistheid van de actie, deugdelijkheid van het beleid).

## Het probleem: het auditspoor van je agent

Stel dat je een AI-agent hebt ingezet voor Contoso Travel. De agent leest verzoeken van klanten, roept een vluchten-API aan om opties op te zoeken en boekt namens de klant stoelen. Vorig kwartaal verwerkte de agent 50.000 boekingen.

Vandaag komt er een auditor langs. Die stelt een eenvoudige vraag: "Laat me zien wat je agent heeft gedaan."

Je overhandigt je logbestanden. De auditor bekijkt ze en stelt de moeilijkere vraag: "Hoe weet ik dat deze logs niet zijn bewerkt?"

Dit is het audittrailprobleem. De meeste implementaties van agents vertrouwen tegenwoordig op:

- **Applicatielogs**: geschreven door de agent zelf en bewerkbaar voor iedereen met toegang tot het bestandssysteem.
- **Cloudlogservices**: manipulatiebestendig op platformniveau, maar alleen als de auditor de platformbeheerder vertrouwt.
- **Databasetransactielogs**: geschikt voor databasewijzigingen, maar niet voor willekeurige toolaanroepen.

Geen van deze opties kan de vraag van de auditor beantwoorden zonder dat de auditor iemand moet vertrouwen (jou, je cloudprovider, je databaseleverancier). Voor intern gebruik is dat vertrouwen vaak aanvaardbaar. Voor gereguleerde werklasten (financiën, gezondheidszorg, alles waarop de EU AI Act van toepassing is), is dat niet het geval.

Cryptografische ontvangstbewijzen verkleinen dit probleem doordat ze een ondertekende verklaring onafhankelijk
verifieerbaar maken. De auditor heeft nog steeds een reden buiten het ontvangstbewijs nodig om de ondertekeningssleutel en
het onderdeel dat de verklaring heeft geproduceerd te vertrouwen. Een ingesloten sleutel bewijst interne consistentie,
niet de identiteit van de uitgever of de plaats waar de handhaving plaatsvindt.

## Wat is een cryptografisch ontvangstbewijs?

Een ontvangstbewijs is een JSON-object dat vastlegt wat een agent heeft gedaan en met een digitale handtekening is ondertekend.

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

Een minimaal ontvangstbewijs ziet er als volgt uit:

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

Drie eigenschappen doen het werk:

1. **De handtekening**. Het ontvangstbewijs wordt ondertekend door de gateway van de agent met een privésleutel van Ed25519. Iedereen met de bijbehorende openbare sleutel kan de handtekening offline verifiëren. Een partij die op het ontvangstbewijs vertrouwt, moet die sleutel vastleggen of deze ophalen uit een vertrouwd register buiten het ontvangstbewijs. Manipulatie van een ondertekend veld maakt de handtekening ongeldig.

2. **Canonieke codering**. Voordat het ontvangstbewijs wordt ondertekend, wordt het geserialiseerd met het JSON Canonicalization Scheme (JCS, RFC 8785). Zo produceren twee implementaties die hetzelfde logische ontvangstbewijs maken, byte voor byte dezelfde uitvoer. Zonder canonicalisatie zouden verschillende JSON-serialisatoren voor dezelfde inhoud verschillende handtekeningen produceren.

3. **Hashketening**. Het `previous_receipt_hash` veld koppelt elk ontvangstbewijs aan het voorgaande. Het verwijderen of verplaatsen van een ontvangstbewijs verbreekt de gepresenteerde reeks. Voor het detecteren van afkapping of een door de ondertekenaar beheerde herschrijving is ook een vastgelegde huidige ketenkop, een onafhankelijk getuigd controlepunt of een geauthenticeerde toezegging over een gesloten populatie nodig.

Samen bieden deze eigenschappen drie garanties:

- **Toeschrijving aan een sleutel**: deze sleutel heeft deze inhoud ondertekend. Voor een organisatorische of menselijke identiteit is een vertrouwde koppeling aan een sleutel nodig.
- **Integriteit**: de inhoud is sinds de ondertekening niet gewijzigd.
- **Volgorde binnen de geverifieerde reeks**: dit ontvangstbewijs verwijst naar dat voorgaande ontvangstbewijs.

## Een ontvangstbewijs maken in Python

Je hebt geen speciale bibliotheek nodig om een ontvangstbewijs te maken. De cryptografische basisfuncties zijn breed beschikbaar en de logica beslaat slechts enkele tientallen regels Python.

De praktische oefeningen in `code_samples/18-signed-receipts.ipynb` leiden je door de volledige stroom. De versiebeheerbare `code_samples/18-signed-receipts.execution-receipt.json` legt de exacte notebookhash, de Python-omgeving, het aantal cellen en de controles van de meest recente geslaagde uitvoering vast, zonder de opgeslagen uitvoer van de les te wijzigen. De samenvatting:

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

Dat is de volledige ondertekeningspijplijn. De oefeningen in de notebook lopen elke stap door.

## Een ontvangstbewijs verifiëren en manipulatie detecteren

Verificatie is de omgekeerde bewerking:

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

Deze functie neemt een ontvangstbewijs en de openbare sleutel van de uitgever en retourneert `True` als de handtekening geldig is en `False` anders, ook wanneer de invoer onjuist is opgemaakt. Er is geen netwerkverzoek en geen verificatieservice nodig: zodra je de sleutel van de uitgever hebt, verloopt de verificatie volledig lokaal en offline. Je hebt die sleutel uiteraard wel nodig, en die moet ergens anders vandaan komen dan uit het ontvangstbewijs zelf.

Om manipulatie in de praktijk te zien, doorloopt de notebook de volgende stappen:

1. Een geldig ontvangstbewijs maken en bevestigen dat de verificatie slaagt.
2. Eén byte wijzigen van het `tool_args_hash` veld.
3. De verificatie opnieuw uitvoeren en zien dat deze mislukt.
4. Opnieuw manipuleren, maar dit keer opnieuw ondertekenen met een sleutel die de aanvaller zelf heeft gegenereerd en die sleutel in het ontvangstbewijs opnemen.

Bij stap 4 is het de moeite waard even stil te staan. Dat ontvangstbewijs is intern consistent: de handtekening is echt voor de inhoud en de sleutel die het bevat, dus de verificatie met de ingesloten sleutel slaagt. De verificatie mislukt alleen wanneer je de echte sleutel van de uitgever gebruikt. Met stap 2 en 3 ontdek je een aanvaller die niet opnieuw heeft ondertekend; met stap 4 ontdek je degene die dat wel heeft gedaan.

Dit is de praktische demonstratie dat ontvangstbewijzen manipulatie aantoonbaar maken: elke wijziging aan een ondertekend veld verbreekt de handtekening, mits je verifieert met een sleutel die niet door de aanvaller is aangeleverd. Het `signature` object zelf maakt geen deel uit van de ondertekende bytes. Daarom moet de sleutel waarmee je verifieert ergens anders vandaan komen dan uit het ontvangstbewijs.

## Ontvangstbewijzen koppelen voor agents met meerdere stappen

Eén ondertekend ontvangstbewijs beschermt één actie. Een keten van ontvangstbewijzen beschermt een reeks.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Elk ontvangstbewijs bevat de hash van het voorgaande ontvangstbewijs. Om ontvangstbewijs 2 ongemerkt te verwijderen, moet een aanvaller het volgende doen:

- Het veld van ontvangstbewijs 3 `previous_receipt_hash` wijzigen (waardoor de handtekening van ontvangstbewijs 3 ongeldig wordt), OF
- Een nieuwe handtekening maken voor een gewijzigd ontvangstbewijs 3 (hiervoor is de privésleutel van de agent nodig).

Als de privésleutel in een hardwarematige sleutelkluis staat en verificateurs elk ontvangstbewijs controleren met de openbare sleutel van de uitgever, die ze onafhankelijk hebben verkregen (bijvoorbeeld uit een gepubliceerde JWK Set of een vastgelegde configuratiewaarde), is geen van beide aanvallen uitvoerbaar zonder detectie. De sleutel in elk ontvangstbewijs opnemen is niet genoeg: een aanvaller kan opnieuw ondertekenen met een eigen sleutel en die in plaats daarvan opnemen; dat is een testfixture `04_resigned_receipt.json`.

De notebook doorloopt de volgende stappen:

1. Een keten van drie ontvangstbewijzen opbouwen.
2. Controleren of de `previous_receipt_hash` van elk ontvangstbewijs overeenkomt met de werkelijke hash van het voorgaande ontvangstbewijs.
3. Eén ontvangstbewijs midden in de keten manipuleren en zien dat de keten precies op dat punt wordt verbroken.

Zo maak je een auditspoor dat een externe auditor kan verifiëren met diens
eigen vastgelegde uitgeverssleutels en controlepunten voor de keten, zonder je wijzigbare logopslag te vertrouwen.

## Wat ontvangstbewijzen bewijzen (en wat ze niet bewijzen)

Dit is het belangrijkste onderdeel van deze les. Ontvangstbewijzen zijn krachtig, maar hun mogelijkheden zijn begrensd.

**Ontvangstbewijzen bewijzen drie dingen:**

1. **Toeschrijving**: een specifieke sleutel heeft een specifieke payload ondertekend.
2. **Integriteit**: de payload is sinds de ondertekening niet gewijzigd.
3. **Volgorde binnen een gepresenteerde, geverifieerde reeks**: dit ontvangstbewijs verwijst naar dat voorgaande ontvangstbewijs.

**Ontvangstbewijzen bewijzen NIET:**

1. **Juistheid**: dat de actie van de agent de juiste actie was. Een ontvangstbewijs kan net zo gemakkelijk worden ondertekend voor een fout antwoord als voor een juist antwoord.
2. **Naleving van beleid**: dat het beleid waarnaar wordt verwezen in `policy_id` daadwerkelijk is geëvalueerd, of dat het deze actie zou hebben toegestaan als het was gecontroleerd. Het ontvangstbewijs legt vast wat werd beweerd, niet wat werd afgedwongen.
3. **Identiteit die verder gaat dan de sleutel**: het ontvangstbewijs zegt: "deze sleutel heeft deze inhoud ondertekend". Het zegt niet: "deze persoon heeft dit goedgekeurd". Om een sleutel aan een persoon of organisatie te koppelen, is afzonderlijke identiteitsinfrastructuur nodig (zoals een directory, een openbaar-sleutelregister, enzovoort.).
4. **Waarheidsgetrouwheid van invoer**: als de agent een gemanipuleerde prompt ontvangt en daarop handelt, legt het ontvangstbewijs die actie getrouw vast. Ontvangstbewijzen komen na invoervalidatie en zijn geen vervanging daarvan.
5. **Uitvoering of effect in de echte wereld**: een ontvangstbewijs na een aanroep legt vast wat de uitgever ervan beweert dat er is gebeurd. Om aan te tonen dat iets is toegelaten of om een extern effect te verzoenen, is bewijs nodig van de daadwerkelijke uitvoerder of de grens van de provider.
6. **Volledigheid**: het ontbreken van een ontvangstbewijs kan betekenen dat een actie is geblokkeerd, weggelaten, verloren gegaan of niet van instrumentatie is voorzien. Afwezigheid vormt alleen bewijs binnen een geauthenticeerde, gesloten populatie.
7. **Vertrouwde tijd**: een ondertekend tijdstempel bewijst dat de ondertekenaar die waarde heeft opgegeven, niet dat de waarde juist was. Voor vertrouwde tijd is een afzonderlijke tijdsautoriteit of een getuigd controlepunt nodig.

**De sleutel in het ontvangstbewijs is niet de sleutel waarmee je verifieert.** Dit volgt uit punt 3, en hier moet dit onderscheid je code veranderen, niet alleen je inzicht. De `public_key` in het bovenstaande voorbeeld zorgt ervoor dat het voorbeeld op zichzelf volledig is. Een verificateur mag die nooit vertrouwen. Iedereen kan een ontvangstbewijs nemen, het wijzigen, ondertekenen met een zelf gegenereerde sleutel en die sleutel erin opnemen; het resultaat verifieert perfect tegen zichzelf. Dat is een testfixture `04_resigned_receipt.json` in `sample_receipts/`, en daarom `verify_receipt` neemt het bovenstaande de sleutel als argument aan in plaats van die uit het ontvangstbewijs te lezen. Verkrijg de sleutel van de uitgever onafhankelijk, bijvoorbeeld uit de JWK Set in de productiechecklist hieronder of via een andere vooraf vastgelegde vertrouwensanker, en verifieer daarmee. Een handtekening die wordt gecontroleerd met een sleutel die in dezelfde envelop is meegeleverd, bewijst alleen dat de envelop intern consistent is.

Deze grens is om twee redenen belangrijk:

- Zo weet je waarvoor ontvangstbewijzen nuttig zijn: ze maken het gedrag van agents controleerbaar en aantoonbaar manipulatiebestendig, ook over organisatiegrenzen heen.
- Zo weet je welke aanvullende lagen je nog nodig hebt: invoervalidatie (Les 6), beleidsafdwinging (hieronder kort besproken)en identiteitsinfrastructuur (valt buiten het bereik van deze les).

Een veelgemaakte fout is denken dat "we hebben ontvangstbewijzen" betekent dat "we onder governance vallen". Dat is niet zo. Ontvangstbewijzen vormen een basis. Governance is het systeem dat je daarop bouwt.

## De handtekening van een goedkeurder koppelen aan de exacte actie

Punt 3 hierboven verdient een eigen onderdeel: een actieontvangstbewijs zegt "deze sleutel heeft deze inhoud ondertekend", nooit "een mens heeft dit goedgekeurd". Voor acties met een hoog risico (terugbetalingen, verwijderingen, bankoverschrijvingen), kan een afzonderlijke handtekening van een goedkeurder de exacte actie vastleggen. Het koppelen van die sleutel aan een mens en het controleren of die persoon aanwezig was, blijven afzonderlijke verantwoordelijkheden.

De vervolgnnotebook `code_samples/human-authorization-receipts.ipynb` voegt een tweede soort ontvangstbewijs toe, `human.approval.v1`, met dezelfde envelopstructuur als de ontvangstbewijzen in de les (een getypeerde payload die met Ed25519 is ondertekend op basis van de canonieke JCS-bytes, met het `signature` object buiten de ondertekende bytes). Een sleutel van een goedkeurder ondertekent de **volledige canonieke actie en de digest ervan**; een agentsleutel ondertekent een claim met daarin de **zelfde actiedigest** en een `parent_approval_ref`, de `receipt_hash` van de goedkeuring, volgens dezelfde conventie als `previous_receipt_hash` in de keten die je hierboven hebt opgebouwd. Eén `verify_chain` doorloopt beide artefacten met **afzonderlijke vastgelegde sleutelregisters** (sleutels van goedkeurders tegenover agentsleutels), zodat hetzelfde codepad wordt gebruikt, maar de bevoegdheden nooit worden vermengd.

De eigenschap die dit oplevert, zorgvuldig geformuleerd: *de vastgelegde sleutel van de goedkeurder heeft deze exacte
actie ondertekend, en de agentsleutel heeft later een verklaring ondertekend met dezelfde actiedigest.*
Dat is bruikbaar bewijs, maar op zichzelf geen bewijs dat de actie is uitgevoerd. Om
de uitvoering te beheersen, moet de exacte goedkeuring ook worden gereserveerd en eenmalig verbruikt bij de
grens van de daadwerkelijke uitvoerder; onbekende providerresultaten moeten onbekend blijven en niet
blindelings opnieuw worden geprobeerd. De weigeringstestfixtures van de notebook testen de ontvangstbewijsketenlaag:

- manipulatie, een verwarde deputy, vervalste sleutels aan beide kanten en ongeldige invoer;
- **verouderde bevoegdheid**: een handtekening die nog steeds wordt geverifieerd, maar toch wordt geweigerd omdat de beleidsversie is gewijzigd, de sleutel van de goedkeurder uit het vastgelegde register is verwijderd of de goedkeuring is verlopen vóór het opgegeven verificatietijdstip;
- **digestvervanging**: een geldig ondertekend actieontvangstbewijs dat verwijst naar een *echte* goedkeuring die een *andere* canonieke actie vastlegt.

Elke fout wordt met een afzonderlijke reden geweigerd, zodat een auditor die een weigering leest kan zien of de bevoegdheid is verouderd of de beweerde actie is gewijzigd. Verificatie is alleen-lezen en herhaalbaar: ze verbruikt de goedkeuring niet en roept geen provider aan. Een afzonderlijke uitvoerder heeft duurzame, atomaire bescherming tegen herhaling nodig, evenals expliciete uitkomsten voor succes, mislukking en onbepaaldheid. Het ontvangstbewijs voor menselijke goedkeuring is een educatieve compositie die in deze les is gedefinieerd, geen ontvangstbewijstype dat is gedefinieerd door `draft-farley-acta-signed-receipts`.

## Productieverwijzingen

De Python-code in deze les is bewust minimaal gehouden, zodat je elke regel kunt lezen en precies begrijpt wat er gebeurt. In productie heb je twee opties:

1. **Bouw rechtstreeks voort op de cryptografische basisprimitieven.** De 50 regels die je hierboven zag, zijn voldoende voor veel gebruikssituaties. PyNaCl (Ed25519) en `jcs` het pakket (canonieke JSON) zijn goed onderhouden en gecontroleerde bibliotheken.

2. **Gebruik een productiebibliotheek voor bewijzen.** Verschillende opensourceprojecten implementeren hetzelfde patroon met aanvullende functies (sleutelrotatie, batchverificatie, distributie van JWK Sets en integratie met beleidsengines):
   - De ondertekeningspipeline gebruikt de conventies voor JCS en de reikwijdte van handtekeningen uit een onafhankelijk IETF Internet-Draft ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), revisie 02). Het eenvoudige educatieve bewijs in deze les wijkt af van de `{payload, signature}` envelop van het draft en wordt niet gepresenteerd als een conforme implementatie. Het draft publiceert een gedeelde conformiteitstestset ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) voor implementaties die het wire-formaat ervan ondersteunen.
   - De Microsoft Agent Governance Toolkit combineert bewijzen met op Cedar gebaseerde beleidsbeslissingen; zie Tutorial 33 in die repository voor een end-to-endvoorbeeld.
   - De `protect-mcp` (npm) en `@veritasacta/verify` (npm) pakketten bieden een op Node gebaseerde implementatie voor het ondertekenen van bewijzen en offlineverificatie, bedoeld om elke MCP-server te voorzien van een fraudebestendig controlespoor. Dit omvat een stroom met medeondertekening, waarbij een gepauzeerde actie een goedkeuringsbewijs genereert dat is gekoppeld aan de digest van de actie (ondersteund door WebAuthn in de desktopstroom), hetzelfde patroon voor goedkeuringsbewijzen als in het bovenstaande notebook over menselijke autorisatie.
   - De **[nobulex](https://github.com/arian-gogani/nobulex)** Python-SDK (`pip install nobulex`) biedt hetzelfde ondertekeningspatroon met Ed25519 + JCS in Python, met integraties voor LangChain en CrewAI, inclusief gepubliceerde testvectoren voor kruisvalidatie en een compliancemapping die is bijgedragen via [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** biedt een aanvullende laag voor handhaving van exacte acties: offline verifieerbare goedkeuringsbewijzen, vastgelegde WebAuthn- of quorumautoriteit, eenmalig gebruik bij de grens van de executor en een expliciet pad voor onbepaalde uitkomsten. De frameworkadapters behandelen een bewijs als noodzakelijk bewijsmateriaal, niet als bewijs dat er een extern effect heeft plaatsgevonden.

De keuze tussen zelf bouwen en een bibliotheek gebruiken lijkt op de keuze tussen je eigen JWT-bibliotheek schrijven en een geteste bibliotheek gebruiken: beide zijn verdedigbaar; de bibliotheek bespaart tijd en verkleint het auditoppervlak; zelf bouwen dwingt je elke primitieve te begrijpen. Deze les behandelt de route waarbij je alles zelf opbouwt, zodat je voor beide keuzes een stevige basis hebt.

## Kenniscontrole

Test je begrip voordat je doorgaat naar de oefening.

**1. Een bewijs is ondertekend met de privésleutel van de agent voor Ed25519. De auditor heeft alleen de openbare sleutel. Kan de auditor het bewijs offline verifiëren?**

<details>
<summary>Antwoord</summary>

Ja, voor cryptografische verificatie zijn alleen de openbare sleutel en de ondertekende bytes nodig. De
auditor moet de geaccepteerde openbare sleutel nog steeds onafhankelijk van het bewijs verkrijgen en vastleggen.
Na het instellen van dat vertrouwensanker is geen netwerkverzoek nodig.
</details>

**2. Een aanvaller wijzigt het veld `policy_id` van een bewijs om te beweren dat het onder een soepeler beleid viel. De handtekening is gezet over de oorspronkelijke payload. Wat gebeurt er tijdens de verificatie?**

<details>
<summary>Antwoord</summary>

De verificatie mislukt. De handtekening is berekend over de canonieke bytes van de oorspronkelijke payload; door een veld in de payload te wijzigen, veranderen die bytes en wordt de handtekening ongeldig. De aanvaller zou de privésleutel nodig hebben om een nieuwe geldige handtekening te maken, maar die heeft de aanvaller niet.
</details>

**3. Waarom bevat het bewijs een `tool_args_hash` en een `result_hash` in plaats van de ruwe argumenten en het resultaat?**

<details>
<summary>Antwoord</summary>

Twee redenen. Ten eerste moet het bewijs mogelijk worden gearchiveerd of verzonden in omgevingen waar het lekken van de ruwe inhoud (persoonsgegevens (PII), bedrijfsgegevens) een probleem is. Hashing houdt het bewijs klein en de inhoud privé; de auditor controleert of de hash overeenkomt met een afzonderlijk opgeslagen kopie van de daadwerkelijke inhoud. Ten tweede hebben hashes een vaste grootte; een bewijs met hashes heeft een begrensde grootte, ongeacht hoe groot de invoer en uitvoer waren.
</details>

**4. Het veld `previous_receipt_hash` koppelt elk bewijs aan het vorige. Als een aanvaller ongemerkt één bewijs uit het midden van een keten verwijdert, wat wordt er dan ongeldig?**

<details>
<summary>Antwoord</summary>

Elk bewijs dat na het verwijderde bewijs komt. De velden `previous_receipt_hash` komen niet langer overeen met de daadwerkelijke keten (omdat het bewijs waarnaar ze verwezen niet meer bestaat, of omdat de keten nu naar een ander voorgaand bewijs verwijst). Om de verwijdering te verbergen, zou de aanvaller elk later bewijs opnieuw moeten ondertekenen, waarvoor de privésleutel van de uitgever nodig is. Een nieuwe handtekening met een andere sleutel wordt ongeldig verklaard wanneer die met de sleutel van de uitgever wordt gecontroleerd.
</details>

**5. Een bewijs wordt zonder problemen geverifieerd. Bewijst dat dat de actie van de agent correct was, deugdelijk werd uitgevoerd of aan het beleid voldeed?**

<details>
<summary>Antwoord</summary>

Nee. Met een vastgelegde sleutel en ketencontext bewijst een geldig bewijs dat de handtekening aan een bepaalde partij kan worden toegeschreven,
dat de inhoud integer is en dat er een koppeling is met het aangeboden voorgaande bewijs. Het bewijst NIET dat de
actie correct was of is uitgevoerd, dat het beleid is geëvalueerd, dat de tijdstempel
betrouwbaar is of dat de gegevensset volledig is. Dit is de belangrijkste grens die in deze les wordt behandeld.
</details>

## Oefening

Open `code_samples/18-signed-receipts.ipynb` en voltooi alle vier de onderdelen:

1. **Onderdeel 1**: Onderteken je eerste bewijs en verifieer het.
2. **Onderdeel 2**: Knoei met het bewijs en kijk hoe de verificatie mislukt.
3. **Onderdeel 3**: Bouw een keten met drie bewijzen en controleer de integriteit van de keten.
4. **Onderdeel 4**: Pas het patroon toe op een agent die is gebouwd met het Microsoft Agent Framework: omhul een toolaanroep met het ondertekenen van een bewijs en verifieer het bewijs vervolgens onafhankelijk.

**Extra uitdaging 1:** breid het bewijsschema uit met een extra veld naar keuze (bijvoorbeeld een aanvraag-ID voor tracering), pas de canonieke ondertekeningslogica aan zodat die dit veld omvat en controleer of het bewijs nog steeds de verificatie met succes doorloopt. Wijzig daarna het veld na ondertekening en controleer of de verificatie mislukt. Zo begrijp je hoe elke byte van de canonieke codering bijdraagt aan de handtekening.

**Extra uitdaging 2:** bereken de SHA-256-hash van twee van je bewijzen samen (door hun canonieke bytes in een deterministische volgorde samen te voegen) en neem de resulterende digest op als een nieuw veld in een derde bewijs voordat je dat ondertekent. Controleer of alle drie de bewijzen de verificatie nog steeds met succes doorlopen. Je hebt zo een inclusiebewijs in één stap gebouwd: iedereen met het derde bewijs kan aantonen dat de eerste twee bestonden op het moment dat het derde werd ondertekend, zonder hun inhoud te hoeven onthullen. Dit is het patroon dat bewijzen met selectieve openbaarmaking op grote schaal gebruiken (Merkle-commitments, RFC 6962).

## Conclusie

Cryptografische bewijzen geven AI-agenten een controlespoor dat:

- **onafhankelijk te verifiëren is op basis van vastgelegde vertrouwensankers**: een partij met geaccepteerde openbare sleutels en ondertekende bytes kan dit verifiëren zonder afhankelijk te zijn van een service.
- **fraudebestendig is**: elke wijziging maakt de handtekening ongeldig.
- **draagbaar is**: een bewijs is een klein JSON-bestand; het kan overal worden gearchiveerd, verzonden en geverifieerd.
- **op standaarden is afgestemd**: en is gebaseerd op Ed25519 (RFC 8032), JCS (RFC 8785)en SHA-256, allemaal veelgebruikte basisprimitieven.

Ze zijn geen vervanging voor invoervalidatie, beleidshandhaving, toelating door de executor,
bewijs van uitkomsten, volledigheidscontroles of identiteitsinfrastructuur. Ze vormen een basis
voor die lagen. In gereguleerde workflows of workflows tussen meerdere organisaties maken bewijzen specifieke
verklaringen van uitgevers onafhankelijk controleerbaar op basis van de eigen vertrouwensconfiguratie van de auditor.

De belangrijkste les: bewijzen tonen aan dat een bepaalde sleutel bepaalde
inhoud heeft ondertekend. Een meegestuurde tijdstempel is een verklaring van de ondertekenaar, tenzij deze afzonderlijk van een tijdsattest is voorzien. Een
bewijs toont niet aan dat de inhoud waar was, dat een actie is uitgevoerd of dat de
gegevensset volledig is. Houd deze onderscheidingen scherp in het oog.

## Checklist voor productie

Wanneer je klaar bent om deze les achter je te laten en agents met ondertekende bewijzen in een echte omgeving in te zetten:

- [ ] **Haal de ondertekeningssleutel van de laptop van de ontwikkelaar.** Gebruik Azure Key Vault, AWS KMS of een hardwarebeveiligingsmodule. De privésleutel waarmee je bewijzen ondertekent, mag nooit in broncodebeheer staan of als platte tekst op applicatiemachines worden opgeslagen.
- [ ] **Stel vertrouwen in verificatiesleutels in.** Publiceer sleutels via een JWK Set of register en laat vertrouwende partijen vervolgens de geaccepteerde uitgeversidentiteit, sleutelset en het rotatiebeleid vastleggen buiten individuele bewijzen om. Een sleutel die alleen in het bewijs zelf is opgenomen, is geen vertrouwensanker.
- [ ] **Veranker de keten extern.** Schrijf de hash van de meest recente ketenkop periodiek naar een transparantielogboek (zoals Sigstore Rekor, een RFC 3161-tijdstempelautoriteit of een tweede intern systeem) zodat een externe partij kan bevestigen: „deze keten bestond op dit moment.”
- [ ] **Sla bewijzen onveranderlijk op.** Append-only blobopslag (Azure Storage met onveranderbaarheidsbeleid of AWS S3 Object Lock) voorkomt dat een insider de geschiedenis op de opslaglaag herschrijft.
- [ ] **Bepaal de bewaartermijn.** Veel complianceregelingen vereisen een bewaartermijn van meerdere jaren. Houd rekening met de groei van het aantal bewijzen (elk bewijs is ~500 bytes; een agent die dagelijks 10K aanroepen doet, produceert ~1,8 GB per jaar).
- [ ] **Documenteer wat bewijzen niet afdekken.** Bewijzen tonen toeschrijving, integriteit en volgorde aan. Je runbook moet expliciet vermelden welke aanvullende controles (invoervalidatie, beleidshandhaving, snelheidsbegrenzing en identiteitsinfrastructuur) naast bewijzen deel uitmaken van je governance-aanpak.

### Heb je meer vragen over het beveiligen van AI-agenten?

Word lid van de [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord) om andere cursisten te ontmoeten, deel te nemen aan inloopspreekuren en antwoorden op je vragen over AI-agenten te krijgen.

## Verder na deze les

Deze les behandelt het ondertekenen van afzonderlijke bewijzen en reeksen die met hashes aan elkaar zijn gekoppeld. Dezelfde basisprimitieven kunnen worden gecombineerd tot verschillende geavanceerdere patronen die je kunt tegenkomen naarmate je governance-aanpak verder groeit:

- **Selectieve openbaarmaking.** Wanneer de velden van een bewijs afzonderlijk worden vastgelegd met een (Merkle-boom in de stijl van RFC 6962), kun je specifieke velden aan specifieke auditors laten zien en aantonen dat de overige velden ongewijzigd zijn zonder ze openbaar te maken. Dit is handig wanneer hetzelfde bewijs moet voldoen aan zowel een uitgebreide audit (die volledigheid vereist) als regels voor gegevensminimalisatie, zoals de AVG (die vereisen dat de auditor zo weinig mogelijk te zien krijgt).
- **Intrekking van bewijzen.** Als een ondertekeningssleutel wordt gecompromitteerd, moet je alle bewijzen die met die sleutel zijn ondertekend vanaf een bepaald tijdstip als onbetrouwbaar kunnen markeren. Gebruikelijke patronen zijn kortlevende ondertekeningssleutels met een gepubliceerde intrekkingslijst, of een transparantielogboek met intrekkingsvermeldingen.
- **Bilaterale / bewijzen met gesplitste handtekening.** Sommige implementaties splitsen de ondertekende payload op in een deel van vóór de uitvoering (`authorization_*`) en een deel van na de uitvoering (`result_*`) met afzonderlijke handtekeningen. Dit is handig wanneer de autorisatiebeslissing en het waargenomen resultaat door verschillende actoren of op verschillende momenten worden geproduceerd. Dit kan boven op het bewijsformaat uit deze les worden toegepast.
- **Samenstelling van payloads.** Een bewijs verzegelt alle bytes die je erin opneemt `result_hash`. Payloads uit de praktijk bevatten vaak meer dan alleen het resultaat van één toolaanroep: redeneringen van vóór de beslissing (voorspelling van het model, overwogen opties, bewijs en de volledigheid ervan, risicoprofiel, verantwoordingsketen en resultaat van de controlepoort) kunnen allemaal in de payload worden opgenomen en met één bewijs worden verzegeld. Zo blijft het bewijsformaat minimaal, terwijl payloadschema's zich per domein kunnen ontwikkelen.
- **Conformiteit tussen implementaties.** Meerdere onafhankelijke implementaties van hetzelfde bewijsformaat (Python, TypeScript, Rust, Go) kunnen elkaar verifiëren aan de hand van gedeelde testvectoren. Als je je eigen implementatie bouwt, bevestigt validatie aan de hand van gepubliceerde vectoren de compatibiliteit van het wire-formaat.
- **Migratie naar post-kwantumcryptografie.** Ed25519 wordt tegenwoordig veel gebruikt, maar is niet bestand tegen kwantumcomputers. Alleen een `alg` label is geen migratie: een profiel moet de codering van ML-DSA-sleutels, canonieke ondertekende bytes, verificatie, beleid voor vertrouwende partijen, bescherming tegen downgrade-aanvallen en overgangssemantiek definiëren. Plan en test een overgang met dubbele handtekeningen aan de hand van gedeelde vectoren voordat je compatibiliteitsclaims doet.

## Aanvullende bronnen

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">IETF Internet-Draft: ondertekende beslissingsbewijzen voor toegangscontrole tussen machines</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Verantwoorde AI voor Microsoft Foundry</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: digitale handtekeningalgoritme op basis van Edwards-curven (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: schema voor canonieke JSON (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: transparantie van certificaten</a> (Merkle-boomconstructie die wordt gebruikt door bewijzen met selectieve openbaarmaking)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, Tutorial 33: offline verifieerbare beslissingsbewijzen</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Conformiteitstestvectoren voor verschillende implementaties</a> voor het bewijsformaat dat in deze les wordt gebruikt (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">PyNaCl-documentatie</a> (Ed25519 in Python)

## Vorige les

[Lokale AI-agents maken](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->