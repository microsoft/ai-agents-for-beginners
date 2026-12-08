[Bekijk de lesvideo: AI-agents beveiligen met cryptografische ontvangstbewijzen](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Lesvideo en miniatuurafbeelding worden na het samenvoegen toegevoegd door het Microsoft-contentteam, volgens het patroon van les 14 / 15.)_

# AI-agents beveiligen met cryptografische ontvangstbewijzen

## Inleiding

Deze les behandelt:

- Waarom audittrails voor AI-agents belangrijk zijn voor naleving, foutopsporing en vertrouwen.
- Wat een cryptografisch ontvangstbewijs is en hoe het verschilt van een niet-ondertekende logregel.
- Hoe je in gewone Python een ondertekend ontvangstbewijs maakt voor een toolaanroep van een agent.
- Hoe je een ontvangstbewijs offline verifieert en manipulatie detecteert.
- Hoe je ontvangstbewijzen aan elkaar koppelt, zodat het verwijderen of verplaatsen van een ontvangstbewijs de keten verbreekt.
- Wat ontvangstbewijzen bewijzen en wat ze nadrukkelijk niet bewijzen.

## Leerdoelen

Na het afronden van deze les weet je hoe je:

- De faalwijzen herkent die cryptografische herkomstregistratie voor agentacties noodzakelijk maken.
- Een met Ed25519 ondertekend ontvangstbewijs maakt op basis van een canonieke JSON-payload.
- Een ontvangstbewijs onafhankelijk verifieert met alleen de openbare sleutel van de ondertekenaar.
- Manipulatie detecteert door de verificatie opnieuw uit te voeren op een aangepast ontvangstbewijs.
- Een hash-gekoppelde reeks ontvangstbewijzen opbouwt en uitlegt waarom de keten belangrijk is.
- Het onderscheid herkent tussen wat ontvangstbewijzen bewijzen (toeschrijving, integriteit, volgorde) en wat ze niet bewijzen (juistheid van de actie, deugdelijkheid van het beleid).

## Het probleem: de audittrail van je agent

Stel je voor dat je een AI-agent hebt ingezet voor Contoso Travel. De agent leest klantverzoeken, roept een vluchten-API aan om opties op te zoeken en boekt namens de klant stoelen. Het afgelopen kwartaal heeft de agent 50.000 boekingen verwerkt.

Vandaag komt er een auditor langs. Die stelt een eenvoudige vraag: "Laat me zien wat je agent heeft gedaan."

Je overhandigt je logbestanden. De auditor bekijkt ze en stelt de lastigere vraag: "Hoe weet ik dat deze logs niet zijn aangepast?"

Dit is het audittrailprobleem. De meeste agentimplementaties vertrouwen tegenwoordig op:

- **Applicatielogs**: geschreven door de agent zelf, aan te passen door iedereen met toegang tot het bestandssysteem.
- **Cloudregistratieservices**: manipulatiebestendig op platformniveau, maar alleen als de auditor de platformbeheerder vertrouwt.
- **Databasetransactielogs**: geschikt voor databasewijzigingen, maar niet voor willekeurige toolaanroepen.

Geen van deze kan de vraag van de auditor beantwoorden zonder dat de auditor iemand moet vertrouwen (jou, je cloudprovider, je databaseleverancier). Voor intern gebruik is dat vertrouwen vaak acceptabel. Voor gereguleerde workloads (financiën, gezondheidszorg, alles wat onder de EU AI Act valt) is dat niet het geval.

Cryptografische ontvangstbewijzen beperken dit probleem door een ondertekende verklaring onafhankelijk
verifieerbaar te maken. De auditor heeft nog steeds een reden buiten de verklaring zelf nodig om de ondertekeningssleutel en
het onderdeel dat de verklaring heeft geproduceerd te vertrouwen. Een ingesloten sleutel bewijst interne consistentie,
niet de identiteit van de uitgever of waar de handhaving plaatsvindt.

## Wat is een cryptografisch ontvangstbewijs?

Een ontvangstbewijs is een JSON-object dat vastlegt wat een agent heeft gedaan, ondertekend met een digitale handtekening.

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

Een minimaal ontvangstbewijs ziet er zo uit:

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

1. **De handtekening**. Het ontvangstbewijs wordt ondertekend door de gateway van de agent met een privésleutel van Ed25519. Iedereen met de bijbehorende openbare sleutel kan de handtekening offline verifiëren. Een vertrouwende partij moet die sleutel vastleggen of deze ophalen uit een vertrouwd register buiten het ontvangstbewijs. Manipulatie van een ondertekend veld maakt de handtekening ongeldig.

