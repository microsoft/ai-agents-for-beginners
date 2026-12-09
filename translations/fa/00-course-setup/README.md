# راه‌اندازی دوره

## مقدمه

در این درس نحوهٔ اجرای نمونه‌کدهای این دوره را بررسی می‌کنیم.

## به دیگر یادگیرندگان بپیوندید و کمک بگیرید

پیش از شروع به کلون کردن مخزن خود، به [کانال Discord دورهٔ AI Agents For Beginners](https://aka.ms/ai-agents/discord) بپیوندید تا برای راه‌اندازی کمک بگیرید، پرسش‌هایتان دربارهٔ دوره را مطرح کنید یا با دیگر یادگیرندگان ارتباط برقرار کنید.

## کلون یا فورک کردن این مخزن

برای شروع، مخزن GitHub را کلون یا فورک کنید. با این کار نسخه‌ای از محتوای دوره در اختیار شما قرار می‌گیرد تا بتوانید کد را اجرا، آزمایش و ویرایش کنید!

برای این کار، روی پیوند <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">فورک کردن مخزن</a>

اکنون باید نسخهٔ فورک‌شدهٔ خودتان از این دوره را در پیوند زیر داشته باشید:

![مخزن فورک‌شده](../../../translated_images/fa/forked-repo.33f27ca1901baa6a.webp)

### کلون کم‌عمق (پیشنهادشده برای کارگاه / Codespaces)

  >مخزن کامل می‌تواند حجیم باشد (~۳ گیگابایت) وقتی کل تاریخچه و همهٔ فایل‌ها را دانلود می‌کنید. اگر فقط در کارگاه شرکت می‌کنید یا به چند پوشهٔ درس نیاز دارید، کلون کم‌عمق (یا کلون تنک) حجم بسیار کمتری دانلود می‌کند.

#### کلون کم‌عمق سریع — تاریخچهٔ حداقلی، همهٔ فایل‌ها

جایگزین کنید `<your-username>` در دستورهای زیر با نشانی URL فورک خودتان (یا در صورت تمایل با نشانی URL بالادستی).

برای کلون کردن فقط جدیدترین تاریخچهٔ commit (دانلود کم‌حجم):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

برای کلون کردن یک شاخهٔ مشخص:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### کلون (تنک) — حداقل blobها + فقط پوشه‌های انتخاب‌شده

این روش از کلون جزئی و sparse-checkout استفاده می‌کند (به Git 2.25 یا جدیدتر نیاز دارد؛ استفاده از نسخهٔ جدید Git با پشتیبانی از کلون جزئی توصیه می‌شود):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

به پوشهٔ مخزن بروید:

```bash
cd ai-agents-for-beginners
```

سپس پوشه‌هایی را که می‌خواهید مشخص کنید (نمونهٔ زیر دو پوشه را نشان می‌دهد):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

پس از کلون کردن و بررسی فایل‌ها، اگر فقط به فایل‌ها نیاز دارید و می‌خواهید فضا آزاد کنید (بدون تاریخچهٔ git)، فرادادهٔ مخزن را حذف کنید (💀غیرقابل‌بازگشت — همهٔ قابلیت‌های Git را از دست می‌دهید):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### استفاده از GitHub Codespaces (برای جلوگیری از دانلودهای حجیم روی رایانهٔ محلی توصیه می‌شود)

- از طریق [رابط کاربری GitHub](https://github.com/codespaces).  

- در ترمینال Codespace تازه‌ساخته‌شده، یکی از دستورهای کلون کم‌عمق یا/تنک بالا را اجرا کنید تا فقط پوشه‌های درس موردنیازتان به فضای کاری Codespace منتقل شوند.
- اختیاری: پس از کلون کردن در Codespaces، برای آزاد کردن فضای بیشتر .git را حذف کنید (دستورهای حذف را در بالا ببینید).
- توجه: اگر ترجیح می‌دهید مخزن را مستقیماً در Codespaces باز کنید (بدون کلون اضافی)، توجه داشته باشید که Codespaces محیط devcontainer را ایجاد می‌کند و ممکن است همچنان منابعی بیش از نیازتان فراهم کند.

#### نکته‌ها

- اگر می‌خواهید ویرایش و commit کنید، همیشه نشانی URL کلون را با نشانی فورک خودتان جایگزین کنید./commit کنید.
- اگر بعداً به تاریخچه یا فایل‌های بیشتری نیاز داشتید، می‌توانید آن‌ها را دریافت کنید یا sparse-checkout را طوری تغییر دهید که پوشه‌های بیشتری را دربر بگیرد.

## اجرای کد

این دوره مجموعه‌ای از Jupyter Notebookها را ارائه می‌دهد که می‌توانید برای کسب تجربهٔ عملی در ساخت عامل‌های هوش مصنوعی اجرا کنید.

Notebookهای Foundry از **Microsoft Agent Framework (MAF)**. `FoundryChatClient` درخواست‌ها را به **Responses API در پروژهٔ Foundry شما ارسال می‌کند**. عامل و ابزارهای Python آن در kernel اجرا می‌شوند؛ فراخوانی `as_agent()` عامل میزبانی‌شده‌ای منتشر نمی‌کند.

دستورهای زیر برای `*-python-agent-framework.ipynb` Notebookها کاربرد دارند. سایر نمونه‌های Python، از جمله Notebookهای جداگانهٔ Azure OpenAI و مدل‌های محلی، پیش‌نیازهای مخصوص به خود را دارند.

## پیش‌نیازها

- Python 3.12+
  - **توجه**: اگر Python3.12 را نصب نکرده‌اید، حتماً آن را نصب کنید. سپس venv خود را با استفاده از python3.12 ایجاد کنید تا نسخه‌های درست از فایل requirements.txt نصب شوند.
  
    >نمونه

    ایجاد پوشهٔ محیط مجازی Python:

    ```bash
    python -m venv venv
    ```

    سپس محیط venv را برای این مورد فعال کنید:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: برای نمونه‌کدهای استفاده‌کننده از .NET، مطمئن شوید که [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) یا نسخه‌ای جدیدتر را نصب کرده‌اید. سپس نسخهٔ نصب‌شدهٔ .NET SDK را بررسی کنید:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — برای احراز هویت لازم است. از [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **اشتراک Azure** — برای دسترسی به Microsoft Foundry و Microsoft Foundry Agent Service.
- **پروژهٔ Microsoft Foundry** — پروژه‌ای با مدل مستقرشده (برای نمونه، `gpt-5-mini`). به [مرحلهٔ ۱](#step-1-create-a-microsoft-foundry-project) در ادامه مراجعه کنید.

یک فایل `requirements.txt` در ریشهٔ این مخزن قرار داده‌ایم که همهٔ بسته‌های Python موردنیاز برای اجرای نمونه‌کدها را دربر دارد.

می‌توانید آن‌ها را با اجرای دستور زیر در ترمینال، از ریشهٔ مخزن، نصب کنید:

```bash
pip install -r requirements.txt
```

توصیه می‌کنیم برای جلوگیری از تداخل و مشکل، یک محیط مجازی Python ایجاد کنید.

## راه‌اندازی VSCode

مطمئن شوید در VSCode از نسخهٔ درست Python استفاده می‌کنید.

![تصویر](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## راه‌اندازی Microsoft Foundry و Microsoft Foundry Agent Service

### مرحلهٔ ۱: ایجاد پروژهٔ Microsoft Foundry

برای اجرای Notebookها به یک **پروژهٔ Microsoft Foundry** با مدلی مستقرشده نیاز دارید. اگر از قبل به چنین پروژه‌ای دسترسی دارید، به مرحلهٔ ۲ بروید. در غیر این صورت، پروژه را در تجربهٔ فعلی Microsoft Foundry ایجاد کنید؛ نیازی به hub نیست.

1. به [ai.azure.com](https://ai.azure.com) بروید و با حساب Azure خود وارد شوید.
2. گزینهٔ **Create project** را انتخاب کنید و برای ایجاد پروژه، دستورالعمل‌ها را دنبال کنید.
3. در پروژه، به **Build** → **Models**, بروید، یک مدل پشتیبانی‌شده انتخاب و آن را مستقر کنید.

### مرحلهٔ ۲: دریافت نقطهٔ پایانی پروژه و نام استقرار مدل

در پورتال Microsoft Foundry، از داخل پروژه‌تان:

- **نقطهٔ پایانی پروژه** — به صفحهٔ **Overview** بروید و نشانی URL نقطهٔ پایانی را کپی کنید.

![رشتهٔ اتصال پروژه](../../../translated_images/fa/project-endpoint.8cf04c9975bbfbf1.webp)

- **نام استقرار مدل** — به **Build** → **Models**, بروید، مدل مستقرشده‌تان را انتخاب کنید و نام استقرار آن را یادداشت کنید.

### مرحلهٔ ۳: ورود به Azure با `az login`

را در ترمینالی اجرا کنید `az login` روی دستگاه یا در Codespace **که kernel مربوط به Jupyter شما را اجرا می‌کند**. اشتراکی را انتخاب کنید که پروژهٔ مرحلهٔ ۱ در آن قرار دارد.

#### حساب‌های شخصی Microsoft

با یک حساب شخصی Microsoft (مانند `@hotmail.com` یا `@outlook.com`) که دارای اشتراک رایگان Azure یا اشتراک پرداخت بر اساس مصرف باشد، می‌توان از این Notebookها استفاده کرد. شما **نیاز** به حساب کاری یا تحصیلی یا tenant جدید ندارید. اشتراک شما از قبل به یک tenant در Microsoft Entra مرتبط است که اغلب با نام **Default Directory**. شناخته می‌شود. همچنان به استقرار مدل و سهمیهٔ در دسترس نیاز دارید؛ فراخوانی‌های مدل ممکن است هزینه داشته باشند.

در پورتال Azure، به دایرکتوری حاوی اشتراک خود بروید و این مورد را کپی کنید: **Microsoft Entra ID → Overview → Tenant ID**. اگر اشتراک درست از قبل در CLI انتخاب شده باشد، `az account show --query tenantId -o tsv` همان شناسه را برمی‌گرداند. جای‌نگهدارهای زیر را جایگزین کنید (از جمله علامت‌های زاویه‌دار):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **چرا؟ `az login`?** این Notebookها از `AzureCliCredential` استفاده می‌کنند؛ بنابراین از هویت CLI انتخاب‌شدهٔ شما استفاده می‌کنند، نه حساب دیگری که در ویرایشگرتان ذخیره شده باشد. به کلید API مدل نیازی نیست. معمولاً **نیازی نیست** را ارسال کنید `--scope`: SDK برای سرویس توکن درخواست می‌کند. اگر CLI صراحتاً از شما بخواهد برای مخاطب Foundry دوباره وارد شوید، از `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`استفاده کنید. پیشوند `https://` را حفظ کنید.

#### به یادگیرنده دسترسی به پروژه بدهید

برای اجرای این Notebookها در برابر یک استقرار موجود، از نقش **Foundry User** (که پیش‌تر **Azure AI User**) نام داشت، در **پروژهٔ Foundry**, یا مجوزهای معادل data-plane که از منبع والد به ارث رسیده‌اند استفاده کنید. این نقش از استنتاج پروژه و ساخت عامل پشتیبانی می‌کند. اجازهٔ مشاهده یا مدیریت منبع Azure به‌تنهایی دسترسی data-plane نمی‌دهد. ایجاد پروژه و استقرار مدل در مرحلهٔ ۱، کارهای مدیریتی جداگانه‌ای هستند.

در بخش **Access control (IAM)**, پیش از افزودن نقش، دسترسی یادگیرنده را بررسی کنید. در صورت نیاز، از فردی که اجازهٔ تخصیص نقش در آن محدوده را دارد بخواهید (برای نمونه، یک **Owner** در همان محدوده) دستور زیر را اجرا کند. از **شناسهٔ شیء کاربر در tenant پروژه**, یادگیرنده استفاده کنید، نه ایمیل، شناسهٔ tenant یا شناسهٔ اشتراک او. یادگیرنده می‌تواند پس از ورود با اجرای `az ad signed-in-user show --query id -o tsv`آن را دریافت کند. شناسهٔ کامل منبع Azure پروژه را کپی کنید **شناسهٔ منبع** (که به `/accounts/<account>/projects/<project>`) ختم می‌شود و در ویژگی‌های پورتال آن قرار دارد؛ این **نقطهٔ پایانی HTTPS** نیست.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

این شناسهٔ نقش پایدار در [Microsoft Learn: کنترل دسترسی مبتنی بر نقش برای Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)توصیه شده است. چند دقیقه برای اعمال شدن تخصیص جدید زمان بگذارید.

### مرحلهٔ ۴: ایجاد فایل `.env` شما

فایل نمونه را کپی کنید:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

را باز کنید `.env` و این دو مقدار را وارد کنید:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| متغیر | از کجا پیدایش کنید |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | پورتال Foundry → پروژهٔ شما → **Overview** صفحه |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | پورتال Foundry → **Build** → **Models** → نام استقرار مدل مستقرشدهٔ شما |
| `AZURE_TENANT_ID` (اختیاری) | برای محدود کردن درخواست‌های توکن به دایرکتوری پروژه، شناسهٔ tenant مرحلهٔ ۳ را وارد کنید. برای استفاده از دایرکتوری فعال CLI، آن را خالی بگذارید. |

برای بیشتر درس‌ها همین کافی است! Notebookها به‌طور خودکار از طریق نشست `az login` شما احراز هویت می‌کنند.

### مرحلهٔ ۵: نصب وابستگی‌های Python

```bash
pip install -r requirements.txt
```

این دستور را در محیط مجازی‌ای که پیش‌تر ایجاد کردید اجرا کنید، سپس آن محیط را به‌عنوان kernel مربوط به Jupyter Notebook انتخاب کنید.

### بررسی راه‌اندازی

- [ ] را در محیط kernel اجرا کنید. موارد `az account show` و اشتراک `tenantId` را با دایرکتوری و اشتراکی که برای پروژهٔ Foundry در پورتال Azure نشان داده شده است مقایسه کنید. `id` را بررسی کنید.
- [ ] را اجرا کنید. `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`وجود مهر زمانی یعنی Entra یک توکن Foundry صادر کرده است؛ این پرس‌وجو از چاپ خود توکن جلوگیری می‌کند. این کار **آزمایش** مجوزهای پروژه نیست.
- [ ] منبع Foundry و پروژهٔ مربوط به آن اشتراک را باز کنید. مورد **Overview → Project endpoint** را با `AZURE_AI_PROJECT_ENDPOINT` در `.env`خود، از جمله نام میزبان حساب و `/api/projects/<project-name>`مقایسه کنید. نام استقرار را در همان پروژه بررسی کنید. نشانی URL به‌تنهایی اشتراک یا tenant را مشخص نمی‌کند.
- [ ] پس از `az login`, `az account set` یا ویرایش یک `.env` ، kernel مربوط به Jupyter را راه‌اندازی مجدد کنید و سپس Notebook را از نخستین سلول اجرا کنید. بررسی‌های اولیه پیکربندی و دریافت توکن را می‌سنجند؛ نخستین اجرای عامل دسترسی به سرویس را بررسی می‌کند. هنگام درخواست کمک، توکن‌ها یا خروجی حسابِ بدون حذف اطلاعات حساس را به اشتراک نگذارید.

## راه‌اندازی اختیاری: Foundry IQ (Azure AI Search؛ درس‌های ۵ و ۱۶)

درس‌های ۵ و ۱۶ به‌طور پیش‌فرض از یک **پایگاه دانش درون‌حافظه‌ای** استفاده می‌کنند. درس ۵ هرگز به سرویس Search متصل نمی‌شود. درس ۱۶ فقط زمانی از یک شاخص موجود استفاده می‌کند که **هر دو** `AZURE_SEARCH_SERVICE_ENDPOINT` و `AZURE_SEARCH_API_KEY` تنظیم شده باشند. این درس فقط شاخص را پرس‌وجو می‌کند؛ بنابراین از یک **کلید پرس‌وجو**, استفاده کنید، نه کلید مدیریتی. پیش‌نیازهای [درس ۱۶](../16-deploying-scalable-agents/README.md#prerequisites) را برای فیلدهای شاخص ببینید.

مراحل RBAC زیر برای راهنمای جداگانهٔ ایجاد شاخص و کد خودتان کاربرد دارند. برای Notebookهای درس از آن‌ها صرف‌نظر کنید؛ این مراحل دسترسی بدون کلید به Search را در درس ۱۶ فعال نمی‌کنند.

1. **فعال‌سازی دسترسی مبتنی بر نقش** در سرویس جست‌وجویتان:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **تخصیص نقش‌های لازم به خودتان** (ایجاد/و بارگذاری شاخص‌ها و پرس‌وجو):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **نقطهٔ پایانی را اضافه کنید** به فایل `.env` خود:

| متغیر | از کجا پیدایش کنید |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | پورتال Azure → منبع **Azure AI Search** شما → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | برای یکپارچه‌سازی اختیاری درس ۱۶: پورتال Azure → سرویس جست‌وجوی شما → **Settings** → **Keys** → **Manage query keys** |

> **چرا بدون کلید؟?** کلیدهای مدیریتی دسترسی کامل نوشتن به سرویس جست‌وجوی شما می‌دهند و ممکن است از طریق فایل‌های `.env` نشت کنند. با RBAC، به‌جای آن از هویت `az login` شما استفاده می‌شود — همان الگوی Entra ID بدون کلید که Notebookهای دوره به کار می‌برند (از طریق `AzureCliCredential` / `DefaultAzureCredential`). به [اتصال به Azure AI Search با استفاده از نقش‌ها](https://learn.microsoft.com/azure/search/search-security-rbac).

مراجعه کنید. برای نمونه‌های کامل ایجاد شاخص در Python و .NET، [راهنمای راه‌اندازی Azure AI Search](./AzureSearch.md) را ببینید.

## راه‌اندازی بیشتر برای Notebookهایی که مستقیماً Azure OpenAI را فراخوانی می‌کنند

گونهٔ **Azure OpenAI** در درس ۲ و دفترچهٔ پیام سیستمی در درس ۶ مستقیماً فراخوانی می‌کند، نه از طریق یک پروژهٔ Foundry. متغیرهای زیر را فقط برای نمونه‌هایی تنظیم کنید که از آن‌ها استفاده می‌کنند؛ برای `*-python-agent-framework.ipynb`.

| متغیر | از کجا پیدایش کنید |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | در پورتال Azure → منبع **Azure OpenAI** → **کلیدها و نقطهٔ پایانی** → نقطهٔ پایانی (برای مثال `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | نام مدل مستقرشدهٔ شما (برای مثال `gpt-5-mini`) که از Responses API پشتیبانی کند |
| `AZURE_OPENAI_API_KEY` | اختیاری — فقط اگر به‌جای `az login` / Entra ID |

> Responses API از نقطهٔ پایانی پایدار `/openai/v1/` استفاده می‌کند، بنابراین نیازی به `api-version` نیست. برای استفاده از احراز هویت بدون کلید Entra ID، با `az login` وارد شوید.

## ارائه‌دهندهٔ جایگزین: MiniMax (سازگار با OpenAI)

[MiniMax](https://platform.minimaxi.com/) مدل‌هایی با پنجرهٔ متنی بزرگ ارائه می‌دهد (تا ۲۰۴ هزار توکن) از طریق یک API سازگار با OpenAI. از آنجا که `OpenAIChatClient` چارچوب Microsoft Agent با هر نقطهٔ پایانی سازگار با OpenAI کار می‌کند، می‌توانید MiniMax را به‌عنوان جایگزینی فوری برای درس‌هایی که از `OpenAIChatClient`.

این متغیرها را به فایل `.env` اضافه کنید:

| متغیر | از کجا پیدایش کنید |
|----------|-----------------|
| `MINIMAX_API_KEY` | [پلتفرم MiniMax](https://platform.minimaxi.com/) → کلیدهای API |
| `MINIMAX_BASE_URL` | از `https://api.minimax.io/v1` (مقدار پیش‌فرض) |
| `MINIMAX_MODEL_ID` | نام مدلی که باید استفاده شود (برای مثال، `MiniMax-M3`) |

**مدل‌های نمونه**: `MiniMax-M3` (پیشنهادی), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (پاسخ‌های سریع‌تر)استفاده کنید. نام مدل‌ها و در دسترس بودن آن‌ها ممکن است با گذشت زمان تغییر کند و دسترسی به هر مدل ممکن است به حساب شما بستگی داشته باشد.

نمونه‌های کدی که از `OpenAIChatClient` (برای مثال، گردش‌کار رزرو هتل در درس ۱۴) استفاده می‌کنند، پیکربندی MiniMax شما را به‌طور خودکار تشخیص می‌دهند و به کار می‌گیرند، اگر `MINIMAX_API_KEY` تنظیم شده باشد.

## ارائه‌دهندهٔ جایگزین: Novita AI (سازگار با OpenAI)

[Novita AI](https://novita.ai/llm-api) برای مدل‌های زبانی بزرگ متن‌باز و پیشرفته، یک API سازگار با OpenAI ارائه می‌دهد (مانند DeepSeek، Llama، Qwen و موارد دیگر)از آنجا که `OpenAIChatClient` چارچوب Microsoft Agent با هر نقطهٔ پایانی سازگار با OpenAI کار می‌کند، می‌توانید Novita AI را به‌عنوان جایگزینی فوری برای Azure OpenAI یا OpenAI به کار ببرید.

این متغیرها را به فایل `.env` اضافه کنید:

| متغیر | از کجا پیدایش کنید |
|----------|-----------------|
| `NOVITA_API_KEY` | [داشبورد Novita AI](https://novita.ai/settings/key-management) → کلیدهای API |
| `NOVITA_BASE_URL` | از `https://api.novita.ai/openai/v1` (مقدار پیش‌فرض) |
| `NOVITA_MODEL_ID` | نام مدلی که باید استفاده شود (برای مثال، `moonshotai/kimi-k3`) |

**مدل‌های نمونه**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI همچنین خانواده‌های مدل متن‌باز دیگری را نیز میزبانی می‌کند (مانند Llama، Qwen، GLM و موارد دیگر) — برای دیدن فهرست کنونی مدل‌های در دسترس و شناسه‌های آن‌ها، [کتابخانهٔ مدل‌های Novita AI](https://novita.ai/llm-api) را بررسی کنید.

نمونه‌های فعلی به‌طور خودکار از متغیرهای `NOVITA_*` استفاده نمی‌کنند. برای استفاده از Novita AI، هنگام ساختن `OpenAIChatClient` در نمونه‌ای که اجرا می‌کنید، این مقادیر را صریحاً وارد کنید.

## ارائه‌دهندهٔ جایگزین: Foundry Local (اجرای مدل‌ها روی دستگاه)

[Foundry Local](https://foundrylocal.ai) یک محیط اجرایی سبک است که مدل‌های زبانی را دانلود، مدیریت و ارائه می‌کند **کاملاً روی دستگاه خودتان** و از طریق یک API سازگار با OpenAI — بدون نیاز به فضای ابری.

از آنجا که `OpenAIChatClient` چارچوب Microsoft Agent با هر نقطهٔ پایانی سازگار با OpenAI کار می‌کند، Foundry Local جایگزینی محلی و فوری برای Azure OpenAI است.

**۱. نصب Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**۲. دانلود و اجرای یک مدل** (این کار سرویس محلی را نیز راه‌اندازی می‌کند):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**۳. نصب SDK پایتون** که برای بارگیری مدل و راه‌اندازی نقطهٔ پایانی محلی استفاده می‌شود:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**۴. هدایت چارچوب Microsoft Agent به مدل محلی‌تان:**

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

> **توجه:** Foundry Local یک نقطهٔ پایانی سازگار با OpenAI برای **Chat Completions** ارائه می‌دهد. از آن برای توسعهٔ محلی و کار در حالت آفلاین استفاده کنید. برای دسترسی به مجموعهٔ کامل قابلیت‌های **Responses API** ، (مانند مکالمه‌های حالت‌مند و غیره،)از Azure OpenAI یا یک پروژهٔ Microsoft Foundry استفاده کنید.

## تنظیمات تکمیلی برای درس ۸ (گردش‌کار Bing Grounding)

نمونهٔ گردش‌کار شرطی در درس ۸ از **Grounding با Bing Search**. استفاده می‌کند. این نمونه به یک منبع Bing جداگانه و پولی نیاز دارد که به پروژهٔ Foundry شما متصل باشد، و نیز به استقرار مدلی که از این ابزار پشتیبانی کند. از مدیر پروژه بخواهید منبع را فراهم و متصل کند؛ کاربران روزمرهٔ دفترچه فقط به مجوز استفاده از اتصال موجود پروژه نیاز دارند. برای مراحل فعلی تنظیمات، [عامل‌های Grounding با ابزارهای Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) را ببینید.

اگر قصد دارید نمونه را اجرا کنید، این متغیر را در `.env` تنظیم کنید:

| متغیر | از کجا پیدایش کنید |
|----------|-----------------|
| `BING_CONNECTION_ID` | در پروژهٔ Foundry خود، **اتصالات**, را باز کنید، اتصال Bing Search را انتخاب کنید و شناسهٔ کامل اتصال پروژهٔ آن را کپی کنید. راهنمای [تنظیم Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## راهنمای عیب‌یابی

### «احراز هویت در برابر مستأجر ناموفق بود» یا خطاهای AADSTS

فهرست راهنمای پروژه را بررسی کنید، سپس `az login --tenant "<tenant-id>"` را اجرا و دوباره اشتراک آن را انتخاب کنید. اگر `AZURE_TENANT_ID`را تنظیم کرده‌اید، باید با آن مطابقت داشته باشد. هرگونه درخواست تعاملی برای MFA یا رضایت را تکمیل کنید. اگر خطا ادامه داشت، برای تشخیص مشکل از کد مشخص AADSTS استفاده کنید؛ ایجاد یک راهنمای جدید دسترسی به پروژهٔ موجود را فراهم نمی‌کند.

### خطای 401 یا 403 PermissionDenied

خطای **401** معمولاً یعنی سرویس توکن را نپذیرفته است: ورود، مستأجر، نقطهٔ پایانی پروژه و مخاطب توکن را در [بررسی تنظیمات](#verify-your-setup)بررسی کنید. خطای **403** پس از دریافت موفق توکن معمولاً یعنی هویت واردشده مجوز **Foundry User** را در آن پروژه ندارد. پیش از تلاش دوباره، تخصیص مؤثر، محدوده و زمان انتشار تغییر را بررسی کنید. موفقیت در فراخوانی مستقیم مدل Azure OpenAI، دسترسی به Foundry Agent Service را ثابت نمی‌کند.

### ترمینال کار می‌کند اما دفترچه نه

در VS Code، از گزینهٔ **انتخاب هسته** برای انتخاب محیط پایتونی که `requirements.txt`را در آن نصب کرده‌اید، استفاده کنید. اگر مطمئن نیستید، `import sys; print(sys.executable)` را در دفترچه بررسی کنید. ترمینال محلی، هستهٔ راه‌دور و Codespace هرکدام ممکن است نشست‌های CLI متفاوتی داشته باشند. در همان محیطی که هسته اجرا می‌شود وارد شوید، متغیرهای قدیمی پوسته را که `.env`را بازنویسی می‌کنند بررسی کنید، هسته را راه‌اندازی مجدد کنید و اجرا را از نخستین سلول آغاز کنید. ممکن است حساب Azure در VS Code با `az account show`متفاوت باشد؛ این دفترچه‌ها عمداً از دومی استفاده می‌کنند.

اگر نمونهٔ دیگری از `DefaultAzureCredential`, [زنجیرهٔ اعتبارنامهٔ آن](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) استفاده می‌کند، ممکن است پیش از CLI یک مدیر سرویسِ تنظیم‌شده در محیط، هویت مدیریت‌شده یا هویت ذخیره‌شدهٔ VS Code را انتخاب کند. بررسی کنید کدام هویت نقش پروژه را دارد. برای تمرین محلی مبتنی بر CLI، به‌جای اختصاص مجوزها به هویتی ناخواسته، از `AzureCliCredential` استفاده کنید.

### پنجرهٔ ورود در ویندوز کار نمی‌کند یا از راه دور باز نمی‌شود

اگر با خطای Windows Web Account Manager ((WAM)) مواجه شدید، ورود از طریق مرورگر را امتحان کنید: `az config set core.enable_broker_on_windows=false`را اجرا کنید، سپس `az login --tenant "<tenant-id>"`. برای بازگرداندن WAM، این گزینه را دوباره روی `true` تنظیم کنید. برای Codespaces، SSH یا محیط دیگری که مرورگر ندارد، `az login --tenant "<tenant-id>" --use-device-code` **را در ترمینال راه‌دور** اجرا کنید و دستورالعمل‌هایش را دنبال کنید. راهنمای [ورود تعاملی به Azure CLI](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### خطاهای بررسی گواهی SSL در macOS

اگر از macOS استفاده می‌کنید و با خطایی مانند این روبه‌رو شدید:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

این یک مشکل شناخته‌شده در پایتون روی macOS است که در آن گواهی‌های SSL سیستم به‌طور خودکار مورد اعتماد قرار نمی‌گیرند. راه‌حل‌های زیر را به‌ترتیب امتحان کنید:

**گزینهٔ ۱: اجرای اسکریپت نصب گواهی‌های پایتون (پیشنهادی)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**گزینهٔ ۲: نصب و استفاده از `truststore`**

```bash
pip install truststore
```

سپس، پیش از برقراری هرگونه تماس شبکه‌ای، موارد زیر را در ابتدای دفترچه یا اسکریپت خود اضافه کنید:

```python
import truststore
truststore.inject_into_ssl()
```

## جایی گیر کرده‌اید؟

اگر در اجرای این راه‌اندازی به مشکلی برخوردید، به <a href="https://discord.gg/kzRShWzttr" target="_blank">Discord انجمن Azure AI</a> سر بزنید یا <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">یک مسئله ثبت کنید</a>.

## درس بعدی

اکنون آماده‌اید تا کد این دوره را اجرا کنید. از یادگیری بیشتر دربارهٔ دنیای عامل‌های هوش مصنوعی لذت ببرید! 

[مقدمه‌ای بر عامل‌های هوش مصنوعی و موارد کاربرد عامل‌ها](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->