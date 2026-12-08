# 🎨 Microsoft Foundry (Responses API) ဖြင့် Agentic ဒီဇိုင်းပုံစံများ (.NET)

## 📋 သင်ယူမှုရည်မှန်းချက်များ

ဤဥပမာတွင် Microsoft Foundry (Responses API) နှင့် ပေါင်းစပ်ထားသော .NET ရှိ Microsoft Agent Framework ကို အသုံးပြု၍ ဉာဏ်ရည်မြင့် agent များ တည်ဆောက်ရာတွင် အသုံးပြုသော လုပ်ငန်းသုံးအဆင့် ဒီဇိုင်းပုံစံများကို ပြသထားသည်။ Agent များကို ထုတ်လုပ်မှုပတ်ဝန်းကျင်တွင် အသုံးပြုရန် အဆင်သင့်ဖြစ်စေပြီး ထိန်းသိမ်းရလွယ်ကူကာ အရွယ်အစားချဲ့ထွင်နိုင်စေသည့် ပရော်ဖက်ရှင်နယ်ပုံစံများနှင့် ဗိသုကာဆိုင်ရာ ချဉ်းကပ်မှုများကို သင်လေ့လာရမည်။

### လုပ်ငန်းသုံး ဒီဇိုင်းပုံစံများ

- 🏭 **Factory Pattern**: Dependency injection ဖြင့် စံသတ်မှတ်ထားသော agent ဖန်တီးမှု
- 🔧 **Builder Pattern**: လိုက်လျောညီထွေစွာ ဆက်စပ်ရေးသားနိုင်သော agent ဖွဲ့စည်းသတ်မှတ်မှုနှင့် တည်ဆောက်မှု
- 🧵 **Thread-Safe Patterns**: တစ်ပြိုင်နက်တည်း စကားဝိုင်းများကို စီမံခန့်ခွဲမှု
- 📋 **Repository Pattern**: စနစ်တကျ စီမံထားသော ကိရိယာများနှင့် စွမ်းဆောင်ရည်များကို စီမံခန့်ခွဲမှု

## 🎯 .NET အတွက် သီးသန့် ဗိသုကာဆိုင်ရာ အကျိုးကျေးဇူးများ

### လုပ်ငန်းသုံး အင်္ဂါရပ်များ

- **Strong Typing**: Compile-time စစ်ဆေးအတည်ပြုမှုနှင့် IntelliSense ပံ့ပိုးမှု
- **Dependency Injection**: ပါဝင်ပြီးသား DI container ပေါင်းစပ်မှု
- **Configuration Management**: IConfiguration နှင့် Options ပုံစံများ
- **Async/Await**: ပထမတန်းစား asynchronous ပရိုဂရမ်ရေးသားမှု ပံ့ပိုးမှု

### ထုတ်လုပ်မှုပတ်ဝန်းကျင်တွင် အသုံးပြုရန် အဆင်သင့်ဖြစ်သော ပုံစံများ

- **Logging Integration**: ILogger နှင့် ဖွဲ့စည်းပုံကျသော logging ပံ့ပိုးမှု
- **Health Checks**: ပါဝင်ပြီးသား စောင့်ကြည့်မှုနှင့် ရောဂါရှာဖွေမှု
- **Configuration Validation**: ဒေတာမှတ်ချက်များဖြင့် Strong typing အသုံးပြုမှု
- **Error Handling**: စနစ်တကျ ဖွဲ့စည်းထားသော exception စီမံခန့်ခွဲမှု

## 🔧 နည်းပညာဆိုင်ရာ ဗိသုကာ

### အဓိက .NET အစိတ်အပိုင်းများ

- **Microsoft.Extensions.AI**: တစ်စုတစ်စည်းတည်းဖြစ်သော AI service abstraction များ
- **Microsoft.Agents.AI**: လုပ်ငန်းသုံး agent orchestration framework
- **Microsoft Foundry (Responses API)**: စွမ်းဆောင်ရည်မြင့် API client ပုံစံများ
- **Configuration System**: appsettings.json နှင့် environment ပေါင်းစပ်မှု

### ဒီဇိုင်းပုံစံ အကောင်အထည်ဖော်မှု

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ သရုပ်ပြထားသော လုပ်ငန်းသုံး ပုံစံများ

### 1. **ဖန်တီးမှုဆိုင်ရာ ပုံစံများ**

