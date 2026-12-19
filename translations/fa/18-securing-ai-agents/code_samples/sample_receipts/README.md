# نمونه‌های رسید

چهار فایل رسید ازپیش‌تولیدشده برای بررسی، بدون اجرای نوت‌بوک.

| فایل | چیست |
|---|---|
| `01_valid_receipt.json` | یک رسید معتبرِ امضاشده برای یک `lookup_flights` فراخوانی ابزار است. تأیید، True را برمی‌گرداند. |
| `02_tampered_receipt.json` | همان رسید با یک فیلد که پس از امضا تغییر داده شده است. تأیید، False را برمی‌گرداند. |
| `03_chain_three_receipts.json` | زنجیره‌ای از سه رسید معتبر (جست‌وجو، نگه‌داشتن، رزرو) که با `previous_receipt_hash` پیوند دادن هرکدام به مورد قبلی ساخته شده است. |
| `04_resigned_receipt.json` | همان رسید که دست‌کاری شده و سپس دوباره به‌دست مهاجم امضا شده است و کلید عمومی خود مهاجم در آن جای گرفته. با کلید داخل آن تأیید می‌شود، اما با کلید صادرکننده تأیید نمی‌شود. |

این نمونه‌ها بایت‌های JCS کانونیِ محتوای بار را مستقیماً با Ed25519 امضا می‌کنند.
SHA-256 همچنان برای چکیده‌های محتوا و پیوندهای زنجیرهٔ رسید به کار می‌رود، نه به‌عنوان یک
پیش‌هش اضافی پیش از امضا.

## تأیید نمونه‌ها

در `18-signed-receipts.ipynb`، ابتدا Setup و بخش‌های ۱ تا ۳ را اجرا کنید.
بخش ۳، `verify_chain`را تعریف می‌کند؛ بخش‌های ۱ و ۲ به‌تنهایی کافی نیستند.
سپس بلوک زیر را در سلولی جدید اجرا کنید و دایرکتوری کاری نوت‌بوک را
روی `18-securing-ai-agents/code_samples`تنظیم کنید. مسیرهای فایل‌های نمونه در ادامه، نسبت به
آن دایرکتوری هستند.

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

### بررسی نمونه بدون Jupyter

از ریشهٔ مخزن، وابستگی‌های درس را نصب و اجرا کنید:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

این آزمون‌ها مثال‌های پایتون نوت‌بوک و بلوک دقیق README بالا را اجرا می‌کنند.
همچنین بررسی می‌کنند که تأییدکننده‌ها دست‌کاری و کلیدهای تثبیت‌نشده را رد کنند. آزمون‌ها از سلول
راه‌اندازی `%pip` نوت‌بوک صرف‌نظر می‌کنند، چون وابستگی‌ها
جداگانه نصب می‌شوند. آن‌ها نوت‌بوک یا فایل‌های نمونه را تغییر نمی‌دهند.

## نحوهٔ تولید این نمونه‌ها

این نمونه‌ها از همان مسیر کد نوت‌بوک استفاده می‌کنند و برای بازتولیدپذیری بایتی، یک کلید امضای ثابت
و مُهرهای زمانی ثابتی دارند. برای تولید دوباره:

```bash
python3 generate_fixtures.py
```

(اسکریپت در `generate_fixtures.py` این دایرکتوری قرار دارد.)

`../test_signed_receipts.py` همهٔ این موارد را خودکار بررسی می‌کند: کد
نوت‌بوک را اجرا می‌کند، این چهار نمونه را با
`verify_receipt` نوت‌بوک و `verify_chain`تأیید می‌کند و مطمئن می‌شود که تولید دوبارهٔ
نمونه‌ها بایت‌های یکسانی ایجاد می‌کند. از `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## دانشجویان با بررسی JSON خام چه می‌آموزند

خواندن قالب خام رسید، شهودی را شکل می‌دهد که سلول‌های نوت‌بوک
همیشه فراهم نمی‌کنند. دانشجویانی که نگاهی گذرا به JSON می‌اندازند، اغلب متوجه این موارد می‌شوند:

1. امضا رشته‌ای مات از نوع base64url است، اما همهٔ فیلدهای دیگر JSON ساده و
   خوانا هستند. امضا محتوا را رمزگذاری نمی‌کند؛ بلکه گواهی می‌دهد که محتوا امضا شده است.
2. فیلد `public_key` در رسید جای گرفته است؛ بنابراین فایل
   مستقل و کامل است، اما چیزی نیست که حسابرس برای تأیید به آن استناد کند. مقایسه کنید
   `02_tampered_receipt.json` با `04_resigned_receipt.json`: هر دو پس از امضا
   تغییر داده شدند، اما دومی با کلید خودِ مهاجم دوباره امضا شد، بنابراین با کلیدی که همراه خود دارد تأیید می‌شود.
   کلیدِ جای‌گرفته در رسید نشان می‌دهد که فایل از نظر درونی سازگار است.
   تنها کلیدی که از
   منبعی دیگر به دست آمده باشد، نشان می‌دهد چه کسی آن را صادر کرده است.
3. تغییر یک نویسه در هر فیلدی خارج از `signature`، و سپس
   مقایسهٔ دوبارهٔ این فایل با `02_tampered_receipt.json`، سازوکار در سطح
   بایت را ملموس می‌کند.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->