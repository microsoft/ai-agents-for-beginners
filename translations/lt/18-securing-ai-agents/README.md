[Žiūrėkite pamokos vaizdo įrašą: AI agentų apsauga naudojant kriptografinius kvitus](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Pamokos vaizdo įrašą ir miniatiūrą po sujungimo pridės „Microsoft“ turinio komanda, vadovaudamasi 14-os pamokos / 15-os pamokos šablonu.)_

# AI agentų apsauga naudojant kriptografinius kvitus

## Įvadas

Šioje pamokoje aptarsime:

- Kodėl AI agentų audito sekos svarbios atitikčiai, derinimui ir pasitikėjimui.
- Kas yra kriptografinis kvitas ir kuo jis skiriasi nuo nepasirašyto žurnalo įrašo.
- Kaip naudojant paprastą Python sukurti pasirašytą agento įrankio iškvietimo kvitą.
- Kaip patikrinti kvitą neprisijungus ir aptikti klastojimą.
- Kaip susieti kvitus, kad pašalinus arba pakeitus jų tvarką grandinė nutrūktų.
- Ką kvitai įrodo ir ko jie aiškiai neįrodo.

## Mokymosi tikslai

Baigę šią pamoką, gebėsite:

- Atpažinti gedimų scenarijus, dėl kurių agentų veiksmams reikia kriptografinės kilmės patvirtinimo.
- Sukurti Ed25519 pasirašytą kvitą, kurio turinys yra kanoninis JSON.
- Nepriklausomai patikrinti kvitą naudojant tik pasirašiusiojo viešąjį raktą.
- Aptikti klastojimą pakartotinai patikrinus pakeistą kvitą.
- Sukurti maišos grandine susietą kvitų seką ir paaiškinti, kodėl grandinė svarbi.
- Atpažinti ribą tarp to, ką kvitai įrodo (priskyrimą, vientisumą, tvarką) ir to, ko jie neįrodo (veiksmo teisingumo, politikos pagrįstumo).

## Problema: jūsų agento audito seka

Įsivaizduokite, kad įdiegėte AI agentą „Contoso Travel“. Agentas skaito klientų užklausas, kreipiasi į skrydžių API ir ieško variantų, o tada klientų vardu užsako vietas. Praėjusį ketvirtį agentas apdorojo 50 000 užsakymų.

Šiandien atvyksta auditorius. Jis užduoda paprastą klausimą: „Parodykite, ką darė jūsų agentas.“

Pateikiate jam žurnalo failus. Auditorius juos peržiūri ir užduoda sudėtingesnį klausimą: „Kaip galiu žinoti, kad šie žurnalai nebuvo redaguoti?“

Tai ir yra audito sekos problema. Dauguma šiandieninių agentų diegimų remiasi:

- **Programų žurnalais**: kuriuos rašo pats agentas ir kuriuos gali redaguoti kiekvienas, turintis prieigą prie failų sistemos.
- **Debesijos žurnalų paslaugomis**: kurios apsaugo nuo klastojimo platformos lygmeniu, bet tik tuo atveju, jei auditorius pasitiki platformos operatoriumi.
- **Duomenų bazių operacijų žurnalais**: kurie puikiai tinka duomenų bazės pakeitimams, bet ne savavališkiems įrankių iškvietimams.

Nė viena iš šių priemonių negali atsakyti į auditoriaus klausimą nereikalaudama, kad auditorius pasitikėtų kuo nors: (jumis, debesijos paslaugų teikėju, duomenų bazės tiekėju). Vidaus reikmėms toks pasitikėjimas dažnai priimtinas. Tačiau reguliuojamoms darbo apkrovoms (finansų, sveikatos priežiūros, bet kam, kam taikomas ES dirbtinio intelekto aktas), jis netinka.

Kriptografiniai kvitai padeda spręsti šią problemą, nes leidžia nepriklausomai
patikrinti pasirašytą teiginį. Vis dėlto auditorius turi turėti nuo kvito nepriklausomą pagrindą pasitikėti pasirašymo raktu ir
teiginį sukūrusiu komponentu. Kvite įterptas raktas įrodo vidinį nuoseklumą,
bet ne išdavėjo tapatybę ar vykdymo vietą.

## Kas yra kriptografinis kvitas?

Kvitas yra JSON objektas, kuriame užfiksuojama, ką padarė agentas, ir kuris pasirašomas skaitmeniniu parašu.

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

Minimalus kvitas atrodo taip:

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

Čia svarbios trys savybės:

1. **Parašas**. Kvitą pasirašo agento šliuzas, naudodamas privatųjį Ed25519 raktą. Kiekvienas, turintis atitinkamą viešąjį raktą, gali patikrinti parašą neprisijungęs. Tikrinanti šalis turi iš anksto nustatyti šį raktą arba gauti jį iš patikimo registro, esančio už kvito ribų. Pakeitus bet kurį pasirašytą lauką, parašas tampa negaliojantis.