- **Agent Factory**: တသမတ်တည်းရှိသော ဖွဲ့စည်းသတ်မှတ်မှုဖြင့် ဗဟိုမှ agent များ ဖန်တီးခြင်း
- **Builder Pattern**: ရှုပ်ထွေးသော agent ဖွဲ့စည်းသတ်မှတ်မှုအတွက် လိုက်လျောညီထွေစွာ ဆက်စပ်ရေးသားနိုင်သော API
- **Singleton Pattern**: မျှဝေသုံးစွဲသော ရင်းမြစ်များနှင့် ဖွဲ့စည်းသတ်မှတ်မှုကို စီမံခန့်ခွဲခြင်း
- **Dependency Injection**: တင်းကျပ်စွာ ချိတ်ဆက်မှုနည်းပါးစေခြင်းနှင့် စမ်းသပ်နိုင်စွမ်း

### 2. **အပြုအမူဆိုင်ရာ ပုံစံများ**

- **Strategy Pattern**: အပြန်အလှန် အစားထိုးအသုံးပြုနိုင်သော tool လုပ်ဆောင်မှုနည်းဗျူဟာများ
- **Command Pattern**: ပြန်ဖျက်ခြင်း/ပြန်လုပ်ခြင်း ပါဝင်သော သီးခြားထုပ်ပိုးထားသည့် agent လုပ်ဆောင်ချက်များ
- **Observer Pattern**: ဖြစ်ရပ်များကို အခြေခံသော agent lifecycle စီမံခန့်ခွဲမှု
- **Template Method**: စံသတ်မှတ်ထားသော agent လုပ်ဆောင်မှု လုပ်ငန်းစဉ်များ

### 3. **ဖွဲ့စည်းတည်ဆောက်ပုံဆိုင်ရာ ပုံစံများ**

- **Adapter Pattern**: Microsoft Foundry (Responses API) ပေါင်းစပ်မှုအလွှာ
- **Decorator Pattern**: Agent ၏ စွမ်းဆောင်ရည်ကို မြှင့်တင်ခြင်း
- **Facade Pattern**: Agent နှင့် အပြန်အလှန်ဆက်သွယ်ရန် ရိုးရှင်းသော interface များ
- **Proxy Pattern**: စွမ်းဆောင်ရည်အတွက် လိုအပ်သည့်အချိန်မှသာ တင်ခြင်းနှင့် cache လုပ်ခြင်း

## 📚 .NET ဒီဇိုင်းမူများ

### SOLID မူများ

- **Single Responsibility**: အစိတ်အပိုင်းတစ်ခုစီတွင် ရှင်းလင်းသော ရည်ရွယ်ချက်တစ်ခုစီ ရှိခြင်း
- **Open/Closed**: ပြုပြင်ပြောင်းလဲစရာမလိုဘဲ တိုးချဲ့နိုင်ခြင်း
- **Liskov Substitution**: Interface ကို အခြေခံသော tool အကောင်အထည်ဖော်မှုများ
- **Interface Segregation**: ရည်ရွယ်ချက်တိကျပြီး အချင်းချင်း အံဝင်ခွင်ကျရှိသော interface များ
- **Dependency Inversion**: တိကျသောအကောင်အထည်ဖော်မှုများမဟုတ်ဘဲ abstraction များအပေါ် မှီခိုခြင်း

### Clean Architecture

- **Domain Layer**: အဓိက agent နှင့် tool abstraction များ
- **Application Layer**: Agent orchestration နှင့် လုပ်ငန်းစဉ်များ
- **Infrastructure Layer**: Microsoft Foundry (Responses API) ပေါင်းစပ်မှုနှင့် ပြင်ပဝန်ဆောင်မှုများ
- **Presentation Layer**: အသုံးပြုသူနှင့် အပြန်အလှန်ဆက်သွယ်မှု၊ တုံ့ပြန်ချက်ပုံစံချခြင်း

## 🔒 လုပ်ငန်းသုံး ထည့်သွင်းစဉ်းစားရမည့်အချက်များ

### လုံခြုံရေး

- **Credential Management**: IConfiguration ဖြင့် API key များကို လုံခြုံစွာ ကိုင်တွယ်ခြင်း
- **Input Validation**: Strong typing နှင့် ဒေတာမှတ်ချက် အတည်ပြုစစ်ဆေးမှု
- **Output Sanitization**: တုံ့ပြန်ချက်များကို လုံခြုံစွာ စီမံဆောင်ရွက်ခြင်းနှင့် စစ်ထုတ်ခြင်း
- **Audit Logging**: လုပ်ဆောင်ချက်များကို ပြည့်စုံစွာ မှတ်တမ်းတင်ခြင်း

