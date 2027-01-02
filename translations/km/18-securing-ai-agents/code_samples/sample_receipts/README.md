# ឯកសារគំរូបង្កាន់ដៃ

ឯកសារបង្កាន់ដៃដែលបានបង្កើតជាមុនចំនួនបួន សម្រាប់ពិនិត្យដោយមិនចាំបាច់ដំណើរការ notebook។

| ឯកសារ | ការពិពណ៌នា |
|---|---|
| `01_valid_receipt.json` | បង្កាន់ដៃដែលបានចុះហត្ថលេខាត្រឹមត្រូវ សម្រាប់ការហៅ `lookup_flights` ឧបករណ៍។ ការផ្ទៀងផ្ទាត់ត្រឡប់មកវិញជា True។ |
| `02_tampered_receipt.json` | បង្កាន់ដៃដដែល ប៉ុន្តែមានវាលមួយត្រូវបានកែប្រែបន្ទាប់ពីចុះហត្ថលេខា។ ការផ្ទៀងផ្ទាត់ត្រឡប់មកវិញជា False។ |
| `03_chain_three_receipts.json` | ខ្សែសង្វាក់នៃបង្កាន់ដៃត្រឹមត្រូវចំនួនបី (ស្វែងរក, រក្សាទុក, កក់) ដោយ `previous_receipt_hash` ភ្ជាប់បង្កាន់ដៃនីមួយៗទៅនឹងបង្កាន់ដៃមុន។ |
| `04_resigned_receipt.json` | បង្កាន់ដៃដដែលត្រូវបានកែបន្លំ រួចចុះហត្ថលេខាឡើងវិញដោយអ្នកវាយប្រហារ ដោយបង្កប់សោសាធារណៈផ្ទាល់ខ្លួនរបស់អ្នកវាយប្រហារ។ វាផ្ទៀងផ្ទាត់បានដោយប្រើសោដែលមាននៅក្នុងបង្កាន់ដៃ។ ប៉ុន្តែផ្ទៀងផ្ទាត់មិនបានដោយប្រើសោរបស់អ្នកចេញផ្សាយ។ |

ឯកសារគំរូទាំងនេះចុះហត្ថលេខាដោយផ្ទាល់លើបៃ JCS ស្តង់ដាររបស់ payload ដោយប្រើ Ed25519។
SHA-256 នៅតែត្រូវបានប្រើសម្រាប់ digest នៃមាតិកា និងតំណភ្ជាប់ខ្សែសង្វាក់បង្កាន់ដៃ ប៉ុន្តែមិនមែនជា
ការធ្វើ hash ជាមុនបន្ថែម មុនពេលចុះហត្ថលេខាទេ។

## ការផ្ទៀងផ្ទាត់ឯកសារគំរូ

នៅក្នុង `18-signed-receipts.ipynb`សូមដំណើរការ Setup និង Sections 1 ដល់ 3 ជាមុនសិន។
Section 3 កំណត់និយមន័យ `verify_chain`; Sections 1 និង 2 តែឯងមិនគ្រប់គ្រាន់ទេ។
បន្ទាប់មក ដំណើរការប្លុកខាងក្រោមក្នុងក្រឡាថ្មី ដោយកំណត់ថតធ្វើការរបស់ notebook
ទៅជា `18-securing-ai-agents/code_samples`។ ផ្លូវទៅកាន់ឯកសារគំរូខាងក្រោមគឺជាផ្លូវទាក់ទង
នឹងថតនោះ។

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

### ពិនិត្យឧទាហរណ៍ដោយមិនប្រើ Jupyter

ពីថត root របស់ឃ្លាំងកូដ សូមដំឡើង dependencies សម្រាប់មេរៀន ហើយដំណើរការ៖

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

តេស្តទាំងនេះដំណើរការឧទាហរណ៍ Python របស់ notebook និងប្លុក README ខាងលើដូចគ្នាបេះបិទ
។ ពួកវាក៏ពិនិត្យផងដែរថា អ្នកផ្ទៀងផ្ទាត់បដិសេធការកែបន្លំ និងសោដែលមិនបានកំណត់ជាមុន។ តេស្តទាំងនេះរំលង
ក្រឡា setup របស់ notebook ព្រោះ dependencies `%pip` ត្រូវបានដំឡើងដាច់ដោយឡែក។ តេស្តទាំងនេះមិនកែប្រែ notebook ឬឯកសារគំរូទេ។
តេស្តទាំងនេះមិនកែប្រែ notebook ឬឯកសារគំរូទេ។

