[Vaata õppevideot: tehisaruagentide turvamine krüptograafiliste tõenditega](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Microsofti sisutiim lisab õppevideo ja pisipildi pärast ühendamist, järgides 14. / 15. õppetunni mustrit.)_

# Tehisaruagentide turvamine krüptograafiliste tõenditega

## Sissejuhatus

Selles õppetunnis käsitletakse järgmist:

- Miks on tehisaruagentide auditijäljed olulised nõuetele vastavuse, silumise ja usalduse jaoks.
- Mis on krüptograafiline tõend ja kuidas see erineb allkirjastamata logikirjest.
- Kuidas luua agendi tööriistakutse kohta allkirjastatud tõend tavalises Pythonis.
- Kuidas kontrollida tõendit võrguühenduseta ja tuvastada selle muutmist.
- Kuidas ühendada tõendid ahelaks nii, et ühe eemaldamine või ümberjärjestamine lõhub ahela.
- Mida tõendid tõestavad ja mida need selgesõnaliselt ei tõesta.

## Õpieesmärgid

Pärast selle õppetunni läbimist oskad:

- Tuvastada probleemid, mille tõttu on agendi tegevuste krüptograafiline päritolutõend vajalik.
- Luua kanoonilise JSON-andmesisu kohta Ed25519-ga allkirjastatud tõendi.
- Kontrollida tõendit sõltumatult, kasutades ainult allkirjastaja avalikku võtit.
- Tuvastada muutmist, kontrollides muudetud tõendit uuesti.
- Koostada räsiahelaga ühendatud tõendite jada ja selgitada, miks ahel on oluline.
- Eristada, mida tõendid tõestavad (võtmega seostamist, terviklust ja järjestust) ja mida need ei tõesta (tegevuse õigsust ja poliitika põhjendatust).

## Probleem: sinu agendi auditijälg

Kujuta ette, et oled Contoso Traveli jaoks juurutanud tehisaruagendi. Agent loeb klientide päringuid, kutsub valikute leidmiseks välja lendude API ja broneerib kliendi nimel kohti. Eelmisel kvartalil töötles agent 50 000 broneeringut.

Täna saabub audiitor. Ta esitab lihtsa küsimuse: „Näidake mulle, mida teie agent tegi.”

Annad üle oma logifailid. Audiitor vaatab need läbi ja esitab keerulisema küsimuse: „Kuidas ma tean, et neid logisid ei ole muudetud?”

See ongi auditijälje probleem. Enamik praeguseid agendilahendusi tugineb järgmisele:

- **Rakenduslogid**: agendi enda kirjutatud ja muudetavad igaühele, kellel on juurdepääs failisüsteemile.
- **Pilve logimisteenused**: muutmine on platvormi tasemel tuvastatav, kuid ainult siis, kui audiitor usaldab platvormi operaatorit.
- **Andmebaasi tehingulogid**: sobivad hästi andmebaasimuudatuste, kuid mitte suvaliste tööriistakutsete jaoks.

Ükski neist ei vasta audiitori küsimusele, nõudmata, et audiitor kedagi usaldaks (sind, sinu pilveteenuse pakkujat või andmebaasi tarnijat). Sisekasutuses on selline usaldus sageli vastuvõetav. Reguleeritud töökoormuste puhul (rahandus, tervishoid ja kõik, millele kohaldub ELi tehisintellektimäärus)see nii ei ole.

Krüptograafilised tõendid leevendavad seda probleemi, muutes allkirjastatud väite sõltumatult
kontrollitavaks. Audiitor vajab endiselt eraldi alust, et usaldada allkirjastamisvõtit ja
väite koostanud komponenti. Tõendisse lisatud võti tõestab sisemist kooskõla,
mitte väljastaja identiteeti ega seda, kus nõudeid jõustatakse.

## Mis on krüptograafiline tõend?

Tõend on digitaalallkirjaga allkirjastatud JSON-objekt, mis salvestab agendi tegevuse.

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

Minimaalne tõend näeb välja järgmine:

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

Selle toimimise tagavad kolm omadust:

1. **Allkiri**. Agendi lüüs allkirjastab tõendi Ed25519 privaatvõtmega. Igaüks, kellel on vastav avalik võti, saab allkirja võrguühenduseta kontrollida. Kontrolliv osapool peab selle võtme eelnevalt fikseerima või hankima selle väljaspool tõendit asuvast usaldusväärsest registrist. Mis tahes allkirjastatud välja muutmine muudab allkirja kehtetuks.