### စွမ်းဆောင်ရည်

- **Async Patterns**: ပိတ်ဆို့မှုမဖြစ်စေသော I/O လုပ်ဆောင်ချက်များ
- **Connection Pooling**: HTTP client များကို ထိရောက်စွာ စီမံခန့်ခွဲခြင်း
- **Caching**: စွမ်းဆောင်ရည်မြှင့်တင်ရန် တုံ့ပြန်ချက်များကို cache လုပ်ခြင်း
- **Resource Management**: မှန်ကန်စွာ ဖယ်ရှားခြင်းနှင့် ရှင်းလင်းခြင်းဆိုင်ရာ ပုံစံများ

### အရွယ်အစားချဲ့ထွင်နိုင်စွမ်း

- **Thread Safety**: Agent များကို တစ်ပြိုင်နက်တည်း လုပ်ဆောင်နိုင်ရန် ပံ့ပိုးမှု
- **Resource Pooling**: ရင်းမြစ်များကို ထိရောက်စွာ အသုံးချခြင်း
- **Load Management**: တောင်းဆိုနှုန်းကန့်သတ်ခြင်းနှင့် backpressure ကို ကိုင်တွယ်ခြင်း
- **Monitoring**: စွမ်းဆောင်ရည်တိုင်းတာချက်များနှင့် health check များ

## 🚀 ထုတ်လုပ်မှုပတ်ဝန်းကျင်တွင် အသုံးပြုခြင်း

- **Configuration Management**: ပတ်ဝန်းကျင်အလိုက် သီးခြားသတ်မှတ်ချက်များ
- **Logging Strategy**: ဆက်စပ်မှု ID များပါဝင်သော ဖွဲ့စည်းပုံကျ logging
- **Error Handling**: သင့်လျော်စွာ ပြန်လည်ကောင်းမွန်အောင် ဆောင်ရွက်နိုင်သည့် ကမ္ဘာလုံးဆိုင်ရာ exception ကိုင်တွယ်မှု
- **Monitoring**: Application Insights နှင့် စွမ်းဆောင်ရည်ကောင်တာများ
- **Testing**: Unit test များ၊ integration test များနှင့် load test ပုံစံများ

.NET ဖြင့် လုပ်ငန်းသုံးအဆင့် ဉာဏ်ရည်မြင့် agent များ တည်ဆောက်ရန် အသင့်ဖြစ်ပြီလား။ ခိုင်မာသည့်အရာတစ်ခုကို အတူတကွ ဗိသုကာပုံစံ ရေးဆွဲကြရအောင်! 🏢✨

## 🚀 စတင်အသုံးပြုခြင်း

ဤနမူနာရှိ agent များသည် process အတွင်းတွင် လုပ်ဆောင်သည်။ ၎င်းတို့သည် model inference အတွက် project Responses API ကို ခေါ်ဆိုကြပြီး Foundry တွင် မှတ်ပုံတင်ထားသော agent ဗားရှင်းများ မဟုတ်ပါ။ သတ်မှတ်ထားသော SDK package များက Responses နှင့် tool အမျိုးအစားအချို့ကို စမ်းသပ်ဆဲအဖြစ် သတ်မှတ်ထားပြီး ဥပမာများတွင် ထို diagnostic များကို အတိအလင်း ဖွင့်ထားသည်။

### လိုအပ်ချက်များ

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) သို့မဟုတ် ထို့ထက်မြင့်သောဗားရှင်း
- Microsoft Foundry project နှင့် Responses အသုံးပြုနိုင်သော model deployment ပါဝင်သည့် [Azure subscription](https://azure.microsoft.com/free/) တစ်ခု
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — `az login` ဖြင့် ဝင်ရောက်ပါ

### လိုအပ်သော ပတ်ဝန်းကျင် ကိန်းရှင်များ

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

### နမူနာကုဒ်

ကုဒ်နမူနာကို လုပ်ဆောင်ရန်၊

```bash
# zsh/bash
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

သို့မဟုတ် dotnet CLI ကို အသုံးပြုပါ-

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

ကုဒ်အပြည့်အစုံကို [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) တွင် ကြည့်ပါ။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->