2. **Kanoninis kodavimas**. Prieš pasirašant, kvitas serializuojamas naudojant JSON kanonizavimo schemą (JCS, RFC 8785). Taip užtikrinama, kad dvi įgyvendinimo versijos, sukuriančios tą patį loginį kvitą, pateiktų identiškus baitus. Be kanonizavimo skirtingi JSON serializatoriai tam pačiam turiniui sukurtų skirtingus parašus.

3. **Maišos grandinė**. Laukas `previous_receipt_hash` susieja kiekvieną kvitą su prieš jį buvusiu kvitu. Pašalinus kvitą arba pakeitus jų tvarką, pateikta seka nutrūksta. Norint aptikti sekos sutrumpinimą arba pasirašytojo kontroliuojamą perrašymą, taip pat reikia iš anksto nustatytos dabartinės grandinės galvutės, nepriklausomai paliudyto kontrolinio taško arba autentifikuoto uždaros aibės įsipareigojimo.

Kartu šios savybės suteikia tris garantijas:

- **Priskyrimas raktui**: šis raktas pasirašė šį turinį. Organizacijos ar asmens tapatybei nustatyti reikia patikimo rakto susiejimo.
- **Vientisumas**: nuo pasirašymo turinys nebuvo pakeistas.
- **Tvarka patikrintoje sekoje**: šis kvitas susietas su tuo ankstesniu kvitu.

## Kvito kūrimas naudojant Python

Norint sukurti kvitą, nereikia specialios bibliotekos. Kriptografiniai primityvai yra plačiai prieinami, o logikai įgyvendinti pakanka kelių dešimčių Python kodo eilučių.

Praktiniuose pratimuose `code_samples/18-signed-receipts.ipynb` nuosekliai aptariamas visas procesas. Šaltinio valdymo sistemoje esantis `code_samples/18-signed-receipts.execution-receipt.json` užfiksuoja tikslią užrašinės maišą, Python aplinką, langelių skaičių ir paskutinio švaraus vykdymo patikras, nekeisdamas pamokoje išsaugotų rezultatų. Trumpa santrauka:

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

Tai visas pasirašymo procesas. Užrašinės pratybose išsamiai aptariamas kiekvienas žingsnis.

## Kvito tikrinimas ir klastojimo aptikimas

Tikrinimas yra atvirkštinė operacija:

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

Ši funkcija gauna kvitą ir išdavėjo viešąjį raktą, tada grąžina `True` jei parašas galioja, ir `False` kitu atveju, įskaitant atvejus, kai įvesties duomenys netinkamai suformuoti. Nereikia nei tinklo ryšio, nei tikrinimo paslaugos: kai turite išdavėjo raktą, tikrinti galima visiškai vietoje ir neprisijungus. Tačiau vis tiek reikia turėti tą raktą, gautą ne iš paties kvito.

Kad pamatytumėte, kaip veikia klastojimo aptikimas, užrašinėje aptariama:

1. Galiojančio kvito sukūrimas ir patvirtinimas, kad jis sėkmingai patikrinamas.
2. Vieno `tool_args_hash` lauko baito pakeitimas.
3. Pakartotinis tikrinimas ir patikrinimo nesėkmės stebėjimas.
4. Kitas klastojimo atvejis: šį kartą kvitas iš naujo pasirašomas užpuoliko sugeneruotu raktu, o pats raktas įterpiamas į kvitą.

Verta atidžiau panagrinėti 4-ąjį žingsnį. Kvitas yra viduje nuoseklus: jo parašas atitinka turinį ir jame esantį raktą, todėl pagal kvite esantį raktą jis patikrinamas. Jis tikrinimo neišlaiko tik tada, kai tikrinamas pagal tikrąjį išdavėjo raktą. 2-asis ir 3-iasis žingsniai aptinka užpuoliką, kuris nesivargino pasirašyti iš naujo; 4-asis aptinka tą, kuris tai padarė.

Tai praktinis įrodymas, kad kvitai leidžia aptikti klastojimą: bet koks pasirašyto lauko pakeitimas panaikina parašo galiojimą, jei tikrinama pagal raktą, kurio nepateikė užpuolikas. Pats `signature` objektas nepatenka į pasirašytų baitų seką, todėl tikrinimui naudojamą raktą reikia gauti ne iš paties kvito.

## Kvitų susiejimas kelių žingsnių agentams

Vienas pasirašytas kvitas apsaugo vieną veiksmą. Kvitų grandinė apsaugo veiksmų seką.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Kiekviename kvite įrašoma ankstesnio kvito maiša. Norėdamas tyliai pašalinti 2-ąjį kvitą, užpuolikas turėtų:

- pakeisti 3-iojo kvito `previous_receipt_hash` lauką (ir taip panaikinti 3-iojo kvito parašo galiojimą), ARBA
- suklastoti naują parašą pakeistam 3-iajam kvitui (tam reikėtų agento privataus rakto).

Jei privatusis raktas laikomas aparatiniame raktų saugyklos įrenginyje, o tikrintojai kiekvieną kvitą tikrina pagal išdavėjo viešąjį raktą, gautą nepriklausomai, (paskelbtą JWK rinkinį arba iš anksto nustatytą konfigūracijos reikšmę), nė vienos atakos neįmanoma įvykdyti nepastebimai. Nepakanka kiekviename kvite paskelbti raktą: užpuolikas gali pasirašyti kvitą savo raktu ir įterpti jį vietoj ankstesnio, o tai yra bandomasis atvejis `04_resigned_receipt.json`.

Užrašinėje aptariama:

1. Trijų kvitų grandinės sudarymas.
2. Patikrinimas, ar kiekvieno kvito `previous_receipt_hash` atitinka tikrąją ankstesnio kvito maišą.
3. Vieno kvito grandinės viduryje klastojimas ir stebėjimas, kaip grandinė nutrūksta būtent toje vietoje.

Taip sukuriama audito seka, kurią išorinis auditorius gali patikrinti naudodamas savo
iš anksto nustatytus išdavėjo raktus ir grandinės kontrolinius taškus, nepasitikėdamas jūsų keičiamu žurnalų saugyklos turiniu.

## Ką kvitai įrodo (ir ko jie neįrodo)

Tai svarbiausia šios pamokos dalis. Kvitai yra galingi, tačiau jų galimybės ribotos.

**Kvitai įrodo tris dalykus:**

1. **Priskyrimą**: konkretus raktas pasirašė konkretų duomenų turinį.
2. **Vientisumą**: nuo pasirašymo duomenų turinys nebuvo pakeistas.
3. **Tvarką pateiktoje patikrintoje sekoje**: šis kvitas susietas su tuo ankstesniu kvitu.

**Kvitai NEĮRODO:**

1. **Teisingumo**: kad agento veiksmas buvo tinkamas. Kvitą galima pasirašyti už klaidingą atsakymą taip pat lengvai, kaip ir už teisingą.
2. **Atitikties politikai**: kad politikoje, į kurią daroma nuoroda `policy_id` buvo iš tikrųjų įvertinta arba kad ji būtų leidusi atlikti šį veiksmą, jei būtų buvusi patikrinta. Kvite užfiksuota tai, kas buvo deklaruota, o ne tai, kas buvo užtikrinta.
3. **Tapatybės, kuri peržengtų rakto ribas**: kvite teigiama: „šis raktas pasirašė šį turinį“. Jame neteigiama: „šį veiksmą patvirtino šis žmogus“. Norint susieti raktą su asmeniu ar organizacija, reikia atskiros tapatybės infrastruktūros (katalogo, viešųjų raktų registro ir pan.).
4. **Įvesties teisingumo**: jei agentas gauna manipuliuotą užklausą ir pagal ją veikia, kvite veiksmas užfiksuojamas tiksliai. Kvitai fiksuojami po įvesties tikrinimo, o ne jį pakeičia.
5. **Vykdymo ar poveikio realiame pasaulyje**: po iškvietimo sukurtame kvite užfiksuojama, kas, pasak jo išdavėjo, įvyko. Norint įrodyti, kad veiksmas buvo priimtas, arba suderinti išorinį poveikį, reikia tikrojo vykdytojo ar paslaugų teikėjo ribos įrodymų.
6. **Išsamumo**: kvito nebuvimas gali reikšti, kad veiksmas buvo užblokuotas, praleistas, prarastas arba nebuvo fiksuojamas. Nebuvimas įrodymu tampa tik autentifikuotos uždaros aibės ribose.
7. **Patikimo laiko**: pasirašyta laiko žyma įrodo, kad pasirašantysis įrašė šią reikšmę, o ne tai, kad ji buvo teisinga. Patikimam laikui reikia atskiros laiko institucijos arba paliudyto kontrolinio taško.