2. **Canonieke codering**. Voordat het ontvangstbewijs wordt ondertekend, wordt het geserialiseerd met behulp van JSON Canonicalization Scheme (JCS, RFC 8785). Hierdoor produceren twee implementaties die hetzelfde logische ontvangstbewijs opleveren, byte-identieke uitvoer. Zonder canonicalisatie zouden verschillende JSON-serialiseerders verschillende handtekeningen produceren voor dezelfde inhoud.

3. **Hashkoppeling**. Het veld `previous_receipt_hash` koppelt elk ontvangstbewijs aan het voorgaande. Als een ontvangstbewijs wordt verwijderd of verplaatst, wordt de gepresenteerde reeks verbroken. Voor het detecteren van afkapping of een door de ondertekenaar gecontroleerde herschrijving is ook een vastgelegde huidige kop van de keten, een onafhankelijk vastgelegd controlepunt of een geauthenticeerde toezegging over een gesloten populatie nodig.

Samen bieden deze eigenschappen drie garanties:

- **Toeschrijving aan een sleutel**: deze sleutel heeft deze inhoud ondertekend. Voor een organisatorische of menselijke identiteit is een vertrouwde sleutelbinding nodig.
- **Integriteit**: de inhoud is sinds de ondertekening niet gewijzigd.
- **Volgorde binnen de geverifieerde reeks**: dit ontvangstbewijs is gekoppeld aan die voorganger.

## Een ontvangstbewijs maken in Python

Je hebt geen speciale bibliotheek nodig om een ontvangstbewijs te maken. De cryptografische primitieven zijn breed beschikbaar en de logica omvat slechts enkele tientallen regels Python.

De praktische oefeningen in `code_samples/18-signed-receipts.ipynb` doorlopen de volledige workflow. De broncodebeheerde `code_samples/18-signed-receipts.execution-receipt.json` legt de exacte hash van het notebook, de Python-omgeving, het aantal cellen en de controles van de meest recente schone uitvoering vast, zonder de opgeslagen uitvoer van de les te wijzigen. De samenvattende versie:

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

Dat is de volledige ondertekeningspijplijn. De oefeningen in het notebook doorlopen elke stap.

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

Deze functie neemt een ontvangstbewijs en de openbare sleutel van de uitgever en retourneert `True` als de handtekening geldig is en anders `False`, ook wanneer de invoer ongeldig is. Geen netwerkoproep en geen verificatieservice: zodra je de sleutel van de uitgever hebt, verloopt de verificatie volledig lokaal en offline. Daarvoor heb je die sleutel wel nodig, verkregen van een andere bron dan het ontvangstbewijs zelf.

Om manipulatie in de praktijk te zien, doorloopt het notebook de volgende stappen:

1. Een geldig ontvangstbewijs maken en bevestigen dat het de verificatie doorstaat.
2. Eén byte van het veld `tool_args_hash` wijzigen.
3. De verificatie opnieuw uitvoeren en zien dat deze mislukt.
4. Opnieuw manipuleren, maar dit keer opnieuw ondertekenen met een sleutel die de aanvaller heeft gegenereerd en die sleutel in het ontvangstbewijs insluiten.

Stap 4 is de moeite waard om bij stil te staan. Dat ontvangstbewijs is intern consistent: de handtekening is echt voor de inhoud en de sleutel die het bevat, dus de verificatie slaagt met de sleutel erin. De verificatie mislukt alleen wanneer het wordt gecontroleerd met de echte sleutel van de uitgever. Stap 2 en 3 onderscheppen een aanvaller die niet opnieuw heeft ondertekend; stap 4 onderschept degene die dat wel heeft gedaan.

Dit is de praktische demonstratie dat ontvangstbewijzen manipulatie zichtbaar maken: elke wijziging aan een ondertekend veld verbreekt de handtekening, op voorwaarde dat je verifieert met een sleutel die niet door de aanvaller is aangeleverd. Het object `signature` zelf valt buiten de ondertekende bytes. Daarom moet de sleutel waarmee je verifieert ergens anders vandaan komen dan uit het ontvangstbewijs.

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

Elk ontvangstbewijs legt de hash van het voorgaande ontvangstbewijs vast. Om ontvangstbewijs 2 ongemerkt te verwijderen, zou een aanvaller het volgende moeten doen:

- Het veld `previous_receipt_hash` van ontvangstbewijs 3 wijzigen (waardoor de handtekening van ontvangstbewijs 3 ongeldig wordt), OF
- Een nieuwe handtekening vervalsen voor een aangepast ontvangstbewijs 3 (hiervoor is de privésleutel van de agent nodig).

Als de privésleutel in een hardwarematige sleutelkluis staat en verificateurs elk ontvangstbewijs controleren met de onafhankelijk verkregen openbare sleutel van de uitgever (een gepubliceerde JWK Set of een vastgelegde configuratiewaarde), is geen van beide aanvallen uitvoerbaar zonder dat deze wordt gedetecteerd. De sleutel in elk ontvangstbewijs publiceren is niet voldoende: een aanvaller kan opnieuw ondertekenen met een eigen sleutel en die in plaats daarvan insluiten; dat is fixture `04_resigned_receipt.json`.

Het notebook doorloopt de volgende stappen:

1. Een keten van drie ontvangstbewijzen opbouwen.
2. Controleren of `previous_receipt_hash` van elk ontvangstbewijs overeenkomt met de werkelijke hash van het voorgaande ontvangstbewijs.
3. Een ontvangstbewijs in het midden manipuleren en zien dat de keten precies op dat punt wordt verbroken.

Zo maak je een audittrail die een externe auditor kan verifiëren met diens
eigen vastgelegde sleutels van de uitgever en controlepunten van de keten, zonder je veranderlijke logopslag te vertrouwen.

## Wat ontvangstbewijzen wel en niet bewijzen

Dit is het belangrijkste onderdeel van deze les. Ontvangstbewijzen zijn krachtig, maar hun mogelijkheden zijn begrensd.

**Ontvangstbewijzen bewijzen drie dingen:**

1. **Toeschrijving**: een specifieke sleutel heeft een specifieke payload ondertekend.
2. **Integriteit**: de payload is sinds de ondertekening niet gewijzigd.
3. **Volgorde binnen een gepresenteerde, geverifieerde reeks**: dit ontvangstbewijs is gekoppeld aan die voorganger.

**Ontvangstbewijzen bewijzen NIET:**

1. **Juistheid**: dat de actie van de agent de juiste actie was. Een ontvangstbewijs kan net zo goed voor een verkeerd antwoord worden ondertekend als voor een juist antwoord.
2. **Naleving van beleid**: dat het beleid waarnaar in `policy_id` wordt verwezen daadwerkelijk is geëvalueerd, of dat het deze actie zou hebben toegestaan als het was gecontroleerd. Het ontvangstbewijs legt vast wat werd beweerd, niet wat werd afgedwongen.
3. **Identiteit buiten de sleutel**: het ontvangstbewijs zegt: "deze sleutel heeft deze inhoud ondertekend." Het zegt niet: "deze persoon heeft dit goedgekeurd." Om een sleutel aan een persoon of organisatie te koppelen, is afzonderlijke identiteitsinfrastructuur nodig (een directory, een openbaar-sleutelregister, enzovoort).
4. **Waarheidsgetrouwheid van invoer**: als de agent een gemanipuleerde prompt ontvangt en daarop handelt, legt het ontvangstbewijs de actie getrouw vast. Ontvangstbewijzen komen na invoervalidatie en zijn daar geen vervanging voor.
5. **Uitvoering of effect in de echte wereld**: een ontvangstbewijs na een aanroep legt vast wat de uitgever beweert dat er is gebeurd. Om toegang te bewijzen of een extern effect te verifiëren, is bewijs nodig van de daadwerkelijke uitvoerder of de grens van de provider.
6. **Volledigheid**: een ontbrekend ontvangstbewijs kan betekenen dat de actie is geblokkeerd, weggelaten, verloren of niet voorzien van instrumentatie. Afwezigheid is alleen bewijs binnen een geauthenticeerde gesloten populatie.
7. **Betrouwbare tijd**: een ondertekend tijdstempel bewijst dat de ondertekenaar die waarde heeft meegestuurd, niet dat de waarde juist was. Voor betrouwbare tijd is een afzonderlijke tijdsautoriteit of een bevestigd controlepunt nodig.

