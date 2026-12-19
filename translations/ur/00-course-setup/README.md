# کورس کی ترتیب

## تعارف

اس سبق میں بتایا جائے گا کہ اس کورس کے کوڈ نمونوں کو کیسے چلایا جائے۔

## دوسرے سیکھنے والوں سے جڑیں اور مدد حاصل کریں

اپنی ریپو کلون کرنے سے پہلے، شامل ہوں [AI Agents For Beginners Discord channel](https://aka.ms/ai-agents/discord) تاکہ سیٹ اپ میں مدد، کورس سے متعلق سوالات کے جواب، یا دوسرے سیکھنے والوں سے رابطہ حاصل کر سکیں۔

## اس ریپو کو کلون یا فورک کریں

شروع کرنے کے لیے، براہِ کرم GitHub Repository کو کلون یا فورک کریں۔ اس سے کورس کے مواد کا آپ کا اپنا ورژن بن جائے گا، جس میں آپ کوڈ چلا، آزما اور تبدیل کر سکیں گے!

یہ لنک پر کلک کر کے کیا جا سکتا ہے <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">ریپو فورک کریں</a>

اب آپ کے پاس اس کورس کا اپنا فورک شدہ ورژن درج ذیل لنک پر ہونا چاہیے:

![فورک شدہ ریپو](../../../translated_images/ur/forked-repo.33f27ca1901baa6a.webp)

### شالو کلون (ورکشاپ کے لیے تجویز کردہ / Codespaces)

  >مکمل ریپو کافی بڑی ہو سکتی ہے (~3 GB) جب آپ مکمل ہسٹری اور تمام فائلیں ڈاؤن لوڈ کرتے ہیں۔ اگر آپ صرف ورکشاپ میں شرکت کر رہے ہیں یا آپ کو صرف چند سبق کے فولڈرز درکار ہیں، تو شالو کلون (یا اسپارس کلون) بہت کم مواد ڈاؤن لوڈ کرتا ہے۔

#### فوری شالو کلون — کم سے کم ہسٹری، تمام فائلیں

نیچے دی گئی کمانڈز میں `<your-username>` کو اپنے فورک کے URL سے بدلیں (یا اپنی ترجیح کے مطابق اپ اسٹریم URL سے).

صرف تازہ ترین کمٹ ہسٹری کلون کرنے کے لیے (چھوٹا ڈاؤن لوڈ):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

کسی مخصوص برانچ کو کلون کرنے کے لیے:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### جزوی (اسپارس) کلون — کم سے کم بلابز + صرف منتخب فولڈرز

اس میں پارشل کلون اور اسپارس چیک آؤٹ استعمال ہوتا ہے (اس کے لیے Git 2.25+ درکار ہے؛ پارشل کلون کی معاونت والا جدید Git تجویز کیا جاتا ہے):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

ریپو فولڈر میں جائیں:

```bash
cd ai-agents-for-beginners
```

پھر وہ فولڈرز منتخب کریں جو آپ چاہتے ہیں (نیچے دی گئی مثال میں دو فولڈرز دکھائے گئے ہیں):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

کلون کرنے اور فائلوں کی تصدیق کے بعد، اگر آپ کو صرف فائلیں درکار ہوں اور جگہ خالی کرنی ہو (کوئی git ہسٹری نہیں)، تو ریپوزٹری کا میٹا ڈیٹا حذف کر دیں (💀ناقابلِ واپسی — آپ Git کی تمام فعالیت کھو دیں گے):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### GitHub Codespaces استعمال کرنا (بڑے ڈاؤن لوڈز کو مقامی طور پر رکھنے سے بچنے کے لیے تجویز کردہ)

- اس ریپو کے لیے نیا Codespace بنائیں، اس کے ذریعے [GitHub UI](https://github.com/codespaces).  

- نئے بنائے گئے codespace کے ٹرمینل میں، اوپر دی گئی شالو یا/اسپارس کلون کمانڈز میں سے ایک چلائیں تاکہ صرف مطلوبہ سبق کے فولڈرز Codespace ورک اسپیس میں لائے جائیں۔
- اختیاری: Codespaces کے اندر کلون کرنے کے بعد، اضافی جگہ خالی کرنے کے لیے .git ہٹا دیں (ہٹانے کی کمانڈز اوپر دیکھیں).
- نوٹ: اگر آپ ریپو کو براہِ راست Codespaces میں کھولنا چاہتے ہیں (اضافی کلون کے بغیر)، تو یاد رکھیں کہ Codespaces devcontainer ماحول بنائے گا اور پھر بھی ضرورت سے زیادہ چیزیں فراہم کر سکتا ہے۔

#### تجاویز

- اگر آپ ترمیم اور/کمٹ کرنا چاہتے ہیں، تو ہمیشہ کلون URL کی جگہ اپنا فورک استعمال کریں۔
- اگر بعد میں آپ کو مزید ہسٹری یا فائلوں کی ضرورت ہو، تو انہیں فیچ کر سکتے ہیں یا اضافی فولڈرز شامل کرنے کے لیے اسپارس چیک آؤٹ تبدیل کر سکتے ہیں۔

## کوڈ چلانا

اس کورس میں Jupyter Notebooks کا ایک سلسلہ شامل ہے جنہیں آپ AI Agents بنانے کا عملی تجربہ حاصل کرنے کے لیے چلا سکتے ہیں۔

Foundry نوٹ بکس استعمال کرتی ہیں **Microsoft Agent Framework (MAF)**. `FoundryChatClient` درخواستیں بھیجتا ہے **آپ کے Foundry پروجیکٹ کے Responses API کو**. ایجنٹ اور اس کے Python ٹولز کرنل میں چلتے ہیں؛ کال کرنے سے `as_agent()` ہوسٹ کیا ہوا ایجنٹ شائع نہیں ہوتا۔

نیچے دی گئی ہدایات لاگو ہوتی ہیں `*-python-agent-framework.ipynb` نوٹ بکس پر۔ Azure OpenAI اور مقامی ماڈل کی الگ نوٹ بکس سمیت Python کے دیگر نمونوں کے تقاضے الگ ہیں۔

## تقاضے

- Python 3.12+
  - **نوٹ**: اگر آپ کے پاس Python3.12 انسٹال نہیں ہے تو اسے انسٹال کرنا یقینی بنائیں۔ پھر اپنا venv بنانے کے لیے python3.12 استعمال کریں تاکہ requirements.txt فائل سے درست ورژنز انسٹال ہوں۔
  
    >مثال

    Python venv ڈائریکٹری بنائیں:

    ```bash
    python -m venv venv
    ```

    پھر اس کے لیے venv ماحول فعال کریں:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: .NET استعمال کرنے والے کوڈ نمونوں کے لیے، یہ یقینی بنائیں کہ آپ انسٹال کریں [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) یا اس کے بعد کا ورژن۔ پھر اپنے انسٹال کردہ .NET SDK کا ورژن چیک کریں:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — توثیق کے لیے درکار ہے۔ یہاں سے انسٹال کریں [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure سبسکرپشن** — Microsoft Foundry اور Microsoft Foundry Agent Service تک رسائی کے لیے۔
- **Microsoft Foundry پروجیکٹ** — ایک ایسا پروجیکٹ جس میں ماڈل تعینات ہو (مثلاً، `gpt-5-mini`)۔ دیکھیں [مرحلہ 1](#step-1-create-a-microsoft-foundry-project) ذیل میں۔

ہم نے اس `requirements.txt` فائل کو اس ریپوزٹری کی جڑ میں شامل کیا ہے جس میں کوڈ نمونے چلانے کے لیے تمام درکار Python پیکیجز موجود ہیں۔

آپ ریپوزٹری کی جڑ میں ٹرمینل سے درج ذیل کمانڈ چلا کر انہیں انسٹال کر سکتے ہیں:

```bash
pip install -r requirements.txt
```

ہم تجویز کرتے ہیں کہ تضادات اور مسائل سے بچنے کے لیے Python ورچوئل ماحول بنائیں۔

## VSCode سیٹ اپ کریں

یقینی بنائیں کہ آپ VSCode میں Python کا درست ورژن استعمال کر رہے ہیں۔

![تصویر](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Microsoft Foundry اور Microsoft Foundry Agent Service سیٹ اپ کریں

### مرحلہ 1: Microsoft Foundry پروجیکٹ بنائیں

نوٹ بکس چلانے کے لیے آپ کو ایک Microsoft Foundry **پروجیکٹ** درکار ہے جس میں ماڈل تعینات ہو۔ اگر آپ کو پہلے ہی کسی ایک تک رسائی حاصل ہے، تو مرحلہ 2 پر جائیں۔ ورنہ، موجودہ Microsoft Foundry تجربے میں پروجیکٹ بنائیں؛ ہب کی ضرورت نہیں ہے۔

1. جائیں [ai.azure.com](https://ai.azure.com) اور اپنے Azure اکاؤنٹ سے سائن ان کریں۔
2. منتخب کریں **پروجیکٹ بنائیں** اور اپنا پروجیکٹ بنانے کے لیے دی گئی ہدایات پر عمل کریں۔
3. پروجیکٹ میں، جائیں **تعمیر** → **ماڈلز**, کسی معاون ماڈل کو منتخب کریں اور اسے تعینات کریں۔

### مرحلہ 2: اپنے پروجیکٹ کا اینڈپوائنٹ اور ماڈل تعیناتی کا نام حاصل کریں

Microsoft Foundry پورٹل میں اپنے پروجیکٹ سے:

- **پروجیکٹ اینڈپوائنٹ** — جائیں **جائزہ** صفحے پر جائیں اور اینڈپوائنٹ URL نقل کریں۔

![پروجیکٹ کنکشن سٹرنگ](../../../translated_images/ur/project-endpoint.8cf04c9975bbfbf1.webp)

- **ماڈل تعیناتی کا نام** — جائیں **تعمیر** → **ماڈلز**, اپنا تعینات کردہ ماڈل منتخب کریں اور اس کا تعیناتی نام نوٹ کریں۔

### مرحلہ 3: Azure میں سائن ان کریں، استعمال کرتے ہوئے `az login`

چلائیں `az login` ٹرمینل میں **اس مشین پر یا Codespace میں جہاں آپ کا Jupyter کرنل چلتا ہے**. مرحلہ 1 کے پروجیکٹ والی سبسکرپشن منتخب کریں۔

#### ذاتی Microsoft اکاؤنٹس

ذاتی Microsoft اکاؤنٹ (جیسے `@hotmail.com` یا `@outlook.com`) Azure کی مفت یا استعمال کے مطابق ادائیگی والی سبسکرپشن کے ساتھ یہ نوٹ بکس استعمال کیے جا سکتے ہیں۔ آپ کو **نہیں** کام یا اسکول کا اکاؤنٹ یا نیا ٹیننٹ درکار ہے۔ آپ کی سبسکرپشن پہلے سے ہی Microsoft Entra ٹیننٹ سے منسلک ہے، جسے اکثر **ڈیفالٹ ڈائریکٹری**. کہا جاتا ہے۔ آپ کو پھر بھی دستیاب ماڈل تعیناتی اور کوٹہ درکار ہے؛ ماڈل کالز پر معاوضہ لگ سکتا ہے۔

Azure پورٹل میں، اپنی سبسکرپشن والی ڈائریکٹری پر جائیں اور نقل کریں **Microsoft Entra ID → جائزہ → Tenant ID**. اگر CLI میں پہلے ہی درست سبسکرپشن منتخب ہے، تو `az account show --query tenantId -o tsv` وہی ID دیتا ہے۔ نیچے دی گئی جگہ دار قدروں کو بدلیں (زاویہ دار بریکٹ سمیت):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **کیوں `az login`?** یہ نوٹ بکس استعمال کرتی ہیں `AzureCliCredential` اس لیے وہ آپ کی منتخب کردہ CLI شناخت استعمال کرتی ہیں، نہ کہ کسی دوسرے اکاؤنٹ کی جسے آپ کے ایڈیٹر نے محفوظ کیا ہو۔ ماڈل API کلید درکار نہیں۔ عام طور پر آپ **نہیں** بھیجتے `--scope`ہیں: SDK سروس کے لیے ٹوکن کی درخواست کرتا ہے۔ اگر CLI واضح طور پر آپ سے Foundry audience کے لیے دوبارہ سائن ان کرنے کو کہے، تو استعمال کریں `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`۔ `https://` پریفکس برقرار رکھیں۔

#### سیکھنے والے کو پروجیکٹ تک رسائی دیں

ان نوٹ بکس کو موجودہ تعیناتی کے ساتھ چلانے کے لیے، استعمال کریں **Foundry User** (جسے پہلے کہا جاتا تھا **Azure AI User**) پر **Foundry پروجیکٹ**, یا اس کے والدین ریسورس سے وراثت میں ملنے والی مساوی ڈیٹا پلین اجازتیں۔ یہ کردار پروجیکٹ پر انفرنس چلانے اور ایجنٹس بنانے کی معاونت کرتا ہے۔ Azure ریسورس دیکھنے یا اس کا انتظام کرنے کی اجازت بذاتِ خود ڈیٹا پلین تک رسائی نہیں دیتی۔ مرحلہ 1 میں پروجیکٹ بنانا اور ماڈل تعینات کرنا الگ انتظامی کام ہیں۔

پروجیکٹ کے **رسائی کا کنٹرول (IAM)**, میں، کردار شامل کرنے سے پہلے سیکھنے والے کی رسائی چیک کریں۔ اگر ضرورت ہو، تو اس اسکوپ پر کردار تفویض کرنے کی اجازت رکھنے والے کسی شخص سے کہیں (مثلاً، ایک **Owner** وہاں) درج ذیل کمانڈ چلانے کے لیے۔ سیکھنے والے کی **پروجیکٹ کے ٹیننٹ میں موجود user object ID**, استعمال کریں، نہ کہ ان کا ای میل، ٹیننٹ ID یا سبسکرپشن ID۔ سیکھنے والا سائن ان کرنے کے بعد اسے حاصل کر سکتا ہے `az ad signed-in-user show --query id -o tsv`۔ پروجیکٹ کا مکمل Azure **resource ID** (جو پر ختم ہوتا ہے `/accounts/<account>/projects/<project>`) پورٹل کی خصوصیات سے نقل کریں؛ یہ **نہیں** HTTPS اینڈپوائنٹ ہے۔

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

یہ مستحکم کردار ID ہے جس کی تجویز دی گئی ہے [Microsoft Learn: Foundry کے لیے کردار پر مبنی رسائی کنٹرول](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)میں۔ نئی تفویض کے مؤثر ہونے کے لیے چند منٹ انتظار کریں۔

### مرحلہ 4: اپنی `.env` فائل بنائیں

مثالی فائل نقل کریں:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

کھولیں `.env` اور ان دو قدروں کو پُر کریں:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| متغیر | کہاں سے حاصل کریں |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry پورٹل → آپ کا پروجیکٹ → **جائزہ** صفحہ |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry پورٹل → **تعمیر** → **ماڈلز** → آپ کے تعینات کردہ ماڈل کا تعیناتی نام |
| `AZURE_TENANT_ID` (اختیاری) | ٹوکن کی درخواستوں کو پروجیکٹ کی ڈائریکٹری سے منسلک کرنے کے لیے اسے مرحلہ 3 کے ٹیننٹ ID پر سیٹ کریں۔ فعال CLI ڈائریکٹری استعمال کرنے کے لیے اسے غیر سیٹ چھوڑ دیں۔ |

زیادہ تر اسباق کے لیے بس اتنا ہی کافی ہے! نوٹ بکس آپ کے `az login` سیشن کے ذریعے خودکار طور پر توثیق کریں گی۔

### مرحلہ 5: Python کے انحصارات انسٹال کریں

```bash
pip install -r requirements.txt
```

اسے پہلے بنائے گئے ورچوئل ماحول میں چلائیں، پھر اس ماحول کو نوٹ بک کے Jupyter کرنل کے طور پر منتخب کریں۔

### اپنے سیٹ اپ کی تصدیق کریں

- [ ] چلائیں `az account show` کرنل کے ماحول میں۔ `tenantId` اور سبسکرپشن چیک کریں `id` کہ آیا وہ Azure پورٹل میں Foundry پروجیکٹ کے لیے دکھائی گئی ڈائریکٹری اور سبسکرپشن سے میل کھاتے ہیں۔
- [ ] چلائیں `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. ٹائم اسٹیمپ کا مطلب ہے کہ Entra نے Foundry ٹوکن جاری کیا؛ یہ استفسار خود ٹوکن دکھانے سے گریز کرتا ہے۔ یہ **نہیں** پروجیکٹ کی اجازتوں کی جانچ کرتا۔
- [ ] اس سبسکرپشن کا Foundry ریسورس اور پروجیکٹ کھولیں۔ اس کا موازنہ کریں **جائزہ → پروجیکٹ اینڈپوائنٹ** کے ساتھ `AZURE_AI_PROJECT_ENDPOINT` اپنے `.env`میں، بشمول اکاؤنٹ ہوسٹ نام اور `/api/projects/<project-name>`۔ اسی پروجیکٹ میں تعیناتی کا نام چیک کریں۔ صرف URL سے سبسکرپشن یا ٹیننٹ کی شناخت نہیں ہوتی۔
- [ ] کے بعد `az login`, `az account set` یا `.env` ترمیم کے بعد، Jupyter کرنل دوبارہ شروع کریں، پھر نوٹ بک پہلے سیل سے چلائیں۔ پیشگی جانچ کنفیگریشن اور ٹوکن کے حصول کی تصدیق کرتی ہے؛ ایجنٹ کا پہلا رن سروس تک رسائی چیک کرتا ہے۔ مدد مانگتے وقت ٹوکن یا غیر مخفی اکاؤنٹ آؤٹ پٹ شیئر نہ کریں۔

## اختیاری سیٹ اپ: Foundry IQ (Azure AI Search؛ اسباق 5 اور 16)

اسباق 5 اور 16 میں بطورِ طے شدہ **میموری میں موجود نالج بیس** استعمال ہوتا ہے۔ سبق 5 کبھی Search سروس سے رابطہ نہیں کرتا۔ سبق 16 صرف اسی وقت موجودہ انڈیکس استعمال کرتا ہے جب **دونوں** `AZURE_SEARCH_SERVICE_ENDPOINT` اور `AZURE_SEARCH_API_KEY` سیٹ ہوں۔ یہ صرف انڈیکس سے استفسار کرتا ہے، اس لیے **استفساری کلید**, استعمال کریں، ایڈمن کلید نہیں۔ دیکھیں [سبق 16 کے تقاضے](../16-deploying-scalable-agents/README.md#prerequisites) انڈیکس کے فیلڈز کے لیے۔

ذیل کے RBAC مراحل علیحدہ انڈیکس بنانے کی گائیڈ اور آپ کے اپنے کوڈ پر لاگو ہوتے ہیں۔ سبق کی نوٹ بکس کے لیے انہیں چھوڑ دیں؛ یہ سبق 16 میں بغیر کلید کے Search کو فعال نہیں کرتے۔

1. **کردار پر مبنی رسائی فعال کریں** اپنی سرچ سروس پر:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **اپنے آپ کو مطلوبہ کردار تفویض کریں** (بنائیں/انڈیکس لوڈ اور ان سے استفسار کریں):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **اینڈپوائنٹ شامل کریں** اپنی `.env` فائل میں:

| متغیر | کہاں سے حاصل کریں |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure پورٹل → آپ کا **Azure AI Search** ریسورس → **جائزہ** → URL |
| `AZURE_SEARCH_API_KEY` | اختیاری سبق 16 انٹیگریشن کے لیے: Azure پورٹل → آپ کی سرچ سروس → **ترتیبات** → **کلیدیں** → **استفساری کلیدوں کا انتظام کریں** |

> **کلید کے بغیر کیوں؟?** ایڈمن کلیدیں آپ کی سرچ سروس کو لکھنے کی مکمل رسائی دیتی ہیں اور ان کے ذریعے افشا ہو سکتی ہیں `.env` فائلیں۔ RBAC کے ساتھ، اس کے بجائے آپ کی `az login` شناخت استعمال ہوتی ہے — وہی Entra ID کا کلید کے بغیر طریقہ جو کورس کی نوٹ بکس استعمال کرتی ہیں (کے ذریعے `AzureCliCredential` / `DefaultAzureCredential`)۔ دیکھیں [کرداروں کے ذریعے Azure AI Search سے جڑیں](https://learn.microsoft.com/azure/search/search-security-rbac).

دیکھیں [Azure AI Search سیٹ اپ گائیڈ](./AzureSearch.md) Python اور .NET میں مکمل انڈیکس بنانے کے نمونوں کے لیے۔

## ان نوٹ بکس کے لیے اضافی سیٹ اپ جو براہِ راست Azure OpenAI کو کال کرتی ہیں

سبق 2 کا Azure OpenAI والا نمونہ اور سبق 6 کی سسٹم پیغام والی نوٹ بک براہِ راست **Azure OpenAI** کو استعمال کرتے ہیں، Foundry پروجیکٹ کے ذریعے نہیں۔ درج ذیل متغیرات صرف ان نمونوں کے لیے سیٹ کریں جو انہیں استعمال کرتے ہیں؛ یہ `*-python-agent-framework.ipynb`.

| متغیر | یہاں سے حاصل کریں |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure portal → آپ کے **Azure OpenAI** وسیلے → **Keys and Endpoint** → Endpoint (مثلاً `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | آپ کے تعینات کردہ ماڈل کا نام (مثلاً `gpt-5-mini`) جو Responses API کو سپورٹ کرتا ہو |
| `AZURE_OPENAI_API_KEY` | اختیاری — صرف اس صورت میں جب آپ `az login` / Entra ID |

> Responses API مستحکم `/openai/v1/` اینڈپوائنٹ استعمال کرتی ہے، اس لیے `api-version` درکار نہیں ہے۔ سائن ان کریں `az login` تصدیق کے لیے بغیر کلید والی Entra ID استعمال کرنے کے لیے۔

## متبادل فراہم کنندہ: MiniMax (OpenAI سے مطابقت رکھنے والا)

[MiniMax](https://platform.minimaxi.com/) بڑے سیاق و سباق والے ماڈل فراہم کرتا ہے (204K ٹوکن تک) OpenAI سے مطابقت رکھنے والی API کے ذریعے۔ چونکہ Microsoft Agent Framework کا `OpenAIChatClient` کسی بھی OpenAI سے مطابقت رکھنے والے اینڈپوائنٹ کے ساتھ کام کرتا ہے، اس لیے آپ ان اسباق کے لیے MiniMax کو براہِ راست متبادل کے طور پر استعمال کر سکتے ہیں جو `OpenAIChatClient`.

ان متغیرات کو اپنی `.env` فائل میں شامل کریں:

| متغیر | یہاں سے حاصل کریں |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | استعمال کریں `https://api.minimax.io/v1` (طے شدہ قدر) |
| `MINIMAX_MODEL_ID` | استعمال کیے جانے والے ماڈل کا نام (مثلاً `MiniMax-M3`) |

**مثالی ماڈل**: `MiniMax-M3` (تجویز کردہ), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (زیادہ تیز جوابات). ماڈل کے نام اور دستیابی وقت کے ساتھ تبدیل ہو سکتے ہیں، اور کسی مخصوص ماڈل تک رسائی آپ کے اکاؤنٹ پر منحصر ہو سکتی ہے۔

وہ کوڈ نمونے جو استعمال کرتے ہیں `OpenAIChatClient` (مثلاً، سبق 14 کا ہوٹل بکنگ ورک فلو) آپ کی MiniMax کنفیگریشن خودکار طور پر تلاش اور استعمال کریں گے، جب `MINIMAX_API_KEY` سیٹ ہو۔

## متبادل فراہم کنندہ: Novita AI (OpenAI سے مطابقت رکھنے والا)

[Novita AI](https://novita.ai/llm-api) اوپن سورس اور جدید ترین LLMs کے لیے OpenAI سے مطابقت رکھنے والی API فراہم کرتا ہے (DeepSeek، Llama، Qwen اور دیگر). چونکہ Microsoft Agent Framework کا `OpenAIChatClient` کسی بھی OpenAI سے مطابقت رکھنے والے اینڈپوائنٹ کے ساتھ کام کرتا ہے، اس لیے آپ Novita AI کو Azure OpenAI یا OpenAI کے براہِ راست متبادل کے طور پر استعمال کر سکتے ہیں۔

ان متغیرات کو اپنی `.env` فائل میں شامل کریں:

| متغیر | یہاں سے حاصل کریں |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Dashboard](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | استعمال کریں `https://api.novita.ai/openai/v1` (طے شدہ قدر) |
| `NOVITA_MODEL_ID` | استعمال کیے جانے والے ماڈل کا نام (مثلاً `moonshotai/kimi-k3`) |

**مثالی ماڈل**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI کئی دیگر اوپن سورس ماڈل فیملیز بھی فراہم کرتا ہے (Llama، Qwen، GLM اور دیگر) — دستیاب ماڈلز اور ان کے ماڈل IDs کی تازہ فہرست کے لیے [Novita AI model library](https://novita.ai/llm-api) دیکھیں۔

موجودہ نمونے خودکار طور پر `NOVITA_*` متغیرات استعمال نہیں کرتے۔ Novita AI استعمال کرنے کے لیے، جس نمونے کو آپ چلا رہے ہیں اس میں `OpenAIChatClient` بناتے وقت یہ قدریں واضح طور پر فراہم کریں۔

## متبادل فراہم کنندہ: Foundry Local (ماڈلز اپنے آلے پر چلائیں)

[Foundry Local](https://foundrylocal.ai) ایک ہلکا پھلکا رن ٹائم ہے جو زبان کے ماڈلز ڈاؤن لوڈ، ان کا نظم اور انہیں فراہم کرتا ہے **مکمل طور پر آپ کی اپنی مشین پر** OpenAI سے مطابقت رکھنے والی API کے ذریعے — کسی کلاؤڈ کی ضرورت نہیں۔

چونکہ Microsoft Agent Framework کا `OpenAIChatClient` کسی بھی OpenAI سے مطابقت رکھنے والے اینڈپوائنٹ کے ساتھ کام کرتا ہے، اس لیے Foundry Local، Azure OpenAI کا براہِ راست مقامی متبادل ہے۔

**1۔ Foundry Local انسٹال کریں**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2۔ ماڈل ڈاؤن لوڈ کرکے چلائیں** (اس سے مقامی سروس بھی شروع ہو جاتی ہے):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3۔ Python SDK انسٹال کریں** جو ماڈل لوڈ کرنے اور مقامی اینڈپوائنٹ شروع کرنے کے لیے استعمال ہوتا ہے:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4۔ Microsoft Agent Framework کو اپنے مقامی ماڈل کی طرف بھیجیں:**

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from agent_framework.openai import OpenAIChatCompletionClient

# Downloads (if needed) and loads the model, then starts the local OpenAI-compatible web service.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("phi-4-mini")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()

# Foundry Local serves the Chat Completions API, so use the Chat Completions client.
chat_client = OpenAIChatCompletionClient(
    base_url=manager.urls[0].rstrip("/") + "/v1",   # e.g. http://127.0.0.1:<port>/v1
    api_key="not-required",                          # Foundry Local does not check the key
    model=model.id,
)

agent = chat_client.as_agent(
    name="LocalAgent",
    instructions="You are a helpful assistant running fully on-device.",
)
```

> **نوٹ:** Foundry Local OpenAI سے مطابقت رکھنے والا **Chat Completions** اینڈپوائنٹ فراہم کرتا ہے۔ اسے مقامی ڈیولپمنٹ اور آف لائن حالات میں استعمال کریں۔ مکمل **Responses API** خصوصیات (حالت برقرار رکھنے والی گفتگو وغیرہ)کے لیے Azure OpenAI یا Microsoft Foundry پروجیکٹ استعمال کریں۔

## سبق 8 کے لیے اضافی سیٹ اپ (Bing Grounding ورک فلو)

سبق 8 میں مشروط ورک فلو کا نمونہ استعمال کرتا ہے **Bing Search کے ساتھ Grounding**. اس کے لیے آپ کے Foundry پروجیکٹ سے منسلک، علیحدہ بامعاوضہ Bing وسیلہ اور ایسے ماڈل کی تعیناتی درکار ہے جو اس ٹول کو سپورٹ کرتی ہو۔ کسی پروجیکٹ ایڈمنسٹریٹر سے وسیلہ فراہم اور منسلک کرنے کو کہیں؛ روزمرہ نوٹ بک استعمال کرنے والوں کو صرف موجودہ پروجیکٹ کنکشن استعمال کرنے کی اجازت درکار ہے۔ دیکھیں [Bing Search ٹولز کے ساتھ گراؤنڈنگ ایجنٹس](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) موجودہ سیٹ اپ کے مراحل کے لیے۔

اس متغیر کو `.env` میں سیٹ کریں، اگر آپ نمونہ چلانے کا ارادہ رکھتے ہیں:

| متغیر | یہاں سے حاصل کریں |
|----------|-----------------|
| `BING_CONNECTION_ID` | اپنے Foundry پروجیکٹ میں کھولیں **Connections**, Bing Search کنکشن منتخب کریں اور اس کا مکمل پروجیکٹ کنکشن ID نقل کریں۔ دیکھیں [Bing Search سیٹ اپ گائیڈ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## مسائل کا حل

### “ٹیننٹ کے خلاف تصدیق ناکام ہوئی” یا AADSTS کی خرابیاں

پروجیکٹ کی ڈائریکٹری چیک کریں، پھر چلائیں `az login --tenant "<tenant-id>"` اور اس کی سبسکرپشن دوبارہ منتخب کریں۔ اگر آپ نے `AZURE_TENANT_ID`سیٹ کیا ہے تو اس کا مماثل ہونا ضروری ہے۔ MFA یا رضامندی کے کسی بھی انٹرایکٹو پرامپٹ کو مکمل کریں۔ اگر خرابی برقرار رہے تو تشخیص کے لیے مخصوص AADSTS کوڈ استعمال کریں؛ نئی ڈائریکٹری بنانے سے موجودہ پروجیکٹ تک رسائی نہیں ملتی۔

### 401 یا 403 PermissionDenied

ایک **401** کا عموماً مطلب ہے کہ سروس نے ٹوکن قبول نہیں کیا: سائن ان، ٹیننٹ، پروجیکٹ اینڈپوائنٹ اور ٹوکن آڈیئنس کو یہاں چیک کریں [اپنے سیٹ اپ کی تصدیق کریں](#verify-your-setup). ایک **403** ٹوکن کامیابی سے حاصل ہونے کے بعد عموماً اس بات کا مطلب ہے کہ سائن ان شدہ پرنسپل کے پاس اس پروجیکٹ پر **Foundry User** کا کردار نہیں ہے۔ دوبارہ کوشش کرنے سے پہلے مؤثر اسائنمنٹ، اسکوپ اور تبدیلی کے نافذ ہونے کا وقت چیک کریں۔ Azure OpenAI ماڈل کو براہِ راست کامیابی سے کال کرنا Foundry Agent Service تک رسائی کا ثبوت نہیں ہے۔

### ٹرمینل کام کرتا ہے لیکن نوٹ بک نہیں

VS Code میں، استعمال کریں **Select Kernel** Python کا وہ ماحول منتخب کرنے کے لیے جہاں آپ نے `requirements.txt`انسٹال کیا ہے۔ اگر یقین نہ ہو تو نوٹ بک میں `import sys; print(sys.executable)` چیک کریں۔ مقامی ٹرمینل، ریموٹ کرنل اور Codespace میں CLI کے الگ الگ سیشن ہو سکتے ہیں۔ جہاں کرنل چل رہا ہو وہاں سائن ان کریں، متغیرات کو اووررائڈ کرنے والے پرانے شیل متغیرات کو چیک کریں `.env`، کرنل دوبارہ شروع کریں اور پہلے سیل سے دوبارہ چلائیں۔ VS Code کا Azure اکاؤنٹ اس سے مختلف ہو سکتا ہے `az account show`؛ یہ نوٹ بکس دانستہ طور پر مؤخر الذکر استعمال کرتی ہیں۔

اگر کوئی دوسرا نمونہ استعمال کرتا ہے `DefaultAzureCredential`, [تو اس کی اسناد کی زنجیر](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) CLI سے پہلے ماحول میں کنفیگر کردہ سروس پرنسپل، مینیجڈ شناخت یا محفوظ شدہ VS Code شناخت منتخب کر سکتی ہے۔ چیک کریں کہ کس شناخت کو پروجیکٹ کا کردار حاصل ہے۔ مقامی CLI پر مبنی مشق کے لیے استعمال کریں `AzureCliCredential` بجائے اس کے کہ غیر مطلوبہ شناخت کو اجازتیں تفویض کریں۔

### Windows پر سائن ان ونڈو ناکام ہو جاتی ہے یا ریموٹ طور پر نہیں کھلتی

Windows Web Account Manager (WAM) کی خرابی کی صورت میں، براؤزر سے سائن ان کرنے کی کوشش کریں: چلائیں `az config set core.enable_broker_on_windows=false`، پھر `az login --tenant "<tenant-id>"`۔ WAM بحال کرنے کے لیے آپشن کو واپس `true` پر سیٹ کریں۔ Codespaces، SSH یا براؤزر کے بغیر کسی دوسرے ماحول کے لیے، ریموٹ ٹرمینل میں `az login --tenant "<tenant-id>" --use-device-code` **چلائیں** اور اس کی ہدایات پر عمل کریں۔ دیکھیں [انٹرایکٹو Azure CLI سائن ان](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### macOS پر SSL سرٹیفکیٹ کی توثیق کی خرابیاں

اگر آپ macOS استعمال کر رہے ہیں اور اس طرح کی خرابی پیش آئے:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

یہ macOS پر Python کا ایک معروف مسئلہ ہے، جہاں سسٹم کے SSL سرٹیفکیٹس خودکار طور پر قابلِ اعتماد نہیں ہوتے۔ درج ذیل حل باری باری آزمائیں:

**آپشن 1: Python کی Install Certificates اسکرپٹ چلائیں (تجویز کردہ)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**آپشن 2: انسٹال کریں اور استعمال کریں `truststore`**

```bash
pip install truststore
```

پھر نیٹ ورک کالز کرنے سے پہلے اپنی نوٹ بک یا اسکرپٹ کے شروع میں درج ذیل شامل کریں:

```python
import truststore
truststore.inject_into_ssl()
```

## کہیں پھنس گئے؟

اگر اس سیٹ اپ کو چلانے میں کوئی مسئلہ پیش آئے تو ہمارے <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> میں آئیں یا <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">ایک مسئلہ درج کریں</a>.

## اگلا سبق

اب آپ اس کورس کا کوڈ چلانے کے لیے تیار ہیں۔ AI ایجنٹس کی دنیا کے بارے میں مزید سیکھنے کا لطف اٹھائیں! 

[AI ایجنٹس کا تعارف اور ایجنٹس کے استعمال کے کیسز](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->