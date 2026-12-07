# 🎯 Azure OpenAI (Responses API) (.NET) সহ পরিকল্পনা ও ডিজাইন প্যাটার্ন

## 📋 শেখার উদ্দেশ্যসমূহ

এই নোটবুকটি Microsoft Agent Framework ব্যবহার করে .NET এ Azure OpenAI (Responses API) ব্যবহার করে বুদ্ধিমান এজেন্ট তৈরির জন্য এন্টারপ্রাইজ-গ্রেড পরিকল্পনা এবং ডিজাইন প্যাটার্ন প্রদর্শন করে। আপনি শিখবেন কীভাবে এমন এজেন্ট তৈরি করতে হয় যা জটিল সমস্যাগুলো বিশ্লেষণ করতে পারে, বহু-ধাপ সমাধান পরিকল্পনা করতে পারে, এবং .NET এর এন্টারপ্রাইজ বৈশিষ্ট্যাদি ব্যবহার করে জটিল ওয়ার্কফ্লো কার্যকর করতে পারে।

## ⚙️ প্রয়োজনীয়তা ও সেটআপ

**ডেভেলপমেন্ট পরিবেশ:**
- .NET 9.0 SDK অথবা তার উপরে
- Visual Studio 2022 অথবা VS Code C# এক্সটেনশনসহ
- একটি Azure সাবস্ক্রিপশন যেখানে Azure OpenAI রিসোর্স এবং মডেল ডিপ্লয়মেন্ট আছে
- Azure CLI — `az login` দিয়ে সাইন ইন করুন

**প্রয়োজনীয় ডিপেনডেন্সিস:**
```xml
<PackageReference Include="Microsoft.Extensions.AI" Version="10.*" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.*-*" />
<PackageReference Include="Microsoft.Agents.AI.OpenAI" Version="1.*-*" />
<PackageReference Include="Azure.AI.OpenAI" Version="2.1.0" />
<PackageReference Include="Azure.Identity" Version="1.13.1" />
<PackageReference Include="DotNetEnv" Version="3.1.1" />
```

**পরিবেশ কনফিগারেশন (.env ফাইল):**
```env
AZURE_OPENAI_ENDPOINT=https://<your-resource>.openai.azure.com
AZURE_OPENAI_DEPLOYMENT=gpt-5-mini
```

## কোড চালানো

এই পাঠে একটি .NET সিঙ্গেল ফাইল অ্যাপ্লিকেশন ইমপ্লিমেন্টেশন অন্তর্ভুক্ত রয়েছে। চালাতে:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

অথবা dotnet run কমান্ড ব্যবহার করুন:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## কোড ইমপ্লিমেন্টেশন

পূর্ণ ইমপ্লিমেন্টেশন `07-dotnet-agent-framework.cs` এ পাওয়া যাবে, যা প্রদর্শন করে:

- DotNetEnv এর মাধ্যমে পরিবেশ কনফিগারেশন লোড করা
- Azure OpenAI ক্লায়েন্ট কনফিগার করা এবং `GetChatClient().AsAIAgent()` ব্যবহার করে AI এজেন্ট তৈরি করা
- JSON সিরিয়ালাইজেশনের মাধ্যমে স্ট্রাকচার্ড ডেটা মডেল (Plan এবং TravelPlan) সংজ্ঞায়িত করা
- JSON স্কিমা ব্যবহার করে স্ট্রাকচার্ড আউটপুট সহ AI এজেন্ট তৈরি করা
- টাইপ-সেফ রেসপন্স সহ পরিকল্পনা অনুরোধ কার্যকর করা

## মূল ধারণা

### টাইপ-সেফ মডেল দিয়ে স্ট্রাকচার্ড পরিকল্পনা

এজেন্ট পরিকল্পনার আউটপুটের কাঠামো সংজ্ঞায়িত করতে C# ক্লাস ব্যবহার করে:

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

### স্ট্রাকচার্ড আউটপুটের জন্য JSON স্কিমা

এজেন্টকে TravelPlan স্কিমার সাথে মিলে এমন রেসপন্স ফিরিয়ে দেওয়ার জন্য কনফিগার করা হয়েছে:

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

### পরিকল্পনা এজেন্টের নির্দেশাবলী

পরিকল্পনাকারী তার রাউটিং নির্দেশাবলী `ChatOptions.Instructions` এর মাধ্যমে পায় এবং তা ব্যবহার করে নিচের এজেন্টদের সাবটাস্কগুলো বরাদ্দ করে।

- FlightBooking: ফ্লাইট বুকিং এবং ফ্লাইট তথ্য প্রদানের জন্য
- HotelBooking: হোটেল বুকিং এবং হোটেল তথ্য প্রদানের জন্য
- CarRental: গাড়ি বুকিং এবং গাড়ি ভাড়া তথ্য প্রদানের জন্য
- ActivitiesBooking: কার্যক্রম বুকিং এবং কার্যক্রম তথ্য প্রদানের জন্য
- DestinationInfo: গন্তব্য সম্পর্কে তথ্য প্রদানের জন্য
- DefaultAgent: সাধারণ অনুরোধ পরিচালনার জন্য

## প্রত্যাশিত আউটপুট

যখন আপনি একটি ট্রাভেল পরিকল্পনা অনুরোধ নিয়ে এজেন্ট চালাবেন, এটি অনুরোধটি বিশ্লেষণ করবে এবং একটি স্ট্রাকচার্ড পরিকল্পনা তৈরি করবে যেখানে উপযুক্ত টাস্কগুলো বিশেষজ্ঞ এজেন্টদের মধ্যে বরাদ্দ থাকবে, যা JSON আকারে TravelPlan স্কিমা অনুযায়ী ফর্ম্যাট করা থাকবে।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->