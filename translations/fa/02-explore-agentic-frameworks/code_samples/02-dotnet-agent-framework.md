# 🔍 بررسی Microsoft Agent Framework - عامل پایه (.NET)

## 📋 اهداف یادگیری

این نمونه مفاهیم بنیادی Microsoft Agent Framework را از طریق پیاده‌سازی یک عامل پایه در .NET بررسی می‌کند. با الگوهای اصلی عامل‌محور آشنا می‌شوید و درک می‌کنید عامل‌های هوشمند در پشت صحنه چگونه با استفاده از C# و اکوسیستم .NET کار می‌کنند.

### با این موارد آشنا می‌شوید

- 🏗️ **معماری عامل**: آشنایی با ساختار پایه عامل‌های هوش مصنوعی در .NET
- 🛠️ **یکپارچه‌سازی ابزارها**: نحوه استفاده عامل‌ها از توابع خارجی برای گسترش قابلیت‌ها  
- 💬 **جریان مکالمه**: مدیریت مکالمه‌های چندمرحله‌ای و زمینه با مدیریت نشست
- 🔧 **الگوهای پیکربندی**: بهترین روش‌ها برای راه‌اندازی و مدیریت عامل در .NET

## 🎯 مفاهیم کلیدی بررسی‌شده

### اصول چارچوب عامل‌محور

- **خودمختاری**: نحوه تصمیم‌گیری مستقل عامل‌ها با استفاده از انتزاع‌های هوش مصنوعی .NET
- **واکنش‌پذیری**: واکنش به تغییرات محیط و ورودی‌های کاربر
- **پیش‌فعالی**: ابتکار عمل بر اساس اهداف و زمینه
- **توانایی اجتماعی**: تعامل از طریق زبان طبیعی با نشست‌های عامل

### اجزای فنی

- **AIAgent**: هماهنگ‌سازی اصلی عامل و مدیریت مکالمه (.NET)
- **توابع ابزار**: گسترش قابلیت‌های عامل با C# متدها و ویژگی‌ها
- **یکپارچه‌سازی Microsoft Foundry**: بهره‌گیری از مدل‌های زبانی از طریق Responses API مربوط به Microsoft Foundry
- **پیکربندی امن**: مدیریت نقطه پایانی مبتنی بر محیط

## 🔧 پشته فنی

### فناوری‌های اصلی

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) یکپارچه‌سازی
- الگوهای کلاینت Azure.AI.Projects
- پیکربندی مبتنی بر محیط از متغیرهای محیطی فرایند

### قابلیت‌های عامل

- درک و تولید زبان طبیعی
- فراخوانی تابع و استفاده از ابزار با C# ویژگی‌ها
- پاسخ‌های آگاه از زمینه با نشست‌های مکالمه
- معماری توسعه‌پذیر با الگوهای تزریق وابستگی

## 📚 مقایسه چارچوب‌ها

این نمونه رویکرد Microsoft Agent Framework را در مقایسه با سایر چارچوب‌های عامل‌محور نشان می‌دهد:

| ویژگی | Microsoft Agent Framework | سایر چارچوب‌ها |
|---------|-------------------------|------------------|
| **یکپارچه‌سازی** | اکوسیستم بومی Microsoft | سازگاری متنوع |
| **سادگی** | API ساده و شهودی | راه‌اندازی اغلب پیچیده |
| **توسعه‌پذیری** | یکپارچه‌سازی آسان ابزارها | وابسته به چارچوب |
| **آماده برای سازمان‌ها** | ساخته‌شده برای محیط عملیاتی | بسته به چارچوب متفاوت است |

## 🚀 شروع به کار

عامل‌های این نمونه درون فرایند اجرا می‌شوند. آن‌ها برای استنتاج مدل، Responses API پروژه را فراخوانی می‌کنند؛ این عامل‌ها نسخه‌های عامل ثبت‌شده در Foundry نیستند. بسته‌های SDK تثبیت‌شده برخی از انواع Responses و ابزارها را آزمایشی مشخص می‌کنند؛ نمونه‌ها برای این تشخیص‌ها صریحاً opt in می‌کنند.

### پیش‌نیازها

- [‎.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) یا بالاتر
- یک [اشتراک Azure](https://azure.microsoft.com/free/) به‌همراه یک پروژه Microsoft Foundry و استقرار مدلی که از Responses پشتیبانی کند
- ابزار [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — با آن وارد شوید `az login`

### متغیرهای محیطی موردنیاز

```bash
# zsh/bash
export AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
export AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

```powershell
# PowerShell
$env:AZURE_AI_PROJECT_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>"
$env:AZURE_AI_MODEL_DEPLOYMENT_NAME = "<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

### کد نمونه

برای اجرای نمونه کد،

```bash
# zsh/bash
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

یا با استفاده از dotnet CLI:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

برای مشاهده [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) کد کامل.

## 🎓 نکات کلیدی

1. **معماری عامل**: Microsoft Agent Framework رویکردی ساده و ایمن از نظر نوع برای ساخت عامل‌های هوش مصنوعی در .NET ارائه می‌دهد
2. **یکپارچه‌سازی ابزارها**: توابعی که با `[Description]` ویژگی‌ها تزئین شده‌اند، به‌عنوان ابزارهای عامل در دسترس قرار می‌گیرند
3. **زمینه مکالمه**: مدیریت نشست، مکالمه‌های چندمرحله‌ای را با آگاهی کامل از زمینه امکان‌پذیر می‌کند
4. **مدیریت پیکربندی**: متغیرهای محیطی و مدیریت امن اعتبارنامه‌ها از بهترین روش‌های .NET پیروی می‌کنند
5. **Microsoft Foundry Responses API**: عامل از طریق SDK ‏Azure.AI.Projects از Microsoft Foundry Responses API استفاده می‌کند

## 🔗 منابع بیشتر

- [مستندات Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [SDKهای Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [برنامه‌های تک‌فایلی .NET](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->