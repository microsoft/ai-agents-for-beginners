[Vaata õppevideo: tehisintellekti agentide kaitsmine krüptograafiliste kviitungitega](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Õppevideo ja pisipildi lisab Microsofti sisutiim pärast ühendamist, lähtudes õppetunni 14 / 15 mustrist.)_

# Tehisintellekti agentide kaitsmine krüptograafiliste kviitungitega

## Sissejuhatus

Selles õppetunnis käsitleme järgmist:

- Miks on tehisintellekti agentide auditijäljed olulised vastavuse, silumise ja usalduse seisukohalt.
- Mis on krüptograafiline kviitung ja mille poolest see erineb allkirjastamata logikirjest.
- Kuidas luua agendi tööriistakutse kohta allkirjastatud kviitung lihtsas Pythonis.
- Kuidas kviitungit võrguühenduseta kontrollida ja rikkumist tuvastada.
- Kuidas kviitungeid aheldada nii, et ühe eemaldamine või järjestuse muutmine katkestab ahela.
- Mida kviitungid tõendavad ja mida need selgesõnaliselt ei tõenda.

## Õpieesmärgid

Pärast selle õppetunni läbimist oskate:

- Tuvastada tõrkejuhtumeid, mis tingivad vajaduse agentide toimingute krüptograafilise päritolu tõendamise järele.
- Luua kanoonilise JSON-i koormuse põhjal Ed25519 allkirjaga kviitungi.
- Kontrollida kviitungit sõltumatult, kasutades ainult allkirjastaja avalikku võtit.
- Tuvastada rikkumist, käivitades muudetud kviitungi kontrolli uuesti.
- Koostada räsiahelaga kviitungite jada ja selgitada, miks see ahel oluline on.
- Mõista piiri selle vahel, mida kviitungid tõendavad (omistamine, terviklus, järjestus) ja mida need ei tõenda (toimingu õigsus, poliitika põhjendatus).

## Probleem: teie agendi auditijälg

Kujutlege, et olete juurutanud Contoso Traveli jaoks tehisintellekti agendi. Agent loeb klientide päringuid, kutsub valikute otsimiseks välja lendude API ja broneerib klientide nimel kohti. Eelmisel kvartalil töötles agent 50 000 broneeringut.

Täna saabub audiitor. Ta küsib lihtsa küsimuse: „Näidake, mida teie agent tegi.“

Annate talle oma logifailid. Audiitor vaatab neid ja küsib keerulisema küsimuse: „Kuidas ma tean, et neid logisid pole muudetud?“

See on auditijälje probleem. Enamik agentide juurutusi tugineb praegu järgmisele:

- **Rakenduse logid**: mille kirjutab agent ise ja mida saab muuta igaüks, kellel on juurdepääs failisüsteemile.
- **Pilvelogimise teenused**: mis on platvormi tasemel rikkumiskindlad, kuid ainult juhul, kui audiitor usaldab platvormi operaatorit.
- **Andmebaasi tehingulogid**: mis sobivad andmebaasimuudatuste jaoks, kuid mitte suvaliste tööriistakutsete jaoks.

Ükski neist ei vasta audiitori küsimusele, nõudmata audiitorilt kellegi usaldamist (teid, teie pilveteenuse pakkujat või andmebaasi müüjat). Sisekasutuseks on selline usaldus sageli vastuvõetav. Reguleeritud töökoormuste puhul (rahandus, tervishoid ja kõik, millele kohaldub ELi tehisintellekti määrus), see aga nii ei ole.

Krüptograafilised kviitungid piiritlevad seda probleemi, võimaldades allkirjastatud avaldust sõltumatult
kontrollida. Audiitor vajab endiselt väljaspool süsteemi saadud põhjust usaldada allkirjastamisvõtit ja
avaldust loonud komponenti. Manustatud võti tõendab sisemist kooskõla,
mitte väljastaja identiteeti ega jõustamise asukohta.

## Mis on krüptograafiline kviitung?

Kviitung on JSON-objekt, mis salvestab, mida agent tegi, ja on digiallkirjaga allkirjastatud.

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

Minimaalne kviitung näeb välja nii:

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

Töö teevad ära kolm omadust:

1. **Allkiri**. Agendi lüüs allkirjastab kviitungi Ed25519 privaatvõtmega. Igaüks, kellel on vastav avalik võti, saab allkirja võrguühenduseta kontrollida. Usaldav osapool peab selle võtme fikseerima või hankima selle usaldusväärsest registrist väljaspool kviitungit. Mis tahes allkirjastatud välja muutmine muudab allkirja kehtetuks.

2. **Kanooniline kodeering**. Enne allkirjastamist serialiseeritakse kviitung JSON-i kanoonilise esituse skeemi abil (JCS, RFC 8785). See tagab, et sama loogilise kviitungi loovad kaks teostust annavad baiditäpselt identse väljundi. Ilma kanoonilise esituseta annaksid erinevad JSON-i serialiseerijad sama sisu korral erineva allkirja.

3. **Räsiahel**. Väli `previous_receipt_hash` seob iga kviitungi sellele eelneva kviitungiga. Kviitungi eemaldamine või ümberjärjestamine katkestab esitatud jada. Kärpimise või allkirjastaja kontrollitud ümberkirjutamise tuvastamiseks on vaja ka fikseeritud praegust ahela lõpp-punkti, sõltumatult tunnistatud kontrollpunkti või autentitud suletud hulga kohustust.

Üheskoos annavad need omadused kolm garantiid:

- **Võtmega seostamine**: see võti allkirjastas selle sisu. Organisatsiooni või isiku identiteedi kinnitamiseks on vaja usaldusväärset võtme seostamist.
- **Terviklus**: sisu pole pärast allkirjastamist muutunud.
- **Järjestus kontrollitud jadas**: see kviitung viitab sellele eelnevale kviitungile.

## Kviitungi loomine Pythonis

Kviitungi loomiseks pole vaja eriteeki. Krüptograafilised algtegurid on laialdaselt kättesaadavad ning loogika mahub mõnekümnesse Pythoni ritta.

Praktilised harjutused failis `code_samples/18-signed-receipts.ipynb` juhendavad teid läbi kogu töövoo. Versioonihalduse all olev `code_samples/18-signed-receipts.execution-receipt.json` salvestab täpse märkmiku räsi, Pythoni keskkonna, lahtrite arvu ja viimase puhta käivituse kontrollid, muutmata õppetunni salvestatud väljundeid. Lühikokkuvõte:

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

See on kogu allkirjastamise töövoog. Märkmikus olevad harjutused tutvustavad iga sammu.

## Kviitungi kontrollimine ja rikkumise tuvastamine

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

See funktsioon võtab kviitungi ja väljastaja avaliku võtme ning tagastab `True` kui allkiri kehtib, ja `False` muul juhul, sealhulgas siis, kui sisend on vigane. Võrgupäringut ega kontrollimisteenust pole vaja: kui väljastaja võti on käes, toimub kontroll täielikult kohalikult ja võrguühenduseta. Vaja on siiski seda võtit, mis peab pärinema mujalt kui kviitungist endast.

Rikkumise tuvastamist näitab märkmik järgmiste sammudega:

1. Kehtiva kviitungi loomine ja selle kehtivuse kinnitamine.
2. Ühe baidi muutmine väljas `tool_args_hash` .
3. Kontrolli uuesti käivitamine ja selle nurjumise nägemine.
4. Kviitungi uuesti rikkumine, kuid seekord allkirja andmine ründaja loodud võtmega ja selle võtme kviitungisse lisamine.

Neljas samm väärib põhjalikku läbimõtlemist. See kviitung on sisemiselt kooskõlaline: selle allkiri kehtib kviitungi sisu ja selles sisalduva võtme suhtes, mistõttu kontrollimine kviitungis oleva võtme abil õnnestub. See ebaõnnestub alles siis, kui kontrollimiseks kasutatakse väljastaja tegelikku võtit. Teine ja kolmas samm tabavad ründaja, kes ei vaevunud uuesti allkirjastama; neljas samm tabab selle, kes seda tegi.

See on praktiline näide sellest, et kviitungid näitavad rikkumist: mis tahes allkirjastatud välja muutmine rikub allkirja, eeldusel et kontrollite võtmega, mida ründaja ei andnud. Objekt `signature` ise jääb allkirjastatud baitidest välja, mistõttu peab kontrollimiseks kasutatav võti pärinema mujalt kui kviitungist.

## Kviitungite aheldamine mitmeastmeliste agentide jaoks