**Kvite esantis raktas nėra tas raktas, kuriuo reikia tikrinti.** Tai išplaukia iš 3-iojo punkto. Būtent šiuo atveju šis skirtumas turi pakeisti jūsų kodą, o ne tik supratimą. Pavyzdyje esantis `public_key` skirtas tam, kad pavyzdys būtų savarankiškas. Tikrintojas niekada neturi juo pasitikėti. Kiekvienas gali paimti kvitą, jį pakeisti, pasirašyti savo sugeneruotu raktu ir įterpti tą raktą; gautas rezultatas bus sėkmingai patikrintas pagal jį patį. Tai yra `04_resigned_receipt.json` šablonas `sample_receipts/`, todėl `verify_receipt` aukščiau pateiktame pavyzdyje raktas perduodamas kaip argumentas, užuot jį nuskaičius iš kvito. Iš anksto nepriklausomai gaukite išdavėjo raktą iš toliau pateiktame gamybinės aplinkos kontroliniame sąraše nurodyto JWK rinkinio arba kito anksčiau nustatyto patikimumo šaltinio ir tikrinkite pagal jį. Parašas, patikrintas raktu, gautu tame pačiame voke, įrodo tik tai, kad vokas yra viduje nuoseklus.

Ši riba svarbi dėl dviejų priežasčių:

- Ji parodo, kam kvitai naudingi: agento elgsenai audituoti ir klastojimui aptikti, net ir tarp skirtingų organizacijų.
- Ji parodo, kokių papildomų sluoksnių vis dar reikia: įvesties tikrinimo (6-oji pamoka), politikos vykdymo užtikrinimo (trumpai aptariamo toliau)ir tapatybės infrastruktūros (šioje pamokoje neaptariamos).

Dažna klaida manyti, kad „turime kvitus“ reiškia „mūsų veikla valdoma“. Taip nėra. Kvitai yra pagrindas. Valdymas – tai sistema, kurią kuriate ant šio pagrindo.

## Tvirtintojo parašo susiejimas su tiksliu veiksmu

3-iasis punktas vertas atskiro skyriaus: veiksmo kvite teigiama „šis raktas pasirašė šį turinį“, bet niekada „žmogus patvirtino šį veiksmą“. Didelės rizikos veiksmams (pinigų grąžinimui, šalinimui, bankiniams pavedimams), atskiras tvirtintojo parašas gali būti susietas su tiksliu veiksmu. Rakto susiejimas su žmogumi ir žmogaus dalyvavimo patikrinimas tebėra atskiros atsakomybės.

Tolesnėje užrašinėje `code_samples/human-authorization-receipts.ipynb` pridedamas antros rūšies kvitas, `human.approval.v1`, kurio voko struktūra tokia pati kaip šios pamokos kvitų (tai tipizuotas duomenų turinys, pasirašytas Ed25519 parašu, skaičiuojamu pagal kanoninius JCS baitus, o `signature` objektas lieka už pasirašytų baitų ribų). Tvirtintojo raktas pasirašo **visą kanoninį veiksmą ir jo santrauką**; agento raktas pasirašo teiginį, kuriame pateikiama **ta pati veiksmo santrauka** ir `parent_approval_ref`, taip pat `receipt_hash` patvirtinimo, taikant tą pačią taisyklę kaip ir `previous_receipt_hash` jūsų anksčiau sukurtoje grandinėje. Vienas `verify_chain` tikrina abu artefaktus naudodamas **atskirus iš anksto nustatytus raktų registrus** (tvirtintojų raktus ir agentų raktus), todėl kodo kelias bendras, bet įgaliojimai niekada nesutampa.

Atsargiai suformuluota šios priemonės suteikiama garantija: *iš anksto nustatytas tvirtintojo raktas pasirašė būtent šį
veiksmą, o agento raktas vėliau pasirašė teiginį, kuriame pateikiama ta pati veiksmo santrauka.*
Tai naudingi įrodymai, tačiau savaime jie neįrodo, kad veiksmas buvo įvykdytas. Norint
kontroliuoti vykdymą, tikslus patvirtinimas taip pat turi būti rezervuotas ir panaudotas vieną kartą ties
faktine vykdytojo riba; nežinomi paslaugų teikėjo rezultatai turi likti nežinomi, o ne būti
aklai bandomi dar kartą. Užrašinės atsisakymo atvejai tikrina kvitų grandinės sluoksnį:

- klastojimą, painiojamą pavaduotoją, suklastotus raktus abiejose pusėse ir netinkamai suformuotą įvestį;
- **pasenusius įgaliojimus**: parašą, kuris vis dar sėkmingai patikrinamas, bet vis tiek atmetamas, nes pasikeitė politikos versija, tvirtintojo raktas pašalintas iš iš anksto nustatyto registro arba patvirtinimas nustojo galioti iki nurodyto tikrinimo laiko;
- **santraukos pakeitimą**: galiojančiai pasirašytą veiksmo kvitą, nurodantį į *tikrą* patvirtinimą, kuriuo leidžiamas *kitoks* kanoninis veiksmas.

