---
name: testing-course-samples
---
# کورس کے نمونوں کی جانچ

تصدیق کریں کہ سبق کی نوٹ بکس اور کوڈ کے نمونے ایک فعال
Microsoft Foundry / اور Azure OpenAI سیٹ اپ کے خلاف چلتے ہیں۔ ریپو میں یہ رنر موجود ہے:
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) جو
ہر Python نوٹ بک کو پس منظر میں چلاتا ہے اور PASS/FAIL میٹرکس پرنٹ کرتا ہے۔

## کب استعمال کریں
- "میری Azure سبسکرپشن کے خلاف تمام نوٹ بکس / اور نمونوں کی توثیق کریں۔"
- "پیکیجز اپ گریڈ کرنے یا ماڈلز تبدیل کرنے کے بعد کورس کا اسموک ٹیسٹ کریں۔"
- "کون سے اسباق لائیو طور پر کامیاب ہوتے ہیں / یا ناکام؟"

اسے **نہ** AI Smoke Test GitHub Action کے لیے استعمال کریں (جو توثیق کرتا ہے *تعینات کردہ*
ہوسٹ کردہ ایجنٹس — دیکھیں [`tests/README.md`](../../../tests/README.md))۔ یہ اسکل
نوٹ بکس مقامی طور پر چلاتی ہے۔

## پیشگی تقاضے (پہلے جانچیں)
Python شروع کرنے یا انحصار انسٹال کرنے سے پہلے، رنر اور ہر اس نوٹ بک کے
مواد کا جائزہ لیں جسے آپ چلانے کا ارادہ رکھتے ہیں۔ پیش منظر دیکھنے کے لیے استعمال کریں `-List` انتخاب کا
Python شروع کیے بغیر۔ غیر جائزہ شدہ PR برانچز یا چھیڑی گئی کلونز کو
اسناد رکھنے والے ماحول میں نہ چلائیں۔

1. **Python 3.12+** کورس کے انحصارات کے ساتھ: `python -m pip install -r requirements.txt`
   نیز ایگزیکیوٹر: `python -m pip install nbconvert ipykernel`.
