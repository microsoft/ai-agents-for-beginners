# Faili za Sampuli za Risiti

Faili nne za risiti zilizozalishwa mapema ili zikaguliwe bila kuendesha daftari.

| Faili | Maelezo |
|---|---|
| `01_valid_receipt.json` | Risiti halali iliyotiwa saini ya `lookup_flights` mwito wa zana. Uthibitishaji hurejesha True. |
| `02_tampered_receipt.json` | Risiti hiyo hiyo yenye sehemu moja iliyobadilishwa baada ya kutiwa saini. Uthibitishaji hurejesha False. |
| `03_chain_three_receipts.json` | Msururu wa risiti tatu halali (search, hold, book) zilizounganishwa kwa `previous_receipt_hash` kila moja na ile iliyotangulia. |
| `04_resigned_receipt.json` | Risiti hiyo hiyo iliyochezewa na kisha kutiwa saini upya na mshambuliaji, huku ufunguo wake wa umma ukiwa umejumuishwa. Huthibitishwa kwa kutumia ufunguo uliomo ndani yake. Huthibitishwa kuwa batili kwa kutumia ufunguo wa mtoaji. |

Faili za sampuli hutia saini moja kwa moja baiti za JCS za kawaida za mzigo wa data kwa kutumia Ed25519.
SHA-256 bado hutumika kwa digest za maudhui na viungo vya msururu wa risiti, lakini si kama
hashi ya ziada kabla ya kutia saini.

## Kuthibitisha sampuli

Ndani ya `18-signed-receipts.ipynb`, endesha Setup na Sehemu za 1 hadi 3 kwanza.
Sehemu ya 3 inafafanua `verify_chain`; Sehemu za 1 na 2 pekee hazitoshi.
Kisha endesha bloku ifuatayo katika kisanduku kipya, huku saraka ya kazi ya daftari ikiwa
imewekwa kuwa `18-securing-ai-agents/code_samples`. Njia za faili za sampuli zilizo hapa chini zinahusiana
na saraka hiyo.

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

### Kukagua mfano bila Jupyter

Kutoka kwenye mzizi wa hazina, sakinisha vitegemezi vya somo na uendeshe:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

Majaribio haya huendesha mifano ya Python ya daftari na bloku halisi ya README
hapo juu. Pia hukagua kwamba wathibitishaji hukataa kuchezea data na funguo zisizowekwa wazi.
Majaribio huruka kisanduku cha `%pip` usanidi cha daftari kwa sababu vitegemezi
husakinishwa kando. Hayabadili daftari wala faili za sampuli.

## Jinsi hizi zilivyotengenezwa

Faili za sampuli hutumia njia ileile ya msimbo kama daftari, zikiwa na ufunguo mmoja thabiti wa kutia saini
na mihuri ya muda thabiti ili baiti ziweze kuzalishwa tena sawasawa. Ili kuzalisha upya:

```bash
python3 generate_fixtures.py
```

(Hati iko kwenye `generate_fixtures.py` katika saraka hii.)

`../test_signed_receipts.py` hukagua haya yote kiotomatiki: huendesha msimbo wa
daftari, huthibitisha faili hizi nne za sampuli kwa kutumia
`verify_receipt` ya daftari na `verify_chain`, na kuthibitisha kwamba kuzalisha upya
faili za sampuli hutoa baiti zinazofanana. Kutoka `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## Wanafunzi hujifunza nini kwa kukagua JSON ghafi

Kusoma umbizo ghafi la risiti husaidia kujenga uelewa ambao visanduku vya daftari
havitoi kila mara. Wanafunzi wanaopitia JSON haraka mara nyingi hugundua:

1. Sahihi ni mfuatano usioeleweka wa base64url, lakini sehemu nyingine zote ni JSON
   inayosomeka wazi. Sahihi haisimbaji maudhui kwa njia fiche; inathibitisha uhalisi wake.
2. Ufunguo wa umma wa `public_key` umejumuishwa kwenye risiti, jambo linalofanya faili iwe
   kamili yenyewe, lakini si ufunguo ambao mkaguzi huthibitisha dhidi yake. Linganisha
   `02_tampered_receipt.json` na `04_resigned_receipt.json`: zote mbili
   zilibadilishwa baada ya kutiwa saini, lakini ya pili ilitiwa saini upya kwa kutumia ufunguo wa mshambuliaji
   mwenyewe, kwa hiyo inathibitishwa kwa kutumia ufunguo ilio nao. Ufunguo uliopachikwa
   hukueleza kwamba faili ina ulinganifu wa ndani. Ufunguo uliopatikana
   mahali pengine pekee ndio hukuambia ni nani aliyeitoa.
3. Kubadilisha herufi moja ya sehemu yoyote iliyo nje ya `signature`, kisha
   kulinganisha faili hii tena na `02_tampered_receipt.json`hufanya
   utaratibu wa kiwango cha baiti ueleweke wazi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->