Üks allkirjastatud kviitung kaitseb üht toimingut. Kviitungite ahel kaitseb toimingute jada.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Iga kviitung talletab sellele eelneva kviitungi räsi. Kviitungi 2 märkamatuks eemaldamiseks peaks ründaja tegema üht järgmistest:

- Muuta kviitungi 3 välja `previous_receipt_hash` , (mis rikub kviitungi 3 allkirja)VÕI
- Luua muudetud kviitungile 3 uus allkiri (selleks on vaja agendi privaatvõtit).

Kui privaatvõti asub riistvaralises võtmehoidlas ja kontrollijad kontrollivad iga kviitungit väljastaja avaliku võtmega, mis on hangitud sõltumatult (avalik JWK Set või fikseeritud konfiguratsiooniväärtus), pole kumbki rünnak tuvastamatult teostatav. Võtme avaldamisest iga kviitungi sees ei piisa: ründaja võib allkirjastada kviitungi uuesti oma võtmega ja lisada selle võtme asemele, mis on näidis `04_resigned_receipt.json`.

Märkmik tutvustab järgmisi samme:

1. Kolmest kviitungist koosneva ahela loomine.
2. Kontrollimine, et iga kviitungi `previous_receipt_hash` vastab sellele eelneva kviitungi tegelikule räsile.
3. Ühe keskmise kviitungi rikkumine ja selle nägemine, kuidas ahel täpselt selles kohas katkeb.

Nii saate luua auditijälje, mida väline audiitor saab kontrollida oma
fikseeritud väljastajavõtmete ja ahela kontrollpunktide abil, usaldamata teie muudetavat logihoidlat.

## Mida kviitungid tõendavad (ja mida need ei tõenda)

See on selle õppetunni kõige olulisem osa. Kviitungid on võimsad, kuid nende võimalused on piiritletud.

**Kviitungid tõendavad kolme asja:**

1. **Omistamine**: konkreetne võti allkirjastas konkreetse koormuse.
2. **Terviklus**: koormus pole pärast allkirjastamist muutunud.
3. **Järjestus esitatud ja kontrollitud jadas**: see kviitung viitab sellele eelnevale kviitungile.

**Kviitungid EI tõenda:**

1. **Õigsust**: et agendi toiming oli õige. Kviitungi saab allkirjastada vale vastuse kohta sama hõlpsalt kui õige vastuse kohta.
2. **Poliitikale vastavust**: et viidatud poliitikat väljas `policy_id` tegelikult hinnati või et see oleks selle toimingu lubanud, kui seda oleks kontrollitud. Kviitung talletab väite, mitte seda, mida jõustati.
3. **Identiteeti, mis ulatub võtmest kaugemale**: kviitung ütleb: „See võti allkirjastas selle sisu.“ See ei ütle: „See inimene andis selleks loa.“ Võtme sidumiseks isiku või organisatsiooniga on vaja eraldi identiteeditaristut (kataloogi, avalike võtmete registrit jne.).
4. **Sisendite tõesust**: kui agent saab manipuleeritud viiba ja tegutseb selle põhjal, salvestab kviitung toimingu tõetruult. Kviitungid asuvad sisendi valideerimisest allpool ega asenda seda.
5. **Täitmist ega tegelikku mõju**: pärast väljakutset loodud kviitung talletab selle väljastaja väite toimunu kohta. Käivitamise tõendamiseks või välise mõju kooskõlastamiseks on vaja tõendeid tegeliku täitja või teenusepakkuja piiril.
6. **Täielikkust**: puuduv kviitung võib tähendada, et toiming blokeeriti, jäeti välja, läks kaotsi või seda ei instrumenteeritud. Puudumine muutub tõendiks ainult autentitud suletud hulga piires.
7. **Usaldusväärset aega**: allkirjastatud ajatempel tõendab, et allkirjastaja esitas selle väärtuse, mitte seda, et väärtus oli õige. Usaldusväärseks ajaks on vaja eraldi ajateenust või tunnistatud kontrollpunkti.

