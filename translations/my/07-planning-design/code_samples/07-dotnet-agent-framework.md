# 🎯 Microsoft Foundry (Responses API) (.NET) ဖြင့် အစီအစဉ်ရေးဆွဲခြင်းနှင့် ဒီဇိုင်းပုံစံများ

## 📋 သင်ယူရမည့် ရည်မှန်းချက်များ

ဤမှတ်စုစာအုပ်တွင် Microsoft Foundry (Responses API) နှင့် .NET ရှိ Microsoft Agent Framework ကို အသုံးပြု၍ ဉာဏ်ရည်မြင့် အေးဂျင့်များ တည်ဆောက်ရာတွင် အသုံးပြုသည့် လုပ်ငန်းအဆင့်မီ အစီအစဉ်ရေးဆွဲမှုနှင့် ဒီဇိုင်းပုံစံများကို သရုပ်ပြထားသည်။ ရှုပ်ထွေးသော ပြဿနာများကို အပိုင်းခွဲခြင်း၊ အဆင့်များစွာပါသော ဖြေရှင်းချက်များကို စီစဉ်ခြင်းနှင့် .NET ၏ လုပ်ငန်းဆိုင်ရာ အင်္ဂါရပ်များဖြင့် ရှုပ်ထွေးဆန်းပြားသော လုပ်ငန်းစဉ်များကို လုပ်ဆောင်နိုင်သည့် အေးဂျင့်များ ဖန်တီးနည်းကို သင်ယူရမည်။

## ⚙️ လိုအပ်ချက်များနှင့် စနစ်ထည့်သွင်းခြင်း

ဤနမူနာရှိ အေးဂျင့်များသည် လုပ်ငန်းစဉ်အတွင်းတွင် အလုပ်လုပ်သည်။ မော်ဒယ်အတွက် ကောက်ချက်ချခြင်းကို လုပ်ဆောင်ရန် ပရောဂျက်၏ Responses API ကို ခေါ်ဆိုကြပြီး၊ ၎င်းတို့သည် Foundry တွင် မှတ်ပုံတင်ထားသော အေးဂျင့်ဗားရှင်းများ မဟုတ်ပါ။ သတ်မှတ်ထားသော SDK ပက်ကေ့ဂျ်များတွင် Responses နှင့် tool အမျိုးအစားအချို့ကို စမ်းသပ်ဆဲအဖြစ် သတ်မှတ်ထားပြီး၊ ဥပမာများတွင် ထို diagnostic သတိပေးချက်များအတွက် ရှင်းလင်းစွာ ခွင့်ပြုထားသည်။

**ဖွံ့ဖြိုးရေးပတ်ဝန်းကျင်:**
- .NET 10 SDK သို့မဟုတ် ထို့ထက်မြင့်သောဗားရှင်း
- .NET 10 ကို ပံ့ပိုးသော Visual Studio သို့မဟုတ် C# extension ပါသော VS Code
- Microsoft Foundry ပရောဂျက်နှင့် Responses ကို ပံ့ပိုးသော မော်ဒယ် deployment တစ်ခုရှိသည့် Azure စာရင်းသွင်းမှု
- Azure CLI — `az login` ဖြင့် ဝင်ရောက်ပါ

**လိုအပ်သော မှီခိုမှုများ:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**ပတ်ဝန်းကျင် ပြင်ဆင်သတ်မှတ်ခြင်း (.env ဖိုင်):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## ကုဒ်ကို လုပ်ဆောင်ခြင်း

ဤသင်ခန်းစာတွင် .NET Single File App အကောင်အထည်ဖော်မှု ပါဝင်သည်။ ၎င်းကို လုပ်ဆောင်ရန်:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

သို့မဟုတ် dotnet run command ကို အသုံးပြုပါ:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## ကုဒ်အကောင်အထည်ဖော်မှု

အကောင်အထည်ဖော်မှု အပြည့်အစုံကို `07-dotnet-agent-framework.cs` တွင် ရရှိနိုင်ပြီး၊ ၎င်းတွင် အောက်ပါတို့ကို သရုပ်ပြထားသည်:

- DotNetEnv ဖြင့် ပတ်ဝန်းကျင်ပြင်ဆင်မှုကို ဖွင့်ခြင်း
- Microsoft Foundry client ကို ပြင်ဆင်သတ်မှတ်ခြင်းနှင့် `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()` ကို အသုံးပြု၍ AI အေးဂျင့်တစ်ခု ဖန်တီးခြင်း
- JSON serialization ဖြင့် ဖွဲ့စည်းပုံသတ်မှတ်ထားသော ဒေတာမော်ဒယ်များ (Plan နှင့် TravelPlan) ကို သတ်မှတ်ခြင်း
- JSON schema ကို အသုံးပြု၍ ဖွဲ့စည်းပုံသတ်မှတ်ထားသော output ထုတ်ပေးသည့် AI အေးဂျင့်တစ်ခု ဖန်တီးခြင်း
- အမျိုးအစားဘေးကင်းသော တုံ့ပြန်မှုများဖြင့် အစီအစဉ်ရေးဆွဲမှု တောင်းဆိုချက်များကို လုပ်ဆောင်ခြင်း

