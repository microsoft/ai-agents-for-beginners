# नमुना पावती फिक्स्चर्स

नोटबुक न चालवता तपासण्यासाठी आधीच तयार केलेल्या चार पावती फाइल्स.

| फाइल | ती काय आहे |
|---|---|
| `01_valid_receipt.json` | वैध स्वाक्षरी केलेली पावती `lookup_flights` टूल कॉलसाठी. पडताळणीचा परिणाम True येतो. |
| `02_tampered_receipt.json` | स्वाक्षरी केल्यानंतर एका फील्डमध्ये बदल केलेली तीच पावती. पडताळणीचा परिणाम False येतो. |
| `03_chain_three_receipts.json` | तीन वैध पावत्यांची साखळी (search, hold, book) यांसह `previous_receipt_hash` प्रत्येक पावती मागील पावतीशी जोडलेली आहे. |
| `04_resigned_receipt.json` | तीच पावती छेडछाड करून, नंतर हल्लेखोराच्या स्वतःच्या सार्वजनिक कीने पुन्हा स्वाक्षरी केलेली आहे; हल्लेखोराची सार्वजनिक की पावतीत समाविष्ट आहे. पावतीतील की वापरून पडताळणी यशस्वी होते. जारीकर्त्याची की वापरून पडताळणी अयशस्वी होते. |

फिक्स्चर्स, पेलोडच्या कॅनॉनिकल JCS बाइट्सवर Ed25519 ने थेट स्वाक्षरी करतात.
SHA-256 सामग्रीच्या डायजेस्टसाठी आणि पावती-साखळीतील लिंक्ससाठी वापरात राहते; स्वाक्षरीपूर्वीचा अतिरिक्त प्री-हॅश म्हणून नव्हे,
तर स्वाक्षरी करण्यापूर्वी.

## नमुन्यांची पडताळणी

मध्ये `18-signed-receipts.ipynb`, प्रथम Setup आणि विभाग 1 ते 3 चालवा.
विभाग 3 मध्ये `verify_chain`परिभाषित केले आहे; फक्त विभाग 1 आणि 2 पुरेसे नाहीत.
त्यानंतर, नोटबुकची कार्यरत निर्देशिका
अशी `18-securing-ai-agents/code_samples`ठेवून, नवीन सेलमध्ये पुढील ब्लॉक चालवा. खालील फिक्स्चरचे पाथ सापेक्ष आहेत
त्या निर्देशिकेच्या संदर्भात.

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

### Jupyter शिवाय उदाहरण तपासणे

रिपॉझिटरीच्या मूळ निर्देशिकेतून, धड्याच्या अवलंबित्वांची स्थापना करा आणि हे चालवा:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

या चाचण्या नोटबुकमधील Python उदाहरणे आणि वरील README ब्लॉक तंतोतंत चालवतात.
तसेच, छेडछाड आणि की पिन न केलेली असणे यांना सत्यापनकर्ते नाकारतात हेही त्या तपासतात. चाचण्या नोटबुकमधील
सेटअप सेल वगळतात, कारण अवलंबित्वे `%pip` स्वतंत्रपणे स्थापित केली जातात.
त्या नोटबुक किंवा फिक्स्चर्समध्ये बदल करत नाहीत.

## हे कसे तयार केले

फिक्स्चर्स नोटबुकमधील तोच कोड-पथ वापरतात; बाइट्सची पुनरुत्पादकता सुनिश्चित करण्यासाठी एक निश्चित स्वाक्षरी की
आणि निश्चित टाइमस्टॅम्प वापरले आहेत. पुन्हा तयार करण्यासाठी:

```bash
python3 generate_fixtures.py
```

(स्क्रिप्ट येथे आहे `generate_fixtures.py` या निर्देशिकेत.)

`../test_signed_receipts.py` हे सर्व आपोआप तपासते: ते चालवते
नोटबुकचा कोड, नोटबुकमधील
`verify_receipt` आणि `verify_chain`यांचा वापर करून या चार फिक्स्चर्सची पडताळणी करते, तसेच पुन्हा तयार केल्यावर
फिक्स्चर्सचे बाइट्स तंतोतंत सारखेच येतात याची खात्री करते. येथून `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## कच्चा JSON तपासून विद्यार्थ्यांना काय शिकायला मिळते

कच्च्या पावतीचे स्वरूप वाचल्याने नोटबुकमधील सेल नेहमी देत नाहीत अशी समज विकसित होते.
JSON वरून नजर फिरवणाऱ्या विद्यार्थ्यांच्या अनेकदा या गोष्टी लक्षात येतात:

1. स्वाक्षरी ही अपारदर्शक base64url स्ट्रिंग असते, पण इतर प्रत्येक फील्ड साधा
   वाचता येण्याजोगा JSON असतो. स्वाक्षरी सामग्री एन्क्रिप्ट करत नाही; ती सामग्रीची सत्यता प्रमाणित करते.
2. पावतीत `public_key` समाविष्ट असते. त्यामुळे फाइल
   स्वयंपूर्ण होते, पण लेखापरीक्षक ज्या कीच्या आधारे पडताळणी करतो ती ही की नाही. याची तुलना करा
   `02_tampered_receipt.json` याच्याशी `04_resigned_receipt.json`: दोन्हीमध्ये
   स्वाक्षरीनंतर बदल केले गेले, पण दुसऱ्यावर हल्लेखोराच्या
   स्वतःच्या कीने पुन्हा स्वाक्षरी केली होती, त्यामुळे ती तिच्यात असलेल्या कीच्या आधारे पडताळणीस पात्र ठरते. समाविष्ट की
   फाइल अंतर्गतदृष्ट्या सुसंगत आहे हे सांगते. ती कोणी जारी केली हे मात्र
   इतरत्रून मिळालेली कीच सांगते.
3. कोणत्याही फील्डमधील एकच अक्षर बदलणे, `signature`नंतर
   या फाइलशी पुन्हा तुलना केल्याने, `02_tampered_receipt.json`ही
   बाइट-स्तरीय यंत्रणा ठोसपणे समजते.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->