**Kviitungis olev võti pole võti, millega kontrollite.** See tuleneb punktist 3 ning on üks koht, kus see eristus peab muutma teie koodi, mitte ainult arusaama. Näites ülal olev `public_key` on seal selleks, et näide oleks iseseisev. Kontrollija ei tohi seda kunagi usaldada. Igaüks võib võtta kviitungi, seda muuta, allkirjastada enda loodud võtmega ja lisada selle võtme; tulemus läbib kontrolli iseenda suhtes suurepäraselt. See on võltsimine `04_resigned_receipt.json` väljal `sample_receipts/`ja sellepärast `verify_receipt` ülal võtab võtme argumendina, selle asemel et lugeda seda kviitungist. Hankige väljastaja võti sõltumatult, allpool olevast tootmiskeskkonna kontrollnimekirja JWK Setist või mõnest muust varem fikseeritud usaldusankrust, ja kontrollige kviitungit selle võtmega. Allkirja kontrollimine võtmega, mis saabus samas ümbrises, tõendab ainult seda, et ümbris on sisemiselt kooskõlaline.

See piir on oluline kahel põhjusel:

- See näitab, milleks kviitungid kasulikud on: muuta agentide käitumine auditeeritavaks ja rikkumist tuvastavaks ka organisatsioonide vahel.
- See näitab, milliseid lisakihte teil veel vaja on: sisendi valideerimine (6. õppetund), poliitika jõustamine (käsitletakse lühidalt allpool)ja identiteeditaristu (ei kuulu selle õppetunni käsitlusalasse).

Levinud viga on eeldada, et „meil on kviitungid“ tähendab „meil on juhtimine“. See pole nii. Kviitungid on alus. Juhtimine on süsteem, mille sellele alusele ehitate.

## Kinnitaja allkirja sidumine täpse toiminguga

Ülaltoodud punkt 3 väärib omaette jaotist: toimingukviitung ütleb „see võti allkirjastas selle sisu“, mitte kunagi „inimene andis selleks loa“. Suure riskiga toimingute puhul (tagasimaksed, kustutamised, pangaülekanded), saab eraldi kinnitaja allkirjaga siduda täpse toimingu. Selle võtme sidumine inimesega ja inimese kohaloleku kontrollimine jäävad eraldi kohustusteks.

Jätkumärkmik `code_samples/human-authorization-receipts.ipynb` lisab teise kviitungitüübi, `human.approval.v1`, mis kasutab sama ümbrise kuju nagu õppetunni kviitungid (tüübitud koormuse, mis on allkirjastatud Ed25519 abil selle kanooniliste JCS-baitide põhjal, kusjuures `signature` objekt jääb allkirjastatud baitidest välja). Kinnitaja võti allkirjastab **kanoonilise toimingu tervikuna ja selle kokkuvõtte**; agendi võti allkirjastab väite, mis sisaldab **sama toimingu kokkuvõtet** ja `parent_approval_ref`, ning `receipt_hash` kinnituse kohta, samal viisil nagu `previous_receipt_hash` ülaltoodud ahelas. Üks `verify_chain` kontrollib mõlemat artefakti, kasutades **eraldi fikseeritud võtmeregistreid** (kinnitaja võtmeid ja agendi võtmeid), nii et kooditee on ühine, kuid volitused mitte kunagi.

Selle omaduse saab täpselt sõnastada järgmiselt: *fikseeritud kinnitaja võti allkirjastas selle täpse
toimingu ning agendi võti allkirjastas hiljem avalduse, mis sisaldas sama toimingu kokkuvõtet.*
See on kasulik tõend, kuid iseenesest ei tõenda see, et toiming teostati. Täitmise
kontrollimiseks tuleb täpne kinnitus ka reserveerida ja ühekordselt ära kasutada tegeliku
täitja piiril; teenusepakkuja teadmata tulemused peavad jääma teadmata, mitte olema
pimesi uuesti proovitud. Märkmiku tõrketestide näited kontrollivad kviitungite ahela kihti:

- rikkumine, segaduses vahendaja, võltsitud võtmed mõlemal poolel ja vigane sisend;
- **aegunud volitus**: allkiri on endiselt kehtiv, kuid toiming lükatakse sellest hoolimata tagasi, sest poliitika versioon on muutunud, kinnitaja võti on fikseeritud registrist eemaldatud või kinnitus aegus enne etteantud kontrolliaega;
- **kokkuvõtte asendamine**: kehtivalt allkirjastatud toimingukviitung, mis viitab *tegelikule* kinnitusele, mis seob *teistsuguse* kanoonilise toimingu.