## အဓိက သဘောတရားများ

### အမျိုးအစားဘေးကင်းသော မော်ဒယ်များဖြင့် ဖွဲ့စည်းပုံသတ်မှတ်ထားသော အစီအစဉ်ရေးဆွဲခြင်း

အစီအစဉ်ရေးဆွဲမှု output များ၏ ဖွဲ့စည်းပုံကို သတ်မှတ်ရန် အေးဂျင့်သည် C# class များကို အသုံးပြုသည်:

```csharp
public class Plan
{
    [JsonPropertyName("assigned_agent")]
    public string? Assigned_agent { get; set; }

    [JsonPropertyName("task_details")]
    public string? Task_details { get; set; }
}

public class TravelPlan
{
    [JsonPropertyName("main_task")]
    public string? Main_task { get; set; }

    [JsonPropertyName("subtasks")]
    public IList<Plan> Subtasks { get; set; }
}
```

### ဖွဲ့စည်းပုံသတ်မှတ်ထားသော Output များအတွက် JSON Schema

TravelPlan schema နှင့် ကိုက်ညီသော တုံ့ပြန်မှုများ ပြန်ပေးရန် အေးဂျင့်ကို ပြင်ဆင်သတ်မှတ်ထားသည်:

```csharp
ChatClientAgentOptions agentOptions = new()
{
    Name = AGENT_NAME,
    ChatOptions = new()
    {
        Instructions = AGENT_INSTRUCTIONS,
        ResponseFormat = ChatResponseFormatJson.ForJsonSchema(
            schema: AIJsonUtilities.CreateJsonSchema(typeof(TravelPlan), inferenceOptions: new()
            {
                TransformOptions = new() { DisallowAdditionalProperties = true, RequireAllProperties = true }
            }),
            schemaName: "TravelPlan",
            schemaDescription: "Travel Plan with main_task and subtasks")
    }
};
```

### အစီအစဉ်ရေးဆွဲသည့် အေးဂျင့်၏ ညွှန်ကြားချက်များ

အစီအစဉ်ရေးဆွဲသူသည် `ChatOptions.Instructions` မှတစ်ဆင့် လမ်းကြောင်းသတ်မှတ်ပေးသည့် ညွှန်ကြားချက်များကို လက်ခံရရှိပြီး၊ အောက်တွင် ဖော်ပြထားသော အေးဂျင့်များထံ အလုပ်ခွဲဝေပေးရန် ၎င်းတို့ကို အသုံးပြုသည်။

- FlightBooking: လေယာဉ်လက်မှတ်များ ဘွတ်ကင်လုပ်ရန်နှင့် လေယာဉ်ခရီးစဉ် အချက်အလက်များ ပေးရန်
- HotelBooking: ဟိုတယ်များ ဘွတ်ကင်လုပ်ရန်နှင့် ဟိုတယ်အချက်အလက်များ ပေးရန်
- CarRental: ကားများ ငှားရမ်းရန်နှင့် ကားငှားရမ်းမှု အချက်အလက်များ ပေးရန်
- ActivitiesBooking: လှုပ်ရှားမှုများ ဘွတ်ကင်လုပ်ရန်နှင့် လှုပ်ရှားမှုဆိုင်ရာ အချက်အလက်များ ပေးရန်
- DestinationInfo: ခရီးဆုံးနေရာများအကြောင်း အချက်အလက်များ ပေးရန်
- DefaultAgent: အထွေထွေ တောင်းဆိုချက်များကို ကိုင်တွယ်ရန်

## မျှော်မှန်းထားသော ရလဒ်

ခရီးသွားအစီအစဉ်ရေးဆွဲမှု တောင်းဆိုချက်တစ်ခုဖြင့် အေးဂျင့်ကို လုပ်ဆောင်သည့်အခါ၊ ၎င်းသည် တောင်းဆိုချက်ကို ခွဲခြမ်းစိတ်ဖြာပြီး TravelPlan schema နှင့် ကိုက်ညီသော JSON ပုံစံဖြင့်၊ သင့်လျော်သည့် အလုပ်တာဝန်များကို အထူးပြုအေးဂျင့်များထံ ခွဲဝေသတ်မှတ်ထားသော ဖွဲ့စည်းပုံပါ အစီအစဉ်တစ်ခုကို ထုတ်ပေးမည်။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->