Kiekviena klaida atmetama nurodant skirtingą priežastį, todėl auditorius, skaitantis atsisakymo įrašą, gali nustatyti, ar įgaliojimai paseno, ar deklaruojamas veiksmas buvo pakeistas. Tikrinimas yra tik skaitomas ir jį galima kartoti: jis nepanaudoja patvirtinimo ir neiškviečia paslaugos teikėjo. Atskiram vykdytojui reikia patvarios, atominės apsaugos nuo pakartotinio panaudojimo ir aiškių sėkmės, nesėkmės bei neapibrėžtų rezultatų būsenų. Žmogaus patvirtinimo kvitas yra šios pamokos apibrėžtas mokomasis derinys, o ne kvito tipas, apibrėžtas `draft-farley-acta-signed-receipts`.

## Gamybinės aplinkos nuorodos

Šios pamokos Python kodas sąmoningai paliktas kuo paprastesnis, kad galėtumėte perskaityti kiekvieną eilutę ir tiksliai suprasti, kas vyksta. Produkcinėje aplinkoje turite dvi galimybes:

1. **Tiesiogiai naudoti kriptografines primityvines funkcijas.** Aukščiau matytų 50 eilučių pakanka daugeliui naudojimo atvejų. PyNaCl (Ed25519) ir `jcs` paketas (kanoniniam JSON) yra gerai prižiūrimos ir audituotos bibliotekos.

