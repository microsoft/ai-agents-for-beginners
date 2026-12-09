# AGENTS.md

## منصوبے کا جائزہ

اس ریپوزٹری میں "AI Agents for Beginners" موجود ہے، ایک جامع تعلیمی کورس جو AI ایجنٹس بنانے کے لیے درکار تمام امور سکھاتا ہے۔ کورس 18 اسباق پر مشتمل ہے (نمبر 00 تا 18) جن میں بنیادی تصورات، ڈیزائن پیٹرنز، فریم ورکس، پروڈکشن میں تعیناتی، مقامی/ڈیوائس پر چلنے والے ایجنٹس اور AI ایجنٹس کی سیکیورٹی شامل ہیں۔

**اہم ٹیکنالوجیز:**
- Python 3.12+
- تعامل پر مبنی سیکھنے کے لیے Jupyter Notebooks
- AI فریم ورکس: Microsoft Agent Framework (MAF)
- کلاؤڈ پلیٹ فارم: Microsoft Foundry اور Microsoft Foundry Agent Service

**آرکیٹیکچر:**
- اسباق پر مبنی ساخت (00 تا 18 ڈائریکٹریز)
- ہر سبق میں شامل ہیں: README دستاویزات، کوڈ کی مثالیں (Jupyter notebooks)، اور تصاویر
- خودکار ترجمہ نظام کے ذریعے متعدد زبانوں کی معاونت
- اسباق میں Python نوٹ بکس، جن میں کلاؤڈ مثالوں کے لیے بنیادی طور پر Microsoft Agent Framework استعمال ہوتا ہے، جبکہ بعض مثالیں مخصوص فراہم کنندگان اور مقامی رن ٹائم استعمال کرتی ہیں

## سیٹ اپ کے کمانڈز

### پیشگی تقاضے
- Python 3.12 یا اس سے نیا ورژن
- Azure سبسکرپشن (Microsoft Foundry کے لیے)
- Azure CLI انسٹال اور اس کی تصدیق شدہ ہو (`az login`)

### ابتدائی سیٹ اپ

1. **ریپوزٹری کلون یا فورک کریں:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Python ورچوئل ماحول بنائیں اور فعال کریں:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **انحصاری پیکیجز انسٹال کریں:**
   ```bash
   pip install -r requirements.txt
   ```

4. **ماحولیاتی متغیرات ترتیب دیں:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### درکار ماحولیاتی متغیرات

کے لیے **Microsoft Foundry** (لازمی):
- `AZURE_AI_PROJECT_ENDPOINT` - Microsoft Foundry پروجیکٹ کا اینڈ پوائنٹ
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - ماڈل کی تعیناتی کا نام (مثلاً، gpt-5-mini)

کے لیے **سبق 16 میں اختیاری سرچ انٹیگریشن**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) سروس کا اینڈ پوائنٹ
- `AZURE_SEARCH_API_KEY` - موجودہ انڈیکس کے لیے کوئری کلید۔ سبق 05 کی Python نوٹ بک میموری میں موجود ڈیٹا استعمال کرتی ہے۔

تصدیق: چلائیں `az login` نوٹ بکس چلانے سے پہلے (استعمال کرتا ہے `AzureCliCredential`).

## ترقیاتی ورک فلو

### Jupyter نوٹ بکس چلانا

ہر سبق میں مختلف فریم ورکس کے لیے متعدد Jupyter نوٹ بکس شامل ہیں:

1. **Jupyter شروع کریں:**
   ```bash
   jupyter notebook
   ```

2. **سبق کی ڈائریکٹری میں جائیں** (مثلاً، `01-intro-to-ai-agents/code_samples/`)

3. **نوٹ بکس کھولیں اور چلائیں:**
   - `*-python-agent-framework.ipynb` - Microsoft Agent Framework استعمال کرتے ہوئے (Python)
   - `*-dotnet-agent-framework.ipynb` - Microsoft Agent Framework استعمال کرتے ہوئے (.NET)

### Microsoft Agent Framework کے ساتھ کام کرنا

