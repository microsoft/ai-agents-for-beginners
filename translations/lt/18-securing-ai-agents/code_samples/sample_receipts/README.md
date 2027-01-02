# Pavyzdiniai kvitų failai

Keturi iš anksto sugeneruoti kvitų failai, kuriuos galima peržiūrėti nepaleidžiant bloknoto.

| Failas | Kas tai |
|---|---|
| `01_valid_receipt.json` | Galiojantis pasirašytas kvitas, skirtas `lookup_flights` įrankio iškvietimui. Patikra grąžina True. |
| `02_tampered_receipt.json` | Tas pats kvitas su vienu lauku, pakeistu po pasirašymo. Patikra grąžina False. |
| `03_chain_three_receipts.json` | Trijų galiojančių kvitų grandinė (search, hold, book) kurioje `previous_receipt_hash` kiekvienas susietas su ankstesniu. |
| `04_resigned_receipt.json` | Tas pats kvitas, pakeistas ir vėliau iš naujo pasirašytas užpuoliko, įterpus jo paties viešąjį raktą. Patikra sėkminga naudojant jame esantį raktą, bet nepavyksta naudojant išdavėjo raktą. |

Bandomieji failai tiesiogiai pasirašo kanoninius naudingosios apkrovos JCS baitus naudodami Ed25519.
SHA-256 ir toliau naudojama turinio santraukoms ir kvitų grandinės saitams apskaičiuoti, bet ne kaip
papildomas išankstinis maišos skaičiavimas prieš pasirašymą.

## Pavyzdžių tikrinimas

Faile `18-signed-receipts.ipynb`, pirmiausia paleiskite Setup ir 1–3 skyrius.
3 skyriuje apibrėžiamas `verify_chain`; vien 1 ir 2 skyrių nepakanka.
Tada paleiskite toliau pateiktą bloką naujame langelyje, nustatę bloknoto darbinį katalogą
į `18-securing-ai-agents/code_samples`. Toliau nurodyti bandomųjų failų keliai yra santykiniai
šio katalogo atžvilgiu.

```python
import json
from pathlib import Path

fixture_dir = Path("sample_receipts")

# The issuer's key, pinned here rather than read from any receipt. In a real
# deployment it comes from the issuer's JWK Set or a pinned config value.
# This is the public half of the fixed signing key in generate_fixtures.py.
ISSUER_KEY = "11qYAYKxCrfVS_7TyWQHOg7hcvPapiMlrwIaaPcHURo"

valid = json.loads((fixture_dir / "01_valid_receipt.json").read_text(encoding="utf-8"))
print(f"Valid receipt: {verify_receipt(valid, ISSUER_KEY)}")        # True

tampered = json.loads((fixture_dir / "02_tampered_receipt.json").read_text(encoding="utf-8"))
print(f"Tampered receipt: {verify_receipt(tampered, ISSUER_KEY)}")  # False

chain = json.loads((fixture_dir / "03_chain_three_receipts.json").read_text(encoding="utf-8"))
for r in verify_chain(chain, ISSUER_KEY):
    print(f"  Receipt {r['index']} ({r['tool']}): {'VALID' if r['overall_valid'] else 'INVALID'}")

# The forgery. Verified against the key it carries, it passes. Against the
# issuer's key, it fails. Only the second question is worth asking.
forged = json.loads((fixture_dir / "04_resigned_receipt.json").read_text(encoding="utf-8"))
print(f"Forged, checked against its own key: "
      f"{verify_receipt(forged, forged['signature']['public_key'])}")  # True
print(f"Forged, checked against issuer key:  "
      f"{verify_receipt(forged, ISSUER_KEY)}")                        # False
```

### Pavyzdžio tikrinimas nenaudojant Jupyter

Iš saugyklos šakninio katalogo įdiekite mokomosios medžiagos priklausomybes ir paleiskite:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

Šie testai vykdo bloknoto Python pavyzdžius ir tikslų pirmiau pateiktą README bloką.
Jie taip pat patikrina, ar tikrintuvai atmeta pakeistus kvitus ir nepririštus raktus. Testai praleidžia bloknoto
sąrankos langelį, nes priklausomybės `%pip` įdiegiamos atskirai. Jie nekeičia bloknoto ar bandomųjų failų.
Jie nekeičia bloknoto ar bandomųjų failų.

## Kaip jie buvo sugeneruoti

Bandomiesiems failams naudotas tas pats kodo kelias kaip ir bloknote, vienas fiksuotas pasirašymo raktas ir fiksuotos laiko žymos, kad baitai būtų atkuriami identiškai. Norėdami sugeneruoti iš naujo:
Norėdami sugeneruoti iš naujo:

```bash
python3 generate_fixtures.py
```

(Skriptas yra `generate_fixtures.py` šiame kataloge.)

`../test_signed_receipts.py` automatiškai visa tai patikrina: paleidžia
bloknoto kodą, patikrina šiuos keturis bandomuosius failus naudodamas bloknoto
`verify_receipt` ir `verify_chain`ir patvirtina, kad iš naujo sugeneravus
Iš `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## Ko mokiniai išmoksta peržiūrėdami neapdorotą JSON

Skaitant neapdorotą kvito formatą geriau suprantami dalykai, kurių bloknoto langeliai ne visada atskleidžia.
JSON peržvelgę mokiniai dažnai pastebi:

1. Parašas yra nepermatoma base64url eilutė, tačiau visi kiti laukai pateikti įskaitomu JSON formatu. Parašas turinio neužšifruoja – jis patvirtina jo autentiškumą.
   Parašas turinio neužšifruoja – jis patvirtina jo autentiškumą.
2. Į kvitą įterptas `public_key` dėl to failas yra
   Palyginkite
   `02_tampered_receipt.json` su `04_resigned_receipt.json`: abu buvo
   pakeisti po pasirašymo, tačiau antrasis iš naujo pasirašytas užpuoliko
   paties raktu, todėl patikra sėkminga naudojant jame esantį raktą. Įterptas raktas
   parodo, kad failas yra viduje nuoseklus. Tik kitur gautas raktas
   parodo, kas jį išdavė.
3. Pakeitus vieną bet kurio lauko, esančio už `signature`ribų, simbolį ir tada
   dar kartą palyginus šį failą su `02_tampered_receipt.json`konkrečiai parodo baitų lygmens mechanizmą.
   konkrečiai parodo baitų lygmens mechanizmą.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->