Iga tõrke korral tagastatakse eraldi põhjus, nii et tagasilükkamist lugev audiitor saab aru, kas volitus aegus või väidetav toiming muutus. Kontrollimine on kirjutuskaitstud ja korratav: see ei kasuta kinnitust ära ega kutsu teenusepakkujat välja. Eraldi täitja vajab püsivat ja aatomilist korduskasutuse kaitset ning selgesõnalisi edu-, nurjumis- ja määramatu tulemuse olekuid. Inimkinnituse kviitung on selle õppetunni jaoks loodud õppeotstarbeline kombinatsioon, mitte kviitungitüüp, mille määratleb `draft-farley-acta-signed-receipts`.

## Tootmiskeskkonna viited

Selle õppetunni Pythoni kood on tahtlikult minimaalne, et saaksid lugeda iga rida ja mõista täpselt, mis toimub. Tootmiskeskkonnas on sul kaks võimalust:

1. **Loo lahendus otse krüptograafiliste algtehete peale.** Eespool näidatud 50 reast piisab paljudeks kasutusjuhtudeks. PyNaCl (Ed25519) ja `jcs` pakett (kanoniline JSON) on hästi hooldatud ja auditeeritud teegid.

2. **Kasuta tootmiskeskkonna jaoks mõeldud kviitungiteeki.** Mitu avatud lähtekoodiga projekti rakendavad sama mustrit lisafunktsioonidega (võtmete rotatsioon, pakktõendamine, JWK Seti levitamine, integratsioon poliitikamootoritega):
   - Allkirjastamisprotsess kasutab JCS-i ja allkirja ulatuse kokkuleppeid sõltumatus IETF-i Interneti mustandis ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), redaktsioon 02). Selles õppetunnis kasutatav lihtne õppeotstarbeline kviitung erineb mustandi `{payload, signature}` ümbrisest ega ole mõeldud nõuetele vastava teostusena. Mustand avaldab ühise vastavustestide komplekti ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) teostustele, mis sihivad selle andmevahetusvormingut.
   - Microsoft Agent Governance Toolkit seob kviitungid Cedaril põhinevate poliitikaotsustega; vaata selle hoidla õpetust 33, kus on terviklik näide.
   - Paketid `protect-mcp` (npm) ja `@veritasacta/verify` (npm) pakuvad Node.js-il põhinevat kviitungite allkirjastamise ja võrguühenduseta kontrollimise teostust. Need on mõeldud kasutamiseks iga MCP-serveri ümber, et luua võltsimiskindel auditijälg, sealhulgas kaasallkirja ootav voog, kus peatatud toiming väljastab toimingu räsi külge seotud kinnituskviitungi (töölauavoos WebAuthni abil), mis kasutab sama kinnituskviitungi mustrit nagu eespool olev inimvolituse märkmik.
   - Teek **[nobulex](https://github.com/arian-gogani/nobulex)** Python SDK (`pip install nobulex`) pakub sama Ed25519 + JCS-i allkirjastamismustrit Pythonis koos LangChaini ja CrewAI integratsioonidega, sealhulgas avaldatud ristvalideerimise testvektorite ja vastavusvastendusega, mille panus pärineb [OWASP PR-ist #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** pakub täiendavat täpse toimingu jõustamise kihti: võrguühenduseta kontrollitavad kinnituskviitungid, fikseeritud WebAuthni või kvoorumi volitus, ühekordne kasutamine täituri piiril ning selgesõnaline määramatu tulemuse käsitlemine. Selle raamistikuliideste jaoks on kviitung vajalik tõend, mitte tõend selle kohta, et väline mõju tegelikult ilmnes.

Otsus, kas luua oma lahendus või kasutada teeki, sarnaneb otsusega, kas kirjutada oma JWT-teek või kasutada testitud teeki: mõlemad on mõistlikud; teek säästab aega ja vähendab auditeeritavat koodipinda; nullist lahenduse loomine sunnib sind iga algtehet mõistma. Selles õppetunnis õpetatakse nullist loomise teed, et sul oleks mõlema valiku jaoks vajalik alus.

## Teadmiste kontroll

Pane oma teadmised proovile enne praktilise ülesande juurde asumist.

**1. Kviitung on allkirjastatud agendi privaatse Ed25519 võtmega. Audiitoril on ainult avalik võti. Kas audiitor saab kviitungit võrguühenduseta kontrollida?**

<details>
<summary>Vastus</summary>

Jah, krüptograafiliseks kontrollimiseks on vaja ainult avalikku võtit ja allkirjastatud baite. Siiski peab
audiitor aktsepteeritud avaliku võtme hankima ja fikseerima kviitungist sõltumatult.
Pärast selle usalduskonfiguratsiooni loomist pole võrgupäringut vaja.
</details>

**2. Ründaja muudab kviitungi välja `policy_id` nii, et väita, nagu oleks selle suhtes rakendatud leebemat poliitikat. Allkiri tehti algse koormuse põhjal. Mis juhtub kontrollimisel?**

<details>
<summary>Vastus</summary>

Kontrollimine nurjub. Allkiri arvutati algse koormuse kanoniliste baitide põhjal; mis tahes koormuse välja muutmine muudab neid baite ja muudab allkirja kehtetuks. Uue kehtiva allkirja loomiseks vajaks ründaja privaatvõtit, mida tal pole.
</details>

**3. Miks sisaldab kviitung välja `tool_args_hash` ja välja `result_hash` toorargumentide ja tulemuse asemel?**

<details>
<summary>Vastus</summary>

Sellel on kaks põhjust. Esiteks võib kviitungit olla vaja arhiveerida või edastada keskkondades, kus toorsisu lekitamine ((isikuandmed, äriandmed)) on probleem. Räsi hoiab kviitungi väiksena ja sisu privaatsena; audiitor kontrollib, kas räsi vastab tegeliku sisu eraldi talletatud koopiale. Teiseks on räsid fikseeritud suurusega; räsisid sisaldava kviitungi suurus on piiratud, olenemata sisendite ja väljundite mahust.
</details>

**4. Väli `previous_receipt_hash` seob iga kviitungi eelkäijaga. Kui ründaja kustutab ahelast vaikselt ühe keskel oleva kviitungi, siis mis muutub kehtetuks?**

<details>
<summary>Vastus</summary>

Kõik kustutatud kviitungile järgnevad kviitungid. Nende väljade `previous_receipt_hash` väärtused ei vasta enam tegelikule ahelale (sest viidatud kviitungit enam pole või osutab ahel nüüd teisele eelkäijale). Kustutamise varjamiseks peaks ründaja kõik hilisemad kviitungid uuesti allkirjastama, milleks on vaja väljastaja privaatvõtit. Mis tahes muu võtmega tehtud uus allkiri ei läbi kontrolli väljastaja võtmega.
</details>

**5. Kviitungi kontrollimine õnnestub. Kas see tõestab, et agendi toiming oli õige, põhjendatud või poliitikaga kooskõlas?**

<details>
<summary>Vastus</summary>

Ei. Fikseeritud võtme ja ahela konteksti korral tõendab kehtiv kviitung allkirja omistamist,
sisu terviklust ja seost esitatud eelkäijaga. See EI tõenda, et
toiming oli õige või tehti ära, et poliitikat hinnati, et ajatempel on
usaldusväärne või et kirjete kogum on täielik. See on õppetunni kõige olulisem piirang.
</details>

## Praktiline ülesanne

Ava `code_samples/18-signed-receipts.ipynb` ja tee läbi kõik neli osa:

1. **1. osa**: Allkirjasta oma esimene kviitung ja kontrolli seda.
2. **2. osa**: Muuda kviitungit ja vaata, kuidas kontrollimine nurjub.
3. **3. osa**: Loo kolmest kviitungist koosnev ahel ja kontrolli ahela terviklust.
4. **4. osa**: Rakenda mustrit Microsoft Agent Frameworkiga loodud agendile: ümbritse tööriistakutse kviitungi allkirjastamisega ja kontrolli seejärel kviitungit sõltumatult.

**Lisaväljakutse 1:** laienda kviitungi skeemi enda valitud lisaväljaga (näiteks päringu ID jälitamiseks), uuenda kanoonilise allkirjastamise loogikat nii, et see hõlmaks välja, ja veendu, et kviitungit saab endiselt edasi-tagasi kontrollida. Seejärel muuda välja pärast allkirjastamist ja veendu, et kontrollimine nurjub. Nii saad aru, kuidas iga kanoonilise kodeeringu bait allkirja mõjutab.

**Lisaväljakutse 2:** arvuta kahest oma kviitungist SHA-256 räsi (liites nende kanoonilised baidid deterministlikus järjekorras kokku) ja lisa saadud kokkuvõte enne allkirjastamist kolmanda kviitungi uue väljana. Veendu, et kõiki kolme kviitungit saab endiselt edasi-tagasi kontrollida. Oled just loonud üheastmelise kaasatõenduse: igaüks, kellel on kolmas kviitung, saab tõendada, et kaks esimest olid allkirjastamise ajal olemas, ilma et nende sisu oleks vaja avaldada. Sellist mustrit kasutavad valikuliselt avaldatavad kviitungid suures mahus (Merkle'i tõendid, RFC 6962).

## Kokkuvõte

Krüptograafilised kviitungid annavad tehisintellekti agentidele auditijälje, mis on:

- **sõltumatult kontrollitav fikseeritud usalduse korral**: aktsepteeritud avalike võtmete ja allkirjastatud baitidega osapool saab seda kontrollida teenusest sõltumata.
- **muudatuste suhtes tuvastatav**: iga muudatus muudab allkirja kehtetuks.
- **teisaldatav**: kviitung on väike JSON-fail; seda saab arhiveerida, edastada ja kõikjal kontrollida.
- **standarditega kooskõlas**: põhineb Ed25519-l (RFC 8032-l), JCS-il (RFC 8785-l)ja SHA-256-l; kõik need on laialdaselt kasutusel olevad algtehnoloogiad.

Need ei asenda sisendi valideerimist, poliitika jõustamist, täituri lubamisreegleid,
tulemuse tõendeid, täielikkuse kontrolle ega identiteeditaristut. Need on nende kihtide
alus. Reguleeritud või mitut organisatsiooni hõlmavates töövoogudes võimaldavad kviitungid
audiitoril väljastaja konkreetseid väiteid sõltumatult enda usalduskonfiguratsiooni alusel kontrollida.

Kõige olulisem järeldus: kviitungid tõendavad, et konkreetne võti allkirjastas konkreetse
sisu. Kviitungis olev ajatempel on allkirjastaja väide, kui seda pole eraldi ajatempliga kinnitatud. Kviitung
ei tõenda, et selle sisu oli tõene, et toiming täideti või et
kirjete kogum on täielik. Hoia need eristused selgelt meeles.

## Tootmiskeskkonna kontrollnimekiri

Kui oled valmis sellelt õppetunnilt edasi liikuma ja juurutama kviitungitega allkirjastatud agente päriskeskkonnas:

- [ ] **Vii allkirjastamisvõti arendaja sülearvutist mujale.** Kasuta Azure Key Vaulti, AWS KMS-i või riistvaralist turvamoodulit. Kviitungeid allkirjastavat privaatvõtit ei tohi kunagi hoida lähtekoodihoidlas ega rakendusmasinates lihttekstina.
- [ ] **Loo kontrollija jaoks võtmete usaldus.** Avalda võtmed JWK Seti või registri kaudu ning lase usaldavatel osapooltel fikseerida aktsepteeritud väljastaja identiteet, võtmekomplekt ja rotatsioonipoliitika üksikutest kviitungitest sõltumatult. Ainult kviitungis olev võti ei ole usaldusankur.
- [ ] **Ankurda ahel väliselt.** Kirjuta uusima ahela päise räsi korrapäraselt läbipaistvuslogisse (näiteks Sigstore Rekorisse, RFC 3161 ajatempliteenusesse või teise ettevõttesisesesse süsteemi) et väline osapool saaks kinnitada: „see ahel oli sel ajal olemas”.
- [ ] **Talleta kviitungid muutmatult.** Ainult lisamist võimaldav plokksalvestus (Azure Storage koos muutmatuse poliitikatega, AWS S3 Object Lock) takistab siseringi isikul salvestuskihis ajalugu ümber kirjutamast.
- [ ] **Otsusta säilitustähtaeg.** Paljud vastavusnõuded näevad ette mitmeaastase säilitamise. Arvesta kviitungite mahu kasvuga (iga kviitung on ~500 baiti; agent, mis teeb päevas 10 000 kutset, toodab ~1,8 GB aastas).
- [ ] **Dokumenteeri, mida kviitungid ei hõlma.** Kviitungid tõendavad omistatavust, terviklust ja järjestust. Sinu käitusjuhendis tuleks selgesõnaliselt loetleda, millised lisakontrollid (sisendi valideerimine, poliitika jõustamine, päringumäära piiramine, identiteeditaristu) täiendavad sinu juhtimisraamistikus kviitungeid.

### Kas sul on tehisintellekti agentide turvalisuse kohta veel küsimusi?

Liitu [Microsoft Foundry Discordiga](https://aka.ms/ai-agents/discord) et kohtuda teiste õppijatega, osaleda vastuvõtuaegadel ja saada vastused oma tehisintellekti agentide küsimustele.

## Edasi selle õppetunni teemadest

Selles õppetunnis käsitletakse üksiku kviitungi allkirjastamist ja räsiahelaga järjestusi. Samad algtehnoloogiad sobivad kokku ka mitme täiustatud mustriga, millega võid juhtimisraamistiku arenedes kokku puutuda:

- **Valikuline avaldamine.** Kui kviitungi väljad on eraldi kinnitatud (RFC 6962 stiilis Merkle'i puuga), saad avaldada konkreetseid välju konkreetsetele audiitoritele ja tõendada, et ülejäänud väljad on muutmata, neid avaldamata. Kasulik juhul, kui sama kviitung peab vastama nii põhjaliku auditi nõuetele (mis nõuab täielikkust) kui ka andmete minimeerimise eeskirjadele, näiteks GDPR-ile (mis nõuavad, et audiitor näeks võimalikult vähe).
- **Kviitungi tühistamine.** Kui allkirjastamisvõti satub ohtu, vajad viisi, kuidas märkida kõik selle võtmega allkirjastatud kviitungid alates kindlast ajahetkest ebausaldusväärseks. Levinud mustrid: lühiajalised allkirjastamisvõtmed koos avaldatud tühistusloendiga või tühistamiskirjetega läbipaistvuslogi.
- **Kahepoolse / jagatud allkirjaga kviitungid.** Mõnes teostuses jagatakse allkirjastatud koormus täitmiseelseks (`authorization_*`) ja täitmisjärgseks (`result_*`) pooleks, millel on eraldi allkirjad. See on kasulik, kui volitusotsuse ja vaadeldud tulemuse loovad eri osapooled või need tekivad eri ajal. Seda saab lisada selles õppetunnis käsitletud kviitungivormingu peale.
- **Koormuse koostamine.** Kviitung pitseerib kõik baidid, mille sellesse lisad `result_hash`. Tegeliku elu koormused on sageli rikkalikumad kui ühe tööriistakutse tulemus: otsuse-eelne arutluskäik (mudeli ennustus, kaalutud valikud, tõendid ja nende täielikkus, riskipositsioon, vastutusahel, kontrollpunkti tulemus) võivad kõik kuuluda koormusse, mille pitseerib üks kviitung. Nii jääb kviitungivorming minimaalseks, samal ajal kui koormuse skeemid saavad valdkondade kaupa areneda.
- **Teostustevaheline vastavus.** Sama kviitungivormingu mitu sõltumatut teostust (Python, TypeScript, Rust, Go) kontrollivad üksteist ühiste testvektorite abil. Kui lood oma teostuse, kinnitab selle valideerimine avaldatud vektorite põhjal andmevahetusvorminguga ühilduvust.
- **Üleminek kvantijärgsele krüptograafiale.** Ed25519 on praegu laialdaselt kasutusel, kuid pole kvantkindel. Ainult `alg` sildi lisamine ei tähenda üleminekut: profiil peab määratlema ML-DSA võtme kodeeringu, kanoonilised allkirjastatud baidid, kontrollimise, usaldavate osapoolte poliitika, nõrgemale meetodile tagasimineku tõkestamise ja ülemineku semantika. Enne ühilduvuse väidete esitamist kavanda ja testi kahe allkirjaga üleminekut ühiste vektorite põhjal.

## Lisamaterjalid

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">IETF-i Interneti mustand: allkirjastatud otsusekviitungid masinatevahelise juurdepääsu kontrollimiseks</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Vastutustundlik tehisintellekt Microsoft Foundrys</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Edwards'i kõverate digitaalallkirja algoritm (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: JSON-i kanoniseerimise skeem (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: sertifikaatide läbipaistvus</a> (Merkle'i puu konstruktsioon, mida kasutavad valikuliselt avaldatavad kviitungid)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, õpetus 33: võrguühenduseta kontrollitavad otsusekviitungid</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Teostustevahelise vastavuse testvektorid</a> selles õppetunnis kasutatud kviitungivormingu jaoks (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">PyNacli dokumentatsioon</a> (Ed25519 Pythonis)

## Eelmine õppetund

[Kohalike tehisintellektiagentide loomine](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->