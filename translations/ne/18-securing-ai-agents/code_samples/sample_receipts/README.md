# नमुना रसिद फिक्स्चरहरू

नोटबुक नचलाइकन निरीक्षण गर्नका लागि पहिल्यै सिर्जना गरिएका चार रसिद फाइलहरू।

| फाइल | विवरण |
|---|---|
| `01_valid_receipt.json` | यसका लागि मान्य हस्ताक्षरित रसिद `lookup_flights` उपकरण कल। प्रमाणीकरणले True फर्काउँछ। |
| `02_tampered_receipt.json` | हस्ताक्षर गरेपछि एउटा फिल्ड परिवर्तन गरिएको उही रसिद। प्रमाणीकरणले False फर्काउँछ। |
| `03_chain_three_receipts.json` | तीनवटा मान्य रसिदहरूको शृङ्खला (खोज, होल्ड, बुकिङ) जसमा `previous_receipt_hash` प्रत्येकलाई अघिल्लो रसिदसँग जोडिएको छ। |
| `04_resigned_receipt.json` | आक्रमणकारीले छेडछाड गरेपछि आफ्नै सार्वजनिक कुञ्जी समावेश गरेर पुनः हस्ताक्षर गरेको उही रसिद। यसमा भएको कुञ्जीबाट प्रमाणीकरण सफल हुन्छ। जारीकर्ताको कुञ्जीबाट भने असफल हुन्छ। |

यी फिक्स्चरहरूले Ed25519 प्रयोग गरी पेलोडका क्यानोनिकल JCS बाइटहरूमा सीधै हस्ताक्षर गर्छन्।
SHA-256 सामग्री डाइजेस्ट र रसिद-शृङ्खलाका लिङ्कहरूका लागि अझै प्रयोग हुन्छ, तर हस्ताक्षर गर्नुअघि अतिरिक्त
प्रि-ह्यासका रूपमा भने होइन।

## नमुनाहरूको प्रमाणीकरण

मा `18-signed-receipts.ipynb`, पहिले Setup र Sections 1 देखि 3 सम्म चलाउनुहोस्।
Section 3 ले `verify_chain`परिभाषित गर्छ; Sections 1 र 2 मात्र पर्याप्त छैनन्।
त्यसपछि, नोटबुकको कार्य निर्देशिका
मा सेट गरेर, नयाँ सेलमा निम्न ब्लक चलाउनुहोस् `18-securing-ai-agents/code_samples`। तलका फिक्स्चर पथहरू त्यस निर्देशिकासँग सापेक्ष छन्
।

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

### Jupyter बिना उदाहरण जाँच गर्दै

रिपोजिटरीको मूल निर्देशिकाबाट, पाठका निर्भरताहरू स्थापना गर्नुहोस् र चलाउनुहोस्:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

यी परीक्षणहरूले नोटबुकका Python उदाहरणहरू र माथिको README को ठ्याक्कै यही ब्लक
चलाउँछन्। तिनले छेडछाड गरिएका र पिन नगरिएका कुञ्जीहरूलाई
प्रमाणीकरणकर्ताहरूले अस्वीकार गर्छन् भन्ने कुरा पनि जाँच्छन्। निर्भरताहरू छुट्टै स्थापना गरिएकाले परीक्षणहरूले नोटबुकको `%pip` सेटअप सेल छोड्छन्।
तिनले नोटबुक वा फिक्स्चरहरू परिवर्तन गर्दैनन्।

## यी कसरी सिर्जना गरिएका थिए

यी फिक्स्चरहरूले नोटबुककै कोड मार्ग प्रयोग गर्छन्, जसमा एउटा निश्चित हस्ताक्षर कुञ्जी
र बाइट-पुनरुत्पादनयोग्यताका लागि निश्चित टाइमस्ट्याम्पहरू छन्। पुनः सिर्जना गर्न:

```bash
python3 generate_fixtures.py
```

(स्क्रिप्ट यसमा छ `generate_fixtures.py` यस निर्देशिकामा।)

`../test_signed_receipts.py` यसले यी सबै कुरा स्वतः जाँच्छ: यसले
नोटबुकको कोड चलाउँछ र यी चार फिक्स्चरहरू नोटबुकको
`verify_receipt` र `verify_chain`सँग प्रमाणीकरण गर्छ, साथै फिक्स्चरहरू पुनः सिर्जना गर्दा उस्तै बाइटहरू आउँछन् भन्ने पुष्टि गर्छ।
बाट `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## कच्चा JSON निरीक्षण गरेर विद्यार्थीहरूले के सिक्छन्

कच्चा रसिद ढाँचा पढ्दा नोटबुकका सेलहरूले सधैँ दिन नसक्ने सहज बुझाइ विकास हुन्छ।
JSON सरसर्ती हेर्ने विद्यार्थीहरूले प्रायः यी कुरा याद गर्छन्:

1. हस्ताक्षर अपारदर्शी base64url स्ट्रिङ हो, तर अन्य प्रत्येक फिल्ड सादा
   पढ्न मिल्ने JSON हो। हस्ताक्षरले सामग्री गुप्तिकरण गर्दैन; यसले त्यसको प्रामाणिकता प्रमाणित गर्छ।
2. त्यो `public_key` रसिदमा समावेश गरिएको हुन्छ, जसले फाइललाई
   स्वयंपूर्ण बनाउँछ, तर लेखापरीक्षकले प्रमाणीकरणका लागि प्रयोग गर्ने कुरा त्यो होइन। तुलना गर्नुहोस्
   `02_tampered_receipt.json` सँग `04_resigned_receipt.json`: दुवैलाई हस्ताक्षर गरेपछि परिवर्तन गरिएको थियो, तर दोस्रोमा आक्रमणकारीको
   आफ्नै कुञ्जीबाट पुनः हस्ताक्षर गरिएको थियो, त्यसैले यसमा रहेको कुञ्जीबाट यसको प्रमाणीकरण सफल हुन्छ। समावेश गरिएको कुञ्जीले
   फाइल आन्तरिक रूपमा सुसंगत छ भन्ने बताउँछ। बाहिरबाट प्राप्त गरिएको कुञ्जीले मात्र
   यो कसले जारी गरेको हो भन्ने बताउँछ।
   त्यो कुञ्जी अन्यत्रबाट प्राप्त हुनुपर्छ।
3. बाहिरको कुनै पनि फिल्डको एउटै अक्षर परिवर्तन गरेर `signature`, त्यसपछि
   यो फाइललाई `02_tampered_receipt.json`सँग फेरि तुलना गर्दा,
   बाइट-स्तरको कार्यविधि प्रस्ट हुन्छ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->