**Microsoft Agent Framework اور Microsoft Foundry:**
- Azure سبسکرپشن درکار ہے
- استعمال کرتا ہے `FoundryChatClient` پروجیکٹ کی Responses API کے لیے؛ `as_agent()` ایک ہی پروسیس میں چلنے والا ایجنٹ بناتا ہے، پورٹل ریسورس نہیں۔
- پروڈکشن کے لیے تیار، بلٹ اِن مشاہدہ پذیری کے ساتھ
- فائل کا پیٹرن: `*-python-agent-framework.ipynb`

## جانچ کی ہدایات

یہ ایک تعلیمی ریپوزٹری ہے جس میں خودکار ٹیسٹوں والے پروڈکشن کوڈ کے بجائے مثالی کوڈ موجود ہے۔ اپنا سیٹ اپ اور تبدیلیاں جانچنے کے لیے:

### دستی جانچ

1. **Python ماحول کی جانچ کریں:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **نوٹ بک کے اجرا کی جانچ کریں:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **ماحولیاتی متغیرات کی تصدیق کریں:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### انفرادی نوٹ بکس چلانا

Jupyter میں نوٹ بکس کھولیں اور سیلز ترتیب وار چلائیں۔ ہر نوٹ بک خود مکمل ہے اور اس میں شامل ہیں:
- امپورٹ اسٹیٹمنٹس
- کنفیگریشن لوڈ کرنا
- ایجنٹس کی مثالی عمل درآمدات
- Markdown سیلز میں متوقع نتائج

### تعینات ایجنٹس کی ابتدائی جانچ

ان اسباق کے لیے جن میں ایجنٹ Microsoft Foundry کے ہوسٹ کردہ ایجنٹ کے طور پر تعینات ہے (01, 04, 05, 16)، ریپوزٹری میں ابتدائی جانچ کے کیٹلاگ موجود ہیں، مقام: `tests/` جنہیں چلایا جاتا ہے بذریعہ `.github/workflows/smoke-test.yml` ورک فلو، استعمال کرتے ہوئے [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) ایکشن۔ یہ تعیناتی کے بعد ایک مختصر جانچ ہے (کیا ایجنٹ قابلِ رسائی ہے اور پرامپٹ کی بنیادی توقعات پوری کر رہا ہے؟)، جو اسباق 10 اور 16 کی تشخیصی پائپ لائن کی تکمیل کرتی ہے۔ دیکھیں [tests/README.md](./tests/README.md) تاکہ کیٹلاگ، سبق اور ایجنٹ کے باہمی تعلق کو سمجھا جا سکے۔ سبق 17، Foundry Local کے ساتھ مقامی طور پر چلتا ہے اور اس کا کوئی ہوسٹ کردہ اینڈ پوائنٹ نہیں، اس لیے اس کی توثیق نوٹ بک براہ راست چلا کر کی جاتی ہے۔

## کوڈ کا انداز

### Python کے اصول

- **Python ورژن**: 3.12+
- **کوڈ کا انداز**: معیاری Python PEP 8 اصولوں کی پابندی کریں
- **نوٹ بکس**: تصورات سمجھانے کے لیے واضح Markdown سیلز استعمال کریں
- **امپورٹس**: معیاری لائبریری، تھرڈ پارٹی اور مقامی امپورٹس کو الگ گروپس میں رکھیں

### Jupyter نوٹ بک کے اصول

- کوڈ سیلز سے پہلے وضاحتی Markdown سیلز شامل کریں
- حوالے کے لیے نوٹ بکس میں آؤٹ پٹ کی مثالیں شامل کریں
- متغیرات کے واضح نام استعمال کریں جو سبق کے تصورات سے مطابقت رکھتے ہوں
- نوٹ بک کے اجرا کی ترتیب خطی رکھیں (سیل 1 → 2 → 3...)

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

### دستاویزات کی تیاری

یہ ریپوزٹری دستاویزات کے لیے Markdown استعمال کرتی ہے:
- ہر سبق کے فولڈر میں README.md فائلیں
- ریپوزٹری کے روٹ میں مرکزی README.md
- GitHub Actions کے ذریعے خودکار ترجمہ نظام

### CI/CD پائپ لائن

مقام: `.github/workflows/`:

1. **co-op-translator.yml** - 50 سے زیادہ زبانوں میں خودکار ترجمہ
2. **welcome-issue.yml** - نیا ایشو بنانے والوں کا خیرمقدم کرتا ہے
3. **welcome-pr.yml** - نئی پل ریکویسٹ دینے والے معاونین کا خیرمقدم کرتا ہے

