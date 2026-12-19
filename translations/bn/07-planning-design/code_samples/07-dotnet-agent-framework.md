# 🎯 Microsoft Foundry দিয়ে পরিকল্পনা ও নকশার প্যাটার্ন (Responses API) (.NET)

## 📋 শেখার লক্ষ্য

এই নোটবুকে Microsoft Foundry-তে .NET দিয়ে Microsoft Agent Framework ব্যবহার করে বুদ্ধিমান এজেন্ট তৈরির জন্য এন্টারপ্রাইজ-মানের পরিকল্পনা ও নকশার প্যাটার্ন দেখানো হয়েছে (Responses API). আপনি শিখবেন কীভাবে জটিল সমস্যা ভেঙে সমাধান করতে পারে, একাধিক ধাপের সমাধনা পরিকল্পনা করতে পারে এবং .NET-এর এন্টারপ্রাইজ বৈশিষ্ট্য ব্যবহার করে জটিল ওয়ার্কফ্লো সম্পাদন করতে পারে—এমন এজেন্ট তৈরি করতে হয়।

## ⚙️ পূর্বশর্ত ও সেটআপ

এই নমুনার এজেন্টগুলো প্রসেসের ভেতরে চলে। মডেল ইনফারেন্সের জন্য তারা প্রজেক্টের Responses API-তে কল করে; Foundry-তে নিবন্ধিত এজেন্ট সংস্করণ নয়। পিন করা SDK প্যাকেজগুলোর কিছু Responses ও টুলের ধরনকে পরীক্ষামূলক হিসেবে চিহ্নিত করে; উদাহরণগুলোতে স্পষ্টভাবে সেই ডায়াগনস্টিকগুলোর জন্য সম্মতি জানানো হয়েছে।

**ডেভেলপমেন্ট পরিবেশ:**
- .NET 10 SDK বা এর পরের সংস্করণ
- .NET 10 সমর্থনসহ Visual Studio অথবা C-সহ VS Code# এক্সটেনশন
- Microsoft Foundry প্রজেক্ট এবং Responses-সক্ষম মডেল ডিপ্লয়মেন্টসহ একটি Azure সাবস্ক্রিপশন
- Azure CLI — সাইন ইন করুন `az login`

**প্রয়োজনীয় নির্ভরতা:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**পরিবেশ কনফিগারেশন (.env ফাইল):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## কোড চালানো

এই পাঠে একটি .NET Single File App বাস্তবায়ন অন্তর্ভুক্ত রয়েছে। এটি চালাতে:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

অথবা dotnet run কমান্ডটি ব্যবহার করুন:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## কোড বাস্তবায়ন

সম্পূর্ণ বাস্তবায়নটি এখানে উপলব্ধ `07-dotnet-agent-framework.cs`, যেখানে দেখানো হয়েছে:

- DotNetEnv দিয়ে পরিবেশ কনফিগারেশন লোড করা
- Microsoft Foundry ক্লায়েন্ট কনফিগার করা এবং ব্যবহার করে একটি AI এজেন্ট তৈরি করা `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- কাঠামোবদ্ধ ডেটা মডেল নির্ধারণ করা (Plan এবং TravelPlan) JSON সিরিয়ালাইজেশনসহ
- JSON schema ব্যবহার করে কাঠামোবদ্ধ আউটপুটসহ একটি AI এজেন্ট তৈরি করা
- টাইপ-সেফ রেসপন্সসহ পরিকল্পনার অনুরোধ সম্পাদন করা

## মূল ধারণা

### টাইপ-সেফ মডেল দিয়ে কাঠামোবদ্ধ পরিকল্পনা

এজেন্টটি C# ক্লাস ব্যবহার করে পরিকল্পনার আউটপুটের কাঠামো নির্ধারণ করে:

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

### কাঠামোবদ্ধ আউটপুটের জন্য JSON Schema

TravelPlan schema-র সঙ্গে মেলে এমন রেসপন্স ফেরত দেওয়ার জন্য এজেন্টটি কনফিগার করা হয়েছে:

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

### পরিকল্পনা এজেন্টের নির্দেশনা

পরিকল্পনাকারী তার রাউটিং নির্দেশনা পায় `ChatOptions.Instructions` এবং সেগুলো ব্যবহার করে নিচে তালিকাভুক্ত এজেন্টদের মধ্যে উপকাজ বণ্টন করে।

- FlightBooking: ফ্লাইট বুক করা এবং ফ্লাইটের তথ্য দেওয়ার জন্য
- HotelBooking: হোটেল বুক করা এবং হোটেলের তথ্য দেওয়ার জন্য
- CarRental: গাড়ি বুক করা এবং গাড়ি ভাড়ার তথ্য দেওয়ার জন্য
- ActivitiesBooking: কার্যকলাপ বুক করা এবং কার্যকলাপের তথ্য দেওয়ার জন্য
- DestinationInfo: গন্তব্য সম্পর্কে তথ্য দেওয়ার জন্য
- DefaultAgent: সাধারণ অনুরোধ সামলানোর জন্য

## প্রত্যাশিত আউটপুট

ভ্রমণ পরিকল্পনার অনুরোধ দিয়ে এজেন্টটি চালালে, এটি অনুরোধটি বিশ্লেষণ করবে এবং বিশেষায়িত এজেন্টদের উপযুক্ত কাজ বণ্টনসহ একটি কাঠামোবদ্ধ পরিকল্পনা তৈরি করবে, যা TravelPlan schema-র সঙ্গে সামঞ্জস্যপূর্ণ JSON হিসেবে ফরম্যাট করা হবে।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->