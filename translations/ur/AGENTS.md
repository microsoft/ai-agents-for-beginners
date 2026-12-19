# AGENTS.md

## پروجیکٹ کا جائزہ

اس ریپوزٹری میں ”AI Agents for Beginners“ موجود ہے—ایک جامع تعلیمی کورس جو AI ایجنٹس بنانے کے لیے درکار ہر چیز سکھاتا ہے۔ یہ کورس 18 اسباق پر مشتمل ہے (جن کے نمبر 00-18 ہیں) اور ان میں بنیادی تصورات، ڈیزائن پیٹرنز، فریم ورکس، پروڈکشن میں تعیناتی، مقامی/ڈیوائس پر چلنے والے ایجنٹس، اور AI ایجنٹس کی سیکیورٹی شامل ہیں۔

**اہم ٹیکنالوجیز:**
- Python 3.12+
- تعاملی تعلیم کے لیے Jupyter Notebooks
- AI فریم ورکس: Microsoft Agent Framework (MAF)
- کلاؤڈ پلیٹ فارم: Microsoft Foundry اور Microsoft Foundry Agent Service

**آرکیٹیکچر:**
- سبق پر مبنی ساخت (00-18 ڈائریکٹریز)
- ہر سبق میں شامل ہیں: README دستاویزات، کوڈ کے نمونے (Jupyter نوٹ بکس)، اور تصاویر
- خودکار ترجمے کے نظام کے ذریعے کثیر لسانی معاونت
- اسباق میں Python نوٹ بکس، جن میں کلاؤڈ کی مثالوں کے لیے زیادہ تر Microsoft Agent Framework استعمال ہوتا ہے، جبکہ کچھ استثنا فراہم کنندہ کے لحاظ سے مخصوص اور مقامی رن ٹائمز کے ہیں

## سیٹ اپ کے کمانڈز

### ضروریات
- Python 3.12 یا اس سے اعلیٰ
- Azure سبسکرپشن (Microsoft Foundry کے لیے)
- Azure CLI انسٹال اور تصدیق شدہ ہو (`az login`)

### ابتدائی سیٹ اپ

1. **ریپوزٹری کلون یا فورک کریں:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Python ورچوئل انوائرنمنٹ بنائیں اور فعال کریں:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **انحصارات انسٹال کریں:**
   ```bash
   pip install -r requirements.txt
   ```

4. **ماحولیاتی متغیرات سیٹ اپ کریں:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### ضروری ماحولیاتی متغیرات

کے لیے **Microsoft Foundry** (درکار):
- `AZURE_AI_PROJECT_ENDPOINT` Microsoft Foundry پروجیکٹ کا اینڈ پوائنٹ
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` ماڈل کی تعیناتی کا نام (مثلاً، gpt-5-mini)

کے لیے **سبق 16 میں اختیاری سرچ انٹیگریشن**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` Foundry IQ (Azure AI Search) سروس اینڈ پوائنٹ
- `AZURE_SEARCH_API_KEY` موجودہ انڈیکس کی کوئری کلید۔ سبق 05 کی Python نوٹ بک اِن میموری ڈیٹا استعمال کرتی ہے۔

توثیق: چلائیں `az login` نوٹ بکس چلانے سے پہلے (استعمال کرتا ہے `AzureCliCredential`).

## ڈویلپمنٹ ورک فلو

### Jupyter نوٹ بکس چلانا

ہر سبق میں مختلف فریم ورکس کے لیے متعدد Jupyter نوٹ بکس شامل ہیں:

1. **Jupyter شروع کریں:**
   ```bash
   jupyter notebook
   ```

2. **سبق کی ڈائریکٹری پر جائیں** (مثلاً، `01-intro-to-ai-agents/code_samples/`)

3. **نوٹ بکس کھولیں اور چلائیں:**
   - `*-python-agent-framework.ipynb` Microsoft Agent Framework استعمال کرتے ہوئے (Python)
   - `*-dotnet-agent-framework.ipynb` Microsoft Agent Framework استعمال کرتے ہوئے (.NET)

### Microsoft Agent Framework کے ساتھ کام کرنا