### تعیناتی

یہ ایک تعلیمی ریپوزٹری ہے، اس لیے تعیناتی کا کوئی عمل نہیں۔ صارفین:
1. ریپوزٹری فورک یا کلون کریں
2. نوٹ بکس مقامی طور پر یا GitHub Codespaces میں چلائیں
3. مثالوں میں تبدیلیاں اور تجربات کر کے سیکھیں

## پل ریکویسٹ کی رہنما ہدایات

### جمع کرانے سے پہلے

1. **اپنی تبدیلیوں کی جانچ کریں:**
   - متاثرہ نوٹ بکس مکمل طور پر چلائیں
   - تصدیق کریں کہ تمام سیلز بغیر غلطی کے چلتے ہیں
   - چیک کریں کہ نتائج مناسب ہیں

2. **دستاویزات کی اپ ڈیٹس:**
   - نئے تصورات شامل کرنے پر README.md اپ ڈیٹ کریں
   - پیچیدہ کوڈ کے لیے نوٹ بکس میں تبصرے شامل کریں
   - یقینی بنائیں کہ Markdown سیلز مقصد کی وضاحت کرتے ہیں

3. **فائلوں میں تبدیلیاں:**
   - کمٹ کرنے سے گریز کریں `.env` فائلیں (استعمال کریں `.env.example`)
   - کمٹ نہ کریں `venv/` یا `__pycache__/` ڈائریکٹریز
   - جب نوٹ بک کے نتائج تصورات واضح کرتے ہوں تو انہیں برقرار رکھیں
   - عارضی فائلیں اور بیک اپ نوٹ بکس حذف کریں (`*-backup.ipynb`)

### PR کے عنوان کا فارمیٹ

وضاحتی عنوانات استعمال کریں:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### لازمی جانچیں

- نوٹ بکس بغیر غلطی کے چلنی چاہییں
- README فائلیں واضح اور درست ہونی چاہییں
- ریپوزٹری میں موجود کوڈ پیٹرنز کی پابندی کریں
- دوسرے اسباق کے ساتھ یکسانیت برقرار رکھیں

## اضافی نوٹس

### عام مسائل

1. **Python ورژن میں عدم مطابقت:**
   - یقینی بنائیں کہ Python 3.12+ استعمال ہو رہا ہے
   - کچھ پیکیجز پرانے ورژنز کے ساتھ کام نہیں کرتے
   - استعمال کریں `python3 -m venv` تاکہ Python ورژن واضح طور پر متعین کیا جا سکے

2. **ماحولیاتی متغیرات:**
   - ہمیشہ بنائیں `.env` اس سے `.env.example`
   - کمٹ نہ کریں `.env` فائل (یہ شامل ہے `.gitignore`)
   - سائن اِن کریں، استعمال کرتے ہوئے `az login` تاکہ کلید کے بغیر Entra ID تصدیق ہو سکے

3. **پیکیجز کے تنازعات:**
   - نیا ورچوئل ماحول استعمال کریں
   - انسٹال کریں اس سے `requirements.txt` انفرادی پیکیجز کے بجائے
   - کچھ نوٹ بکس کو ان کے Markdown سیلز میں مذکور اضافی پیکیجز درکار ہو سکتے ہیں

4. **Azure سروسز:**
   - Azure AI سروسز کے لیے فعال سبسکرپشن درکار ہے
   - کچھ خصوصیات مخصوص علاقوں تک محدود ہیں
   - یقینی بنائیں کہ آپ کے Azure OpenAI ماڈل کی تعیناتی Responses API کو سپورٹ کرتی ہے

### سیکھنے کا راستہ

اسباق کے لیے تجویز کردہ ترتیب:
1. **00-course-setup** - ماحول ترتیب دینے کے لیے یہاں سے شروع کریں
2. **01-intro-to-ai-agents** - AI ایجنٹس کے بنیادی تصورات سمجھیں
3. **02-explore-agentic-frameworks** - مختلف فریم ورکس کے بارے میں سیکھیں
4. **03-agentic-design-patterns** - بنیادی ڈیزائن پیٹرنز
5. نمبر والے اسباق ترتیب وار جاری رکھیں

### فریم ورک کا انتخاب

