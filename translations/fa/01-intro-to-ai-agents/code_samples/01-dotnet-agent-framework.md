# 🌍 عامل سفر هوش مصنوعی با Microsoft Agent Framework (.NET)

## 📋 نمای کلی سناریو

این نمونه نشان می‌دهد چگونه با استفاده از Microsoft Agent Framework برای .NET، یک عامل هوشمند برنامه‌ریزی سفر بسازیم. عامل می‌تواند به‌طور خودکار برنامه‌های سفر یک‌روزه و شخصی‌سازی‌شده‌ای برای مقصدهای تصادفی در سراسر جهان تهیه کند.

### قابلیت‌های کلیدی:

- 🎲 **انتخاب تصادفی مقصد**: با استفاده از یک ابزار سفارشی، مقصدهای تعطیلات را انتخاب می‌کند
- 🗺️ **برنامه‌ریزی هوشمند سفر**: برنامه‌های سفر روزبه‌روز و مفصلی تهیه می‌کند
- 🔄 **پخش جریانی بلادرنگ**: از پاسخ‌های فوری و جریانی پشتیبانی می‌کند
- 🛠️ **یکپارچه‌سازی ابزار سفارشی**: نحوه گسترش قابلیت‌های عامل را نشان می‌دهد

## 🔧 معماری فنی

### فناوری‌های اصلی

- **Microsoft Agent Framework**: جدیدترین پیاده‌سازی .NET برای توسعه عامل‌های هوش مصنوعی
- **Microsoft Foundry (API پاسخ‌ها)**: برای استنتاج مدل از Responses API مایکروسافت فاندری استفاده می‌کند
- **هویت Azure**: ورود امن از طریق `AzureCliCredential` (`az login`)
- **پیکربندی امن**: مدیریت نقطه پایانی مبتنی بر محیط

### اجزای کلیدی

1. **AIAgent**: هماهنگ‌کننده اصلی عامل که جریان مکالمه را مدیریت می‌کند
2. **ابزارهای سفارشی**: `GetRandomDestination()` تابعی که در اختیار عامل قرار می‌گیرد
3. **کلاینت پاسخ‌ها**: رابط مکالمه مبتنی بر Microsoft Foundry Responses
4. **پشتیبانی از پخش جریانی**: قابلیت‌های تولید پاسخ در زمان واقعی

### الگوی یکپارچه‌سازی

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 شروع به کار

عامل‌های این نمونه درون فرایند اجرا می‌شوند. آن‌ها برای استنتاج مدل، API پاسخ‌های پروژه را فراخوانی می‌کنند؛ این عامل‌ها نسخه‌های ثبت‌شده‌ای از عامل در Foundry نیستند. بسته‌های SDK با نسخه ثابت، برخی از انواع Responses و ابزارها را آزمایشی مشخص می‌کنند؛ نمونه‌ها این هشدارهای تشخیصی را صریحاً می‌پذیرند.

### پیش‌نیازها

- [کیت توسعه نرم‌افزار .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) یا بالاتر
- یک [اشتراک Azure](https://azure.microsoft.com/free/) به‌همراه یک پروژه Microsoft Foundry و استقرار مدلی که از Responses پشتیبانی کند
- « [رابط خط فرمان Azure](https://learn.microsoft.com/cli/azure/install-azure-cli) » — با حساب خود وارد شوید `az login`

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
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

یا با استفاده از CLI دات‌نت:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

برای مشاهده [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) کد کامل.

## 🎓 نکات کلیدی

1. **معماری عامل**: Microsoft Agent Framework روشی تمیز و ایمن از نظر نوع برای ساخت عامل‌های هوش مصنوعی در .NET فراهم می‌کند
2. **یکپارچه‌سازی ابزار**: توابعی که با ویژگی‌های `[Description]` نشانه‌گذاری شده‌اند، به ابزارهای در دسترس عامل تبدیل می‌شوند
3. **مدیریت پیکربندی**: متغیرهای محیطی و مدیریت امن اطلاعات احراز هویت از بهترین رویه‌های .NET پیروی می‌کنند
4. **Responses API مایکروسافت فاندری**: عامل از طریق SDK مربوط به Azure.AI.Projects از Responses API مایکروسافت فاندری استفاده می‌کند

## 🔗 منابع بیشتر

- [مستندات Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [کیت‌های توسعه نرم‌افزار Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [برنامه‌های تک‌فایلی .NET](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->