## របៀបបង្កើតឯកសារទាំងនេះ

ឯកសារគំរូប្រើផ្លូវកូដដូចគ្នានឹង notebook ដោយប្រើសោចុះហត្ថលេខាថេរមួយ និង timestamp ថេរ
ដើម្បីឱ្យអាចបង្កើតបៃដូចគ្នាឡើងវិញបាន។ ដើម្បីបង្កើតឡើងវិញ៖

```bash
python3 generate_fixtures.py
```

(ស្គ្រីបស្ថិតនៅ `generate_fixtures.py` ក្នុងថតនេះ។)

`../test_signed_receipts.py` ពិនិត្យទាំងអស់នេះដោយស្វ័យប្រវត្តិ៖ វាដំណើរការ
កូដរបស់ notebook ផ្ទៀងផ្ទាត់ឯកសារគំរូទាំងបួននេះដោយប្រើ
`verify_receipt` របស់ notebook និង `verify_chain`ហើយបញ្ជាក់ថាការបង្កើត
ឯកសារគំរូឡើងវិញផ្តល់បៃដូចគ្នាបេះបិទ។ ពី `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## អ្វីដែលសិស្សរៀនពីការពិនិត្យ JSON ដើម

ការអានទម្រង់បង្កាន់ដៃដើមជួយបង្កើតការយល់ដឹង ដែលកោសិកានៅក្នុង notebook
មិនតែងតែអាចផ្តល់បានទេ។ សិស្សដែលមើលរំលង JSON ជាញឹកញាប់សង្កេតឃើញថា៖

1. ហត្ថលេខាជាខ្សែអក្សរ base64url ដែលមិនអាចអានយល់ដោយផ្ទាល់ ប៉ុន្តែវាលផ្សេងទាំងអស់គឺជា JSON ដែលអាច
   អានយល់បាន។ ហត្ថលេខាមិនអ៊ិនគ្រីបមាតិកាទេ ប៉ុន្តែបញ្ជាក់ភាពត្រឹមត្រូវរបស់វា។
2. សោ `public_key` ត្រូវបានបង្កប់ក្នុងបង្កាន់ដៃ ដែលធ្វើឱ្យឯកសារនេះ
   មានគ្រប់ធាតុដោយខ្លួនឯង ប៉ុន្តែមិនមែនជាសោដែលសវនករផ្ទៀងផ្ទាត់ជាមួយនោះទេ។ សូមប្រៀបធៀប
   `02_tampered_receipt.json` ជាមួយ `04_resigned_receipt.json`៖ ទាំងពីរត្រូវបាន
   កែប្រែបន្ទាប់ពីចុះហត្ថលេខា ប៉ុន្តែឯកសារទីពីរត្រូវបានចុះហត្ថលេខាឡើងវិញដោយប្រើសោ
   ផ្ទាល់ខ្លួនរបស់អ្នកវាយប្រហារ ដូច្នេះវាផ្ទៀងផ្ទាត់បានដោយប្រើសោដែលវាផ្ទុក។ សោដែលបង្កប់
   ប្រាប់អ្នកថាឯកសារមានភាពស៊ីសង្វាក់គ្នាផ្ទៃក្នុង។ មានតែសោដែលទទួលបាន
   ពីប្រភពផ្សេងប៉ុណ្ណោះដែលប្រាប់អ្នកថានរណាជាអ្នកចេញឯកសារនេះ។
3. ការកែប្រែតួអក្សរតែមួយនៅក្នុងវាលណាមួយក្រៅពី `signature`ហើយបន្ទាប់មក
   ប្រៀបធៀបឯកសារនេះម្ដងទៀតជាមួយ `02_tampered_receipt.json`ធ្វើឱ្យយន្តការកម្រិត
   បៃកាន់តែងាយយល់ជាក់ស្តែង។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->