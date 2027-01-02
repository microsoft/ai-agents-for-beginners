# Példanyugták

Négy előre létrehozott nyugtafájl, amelyek a notebook futtatása nélkül is megtekinthetők.

| Fájl | Leírás |
|---|---|
| `01_valid_receipt.json` | Egy érvényes, aláírt nyugta egy `lookup_flights` eszközhíváshoz. Az ellenőrzés eredménye True. |
| `02_tampered_receipt.json` | Ugyanaz a nyugta, egy aláírás után módosított mezővel. Az ellenőrzés eredménye False. |
| `03_chain_three_receipts.json` | Három érvényes nyugta láncolata (search, hold, book) amelyek `previous_receipt_hash` mindegyike az előzőre hivatkozik. |
| `04_resigned_receipt.json` | Ugyanaz a nyugta, amelyet meghamisítottak, majd a támadó saját nyilvános kulcsával újra aláírtak, és amelybe ezt a kulcsot is beágyazták. A benne lévő kulccsal ellenőrizhető. A kibocsátó kulcsával megbukik. |

A mintafájlok közvetlenül a hasznos adat kanonikus JCS-bájtsorozatát írják alá Ed25519-cel.
A SHA-256 továbbra is használatban van a tartalomlenyomatokhoz és a nyugtalánc hivatkozásaihoz, de nem szolgál
az aláírás előtti extra előzetes hash-elésre.

## A minták ellenőrzése

A(z) `18-signed-receipts.ipynb`, futtasd először a Setupot és az 1–3. szakaszt.
A 3. szakasz határozza meg a következőt: `verify_chain`; az 1. és 2. szakasz önmagában nem elegendő.
Ezután futtasd az alábbi blokkot egy új cellában úgy, hogy a notebook munkakönyvtára
erre legyen `18-securing-ai-agents/code_samples`. Az alábbi mintafájlok elérési útjai ehhez a könyvtárhoz
viszonyítottak.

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

### A példa ellenőrzése Jupyter nélkül

A tároló gyökérkönyvtárából telepítsd a lecke függőségeit, majd futtasd a következőt:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

Ezek a tesztek végrehajtják a notebook Python-példáit és a fenti pontos README-blokkot.
Azt is ellenőrzik, hogy az ellenőrzők elutasítják a manipulált és a rögzítés nélküli kulcsokat. A tesztek kihagyják a notebook
telepítőcelláját, mert a függőségeket `%pip` külön telepítik. Nem módosítják a notebookot vagy a mintafájlokat.
A függőségeket külön telepítik. Nem módosítják a notebookot vagy a mintafájlokat.

## Hogyan készültek ezek

A mintafájlok a notebookkal azonos kódútvonalat használják, egyetlen rögzített aláírókulccsal
és rögzített időbélyegekkel, hogy bájtszinten reprodukálhatók legyenek. Újragenerálásuk:

```bash
python3 generate_fixtures.py
```

(A szkript helye `generate_fixtures.py` ebben a könyvtárban.)

`../test_signed_receipts.py` automatikusan ellenőrzi mindezt: lefuttatja a
notebook kódját, ellenőrzi ezt a négy mintafájlt a notebook
`verify_receipt` és `verify_chain`segítségével, valamint megerősíti, hogy a mintafájlok újragenerálása
azonos bájtsorozatot eredményez. Innen: `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## Mit tanulnak a diákok a nyers JSON vizsgálatából

A nyers nyugtaformátum olvasása olyan megértést ad, amelyet a notebook cellái
nem mindig nyújtanak. A JSON-t átfutó diákok gyakran észreveszik, hogy:

1. Az aláírás egy átlátszatlan base64url-karakterlánc, de minden más mező egyszerű,
   olvasható JSON. Az aláírás nem titkosítja a tartalmat, hanem hitelesíti azt.
2. A `public_key` a nyugtába van beágyazva, így a fájl
   önálló, de az auditor nem ezt használja az ellenőrzéshez. Hasonlítsd össze
   `02_tampered_receipt.json` -t a `04_resigned_receipt.json`-val: mindkettőt
   aláírás után módosították, de a másodikat a támadó saját kulcsával írták alá újra,
   így az a benne található kulccsal ellenőrizhető. A beágyazott kulcs
   azt mutatja, hogy a fájl belsőleg konzisztens. Csak egy máshonnan
   megszerzett kulcs árulja el, ki bocsátotta ki.
3. Bármely, a(z) `signature`-on kívüli mező egyetlen karakterének módosítása, majd
   ennek a fájlnak az újbóli összehasonlítása a(z) `02_tampered_receipt.json`segítségével kézzelfoghatóvá teszi a
   bájtszintű mechanizmust.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->