**De sleutel in het ontvangstbewijs is niet de sleutel waarmee je verifieert.** Dit volgt uit punt 3 en is de ene plek waar dit onderscheid je code moet veranderen, niet alleen je inzicht. De `public_key` in het bovenstaande voorbeeld is opgenomen zodat het voorbeeld op zichzelf staat. Een verificateur mag deze nooit vertrouwen. Iedereen kan een ontvangstbewijs nemen, aanpassen, ondertekenen met een zelf gegenereerde sleutel en die sleutel insluiten; het resultaat verifieert perfect tegen zichzelf. Dat is fixture `04_resigned_receipt.json` in `sample_receipts/`, en daarom neemt `verify_receipt` hierboven de sleutel als argument in plaats van deze uit het ontvangstbewijs te lezen. Verkrijg de sleutel van de uitgever onafhankelijk, uit de JWK Set in de onderstaande productiechecklist of via een andere vooraf vastgelegde vertrouwensbasis, en verifieer daarmee. Een handtekening die wordt gecontroleerd met een sleutel die in dezelfde envelop is meegestuurd, bewijst alleen dat de envelop intern consistent is.

Deze grens is om twee redenen belangrijk:

- Het vertelt waarvoor ontvangstbewijzen nuttig zijn: het gedrag van agents controleerbaar en manipulatie zichtbaar maken, ook over organisatiegrenzen heen.
- Het vertelt welke aanvullende lagen je nog nodig hebt: invoervalidatie (les 6), beleidshandhaving (hieronder kort besproken) en identiteitsinfrastructuur (valt buiten het bereik van deze les).

Een veelgemaakte fout is om aan te nemen dat "we ontvangstbewijzen hebben" betekent "we worden bestuurd". Dat is niet zo. Ontvangstbewijzen vormen een fundament. Bestuur is het systeem dat je daarop bouwt.

## De handtekening van een goedkeurder koppelen aan de exacte actie

Punt 3 hierboven verdient een eigen onderdeel: een actieontvangstbewijs zegt "deze sleutel heeft deze inhoud ondertekend", nooit "een mens heeft dit goedgekeurd". Voor acties met een hoog risico (terugbetalingen, verwijderingen, overboekingen) kan een afzonderlijke handtekening van een goedkeurder de exacte actie vastleggen. Het koppelen van die sleutel aan een mens en het controleren van diens aanwezigheid blijven afzonderlijke verantwoordelijkheden.

Het vervolgnoteebook `code_samples/human-authorization-receipts.ipynb` voegt een tweede soort ontvangstbewijs toe, `human.approval.v1`, met dezelfde envelopvorm als de ontvangstbewijzen in de les (een getypeerde payload die met Ed25519 wordt ondertekend over de canonieke JCS-bytes, met het object `signature` buiten de ondertekende bytes). Een sleutel van een goedkeurder ondertekent de **volledige canonieke actie en de digest ervan**; een agentsleutel ondertekent een claim met dezelfde **actiedigest** en een `parent_approval_ref`, de `receipt_hash` van de goedkeuring, volgens dezelfde conventie als `previous_receipt_hash` in de keten die je hierboven hebt opgebouwd. Eén `verify_chain` doorloopt beide artefacten met **afzonderlijke vastgelegde sleutelregisters** (sleutels van goedkeurders versus agentsleutels), zodat het codepad gedeeld is, maar de bevoegdheden nooit.

De eigenschap die dit oplevert, zorgvuldig geformuleerd: *de vastgelegde sleutel van de goedkeurder heeft deze exacte
actie ondertekend, en de agentsleutel heeft later een verklaring ondertekend met dezelfde actiedigest.*
Dat is nuttig bewijs, maar op zichzelf geen bewijs dat de actie is uitgevoerd. Om
de uitvoering te beheersen, moet de exacte goedkeuring ook eenmaal worden gereserveerd en verbruikt op de
grens van de daadwerkelijke uitvoerder; onbekende uitkomsten van de provider moeten onbekend blijven en niet
blindelings opnieuw worden geprobeerd. De weigeringsfixtures van het notebook testen de laag van de ontvangstbewijsketen:

- manipulatie, verwarde tussenpersoon, vervalste sleutels aan beide kanten en ongeldige invoer;
- **verouderde bevoegdheid**: een handtekening die nog steeds wordt geverifieerd, maar toch wordt geweigerd omdat de beleidsversie is gewijzigd, de sleutel van de goedkeurder uit het vastgelegde register is verwijderd of de goedkeuring was verlopen vóór het opgegeven verificatietijdstip;
- **digestvervanging**: een geldig ondertekend actieontvangstbewijs dat verwijst naar een *echte* goedkeuring die een *andere* canonieke actie vastlegt.

