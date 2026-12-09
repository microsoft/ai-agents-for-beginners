[Žiūrėkite pamokos vaizdo įrašą: AI agentų apsauga naudojant kriptografinius kvitus](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(Pamokos vaizdo įrašą ir miniatiūrą po sujungimo pridės „Microsoft“ turinio komanda, vadovaudamasi 14 / 15 pamokų šablonu.)_

# AI agentų apsauga naudojant kriptografinius kvitus

## Įvadas

Šioje pamokoje aptarsime:

- Kodėl AI agentų audito pėdsakai svarbūs atitikčiai, derinimui ir pasitikėjimui.
- Kas yra kriptografinis kvitas ir kuo jis skiriasi nuo nepasirašytos žurnalo eilutės.
- Kaip paprasta Python kalba sukurti pasirašytą agento įrankio iškvietimo kvitą.
- Kaip patikrinti kvitą neprisijungus ir aptikti klastojimą.
- Kaip sujungti kvitus į grandinę, kad vieno kvito pašalinimas ar eiliškumo pakeitimas ją nutrauktų.
- Ką kvitai įrodo ir ko jie aiškiai neįrodo.

## Mokymosi tikslai

Baigę šią pamoką, žinosite, kaip:

- Nustatyti gedimų scenarijus, dėl kurių agentų veiksmams reikia kriptografinės kilmės įrodymo.
- Sukurti Ed25519 parašu pasirašytą kvitą pagal kanoninį JSON turinį.
- Nepriklausomai patikrinti kvitą naudojant tik pasirašiusiojo viešąjį raktą.
- Aptikti klastojimą pakartotinai patikrinus pakeistą kvitą.
- Sukurti kvitų maišos grandinę ir paaiškinti, kodėl ji svarbi.
- Suprasti ribą tarp to, ką kvitai įrodo (priskyrimą, vientisumą, eiliškumą), ir to, ko neįrodo (veiksmo teisingumo, politikos pagrįstumo).

## Problema: jūsų agento audito pėdsakas

Įsivaizduokite, kad įdiegėte AI agentą įmonėje „Contoso Travel“. Agentas skaito klientų užklausas, kreipiasi į skrydžių API, kad surastų variantų, ir klientų vardu rezervuoja vietas. Praėjusį ketvirtį agentas apdorojo 50 000 užsakymų.

Šiandien atvyksta auditorius. Jis užduoda paprastą klausimą: „Parodykite, ką veikė jūsų agentas.“

Pateikiate žurnalo failus. Auditorius į juos pažvelgia ir užduoda sudėtingesnį klausimą: „Kaip galiu žinoti, kad šie žurnalai nebuvo redaguoti?“

Tai ir yra audito pėdsako problema. Šiandien dauguma agentų diegimų remiasi:

- **Programos žurnalais**: juos įrašo pats agentas, juos gali redaguoti visi, turintys prieigą prie failų sistemos.
- **Debesijos žurnalų paslaugomis**: platformos lygmeniu jos yra atsparios klastojimui, bet tik tuo atveju, jei auditorius pasitiki platformos operatoriumi.
- **Duomenų bazės operacijų žurnalais**: jie tinka duomenų bazės pakeitimams, bet ne savavališkiems įrankių iškvietimams.

Nė vienas iš šių būdų neatsako į auditoriaus klausimą nereikalaudamas pasitikėti kuo nors (jumis, debesijos paslaugų teikėju, duomenų bazės tiekėju). Vidaus reikmėms toks pasitikėjimas dažnai priimtinas. Reguliuojamose darbo apkrovose (finansų, sveikatos priežiūros srityse ir visur, kur taikomas ES AI aktas) – ne.

Kriptografiniai kvitai padeda spręsti šią problemą, nes leidžia nepriklausomai patikrinti
pasirašytą pareiškimą. Tačiau auditoriui vis tiek reikia nepriklausomai nuo kvito gautos priežasties
pasitikėti pasirašymo raktu ir pareiškimą sukūrusiu komponentu. Įterptasis raktas įrodo vidinį nuoseklumą,
bet ne išdavėjo tapatybę ar taikymo vietą.

## Kas yra kriptografinis kvitas?

Kvitas yra JSON objektas, kuriame užfiksuota, ką atliko agentas, ir kuris pasirašytas skaitmeniniu parašu.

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

Čia svarbūs trys požymiai:

1. **Parašas**. Kvitas pasirašomas agento šliuzo Ed25519 privačiuoju raktu. Visi, turintys atitinkamą viešąjį raktą, gali patikrinti parašą neprisijungę. Pasitikinti šalis turi prisegti šį raktą arba gauti jį iš patikimo registro, esančio ne kvite. Pakeitus bet kurį pasirašytą lauką, parašas tampa negaliojantis.

2. **Kanoninis kodavimas**. Prieš pasirašant, kvitas serializuojamas naudojant JSON kanonizavimo schemą (JCS, RFC 8785). Taip užtikrinama, kad dvi įgyvendinimo versijos, sukuriančios tą patį loginį kvitą, pateiktų baitais identišką išvestį. Be kanonizavimo skirtingos JSON serializavimo priemonės tam pačiam turiniui sukurtų skirtingus parašus.

3. **Maišos grandinė**. Laukas `previous_receipt_hash` susieja kiekvieną kvitą su ankstesniu. Pašalinus kvitą arba pakeitus jų eiliškumą, pateikta seka nutrūksta. Norint aptikti sekos sutrumpinimą ar pasirašytojo kontroliuojamą perrašymą, taip pat reikia prisegti dabartinę grandinės galvutę, turėti nepriklausomai paliudytą kontrolinį tašką arba autentifikuotą uždaros aibės įsipareigojimą.

Kartu šie požymiai suteikia tris garantijas:

- **Priskyrimas raktui**: šį turinį pasirašė šis raktas. Organizacinei ar asmens tapatybei nustatyti reikia patikimo rakto susiejimo.
- **Vientisumas**: turinys nuo pasirašymo nebuvo pakeistas.
- **Eiliškumas patikrintoje sekoje**: šis kvitas susietas su tuo ankstesniu kvitu.

## Kvito kūrimas naudojant Python

Kvito kūrimui nereikia specialios bibliotekos. Kriptografiniai primityvai plačiai prieinami, o logikai įgyvendinti pakanka kelių dešimčių Python kodo eilučių.

Praktinės užduotys faile `code_samples/18-signed-receipts.ipynb` supažindina su visu procesu. Šaltinio kodo saugykloje valdomame faile `code_samples/18-signed-receipts.execution-receipt.json` įrašyta tiksli naujausio švaraus vykdymo užrašinės maišos reikšmė, Python aplinka, langelių skaičius ir patikros rezultatai, nekeičiant išsaugotų pamokos išvesčių. Trumpa santrauka:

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

Toks visas pasirašymo procesas. Užrašinės užduotyse išsamiai aptariamas kiekvienas žingsnis.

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

Ši funkcija priima kvitą ir išdavėjo viešąjį raktą bei grąžina `True`, jei parašas galioja, arba `False` kitais atvejais, įskaitant netinkamai suformuotą įvestį. Nereikia nei tinklo iškvietimo, nei tikrinimo paslaugos: turint išdavėjo raktą, tikrinimas atliekamas vietoje ir neprisijungus. Tačiau tam vis tiek reikia rakto, gauto ne iš paties kvito.

Norėdami pamatyti, kaip veikia klastojimo aptikimas, užrašinėje:

1. Sukuriamas galiojantis kvitas ir patvirtinama, kad jis sėkmingai patikrinamas.
2. Pakeičiamas vienas `tool_args_hash` lauko baitas.
3. Tikrinimas atliekamas dar kartą ir matoma, kad jis nepavyksta.
4. Vėl klastojama, bet šį kartą kvitas pasirašomas raktu, kurį sukūrė užpuolikas, ir šis raktas įterpiamas į kvitą.

Verta įsigilinti į 4 žingsnį. Šis kvitas yra nuoseklus: jo parašas tikras ir atitinka kvito turinį bei jame esantį raktą, todėl patikrinus su pačiame kvite esančiu raktu, jis galioja. Jis negalioja tikrinant tikruoju išdavėjo raktu. 2 ir 3 žingsniai aptinka užpuoliką, kuris nepasivargino iš naujo pasirašyti; 4 žingsnis – tą, kuris pasirašė.

Tai praktinis įrodymas, kad kvitai leidžia aptikti klastojimą: pakeitus bet kurį pasirašytą lauką, parašas tampa negaliojantis, jei tikrinama raktu, kurio nepateikė užpuolikas. Pats objektas `signature` nėra pasirašytų baitų dalis, todėl tikrinimui naudojamas raktas turi būti gautas ne iš kvito.

## Kelių žingsnių agentų kvitų susiejimas į grandinę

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

Kiekviename kvite įrašyta ankstesnio kvito maišos reikšmė. Norėdamas nepastebimai pašalinti 2 kvitą, užpuolikas turėtų:

- Pakeisti 3 kvito lauką `previous_receipt_hash` (dėl to 3 kvito parašas taptų negaliojantis), ARBA
- Suklastoti naują parašą pakeistam 3 kvitui (tam reikėtų agento privačiojo rakto).

Jei privatusis raktas saugomas aparatiniame raktų saugyklos skliaute, o tikrintojai kiekvieną kvitą tikrina pagal išdavėjo viešąjį raktą, gautą nepriklausomai (paskelbtą JWK rinkinį arba prisegtą konfigūracijos reikšmę), nė vienos atakos nepavyktų įvykdyti jos neaptikus. Vien paskelbti raktą kiekviename kvite nepakanka: užpuolikas gali iš naujo pasirašyti savo raktu ir vietoj jo įterpti šį raktą – tai yra fikstūra `04_resigned_receipt.json`.

Užrašinėje:

1. Sukuriama trijų kvitų grandinė.
2. Patikrinama, ar kiekvieno kvito `previous_receipt_hash` atitinka tikrąją ankstesnio kvito maišos reikšmę.
3. Viduryje esantis kvitas klastojamas ir matoma, kad grandinė nutrūksta būtent toje vietoje.

Taip sukuriamas audito pėdsakas, kurį išorės auditorius gali patikrinti pagal
savo prisegtus išdavėjų raktus ir grandinės kontrolinius taškus, nepasitikėdamas jūsų keičiamu žurnalų saugyklos turiniu.

## Ką kvitai įrodo (ir ko neįrodo)

Tai svarbiausia šios pamokos dalis. Kvitai yra galingi, bet jų galimybės ribotos.

**Kvitai įrodo tris dalykus:**

1. **Priskyrimą**: konkretus raktas pasirašė konkretų turinį.
2. **Vientisumą**: turinys nuo pasirašymo nebuvo pakeistas.
3. **Eiliškumą pateiktoje ir patikrintoje sekoje**: šis kvitas susietas su tuo ankstesniu kvitu.

**Kvitai NEĮRODO:**

1. **Teisingumo**: kad agento veiksmas buvo tinkamas. Kvitas gali būti pasirašytas už neteisingą atsakymą taip pat lengvai kaip ir už teisingą.
2. **Politikos laikymosi**: kad lauke `policy_id` nurodyta politika iš tiesų buvo įvertinta arba kad ji būtų leidusi atlikti šį veiksmą, jei būtų patikrinta. Kvite užfiksuota tai, kas buvo deklaruota, o ne tai, kas buvo įgyvendinta.
3. **Tapatybės, išskyrus rakto tapatybę**: kvite sakoma „šį turinį pasirašė šis raktas“. Jame nesakoma „šį veiksmą patvirtino šis žmogus“. Norint susieti raktą su asmeniu ar organizacija, reikia atskiros tapatybės infrastruktūros (katalogo, viešųjų raktų registro ir kt.).
4. **Įvesčių teisingumo**: jei agentas gauna pakeistą užklausą ir pagal ją veikia, kvite veiksmas užfiksuojamas tiksliai. Kvitai sudaromi po įvesties patvirtinimo, o ne jį pakeičia.
5. **Vykdymo ar poveikio realiame pasaulyje**: po iškvietimo sukurtame kvite užfiksuota, kas, anot jį išdavusio subjekto, įvyko. Norint įrodyti, kad veiksmas buvo priimtas, arba sutikrinti išorinį poveikį, reikia įrodymų iš tikrojo vykdytojo ar paslaugų teikėjo sąsajos.
6. **Išsamumo**: kvito nebuvimas gali reikšti, kad veiksmas buvo užblokuotas, praleistas, prarastas arba nefiksuojamas. Nebuvimas tampa įrodymu tik autentifikuotos uždaros aibės kontekste.
7. **Patikimo laiko**: pasirašyta laiko žyma įrodo, kad pasirašantysis nurodė tą reikšmę, o ne tai, kad ji teisinga. Patikimam laikui reikia atskiros laiko tarnybos arba paliudyto kontrolinio taško.

**Kvite esantis raktas nėra tas raktas, kuriuo turite tikrinti.** Tai išplaukia iš 3 punkto ir yra vienintelė vieta, kur šis skirtumas turi pakeisti jūsų kodą, o ne vien supratimą. Pirmiau pateiktame pavyzdyje esantis `public_key` reikalingas tam, kad pavyzdys būtų savarankiškas. Tikrintojas niekada neturi juo pasitikėti. Bet kas gali paimti kvitą, jį pakeisti, pasirašyti savo sukurtu raktu ir įterpti tą raktą; rezultatas puikiai patikrinamas pagal patį save. Tai yra fikstūra `04_resigned_receipt.json` faile `sample_receipts/`, todėl pirmiau pateikta funkcija `verify_receipt` priima raktą kaip argumentą, užuot jį nuskaičiusi iš kvito. Išdavėjo raktą gaukite nepriklausomai – iš toliau pateiktame gamybos kontroliniame sąraše nurodyto JWK rinkinio arba kito iš anksto prisegto patikimo šaltinio – ir tikrinkite juo. Parašas, patikrintas raktu, gautu tame pačiame voke, įrodo tik tai, kad vokas yra nuoseklus.

Ši riba svarbi dėl dviejų priežasčių:

- Ji parodo, kam kvitai naudingi: jie leidžia audituoti agento elgseną ir aptikti klastojimą, net ir tarp skirtingų organizacijų.
- Ji parodo, kokių papildomų sluoksnių vis dar reikia: įvesties patvirtinimo (6 pamoka), politikos vykdymo kontrolės (trumpai aptariama toliau) ir tapatybės infrastruktūros (ši pamoka jos neapima).

Dažna klaida – manyti, kad „turime kvitus“ reiškia „mūsų veikla valdoma“. Taip nėra. Kvitai yra pagrindas. Valdymas – tai ant jo kuriama sistema.

## Tvirtintojo parašo susiejimas su konkrečiu veiksmu

3 punktas vertas atskiro skyriaus: veiksmo kvite sakoma „šį turinį pasirašė šis raktas“, o ne „šį veiksmą patvirtino žmogus“. Didelės rizikos veiksmams (lėšų grąžinimui, ištrynimui, bankiniams pavedimams) atskiras tvirtintojo parašas gali būti susietas su konkrečiu veiksmu. Rakto susiejimas su žmogumi ir žmogaus dalyvavimo patikrinimas lieka atskiros atsakomybės.

Tolesnėje užrašinėje `code_samples/human-authorization-receipts.ipynb` pridedamas antros rūšies kvitas – `human.approval.v1`, kurio voko struktūra tokia pati kaip ir šios pamokos kvitų (tipizuotas turinys, pasirašytas Ed25519 parašu pagal jo kanoninius JCS baitus, o objektas `signature` yra už pasirašytų baitų ribų). Tvirtintojo raktu pasirašomas **visas kanoninis veiksmas ir jo santraukos reikšmė**; agento raktu pasirašomas teiginys, kuriame pateikta **ta pati veiksmo santraukos reikšmė** ir `parent_approval_ref`, t. y. patvirtinimo `receipt_hash`, pagal tą pačią konvenciją kaip ir `previous_receipt_hash` pirmiau sukurtoje grandinėje. Viena funkcija `verify_chain` patikrina abu artefaktus pagal **atskirus prisegtus raktų registrus** (tvirtintojų raktus ir agentų raktus), todėl naudojamas tas pats kodo kelias, tačiau įgaliojimai niekada nesutampa.

Ši savybė, tiksliai įvardijus: *prisegtas tvirtintojo raktas pasirašė būtent šį
veiksmą, o agento raktas vėliau pasirašė teiginį su ta pačia veiksmo santraukos reikšme.*
Tai naudingi įrodymai, bet patys savaime neįrodo, kad veiksmas buvo įvykdytas. Norint
kontroliuoti vykdymą, tikslus patvirtinimas taip pat turi būti rezervuotas ir panaudotas vieną kartą
tikrojo vykdytojo sąsajoje; nežinomi paslaugų teikėjo rezultatai turi likti nežinomi, o ne būti
aklai bandomi pakartotinai. Užrašinės atsisakymo fikstūros tikrina kvitų grandinės sluoksnį:

- klastojimą, supainioto tarpininko atvejį, suklastotus raktus abiejose pusėse ir netinkamai suformuotą įvestį;
- **pasenusius įgaliojimus**: parašas, kuris vis dar patikrinamas, bet vis tiek atmetamas, nes pasikeitė politikos versija, tvirtintojo raktas buvo pašalintas iš prisegto registro arba patvirtinimas baigė galioti prieš nurodytą tikrinimo laiką;
- **santraukos reikšmės pakeitimą**: galiojančiu parašu pasirašytas veiksmo kvitas, nurodantis *tikrą* patvirtinimą, kuris susietas su *kitu* kanoniniu veiksmu.

Kiekvienu atveju atsisakoma dėl skirtingos priežasties, todėl atsisakymą skaitantis auditorius gali nustatyti, ar įgaliojimai paseno, ar pasikeitė nurodytas veiksmas. Tikrinimas yra tik skaitomas ir jį galima kartoti: jis nepanaudoja patvirtinimo ir neiškviečia paslaugų teikėjo. Atskirai vykdytojui reikia patvarios, atominės pakartojimo apsaugos ir aiškių sėkmės, nesėkmės bei neapibrėžto rezultato būsenų. Žmogaus patvirtinimo kvitas yra šioje pamokoje apibrėžtas mokomasis derinys, o ne `draft-farley-acta-signed-receipts` apibrėžtas kvito tipas.

## Gamybinės aplinkos nuorodos

Šios pamokos Python kodas sąmoningai yra minimalus, kad galėtumėte perskaityti kiekvieną eilutę ir tiksliai suprasti, kas vyksta. Produkcinėje aplinkoje turite dvi galimybes:

1. **Kurkite tiesiogiai ant kriptografinių primityvų.** 50 eilučių, kurias matėte aukščiau, pakanka daugeliui naudojimo atvejų. PyNaCl (Ed25519) ir paketas `jcs` (kanoninis JSON) yra gerai prižiūrimos ir audituotos bibliotekos.

2. **Naudokite produkcinę kvitų biblioteką.** Keli atvirojo kodo projektai įgyvendina tą patį modelį su papildomomis funkcijomis (raktų rotacija, paketinis tikrinimas, JWK rinkinio platinimas, integracija su politikos varikliais):
   - Pasirašymo grandinėje naudojamos JCS ir parašo taikymo srities konvencijos iš nepriklausomo IETF Internet-Draft dokumento ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), 02 redakcija). Šios pamokos paprastas edukacinis kvitas skiriasi nuo juodraščio `{payload, signature}` apvalkalo ir nėra pateikiamas kaip reikalavimus atitinkantis įgyvendinimas. Juodraštyje paskelbtas bendras atitikties testų rinkinys ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) įgyvendinimams, kuriuose naudojamas jo duomenų perdavimo formatas.
   - „Microsoft Agent Governance Toolkit“ sujungia kvitus su „Cedar“ pagrįstais politikos sprendimais; viso proceso pavyzdį rasite tos saugyklos 33-ioje pamokoje.
   - Paketai `protect-mcp` (npm) ir `@veritasacta/verify` (npm) pateikia „Node“ pagrįstą kvitų pasirašymo ir tikrinimo neprisijungus įgyvendinimą, skirtą bet kuriam MCP serveriui apgaubti klastojimą atskleidžiančiu audito pėdsaku. Tai apima sulaikymo bendram pasirašymui eigą, kai pristabdytas veiksmas pateikia su veiksmo santrauka susietą patvirtinimo kvitą („WebAuthn“ pagrindu darbalaukio eigoje) – tokį patį patvirtinimo kvito modelį, kaip ir aukščiau pateiktoje žmogaus autorizavimo užrašinėje.
   - **[nobulex](https://github.com/arian-gogani/nobulex)** Python SDK (`pip install nobulex`) pateikia tą patį Ed25519 + JCS pasirašymo modelį Python kalba su „LangChain“ ir „CrewAI“ integracijomis, įskaitant paskelbtus kryžminio tikrinimo testų vektorius ir atitikties atvaizdavimą, pateiktą per [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** pateikia papildomą tikslaus veiksmo vykdymo užtikrinimo sluoksnį: neprisijungus patikrinamus patvirtinimo kvitus, fiksuotą „WebAuthn“ arba kvorumo instituciją, vienkartinį panaudojimą vykdytojo riboje ir aiškų neapibrėžto rezultato kelią. Jo karkasų adapteriai kvitą laiko būtinu įrodymu, o ne įrodymu, kad įvyko išorinis poveikis.

Sprendimas, ar kurti savo, ar naudoti biblioteką, primena sprendimą, ar rašyti savo JWT biblioteką, ar naudoti patikrintą: abu variantai pagrįsti; biblioteka taupo laiką ir sumažina audituotiną paviršių; kūrimas nuo nulio verčia suprasti kiekvieną primityvą. Šioje pamokoje mokoma kurti nuo nulio, kad turėtumėte pagrindą bet kuriam pasirinkimui.

## Žinių patikrinimas

Prieš pereidami prie praktinės užduoties, patikrinkite, ar supratote medžiagą.

**1. Kvitą pasirašė agento privatusis Ed25519 raktas. Auditorius turi tik viešąjį raktą. Ar auditorius gali patikrinti kvitą neprisijungęs?**

<details>
<summary>Atsakymas</summary>

Taip, kriptografiniam tikrinimui reikia tik viešojo rakto ir pasirašytų baitų. Auditorius
vis tiek turi gauti priimtą viešąjį raktą ir jį užfiksuoti nepriklausomai nuo kvito.
Nustačius šią pasitikėjimo konfigūraciją, tinklo užklausų nebereikia.
</details>

**2. Užpuolikas pakeičia kvito lauką `policy_id`, kad būtų teigiama, jog jam galiojo nuolaidesnė politika. Parašas buvo sukurtas pagal pradinį turinį. Kas nutinka tikrinant?**

<details>
<summary>Atsakymas</summary>

Tikrinimas nepavyksta. Parašas buvo apskaičiuotas pagal pradinio turinio kanoninius baitus; pakeitus bet kurį turinio lauką, šie baitai pasikeičia, todėl parašas tampa negaliojantis. Norint sukurti naują galiojantį parašą, užpuolikui reikėtų privačiojo rakto, kurio jis neturi.
</details>

**3. Kodėl kvite yra `tool_args_hash` ir `result_hash`, o ne neapdoroti argumentai ir rezultatas?**

<details>
<summary>Atsakymas</summary>

Dėl dviejų priežasčių. Pirma, kvitą gali tekti archyvuoti arba perduoti aplinkose, kuriose neapdoroto turinio (asmens duomenų, verslo duomenų) atskleidimas yra problema. Maiša leidžia kvitą išlaikyti mažą, o turinį – privatų; auditorius patikrina, ar maiša atitinka atskirai saugomą faktinio turinio kopiją. Antra, maišos yra fiksuoto dydžio; kvito su maišomis dydis yra apribotas, kad ir kokio dydžio būtų įvestys ir išvestys.
</details>

**4. Laukas `previous_receipt_hash` susieja kiekvieną kvitą su ankstesniuoju. Jei užpuolikas tyliai ištrina vieną kvitą iš grandinės vidurio, kas tampa negaliojančiu?**

<details>
<summary>Atsakymas</summary>

Visi kvitai, sukurti po ištrintojo. Jų `previous_receipt_hash` laukai nebeatitinka tikrosios grandinės (nes kvitas, į kurį jie nurodė, nebeegzistuoja arba grandinė dabar nurodo į kitą ankstesnį kvitą). Norėdamas nuslėpti ištrynimą, užpuolikas turėtų iš naujo pasirašyti visus vėlesnius kvitus, o tam reikėtų leidėjo privačiojo rakto. Iš naujo pasirašius kitu raktu, tikrinant pagal leidėjo raktą patikra nepavyktų.
</details>

**5. Kvitą pavyko patikrinti. Ar tai įrodo, kad agento veiksmas buvo teisingas, pagrįstas arba atitiko politiką?**

<details>
<summary>Atsakymas</summary>

Ne. Naudojant fiksuotą raktą ir grandinės kontekstą, galiojantis kvitas įrodo parašo priskyrimą,
turinio vientisumą ir ryšį su pateiktu ankstesniu kvitu. Jis NEĮRODO, kad
veiksmas buvo teisingas ar įvykdytas, kad politika buvo įvertinta, kad laiko žyma yra
patikima arba kad įrašų rinkinys yra išsamus. Tai svarbiausia šios pamokos riba.
</details>

## Praktinė užduotis

Atidarykite `code_samples/18-signed-receipts.ipynb` ir atlikite visas keturias dalis:

1. **1 dalis**: Pasirašykite savo pirmąjį kvitą ir jį patikrinkite.
2. **2 dalis**: Pakeiskite kvitą ir stebėkite, kaip tikrinimas nepavyksta.
3. **3 dalis**: Sudarykite trijų kvitų grandinę ir patikrinkite jos vientisumą.
4. **4 dalis**: Pritaikykite šį modelį agentui, sukurtam naudojant „Microsoft Agent Framework“: apgaubkite įrankio iškvietimą kvito pasirašymu, tada nepriklausomai patikrinkite kvitą.

**Papildomas iššūkis 1:** išplėskite kvito schemą savo pasirinktu papildomu lauku (pavyzdžiui, užklausos ID sekimui), atnaujinkite kanoninio pasirašymo logiką, kad jis būtų įtrauktas, ir patvirtinkite, jog kvitą vis dar galima sėkmingai patikrinti. Tada pakeiskite lauką po pasirašymo ir patvirtinkite, kad tikrinimas nepavyksta. Taip turėsite suprasti, kaip kiekvienas kanoninio kodavimo baitas prisideda prie parašo.

**Papildomas iššūkis 2:** apskaičiuokite dviejų kvitų SHA-256 maišą (deterministine tvarka sujungę jų kanoninius baitus) ir įterpkite gautą santrauką į trečią kvitą kaip naują lauką prieš jį pasirašydami. Patikrinkite, ar visus tris kvitus vis dar galima sėkmingai patikrinti. Taip sukūrėte vieno žingsnio įtraukimo įrodymą: kiekvienas, turintis trečią kvitą, gali įrodyti, kad pirmieji du egzistavo jo pasirašymo metu, neatskleisdamas jų turinio. Šį modelį dideliu mastu naudoja pasirinktinio atskleidimo kvitai („Merkle“ įsipareigojimai, RFC 6962).

## Išvada

Kriptografiniai kvitai suteikia DI agentams audito pėdsaką, kuris yra:

- **Nepriklausomai patikrinamas esant fiksuotam pasitikėjimui**: šalis, turinti priimtus viešuosius raktus ir pasirašytus baitus, gali atlikti patikrą nepriklausomai nuo paslaugos.
- **Atskleidžiantis klastojimą**: bet koks pakeitimas panaikina parašo galiojimą.
- **Perkeliamas**: kvitas yra mažas JSON failas; jį galima archyvuoti, perduoti ir patikrinti bet kur.
- **Atitinkantis standartus**: sukurtas remiantis Ed25519 (RFC 8032), JCS (RFC 8785) ir SHA-256 – plačiai naudojamais primityvais.

Jie nepakeičia įvesties tikrinimo, politikos vykdymo užtikrinimo, vykdytojo priėmimo,
rezultato įrodymų, išsamumo kontrolės ar tapatybės infrastruktūros. Jie yra šių
sluoksnių pagrindas. Reguliuojamose arba kelių organizacijų darbo eigose kvitai leidžia
nepriklausomai patikrinti konkrečius leidėjo teiginius pagal paties auditoriaus pasitikėjimo konfigūraciją.

Svarbiausia išvada: kvitai įrodo, kad konkretus raktas pasirašė konkretų
turinį. Pridėta laiko žyma yra pasirašiusiojo teiginys, nebent laikas patvirtintas atskirai. Kvitai
neįrodo, kad jų turinys buvo teisingas, kad veiksmas buvo įvykdytas arba kad
įrašų rinkinys yra išsamus. Aiškiai atskirkite šiuos dalykus.

## Produkcinės aplinkos kontrolinis sąrašas

Kai būsite pasirengę pereiti nuo šios pamokos prie kvitais pasirašomų agentų diegimo realioje aplinkoje:

- [ ] **Perkelkite pasirašymo raktą iš kūrėjo nešiojamojo kompiuterio.** Naudokite „Azure Key Vault“, „AWS KMS“ arba aparatinį saugos modulį. Privatusis raktas, kuriuo pasirašomi jūsų kvitai, niekada neturi būti saugomas versijų valdymo sistemoje ar programų kompiuteriuose nešifruotu pavidalu.
- [ ] **Nustatykite tikrintuvo pasitikėjimą raktais.** Paskelbkite raktus per JWK rinkinį arba registrą, tada pasirūpinkite, kad pasikliaujančios šalys užfiksuotų priimtą leidėjo tapatybę, raktų rinkinį ir rotacijos politiką už atskirų kvitų ribų. Vien įterptasis raktas nėra pasitikėjimo inkaras.
- [ ] **Pritvirtinkite grandinę išorėje.** Periodiškai įrašykite naujausios grandinės galvos maišą į skaidrumo žurnalą („Sigstore Rekor“, RFC 3161 laiko žymų tarnybą arba antrą vidinę sistemą), kad išorės šalis galėtų patvirtinti: „ši grandinė egzistavo šiuo metu“.
- [ ] **Saugokite kvitus nekintamai.** Tik papildyti skirtos objektų saugyklos („Azure Storage“ su nekintamumo politikomis, „AWS S3 Object Lock“) neleidžia viešai neatskleistam asmeniui perrašyti istorijos saugyklos lygmenyje.
- [ ] **Nuspręskite dėl saugojimo trukmės.** Pagal daugelį atitikties režimų reikalaujama saugoti kelerius metus. Suplanuokite kvitų kiekio augimą (kiekvienas kvitas yra ~500 baitų; agentas, atliekantis 10K iškvietimų per dieną, sukuria ~1.8 GB per metus).
- [ ] **Dokumentuokite, ko kvitai neapima.** Kvitai įrodo priskyrimą, vientisumą ir tvarką. Jūsų veiksmų vadove turėtų būti aiškiai išvardytos papildomos kontrolės priemonės (įvesties tikrinimas, politikos vykdymo užtikrinimas, dažnio ribojimas, tapatybės infrastruktūra), kurios jūsų valdymo sistemoje taikomos kartu su kvitais.

### Turite daugiau klausimų apie DI agentų apsaugą?

Prisijunkite prie [„Microsoft Foundry“ „Discord“](https://aka.ms/ai-agents/discord), susipažinkite su kitais besimokančiaisiais, dalyvaukite konsultacijų valandose ir gaukite atsakymus į klausimus apie DI agentus.

## Už šios pamokos ribų

Šioje pamokoje aptariamas vieno kvito pasirašymas ir maišomis susietos sekos. Tie patys primityvai jungiami į kelis pažangesnius modelius, su kuriais galite susidurti tobulėjant jūsų valdymo sistemai:

- **Pasirinktinis atskleidimas.** Kai kvito laukai įsipareigojami nepriklausomai („Merkle“ medžio principu, kaip RFC 6962), konkretiems auditoriams galite atskleisti konkrečius laukus ir įrodyti, kad likę laukai nepasikeitė, jų neatskleisdami. Tai naudinga, kai tas pats kvitas turi atitikti ir išsamų auditą (kuriam svarbus išsamumas), ir duomenų kiekio mažinimo reglamentus, tokius kaip BDAR (pagal kuriuos auditorius turėtų matyti tik tai, kas būtina).
- **Kvitų atšaukimas.** Jei pasirašymo raktas pažeidžiamas, reikia būdo pažymėti visus tuo raktu pasirašytus kvitus kaip nepatikimus nuo tam tikro laiko. Standartiniai modeliai: trumpai galiojantys pasirašymo raktai ir paskelbtas atšauktų raktų sąrašas arba skaidrumo žurnalas su atšaukimo įrašais.
- **Dvišaliai / padalyto parašo kvitai.** Kai kurie įgyvendinimai pasirašomą turinį padalija į dalis prieš vykdymą (`authorization_*`) ir po vykdymo (`result_*`), pasirašomas atskirai. Tai naudinga, kai autorizavimo sprendimą ir stebimą rezultatą pateikia skirtingi veikėjai arba jie pateikiami skirtingu metu. Šį modelį galima papildomai derinti su šioje pamokoje pateiktu kvito formatu.
- **Turinio komponavimas.** Kvitai užantspauduoja visus baitus, kuriuos įdedate į `result_hash`. Tikro pasaulio turinys dažnai būna išsamesnis nei vieno įrankio iškvietimo rezultatas: prieš priimant sprendimą atlikti svarstymai (modelio prognozė, apsvarstyti pasirinkimai, įrodymai ir jų išsamumas, rizikos vertinimas, atskaitomybės grandinė, vartų sprendimas) gali būti pateikiami turinyje ir užantspauduojami vienu kvitu. Taip kvito formatas išlieka minimalus, o turinio schemos gali kisti pagal sritis.
- **Atitiktis tarp įgyvendinimų.** Kelios nepriklausomos to paties kvito formato realizacijos (Python, TypeScript, Rust, Go) tikrina viena kitą pagal bendrus testų vektorius. Jei kuriate savo įgyvendinimą, palyginimas su paskelbtais vektoriais patvirtina suderinamumą duomenų perdavimo lygmenyje.
- **Perėjimas prie kvantinei kompiuterijai atsparios kriptografijos.** Ed25519 šiandien plačiai naudojamas, tačiau nėra atsparus kvantiniams kompiuteriams. Vien `alg` žymos nepakanka perėjimui: profilyje turi būti apibrėžtas ML-DSA raktų kodavimas, kanoniniai pasirašomi baitai, tikrinimas, pasikliaujančios šalies politika, apsauga nuo grįžimo prie silpnesnių nustatymų ir perėjimo semantika. Prieš teigdami apie suderinamumą, suplanuokite ir išbandykite dvigubo parašo perėjimą pagal bendrus vektorius.

## Papildomi ištekliai

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">IETF Internet-Draft: pasirašyti sprendimų kvitai, skirti mašinų tarpusavio prieigos kontrolei</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Atsakingasis DI, skirtas „Microsoft Foundry“</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032: Edvardso kreivių skaitmeninio parašo algoritmas (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785: JSON kanonikalizavimo schema (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962: sertifikatų skaidrumas</a> („Merkle“ medžio konstrukcija, naudojama pasirinktinio atskleidimo kvituose)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">„Microsoft Agent Governance Toolkit“, 33 pamoka: neprisijungus patikrinami sprendimų kvitai</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Kryžminio įgyvendinimų atitikties testų vektoriai</a> šioje pamokoje naudojamam kvito formatui (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">PyNaCl dokumentacija</a> (Ed25519 Python kalba)

## Ankstesnė pamoka

[Vietinių DI agentų kūrimas](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->