# 🌍 Microsoft Agent Framework ဖြင့် AI ခရီးသွားအေးဂျင့် (.NET)

## 📋 အခြေအနေ ခြုံငုံသုံးသပ်ချက်

ဤဥပမာတွင် .NET အတွက် Microsoft Agent Framework ကို အသုံးပြု၍ ဉာဏ်ရည်မြင့် ခရီးစဉ်စီစဉ်ရေး အေးဂျင့်တစ်ခု တည်ဆောက်ပုံကို ပြသထားသည်။ အေးဂျင့်သည် ကမ္ဘာတစ်ဝန်းရှိ ကျပန်းခရီးဆုံးနေရာများအတွက် တစ်ရက်တာခရီးစဉ်အစီအစဉ်များကို အလိုအလျောက် ဖန်တီးပေးနိုင်သည်။

### အဓိက လုပ်ဆောင်နိုင်မှုများ:

- 🎲 **ကျပန်း ခရီးဆုံးနေရာ ရွေးချယ်ခြင်း**: အပန်းဖြေခရီးနေရာများကို ရွေးချယ်ရန် စိတ်ကြိုက်ကိရိယာတစ်ခုကို အသုံးပြုသည်
- 🗺️ **ဉာဏ်ရည်မြင့် ခရီးစဉ် စီစဉ်ခြင်း**: နေ့အလိုက် အသေးစိတ် ခရီးစဉ်အစီအစဉ်များ ဖန်တီးသည်
- 🔄 **အချိန်နှင့်တပြေးညီ ထုတ်လွှင့်တုံ့ပြန်မှု**: ချက်ချင်းတုံ့ပြန်မှုနှင့် ထုတ်လွှင့်တုံ့ပြန်မှု နှစ်မျိုးစလုံးကို ပံ့ပိုးသည်
- 🛠️ **စိတ်ကြိုက်ကိရိယာ ပေါင်းစည်းခြင်း**: အေးဂျင့်၏ လုပ်ဆောင်နိုင်စွမ်းများကို မည်သို့တိုးချဲ့ရမည်ကို ပြသသည်

## 🔧 နည်းပညာဆိုင်ရာ ဗိသုကာ

### အဓိက နည်းပညာများ

- **Microsoft Agent Framework**: AI အေးဂျင့် ဖွံ့ဖြိုးရေးအတွက် .NET ၏ နောက်ဆုံးအကောင်အထည်ဖော်မှု
- **Microsoft Foundry (Responses API)**: မော်ဒယ် အနုမာနထုတ်ခြင်းအတွက် Microsoft Foundry Responses API ကို အသုံးပြုသည်
- **Azure Identity**: မှတစ်ဆင့် လုံခြုံစွာ အကောင့်ဝင်ခြင်း `AzureCliCredential` (`az login`)
- **လုံခြုံသော ဖွဲ့စည်းသတ်မှတ်မှု**: ပတ်ဝန်းကျင်အပေါ် အခြေခံသော endpoint စီမံခန့်ခွဲမှု

### အဓိက အစိတ်အပိုင်းများ

1. **AIAgent**: စကားဝိုင်းစီးဆင်းမှုကို ကိုင်တွယ်သည့် အဓိက အေးဂျင့်ညှိနှိုင်းထိန်းချုပ်သူ
2. **စိတ်ကြိုက်ကိရိယာများ**: `GetRandomDestination()` အေးဂျင့်အတွက် ရရှိနိုင်သော ဖန်ရှင်
3. **Responses Client**: Microsoft Foundry Responses အခြေပြု စကားဝိုင်း အင်တာဖေ့စ်
4. **ထုတ်လွှင့်မှု ပံ့ပိုးမှု**: အချိန်နှင့်တပြေးညီ တုံ့ပြန်မှုများ ဖန်တီးနိုင်စွမ်း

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

ဤနမူနာရှိ အေးဂျင့်များသည် လုပ်ငန်းစဉ်အတွင်း လုပ်ဆောင်သည်။ မော်ဒယ် အနုမာနထုတ်ခြင်းအတွက် ပရောဂျက်၏ Responses API ကို ခေါ်ဆိုကြပြီး Foundry တွင် မှတ်ပုံတင်ထားသော အေးဂျင့်ဗားရှင်းများ မဟုတ်ပါ။ သတ်မှတ်ပိတ်ထားသော SDK ပက်ကေ့ဂျ်များတွင် Responses နှင့် ကိရိယာအမျိုးအစားအချို့ကို စမ်းသပ်ဆဲအဖြစ် သတ်မှတ်ထားသည်။ ဥပမာများတွင် ထိုသတိပေးချက်များအတွက် အတိအလင်း ခွင့်ပြုထားသည်။

### ကြိုတင်လိုအပ်ချက်များ

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) သို့မဟုတ် ထို့ထက်မြင့်သော
- တစ်ခုသော [Azure subscription](https://azure.microsoft.com/free/) Microsoft Foundry ပရောဂျက်နှင့် Responses ကို ပံ့ပိုးသော မော်ဒယ် deployment ပါရှိသည့်
- အဆိုပါ [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — ဖြင့် အကောင့်ဝင်ပါ `az login`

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
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

သို့မဟုတ် dotnet CLI ကို အသုံးပြု၍:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

ကြည့်ရှုပါ [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) ကုဒ်အပြည့်အစုံအတွက်။

## 🎓 အဓိက သင်ခန်းစာများ

1. **အေးဂျင့် ဗိသုကာ**: Microsoft Agent Framework သည် .NET တွင် AI အေးဂျင့်များ တည်ဆောက်ရန် ရှင်းလင်းပြီး အမျိုးအစားလုံခြုံသော နည်းလမ်းကို ပံ့ပိုးပေးသည်
2. **ကိရိယာ ပေါင်းစည်းခြင်း**: ဖြင့် အလှဆင်ထားသော ဖန်ရှင်များ `[Description]` အရည်အသွေးသတ်မှတ်ချက်များသည် အေးဂျင့်အတွက် ရရှိနိုင်သော ကိရိယာများ ဖြစ်လာသည်
3. **ဖွဲ့စည်းသတ်မှတ်မှု စီမံခန့်ခွဲခြင်း**: ပတ်ဝန်းကျင် ကိန်းရှင်များနှင့် လုံခြုံသော အထောက်အထားစိစစ်မှု ကိုင်တွယ်ခြင်းသည် .NET ၏ အကောင်းဆုံး လုပ်ထုံးလုပ်နည်းများကို လိုက်နာသည်
4. **Microsoft Foundry Responses API**: အေးဂျင့်သည် Azure.AI.Projects SDK မှတစ်ဆင့် Microsoft Foundry Responses API ကို အသုံးပြုသည်

## 🔗 ထပ်ဆောင်း အရင်းအမြစ်များ

- [Microsoft Agent Framework စာရွက်စာတမ်းများ](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDK များ](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET တစ်ဖိုင်တည်း အက်ပ်များ](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->