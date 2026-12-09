# 🎯 លំនាំរៀបចំផែនការ និងរចនាជាមួយ Microsoft Foundry (Responses API) (.NET)

## 📋 គោលបំណងនៃការសិក្សា

សៀវភៅកត់ត្រានេះបង្ហាញពីលំនាំរៀបចំផែនការ និងរចនាកម្រិតសហគ្រាសសម្រាប់ការបង្កើតភ្នាក់ងារឆ្លាតវៃ ដោយប្រើ Microsoft Agent Framework ក្នុង .NET ជាមួយ Microsoft Foundry (Responses API)។ អ្នកនឹងរៀនបង្កើតភ្នាក់ងារដែលអាចបំបែកបញ្ហាស្មុគស្មាញ រៀបចំផែនការដំណោះស្រាយច្រើនជំហាន និងប្រតិបត្តិលំហូរការងារស្មុគ្រស្មាញដោយប្រើមុខងារកម្រិតសហគ្រាសរបស់ .NET។

## ⚙️ តម្រូវការជាមុន និងការរៀបចំ

ភ្នាក់ងារនៅក្នុងឧទាហរណ៍នេះដំណើរការក្នុងដំណើរការ។ ពួកវាហៅ project Responses API ដើម្បីធ្វើការសន្និដ្ឋានដោយប្រើម៉ូដែល។ ពួកវាមិនមែនជាកំណែភ្នាក់ងារដែលបានចុះឈ្មោះក្នុង Foundry ទេ។ កញ្ចប់ SDK ដែលបានកំណត់ជាក់លាក់បង្ហាញថាប្រភេទ Responses និង tool មួយចំនួនជាប្រភេទពិសោធន៍។ ឧទាហរណ៍ទាំងនេះជ្រើសរើសចូលប្រើការវិនិច្ឆ័យទាំងនោះយ៉ាងច្បាស់។

**បរិស្ថានអភិវឌ្ឍន៍៖**
- .NET 10 SDK ឬខ្ពស់ជាងនេះ
- Visual Studio ដែលគាំទ្រ .NET 10 ឬ VS Code ដែលមានផ្នែកបន្ថែម C#
- ការជាវ Azure ដែលមាន project Microsoft Foundry និងការដាក់ពង្រាយម៉ូដែលដែលអាចប្រើ Responses
- Azure CLI — ចូលគណនីដោយប្រើ `az login`

**Dependencies ដែលត្រូវការ៖**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**ការកំណត់រចនាសម្ព័ន្ធបរិស្ថាន (ឯកសារ .env)៖**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## ដំណើរការកូដ

មេរៀននេះរួមបញ្ចូលការអនុវត្តជា .NET Single File App។ ដើម្បីដំណើរការវា៖

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

ឬប្រើពាក្យបញ្ជា dotnet run៖

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## ការអនុវត្តកូដ

ការអនុវត្តពេញលេញមាននៅក្នុង `07-dotnet-agent-framework.cs` ដែលបង្ហាញពី៖

- ការផ្ទុកការកំណត់រចនាសម្ព័ន្ធបរិស្ថានដោយប្រើ DotNetEnv
- ការកំណត់រចនាសម្ព័ន្ធ Microsoft Foundry client និងការបង្កើតភ្នាក់ងារ AI ដោយប្រើ `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- ការកំណត់ម៉ូដែលទិន្នន័យមានរចនាសម្ព័ន្ធ (Plan និង TravelPlan) ជាមួយការស៊េរៀលីសេ JSON
- ការបង្កើតភ្នាក់ងារ AI ដែលមានលទ្ធផលមានរចនាសម្ព័ន្ធដោយប្រើ JSON schema
- ការប្រតិបត្តិសំណើរៀបចំផែនការជាមួយការឆ្លើយតបដែលមានប្រភេទច្បាស់លាស់

## គោលគំនិតសំខាន់ៗ

### ការរៀបចំផែនការមានរចនាសម្ព័ន្ធជាមួយម៉ូដែលដែលមានប្រភេទច្បាស់លាស់

ភ្នាក់ងារប្រើថ្នាក់ C# ដើម្បីកំណត់រចនាសម្ព័ន្ធនៃលទ្ធផលរៀបចំផែនការ៖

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

### JSON Schema សម្រាប់លទ្ធផលមានរចនាសម្ព័ន្ធ

ភ្នាក់ងារត្រូវបានកំណត់រចនាសម្ព័ន្ធឱ្យត្រឡប់ការឆ្លើយតបដែលត្រូវនឹង TravelPlan schema៖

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

### សេចក្តីណែនាំសម្រាប់ភ្នាក់ងាររៀបចំផែនការ

អ្នករៀបចំផែនការទទួលសេចក្តីណែនាំអំពីការបញ្ជូនតាមរយៈ `ChatOptions.Instructions` ហើយប្រើវាដើម្បីចាត់តាំងកិច្ចការរងទៅឱ្យភ្នាក់ងារដែលមានរាយខាងក្រោម។

- FlightBooking: សម្រាប់កក់ជើងហោះហើរ និងផ្តល់ព័ត៌មានអំពីជើងហោះហើរ
- HotelBooking: សម្រាប់កក់សណ្ឋាគារ និងផ្តល់ព័ត៌មានអំពីសណ្ឋាគារ
- CarRental: សម្រាប់កក់រថយន្ត និងផ្តល់ព័ត៌មានអំពីការជួលរថយន្ត
- ActivitiesBooking: សម្រាប់កក់សកម្មភាព និងផ្តល់ព័ត៌មានអំពីសកម្មភាព
- DestinationInfo: សម្រាប់ផ្តល់ព័ត៌មានអំពីគោលដៅ
- DefaultAgent: សម្រាប់ដោះស្រាយសំណើទូទៅ

## លទ្ធផលរំពឹងទុក

នៅពេលអ្នកដំណើរការភ្នាក់ងារជាមួយសំណើរៀបចំផែនការធ្វើដំណើរ វានឹងវិភាគសំណើ និងបង្កើតផែនការមានរចនាសម្ព័ន្ធដែលមានការចាត់តាំងកិច្ចការសមស្របទៅឱ្យភ្នាក់ងារឯកទេស ដោយធ្វើទ្រង់ទ្រាយជា JSON ដែលអនុលោមតាម TravelPlan schema។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->