# 🎯 Microsoft Foundry ဖြင့် စီမံကိန်းရေးဆွဲခြင်းနှင့် ဒီဇိုင်းပုံစံများ (Responses API) (.NET)

## 📋 သင်ယူမှုရည်မှန်းချက်များ

ဤ notebook တွင် Microsoft Foundry နှင့် .NET ရှိ Microsoft Agent Framework ကို အသုံးပြု၍ ဉာဏ်ရည်မြင့်အေးဂျင့်များ တည်ဆောက်ရာတွင် လုပ်ငန်းသုံးအဆင့် စီမံကိန်းရေးဆွဲခြင်းနှင့် ဒီဇိုင်းပုံစံများကို သရုပ်ပြထားသည် (Responses API). .NET ၏ လုပ်ငန်းသုံးအင်္ဂါရပ်များနှင့်အတူ ရှုပ်ထွေးသောပြဿနာများကို အပိုင်းပိုင်းခွဲခြမ်းနိုင်ခြင်း၊ အဆင့်များစွာပါဝင်သော ဖြေရှင်းနည်းများကို စီမံရေးဆွဲနိုင်ခြင်းနှင့် ရှုပ်ထွေးသောလုပ်ငန်းစဉ်များကို လုပ်ဆောင်နိုင်ခြင်းတို့ရှိသည့် အေးဂျင့်များ ဖန်တီးနည်းကို သင်လေ့လာရမည်။

## ⚙️ ကြိုတင်လိုအပ်ချက်များနှင့် စနစ်ထည့်သွင်းခြင်း

ဤနမူနာရှိ အေးဂျင့်များသည် လုပ်ငန်းစဉ်အတွင်းတွင် လုပ်ဆောင်သည်။ မော်ဒယ်မှ ခန့်မှန်းထုတ်ပေးမှုအတွက် ပရောဂျက်၏ Responses API ကို ခေါ်ဆိုကြသည်။ ၎င်းတို့သည် Foundry တွင် မှတ်ပုံတင်ထားသော အေးဂျင့်ဗားရှင်းများ မဟုတ်ပါ။ သတ်မှတ်ထားသော SDK ပက်ကေ့ဂျ်အချို့တွင် Responses နှင့် tool အမျိုးအစားအချို့ကို စမ်းသပ်ဆဲအဖြစ် သတ်မှတ်ထားပြီး၊ ဥပမာများတွင် အဆိုပါ diagnostics များကို အတိအလင်း ဖွင့်ထားသည်။

**ဖွံ့ဖြိုးရေးပတ်ဝန်းကျင်:**
- .NET 10 SDK သို့မဟုတ် နောက်ပိုင်းဗားရှင်း
- .NET 10 ကို ပံ့ပိုးသော Visual Studio သို့မဟုတ် C# တိုးချဲ့မှုပါသော VS Code
- Microsoft Foundry ပရောဂျက်နှင့် Responses ကို ပံ့ပိုးသော မော်ဒယ် deployment ပါဝင်သည့် Azure စာရင်းသွင်းမှု
- Azure CLI — ဖြင့် ဝင်ရောက်ပါ `az login`

**လိုအပ်သော မှီခိုမှုများ:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**ပတ်ဝန်းကျင်ဖွဲ့စည်းပုံ (.env ဖိုင်):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## ကုဒ်ကို လုပ်ဆောင်ခြင်း

ဤသင်ခန်းစာတွင် .NET Single File App ဖြင့် အကောင်အထည်ဖော်ထားသည်။ ၎င်းကို လုပ်ဆောင်ရန်:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

သို့မဟုတ် dotnet run ကွန်မန်းကို အသုံးပြုပါ:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## ကုဒ်အကောင်အထည်ဖော်မှု

အပြည့်အစုံ အကောင်အထည်ဖော်ထားသော ကုဒ်ကို `07-dotnet-agent-framework.cs`တွင် ကြည့်ရှုနိုင်ပြီး၊ အောက်ပါတို့ကို သရုပ်ပြထားသည်:

- DotNetEnv ဖြင့် ပတ်ဝန်းကျင်ဖွဲ့စည်းပုံကို တင်ခြင်း
- Microsoft Foundry client ကို စီစဉ်သတ်မှတ်ပြီး အသုံးပြု၍ AI အေးဂျင့်တစ်ခု ဖန်တီးခြင်း `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- ဖွဲ့စည်းပုံရှိသော ဒေတာမော်ဒယ်များကို သတ်မှတ်ခြင်း (Plan နှင့် TravelPlan) တို့ကို JSON serialization ဖြင့် အသုံးပြုခြင်း
- JSON schema ကို အသုံးပြုပြီး ဖွဲ့စည်းပုံရှိသော output ဖြင့် AI အေးဂျင့်တစ်ခု ဖန်တီးခြင်း
- အမျိုးအစားလုံခြုံမှုရှိသော တုံ့ပြန်မှုများဖြင့် စီမံကိန်းရေးဆွဲမှု တောင်းဆိုချက်များကို လုပ်ဆောင်ခြင်း

## အဓိကအယူအဆများ

### အမျိုးအစားလုံခြုံမှုရှိသော မော်ဒယ်များဖြင့် ဖွဲ့စည်းပုံရှိသည့် စီမံကိန်းရေးဆွဲခြင်း

အေးဂျင့်သည် C# အတန်းများကို အသုံးပြု၍ စီမံကိန်းရေးဆွဲမှုရလဒ်များ၏ ဖွဲ့စည်းပုံကို သတ်မှတ်သည်:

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

### ဖွဲ့စည်းပုံရှိသော Output များအတွက် JSON Schema

TravelPlan schema နှင့် ကိုက်ညီသော တုံ့ပြန်မှုများ ပြန်ပေးရန် အေးဂျင့်ကို စီစဉ်သတ်မှတ်ထားသည်:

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

### စီမံကိန်းရေးဆွဲသည့် အေးဂျင့်၏ ညွှန်ကြားချက်များ

စီမံကိန်းရေးဆွဲသူသည် ၎င်း၏ လမ်းကြောင်းသတ်မှတ်ရေး ညွှန်ကြားချက်များကို `ChatOptions.Instructions` မှတစ်ဆင့် ရယူပြီး၊ အောက်တွင်ဖော်ပြထားသော အေးဂျင့်များထံ အလုပ်ငယ်များကို ခွဲဝေပေးရန် ၎င်းတို့ကို အသုံးပြုသည်။

- FlightBooking: လေယာဉ်ခရီးစဉ်များ ကြိုတင်မှာယူခြင်းနှင့် လေယာဉ်ခရီးစဉ်ဆိုင်ရာ အချက်အလက်များ ပေးခြင်းအတွက်
- HotelBooking: ဟိုတယ်များ ကြိုတင်မှာယူခြင်းနှင့် ဟိုတယ်ဆိုင်ရာ အချက်အလက်များ ပေးခြင်းအတွက်
- CarRental: ကားများ ငှားရမ်းခြင်းနှင့် ကားငှားရမ်းမှုဆိုင်ရာ အချက်အလက်များ ပေးခြင်းအတွက်
- ActivitiesBooking: လှုပ်ရှားမှုများ ကြိုတင်မှာယူခြင်းနှင့် လှုပ်ရှားမှုဆိုင်ရာ အချက်အလက်များ ပေးခြင်းအတွက်
- DestinationInfo: ခရီးဆုံးနေရာများအကြောင်း အချက်အလက်များ ပေးခြင်းအတွက်
- DefaultAgent: ယေဘုယျတောင်းဆိုချက်များကို ကိုင်တွယ်ရန်

## မျှော်မှန်းထားသော ရလဒ်

ခရီးသွားအစီအစဉ်ရေးဆွဲရန် တောင်းဆိုချက်ဖြင့် အေးဂျင့်ကို လုပ်ဆောင်သောအခါ၊ ၎င်းသည် တောင်းဆိုချက်ကို ခွဲခြမ်းစိတ်ဖြာပြီး သင့်လျော်သော အလုပ်တာဝန်များကို အထူးပြုအေးဂျင့်များထံ ခွဲဝေပေးသည့် ဖွဲ့စည်းပုံရှိသော အစီအစဉ်တစ်ခုကို ဖန်တီးမည်ဖြစ်သည်။ ၎င်းကို TravelPlan schema နှင့် ကိုက်ညီသော JSON ပုံစံဖြင့် ဖော်ပြမည်။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->