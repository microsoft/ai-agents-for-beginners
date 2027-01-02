# نماذج إيصالات

أربعة ملفات إيصالات مُنشأة مسبقًا لفحصها دون تشغيل الدفتر.

| الملف | ماهيته |
|---|---|
| `01_valid_receipt.json` | إيصال صالح موقّع لاستدعاء `lookup_flights` أداة. يعيد التحقق True. |
| `02_tampered_receipt.json` | الإيصال نفسه مع تعديل أحد الحقول بعد التوقيع. يعيد التحقق False. |
| `03_chain_three_receipts.json` | سلسلة من ثلاثة إيصالات صالحة (search, hold, book) مع `previous_receipt_hash` لربط كل منها بالسابق. |
| `04_resigned_receipt.json` | الإيصال نفسه بعد العبث به ثم إعادة توقيعه من مهاجم، مع تضمين المفتاح العام الخاص بالمهاجم. يجتاز التحقق باستخدام المفتاح المضمّن فيه. ويفشل باستخدام مفتاح الجهة المُصدِرة. |

توقّع ملفات العيّنات بايتات JCS الأساسية للحمولة مباشرةً باستخدام Ed25519.
يظل SHA-256 مستخدمًا لتجزئات المحتوى وروابط سلسلة الإيصالات، وليس بوصفه
تجزئة مسبقة إضافية قبل التوقيع.

## التحقق من العيّنات

في `18-signed-receipts.ipynb`، شغّل الإعداد والأقسام من 1 إلى 3 أولًا.
يعرّف القسم 3 `verify_chain`؛ لا تكفي الأقسام 1 و2 وحدها.
ثم شغّل الكتلة التالية في خلية جديدة، مع ضبط دليل العمل في الدفتر
على `18-securing-ai-agents/code_samples`. تقع مسارات ملفات العيّنات أدناه نسبةً
إلى ذلك الدليل.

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

### فحص المثال دون Jupyter

من جذر المستودع، ثبّت اعتماديات الدرس وشغّل:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

تُشغّل هذه الاختبارات أمثلة Python الموجودة في الدفتر وكتلة README أعلاه نفسها.
كما تتحقق من أن أدوات التحقق ترفض العبث بالمحتوى والمفاتيح غير المثبّتة. وتتجاوز الاختبارات
خلية الإعداد في الدفتر، لأن الاعتماديات `%pip` تُثبّت على نحو منفصل. ولا تغيّر الاختبارات الدفتر أو ملفات العيّنات.
تُثبّت على نحو منفصل. ولا تغيّر الاختبارات الدفتر أو ملفات العيّنات.

## كيفية إنشاء هذه الملفات

تستخدم ملفات العيّنات مسار الشيفرة نفسه المستخدم في الدفتر، مع مفتاح توقيع ثابت واحد
وطوابع زمنية ثابتة لضمان تطابق البايتات عند إعادة الإنتاج. لإعادة الإنشاء:

```bash
python3 generate_fixtures.py
```

(البرنامج النصي موجود في `generate_fixtures.py` في هذا الدليل.)

`../test_signed_receipts.py` يتحقق تلقائيًا من كل ذلك: إذ يشغّل شيفرة
الدفتر، ويتحقق من ملفات العيّنات الأربعة هذه باستخدام
`verify_receipt` و `verify_chain`، ويتأكد من أن إعادة إنشاء
ملفات العيّنات تنتج بايتات مطابقة. من `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## ما يتعلمه الطلاب من فحص JSON الخام

تساعد قراءة تنسيق الإيصال الخام على تكوين فهم حدسي لا توفّره خلايا الدفتر
دائمًا. وغالبًا ما يلاحظ الطلاب الذين يتصفحون JSON بسرعة ما يلي:

1. التوقيع سلسلة مبهمة بترميز base64url، لكن كل الحقول الأخرى عبارة عن JSON
   مقروء عادي. لا يشفر التوقيع المحتوى، بل يشهد بصحته.
2. يُضمَّن `public_key` في الإيصال، ما يجعل الملف مكتفيًا ذاتيًا، لكنه ليس ما يتحقق المدقق من صحته بالاستناد إليه. قارن
   بهذا الملف
   `02_tampered_receipt.json` : فقد عُدّل كلاهما `04_resigned_receipt.json`بعد التوقيع، لكن الثاني أُعيد توقيعه باستخدام مفتاح المهاجم
   الخاص، ولذلك يجتاز التحقق باستخدام المفتاح الذي يحمله. يخبرك المفتاح المضمّن
   أن الملف متسق داخليًا. أما المفتاح الذي تحصل عليه
   من مصدر آخر فهو وحده ما يخبرك بهوية الجهة التي أصدرته.
   من مصدر آخر فهو وحده ما يخبرك بهوية الجهة التي أصدرته.
3. إن تعديل حرف واحد في أي حقل خارج `signature`، ثم
   إعادة مقارنة هذا الملف مع `02_tampered_receipt.json`، يجعل
   الآلية على مستوى البايت ملموسة.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->