2. **Naudoti produkcinę kvitų biblioteką.** Keli atvirojo kodo projektai įgyvendina tą patį šabloną ir suteikia papildomų funkcijų (raktų rotaciją, paketų tikrinimą, JWK Set platinimą ir integraciją su politikos varikliais):
   - Pasirašymo grandinėje naudojamos nepriklausomo IETF Internet-Draft aprašo JCS ir parašo aprėpties konvencijos ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), 02 redakcija). Šioje pamokoje naudojamas paprastas mokomasis kvitas skiriasi nuo apraše pateikto `{payload, signature}` voko ir nėra pateikiamas kaip reikalavimus atitinkantis įgyvendinimas. Apraše skelbiamas bendras atitikties testų rinkinys ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) įgyvendinimams, kuriuose naudojamas aprašo perdavimo formatas.
   - „Microsoft Agent Governance Toolkit“ sujungia kvitus su Cedar pagrįstais politikos sprendimais; išsamų pavyzdį rasite toje saugykloje esančioje 33-ojoje pamokoje.
   - „ `protect-mcp` (npm) ir `@veritasacta/verify` (npm) paketuose pateikiamas Node pagrindu veikiantis kvitų pasirašymo ir patikros neprisijungus įgyvendinimas. Jis skirtas bet kuriam MCP serveriui apgaubti klastojimą atskleidžiančiu audito pėdsaku, įskaitant sulaikymo, kol bus pasirašyta kartu, eigą, kai pristabdžius veiksmą pateikiamas su veiksmo santrauka susietas patvirtinimo kvitas (palaikomas WebAuthn darbalaukio eigoje), taikant tą patį patvirtinimo kvito šabloną kaip ir anksčiau pateiktoje žmogaus autorizavimo užrašinėje.
   - „ **[nobulex](https://github.com/arian-gogani/nobulex)** Python SDK (`pip install nobulex`) pateikia tą patį Ed25519 + JCS pasirašymo šabloną Python kalba su LangChain ir CrewAI integracijomis, įskaitant paskelbtus kryžminio tikrinimo testų vektorius ir per [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[„EMILIA Protocol“](https://github.com/emiliaprotocol/emilia-protocol)** papildo šį sprendimą tikslaus veiksmo vykdymo užtikrinimo sluoksniu: neprisijungus patikrinamais patvirtinimo kvitais, fiksuota WebAuthn arba kvorumo institucija, vienkartiniu panaudojimu vykdytojo riboje ir aiškiu neapibrėžtos baigties keliu. Jo struktūrų adapteriai kvitą laiko būtinu įrodymu, o ne išorinio poveikio įvykimo įrodymu.

Pasirinkimas kurti savo sprendimą ar naudoti biblioteką panašus į pasirinkimą kurti savo JWT biblioteką ar naudoti patikrintą: abu variantai pagrįsti; biblioteka taupo laiką ir sumažina audituojamą paviršių, o kūrimas nuo nulio verčia suprasti kiekvieną primityviąją funkciją. Šioje pamokoje mokoma kurti nuo nulio, kad turėtumėte pagrindą bet kuriam pasirinkimui.

## Žinių patikrinimas

Prieš pereidami prie praktinės užduoties pasitikrinkite, kaip supratote medžiagą.

**1. Kvitas pasirašytas agento privačiuoju Ed25519 raktu. Auditorius turi tik viešąjį raktą. Ar jis gali patikrinti kvitą neprisijungęs prie tinklo?**

<details>
<summary>Atsakymas</summary>

Taip, kriptografiniam tikrinimui reikia tik viešojo rakto ir pasirašytų baitų.
Auditorius vis tiek turi gauti priimtą viešąjį raktą ir jį prisegti atskirai nuo kvito.
Nustačius šią pasitikėjimo konfigūraciją, tinklo užklausų nebereikia.
</details>

**2. Užpuolikas pakeičia kvito lauką `policy_id` ir teigia, kad jam taikyta nuolaidesnė politika. Parašas buvo sukurtas pagal pradinį turinį. Kas nutinka tikrinant?**

<details>
<summary>Atsakymas</summary>

Patikra nepavyksta. Parašas apskaičiuotas pagal pradinio turinio kanoninius baitus; pakeitus bet kurį turinio lauką, šie baitai pasikeičia ir parašas tampa negaliojantis. Užpuolikui reikėtų privataus rakto, kad sukurtų naują galiojantį parašą, tačiau jis jo neturi.
</details>

**3. Kodėl kvite yra `tool_args_hash` ir `result_hash` vietoj neapdorotų argumentų ir rezultato?**

<details>
<summary>Atsakymas</summary>

Dėl dviejų priežasčių. Pirma, kvitą gali tekti archyvuoti arba perduoti aplinkose, kuriose konfidencialios informacijos atskleidimas (asmens duomenų ar verslo duomenų) kelia problemų. Maiša leidžia kvitą išlaikyti mažą ir turinį privatų; auditorius patikrina, ar maiša sutampa su atskirai saugoma tikrojo turinio kopija. Antra, maišos yra fiksuoto dydžio, todėl kvito su maišomis dydis yra ribotas, nesvarbu, kokio dydžio buvo įvestys ir išvestys.
</details>

**4. Laukas `previous_receipt_hash` susieja kiekvieną kvitą su ankstesniu. Jei užpuolikas slapta ištrina grandinės viduryje esantį kvitą, kas tampa negaliojančiu?**

<details>
<summary>Atsakymas</summary>

Visi kvitai, kurie buvo po ištrintojo. Jų laukai `previous_receipt_hash` nebeatitinka tikrosios grandinės (nes jų nurodytas kvitas nebeegzistuoja arba grandinė dabar nukreipia į kitą ankstesnį kvitą). Norėdamas nuslėpti ištrynimą, užpuolikas turėtų iš naujo pasirašyti visus vėlesnius kvitus, o tam reikia išdavėjo privataus rakto. Iš naujo pasirašytas bet kuriuo kitu raktu kvitas, tikrinant išdavėjo raktu, būtų atmestas.
</details>

**5. Kvitą pavyksta patikrinti. Ar tai įrodo, kad agento veiksmas buvo teisingas, pagrįstas arba atitiko politiką?**

<details>
<summary>Atsakymas</summary>

Ne. Esant prisegtam raktui ir grandinės kontekstui, galiojantis kvitas įrodo, kam priskirtinas parašas,
turinio vientisumą ir susiejimą su pateiktu ankstesniu kvitu. Jis NEįrodo, kad
veiksmas buvo teisingas arba įvykdytas, kad politika buvo įvertinta, kad laiko žyma yra
patikima arba kad įrašų rinkinys yra išsamus. Tai svarbiausia šios pamokos riba.
</details>

## Praktinė užduotis

Atverkite `code_samples/18-signed-receipts.ipynb` ir atlikite visus keturis skyrius:

1. **1 skyrius**: Pasirašykite pirmąjį kvitą ir patikrinkite jį.
2. **2 skyrius**: Pakeiskite kvitą ir stebėkite, kaip patikra nepavyksta.
3. **3 skyrius**: Sukurkite trijų kvitų grandinę ir patikrinkite jos vientisumą.
4. **4 skyrius**: Pritaikykite šabloną agentui, sukurtam naudojant „Microsoft Agent Framework“: apgaubkite įrankio iškvietimą kvito pasirašymu, tada nepriklausomai patikrinkite kvitą.

**Sudėtingesnis iššūkis 1:** išplėskite kvito schemą savo pasirinktu papildomu lauku (pavyzdžiui, užklausos ID sekimui), atnaujinkite kanoninio pasirašymo logiką, kad ji įtrauktų šį lauką, ir patvirtinkite, kad kvitą vis dar galima sėkmingai patikrinti. Tada pakeiskite lauką po pasirašymo ir įsitikinkite, kad patikra nepavyksta. Taip geriau suprasite, kaip kiekvienas kanoninio kodavimo baitas prisideda prie parašo.

**Sudėtingesnis iššūkis 2:** sujunkite dviejų savo kvitų SHA-256 maišas (deterministine tvarka sujungdami jų kanoninius baitus) ir prieš pasirašydami įterpkite gautą santrauką kaip naują trečiojo kvito lauką. Patikrinkite, ar visus tris kvitus vis dar galima sėkmingai patikrinti. Taip sukursite vieno žingsnio įtraukimo įrodymą: kiekvienas, turintis trečiąjį kvitą, gali įrodyti, kad pirmieji du egzistavo jo pasirašymo metu, neatskleisdamas jų turinio. Tai šablonas, kurį dideliu mastu naudoja selektyvaus atskleidimo kvitai (Merkle įsipareigojimai, RFC 6962).

## Išvada

Kriptografiniai kvitai suteikia DI agentams audito pėdsaką, kuris yra:

- **Nepriklausomai patikrinamas naudojant prisegtą pasitikėjimo rinkinį**: šalys, turinčios priimtus viešuosius raktus ir pasirašytus baitus, gali atlikti patikrą nepriklausydamos nuo paslaugos.
- **Atskleidžiantis klastojimą**: bet koks pakeitimas panaikina parašo galiojimą.
- **Perkeliamas**: kvitas yra nedidelis JSON failas; jį galima archyvuoti, perduoti ir patikrinti bet kur.
- **Atitinkantis standartus**: sukurtas naudojant Ed25519 (RFC 8032), JCS (RFC 8785)ir SHA-256 – plačiai naudojamas primityviąsias funkcijas.

Jie nepakeičia įvesties tikrinimo, politikos vykdymo užtikrinimo, vykdytojo leidimo,
baigties įrodymų, išsamumo kontrolės ar tapatybės infrastruktūros. Jie yra šių
sluoksnių pagrindas. Reguliuojamose arba kelių organizacijų darbo eigose kvitai leidžia
auditoriui pagal savo pasitikėjimo konfigūraciją nepriklausomai patikrinti konkrečius išdavėjo teiginius.

Svarbiausia išvada: kvitai įrodo, kad konkretus raktas pasirašė konkretų
turinį. Nurodyta laiko žyma yra pasirašiusiojo teiginys, nebent ji atskirai patvirtinta laiko žyma. Kvitas
neįrodo, kad jo turinys teisingas, kad veiksmas buvo įvykdytas ar kad
įrašų rinkinys yra išsamus. Griežtai laikykitės šių skirtumų.

## Pasirengimo produkcinei aplinkai kontrolinis sąrašas

Kai būsite pasirengę pereiti nuo šios pamokos prie kvitais pasirašomų agentų diegimo realioje aplinkoje:

- [ ] **Perkelkite pasirašymo raktą iš kūrėjo nešiojamojo kompiuterio.** Naudokite „Azure Key Vault“, AWS KMS arba aparatinį saugos modulį. Privatusis raktas, kuriuo pasirašomi jūsų kvitai, niekada neturi būti saugomas versijų valdymo sistemoje ar atviru tekstu programų kompiuteriuose.
- [ ] **Nustatykite tikrinimo raktų pasitikėjimą.** Paskelbkite raktus naudodami JWK Set arba registrą, o tada reikalaukite, kad pasikliaujančios šalys prisegtų priimtą išdavėjo tapatybę, raktų rinkinį ir rotacijos politiką už atskirų kvitų ribų. Vien įterptasis raktas nėra pasitikėjimo inkaras.
- [ ] **Išoriškai įtvirtinkite grandinę.** Reguliariai įrašykite naujausios grandinės antraštės maišą į skaidrumo žurnalą („Sigstore Rekor“, RFC 3161 laiko žymų tarnyba arba kita vidinė sistema) kad išorinė šalis galėtų patvirtinti: „ši grandinė egzistavo šiuo metu“.
- [ ] **Nekeičiamai saugokite kvitus.** Tik papildoma objektų saugykla („Azure Storage“ su nekintamumo strategijomis arba AWS S3 Object Lock) neleidžia viešai neatskleistam asmeniui perrašyti istorijos saugyklos lygmeniu.
- [ ] **Nustatykite saugojimo trukmę.** Daugelyje atitikties režimų reikalaujama saugoti įrašus kelerius metus. Numatyti kvitų kiekio augimą (kiekvienas kvitas užima ~500 baitų; agentas, per dieną atliekantis 10 tūkst. iškvietimų, sugeneruoja ~1,8 GB per metus).
- [ ] **Dokumentuokite, ko kvitai neapima.** Kvitai įrodo priskyrimą, vientisumą ir eiliškumą. Jūsų veiklos instrukcijoje turėtų būti aiškiai išvardytos papildomos kontrolės priemonės (įvesties tikrinimas, politikos vykdymo užtikrinimas, užklausų dažnio ribojimas ir tapatybės infrastruktūra) kurios kartu su kvitais sudaro jūsų valdymo sistemą.

### Turite daugiau klausimų apie DI agentų apsaugą?

Prisijunkite prie [„Microsoft Foundry Discord“](https://aka.ms/ai-agents/discord) ir susipažinkite su kitais besimokančiaisiais, dalyvaukite konsultacijose bei gaukite atsakymus į klausimus apie DI agentus.

## Už šios pamokos ribų

Šioje pamokoje aptariamas vieno kvito pasirašymas ir maišomis susietos sekos. Tie patys primityvūs elementai jungiami ir į kelis pažangesnius šablonus, su kuriais galite susidurti tobulindami savo valdymo sistemą:

- **Selektyvus atskleidimas.** Kai kvito laukai įsipareigojami atskirai (pagal RFC 6962 stiliaus Merkle medį), galite atskleisti konkrečius laukus konkretiems auditoriams ir įrodyti, kad likę laukai nepakeisti, jų neatskleisdami. Tai naudinga, kai tas pats kvitas turi tenkinti ir išsamų auditą (kuriam reikia išsamumo) ir duomenų kiekio mažinimo reglamentus, tokius kaip BDAR (pagal kuriuos auditorius turi matyti tik būtiniausią informaciją).
- **Kvito atšaukimas.** Jei pasirašymo raktas pažeidžiamas, turite turėti būdą nuo tam tikro laiko pažymėti visus tuo raktu pasirašytus kvitus kaip nepatikimus. Įprasti šablonai: trumpalaikiai pasirašymo raktai kartu su paskelbtu atšauktų raktų sąrašu arba skaidrumo žurnalas su atšaukimo įrašais.
- **Dvišaliai / atskirų parašų kvitai.** Kai kuriuose įgyvendinimuose pasirašomas turinys dalijamas į prieš vykdymą pateikiamą (`authorization_*`) ir po vykdymo pateikiamą (`result_*`) dalis, pasirašomas atskirais parašais. Tai naudinga, kai autorizavimo sprendimą ir stebimą rezultatą pateikia skirtingi subjektai arba jie pateikiami skirtingu metu. Šį sprendimą galima papildomai pritaikyti prie šioje pamokoje mokomo kvito formato.
- **Turinio sudarymas.** Kvitas užantspauduoja visus į jį įdėtus baitus `result_hash`. Tikroviški turiniai dažnai būna turtingesni nei vieno įrankio iškvietimo rezultatas: sprendimo priėmimo argumentai (modelio prognozė, svarstytos parinktys, įrodymai ir jų išsamumas, rizikos būklė, atskaitomybės grandinė, patikros rezultatas) visa tai gali būti įtraukta į turinį ir užantspauduota vienu kvitu. Taip kvito formatas išlieka paprastas, o turinio schemos gali vystytis atskirose srityse.
- **Įgyvendinimų tarpusavio atitiktis.** Keli nepriklausomi to paties kvito formato įgyvendinimai (Python, TypeScript, Rust, Go) tikrinami tarpusavyje naudojant bendrus testų vektorius. Jei kuriate savo įgyvendinimą, patikra pagal paskelbtus vektorius patvirtina suderinamumą perdavimo lygmeniu.
- **Perėjimas prie kvantiniams kompiuteriams atsparių algoritmų.** Ed25519 šiandien plačiai naudojamas, bet nėra atsparus kvantiniams kompiuteriams. Vien `alg` žymos pridėjimas nėra migracija: profilyje turi būti apibrėžtas ML-DSA rakto kodavimas, kanoniniai pasirašyti baitai, tikrinimas, pasikliaujančios šalies politika, apsauga nuo silpnesnio algoritmo pasirinkimo ir perėjimo semantika. Prieš teigdami apie suderinamumą, suplanuokite ir išbandykite perėjimą prie dvigubo parašo naudodami bendrus vektorius.

## Papildomi ištekliai

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">IETF Internet-Draft: pasirašyti sprendimų kvitai, skirti mašinų tarpusavio prieigos kontrolei</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Atsakingasis DI, skirtas „Microsoft Foundry“</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: skaitmeninio parašo algoritmas elipsinėmis kreivėmis (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: JSON kanonizavimo schema (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: sertifikatų skaidrumas</a> (Merkle medžio konstrukcija, naudojama selektyvaus atskleidimo kvituose)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">„Microsoft Agent Governance Toolkit“, 33-oji pamoka: neprisijungus patikrinami sprendimų kvitai</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Įgyvendinimų tarpusavio atitikties testų vektoriai</a> šioje pamokoje naudojamam kvito formatui (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">PyNaCl dokumentacija</a> (Ed25519 Python kalboje)

## Ankstesnė pamoka

[Vietinių DI agentų kūrimas](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->