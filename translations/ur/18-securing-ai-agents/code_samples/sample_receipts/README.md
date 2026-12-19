# نمونہ رسیدوں کی فکسچرز

نوٹ بک چلائے بغیر معائنے کے لیے پہلے سے تیار کردہ چار رسیدی فائلیں۔

| فائل | یہ کیا ہے |
|---|---|
| `01_valid_receipt.json` | ایک درست دستخط شدہ رسید برائے `lookup_flights` ٹول کال۔ تصدیق True لوٹاتی ہے۔ |
| `02_tampered_receipt.json` | وہی رسید، جس کے ایک فیلڈ میں دستخط کے بعد ترمیم کی گئی۔ تصدیق False لوٹاتی ہے۔ |
| `03_chain_three_receipts.json` | تین درست رسیدوں کی زنجیر (search, hold, book) کے ساتھ `previous_receipt_hash` ہر رسید کو پچھلی رسید سے جوڑتے ہوئے۔ |
| `04_resigned_receipt.json` | وہی رسید، جس میں چھیڑ چھاڑ کے بعد حملہ آور کے اپنے عوامی کلید کو شامل کرکے دوبارہ دستخط کیے گئے ہیں۔ اس میں موجود کلید سے تصدیق کامیاب ہوتی ہے۔ جاری کنندہ کی کلید سے ناکام ہوتی ہے۔ |

یہ فکسچرز پے لوڈ کے معیاری JCS بائٹس پر براہِ راست Ed25519 سے دستخط کرتی ہیں۔
SHA-256 مواد کے ڈائجسٹ اور رسید کی زنجیر کے روابط کے لیے بدستور استعمال ہوتا ہے،
دستخط کرنے سے پہلے اضافی پری ہیش کے طور پر نہیں۔

## نمونوں کی تصدیق

میں `18-signed-receipts.ipynb`، پہلے Setup اور Sections 1 سے 3 تک چلائیں۔
Section 3 میں `verify_chain`کی تعریف ہے؛ صرف Sections 1 اور 2 کافی نہیں ہیں۔
پھر درج ذیل بلاک کو ایک نئے سیل میں چلائیں، اور نوٹ بک کی ورکنگ ڈائریکٹری
کو `18-securing-ai-agents/code_samples`پر سیٹ کریں۔ نیچے دیے گئے فکسچر کے راستے اس ڈائریکٹری کے لحاظ سے ہیں
۔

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

### Jupyter کے بغیر مثال کی جانچ

ریپوزٹری کی روٹ سے، سبق کے انحصارات انسٹال کریں اور یہ چلائیں:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

یہ ٹیسٹ نوٹ بک کی Python مثالیں اور اوپر دیا گیا بالکل وہی README بلاک چلاتے ہیں۔
یہ یہ بھی جانچتے ہیں کہ تصدیق کنندگان چھیڑ چھاڑ اور پن نہ کی گئی کلیدوں کو مسترد کرتے ہیں۔ ٹیسٹ نوٹ بک کے
سیٹ اپ سیل کو چھوڑ دیتے ہیں، کیونکہ انحصارات `%pip` الگ سے انسٹال کیے جاتے ہیں۔ یہ نوٹ بک یا فکسچرز میں کوئی تبدیلی نہیں کرتے۔
یہ نوٹ بک یا فکسچرز میں کوئی تبدیلی نہیں کرتے۔

## یہ کیسے تیار کیے گئے

فکسچرز میں وہی کوڈ پاتھ استعمال کیا گیا ہے جو نوٹ بک میں ہے، اور بائٹس کو دوبارہ یکساں طور پر تیار کرنے کے لیے ایک مقررہ دستخطی کلید
اور مقررہ ٹائم اسٹیمپس استعمال کیے گئے ہیں۔ دوبارہ تیار کرنے کے لیے:

```bash
python3 generate_fixtures.py
```

(اسکرپٹ اس ڈائریکٹری میں `generate_fixtures.py` پر ہے۔)

`../test_signed_receipts.py` یہ خودکار طور پر ان سب چیزوں کی جانچ کرتا ہے: یہ
نوٹ بک کا کوڈ چلاتا ہے، ان چار فکسچرز کی نوٹ بک کے
`verify_receipt` اور `verify_chain`سے تصدیق کرتا ہے، اور یہ یقینی بناتا ہے کہ فکسچرز دوبارہ تیار کرنے پر یکساں بائٹس حاصل ہوں۔
سے `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## خام JSON کا معائنہ کرنے سے طلبہ کیا سیکھتے ہیں

خام رسید کی شکل پڑھنے سے اس بات کی سمجھ پیدا ہوتی ہے جو نوٹ بک کے سیلز ہمیشہ فراہم نہیں کرتے۔
JSON پر سرسری نظر ڈالنے والے طلبہ اکثر یہ باتیں نوٹ کرتے ہیں:

1. دستخط ایک غیر شفاف base64url سٹرنگ ہے، لیکن باقی ہر فیلڈ سادہ
   قابلِ مطالعہ JSON ہے۔ دستخط مواد کو خفیہ نہیں کرتا؛ یہ اس کی توثیق کرتا ہے۔
2. یہ `public_key` رسید میں شامل ہوتی ہے، جس سے فائل خود
   کفیل ہوجاتی ہے، لیکن آڈیٹر اسی کے خلاف تصدیق نہیں کرتا۔ موازنہ کریں
   `02_tampered_receipt.json` کے ساتھ `04_resigned_receipt.json`؛ دونوں میں دستخط کے بعد ترمیم کی گئی تھی، لیکن دوسری پر حملہ آور کی اپنی کلید سے دوبارہ دستخط کیے گئے، اس لیے یہ اپنی ساتھ موجود کلید سے تصدیق ہو جاتی ہے۔
   دستخط کے بعد ترمیم کی گئی تھی، لیکن دوسری پر حملہ آور کی
   اپنی کلید سے دوبارہ دستخط کیے گئے، اس لیے یہ اپنی ساتھ موجود کلید سے تصدیق ہو جاتی ہے۔ سرایت شدہ کلید
   آپ کو بتاتی ہے کہ فائل اندرونی طور پر ہم آہنگ ہے۔ صرف کہیں
   اور سے حاصل کردہ کلید ہی یہ بتاتی ہے کہ اسے کس نے جاری کیا۔
3. کسی بھی فیلڈ کے ایک حرف میں ترمیم کرنا، سوائے `signature`کے، پھر
   اس فائل کا دوبارہ موازنہ کرنا `02_tampered_receipt.json`کے ساتھ،
   بائٹ سطح کے طریقۂ کار کو واضح کر دیتا ہے۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->