2. **`.env` ریپو کی جڑ میں** (سے نقل کریں [`.env.example`](../../../../../.env.example)) کم از کم یہ شامل ہوں:
   - `AZURE_AI_PROJECT_ENDPOINT` — Foundry پروجیکٹ اینڈپوائنٹ
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — غیر فرسودہ ڈیپلائمنٹ (مثلاً `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) اور `AZURE_OPENAI_DEPLOYMENT`
     ان اسباق کے لیے جو براہِ راست Azure OpenAI کو کال کرتے ہیں (سبق 06، 02-azure-openai، 14 handoff/human-loop).
3. **`az login`** مکمل — نمونے بغیر کلید کے، اسناد کے ذریعے تصدیق کرتے ہیں `AzureCliCredential` (Entra ID).
4. تصدیق کریں کہ ماڈل ڈیپلائمنٹ موجود ہے:
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## توثیق چلانا
```powershell
# Preview all Python notebooks without Python, credentials, or execution
pwsh scripts\validate-notebooks.ps1 -List

# Preview a single lesson, then review the listed notebooks
pwsh scripts\validate-notebooks.ps1 -Filter '08-*' -List

# Execute only after reviewing and trusting the runner and selected notebooks
pwsh scripts\validate-notebooks.ps1 -Filter '08-*' -Timeout 600 -TrustSelectedNotebooks

# Deliberately execute all discovered notebooks, only after reviewing all of them
pwsh scripts\validate-notebooks.ps1 -All -TrustSelectedNotebooks

# Explicit interpreter with a reviewed selection
pwsh scripts\validate-notebooks.ps1 -Python "C:\path\to\python.exe" -Filter '08-*' -TrustSelectedNotebooks
```
عملدرآمد محفوظ انداز میں ناکام ہو جاتا ہے، اگر `-TrustSelectedNotebooks` اور انتخاب
(`-Filter`, `-Only`، یا `-All`). `-All` انتخابی فلٹرز کے ساتھ یکجا نہیں کیے جا سکتے۔
فلٹرز سہولت کے لیے انتخاب کار ہیں، سکیورٹی کی حدیں نہیں؛ وسیع وائلڈ کارڈز
نئی شامل کردہ نوٹ بکس کو بھی شامل کر سکتے ہیں۔ صرف فائل ناموں نہیں، منتخب مواد کا جائزہ لیں۔

اعتماد کا اقرار **سینڈ باکس نہیں ہے**, دستخط کی جانچ، یا اس بات کی ضمانت نہیں کہ
نوٹ بک محفوظ ہے۔ نوٹ بک کا کوڈ آپ کے صارف کے اختیارات کے تحت چلتا ہے اور قابلِ مطالعہ
فائلوں تک رسائی حاصل کر سکتا ہے (بشمول `.env`)، وراثت میں ملنے والے ماحول کے متغیرات، نیٹ ورک
وسائل، اور دستیاب Azure اسناد۔ ٹریک شدہ نوٹ بک یا صاف Git ٹری
اعتماد ثابت نہیں کرتا۔ بدنیتی سے تبدیل کیا گیا رنر اپنا حفاظتی دروازہ ہٹا سکتا ہے۔
قابلِ اعتماد رنر استعمال کریں اور الگ سے نافذ کردہ تنہائی اختیار کریں، جس میں اسناد یا
حساس ماؤنٹس موجود نہ ہوں، اگر آپ کو واقعی غیر قابلِ اعتماد کوڈ کا معائنہ یا عملدرآمد کرنا ہو۔

اسکرپٹ چلائی گئی کاپیاں، ہر نوٹ بک کے لاگز، اور `results.json` کو لکھتا ہے
`$env:TEMP\aiab-nbval` اور ناکامیوں کی تعداد کے ساتھ خارج ہوتا ہے۔

عارضی ناکامیاں (مشترکہ سبسکرپشن پر HTTP 429 کی شرح کی حدیں، کبھی کبھار
`AzureCliCredential` ٹوکن کی خرابی، یا ٹائم آؤٹ) خودکار طور پر دوبارہ کوشش کیے جاتے ہیں
(`-Retries`، طے شدہ تعداد 2، اور `-RetryDelaySeconds` بیک آف، طے شدہ 20)۔ اگر کوئی
ماڈل ڈیپلائمنٹ باقاعدگی سے 429 دے رہی ہو، تو سبسکرپشن کا GlobalStandard
TPM کوٹہ (`az cognitiveservices usage list -l <region>`) — ایک واحد
ڈیپلائمنٹ کی گنجائش بڑھانے سے مدد نہیں ملتی، جب *سبسکرپشن* کا کوٹہ ختم ہو چکا ہو۔

## نتائج کی تشریح
- `PASS` — نوٹ بک آخر تک چلی اور کسی سیل میں خرابی نہیں آئی۔
- `FAIL` — پہلی `*Error` / `*Exception` سطر دکھائی گئی ہے؛ مکمل ٹریس بیک کے لیے آؤٹ پٹ ڈائریکٹری میں متعلقہ
  `log_*.txt` کھولیں۔
- کسی ایک نوٹ بک کی ناکامی محدود ہوتی ہے `-Timeout` (فی سیل)، اس لیے اٹکا ہوا
  انسانی مداخلت والا سیل `StdinNotImplementedError` لٹکنے کے بجائے خرابی دکھاتا ہے۔

## ایسے اسباق جنہیں اضافی وسائل درکار ہوں (ان کے بغیر ناکام ہونے کی توقع ہے)
| سبق | اضافی تقاضا |
|--------|-------------------|
| 05 Agentic RAG | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`، کلید) — اس میں میموری کے اندر متبادل راستہ موجود ہے |
| 11 MCP / GitHub | GitHub MCP سرور + PAT |
| 13 میموری (cognee) | `cognee` ماڈل فراہم کنندہ کے ساتھ تشکیل شدہ |
| 15 browser-use | Playwright براؤزرز انسٹال ہیں (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 مقامی ایجنٹ | Foundry Local رن ٹائم + ڈاؤن لوڈ کردہ Qwen ماڈل (آلے پر، کلاؤڈ کے بغیر) |
| `*-dotnet-*` نوٹ بکس | .NET Interactive کرنل (بطورِ طے شدہ خارج؛ استعمال کریں `-IncludeDotnet`) |

## رپورٹ پیش کرنا
اسباق کے لحاظ سے گروپ کردہ PASS/FAIL جدول کی صورت میں خلاصہ کریں۔ حقیقی رجعتوں کو الگ کریں
(کوڈ/درست کرنے والے کنفیگ بگز) ماحولیاتی کمیوں سے (غائب Search/Foundry Local/PAT),
اور ہر حقیقی ناکامی کے لیے ناکام ہونے والے `log_*.txt` کا حوالہ دیں۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->