2. **Kanooniline kodeering**. Enne allkirjastamist serialiseeritakse tõend JSON-i kanoonimise skeemi järgi (JCS, RFC 8785). See tagab, et sama loogilise tõendi loovad teostused annavad baiditäpselt ühesuguse väljundi. Ilma kanoonimiseta annaksid erinevad JSON-i serialiseerijad sama sisu kohta erinevad allkirjad.

3. **Räsiahel**. Väli `previous_receipt_hash` seob iga tõendi sellele eelnevaga. Tõendi eemaldamine või ümberjärjestamine lõhub esitatud jada. Jada kärpimise või allkirjastaja tehtud ümberkirjutuse tuvastamiseks on vaja ka fikseeritud ahela praegust tippu, sõltumatult tunnistatud kontrollpunkti või autentitud suletud kogumi kohustust.

Koos annavad need omadused kolm tagatist:

- **Võtmega seostamine**: see võti allkirjastas selle sisu. Organisatsiooni või inimese identiteedi tõendamiseks on vaja usaldusväärset seost võtmega.
- **Terviklus**: sisu ei ole pärast allkirjastamist muutunud.
- **Järjestus kontrollitud jadas**: see tõend on seotud nimetatud eelkäijaga.

## Tõendi loomine Pythonis

Tõendi loomiseks ei ole vaja spetsiaalset teeki. Krüptograafilised primitiivid on laialdaselt kättesaadavad ja loogika mahub mõnekümnele Pythoni koodireale.

Praktilised harjutused failis `code_samples/18-signed-receipts.ipynb` näitavad kogu töövoogu. Lähtekoodihalduses olev fail `code_samples/18-signed-receipts.execution-receipt.json` salvestab viimase puhta käivituse täpse märkmiku räsi, Pythoni keskkonna, lahtrite arvu ja kontrollid, muutmata õppetunni salvestatud väljundeid. Kokkuvõtlik versioon:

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

See ongi kogu allkirjastamise töövoog. Märkmiku harjutused selgitavad iga sammu.

## Tõendi kontrollimine ja muutmise tuvastamine

Kontrollimine on pöördtehe:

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

See funktsioon võtab sisendiks tõendi ja väljastaja avaliku võtme ning tagastab `True` kui allkiri on kehtiv, ja `False` vastasel juhul, sealhulgas vigase sisendi korral. Ei võrgupäringuid ega kontrolliteenust: kui sul on väljastaja võti, toimub kontrollimine täielikult kohapeal ja võrguühenduseta. Endiselt on vaja võtit, mis on hangitud mujalt kui tõendist endast.

Muutmise tuvastamise näitamiseks tehakse märkmikus järgmist:

1. Luuakse kehtiv tõend ja kinnitatakse, et see läbib kontrolli.
2. Muudetakse välja `tool_args_hash` ühte baiti.
3. Käivitatakse kontroll uuesti ja nähakse, et see nurjub.
4. Muudetakse tõendit uuesti, kuid seekord allkirjastatakse see ründaja loodud võtmega ja lisatakse see võti tõendisse.

Neljandale sammule tasub tähelepanu pöörata. See tõend on sisemiselt kooskõlaline: selle allkiri kehtib sisu ja selles oleva võtme suhtes, seega läbib see tõendis oleva võtmega kontrolli. Kontroll nurjub ainult väljastaja tegeliku võtmega. Teine ja kolmas samm tabavad ründaja, kes ei vaevunud uuesti allkirjastama; neljas samm tabab selle, kes seda tegi.

See on praktiline näide sellest, et tõendite muutmine on tuvastatav: allkirjastatud välja mis tahes muudatus rikub allkirja, tingimusel et kontrollid võtmega, mida ründaja ei ole andnud. Objekt `signature` jääb ise allkirjastatud baitidest välja, mistõttu peab kontrollimiseks kasutatav võti pärinema mujalt kui tõendist.

## Mitmeetapiliste agentide tõendite aheldamine

Üks allkirjastatud tõend kaitseb üht tegevust. Tõendite ahel kaitseb tegevuste jada.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Iga tõend salvestab sellele eelneva tõendi räsi. Teise tõendi märkamatuks eemaldamiseks peaks ründaja kas:

- Muutma kolmanda tõendi välja `previous_receipt_hash` väärtust (rikub kolmanda tõendi allkirja), VÕI
- Võltsima muudetud kolmandale tõendile uue allkirja (nõuab agendi privaatvõtit).

Kui privaatvõti asub riistvaralises võtmehoidlas ja kontrollijad kontrollivad iga tõendit sõltumatult hangitud väljastaja avaliku võtmega (avaldatud JWK Set või fikseeritud konfiguratsiooniväärtus), ei saa kumbagi rünnet avastamata ellu viia. Võtme avaldamisest igas tõendis ei piisa: ründaja saab tõendi oma võtmega uuesti allkirjastada ja selle võtme asemele lisada; see on testjuht `04_resigned_receipt.json`.

Märkmikus tehakse läbi järgmine:

1. Kolmest tõendist koosneva ahela koostamine.
2. Kontrollimine, kas iga tõendi `previous_receipt_hash` vastab eelneva tõendi tegelikule räsile.
3. Keskel asuva tõendi muutmine ja nägemine, et ahel katkeb täpselt selles kohas.

Nii saad luua auditijälje, mida väline audiitor saab kontrollida oma
fikseeritud väljastajavõtmete ja ahela kontrollpunktide abil, usaldamata sinu muudetavat logihoidlat.

## Mida tõendid tõestavad (ja mida need ei tõesta)

See on õppetunni kõige olulisem osa. Tõendid on võimsad, kuid nende võimalused on piiratud.

**Tõendid tõestavad kolme asja:**

1. **Võtmega seostamine**: konkreetne võti allkirjastas konkreetse andmesisu.
2. **Terviklus**: andmesisu ei ole pärast allkirjastamist muutunud.
3. **Järjestus esitatud ja kontrollitud jadas**: see tõend on seotud nimetatud eelkäijaga.

**Tõendid EI tõesta järgmist:**

1. **Õigsus**: et agendi tegevus oli õige. Vale vastuse tõendit saab allkirjastada sama edukalt kui õige vastuse oma.
2. **Poliitikale vastavus**: et väljas `policy_id` viidatud poliitikat tegelikult hinnati või et see oleks kontrollimisel seda tegevust lubanud. Tõend salvestab väidetu, mitte selle, mida jõustati.
3. **Võtmeülene identiteet**: tõend ütleb: „see võti allkirjastas selle sisu”. See ei ütle: „see inimene andis selleks loa”. Võtme seostamiseks inimese või organisatsiooniga on vaja eraldi identiteeditaristut (kataloog, avalike võtmete register jne).
4. **Sisendite tõepärasus**: kui agent saab manipuleeritud viiba ja tegutseb selle põhjal, salvestab tõend tegevuse täpselt. Tõendid järgnevad sisendi valideerimisele ega asenda seda.
5. **Täitmine või mõju tegelikus maailmas**: kutsejärgne tõend salvestab selle, mis väljastaja väitel juhtus. Vastuvõtmise tõendamine või välise mõju ühitamine nõuab tõendeid tegelikult täitjalt või teenusepakkuja piirilt.
6. **Täielikkus**: puuduv tõend võib tähendada, et tegevus blokeeriti, jäeti välja, läks kaduma või jäi tõendamisega hõlmamata. Puudumine muutub tõendiks ainult autentitud suletud kogumis.
7. **Usaldusväärne aeg**: allkirjastatud ajatempel tõestab, et allkirjastaja kasutas seda väärtust, mitte et väärtus oli õige. Usaldusväärne aeg nõuab eraldi ajaautorit või tunnistatud kontrollpunkti.

**Tõendis olev võti ei ole kontrollimiseks kasutatav võti.** See järeldub kolmandast punktist ja on koht, kus see erinevus peab muutma sinu koodi, mitte ainult arusaama. Ülaltoodud näites olev `public_key` on seal selleks, et näide oleks iseseisvalt toimiv. Kontrollija ei tohi seda kunagi usaldada. Igaüks võib võtta tõendi, seda muuta, oma loodud võtmega allkirjastada ja selle võtme tõendisse lisada; tulemus läbib suurepäraselt kontrolli iseenda võtmega. See on testjuht `04_resigned_receipt.json` failis `sample_receipts/`ja seepärast võtab `verify_receipt` ülal võtme argumendina, selle asemel et seda tõendist lugeda. Hangi väljastaja võti sõltumatult, allpool oleva tootmiskeskkonna kontrollnimekirja JWK Set-ist või muust eelnevalt fikseeritud usaldusankrust, ja kontrolli sellega. Samas ümbrises saabunud võtmega kontrollitud allkiri tõestab ainult seda, et ümbris on sisemiselt kooskõlaline.