**Microsoft Agent Framework + Microsoft Foundry:**
- Azure سبسکرپشن درکار ہے
- استعمال کرتا ہے `FoundryChatClient` پروجیکٹ کے Responses API کے لیے؛ `as_agent()` ایک اِن پروسیس ایجنٹ بناتا ہے، پورٹل ریسورس نہیں۔
- بلٹ اِن آبزرویبلٹی کے ساتھ پروڈکشن کے لیے تیار
- فائل پیٹرن: `*-python-agent-framework.ipynb`

## ٹیسٹنگ کی ہدایات

یہ ایک تعلیمی ریپوزٹری ہے جس میں خودکار ٹیسٹوں والے پروڈکشن کوڈ کے بجائے مثالوں کا کوڈ ہے۔ اپنے سیٹ اپ اور تبدیلیوں کی تصدیق کے لیے:

### دستی ٹیسٹنگ

1. **Python انوائرنمنٹ ٹیسٹ کریں:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **نوٹ بک کے چلنے کی جانچ کریں:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **ماحولیاتی متغیرات کی تصدیق کریں:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### انفرادی نوٹ بکس چلانا

Jupyter میں نوٹ بکس کھولیں اور سیلز کو ترتیب وار چلائیں۔ ہر نوٹ بک خود کفیل ہے اور اس میں شامل ہیں:
- امپورٹ اسٹیٹمنٹس
- کنفیگریشن لوڈ کرنا
- مثالی ایجنٹ امپلیمینٹیشنز
- مارک ڈاؤن سیلز میں متوقع نتائج

### تعینات ایجنٹس کا اسموک ٹیسٹ

ان اسباق کے لیے جن میں ایجنٹ کو Microsoft Foundry کے ہوسٹ کردہ ایجنٹ کے طور پر تعینات کیا جاتا ہے (01, 04, 05, 16), ریپوزٹری میں اسموک ٹیسٹ کیٹلاگز موجود ہیں `tests/` جنہیں چلایا جاتا ہے `.github/workflows/smoke-test.yml` ورک فلو کے ذریعے [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) ایکشن۔ یہ تعیناتی کے بعد ایک ہلکی پھلکی جانچ ہے (کیا ایجنٹ قابلِ رسائی ہے اور بنیادی پرامپٹ توقعات پر پورا اترتا ہے؟), جو اسباق 10 اور 16 کی ایویلیوایشن پائپ لائن کی تکمیل کرتی ہے۔ ملاحظہ کریں [ٹیسٹس/README.md](./tests/README.md) کیٹلاگ، سبق اور ایجنٹ کے باہمی تعلق کی وضاحت کے لیے۔ سبق 17، Foundry Local کے ساتھ مقامی طور پر چلتا ہے اور اس کا کوئی ہوسٹ کردہ اینڈ پوائنٹ نہیں، اس لیے اس کی توثیق براہِ راست نوٹ بک چلا کر کی جاتی ہے۔

## کوڈ اسٹائل

### Python کے کنونشنز

- **Python ورژن**: 3.12+
- **کوڈ اسٹائل**: Python کے معیاری PEP 8 کنونشنز پر عمل کریں
- **نوٹ بکس**: تصورات کی وضاحت کے لیے واضح مارک ڈاؤن سیلز استعمال کریں
- **امپورٹس**: اسٹینڈرڈ لائبریری، تھرڈ پارٹی اور مقامی امپورٹس کو گروپ کریں

### Jupyter نوٹ بک کے کنونشنز

- کوڈ سیلز سے پہلے وضاحتی مارک ڈاؤن سیلز شامل کریں
- حوالے کے لیے نوٹ بکس میں آؤٹ پٹ کی مثالیں شامل کریں
- ایسے واضح متغیر نام استعمال کریں جو سبق کے تصورات سے مطابقت رکھتے ہوں
- نوٹ بک چلانے کی ترتیب سیدھی رکھیں (سیل 1 → 2 → 3...)

### فائلوں کی تنظیم

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## بلڈ اور تعیناتی

### دستاویزات بنانا

یہ ریپوزٹری دستاویزات کے لیے Markdown استعمال کرتی ہے:
- ہر سبق کے فولڈر میں README.md فائلیں
- ریپوزٹری کی روٹ میں مرکزی README.md
- GitHub Actions کے ذریعے خودکار ترجمے کا نظام

### CI/CD پائپ لائن

یہاں موجود ہے `.github/workflows/`:

1. **co-op-translator.yml** 50 سے زیادہ زبانوں میں خودکار ترجمہ
2. **welcome-issue.yml** نئے ایشو بنانے والوں کا خیرمقدم کرتا ہے
3. **welcome-pr.yml** نئی پل ریکویسٹ دینے والے معاونین کا خیرمقدم کرتا ہے

### تعیناتی

یہ ایک تعلیمی ریپوزٹری ہے—تعیناتی کا کوئی عمل نہیں۔ صارفین:
1. ریپوزٹری فورک یا کلون کریں
2. نوٹ بکس مقامی طور پر یا GitHub Codespaces میں چلائیں
3. مثالوں میں ترمیم اور تجربات کرکے سیکھیں

## پل ریکویسٹ کے رہنما اصول

### جمع کرانے سے پہلے

1. **اپنی تبدیلیوں کی جانچ کریں:**
   - متاثرہ نوٹ بکس مکمل طور پر چلائیں
   - تصدیق کریں کہ تمام سیلز بغیر کسی خرابی کے چلتے ہیں
   - یقینی بنائیں کہ آؤٹ پٹس مناسب ہیں

2. **دستاویزات کی تازہ کاریاں:**
   - نئے تصورات شامل کرنے پر README.md اپ ڈیٹ کریں
   - پیچیدہ کوڈ کے لیے نوٹ بکس میں تبصرے شامل کریں
   - یقینی بنائیں کہ مارک ڈاؤن سیلز مقصد کی وضاحت کرتے ہیں

3. **فائلوں میں تبدیلیاں:**
   - کمیٹ کرنے سے گریز کریں `.env` فائلیں (استعمال کریں `.env.example`)
   - کمیٹ نہ کریں `venv/` یا `__pycache__/` ڈائریکٹریز
   - تصورات سمجھانے میں مدد دینے پر نوٹ بک کے آؤٹ پٹس برقرار رکھیں
   - عارضی فائلیں اور بیک اپ نوٹ بکس ہٹا دیں (`*-backup.ipynb`)

### PR کے عنوان کا فارمیٹ

وضاحتی عنوانات استعمال کریں:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### ضروری جانچیں

- نوٹ بکس بغیر خرابی کے چلنی چاہئیں
- README فائلیں واضح اور درست ہونی چاہئیں
- ریپوزٹری میں موجودہ کوڈ پیٹرنز پر عمل کریں
- دیگر اسباق کے ساتھ یکسانیت برقرار رکھیں

## اضافی نوٹس

### عام مسائل

1. **Python ورژن کا عدم مطابقت:**
   - یقینی بنائیں کہ Python 3.12+ استعمال ہو رہا ہے
   - کچھ پیکیجز پرانے ورژنز کے ساتھ کام نہیں کر سکتے
   - استعمال کریں `python3 -m venv` Python ورژن واضح طور پر متعین کرنے کے لیے

2. **ماحولیاتی متغیرات:**
   - ہمیشہ بنائیں `.env` سے `.env.example`
   - کمیٹ نہ کریں `.env` فائل (یہ یہاں موجود ہے `.gitignore`)
   - سائن اِن کریں `az login` کی لیس Entra ID توثیق کے لیے

3. **پیکیج کے تنازعات:**
   - نیا ورچوئل انوائرنمنٹ استعمال کریں
   - یہاں سے انسٹال کریں `requirements.txt` انفرادی پیکیجز کے بجائے
   - کچھ نوٹ بکس کے لیے ان کے مارک ڈاؤن سیلز میں درج اضافی پیکیجز درکار ہو سکتے ہیں

4. **Azure سروسز:**
   - Azure AI سروسز کے لیے فعال سبسکرپشن درکار ہے
   - کچھ خصوصیات مخصوص خطوں تک محدود ہیں
   - یقینی بنائیں کہ آپ کی Azure OpenAI ماڈل تعیناتی Responses API کو سپورٹ کرتی ہے

### سیکھنے کا راستہ

اسباق کی تجویز کردہ ترتیب:
1. **00-course-setup** ماحولیاتی سیٹ اپ کے لیے یہاں سے شروع کریں
2. **01-intro-to-ai-agents** AI ایجنٹس کے بنیادی تصورات سمجھیں
3. **02-explore-agentic-frameworks** مختلف فریم ورکس کے بارے میں سیکھیں
4. **03-agentic-design-patterns** بنیادی ڈیزائن پیٹرنز
5. نمبر وار اسباق کو ترتیب سے جاری رکھیں