اپنے مقاصد کے مطابق فریم ورک اور رن ٹائم منتخب کریں:
- **زیادہ تر کلاؤڈ Python مثالیں**: Microsoft Agent Framework (MAF) کے ساتھ `FoundryChatClient`; `as_agent()` ایک ہی پروسیس میں چلنے والا ایجنٹ بناتا ہے۔
- **استثنائی صورتیں**: کچھ مثالیں Azure OpenAI کو براہ راست کال کرتی ہیں، اور سبق 17 میں Foundry Local استعمال ہوتا ہے۔ پیشگی تقاضوں کے لیے سبق کی README دیکھیں۔
- **سرور سائیڈ پرامپٹ ایجنٹس** کے لیے ایجنٹ کا ورژن بنانے کی واضح کال درکار ہے۔ فریم ورک کوڈ کی ہوسٹنگ تعیناتی کا ایک الگ مرحلہ ہے؛ اسباق 02 اور 16 دیکھیں۔

### مدد حاصل کرنا

- شامل ہوں [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- مخصوص رہنمائی کے لیے اسباق کی README فائلیں دیکھیں
- مرکزی فائل دیکھیں [README.md](./README.md) کورس کے جائزے کے لیے
- رجوع کریں [Course Setup](./00-course-setup/README.md) سیٹ اپ کی تفصیلی ہدایات کے لیے

### تعاون کرنا

یہ ایک کھلا تعلیمی منصوبہ ہے۔ آپ کا تعاون خوش آمدید ہے:
- کوڈ کی مثالیں بہتر بنائیں
- ٹائپنگ کی غلطیاں یا دیگر خامیاں درست کریں
- وضاحتی تبصرے شامل کریں
- نئے اسباق کے موضوعات تجویز کریں
- مزید زبانوں میں ترجمہ کریں

دیکھیں [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) موجودہ ضروریات کے لیے۔

## منصوبے کا مخصوص سیاق

### متعدد زبانوں کی معاونت

یہ ریپوزٹری خودکار ترجمہ نظام استعمال کرتی ہے:
- 50 سے زیادہ زبانوں کی معاونت
- تراجم موجود ہیں `/translations/<lang-code>/` ڈائریکٹریز میں
- GitHub Actions ورک فلو ترجمے کی اپ ڈیٹس سنبھالتا ہے
- سورس فائلیں ریپوزٹری کے روٹ میں انگریزی زبان میں ہیں

### سبق کی ساخت

ہر سبق ایک مستقل پیٹرن کی پیروی کرتا ہے:
1. لنک کے ساتھ ویڈیو کا تھمب نیل
2. سبق کا تحریری مواد (README.md)
3. متعدد فریم ورکس میں کوڈ کی مثالیں
4. سیکھنے کے مقاصد اور پیشگی تقاضے
5. اضافی تعلیمی وسائل کے لنکس

### کوڈ کی مثالوں کے نام

فارمیٹ: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - سبق 1، MAF Python
- `14-sequential.ipynb` - سبق 14، MAF کے جدید پیٹرنز
- `16-python-agent-framework.ipynb` - سبق 16، پروڈکشن کے لیے کسٹمر سپورٹ ایجنٹ
- `17-local-agent-foundry-local.ipynb` - سبق 17، Foundry Local اور Qwen کے ساتھ مقامی ایجنٹ

### خصوصی ڈائریکٹریز

- `translated_images/` - تراجم کے لیے مقامی زبانوں کے مطابق تصاویر
- `images/` - انگریزی مواد کے لیے اصل تصاویر
- `.devcontainer/` - VS Code کے ترقیاتی کنٹینر کی کنفیگریشن
- `.github/` - GitHub Actions کے ورک فلوز اور ٹیمپلیٹس

### انحصاری پیکیجز

اہم پیکیجز، ماخذ: `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework اور کورس کی انٹیگریشنز
- `azure-ai-projects` - Microsoft Foundry پروجیکٹس اور ایجنٹ ورژنز
- `azure-identity` - Azure تصدیق (AzureCliCredential)
- `azure-search-documents` - Azure AI Search انٹیگریشن
- `mcp[cli]` - Model Context Protocol کی معاونت

اختیاری ریموٹ A2A کلائنٹس استعمال کرتے ہیں `agent-framework-a2a` اور `a2a-sdk`، جن کے ورژن الگ سے متعین ہیں، مقام: `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->