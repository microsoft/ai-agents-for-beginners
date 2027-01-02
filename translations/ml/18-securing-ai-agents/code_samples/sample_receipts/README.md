# സാമ്പിൾ രസീത് ഫിക്‌ചറുകൾ

നോട്ട്ബുക്ക് പ്രവർത്തിപ്പിക്കാതെ പരിശോധിക്കാനായി മുൻകൂട്ടി സൃഷ്ടിച്ച നാല് രസീത് ഫയലുകൾ.

| ഫയൽ | അതെന്താണ് |
|---|---|
| `01_valid_receipt.json` | ഒരു സാധുവായ ഒപ്പിട്ട രസീത് `lookup_flights` ടൂൾ കോൾ. പരിശോധന True നൽകുന്നു. |
| `02_tampered_receipt.json` | ഒപ്പിട്ടതിനുശേഷം ഒരു ഫീൽഡ് മാറ്റിയ അതേ രസീത്. പരിശോധന False നൽകുന്നു. |
| `03_chain_three_receipts.json` | സാധുവായ മൂന്ന് രസീതുകളുടെ ഒരു ശൃംഖല (search, hold, book) ഉൾക്കൊള്ളുന്ന `previous_receipt_hash` ഓരോന്നും മുമ്പത്തേതുമായി ബന്ധിപ്പിച്ചിരിക്കുന്നു. |
| `04_resigned_receipt.json` | മാറ്റം വരുത്തിയശേഷം ആക്രമണകാരി വീണ്ടും ഒപ്പിട്ട അതേ രസീത്; അതിൽ ആക്രമണകാരിയുടെ സ്വന്തം പൊതു കീ ഉൾച്ചേർത്തിരിക്കുന്നു. അതിലുള്ള കീയുപയോഗിച്ച് പരിശോധിക്കുമ്പോൾ സാധുവാണ്. ഇഷ്യൂവറുടെ കീയുപയോഗിച്ച് പരിശോധിക്കുമ്പോൾ പരാജയപ്പെടുന്നു. |

ഫിക്‌ചറുകൾ പേലോഡിന്റെ കാനോണിക്കൽ JCS ബൈറ്റുകളിൽ നേരിട്ട് Ed25519 ഉപയോഗിച്ച് ഒപ്പിടുന്നു.
ഉള്ളടക്ക ഡൈജസ്റ്റുകൾക്കും രസീത്-ശൃംഖല ലിങ്കുകൾക്കും SHA-256 തുടർന്നും ഉപയോഗിക്കുന്നു; എന്നാൽ ഒപ്പിടുന്നതിന് മുമ്പുള്ള ഒരു
അധിക പ്രീ-ഹാഷായി അല്ല.

## സാമ്പിളുകൾ പരിശോധിക്കൽ

ൽ `18-signed-receipts.ipynb`ആദ്യം Setup-ഉം Sections 1 മുതൽ 3 വരെയും പ്രവർത്തിപ്പിക്കുക.
Section 3 നിർവചിക്കുന്നത് `verify_chain`ആണ്; Sections 1, 2 എന്നിവ മാത്രം മതിയാകില്ല.
തുടർന്ന്, നോട്ട്ബുക്കിന്റെ പ്രവർത്തന ഡയറക്ടറി
ആയി സജ്ജീകരിച്ച്, പുതിയ സെല്ലിൽ താഴെപ്പറയുന്ന ബ്ലോക്ക് പ്രവർത്തിപ്പിക്കുക `18-securing-ai-agents/code_samples`. താഴെയുള്ള ഫിക്‌ചർ പാതകൾ ആ ഡയറക്ടറിയെ അപേക്ഷിച്ചുള്ളവയാണ്
.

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

### Jupyter ഇല്ലാതെ ഉദാഹരണം പരിശോധിക്കൽ

റിപ്പോസിറ്ററി റൂട്ടിൽ നിന്ന് പാഠത്തിനാവശ്യമായ ഡിപൻഡൻസികൾ ഇൻസ്റ്റാൾ ചെയ്ത് ഇത് പ്രവർത്തിപ്പിക്കുക:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

ഈ ടെസ്റ്റുകൾ നോട്ട്ബുക്കിലെ Python ഉദാഹരണങ്ങളും മുകളിലുള്ള കൃത്യമായ README ബ്ലോക്കും പ്രവർത്തിപ്പിക്കുന്നു
യും. മാറ്റം വരുത്തിയ ഫിക്‌ചറുകളും പിൻ ചെയ്യാത്ത കീകളും വെരിഫയർ നിരസിക്കുന്നുണ്ടെന്നും അവ പരിശോധിക്കുന്നു. ടെസ്റ്റുകൾ നോട്ട്ബുക്കിലെ
സജ്ജീകരണ സെൽ ഒഴിവാക്കുന്നു; കാരണം ഡിപൻഡൻസികൾ `%pip` വേറെയായി ഇൻസ്റ്റാൾ ചെയ്യുന്നു.
അവ നോട്ട്ബുക്കിലോ ഫിക്‌ചറുകളിലോ മാറ്റം വരുത്തുന്നില്ല.

