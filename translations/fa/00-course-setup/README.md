# راه‌اندازی دوره

## مقدمه

در این درس نحوه اجرای نمونه‌کدهای این دوره را بررسی می‌کنیم.

## به دیگر فراگیران بپیوندید و کمک بگیرید

پیش از شروع به کلون کردن مخزن خود، به کانال [Discord مربوط به AI Agents For Beginners](https://aka.ms/ai-agents/discord) بپیوندید تا برای راه‌اندازی کمک بگیرید، پرسش‌هایتان را درباره دوره مطرح کنید یا با دیگر فراگیران در ارتباط باشید.

## کلون یا فورک کردن این مخزن

برای شروع، مخزن GitHub را کلون یا فورک کنید. با این کار نسخه‌ای از محتوای دوره در اختیار شما قرار می‌گیرد تا بتوانید کد را اجرا، آزمایش و ویرایش کنید!

برای این کار، روی پیوند <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">فورک کردن مخزن</a>

اکنون باید نسخه فورک‌شده خود از این دوره را در پیوند زیر داشته باشید:

![مخزن فورک‌شده](../../../translated_images/fa/forked-repo.33f27ca1901baa6a.webp)

### کلون کم‌عمق (پیشنهادی برای کارگاه / Codespaces)

  >مخزن کامل می‌تواند بزرگ باشد (~۳ گیگابایت) اگر تاریخچه کامل و همه فایل‌ها را دانلود کنید. اگر فقط در کارگاه شرکت می‌کنید یا به چند پوشه درس نیاز دارید، کلون کم‌عمق (یا کلون تنک) حجم بسیار کمتری دانلود می‌کند.

#### کلون کم‌عمق سریع — تاریخچه حداقلی، همه فایل‌ها

جایگزین کنید `<your-username>` در دستورهای زیر با نشانی فورک خودتان (یا در صورت تمایل، نشانی مخزن بالادستی).

برای کلون کردن فقط آخرین تاریخچه کامیت (دانلود کم‌حجم):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

برای کلون کردن شاخه‌ای مشخص:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### جزئی (تنک) کلون — آبجکت‌های حداقلی و فقط پوشه‌های انتخاب‌شده

این روش از کلون جزئی و sparse-checkout استفاده می‌کند (به Git 2.25+ نیاز دارد و استفاده از نسخه‌های جدید Git با پشتیبانی از کلون جزئی توصیه می‌شود):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

به پوشه مخزن بروید:

```bash
cd ai-agents-for-beginners
```

سپس پوشه‌های موردنظرتان را مشخص کنید (نمونه زیر دو پوشه را نشان می‌دهد):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

پس از کلون کردن و بررسی فایل‌ها، اگر فقط به فایل‌ها نیاز دارید و می‌خواهید فضا آزاد کنید (بدون تاریخچه git)، فراداده‌های مخزن را حذف کنید (💀غیرقابل‌بازگشت — همه قابلیت‌های Git را از دست می‌دهید):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### استفاده از GitHub Codespaces (برای جلوگیری از دانلودهای حجیم به رایانه محلی توصیه می‌شود)

- با استفاده از [رابط کاربری GitHub](https://github.com/codespaces).  

- در ترمینال Codespace تازه‌ای که ایجاد کرده‌اید، یکی از دستورهای کلون کم‌عمق/یا تنک بالا را اجرا کنید تا فقط پوشه‌های درس موردنیازتان به فضای کاری Codespace منتقل شوند.
- اختیاری: پس از کلون کردن در Codespaces، برای آزاد کردن فضای بیشتر .git را حذف کنید (دستورهای حذف را در بالا ببینید).
- نکته: اگر ترجیح می‌دهید مخزن را مستقیماً در Codespaces باز کنید (بدون کلون اضافی)توجه داشته باشید که Codespaces محیط devcontainer را ایجاد می‌کند و ممکن است همچنان بیش از نیازتان منابع فراهم کند.

#### نکته‌ها

- اگر می‌خواهید ویرایش کنید، همیشه نشانی کلون را با نشانی فورک خود جایگزین کنید/و کامیت کنید.
- اگر بعداً به تاریخچه یا فایل‌های بیشتری نیاز داشتید، می‌توانید آن‌ها را دریافت کنید یا sparse-checkout را طوری تنظیم کنید که پوشه‌های بیشتری را شامل شود.

## اجرای کد

این دوره مجموعه‌ای از نوت‌بوک‌های Jupyter را ارائه می‌دهد که می‌توانید با اجرای آن‌ها، تجربه عملی ساخت عامل‌های هوش مصنوعی را به دست آورید.

نوت‌بوک‌های Foundry از **Microsoft Agent Framework (MAF)**. `FoundryChatClient` برای ارسال درخواست به **Responses API در پروژه Foundry شما**. عامل و ابزارهای پایتون آن در کرنل اجرا می‌شوند؛ فراخوانی `as_agent()` عامل میزبانی‌شده‌ای منتشر نمی‌کند.

دستورالعمل‌های زیر مربوط به `*-python-agent-framework.ipynb` نوت‌بوک‌ها هستند. سایر نمونه‌های پایتون، از جمله نوت‌بوک‌های جداگانه Azure OpenAI و مدل محلی، پیش‌نیازهای مخصوص خود را دارند.

## پیش‌نیازها

- Python 3.12+
  - **توجه**: اگر Python3.12 را نصب نکرده‌اید، حتماً آن را نصب کنید. سپس محیط مجازی خود را با استفاده از python3.12 بسازید تا نسخه‌های درست از فایل requirements.txt نصب شوند.
  
    >نمونه

    پوشه محیط مجازی پایتون را ایجاد کنید:

    ```bash
    python -m venv venv
    ```

    سپس محیط مجازی را برای این مورد فعال کنید:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: برای نمونه‌کدهای مبتنی بر .NET، حتماً [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) یا نسخه جدیدتر را نصب کنید. سپس نسخه نصب‌شده .NET SDK را بررسی کنید:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — برای احراز هویت لازم است. از [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **اشتراک Azure** — برای دسترسی به Microsoft Foundry و Microsoft Foundry Agent Service.
- **پروژه Microsoft Foundry** — پروژه‌ای با یک مدل مستقرشده (برای مثال، `gpt-5-mini`)را ببینید [مرحله ۱](#step-1-create-a-microsoft-foundry-project) در ادامه.

یک فایل `requirements.txt` در ریشه این مخزن قرار داده‌ایم که همه بسته‌های پایتون موردنیاز برای اجرای نمونه‌کدها را در خود دارد.

می‌توانید با اجرای دستور زیر در ترمینال و در ریشه مخزن، آن‌ها را نصب کنید:

```bash
pip install -r requirements.txt
```

توصیه می‌کنیم برای جلوگیری از تداخل و مشکلات، یک محیط مجازی پایتون ایجاد کنید.

## راه‌اندازی VSCode

مطمئن شوید در VSCode از نسخه درست پایتون استفاده می‌کنید.

![تصویر](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## راه‌اندازی Microsoft Foundry و Microsoft Foundry Agent Service

### مرحله ۱: ایجاد پروژه Microsoft Foundry

برای اجرای نوت‌بوک‌ها به یک **پروژه** Microsoft Foundry با یک مدل مستقرشده نیاز دارید. اگر از قبل به چنین پروژه‌ای دسترسی دارید، به مرحله ۲ بروید. در غیر این صورت، پروژه را در تجربه فعلی Microsoft Foundry ایجاد کنید؛ نیازی به هاب نیست.

1. به [ai.azure.com](https://ai.azure.com) بروید و با حساب Azure خود وارد شوید.
2. گزینه **ایجاد پروژه** را انتخاب کنید و برای ایجاد پروژه، دستورالعمل‌ها را دنبال کنید.
3. در پروژه، به بخش **ساخت** → **مدل‌ها**, بروید، یک مدل پشتیبانی‌شده انتخاب و آن را مستقر کنید.

### مرحله ۲: دریافت نقطه پایانی پروژه و نام استقرار مدل

در پرتال Microsoft Foundry، از پروژه خود:

- **نقطه پایانی پروژه** — به صفحه **نمای کلی** بروید و نشانی اینترنتی نقطه پایانی را کپی کنید.

![رشته اتصال پروژه](../../../translated_images/fa/project-endpoint.8cf04c9975bbfbf1.webp)

- **نام استقرار مدل** — به بخش **ساخت** → **مدل‌ها**, بروید، مدل مستقرشده خود را انتخاب کنید و نام استقرارش را یادداشت کنید.

### مرحله ۳: ورود به Azure با `az login`

را اجرا کنید `az login` در ترمینال **روی رایانه یا در Codespace‌ای که کرنل Jupyter شما را اجرا می‌کند**. اشتراکی را انتخاب کنید که پروژه مرحله ۱ در آن قرار دارد.

#### حساب‌های شخصی Microsoft

با یک حساب شخصی Microsoft (مانند `@hotmail.com` یا `@outlook.com`) که اشتراک رایگان یا پرداخت به‌ازای‌مصرف Azure دارد، می‌توان از این نوت‌بوک‌ها استفاده کرد. شما **نیازی** به حساب کاری یا تحصیلی یا مستأجر جدید ندارید. اشتراک شما از قبل به یک مستأجر Microsoft Entra مرتبط است که اغلب **Default Directory**. نامیده می‌شود. همچنان به استقرار مدل و سهمیه در دسترس نیاز دارید؛ فراخوانی مدل ممکن است هزینه داشته باشد.

در پرتال Azure، به دایرکتوری حاوی اشتراکتان بروید و **Microsoft Entra ID → نمای کلی → شناسه مستأجر**. را کپی کنید. اگر CLI از قبل اشتراک درست را انتخاب کرده باشد، `az account show --query tenantId -o tsv` همان شناسه را برمی‌گرداند. جای‌نگهدارهای زیر را جایگزین کنید (از جمله علامت‌های زاویه‌دار):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **چرا `az login`?** این نوت‌بوک‌ها از `AzureCliCredential` استفاده می‌کنند؛ بنابراین از هویت CLI انتخاب‌شده شما استفاده می‌کنند، نه حساب دیگری که در ویرایشگرتان ذخیره شده باشد. به کلید API مدل نیاز نیست. معمولاً لازم نیست **مقدار** را ارسال کنید `--scope`: SDK برای سرویس توکن درخواست می‌کند. اگر CLI صراحتاً خواست برای مخاطب Foundry دوباره وارد شوید، از `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`استفاده کنید. پیشوند `https://` را نگه دارید.

#### به فراگیر دسترسی به پروژه بدهید

برای اجرای این نوت‌بوک‌ها در برابر استقراری موجود، از نقش **Foundry User** (که پیش‌تر **Azure AI User**) نام داشت، در **پروژه Foundry**, یا مجوزهای معادل صفحه داده که از منبع والد آن به ارث رسیده‌اند، استفاده کنید. این نقش از استنتاج پروژه و ساخت عامل‌ها پشتیبانی می‌کند. مجوز مشاهده یا مدیریت منبع Azure به‌تنهایی دسترسی به صفحه داده را فراهم نمی‌کند. ایجاد پروژه و استقرار مدل در مرحله ۱، کارهای مدیریتی جداگانه‌ای هستند.

در بخش **کنترل دسترسی (IAM)**, پروژه، پیش از افزودن نقش، دسترسی فراگیر را بررسی کنید. در صورت نیاز، از فردی که مجوز تخصیص نقش در آن محدوده را دارد بخواهید (برای مثال، یک **Owner** در آن محدوده) دستور زیر را اجرا کند. از **شناسه شیء کاربر فراگیر در مستأجر پروژه**, استفاده کنید، نه از ایمیل، شناسه مستأجر یا شناسه اشتراک او. فراگیر می‌تواند پس از ورود با `az ad signed-in-user show --query id -o tsv`آن را دریافت کند. شناسه کامل منبع Azure پروژه را که به **شناسه منبع** (ختم می‌شود `/accounts/<account>/projects/<project>`) از ویژگی‌های آن در پرتال کپی کنید؛ این شناسه **نیست** نقطه پایانی HTTPS.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

این شناسه نقش پایدارِ توصیه‌شده در [Microsoft Learn: کنترل دسترسی مبتنی بر نقش برای Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)است. ممکن است اعمال تخصیص جدید چند دقیقه طول بکشد.

### مرحله ۴: ایجاد فایل `.env` پیکربندی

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

| متغیر | محل یافتن |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | پرتال Foundry → پروژه شما → **نمای کلی** صفحه |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | پرتال Foundry → **ساخت** → **مدل‌ها** → نام استقرار مدل مستقرشده شما |
| `AZURE_TENANT_ID` (اختیاری) | برای محدود کردن درخواست‌های توکن به دایرکتوری پروژه، آن را روی شناسه مستأجر مرحله ۳ تنظیم کنید. برای استفاده از دایرکتوری فعال CLI، آن را تنظیم‌نشده بگذارید. |

برای بیشتر درس‌ها همین کافی است! نوت‌بوک‌ها به‌طور خودکار از طریق نشست `az login` شما احراز هویت می‌کنند.

### مرحله ۵: نصب وابستگی‌های پایتون

```bash
pip install -r requirements.txt
```

این دستور را در محیط مجازی‌ای که پیش‌تر ایجاد کردید اجرا کنید، سپس همان محیط را به‌عنوان کرنل Jupyter نوت‌بوک انتخاب کنید.

### راه‌اندازی خود را بررسی کنید

- [ ] را اجرا کنید `az account show` در محیط کرنل. مقادیر `tenantId` و اشتراک را بررسی کنید `id` و با دایرکتوری و اشتراکی که برای پروژه Foundry در پرتال Azure نشان داده شده‌اند، تطبیق دهید.
- [ ] را اجرا کنید `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. وجود یک زمان‌مهر یعنی Entra یک توکن Foundry صادر کرده است؛ این پرس‌وجو از چاپ خود توکن جلوگیری می‌کند. این کار **نمی‌کند** مجوزهای پروژه را آزمایش کند.
- [ ] منبع Foundry و پروژه آن را در آن اشتراک باز کنید. مورد **نمای کلی → نقطه پایانی پروژه** را با مقدار `AZURE_AI_PROJECT_ENDPOINT` در `.env`، از جمله نام میزبان حساب و `/api/projects/<project-name>`، مقایسه کنید. نام استقرار را در همان پروژه بررسی کنید. نشانی اینترنتی به‌تنهایی اشتراک یا مستأجر را مشخص نمی‌کند.
- [ ] پس از `az login`, `az account set` یا پس از `.env` ویرایش، کرنل Jupyter را راه‌اندازی مجدد کنید و سپس نوت‌بوک را از نخستین سلول اجرا کنید. بررسی‌های اولیه، پیکربندی و دریافت توکن را می‌سنجند؛ نخستین اجرای عامل، دسترسی به سرویس را بررسی می‌کند. هنگام درخواست کمک، توکن‌ها یا خروجی حساب را بدون حذف اطلاعات حساس به اشتراک نگذارید.

## راه‌اندازی اختیاری: Foundry IQ (Azure AI Search؛ درس‌های ۵ و ۱۶)

درس‌های ۵ و ۱۶ به‌طور پیش‌فرض از یک **پایگاه دانش درون‌حافظه‌ای** استفاده می‌کنند. درس ۵ هرگز به سرویس Search متصل نمی‌شود. درس ۱۶ فقط زمانی به یک نمایه موجود تغییر می‌کند که **هر دو** `AZURE_SEARCH_SERVICE_ENDPOINT` و `AZURE_SEARCH_API_KEY` تنظیم شده باشند. این درس فقط نمایه را جست‌وجو می‌کند، بنابراین از یک **کلید پرس‌وجو**, استفاده کنید، نه کلید مدیر. پیش‌نیازهای [درس ۱۶](../16-deploying-scalable-agents/README.md#prerequisites) را برای فیلدهای نمایه ببینید.

مراحل RBAC زیر مربوط به راهنمای جداگانه ایجاد نمایه و کد خودتان هستند. برای نوت‌بوک‌های درس از آن‌ها صرف‌نظر کنید؛ این مراحل جست‌وجوی بدون کلید را در درس ۱۶ فعال نمی‌کنند.

1. **دسترسی مبتنی بر نقش را فعال کنید** در سرویس جست‌وجویتان:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **نقش‌های لازم را به خودتان اختصاص دهید** (ایجاد/و بارگذاری نمایه‌ها و جست‌وجو):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **نقطه پایانی را اضافه کنید** به فایل `.env` خود:

| متغیر | محل یافتن |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | پرتال Azure → منبع **Azure AI Search** شما → **نمای کلی** → نشانی اینترنتی |
| `AZURE_SEARCH_API_KEY` | برای یکپارچه‌سازی اختیاری درس ۱۶: پرتال Azure → سرویس جست‌وجوی شما → **تنظیمات** → **کلیدها** → **مدیریت کلیدهای پرس‌وجو** |

> **چرا بدون کلید?** کلیدهای مدیر دسترسی کامل برای نوشتن در سرویس جست‌وجویتان می‌دهند و ممکن است از طریق فایل‌های `.env` نشت کنند. با RBAC، به‌جای آن از `az login` هویت شما استفاده می‌شود؛ همان الگوی Entra ID بدون کلید که نوت‌بوک‌های دوره به کار می‌برند (از طریق `AzureCliCredential` / `DefaultAzureCredential`). به [اتصال به Azure AI Search با استفاده از نقش‌ها](https://learn.microsoft.com/azure/search/search-security-rbac).

برای نمونه‌های کامل ایجاد نمایه در Python و .NET، [راهنمای راه‌اندازی Azure AI Search](./AzureSearch.md) را ببینید.

## راه‌اندازی بیشتر برای نوت‌بوک‌هایی که مستقیماً Azure OpenAI را فراخوانی می‌کنند

گونهٔ **Azure OpenAI** در درس ۲ و دفترچهٔ پیام سیستمی در درس ۶ را مستقیماً فراخوانی می‌کنند، نه از طریق یک پروژهٔ Foundry. متغیرهای زیر را فقط برای نمونه‌هایی تنظیم کنید که از آن‌ها استفاده می‌کنند؛ این متغیرها برای `*-python-agent-framework.ipynb`.

| متغیر | از کجا آن را پیدا کنید |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | در پورتال Azure، به منبع **Azure OpenAI** خود بروید و **کلیدها و نقطهٔ پایانی** را انتخاب کنید و سپس نقطهٔ پایانی را ببینید (برای مثال، `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | نام مدل مستقرشدهٔ شما (برای مثال، `gpt-5-mini`) که از Responses API پشتیبانی می‌کند |
| `AZURE_OPENAI_API_KEY` | اختیاری — فقط اگر به‌جای `az login` / Entra ID |

> Responses API از نقطهٔ پایانی پایدار `/openai/v1/` استفاده می‌کند، بنابراین نیازی به `api-version` نیست. برای استفاده از احراز هویت بدون کلید Entra ID، با `az login` وارد شوید.

## ارائه‌دهندهٔ جایگزین: MiniMax (سازگار با OpenAI)

[MiniMax](https://platform.minimaxi.com/) مدل‌هایی با پنجرهٔ زمینهٔ بزرگ ارائه می‌دهد (تا ۲۰۴ هزار توکن) از طریق یک API سازگار با OpenAI. از آنجا که `OpenAIChatClient` Microsoft Agent Framework با هر نقطهٔ پایانی سازگار با OpenAI کار می‌کند، می‌توانید MiniMax را به‌عنوان جایگزینی مستقیم برای درس‌هایی به کار ببرید که از `OpenAIChatClient`.

این متغیرها را به فایل `.env` اضافه کنید:

| متغیر | از کجا آن را پیدا کنید |
|----------|-----------------|
| `MINIMAX_API_KEY` | [در پلتفرم MiniMax](https://platform.minimaxi.com/) به بخش کلیدهای API بروید |
| `MINIMAX_BASE_URL` | از `https://api.minimax.io/v1` (مقدار پیش‌فرض) |
| `MINIMAX_MODEL_ID` | نام مدلی که می‌خواهید استفاده کنید (برای مثال، `MiniMax-M3`) |

**مدل‌های نمونه**: `MiniMax-M3` (پیشنهادی), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (پاسخ‌های سریع‌تر). نام مدل‌ها و در دسترس بودنشان ممکن است با گذشت زمان تغییر کند و دسترسی به یک مدل خاص ممکن است به حساب شما بستگی داشته باشد.

نمونه‌های کدی که از `OpenAIChatClient` (برای مثال، گردش‌کار رزرو هتل در درس ۱۴) استفاده می‌کنند، پیکربندی MiniMax شما را به‌طور خودکار شناسایی و استفاده خواهند کرد، مشروط بر اینکه `MINIMAX_API_KEY` تنظیم شده باشد.

## ارائه‌دهندهٔ جایگزین: Novita AI (سازگار با OpenAI)

[Novita AI](https://novita.ai/llm-api) یک API سازگار با OpenAI برای LLMهای متن‌باز و پیشرفته ارائه می‌دهد (مانند DeepSeek، Llama، Qwen و موارد دیگر). از آنجا که `OpenAIChatClient` Microsoft Agent Framework با هر نقطهٔ پایانی سازگار با OpenAI کار می‌کند، می‌توانید Novita AI را به‌عنوان جایگزینی مستقیم برای Azure OpenAI یا OpenAI به کار ببرید.

این متغیرها را به فایل `.env` اضافه کنید:

| متغیر | از کجا آن را پیدا کنید |
|----------|-----------------|
| `NOVITA_API_KEY` | [در داشبورد Novita AI](https://novita.ai/settings/key-management) به بخش کلیدهای API بروید |
| `NOVITA_BASE_URL` | از `https://api.novita.ai/openai/v1` (مقدار پیش‌فرض) |
| `NOVITA_MODEL_ID` | نام مدلی که می‌خواهید استفاده کنید (برای مثال، `moonshotai/kimi-k3`) |

**مدل‌های نمونه**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI میزبان خانواده‌های متعدد دیگری از مدل‌های متن‌باز نیز هست (مانند Llama، Qwen، GLM و موارد دیگر) — برای مشاهدهٔ فهرست فعلی مدل‌های موجود و شناسه‌های آن‌ها، [کتابخانهٔ مدل‌های Novita AI](https://novita.ai/llm-api) را بررسی کنید.

نمونه‌های فعلی به‌طور خودکار از متغیرهای `NOVITA_*` استفاده نمی‌کنند. برای استفاده از Novita AI، هنگام ساختن `OpenAIChatClient` در نمونه‌ای که اجرا می‌کنید، این مقادیر را صریحاً وارد کنید.

## ارائه‌دهندهٔ جایگزین: Foundry Local (اجرای مدل‌ها روی دستگاه)

[Foundry Local](https://foundrylocal.ai) یک محیط اجرایی سبک است که مدل‌های زبانی را دانلود، مدیریت و ارائه می‌کند **کاملاً روی دستگاه خودتان** از طریق یک API سازگار با OpenAI — بدون نیاز به ابر.

از آنجا که `OpenAIChatClient` Microsoft Agent Framework با هر نقطهٔ پایانی سازگار با OpenAI کار می‌کند، Foundry Local جایگزینی محلی و مستقیم برای Azure OpenAI است.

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

**۴. هدایت Microsoft Agent Framework به مدل محلی‌تان:**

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

> **توجه:** Foundry Local یک نقطهٔ پایانی سازگار با OpenAI از نوع **Chat Completions** ارائه می‌کند. از آن برای توسعهٔ محلی و سناریوهای آفلاین استفاده کنید. برای مجموعهٔ کامل قابلیت‌های **Responses API** ، از جمله (گفت‌وگوهای دارای حالت و موارد دیگر)، از Azure OpenAI یا یک پروژهٔ Microsoft Foundry استفاده کنید.

## تنظیمات تکمیلی برای درس ۸ (گردش‌کار Bing Grounding)

نمونهٔ گردش‌کار شرطی در درس ۸ از **Grounding با Bing Search**. استفاده می‌کند. این نمونه به یک منبع جداگانه و پولی Bing نیاز دارد که به پروژهٔ Foundry شما متصل باشد، همچنین به استقرار مدلی که از این ابزار پشتیبانی کند. از مدیر پروژه بخواهید منبع را فراهم و متصل کند؛ کاربران عادی دفترچه فقط به مجوز استفاده از اتصال موجود پروژه نیاز دارند. برای آگاهی از مراحل فعلی تنظیمات، به راهنمای [عامل‌های Grounding با ابزارهای Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) مراجعه کنید.

اگر قصد اجرای نمونه را دارید، این متغیر را در `.env` تنظیم کنید:

| متغیر | از کجا آن را پیدا کنید |
|----------|-----------------|
| `BING_CONNECTION_ID` | در پروژهٔ Foundry خود، **اتصالات**, را باز کنید، اتصال Bing Search را انتخاب کنید و شناسهٔ کامل اتصال پروژه را کپی کنید. به راهنمای [تنظیم Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## برای عیب‌یابی

### «احراز هویت در برابر مستأجر ناموفق بود» یا خطاهای AADSTS

دایرکتوری پروژه را بررسی کنید، سپس اجرا کنید `az login --tenant "<tenant-id>"` و دوباره اشتراک آن را انتخاب کنید. اگر `AZURE_TENANT_ID`را تنظیم کرده‌اید، باید با آن مطابقت داشته باشد. هرگونه درخواست تعاملی MFA یا رضایت را تکمیل کنید. اگر خطا همچنان ادامه داشت، از کد مشخص AADSTS برای تشخیص مشکل استفاده کنید؛ ایجاد دایرکتوری جدید به شما دسترسی به پروژهٔ موجود نمی‌دهد.

### خطای 401 یا 403 PermissionDenied

خطای **401** معمولاً به این معناست که سرویس توکن را نپذیرفته است: ورود، مستأجر، نقطهٔ پایانی پروژه و مخاطب توکن را در بخش [بررسی تنظیمات](#verify-your-setup)بررسی کنید. خطای **403** پس از دریافت موفق توکن معمولاً به این معناست که هویت واردشده مجوز **Foundry User** را در آن پروژه ندارد. پیش از تلاش دوباره، انتساب مؤثر، محدوده و زمان انتشار تغییرات را بررسی کنید. موفقیت یک فراخوانی مستقیم به مدل Azure OpenAI، دسترسی به Foundry Agent Service را اثبات نمی‌کند.

### ترمینال کار می‌کند اما دفترچه نه

در VS Code، از گزینهٔ **انتخاب هسته** برای انتخاب محیط پایتونی‌ای استفاده کنید که در آن `requirements.txt`را نصب کرده‌اید. اگر مطمئن نیستید، `import sys; print(sys.executable)` را در دفترچه بررسی کنید. ترمینال محلی، هستهٔ راه‌دور و Codespace ممکن است هرکدام نشست CLI متفاوتی داشته باشند. در محیطی که هسته اجرا می‌شود وارد شوید، متغیرهای پوستهٔ قدیمی را که ممکن است `.env`را بازنویسی کنند بررسی کنید، هسته را راه‌اندازی مجدد کنید و دوباره از اولین سلول اجرا کنید. حساب Azure در VS Code ممکن است با `az account show`متفاوت باشد؛ این دفترچه‌ها عمداً از دومی استفاده می‌کنند.

اگر نمونهٔ دیگری از `DefaultAzureCredential`, [زنجیرهٔ اعتبارنامهٔ آن](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) استفاده می‌کند، ممکن است پیش از CLI یک مدیر سرویس پیکربندی‌شده در محیط، هویت مدیریت‌شده یا هویت ذخیره‌شدهٔ VS Code را انتخاب کند. بررسی کنید کدام هویت نقش پروژه را دارد. برای تمرین محلی مبتنی بر CLI، از `AzureCliCredential` استفاده کنید، نه اینکه به هویتی ناخواسته مجوز بدهید.

### پنجرهٔ ورود در Windows کار نمی‌کند یا از راه دور باز نمی‌شود

در صورت بروز خطای (WAM) مربوط به Windows Web Account Manager، ورود از طریق مرورگر را امتحان کنید: اجرا کنید `az config set core.enable_broker_on_windows=false`و سپس `az login --tenant "<tenant-id>"`را دوباره روی `true` تنظیم کنید تا WAM بازیابی شود. برای Codespaces، SSH یا محیط دیگری که مرورگر ندارد، در ترمینال راه‌دور `az login --tenant "<tenant-id>" --use-device-code` **را اجرا کنید** و دستورالعمل‌های آن را دنبال کنید. به راهنمای [ورود تعاملی به Azure CLI](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### خطاهای تأیید گواهی SSL در macOS

اگر از macOS استفاده می‌کنید و با خطایی مانند این روبه‌رو شدید:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

این یک مشکل شناخته‌شده در Python روی macOS است؛ گواهی‌های SSL سیستم به‌طور خودکار مورد اعتماد قرار نمی‌گیرند. راه‌حل‌های زیر را به‌ترتیب امتحان کنید:

**گزینهٔ ۱: اجرای اسکریپت نصب گواهی‌های Python (توصیه‌شده)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**گزینهٔ ۲: نصب و استفاده از `truststore`**

```bash
pip install truststore
```

سپس، پیش از هرگونه فراخوانی شبکه، موارد زیر را در ابتدای دفترچه یا اسکریپت خود اضافه کنید:

```python
import truststore
truststore.inject_into_ssl()
```

## جایی گیر کرده‌اید؟

اگر در اجرای این تنظیمات مشکلی دارید، به <a href="https://discord.gg/kzRShWzttr" target="_blank">سرور Discord جامعهٔ Azure AI</a> بپیوندید یا <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">یک گزارش مشکل ثبت کنید</a>.

## درس بعدی

اکنون آماده‌اید کدهای این دوره را اجرا کنید. از یادگیری بیشتر دربارهٔ دنیای عامل‌های هوش مصنوعی لذت ببرید! 

[مقدمه‌ای بر عامل‌های هوش مصنوعی و موارد کاربرد عامل‌ها](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->