See piir on oluline kahel põhjusel:

- See näitab, milleks tõendid kasulikud on: agendi käitumise auditeeritavaks ja selle muutmise tuvastatavaks tegemiseks ka üle organisatsioonipiiride.
- See näitab, milliseid lisakihte veel vajad: sisendi valideerimine (6. õppetund), poliitika jõustamine (lühidalt käsitletud allpool)ja identiteeditaristu (ei kuulu selle õppetunni teemasse).

Levinud viga on eeldada, et „meil on tõendid” tähendab „meie tegevus on ohjatud”. Nii see ei ole. Tõendid on vundament. Ohje on süsteem, mille sellele ehitad.

## Kinnitaja allkirja sidumine täpse tegevusega

Ülaltoodud kolmas punkt väärib eraldi jaotist: tegevustõend ütleb „see võti allkirjastas selle sisu”, mitte kunagi „inimene andis selleks loa”. Suure riskiga tegevuste puhul (tagasimaksed, kustutamised, pangaülekanded)saab eraldi kinnitaja allkirja siduda täpse tegevusega. Selle võtme seostamine inimesega ja inimese kohaloleku kontrollimine jäävad eraldi ülesanneteks.

Järgmine märkmik `code_samples/human-authorization-receipts.ipynb` lisab teist liiki tõendi, `human.approval.v1`, mis kasutab õppetunni tõenditega sama ümbrise vormi (tüübiga andmesisu, mille kanoonilised JCS-baidid on Ed25519-ga allkirjastatud ja mille `signature` objekt asub allkirjastatud baitidest väljaspool). Kinnitaja võti allkirjastab **täieliku kanoonilise tegevuse ja selle räsi**; agendi võti allkirjastab väite, mis sisaldab **sama tegevuse räsi** ja välja `parent_approval_ref`, mis on kinnituse `receipt_hash` ning järgib sama tava nagu `previous_receipt_hash` ülal koostatud ahelas. Üks `verify_chain` kontrollib mõlemat artefakti, kasutades **eraldi fikseeritud võtmeplatvorme** (kinnitaja võtmed ja agendi võtmed), nii et kooditee on ühine, kuid autoriteedid jäävad alati eraldi.

Selle abil saavutatav omadus täpselt sõnastatuna: *fikseeritud kinnitaja võti allkirjastas täpselt selle
tegevuse ja agendi võti allkirjastas hiljem väite, mis sisaldas sama tegevuse räsi.*
See on kasulik tõendusmaterjal, kuid ei tõesta iseenesest tegevuse täitmist.
Täitmise kontrollimiseks tuleb täpne kinnitus reserveerida ja üks kord ära kasutada
tegeliku täitja piiril; teenusepakkuja teadmata tulemused peavadki jääma teadmata,
mitte käivitama pimesi uut katset. Märkmiku keeldumise testjuhud kontrollivad tõendiahela kihti:

- muutmine, volituste ärakasutamine, võltsitud võtmed kummalgi poolel ja vigane sisend;
- **aegunud volitus**: endiselt kehtiv allkiri lükatakse siiski tagasi, sest poliitika versioon on muutunud, kinnitaja võti on fikseeritud registrist välja roteeritud või kinnitus aegus enne antud kontrolliaega;
- **räsi asendamine**: kehtivalt allkirjastatud tegevustõend viitab *tegelikule* kinnitusele, mis on seotud *teistsuguse* kanoonilise tegevusega.

Iga nurjumine annab erineva keeldumispõhjuse, nii et audiitor saab keeldumist lugedes aru, kas volitus aegus või väidetav tegevus muutus. Kontrollimine on kirjutuskaitstud ja korratav: see ei kasuta kinnitust ära ega kutsu teenusepakkujat välja. Eraldi täitja vajab püsivat atomaarset korduskasutuskaitset ning selgelt määratletud edu, nurjumise ja teadmata tulemusi. Inimese kinnituse tõend on selle õppetunni jaoks loodud õppeotstarbeline konstruktsioon, mitte tõenditüüp, mille määratleb `draft-farley-acta-signed-receipts`.