Elke fout wordt met een afzonderlijke reden geweigerd, zodat een auditor die een weigering leest, kan zien of de bevoegdheid verouderd is geraakt of de geclaimde actie is gewijzigd. Verificatie is alleen-lezen en herhaalbaar: de goedkeuring wordt niet verbruikt en er wordt geen provider aangeroepen. Een afzonderlijke uitvoerder heeft duurzame, atomaire replaybescherming en expliciete uitkomsten voor succes, mislukking en onbepaaldheid nodig. Het ontvangstbewijs voor menselijke goedkeuring is een educatieve samenstelling die in deze les is gedefinieerd, geen ontvangstbewijstype dat door `draft-farley-acta-signed-receipts` is gedefinieerd.

## Productieverwijzingen

De Python-code in deze les is bewust minimaal gehouden, zodat je elke regel kunt lezen en precies begrijpt wat er gebeurt. In productie heb je twee opties:

1. **Bouw rechtstreeks voort op de cryptografische primitieven.** De 50 regels die je hierboven zag, volstaan voor veel gebruikssituaties. PyNaCl (Ed25519) en het pakket `jcs` (canonical JSON) zijn goed onderhouden en gecontroleerde bibliotheken.

2. **Gebruik een productiebibliotheek voor bewijzen.** Verschillende opensourceprojecten implementeren hetzelfde patroon met extra functies (sleutelrotatie, batchverificatie, distributie van JWK Sets, integratie met beleidsengines):
   - De ondertekeningspijplijn gebruikt de JCS- en handtekeningbereikconventies uit een onafhankelijk IETF Internet-Draft ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), revisie 02). Het vlakke educatieve bewijs in deze les wijkt af van de `{payload, signature}`-envelop uit het draft en wordt niet gepresenteerd als een conforme implementatie. Het draft publiceert een gedeelde conformiteitstestset ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) voor implementaties die zich richten op de wire-indeling.
   - De Microsoft Agent Governance Toolkit combineert bewijzen met beleidsbeslissingen op basis van Cedar; zie Tutorial 33 in die repository voor een end-to-endvoorbeeld.
   - De pakketten `protect-mcp` (npm) en `@veritasacta/verify` (npm) bieden een op Node gebaseerde implementatie voor het ondertekenen van bewijzen en offlineverificatie, bedoeld om elke MCP-server te voorzien van een fraudebestendig controlespoor, inclusief een stroom waarbij een actie in afwachting van medeondertekening wordt vastgehouden en een gepauzeerde actie een goedkeuringsbewijs oplevert dat is gekoppeld aan de actiedigest (in de desktopstroom ondersteund door WebAuthn); dit is hetzelfde patroon voor goedkeuringsbewijzen als in het bovenstaande notitieboek over menselijke autorisatie.
   - De Python-SDK **[nobulex](https://github.com/arian-gogani/nobulex)** (`pip install nobulex`) biedt hetzelfde Ed25519 + JCS-ondertekeningspatroon in Python, met integraties voor LangChain en CrewAI, waaronder gepubliceerde testvectoren voor kruisvalidatie en een compliancetoewijzing die is bijgedragen via [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** biedt een aanvullende handhavingslaag voor exacte acties: offline verifieerbare goedkeuringsbewijzen, vastgelegde WebAuthn- of quorumautoriteit, eenmalig gebruik op de grens van de uitvoerder en een expliciet pad voor onbepaalde uitkomsten. De frameworkadapters behandelen een bewijs als noodzakelijk bewijsmateriaal, niet als bewijs dat er een extern effect heeft plaatsgevonden.

De keuze tussen zelf iets bouwen en een bibliotheek gebruiken weerspiegelt de keuze tussen zelf een JWT-bibliotheek schrijven en een geteste bibliotheek gebruiken: beide zijn redelijke opties; de bibliotheek bespaart tijd en verkleint het auditoppervlak; de aanpak vanaf nul dwingt je om elke primitief te begrijpen. Deze les leert je de aanpak vanaf nul, zodat je voor beide keuzes een stevige basis hebt.

## Kennistoets

Test je begrip voordat je verdergaat met de oefening.

**1. Een bewijs is ondertekend met de persoonlijke Ed25519-sleutel van de agent. De auditor heeft alleen de openbare sleutel. Kan de auditor het bewijs offline verifiëren?**

<details>
<summary>Antwoord</summary>

Ja, voor cryptografische verificatie zijn alleen de openbare sleutel en de ondertekende bytes nodig. De
auditor moet de geaccepteerde openbare sleutel nog steeds onafhankelijk van het bewijs verkrijgen en vastleggen.
Nadat die vertrouwensconfiguratie is ingesteld, is er geen netwerkoproep nodig.
</details>

**2. Een aanvaller wijzigt het veld `policy_id` van een bewijs om te beweren dat het onder een soepeler beleid viel. De handtekening was over de oorspronkelijke payload gezet. Wat gebeurt er tijdens de verificatie?**

<details>
<summary>Antwoord</summary>

De verificatie mislukt. De handtekening is berekend over de canonieke bytes van de oorspronkelijke payload; het wijzigen van een payloadveld verandert die bytes, waardoor de handtekening ongeldig wordt. De aanvaller zou de privésleutel nodig hebben om een nieuwe geldige handtekening te maken, maar die heeft de aanvaller niet.
</details>

**3. Waarom bevat het bewijs een `tool_args_hash` en `result_hash` in plaats van de onbewerkte argumenten en het resultaat?**

<details>
<summary>Antwoord</summary>

Twee redenen. Ten eerste moet het bewijs mogelijk worden gearchiveerd of verzonden in omgevingen waar het lekken van de onbewerkte inhoud (PII, bedrijfsgegevens) een probleem vormt. Hashing houdt het bewijs klein en de inhoud privé; de auditor verifieert of de hash overeenkomt met een afzonderlijk opgeslagen kopie van de daadwerkelijke inhoud. Ten tweede hebben hashes een vaste grootte; een bewijs met hashes heeft dus een begrensde grootte, ongeacht hoe groot de invoer en uitvoer waren.
</details>

**4. Het veld `previous_receipt_hash` koppelt elk bewijs aan zijn voorganger. Als een aanvaller in het geheim één bewijs uit het midden van een keten verwijdert, wat wordt dan ongeldig?**

<details>
<summary>Antwoord</summary>

Elk bewijs dat na het verwijderde bewijs kwam. De velden `previous_receipt_hash` komen niet meer overeen met de daadwerkelijke keten (omdat het bewijs waarnaar ze verwezen niet meer bestaat, of omdat de keten nu naar een andere voorganger verwijst). Om de verwijdering te verbergen, zou de aanvaller elk later bewijs opnieuw moeten ondertekenen, waarvoor de privésleutel van de uitgever nodig is. Een nieuwe handtekening met een andere sleutel wordt afgekeurd wanneer die met de sleutel van de uitgever wordt gecontroleerd.
</details>

**5. Een bewijs wordt zonder problemen geverifieerd. Bewijst dat dat de actie van de agent correct, deugdelijk of beleidsconform was?**

<details>
<summary>Antwoord</summary>

Nee. Met een vastgelegde sleutel en ketencontext bewijst een geldig bewijs dat de handtekening aan de ondertekenaar kan worden toegeschreven,
dat de inhoud integer is en dat er een koppeling is met de gepresenteerde voorganger. Het bewijst NIET dat de
actie correct was of is uitgevoerd, dat het beleid is geëvalueerd, dat het tijdstempel
betrouwbaar is, of dat de set records volledig is. Dit is de belangrijkste grens in deze les.
</details>

## Oefening

Open `code_samples/18-signed-receipts.ipynb` en voltooi alle vier de secties:

1. **Sectie 1**: Onderteken je eerste bewijs en verifieer het.
2. **Sectie 2**: Knoei met het bewijs en kijk hoe de verificatie mislukt.
3. **Sectie 3**: Bouw een keten van drie bewijzen en verifieer de integriteit van de keten.
4. **Sectie 4**: Pas het patroon toe op een agent die met het Microsoft Agent Framework is gebouwd: omhul een toolaanroep met het ondertekenen van een bewijs en verifieer het bewijs vervolgens onafhankelijk.

**Extra uitdaging 1:** breid het bewijsschema uit met een extra veld naar keuze (bijvoorbeeld een aanvraag-ID voor tracering), werk de canonieke ondertekeningslogica bij zodat het veld erin wordt opgenomen en bevestig dat het bewijs nog steeds de heen-en-terugverificatie doorstaat. Wijzig vervolgens het veld na ondertekening en bevestig dat de verificatie mislukt. Zo moet je begrijpen hoe elke byte van de canonieke codering bijdraagt aan de handtekening.

**Extra uitdaging 2:** bereken de SHA-256-hash van twee van je bewijzen samen (voeg hun canonieke bytes samen in een deterministische volgorde) en neem de resulterende digest vóór ondertekening op als een nieuw veld in een derde bewijs. Verifieer dat alle drie de bewijzen nog steeds de heen-en-terugverificatie doorstaan. Je hebt zojuist een inclusiebewijs in één stap gebouwd: iedereen met het derde bewijs kan aantonen dat de eerste twee bestonden toen het werd ondertekend, zonder hun inhoud te hoeven onthullen. Dit is het patroon dat bewijzen met selectieve openbaarmaking op grote schaal gebruiken (Merkle-commitments, RFC 6962).

## Conclusie

Cryptografische bewijzen geven AI-agents een controlespoor dat:

- **Onafhankelijk verifieerbaar is met vastgelegde vertrouwenssleutels**: een partij met geaccepteerde openbare sleutels en ondertekende bytes kan dit verifiëren zonder afhankelijk te zijn van een dienst.
- **Manipulatie zichtbaar maakt**: elke wijziging maakt de handtekening ongeldig.
- **Overdraagbaar is**: een bewijs is een klein JSON-bestand; het kan overal worden gearchiveerd, verzonden en geverifieerd.
- **Aansluit bij standaarden**: gebouwd op Ed25519 (RFC 8032), JCS (RFC 8785) en SHA-256, allemaal breed toegepaste primitieven.

Ze zijn geen vervanging voor invoervalidatie, beleidsafdwinging, toelating door de uitvoerder,
bewijs van uitkomsten, volledigheidscontroles of identiteitsinfrastructuur. Ze vormen een basis
voor die lagen. In gereguleerde workflows of workflows met meerdere organisaties maken bewijzen specifieke
verklaringen van uitgevers onafhankelijk controleerbaar met de eigen vertrouwensconfiguratie van de auditor.

De belangrijkste les: bewijzen tonen aan dat een bepaalde sleutel bepaalde
inhoud heeft ondertekend. Een meegestuurd tijdstempel is een verklaring van de ondertekenaar, tenzij het afzonderlijk van een tijdattest is voorzien. Een
bewijs toont niet aan dat de inhoud waar was, dat een actie is uitgevoerd of dat de
set records volledig is. Houd die onderscheidingen scherp in het oog.

## Controlelijst voor productie

Wanneer je klaar bent om deze les achter je te laten en agents met ondertekende bewijzen in een echte omgeving in te zetten:

- [ ] **Haal de ondertekeningssleutel van de laptop van de ontwikkelaar af.** Gebruik Azure Key Vault, AWS KMS of een hardwarebeveiligingsmodule. De privésleutel waarmee je bewijzen ondertekent, mag nooit in broncodebeheer of in platte tekst op applicatiemachines staan.
- [ ] **Stel vertrouwen in verificatiesleutels in.** Publiceer sleutels via een JWK Set of register en laat vertrouwende partijen vervolgens de geaccepteerde uitgeversidentiteit, sleutelset en het rotatiebeleid vastleggen buiten afzonderlijke bewijzen om. Een ingesloten sleutel alleen is geen vertrouwensanker.
- [ ] **Veranker de keten extern.** Schrijf de hash van de meest recente ketenkop periodiek naar een transparantielogboek (Sigstore Rekor, een RFC 3161-tijdstempelautoriteit of een tweede intern systeem), zodat een externe partij kan bevestigen dat „deze keten op dit moment bestond”.
- [ ] **Sla bewijzen onveranderlijk op.** Opslag van blobs die alleen toevoegingen toestaat (Azure Storage met onveranderbaarheidsbeleid, AWS S3 Object Lock) voorkomt dat een insider de geschiedenis op de opslaglaag herschrijft.
- [ ] **Bepaal de bewaartermijn.** Veel nalevingsregimes vereisen bewaring gedurende meerdere jaren. Plan voor de groei van bewijzen (elk bewijs is ~500 bytes; een agent die 10K aanroepen per dag doet, produceert ~1.8 GB per jaar).
- [ ] **Leg vast wat bewijzen niet afdekken.** Bewijzen tonen toeschrijving, integriteit en volgorde aan. Je draaiboek moet expliciet vermelden welke aanvullende controles (invoervalidatie, beleidsafdwinging, snelheidsbeperking, identiteitsinfrastructuur) naast bewijzen deel uitmaken van je governance-aanpak.

### Nog vragen over het beveiligen van AI-agents?

Word lid van de [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord) om andere cursisten te ontmoeten, deel te nemen aan inloopspreekuren en antwoord te krijgen op je vragen over AI-agents.

## Verder dan deze les

Deze les behandelt het ondertekenen van afzonderlijke bewijzen en reeksen die met hashes aan elkaar zijn gekoppeld. Dezelfde primitieven kunnen worden gecombineerd tot verschillende geavanceerdere patronen die je kunt tegenkomen naarmate je governance-aanpak volwassener wordt:

- **Selectieve openbaarmaking.** Wanneer de velden van een bewijs afzonderlijk zijn vastgelegd (Merkle-boom in RFC 6962-stijl), kun je specifieke velden aan specifieke auditors tonen en bewijzen dat de rest ongewijzigd is, zonder die te onthullen. Handig wanneer hetzelfde bewijs zowel aan een uitgebreide audit moet voldoen (die volledigheid vereist) als aan regelgeving voor gegevensminimalisatie zoals de AVG (die wil dat de auditor zo weinig mogelijk te zien krijgt).
- **Intrekking van bewijzen.** Als een ondertekeningssleutel is gecompromitteerd, heb je een manier nodig om alle bewijzen die met die sleutel zijn ondertekend vanaf een bepaald moment als onbetrouwbaar aan te merken. Standaardpatronen: kortlevende ondertekeningssleutels in combinatie met een gepubliceerde intrekkingslijst, of een transparantielogboek met intrekkingsvermeldingen.
- **Bilaterale bewijzen / bewijzen met gesplitste handtekening.** Sommige implementaties splitsen de ondertekende payload in een helft van vóór de uitvoering (`authorization_*`) en een helft van na de uitvoering (`result_*`), elk met een eigen handtekening. Dit is handig wanneer de autorisatiebeslissing en het waargenomen resultaat door verschillende actoren of op verschillende momenten worden geproduceerd. Dit kan als aanvulling boven op de bewijsindeling uit deze les worden gebruikt.
- **Payloads samenstellen.** Een bewijs verzegelt de bytes die je in `result_hash` plaatst. Payloads uit de praktijk zijn vaak rijker dan het resultaat van één toolaanroep: redeneringen voorafgaand aan de beslissing (modelvoorspelling, overwogen opties, bewijs en de volledigheid ervan, risicoprofiel, verantwoordingsketen, resultaat van de controle) kunnen allemaal in de payload staan en door één bewijs worden verzegeld. Zo blijft de bewijsindeling minimaal, terwijl payloadschema's per domein kunnen evolueren.
- **Conformiteit tussen implementaties.** Meerdere onafhankelijke implementaties van dezelfde bewijsindeling (Python, TypeScript, Rust, Go) verifiëren elkaar aan de hand van gedeelde testvectoren. Als je je eigen implementatie bouwt, bevestigt validatie aan de hand van gepubliceerde vectoren de compatibiliteit van de wire-indeling.
- **Migratie naar postkwantumcryptografie.** Ed25519 wordt tegenwoordig breed toegepast, maar is niet bestand tegen kwantumcomputers. Een `alg`-label op zich is geen migratie: een profiel moet de ML-DSA-sleutelcodering, canoniek ondertekende bytes, verificatie, beleid voor vertrouwende partijen, bescherming tegen downgrade-aanvallen en overgangssemantiek definiëren. Plan en test een overgang met dubbele handtekeningen aan de hand van gedeelde vectoren voordat je compatibiliteitsclaims doet.

## Aanvullende bronnen

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">IETF Internet-Draft: Ondertekende beslissingsbewijzen voor toegangsbeheer tussen machines</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Verantwoorde AI voor Microsoft Foundry</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Digitaal handtekeningalgoritme op Edwards-curven (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: Canonical JSON-indelingsschema (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: Certificatentransparantie</a> (Merkle-boomconstructie gebruikt door bewijzen met selectieve openbaarmaking)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, Tutorial 33: Offline verifieerbare beslissingsbewijzen</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Conformiteitstestvectoren voor meerdere implementaties</a> voor de bewijsindeling die in deze les wordt gebruikt (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">Documentatie van PyNaCl</a> (Ed25519 in Python)

## Vorige les

[Lokale AI-agents maken](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->