## ഇവ എങ്ങനെ സൃഷ്ടിച്ചു

ഒരു സ്ഥിരമായ ഒപ്പിടൽ കീയും ബൈറ്റ്-തലത്തിൽ പുനരുത്പാദിപ്പിക്കാവുന്ന ഫലത്തിനായി നിശ്ചിത ടൈംസ്റ്റാമ്പുകളും ഉപയോഗിച്ച്, നോട്ട്ബുക്കിലുള്ള അതേ കോഡ് പാതയാണ് ഫിക്‌ചറുകൾ ഉപയോഗിക്കുന്നത്.
വീണ്ടും സൃഷ്ടിക്കാൻ:

```bash
python3 generate_fixtures.py
```

(സ്ക്രിപ്റ്റ് ഇവിടെയാണ്: `generate_fixtures.py` ഈ ഡയറക്ടറിയിൽ.)

`../test_signed_receipts.py` ഇതെല്ലാം സ്വയമേവ പരിശോധിക്കുന്നു: ഇത്
നോട്ട്ബുക്കിന്റെ കോഡ് പ്രവർത്തിപ്പിക്കുകയും ഈ നാല് ഫിക്‌ചറുകൾ നോട്ട്ബുക്കിലെ
`verify_receipt` ഉം `verify_chain`ഉം ഉപയോഗിച്ച് പരിശോധിക്കുകയും, വീണ്ടും സൃഷ്ടിച്ച
ഫിക്‌ചറുകൾക്ക് ഒരേ ബൈറ്റുകളാണെന്ന് ഉറപ്പാക്കുകയും ചെയ്യുന്നു. ഇതിൽ നിന്ന് `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## റോ JSON പരിശോധിക്കുന്നതിലൂടെ വിദ്യാർത്ഥികൾ എന്താണ് പഠിക്കുന്നത്

റോ രസീത് ഫോർമാറ്റ് വായിക്കുന്നത്, നോട്ട്ബുക്കിലെ സെല്ലുകൾ എല്ലായ്പ്പോഴും നൽകാത്ത ഒരു ഉൾക്കാഴ്ച വളർത്തുന്നു
JSON ഒന്ന് ഓടിച്ചുനോക്കുന്ന വിദ്യാർത്ഥികൾ പലപ്പോഴും ശ്രദ്ധിക്കുന്നത്:

1. ഒപ്പ് വായിക്കാനാവാത്ത base64url സ്ട്രിങ്ങാണ്; എന്നാൽ മറ്റെല്ലാ ഫീൽഡുകളും സാധാരണ
   വായിക്കാവുന്ന JSON ആണ്. ഒപ്പ് ഉള്ളടക്കം എൻക്രിപ്റ്റ് ചെയ്യുന്നില്ല; അത് ഉള്ളടക്കത്തിന്റെ ആധികാരികത സാക്ഷ്യപ്പെടുത്തുന്നു.
2. ആ `public_key` രസീതിൽ ഉൾച്ചേർത്തിരിക്കുന്നു; അതിനാൽ ഫയൽ
   സ്വയംപര്യാപ്തമാണ്, എന്നാൽ ഓഡിറ്റർ പരിശോധിക്കാൻ ഉപയോഗിക്കുന്നത് അതല്ല. ഇത്
   `02_tampered_receipt.json` ഇതുമായി താരതമ്യം ചെയ്യുക `04_resigned_receipt.json`: രണ്ടും
   ഒപ്പിട്ടതിനുശേഷം മാറ്റം വരുത്തിയവയാണ്; എന്നാൽ രണ്ടാമത്തേത് ആക്രമണകാരിയുടെ
   സ്വന്തം കീ ഉപയോഗിച്ച് വീണ്ടും ഒപ്പിട്ടതിനാൽ, അതിൽ ഉൾക്കൊള്ളുന്ന കീ ഉപയോഗിച്ച് പരിശോധിക്കുമ്പോൾ സാധുവാകുന്നു. ഉൾച്ചേർത്ത കീ
   ഫയൽ ആന്തരികമായി ഏകോപിതമാണെന്ന് നിങ്ങളോട് പറയുന്നു. മറ്റെവിടെനിന്നെങ്കിലും ലഭിച്ച കീ മാത്രമാണ്
   ആരാണ് അത് നൽകിയതെന്ന് നിങ്ങളോട് പറയുന്നത്.
3. ഇതിന് പുറത്തുള്ള ഏതെങ്കിലും ഫീൽഡിലെ ഒറ്റ അക്ഷരം മാറ്റിയശേഷം `signature`യും, തുടർന്ന്
   ഈ ഫയലിനെ ഇതുമായി വീണ്ടും താരതമ്യം ചെയ്യുന്നതും `02_tampered_receipt.json`യും,
   ബൈറ്റ്-തലത്തിലുള്ള സംവിധാനത്തെ വ്യക്തമായി മനസ്സിലാക്കാൻ സഹായിക്കുന്നു.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->