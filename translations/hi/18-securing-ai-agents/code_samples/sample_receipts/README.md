# नमूना रसीद फ़िक्स्चर

नोटबुक चलाए बिना निरीक्षण के लिए पहले से जनरेट की गई चार रसीद फ़ाइलें।

| फ़ाइल | विवरण |
|---|---|
| `01_valid_receipt.json` | किसी `lookup_flights` टूल कॉल के लिए एक वैध हस्ताक्षरित रसीद। सत्यापन से True मिलता है। |
| `02_tampered_receipt.json` | वही रसीद, जिसमें हस्ताक्षर करने के बाद एक फ़ील्ड बदल दिया गया है। सत्यापन से False मिलता है। |
| `03_chain_three_receipts.json` | तीन वैध रसीदों की एक शृंखला (search, hold, book) के साथ `previous_receipt_hash` जिनमें से हर एक पिछली रसीद से जुड़ी है। |
| `04_resigned_receipt.json` | वही रसीद, जिसके साथ छेड़छाड़ करके फिर हमलावर ने अपने सार्वजनिक कुंजी को इसमें एम्बेड करके उस पर दोबारा हस्ताक्षर किए हैं। यह इसके भीतर मौजूद कुंजी से सत्यापित होती है। जारीकर्ता की कुंजी से सत्यापित नहीं होती। |

ये फ़िक्स्चर पेलोड के कैननिकल JCS बाइट्स पर सीधे Ed25519 से हस्ताक्षर करते हैं।
SHA-256 का उपयोग अब भी सामग्री डाइजेस्ट और रसीद-शृंखला के लिंक के लिए होता है, न कि हस्ताक्षर करने से पहले
एक अतिरिक्त प्री-हैश के रूप में।

## नमूनों का सत्यापन

में `18-signed-receipts.ipynb`, पहले Setup और Sections 1 से 3 तक चलाएँ।
Section 3 परिभाषित करता है `verify_chain`; केवल Sections 1 और 2 पर्याप्त नहीं हैं।
फिर, नोटबुक की कार्यशील डायरेक्टरी को
पर सेट करके, किसी नए सेल में निम्न ब्लॉक चलाएँ `18-securing-ai-agents/code_samples`। नीचे दिए गए फ़िक्स्चर पथ
उस डायरेक्टरी के सापेक्ष हैं।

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

### Jupyter के बिना उदाहरण की जाँच

रिपॉज़िटरी के रूट से, पाठ के लिए आवश्यक डिपेंडेंसी इंस्टॉल करें और चलाएँ:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

ये परीक्षण नोटबुक के Python उदाहरणों और ऊपर दिए गए ठीक उसी README ब्लॉक को चलाते हैं।
ये यह भी जाँचते हैं कि सत्यापक छेड़छाड़ और पिन न की गई कुंजियों को अस्वीकार करते हैं। परीक्षण नोटबुक के
सेटअप सेल को छोड़ देते हैं, क्योंकि डिपेंडेंसी `%pip` अलग से इंस्टॉल की जाती हैं।
ये नोटबुक या फ़िक्स्चर में कोई बदलाव नहीं करते।

## इन्हें कैसे जनरेट किया गया

फ़िक्स्चर में नोटबुक वाला ही कोड पथ इस्तेमाल किया गया है, जिसमें बाइट-दर-बाइट पुनरुत्पादकता के लिए एक तय हस्ताक्षर कुंजी
और तय टाइमस्टैम्प हैं। इन्हें फिर से जनरेट करने के लिए:

```bash
python3 generate_fixtures.py
```

(स्क्रिप्ट इस डायरेक्टरी में `generate_fixtures.py` पर है।)

`../test_signed_receipts.py` यह इन सबकी अपने-आप जाँच करता है: यह
नोटबुक का कोड चलाता है, नोटबुक के
`verify_receipt` और `verify_chain`से इन चार फ़िक्स्चर का सत्यापन करता है, और पुष्टि करता है कि फ़िक्स्चर को फिर से जनरेट करने पर
बाइट्स एकदम समान मिलते हैं। यहाँ से `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## कच्चे JSON का निरीक्षण करके विद्यार्थी क्या सीखते हैं

कच्चे रसीद फ़ॉर्मैट को पढ़ने से ऐसी समझ विकसित होती है, जो नोटबुक के सेल हमेशा नहीं दे पाते।
JSON को सरसरी तौर पर देखने वाले विद्यार्थी अक्सर ध्यान देते हैं:

1. हस्ताक्षर एक अपारदर्शी base64url स्ट्रिंग है, लेकिन बाकी हर फ़ील्ड सादा
   पठनीय JSON है। हस्ताक्षर सामग्री को एन्क्रिप्ट नहीं करता; यह उसकी प्रामाणिकता की पुष्टि करता है।
2. यह `public_key` रसीद में एम्बेड की गई है, जिससे फ़ाइल
   स्व-निहित बनती है, लेकिन ऑडिटर इसी के आधार पर सत्यापन नहीं करता। इसकी तुलना
   `02_tampered_receipt.json` से करें `04_resigned_receipt.json`: दोनों में हस्ताक्षर के बाद बदलाव किए गए थे, लेकिन दूसरे पर हमलावर की
   अपनी कुंजी से दोबारा हस्ताक्षर किए गए थे, इसलिए यह उस कुंजी से सत्यापित होता है जिसे वह अपने साथ रखता है।
   एम्बेड की गई कुंजी
   आपको बताती है कि फ़ाइल आंतरिक रूप से सुसंगत है। केवल कहीं और से प्राप्त की गई कुंजी ही
   आपको बताती है कि इसे किसने जारी किया।
3. किसी भी फ़ील्ड के एक अक्षर को बदलकर, `signature`फिर
   से इस फ़ाइल की दोबारा तुलना करने पर `02_tampered_receipt.json`बाइट-स्तरीय प्रक्रिया
   ठोस रूप से समझ आती है।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->