### فریم ورک کا انتخاب

اپنے مقاصد کے مطابق فریم ورک اور رن ٹائم منتخب کریں:
- **زیادہ تر کلاؤڈ Python مثالیں**: Microsoft Agent Framework (MAF) کے ساتھ `FoundryChatClient`; `as_agent()` اِن پروسیس ایجنٹ بناتا ہے۔
- **استثنا**: کچھ نمونے Azure OpenAI کو براہِ راست کال کرتے ہیں، اور سبق 17 میں Foundry Local استعمال ہوتا ہے۔ ضروریات کے لیے سبق کا README دیکھیں۔
- **سرور سائیڈ پرامپٹ ایجنٹس** کے لیے واضح طور پر ایجنٹ ورژن بنانے کی کال درکار ہے۔ فریم ورک کوڈ کی ہوسٹنگ ایک الگ تعیناتی مرحلہ ہے؛ اسباق 02 اور 16 دیکھیں۔

### مدد حاصل کریں

- شامل ہوں [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- مخصوص رہنمائی کے لیے سبق کی README فائلیں دیکھیں
- مرکزی [README.md](./README.md) کورس کے جائزے کے لیے
- دیکھیں [کورس سیٹ اپ](./00-course-setup/README.md) تفصیلی سیٹ اپ ہدایات کے لیے

### معاونت

یہ ایک کھلا تعلیمی منصوبہ ہے۔ آپ کی معاونت کا خیرمقدم ہے:
- کوڈ کی مثالیں بہتر بنائیں
- ٹائپوز یا غلطیاں درست کریں
- وضاحتی تبصرے شامل کریں
- سبق کے نئے موضوعات تجویز کریں
- مزید زبانوں میں ترجمہ کریں

دیکھیں [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) موجودہ ضروریات کے لیے۔

## پروجیکٹ کے لیے مخصوص سیاق و سباق

### کثیر لسانی معاونت

یہ ریپوزٹری خودکار ترجمے کا نظام استعمال کرتی ہے:
- 50 سے زیادہ زبانوں کی معاونت
- ترجمے ان میں موجود ہیں `/translations/<lang-code>/` ڈائریکٹریز
- GitHub Actions ورک فلو ترجمے کی تازہ کاریوں کو سنبھالتا ہے
- ماخذ فائلیں ریپوزٹری کی روٹ میں انگریزی میں موجود ہیں

### سبق کی ساخت

ہر سبق ایک یکساں ترتیب پر مشتمل ہے:
1. لنک کے ساتھ ویڈیو تھمب نیل
2. تحریری سبق کا مواد (README.md)
3. متعدد فریم ورکس میں کوڈ کی مثالیں
4. سیکھنے کے مقاصد اور ضروریات
5. مزید سیکھنے کے وسائل کے لنکس

### کوڈ کے نمونوں کے نام

فارمیٹ: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` سبق 1، MAF Python
- `14-sequential.ipynb` سبق 14، MAF کے جدید پیٹرنز
- `16-python-agent-framework.ipynb` سبق 16، پروڈکشن کسٹمر سپورٹ ایجنٹ
- `17-local-agent-foundry-local.ipynb` سبق 17، Foundry Local + Qwen کے ساتھ مقامی ایجنٹ

### خصوصی ڈائریکٹریز

- `translated_images/` ترجموں کے لیے مقامی زبان میں تصاویر
- `images/` انگریزی مواد کے لیے اصل تصاویر
- `.devcontainer/` VS Code ڈویلپمنٹ کنٹینر کی کنفیگریشن
- `.github/` GitHub Actions ورک فلو اور ٹیمپلیٹس

### انحصارات

اہم پیکیجز `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` Microsoft Agent Framework اور کورس انٹیگریشنز
- `azure-ai-projects` Microsoft Foundry پروجیکٹس اور ایجنٹ ورژنز
- `azure-identity` Azure توثیق (AzureCliCredential)
- `azure-search-documents` Azure AI Search انٹیگریشن
- `mcp[cli]` Model Context Protocol کی معاونت

اختیاری ریموٹ A2A کلائنٹس استعمال کرتے ہیں `agent-framework-a2a` اور `a2a-sdk`، جنہیں الگ سے پن کیا گیا ہے `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->