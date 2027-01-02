# 🌍 Microsoft Agent Framework ဖြင့် AI ခရီးသွားအေးဂျင့် (.NET)

## 📋 အခြေအနေအကျဉ်းချုပ်

ဤဥပမာတွင် .NET အတွက် Microsoft Agent Framework ကို အသုံးပြု၍ ဉာဏ်ရည်မြင့် ခရီးစဉ်စီစဉ်ရေးအေးဂျင့်တစ်ခု တည်ဆောက်ပုံကို ပြသထားသည်။ အေးဂျင့်သည် ကမ္ဘာတစ်ဝန်းရှိ ကျပန်းရွေးချယ်ထားသော နေရာများအတွက် တစ်ရက်တာခရီးစဉ်အစီအစဉ်များကို ကိုယ်ပိုင်စိတ်ကြိုက် အလိုအလျောက် ဖန်တီးပေးနိုင်သည်။

### အဓိကလုပ်ဆောင်နိုင်စွမ်းများ

- 🎲 **ခရီးသွားမည့်နေရာကို ကျပန်းရွေးချယ်ခြင်း**: အပန်းဖြေခရီးသွားနေရာများကို ရွေးချယ်ရန် စိတ်ကြိုက်ကိရိယာတစ်ခုကို အသုံးပြုသည်
- 🗺️ **ဉာဏ်ရည်မြင့် ခရီးစဉ်စီစဉ်ခြင်း**: နေ့အလိုက် အသေးစိတ်ခရီးစဉ်အစီအစဉ်များကို ဖန်တီးပေးသည်
- 🔄 **အချိန်နှင့်တစ်ပြေးညီ တိုက်ရိုက်ထုတ်လွှင့်ခြင်း**: ချက်ချင်းတုံ့ပြန်မှုနှင့် တိုက်ရိုက်ထုတ်လွှင့်တုံ့ပြန်မှု နှစ်မျိုးလုံးကို ပံ့ပိုးသည်
- 🛠️ **စိတ်ကြိုက်ကိရိယာ ပေါင်းစည်းခြင်း**: အေးဂျင့်၏ လုပ်ဆောင်နိုင်စွမ်းများကို မည်သို့တိုးချဲ့ရမည်ကို ပြသသည်

## 🔧 နည်းပညာဆိုင်ရာ ဖွဲ့စည်းပုံ

### အဓိကနည်းပညာများ

- **Microsoft Agent Framework**: AI အေးဂျင့်များ ဖန်တီးရန်အတွက် နောက်ဆုံးပေါ် .NET အကောင်အထည်ဖော်မှု
- **Microsoft Foundry (Responses API)**: မော်ဒယ်ကို လုပ်ဆောင်စေရန် Microsoft Foundry Responses API ကို အသုံးပြုသည်
- **Azure Identity**: လုံခြုံစွာ ဝင်ရောက်အတည်ပြုခြင်းအတွက် `AzureCliCredential` (`az login`)
- **လုံခြုံသော ဖွဲ့စည်းသတ်မှတ်မှု**: ပတ်ဝန်းကျင်အလိုက် endpoint များကို စီမံခန့်ခွဲခြင်း

### အဓိကအစိတ်အပိုင်းများ

1. **AIAgent**: စကားဝိုင်းစီးဆင်းမှုကို ကိုင်တွယ်သည့် အဓိကအေးဂျင့် စီမံညွှန်ကြားသူ
2. **စိတ်ကြိုက်ကိရိယာများ**: `GetRandomDestination()` အေးဂျင့်က အသုံးပြုနိုင်သော function
3. **Responses Client**: Microsoft Foundry Responses ကို အခြေခံထားသော စကားဝိုင်းမျက်နှာပြင်
4. **တိုက်ရိုက်ထုတ်လွှင့်မှု ပံ့ပိုးခြင်း**: အချိန်နှင့်တစ်ပြေးညီ တုံ့ပြန်မှုများ ဖန်တီးနိုင်စွမ်း

### ပေါင်းစည်းမှုပုံစံ

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 စတင်အသုံးပြုခြင်း

ဤနမူနာရှိ အေးဂျင့်များသည် ပရိုဂရမ်လုပ်ဆောင်နေစဉ်အတွင်း အလုပ်လုပ်သည်။ မော်ဒယ်ကို လုပ်ဆောင်စေရန် ပရောဂျက်၏ Responses API ကို ခေါ်သုံးပြီး Foundry တွင် မှတ်ပုံတင်ထားသော အေးဂျင့်ဗားရှင်းများ မဟုတ်ပါ။ သတ်မှတ်ထားသော SDK ပက်ကေ့ဂျ်များတွင် Responses နှင့် tool အမျိုးအစားအချို့ကို စမ်းသပ်ဆဲအဖြစ် သတ်မှတ်ထားသည်။ ဥပမာများတွင် ထိုရောဂါရှာဖွေမှု သတိပေးချက်များကို အတိအလင်း လက်ခံအသုံးပြုထားသည်။

### လိုအပ်ချက်များ

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) သို့မဟုတ် ထို့ထက်မြင့်သော
- တစ်ခုသော [Azure subscription](https://azure.microsoft.com/free/) Microsoft Foundry ပရောဂျက်တစ်ခုနှင့် Responses ကို ပံ့ပိုးသော မော်ဒယ် deployment တစ်ခုပါဝင်သည့်
- အဆိုပါ [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — ဖြင့် ဝင်ရောက်ပါ `az login`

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

ကုဒ်နမူနာကို လုပ်ဆောင်ရန်

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

သို့မဟုတ် dotnet CLI ကို အသုံးပြု၍

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

ကြည့်ရှုပါ [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) ကုဒ်အပြည့်အစုံကို ကြည့်ရန်။

## 🎓 အဓိကမှတ်သားစရာများ

1. **အေးဂျင့်ဖွဲ့စည်းပုံ**: Microsoft Agent Framework သည် .NET တွင် AI အေးဂျင့်များ တည်ဆောက်ရန် ရှင်းလင်းပြီး အမျိုးအစားလုံခြုံမှုရှိသော နည်းလမ်းကို ပံ့ပိုးပေးသည်
2. **ကိရိယာပေါင်းစည်းခြင်း**: အောက်ပါဖြင့် အလှဆင်ထားသော function များ `[Description]` attribute များသည် အေးဂျင့်အတွက် အသုံးပြုနိုင်သော ကိရိယာများ ဖြစ်လာသည်
3. **ဖွဲ့စည်းသတ်မှတ်မှု စီမံခန့်ခွဲခြင်း**: ပတ်ဝန်းကျင်ကိန်းရှင်များနှင့် လုံခြုံသော အထောက်အထားစိစစ်မှု ကိုင်တွယ်ခြင်းတို့သည် .NET ၏ အကောင်းဆုံးကျင့်ထုံးများကို လိုက်နာသည်
4. **Microsoft Foundry Responses API**: အေးဂျင့်သည် Azure.AI.Projects SDK မှတစ်ဆင့် Microsoft Foundry Responses API ကို အသုံးပြုသည်

## 🔗 ထပ်ဆောင်းအရင်းအမြစ်များ

- [Microsoft Agent Framework စာရွက်စာတမ်းများ](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDK များ](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->