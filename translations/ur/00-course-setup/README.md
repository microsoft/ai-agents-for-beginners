# کورس کی ترتیب

## تعارف

اس سبق میں ہم سیکھیں گے کہ اس کورس کے کوڈ کے نمونے کیسے چلائے جائیں۔

## دوسرے سیکھنے والوں سے جڑیں اور مدد حاصل کریں

اپنا ریپو کلون کرنے سے پہلے، شامل ہوں [AI Agents For Beginners Discord چینل](https://aka.ms/ai-agents/discord) ترتیب دینے میں مدد، کورس کے بارے میں سوالات، یا دوسرے سیکھنے والوں سے رابطے کے لیے۔

## اس ریپو کو کلون یا فورک کریں

شروع کرنے کے لیے، GitHub Repository کو کلون یا فورک کریں۔ اس سے کورس کے مواد کی آپ کی اپنی کاپی بن جائے گی، جس میں آپ کوڈ چلا، جانچ اور تبدیل کر سکیں گے!

یہ لنک پر کلک کرکے کیا جا سکتا ہے: <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">ریپو فورک کریں</a>

اب آپ کے پاس اس کورس کا اپنا فورک درج ذیل لنک پر ہونا چاہیے:

![فورک کیا گیا ریپو](../../../translated_images/ur/forked-repo.33f27ca1901baa6a.webp)

### شالو کلون (ورکشاپ کے لیے تجویز کردہ / Codespaces)

  >مکمل ریپو کافی بڑا ہو سکتا ہے (~3 GB) جب آپ پوری ہسٹری اور تمام فائلیں ڈاؤن لوڈ کرتے ہیں۔ اگر آپ صرف ورکشاپ میں شرکت کر رہے ہیں یا آپ کو صرف چند سبق کے فولڈرز درکار ہیں، تو شالو کلون (یا sparse کلون) بہت کم ڈیٹا ڈاؤن لوڈ کرتا ہے۔

#### فوری شالو کلون — کم سے کم ہسٹری، تمام فائلیں

نیچے دیے گئے کمانڈز میں `<your-username>` کو اپنے فورک کے URL سے بدلیں (یا اگر آپ چاہیں تو upstream URL استعمال کریں).

صرف تازہ ترین کمٹ ہسٹری کلون کرنے کے لیے (چھوٹا ڈاؤن لوڈ):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

کسی مخصوص برانچ کو کلون کرنے کے لیے:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### جزوی (sparse) کلون — کم سے کم blobs اور صرف منتخب فولڈرز

اس میں partial clone اور sparse-checkout استعمال ہوتے ہیں (اس کے لیے Git 2.25+ درکار ہے؛ partial clone کی معاونت والا جدید Git استعمال کرنے کی تجویز ہے):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

ریپو فولڈر میں جائیں:

```bash
cd ai-agents-for-beginners
```

پھر بتائیں کہ آپ کو کون سے فولڈرز چاہییں (نیچے دی گئی مثال میں دو فولڈرز دکھائے گئے ہیں):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

کلون کرنے اور فائلوں کی تصدیق کے بعد، اگر آپ کو صرف فائلیں درکار ہوں اور جگہ خالی کرنا چاہتے ہوں (Git کی ہسٹری کے بغیر), تو ریپازٹری کا میٹاڈیٹا حذف کر دیں (💀ناقابلِ واپسی — آپ Git کی تمام فعالیت کھو دیں گے):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### GitHub Codespaces استعمال کرنا (بڑے مقامی ڈاؤن لوڈ سے بچنے کے لیے تجویز کردہ)

- اس ریپو کے لیے نیا Codespace بنائیں، اس کے ذریعے: [GitHub UI](https://github.com/codespaces).  

- نئے بنائے گئے Codespace کے ٹرمینل میں، اوپر دیے گئے شالو یا/sparse کلون کمانڈز میں سے ایک چلائیں تاکہ صرف مطلوبہ سبق کے فولڈرز Codespace ورک اسپیس میں آئیں۔
- اختیاری: Codespaces میں کلون کرنے کے بعد، اضافی جگہ واپس حاصل کرنے کے لیے .git حذف کر دیں (حذف کرنے کے کمانڈز اوپر دیکھیں).
- نوٹ: اگر آپ ریپو کو براہِ راست Codespaces میں کھولنا چاہتے ہیں (اضافی کلون کے بغیر), تو یاد رکھیں کہ Codespaces devcontainer ماحول بنائے گا اور ممکن ہے ضرورت سے زیادہ وسائل بھی مختص کرے۔

#### تجاویز

- اگر آپ ترمیم اور/کمٹ
- کرنا چاہتے ہیں تو کلون URL کو ہمیشہ اپنے فورک کے URL سے بدلیں۔ بعد میں اگر مزید ہسٹری یا فائلوں کی ضرورت ہو، تو انہیں fetch کر سکتے ہیں یا اضافی فولڈرز شامل کرنے کے لیے sparse-checkout کی ترتیبات بدل سکتے ہیں۔

## کوڈ چلانا

اس کورس میں Jupyter Notebooks کا ایک سلسلہ شامل ہے جنہیں چلا کر آپ AI Agents بنانے کا عملی تجربہ حاصل کر سکتے ہیں۔

Foundry نوٹ بکس **Microsoft Agent Framework (MAF)**. `FoundryChatClient` کو درخواستیں بھیجتے ہیں **آپ کے Foundry پروجیکٹ کے Responses API**. ایجنٹ اور اس کے Python ٹولز kernel میں چلتے ہیں؛ `as_agent()` کو کال کرنے سے ہوسٹ کیا گیا ایجنٹ شائع نہیں ہوتا۔

نیچے دی گئی ہدایات ان `*-python-agent-framework.ipynb` نوٹ بکس پر لاگو ہوتی ہیں۔ دیگر Python نمونوں، بشمول Azure OpenAI اور مقامی ماڈل والی علیحدہ نوٹ بکس، کے اپنے تقاضے ہیں۔

## تقاضے

- Python 3.12+
  - **نوٹ**: اگر آپ کے پاس Python3.12 انسٹال نہیں ہے تو اسے انسٹال کریں۔ پھر اپنا venv بنانے کے لیے python3.12 استعمال کریں، تاکہ requirements.txt فائل سے درست ورژنز انسٹال ہوں۔
  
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

- .NET 10+: .NET استعمال کرنے والے کوڈ کے نمونوں کے لیے، یقینی بنائیں کہ آپ نے [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) یا اس کے بعد کا ورژن انسٹال کیا ہے۔ پھر اپنے انسٹال کردہ .NET SDK ورژن کی جانچ کریں:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — توثیق کے لیے درکار ہے۔ یہاں سے انسٹال کریں: [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure سبسکرپشن** — Microsoft Foundry اور Microsoft Foundry Agent Service تک رسائی کے لیے۔
- **Microsoft Foundry پروجیکٹ** — تعینات شدہ ماڈل والا پروجیکٹ (مثلاً، `gpt-5-mini`)۔ دیکھیں [مرحلہ 1](#step-1-create-a-microsoft-foundry-project) نیچے۔

ہم نے اس ریپوزٹری کی جڑ میں ایک `requirements.txt` فائل شامل کی ہے جس میں کوڈ کے نمونے چلانے کے لیے درکار تمام Python پیکیجز موجود ہیں۔

آپ ریپوزٹری کی جڑ میں ٹرمینل سے درج ذیل کمانڈ چلا کر انہیں انسٹال کر سکتے ہیں:

```bash
pip install -r requirements.txt
```

ہم Python ورچوئل ماحول بنانے کی تجویز دیتے ہیں تاکہ عدم مطابقت اور مسائل سے بچا جا سکے۔

## VSCode کی ترتیب

یقینی بنائیں کہ آپ VSCode میں Python کا درست ورژن استعمال کر رہے ہیں۔

![تصویر](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Microsoft Foundry اور Microsoft Foundry Agent Service ترتیب دیں

### مرحلہ 1: Microsoft Foundry پروجیکٹ بنائیں

نوٹ بکس چلانے کے لیے آپ کو تعینات شدہ ماڈل والا Microsoft Foundry **پروجیکٹ** درکار ہے۔ اگر آپ کو پہلے ہی کسی پروجیکٹ تک رسائی حاصل ہے تو مرحلہ 2 پر جائیں۔ بصورتِ دیگر، Microsoft Foundry کے موجودہ تجربے میں پروجیکٹ بنائیں؛ hub کی ضرورت نہیں۔

1. جائیں [ai.azure.com](https://ai.azure.com) اور اپنے Azure اکاؤنٹ سے سائن ان کریں۔
2. منتخب کریں **پروجیکٹ بنائیں** اور پروجیکٹ بنانے کے لیے ہدایات پر عمل کریں۔
3. پروجیکٹ میں جائیں **Build** → **Models**, کو منتخب کریں، پھر معاون ماڈل منتخب کرکے اسے تعینات کریں۔

### مرحلہ 2: اپنے پروجیکٹ کا اینڈپوائنٹ اور ماڈل کی تعیناتی کا نام حاصل کریں

Microsoft Foundry پورٹل میں اپنے پروجیکٹ سے:

- **پروجیکٹ اینڈپوائنٹ** — **Overview** صفحے پر جائیں اور اینڈپوائنٹ URL نقل کریں۔

![پروجیکٹ کنکشن اسٹرنگ](../../../translated_images/ur/project-endpoint.8cf04c9975bbfbf1.webp)

- **ماڈل کی تعیناتی کا نام** — جائیں **Build** → **Models**, پر، اپنا تعینات شدہ ماڈل منتخب کریں اور اس کی تعیناتی کا نام نوٹ کریں۔

### مرحلہ 3: Azure میں سائن ان کریں، اس کے ساتھ `az login`

چلائیں `az login` ٹرمینل میں **اس مشین یا Codespace پر جہاں آپ کا Jupyter kernel چلتا ہے**. مرحلہ 1 والے پروجیکٹ کی سبسکرپشن منتخب کریں۔

#### ذاتی Microsoft اکاؤنٹس

ذاتی Microsoft اکاؤنٹ (مثلاً `@hotmail.com` یا `@outlook.com`) Azure کی مفت یا استعمال کے مطابق ادائیگی والی سبسکرپشن کے ساتھ یہ نوٹ بکس استعمال کر سکتا ہے۔ آپ کو **نہیں** کسی کام یا اسکول کے اکاؤنٹ یا نئے tenant کی ضرورت ہے۔ آپ کی سبسکرپشن پہلے ہی Microsoft Entra tenant سے منسلک ہوتی ہے، جسے اکثر **Default Directory**. کہا جاتا ہے۔ آپ کو پھر بھی دستیاب ماڈل کی تعیناتی اور کوٹے کی ضرورت ہے؛ ماڈل کالز پر لاگت آ سکتی ہے۔

Azure پورٹل میں، اپنی سبسکرپشن والی ڈائریکٹری پر جائیں اور نقل کریں **Microsoft Entra ID → Overview → Tenant ID**. اگر CLI میں پہلے ہی درست سبسکرپشن منتخب ہے تو `az account show --query tenantId -o tsv` وہی ID دیتا ہے۔ نیچے دی گئی جگہ دار قدروں کو بدلیں (زاویہ دار بریکٹس سمیت):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **کیوں؟ `az login`?** یہ نوٹ بکس استعمال کرتے ہیں `AzureCliCredential` اس لیے یہ آپ کی منتخب کردہ CLI شناخت استعمال کرتے ہیں، نہ کہ آپ کے ایڈیٹر میں محفوظ کوئی دوسرا اکاؤنٹ۔ ماڈل API کلید درکار نہیں۔ عموماً آپ **نہیں** بھیجتے `--scope`ہیں: SDK سروس کے لیے ٹوکن طلب کرتا ہے۔ اگر CLI واضح طور پر آپ سے Foundry audience کے لیے دوبارہ سائن ان کرنے کو کہے تو استعمال کریں `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`۔ `https://` کا سابقہ برقرار رکھیں۔

#### سیکھنے والے کو پروجیکٹ تک رسائی دیں

موجودہ تعیناتی کے خلاف یہ نوٹ بکس چلانے کے لیے، استعمال کریں **Foundry User** (جسے پہلے کہا جاتا تھا **Azure AI User**) کے لیے **Foundry پروجیکٹ**, یا اس کے والدین کے وسائل سے وراثت میں ملنے والی مساوی data-plane اجازتیں۔ یہ کردار پروجیکٹ inference اور ایجنٹس بنانے کی معاونت کرتا ہے۔ Azure وسیلے کو دیکھنے یا منظم کرنے کی اجازت بذاتِ خود data-plane تک رسائی نہیں دیتی۔ مرحلہ 1 میں پروجیکٹ بنانا اور ماڈل تعینات کرنا الگ انتظامی کام ہیں۔

پروجیکٹ کے **رسائی کنٹرول (IAM)**, میں کردار دینے سے پہلے سیکھنے والے کی رسائی دیکھیں۔ اگر ضرورت ہو تو اس دائرۂ کار میں کردار تفویض کرنے کی اجازت رکھنے والے کسی شخص سے کہیں (مثلاً **Owner** وہاں) کہ وہ درج ذیل کمانڈ چلائے۔ سیکھنے والے کا **پروجیکٹ کے tenant میں موجود user object ID**, استعمال کریں، ای میل، tenant ID یا subscription ID نہیں۔ سیکھنے والا سائن ان کے بعد اسے حاصل کر سکتا ہے `az ad signed-in-user show --query id -o tsv`۔ پروجیکٹ کا مکمل Azure **resource ID** (جو `/accounts/<account>/projects/<project>`) پر ختم ہوتا ہے، اس کے پورٹل کی خصوصیات سے نقل کریں؛ یہ **نہیں** HTTPS اینڈپوائنٹ ہے۔

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

یہ وہ مستحکم کردار ID ہے جس کی تجویز [Microsoft Learn: Foundry کے لیے کردار پر مبنی رسائی کنٹرول](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)میں دی گئی ہے۔ نئی تفویض کے مؤثر ہونے کے لیے چند منٹ انتظار کریں۔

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

کھولیں `.env` اور یہ دو قدریں پُر کریں:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| متغیر | کہاں ملے گا |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry پورٹل → آپ کا پروجیکٹ → **Overview** صفحہ |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry پورٹل → **Build** → **Models** → آپ کے تعینات شدہ ماڈل کی تعیناتی کا نام |
| `AZURE_TENANT_ID` (اختیاری) | ٹوکن کی درخواستوں کو پروجیکٹ کی ڈائریکٹری تک محدود کرنے کے لیے مرحلہ 3 والی tenant ID درج کریں۔ فعال CLI ڈائریکٹری استعمال کرنے کے لیے اسے خالی چھوڑ دیں۔ |

زیادہ تر اسباق کے لیے بس اتنا ہی کافی ہے! نوٹ بکس آپ کے `az login` سیشن کے ذریعے خودکار طور پر توثیق کریں گے۔

### مرحلہ 5: Python Dependencies انسٹال کریں

```bash
pip install -r requirements.txt
```

اسے پہلے بنائے گئے ورچوئل ماحول میں چلائیں، پھر اس ماحول کو نوٹ بک کے Jupyter kernel کے طور پر منتخب کریں۔

### اپنی ترتیب کی تصدیق کریں

- [ ] چلائیں `az account show` kernel کے ماحول میں۔ جانچیں کہ `tenantId` اور سبسکرپشن `id` Azure پورٹل میں Foundry پروجیکٹ کے لیے دکھائی گئی ڈائریکٹری اور سبسکرپشن سے میل کھاتے ہیں۔
- [ ] چلائیں `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`۔ ٹائم اسٹیمپ کا مطلب ہے کہ Entra نے Foundry ٹوکن جاری کیا؛ یہ استفسار خود ٹوکن دکھائے بغیر اس کی جانچ کرتا ہے۔ یہ **نہیں** پروجیکٹ کی اجازتوں کی جانچ کرتا۔
- [ ] اس سبسکرپشن کا Foundry وسیلہ اور پروجیکٹ کھولیں۔ اس کا **Overview → Project endpoint** اپنے `AZURE_AI_PROJECT_ENDPOINT` میں موجود `.env`سے ملائیں، بشمول اکاؤنٹ کا ہوسٹ نام اور `/api/projects/<project-name>`۔ اسی پروجیکٹ میں تعیناتی کے نام کی جانچ کریں۔ صرف URL سے سبسکرپشن یا tenant کی شناخت نہیں ہوتی۔
- [ ] کے بعد `az login`, `az account set` یا کسی `.env` ترمیم کے بعد، Jupyter kernel دوبارہ شروع کریں، پھر نوٹ بک کو پہلے سیل سے چلائیں۔ ابتدائی جانچ ترتیب اور ٹوکن کے حصول کی تصدیق کرتی ہے؛ ایجنٹ کا پہلا اجرا سروس تک رسائی جانچتا ہے۔ مدد مانگتے وقت ٹوکن یا غیر مخفی اکاؤنٹ کی معلومات شیئر نہ کریں۔

## اختیاری ترتیب: Foundry IQ (Azure AI Search؛ اسباق 5 اور 16)

اسباق 5 اور 16 میں پہلے سے **میموری میں موجود علمی بنیاد** استعمال ہوتی ہے۔ سبق 5 کبھی بھی Search سروس سے رابطہ نہیں کرتا۔ سبق 16 موجودہ انڈیکس پر تبھی جاتا ہے جب **دونوں** `AZURE_SEARCH_SERVICE_ENDPOINT` اور `AZURE_SEARCH_API_KEY` موجود ہوں۔ یہ صرف انڈیکس سے استفسار کرتا ہے، اس لیے استعمال کریں **query key**, نہ کہ ایڈمن کلید۔ دیکھیں [سبق 16 کے تقاضے](../16-deploying-scalable-agents/README.md#prerequisites) انڈیکس کے فیلڈز کے لیے۔

ذیل کے RBAC مراحل الگ انڈیکس بنانے کی رہنمائی اور آپ کے اپنے کوڈ پر لاگو ہوتے ہیں۔ سبق کی نوٹ بکس کے لیے انہیں چھوڑ دیں؛ یہ سبق 16 میں keyless Search فعال نہیں کرتے۔

1. **کردار پر مبنی رسائی فعال کریں** اپنی search سروس پر:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **اپنے لیے مطلوبہ کردار تفویض کریں** (تخلیق/انڈیکس لوڈ کرنے اور استفسار کرنے کے):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **اینڈپوائنٹ شامل کریں** اپنی `.env` فائل میں:

| متغیر | کہاں ملے گا |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure پورٹل → آپ کا **Azure AI Search** وسیلا → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | اختیاری سبق 16 انٹیگریشن کے لیے: Azure پورٹل → آپ کی search سروس → **Settings** → **Keys** → **Manage query keys** |

> **کلید کے بغیر کیوں؟?** ایڈمن کلیدیں آپ کی search سروس کو مکمل تحریری رسائی دیتی ہیں اور `.env` فائلوں کے ذریعے افشا ہو سکتی ہیں۔ RBAC کے ساتھ، آپ کی `az login` شناخت اس کے بجائے استعمال ہوتی ہے — وہی keyless Entra ID طریقہ جو کورس کی نوٹ بکس استعمال کرتی ہیں (کے ذریعے `AzureCliCredential` / `DefaultAzureCredential`)۔ دیکھیں [کردار استعمال کرتے ہوئے Azure AI Search سے جڑیں](https://learn.microsoft.com/azure/search/search-security-rbac).

مکمل انڈیکس بنانے کے نمونوں کے لیے [Azure AI Search کی ترتیب کی رہنمائی](./AzureSearch.md) دیکھیں، جس میں Python اور .NET کے نمونے شامل ہیں۔

## ایسی نوٹ بکس کے لیے اضافی ترتیب جو Azure OpenAI کو براہِ راست کال کرتی ہیں۔

سبق 2 میں Azure OpenAI والا نمونہ اور سبق 6 کی سسٹم پیغام والی نوٹ بک براہِ راست **Azure OpenAI** کال کرتے ہیں، Foundry پروجیکٹ کے ذریعے نہیں۔ درج ذیل متغیرات صرف ان نمونوں کے لیے سیٹ کریں جو انہیں استعمال کرتے ہیں؛ ان کی ضرورت نہیں ہے `*-python-agent-framework.ipynb`.

| متغیر | یہ کہاں ملے گا |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure پورٹل → اپنا **Azure OpenAI** وسیلہ → **Keys and Endpoint** → Endpoint (مثلاً `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | آپ کے تعینات کردہ ماڈل کا نام (مثلاً `gpt-5-mini`) جو Responses API کو سپورٹ کرتا ہو |
| `AZURE_OPENAI_API_KEY` | اختیاری — صرف اس صورت میں جب آپ `az login` / Entra ID |

> Responses API مستحکم `/openai/v1/` اینڈپوائنٹ استعمال کرتی ہے، اس لیے `api-version` کی ضرورت نہیں ہے۔ سائن اِن کریں `az login` تاکہ بغیر کلید کے Entra ID توثیق استعمال کر سکیں۔

## متبادل فراہم کنندہ: MiniMax (OpenAI سے مطابقت رکھنے والا)

[MiniMax](https://platform.minimaxi.com/) بڑے سیاق و سباق والے ماڈل فراہم کرتا ہے (204K ٹوکنز تک) OpenAI سے مطابقت رکھنے والی API کے ذریعے۔ چونکہ Microsoft Agent Framework کا `OpenAIChatClient` کسی بھی OpenAI سے مطابقت رکھنے والے اینڈپوائنٹ کے ساتھ کام کرتا ہے، اس لیے آپ ان اسباق میں MiniMax کو براہِ راست متبادل کے طور پر استعمال کر سکتے ہیں جو `OpenAIChatClient`.

یہ متغیرات اپنی `.env` فائل میں شامل کریں:

| متغیر | یہ کہاں ملے گا |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax پلیٹ فارم](https://platform.minimaxi.com/) → API کیز |
| `MINIMAX_BASE_URL` | استعمال کریں `https://api.minimax.io/v1` (طے شدہ قدر) |
| `MINIMAX_MODEL_ID` | استعمال کیے جانے والے ماڈل کا نام (مثلاً، `MiniMax-M3`) |

**مثالی ماڈل**: `MiniMax-M3` (تجویز کردہ), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (زیادہ تیز جوابات)۔ ماڈل کے نام اور دستیابی وقت کے ساتھ تبدیل ہو سکتے ہیں، اور کسی خاص ماڈل تک رسائی آپ کے اکاؤنٹ پر منحصر ہو سکتی ہے۔

وہ کوڈ نمونے جو `OpenAIChatClient` (مثلاً، سبق 14 کا ہوٹل بکنگ ورک فلو) استعمال کرتے ہیں، آپ کی MiniMax کی ترتیبات خودکار طور پر دریافت اور استعمال کریں گے، جب `MINIMAX_API_KEY` سیٹ ہو۔

## متبادل فراہم کنندہ: Novita AI (OpenAI سے مطابقت رکھنے والا)

[Novita AI](https://novita.ai/llm-api) اوپن سورس اور جدید ترین LLMs کے لیے OpenAI سے مطابقت رکھنے والی API فراہم کرتا ہے (DeepSeek، Llama، Qwen، اور مزید)۔ چونکہ Microsoft Agent Framework کا `OpenAIChatClient` کسی بھی OpenAI سے مطابقت رکھنے والے اینڈپوائنٹ کے ساتھ کام کرتا ہے، اس لیے آپ Novita AI کو Azure OpenAI یا OpenAI کے براہِ راست متبادل کے طور پر استعمال کر سکتے ہیں۔

یہ متغیرات اپنی `.env` فائل میں شامل کریں:

| متغیر | یہ کہاں ملے گا |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI ڈیش بورڈ](https://novita.ai/settings/key-management) → API کیز |
| `NOVITA_BASE_URL` | استعمال کریں `https://api.novita.ai/openai/v1` (طے شدہ قدر) |
| `NOVITA_MODEL_ID` | استعمال کیے جانے والے ماڈل کا نام (مثلاً، `moonshotai/kimi-k3`) |

**مثالی ماڈل**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`۔ Novita AI بہت سے دوسرے اوپن سورس ماڈل خاندان بھی ہوسٹ کرتا ہے (Llama، Qwen، GLM، اور مزید) — موجودہ دستیاب ماڈلز اور ان کی ماڈل IDs کی فہرست کے لیے [Novita AI ماڈل لائبریری](https://novita.ai/llm-api) دیکھیں۔

موجودہ نمونے خودکار طور پر `NOVITA_*` متغیرات استعمال نہیں کرتے۔ Novita AI استعمال کرنے کے لیے، چلائے جانے والے نمونے میں `OpenAIChatClient` بناتے وقت یہ اقدار واضح طور پر فراہم کریں۔

## متبادل فراہم کنندہ: Foundry Local (ماڈلز آلے پر چلائیں)

[Foundry Local](https://foundrylocal.ai) ایک ہلکا پھلکا رن ٹائم ہے جو زبان کے ماڈلز ڈاؤن لوڈ، ان کا انتظام اور انہیں فراہم کرتا ہے **مکمل طور پر آپ کے اپنے کمپیوٹر پر** OpenAI سے مطابقت رکھنے والی API کے ذریعے — کلاؤڈ کی ضرورت نہیں۔

چونکہ Microsoft Agent Framework کا `OpenAIChatClient` کسی بھی OpenAI سے مطابقت رکھنے والے اینڈپوائنٹ کے ساتھ کام کرتا ہے، اس لیے Foundry Local Azure OpenAI کا براہِ راست مقامی متبادل ہے۔

**1. Foundry Local انسٹال کریں**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. ماڈل ڈاؤن لوڈ کر کے چلائیں** (اس سے مقامی سروس بھی شروع ہو جاتی ہے):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Python SDK انسٹال کریں** جو ماڈل لوڈ کرنے اور مقامی اینڈپوائنٹ شروع کرنے کے لیے استعمال ہوتا ہے:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Microsoft Agent Framework کو اپنے مقامی ماڈل کی طرف بھیجیں:**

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

> **نوٹ:** Foundry Local، OpenAI سے مطابقت رکھنے والا **Chat Completions** اینڈپوائنٹ فراہم کرتا ہے۔ اسے مقامی ڈیولپمنٹ اور آف لائن حالات میں استعمال کریں۔ مکمل **Responses API** خصوصیات کے لیے (مثلاً، حالت برقرار رکھنے والی گفتگوئیں)، Azure OpenAI یا Microsoft Foundry پروجیکٹ استعمال کریں۔

## سبق 8 کے لیے اضافی سیٹ اپ (Bing گراؤنڈنگ ورک فلو)

سبق 8 میں مشروط ورک فلو کا نمونہ **Bing Search کے ذریعے گراؤنڈنگ**. استعمال کرتا ہے۔ اس کے لیے ایک الگ، بامعاوضہ Bing وسیلہ درکار ہے جو آپ کے Foundry پروجیکٹ سے منسلک ہو، نیز ایسا ماڈل تعینات ہونا چاہیے جو اس ٹول کو سپورٹ کرتا ہو۔ کسی پروجیکٹ کے منتظم سے کہیں کہ وہ وسیلہ فراہم کر کے منسلک کرے؛ روزمرہ نوٹ بک استعمال کرنے والوں کو صرف موجودہ پروجیکٹ کنکشن استعمال کرنے کی اجازت درکار ہے۔ موجودہ سیٹ اپ کے مراحل کے لیے دیکھیں [Bing Search ٹولز کے ساتھ گراؤنڈنگ ایجنٹس](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) ۔

اگر آپ نمونہ چلانے کا ارادہ رکھتے ہیں تو یہ متغیر `.env` میں سیٹ کریں:

| متغیر | یہ کہاں ملے گا |
|----------|-----------------|
| `BING_CONNECTION_ID` | اپنے Foundry پروجیکٹ میں، کھولیں **Connections**, Bing Search کنکشن منتخب کریں، اور اس کا مکمل پروجیکٹ کنکشن ID نقل کریں۔ دیکھیں [Bing Search سیٹ اپ گائیڈ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## مسائل کا حل

### ”ٹیننٹ کے خلاف توثیق ناکام ہوئی“ یا AADSTS کی خرابیاں

پروجیکٹ کی ڈائریکٹری چیک کریں، پھر چلائیں `az login --tenant "<tenant-id>"` اور اس کی سبسکرپشن دوبارہ منتخب کریں۔ اگر آپ نے `AZURE_TENANT_ID`سیٹ کیا ہے، تو اس کا مماثل ہونا ضروری ہے۔ کسی بھی انٹرایکٹو MFA یا اجازت کے پیغام کو مکمل کریں۔ اگر خرابی برقرار رہے تو تشخیص کے لیے مخصوص AADSTS کوڈ استعمال کریں؛ نئی ڈائریکٹری بنانے سے موجودہ پروجیکٹ تک رسائی نہیں ملتی۔

### 401 یا 403 PermissionDenied

ایک **401** عموماً اس کا مطلب ہے کہ سروس نے ٹوکن قبول نہیں کیا: سائن اِن، ٹیننٹ، پروجیکٹ اینڈپوائنٹ اور ٹوکن آڈینس چیک کریں [اپنی سیٹ اپ کی تصدیق کریں](#verify-your-setup)۔ **403** ٹوکن کامیابی سے حاصل ہونے کے بعد عموماً اس کا مطلب ہوتا ہے کہ سائن اِن شدہ پرنسپل کے پاس اس پروجیکٹ پر **Foundry User** کا کردار موجود نہیں۔ دوبارہ کوشش کرنے سے پہلے مؤثر اسائنمنٹ، دائرۂ کار اور اس کے نافذ ہونے کا وقت چیک کریں۔ Azure OpenAI ماڈل کو براہِ راست کامیابی سے کال کرنا Foundry Agent Service تک رسائی کا ثبوت نہیں ہے۔

### ٹرمینل کام کرتا ہے لیکن نوٹ بک نہیں

VS Code میں، استعمال کریں **کرنل منتخب کریں** تاکہ وہ Python ماحول منتخب ہو جہاں آپ نے `requirements.txt`انسٹال کیا ہے۔ اگر یقین نہ ہو تو نوٹ بک میں `import sys; print(sys.executable)` چیک کریں۔ مقامی ٹرمینل، ریموٹ کرنل اور Codespace میں ہر ایک کے CLI سیشن مختلف ہو سکتے ہیں۔ جہاں کرنل چل رہا ہو وہاں سائن اِن کریں، پرانے شیل متغیرات چیک کریں جو `.env`کی جگہ لے رہے ہوں، کرنل دوبارہ شروع کریں اور پہلے سیل سے دوبارہ چلائیں۔ `az account show`؛ VS Code کا Azure اکاؤنٹ اس سے مختلف ہو سکتا ہے۔ یہ نوٹ بکس جان بوجھ کر مؤخر الذکر استعمال کرتی ہیں۔

اگر کوئی دوسرا نمونہ `DefaultAzureCredential`, [اس کی اسناد کی زنجیر](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) استعمال کرتا ہے، تو وہ CLI سے پہلے ماحول میں ترتیب دیے گئے سروس پرنسپل، مینیجڈ آئیڈینٹیٹی یا VS Code میں محفوظ آئیڈینٹیٹی کو منتخب کر سکتی ہے۔ چیک کریں کہ کس آئیڈینٹیٹی کے پاس پروجیکٹ کا کردار ہے۔ مقامی CLI پر مبنی مشق کے لیے، غیر مطلوبہ آئیڈینٹیٹی کو اجازتیں دینے کے بجائے `AzureCliCredential` استعمال کریں۔

### Windows پر سائن اِن ونڈو ناکام ہو جاتی ہے یا ریموٹ طور پر نہیں کھل سکتی

Windows Web Account Manager (WAM) کی خرابی کی صورت میں، براؤزر سے سائن اِن کرنے کی کوشش کریں: چلائیں `az config set core.enable_broker_on_windows=false`، پھر `az login --tenant "<tenant-id>"`۔ WAM بحال کرنے کے لیے اختیار واپس `true` پر سیٹ کریں۔ Codespaces، SSH یا کسی اور ایسے ماحول میں جہاں براؤزر موجود نہ ہو، ریموٹ ٹرمینل میں `az login --tenant "<tenant-id>" --use-device-code` **چلائیں** اور اس کی ہدایات پر عمل کریں۔ دیکھیں [Azure CLI کے ذریعے انٹرایکٹو سائن اِن](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### macOS پر SSL سرٹیفکیٹ کی توثیق میں خرابیاں

اگر آپ macOS استعمال کر رہے ہیں اور اس جیسی خرابی کا سامنا ہو:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

یہ macOS پر Python کا ایک معروف مسئلہ ہے، جس میں نظام کے SSL سرٹیفکیٹس خودکار طور پر قابلِ اعتماد قرار نہیں پاتے۔ درج ذیل حل ترتیب سے آزمائیں:

**اختیار 1: Python کی Install Certificates اسکرپٹ چلائیں (تجویز کردہ)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**اختیار 2: انسٹال کریں اور استعمال کریں `truststore`**

```bash
pip install truststore
```

پھر نیٹ ورک کی کوئی کال کرنے سے پہلے اپنی نوٹ بک یا اسکرپٹ کے شروع میں درج ذیل شامل کریں:

```python
import truststore
truststore.inject_into_ssl()
```

## کہیں پھنس گئے؟

اگر اس سیٹ اپ کو چلانے میں کوئی مسئلہ پیش آئے تو ہمارے <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> میں آئیں یا <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">مسئلہ درج کریں</a>.

## اگلا سبق

اب آپ اس کورس کا کوڈ چلانے کے لیے تیار ہیں۔ AI ایجنٹس کی دنیا کے بارے میں مزید سیکھنے کا لطف اٹھائیں! 

[AI ایجنٹس اور ایجنٹ کے استعمال کے معاملات کا تعارف](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->