## Tootmiskeskkonna viited

Selle õppetunni Pythoni kood on tahtlikult minimaalne, et saaksite lugeda iga rida ja mõista täpselt, mis toimub. Tootmiskeskkonnas on teil kaks võimalust:

1. **Ehitage otse krüptograafiliste algprimitiivide peale.** Ülal näidatud 50 reast piisab paljudeks kasutusjuhtudeks. PyNaCl (Ed25519) ja `jcs` pakett (kanoniline JSON) on hästi hooldatud ja auditeeritud teegid.

2. **Kasutage tootmiskõlblikku tõenditeeki.** Mitmed avatud lähtekoodiga projektid rakendavad sama mustrit lisafunktsioonidega (võtmete vahetamine, paketiverifitseerimine, JWK Seti levitamine, integreerimine poliitikamootoritega):
   - Allkirjastamisprotsess kasutab JCS-i ja allkirja ulatuse kokkuleppeid sõltumatus IETF-i Interneti mustandis ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), redaktsioon 02). Selle õppetunni lihtne õpetlik tõend erineb mustandi `{payload, signature}` ümbrisest ning seda ei esitata mustandile vastava rakendusena. Mustand avaldab selle traadivormingut kasutavate rakenduste jaoks ühise vastavustestide komplekti ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)).
   - Microsoft Agent Governance Toolkit seob tõendid Cedari-põhiste poliitikaotsustega; täielikku näidet vaadake selle hoidla õpetusest 33.
   - Paketid `protect-mcp` (npm) ja `@veritasacta/verify` (npm) pakuvad Node’il põhinevat tõendite allkirjastamise ja võrguühenduseta verifitseerimise rakendust, mis on mõeldud mis tahes MCP-serveri varustamiseks võltsimiskindla auditijäljega. See hõlmab kaasallkirjastamist ootavat voogu, kus peatatud toiming väljastab toimingu kokkuvõttega seotud heakskiidutõendi (töölauavoo puhul WebAuthni toel) — sama heakskiidutõendi mustrit nagu ülaltoodud inimese autoriseerimise märkmikus.
   - Pythoni SDK **[nobulex](https://github.com/arian-gogani/nobulex)** (`pip install nobulex`) pakub Pythonis sama Ed25519 + JCS allkirjastamismustrit LangChaini ja CrewAI integratsioonidega. See sisaldab avaldatud rakendusteüleseid valideerimistestide vektoreid ning vastavuskaardistust, mille panus tehti [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210) kaudu.
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** pakub täiendavat täpse toimingu jõustamise kihti: võrguühenduseta verifitseeritavad heakskiidutõendid, fikseeritud WebAuthni või kvoorumi volitused, ühekordne kasutamine täituri piiril ning selgesõnaline määramatu tulemuse käsitlus. Selle raamistikuliidesed käsitlevad tõendit vajaliku tõendusmaterjalina, mitte tõendina selle kohta, et väline mõju tegelikult ilmnes.

Otsus, kas kirjutada enda lahendus või kasutada teeki, sarnaneb otsusele, kas kirjutada ise JWT teek või kasutada testitud teeki: mõlemad on mõistlikud; teek säästab aega ja vähendab auditeeritavat pinda; nullist kirjutamine sunnib mõistma iga algprimitiivi. See õppetund õpetab nullist alustamise viisi, et teil oleks mõlema valiku jaoks vajalik alus.

## Teadmiste kontroll

Kontrollige oma arusaamist enne praktilise harjutuse juurde asumist.

**1. Tõend on allkirjastatud agendi privaatse Ed25519 võtmega. Audiitoril on ainult avalik võti. Kas audiitor saab tõendit võrguühenduseta verifitseerida?**

<details>
<summary>Vastus</summary>

Jah, krüptograafiliseks verifitseerimiseks on vaja ainult avalikku võtit ja allkirjastatud baite. Audiitor
peab siiski hankima aktsepteeritud avaliku võtme tõendist sõltumatult ja selle fikseerima.
Pärast sellise usalduskonfiguratsiooni loomist pole võrgupäringut vaja.
</details>

**2. Ründaja muudab tõendi välja `policy_id`, et väita, nagu oleks selle suhtes rakendatud leebemat poliitikat. Allkiri on antud algse kasuliku sisu kohta. Mis juhtub verifitseerimise käigus?**

<details>
<summary>Vastus</summary>

Verifitseerimine nurjub. Allkiri arvutati algse kasuliku sisu kanooniliste baitide põhjal; mis tahes kasuliku sisu välja muutmine muudab neid baite, mis muudab allkirja kehtetuks. Värske kehtiva allkirja loomiseks vajaks ründaja privaatvõtit, mida tal pole.
</details>

**3. Miks sisaldab tõend toorargumentide ja tulemuse asemel välju `tool_args_hash` ja `result_hash`?**

<details>
<summary>Vastus</summary>

Sellel on kaks põhjust. Esiteks võib tõendit olla vaja arhiveerida või edastada keskkondades, kus toorsisu (isikuandmete või äriandmete) lekitamine on probleem. Räsimine hoiab tõendi väiksena ja sisu privaatsena; audiitor kontrollib, kas räsi vastab tegeliku sisu eraldi talletatud koopiale. Teiseks on räsid fikseeritud suurusega; räsisid sisaldava tõendi suurus on piiratud olenemata sisendite ja väljundite suurusest.
</details>

**4. Väli `previous_receipt_hash` seob iga tõendi eelkäijaga. Kui ründaja kustutab ahela keskelt vaikselt ühe tõendi, mis muutub kehtetuks?**

<details>
<summary>Vastus</summary>

Kõik kustutatud tõendile järgnevad tõendid. Nende väljad `previous_receipt_hash` ei vasta enam tegelikule ahelale (sest viidatud tõendit enam pole või osutab ahel nüüd teisele eelkäijale). Kustutamise varjamiseks peaks ründaja kõik hilisemad tõendid uuesti allkirjastama, milleks on vaja väljaandja privaatvõtit. Mis tahes muu võtmega antud kordusallkiri ei läbi kontrolli väljaandja võtme vastu.
</details>

**5. Tõendi verifitseerimine õnnestub. Kas see tõestab, et agendi toiming oli õige, põhjendatud või poliitikaga kooskõlas?**

<details>
<summary>Vastus</summary>

Ei. Fikseeritud võtme ja ahela konteksti korral tõendab kehtiv tõend allkirja omistamist,
sisu terviklust ja seost esitatud eelkäijaga. See EI tõenda, et
toiming oli õige või teostati, et poliitikat hinnati, et ajatempel on
usaldusväärne või et kirjete kogum on täielik. See on selle õppetunni kõige olulisem piirang.
</details>

## Praktiline harjutus

Avage `code_samples/18-signed-receipts.ipynb` ja läbige kõik neli jaotist:

1. **Jaotis 1**: allkirjastage oma esimene tõend ja verifitseerige see.
2. **Jaotis 2**: muutke tõendit ja jälgige, kuidas verifitseerimine nurjub.
3. **Jaotis 3**: looge kolmest tõendist koosnev ahel ja verifitseerige ahela terviklus.
4. **Jaotis 4**: rakendage mustrit Microsoft Agent Frameworkiga loodud agendile: mähkige tööriistakutse tõendi allkirjastamisse ja verifitseerige seejärel tõend sõltumatult.

**Lisaväljakutse 1:** laiendage tõendi skeemi enda valitud lisaväljaga (näiteks jälituseks mõeldud päringu ID-ga), uuendage kanoonilist allkirjastamisloogikat nii, et see väli kaasataks, ja veenduge, et tõendit saab endiselt verifitseerimise kaudu edasi-tagasi teisendada. Seejärel muutke välja pärast allkirjastamist ja veenduge, et verifitseerimine nurjub. See sunnib teid mõistma, kuidas kanoonilise kodeeringu iga bait allkirja mõjutab.

**Lisaväljakutse 2:** arvutage kahe oma tõendi SHA-256 räsid (ühendage nende kanoonilised baidid deterministlikus järjekorras) ja põimige saadud kokkuvõte enne allkirjastamist kolmanda tõendi uue väljana sisse. Veenduge, et kõiki kolme tõendit saab endiselt verifitseerimise kaudu edasi-tagasi teisendada. Olete just loonud üheastmelise kaasamise tõestuse: igaüks, kellel on kolmas tõend, saab tõestada, et kaks esimest olid selle allkirjastamise ajal olemas, ilma et nende sisu oleks vaja avaldada. See on muster, mida valikulise avalikustamisega tõendid suures mahus kasutavad (Merkle’i sidendid, RFC 6962).

## Kokkuvõte

Krüptograafilised tõendid annavad tehisintellekti agentidele auditijälje, mis on:

- **Fikseeritud usalduse korral sõltumatult verifitseeritav**: aktsepteeritud avalike võtmete ja allkirjastatud baitidega osapool saab tõendi verifitseerida teenusest sõltumata.
- **Võltsimise tuvastamist võimaldav**: iga muudatus muudab allkirja kehtetuks.
- **Teisaldatav**: tõend on väike JSON-fail; seda saab arhiveerida, edastada ja kõikjal verifitseerida.
- **Standarditega kooskõlas**: põhineb Ed25519-l (RFC 8032), JCS-il (RFC 8785) ja SHA-256-l, mis kõik on laialt kasutatavad algprimitiivid.

Need ei asenda sisendi valideerimist, poliitika jõustamist, täituri vastuvõttu,
tulemuse tõendusmaterjali, täielikkuse kontrolle ega identiteeditaristut. Need on nende kihtide
alus. Reguleeritud või mitut organisatsiooni hõlmavates töövoogudes võimaldavad tõendid audiitoril
väljaandja konkreetseid väiteid audiitori enda usalduskonfiguratsiooni alusel sõltumatult kontrollida.

Kõige olulisem järeldus: tõendid näitavad, et konkreetne võti allkirjastas konkreetse
sisu. Kaasas olev ajatempel on allkirjastaja väide, välja arvatud juhul, kui see on eraldi ajatempliga tõestatud. Tõend
ei tõesta, et selle sisu oli tõene, et toiming teostati või et
kirjete kogum on täielik. Pidage neid eristusi alati selgelt meeles.

## Tootmise kontroll-loend

Kui olete valmis sellelt õppetunnilt edasi liikuma ja juurutama päriskeskkonnas tõenditega allkirjastatud agente:

- [ ] **Viige allkirjastamisvõti arendaja sülearvutist ära.** Kasutage Azure Key Vaulti, AWS KMS-i või riistvaralist turvamoodulit. Tõendeid allkirjastav privaatvõti ei tohi kunagi olla lähtekoodihoidlas ega rakendusmasinates lihttekstina.
- [ ] **Seadistage verifitseerija võtmete usaldus.** Avaldage võtmed JWK Seti või registri kaudu, seejärel fikseerige osapoolte süsteemides vastuvõetav väljaandja identiteet, võtmekomplekt ja rotatsioonipoliitika üksikutest tõenditest sõltumatult. Üksnes tõendisse lisatud võti ei ole usaldusankur.
- [ ] **Ankurdage ahel väliselt.** Kirjutage uusima ahela tipu räsi regulaarselt läbipaistvuslogisse (Sigstore Rekor, RFC 3161 ajatempliteenistus või teine sisemine süsteem), et väline osapool saaks kinnitada: „see ahel oli sel ajal olemas“.
- [ ] **Talletage tõendid muutmatult.** Ainult lisamist võimaldav objektisalvestus (muutmatuseeskirjadega Azure Storage, AWS S3 Object Lock) takistab siseringi isikul salvestuskihis ajalugu ümber kirjutamast.
- [ ] **Otsustage säilitustähtaeg.** Paljud vastavusraamistikud nõuavad mitmeaastast säilitamist. Kavandage tõendite hulga kasvu (iga tõend on umbes 500 baiti; 10 000 kutset päevas tegev agent tekitab umbes 1,8 GB aastas).
- [ ] **Dokumenteerige, mida tõendid ei hõlma.** Tõendid näitavad omistatavust, terviklust ja järjestust. Teie käitusjuhendis tuleks selgesõnaliselt loetleda, millised lisakontrollid (sisendi valideerimine, poliitika jõustamine, kiiruse piiramine, identiteeditaristu) teie juhtimisraamistikus tõendite kõrval rakenduvad.

### Kas teil on tehisintellekti agentide turvalisuse kohta veel küsimusi?

Liituge [Microsoft Foundry Discordiga](https://aka.ms/ai-agents/discord), et kohtuda teiste õppijatega, osaleda konsultatsioonitundides ja saada vastused oma tehisintellekti agentide küsimustele.

## Sellest õppetunnist edasi

See õppetund käsitleb üksikute tõendite allkirjastamist ja räsiahelaid. Samadest algprimitiividest saab kokku panna mitu keerukamat mustrit, millega võite oma juhtimisraamistiku arenedes kokku puutuda:

- **Valikuline avalikustamine.** Kui tõendi väljadele on eraldi sidendid loodud (RFC 6962 stiilis Merkle’i puu), saate avaldada konkreetseid välju konkreetsetele audiitoritele ja tõestada, et ülejäänud väljad pole muutunud, ilma neid avaldamata. Kasulik siis, kui sama tõend peab vastama nii põhjalikule auditile (mis nõuab täielikkust) kui ka andmete minimeerimist nõudvatele eeskirjadele, näiteks GDPR-ile (mille kohaselt peaks audiitor nägema vaid vajalikku).
- **Tõendi tühistamine.** Kui allkirjastamisvõti satub ohtu, vajate viisi, kuidas alates kindlast ajahetkest märkida kõik selle võtmega allkirjastatud tõendid mitteusaldusväärseks. Levinud mustrid: lühikese kehtivusajaga allkirjastamisvõtmed koos avaldatud tühistamisloendiga või tühistamiskannetega läbipaistvuslogi.
- **Kahepoolne / osaliselt allkirjastatud tõend.** Mõned rakendused jagavad allkirjastatud kasuliku sisu täitmiseelseks (`authorization_*`) ja täitmisjärgseks (`result_*`) pooleks, millel on eraldi allkirjad. See on kasulik, kui autoriseerimisotsuse ja vaadeldud tulemuse koostavad eri osalised või need tekivad eri aegadel. See täiendab käesolevas õppetunnis õpetatud tõendivormingut.
- **Kasuliku sisu koostamine.** Tõend sulgeb mis tahes baidid, mille sisestate väljale `result_hash`. Päriselus kasutatavad kasulikud sisud on sageli rikkalikumad kui ühe tööriistakutse tulemus: otsuse-eelne arutluskäik (mudeli ennustus, kaalutud valikud, tõendid ja nende täielikkus, riskiseisukoht, vastutusahel, kontrollpunkti tulemus) võib kõik paikneda ühes tõendiga suletud kasulikus sisus. Nii jääb tõendivorming minimaalseks, samal ajal kui kasuliku sisu skeemid saavad valdkondade kaupa areneda.
- **Rakendustevaheline vastavus.** Sama tõendivormingu mitu sõltumatut rakendust (Python, TypeScript, Rust, Go) kontrollivad üksteist ühiste testvektorite põhjal. Kui loote enda rakenduse, kinnitab selle valideerimine avaldatud vektorite põhjal ühilduvust traadivorminguga.
- **Üleminek kvantijärgsele krüptograafiale.** Ed25519 on tänapäeval laialt kasutusel, kuid pole kvantkindel. Ainuüksi silt `alg` ei tähenda üleminekut: profiil peab määratlema ML-DSA võtme kodeeringu, allkirjastatud baitide kanoonilise vormi, verifitseerimise, usaldavate osapoolte poliitika, allapoole versiooni alandamise vastased kaitsemeetmed ja ülemineku semantika. Enne ühilduvusväidete esitamist kavandage ja testige kahe allkirjaga üleminekut ühiste testvektorite põhjal.

## Lisamaterjalid

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">IETF-i Interneti mustand: masinatevahelise juurdepääsukontrolli allkirjastatud otsusetõendid</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Vastutustundlik tehisintellekt Microsoft Foundrys</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Edwardsi kõvera digitaalallkirja algoritm (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: JSON-i kanoonimise skeem (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: sertifikaatide läbipaistvus</a> (valikulise avalikustamisega tõendites kasutatav Merkle’i puu ehitus)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, õpetus 33: võrguühenduseta verifitseeritavad otsusetõendid</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Rakendustevahelise vastavuse testvektorid</a> selles õppetunnis kasutatava tõendivormingu jaoks (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">PyNaCli dokumentatsioon</a> (Ed25519 Pythonis)

## Eelmine õppetund

[Kohalike tehisintellekti agentide loomine](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->