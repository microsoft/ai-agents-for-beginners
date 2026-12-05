# 🎯 ការធ្វើផែនការ និងរចនានិយមជាមួយ Azure OpenAI (Responses API) (.NET)

## 📋 គោលهدف​ការ​រៀន

សៀវភៅកត់ត្រានេះបង្ហាញពីគំនិតផែនការលំដាប់សហគ្រាសនិងរចនានិយមសម្រាប់កសាងភ្នាក់ងារចៃដន្យដោយប្រើ Microsoft Agent Framework នៅក្នុង .NET ជាមួយ Azure OpenAI (Responses API)។ អ្នកនឹងរៀនបង្កើតភ្នាក់ងារដែលអាចបំបែកបញ្ហាស្មុគស្មាញ, ផ្តល់ផែនការដំណោះស្រាយប៉ុន្មានជំហាន, និងអនុវត្តវីវរណៈស្មុគស្មាញជាមួយលក្ខណៈសហគ្រាសរបស់ .NET។

## ⚙️ លក្ខខណ្ឌ និង ការតំឡើង

**បរិយាកាសអភិវឌ្ឍន៍:**
- .NET 9.0 SDK ឬខ្ពស់ជាងនេះ
- Visual Studio 2022 ឬ VS Code ជាមួយផ្នែកបន្ថែម C#
- ការជាវ Azure មួយដែលមានធនធាន Azure OpenAI និងការចែកចាយម៉ូដែល
- Azure CLI — ចូលដោយប្រើ `az login`

**ការពឹងផ្អែកចាំបាច់:**
```xml
<PackageReference Include="Microsoft.Extensions.AI" Version="10.*" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.*-*" />
<PackageReference Include="Microsoft.Agents.AI.OpenAI" Version="1.*-*" />
<PackageReference Include="Azure.AI.OpenAI" Version="2.1.0" />
<PackageReference Include="Azure.Identity" Version="1.13.1" />
<PackageReference Include="DotNetEnv" Version="3.1.1" />
```

**ការកំណត់បរិយាកាស (.env file):**
```env
AZURE_OPENAI_ENDPOINT=https://<your-resource>.openai.azure.com
AZURE_OPENAI_DEPLOYMENT=gpt-5-mini
```

## រត់កូដ

មេរៀននេះរួមបញ្ចូលការអនុវត្ត .NET Single File App ។ ដើម្បីរត់វាៈ

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

ឬប្រើពាក្យបញ្ជា dotnet run ៖

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## ការអនុវត្តកូដ

ការអនុវត្តពេញលេញអាចរកបាននៅក្នុង `07-dotnet-agent-framework.cs` ដែលបង្ហាញៈ

- ការ​ដំឡើង​ការកំណត់បរិយាកាសជា DotNetEnv
- ការកំណត់អតិថិជន Azure OpenAI និងបង្កើតភ្នាក់ងារ AI ដោយប្រើ `GetChatClient().AsAIAgent()`
- ការបញ្ជាក់ម៉ូដែលទិន្នន័យរចនាសម្ព័ន្ធ (Plan និង TravelPlan) ជាមួយការស៊េរីយ៉ាល់ JSON
- ការបង្កើតភ្នាក់ងារ AI ជាមួយលទ្ធផលរចនាសម្ព័ន្ធដោយប្រើ JSON schema
- ការអនុវត្តការសំណើរផែនការជាមួយចម្លើយប្រភេទសុវត្ថិភាព

## គំនិតសំខាន់ៗ

### ការធ្វើផែនការដោយរចនាសម្ព័ន្ធជាមួយម៉ូដែលប្រភេទសុវត្ថិភាព

ភ្នាក់ងារប្រើថ្នាក់ C# ដើម្បីកំណត់រចនាសម្ព័ន្ធលទ្ធផលផែនការៈ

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

### JSON Schema សម្រាប់លទ្ធផលដែលមានរចនាសម្ព័ន្ធ

ភ្នាក់ងារត្រូវបានកំណត់ឲ្យតបសំណួរដែលផ្គូផ្គងនឹង TravelPlan schema ៖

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

### សេចក្ដីណែនាំភ្នាក់ងារផែនការ

អ្នកធ្វើផែនការទទួលការណែនាំផ្លូវរបស់ខ្លួនតាមរយៈ `ChatOptions.Instructions` ហើយប្រើវាទៅផ្ទុកកិច្ចការជាផ្នែកតូចទៅភ្នាក់ងារដែលបានរាយនាមខាងក្រោម។

- FlightBooking: សំរាប់ការកក់សំបុត្រយានយន្តហោះ និងផ្តល់ព័ត៌មានបង្ហាញសំបុត្រយានយន្តហោះ
- HotelBooking: សំរាប់ការកក់សណ្ឋាគារ និងផ្តល់ព័ត៌មានសណ្ឋាគារ
- CarRental: សំរាប់ការជួលរថយន្ត និងផ្តល់ព័ត៌មានជួលរថយន្ត
- ActivitiesBooking: សំរាប់ការកក់សកម្មភាព និងផ្តល់ព័ត៌មានសកម្មភាព
- DestinationInfo: សំរាប់ផ្តល់ព័ត៌មានអំពីគោលដៅ
- DefaultAgent: សំរាប់ដោះស្រាយសំណើទូទៅ

## លទ្ធផលដែលរំពឹងទុក

នៅពេលអ្នករត់ភ្នាក់ងារជាមួយសំណើរ​ផែនការធ្វើដំណើរ វានឹងវិភាគសំណើនោះ និងបង្កើតផែនការដែលមានរចនាសម្ព័ន្ធជាមួយការចាត់ចែងកិច្ចការដូចត្រូវទៅភ្នាក់ងារបច្ចេកជំនាញ ដែលមានទ្រង់ទ្រង់ដោយ JSON ដែលផ្គូផ្គងនឹង TravelPlan schema។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->