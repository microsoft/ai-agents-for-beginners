# 🎯 Azure OpenAI (Responses API) ဖြင့် စီမံကိန်းချမှတ်ခြင်းနှင့် ဒီဇိုင်းပုံစံများ (.NET)

## 📋 သင်ယူရန်ရည်ရွယ်ချက်များ

ဒီ notebook မှာ Microsoft Agent Framework ကို အသုံးပြုကာ .NET ဖြင့် Azure OpenAI (Responses API) အသုံးပြု၍ ထိပ်တန်းအဆင့် စဉ်ဆက်မပြတ် စီမံကိန်းချမှုနှင့် ဒီဇိုင်းပုံစံများကို ဖော်ပြပေးသည်။ အခက်ခဲများကို ခွဲခြမ်းစိတ်ဖြာ၍ ပြတင်းပေါက်များစွာဖြင့် ဖြေရှင်းနိုင်သော agent များကို ဖန်တီးနိုင်ခြင်း၊ မျိုးစုံအဆင့်ဆင့် ဖြေရှင်းချက်များ စီမံကိန်းချခြင်းနှင့် .NET ၏ enterprise features များဖြင့် အချိုးကျစွာ လုပ်ဆောင်နိုင်စေရန် သင်တွေ့မြင်လိမ့်မည်။

## ⚙️ လိုအပ်ချက်များနှင့် တပ်ဆင်ခြင်း

**ဖွံ့ဖြိုးတိုးတက်ထားသောပတ်ဝန်းကျင်:**
- .NET 9.0 SDK သို့မဟုတ် မြင့်မားသော ဗားရှင်း
- Visual Studio 2022 သို့မဟုတ် C# extension ပါရှိသည့် VS Code
- Azure subscription တစ်ခု၊ Azure OpenAI resource နှင့် model deployment ပါဝင်ရမည်
- Azure CLI — `az login` ဖြင့် ဝင်ရောက် ခွင့်ပြုသည်

**လိုအပ်သည့် dependencies:**
```xml
<PackageReference Include="Microsoft.Extensions.AI" Version="10.*" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.*-*" />
<PackageReference Include="Microsoft.Agents.AI.OpenAI" Version="1.*-*" />
<PackageReference Include="Azure.AI.OpenAI" Version="2.1.0" />
<PackageReference Include="Azure.Identity" Version="1.13.1" />
<PackageReference Include="DotNetEnv" Version="3.1.1" />
```

**ပတ်ဝန်းကျင် ဆက်တင် (.env ဖိုင်):**
```env
AZURE_OPENAI_ENDPOINT=https://<your-resource>.openai.azure.com
AZURE_OPENAI_DEPLOYMENT=gpt-5-mini
```

## ကုဒ်ကို လည်ပတ်ခြင်း

ဒီမိနစ်သင်ခန်းစာတွင် .NET Single File App တစ်ခုကို ဖေါ်ပြထားသည်။ လည်ပတ်ရန် -

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

ဒါမှမဟုတ် dotnet run command ကို အသုံးပြုနိုင်သည်။

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## ကုဒ်အကောင်အထည်ဖော်ခြင်း

ပြည့်စုံသော အကောင်အထည်ဖော်ခြင်းကို `07-dotnet-agent-framework.cs` တွင်တွေ့နိုင်ပြီး၊ အောက်ဖော်ပြပါအချက်များကို ဖော်ပြသည်။

- DotNetEnv ဖြင့် ပတ်ဝန်းကျင် ဆက်တင်များကို လူသိရှင်ကြား ပြုလုပ်ခြင်း
- Azure OpenAI client ကို ပြင်ဆင်ခြင်းနှင့် `GetChatClient().AsAIAgent()` အသုံးပြုကာ AI agent ဖန်တီးခြင်း
- JSON serialization ဖြင့် စနစ်တကျ အချက်အလက် မော်ဒယ်များ (Plan နှင့် TravelPlan) သတ်မှတ်ခြင်း
- JSON schema အသုံးပြုကာ စနစ်တကျ ထွက်ရှိထားသော AI agent ဖန်တီးခြင်း
- အမျိုးအစားလုံခြုံသော တုံ့ပြန်မှုများဖြင့် စီမံကိန်း တင်သွင်းမှုများ လုပ်ဆောင်ခြင်း

## အဓိကအယူအဆများ

### အမျိုးအစားလုံခြုံသော မော်ဒယ်များဖြင့် စနစ်တကျ စီမံကိန်းချခြင်း

agent သည် အမျိုးအစား ဖတ်နိုင်သော စီမံကိန်းထွက်ရှိမှုများကို သတ်မှတ်ရန် C# class များကို အသုံးပြုသည်။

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

### စနစ်တကျ ထွက်ရှိမှုများအတွက် JSON Schema

agent တွင် TravelPlan schema နှင့် ကိုက်ညီသော တုံ့ပြန်မှုများ ပြန်ပေးရန် ဖွဲ့စည်းထားသည်။

```csharp
ChatClientAgentOptions agentOptions = new()
{
    Name = AGENT_NAME,
    ChatOptions = new()
    {
        Instructions = AGENT_INSTRUCTIONS,
        ResponseFormat = ChatResponseFormatJson.ForJsonSchema(
            schema: AIJsonUtilities.CreateJsonSchema(typeof(TravelPlan)),
            schemaName: "TravelPlan",
            schemaDescription: "Travel Plan with main_task and subtasks")
    }
};
```

### စီမံကိန်း agent အိတ္တိအချက်များ

planner သည် `ChatOptions.Instructions` မှတဆင့် လမ်းညွှန်ချက်များရယူပြီး အောက်ပါ agent များအား အပိုင်းခွဲ တာဝန်များ ခန့်အပ်သည်။

- FlightBooking: သွားလာလေယာဉ်လက်မှတ် ဝယ်ယူခြင်းနှင့် လေယာဉ်အချက်အလက် ပံ့ပိုးခြင်း
- HotelBooking: ဟိုတယ် လက်မှတ် ဝယ်ယူခြင်းနှင့် ဟိုတယ်အချက်အလက်ပံ့ပိုးခြင်း
- CarRental: မော်တော်ယာဉ် ငှားရမ်းခြင်းနှင့် အချက်အလက်ပံ့ပိုးခြင်း
- ActivitiesBooking: လှုပ်ရှားမှုများ ဝယ်ယူခြင်းနှင့် လှုပ်ရှားမှုအချက်အလက် ပံ့ပိုးခြင်း
- DestinationInfo: သွားရောက်မည့်နေရာအချက်အလက် ပေးပို့ခြင်း
- DefaultAgent: ယေဘုယျ တုံ့ပြန်မှုများကို ကိုင်တွယ်ပေးခြင်း

## မျှော်မှန်းထားသော ထွက်ရှိမှု

သွားရောက်စီမံကိန်း တောင်းဆိုမှုဖြင့် agent ကို လည်ပတ်သည့်အခါ၊ agent သည် တောင်းဆိုမှုကို ခွဲခြမ်းစိတ်ဖြာပြီး၊ ကျွမ်းကျင်သော agent များတင်ပြထားသော အလုပ်တာဝန်များနှင့် အညီ စနစ်တကျ စီမံကိန်းတစ်ခုကို TravelPlan schema အညီ JSON ပုံစံဖြင့် ထုတ်ပေးမည်။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->