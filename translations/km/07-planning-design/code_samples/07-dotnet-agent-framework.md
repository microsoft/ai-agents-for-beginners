# 🎯 ការធ្វើផែនការ និងលំនាំរចនាជាមួយ Microsoft Foundry (Responses API) (.NET)

## 📋 គោលបំណងនៃការសិក្សា

សៀវភៅកត់ត្រានេះបង្ហាញពីលំនាំធ្វើផែនការ និងលំនាំរចនាកម្រិតសហគ្រាស សម្រាប់បង្កើតភ្នាក់ងារឆ្លាតវៃដោយប្រើ Microsoft Agent Framework ក្នុង .NET ជាមួយ Microsoft Foundry (Responses API)។ អ្នកនឹងរៀនបង្កើតភ្នាក់ងារដែលអាចបំបែកបញ្ហាស្មុគស្មាញជាផ្នែកៗ រៀបចំផែនការដំណោះស្រាយច្រើនជំហាន និងអនុវត្តលំហូរការងារស្មុគ្រស្មាញដោយប្រើមុខងារកម្រិតសហគ្រាសរបស់ .NET។

## ⚙️ តម្រូវការជាមុន និងការរៀបចំ

ភ្នាក់ងារនៅក្នុងគំរូនេះដំណើរការក្នុងដំណើរការតែមួយ។ ពួកវាហៅ project Responses API សម្រាប់ការសន្និដ្ឋានរបស់ម៉ូដែល; ពួកវាមិនមែនជាកំណែភ្នាក់ងារដែលបានចុះបញ្ជីក្នុង Foundry ទេ។ កញ្ចប់ SDK ដែលបានកំណត់កំណែជាក់លាក់បង្ហាញថាប្រភេទ Responses និង tool មួយចំនួនស្ថិតក្នុងដំណាក់កាលពិសោធន៍; ឧទាហរណ៍ទាំងនេះបើកការជូនដំណឹងវិនិច្ឆ័យទាំងនោះយ៉ាងច្បាស់។

**បរិស្ថានអភិវឌ្ឍន៍:**
- .NET 10 SDK ឬកំណែខ្ពស់ជាងនេះ
- Visual Studio ដែលគាំទ្រ .NET 10 ឬ VS Code ជាមួយ C# ផ្នែកបន្ថែម
- ការជាវ Azure ដែលមាន Microsoft Foundry project និងការដាក់ប្រើម៉ូដែលដែលគាំទ្រ Responses
- Azure CLI — ចូលគណនីដោយប្រើ `az login`

**ភាពអាស្រ័យដែលត្រូវការ:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**ការកំណត់រចនាសម្ព័ន្ធបរិស្ថាន (ឯកសារ .env):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## ការដំណើរការកូដ

មេរៀននេះមានការអនុវត្តជា .NET Single File App។ ដើម្បីដំណើរការវា៖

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

ការអនុវត្តពេញលេញមាននៅក្នុង `07-dotnet-agent-framework.cs`ដែលបង្ហាញពី៖

- ផ្ទុកការកំណត់រចនាសម្ព័ន្ធបរិស្ថានដោយប្រើ DotNetEnv
- កំណត់រចនាសម្ព័ន្ធកម្មវិធី Microsoft Foundry client និងបង្កើត AI agent ដោយប្រើ `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- កំណត់ម៉ូដែលទិន្នន័យដែលមានរចនាសម្ព័ន្ធ (Plan និង TravelPlan) ជាមួយការសៀរៀល JSON
- បង្កើត AI agent ដែលមានលទ្ធផលរៀបចំជារចនាសម្ព័ន្ធដោយប្រើ JSON schema
- ប្រតិបត្តិសំណើធ្វើផែនការដោយទទួលបានការឆ្លើយតបដែលមានប្រភេទទិន្នន័យត្រឹមត្រូវ

## គោលគំនិតសំខាន់ៗ

### ការធ្វើផែនការដែលមានរចនាសម្ព័ន្ធជាមួយម៉ូដែលដែលមានប្រភេទទិន្នន័យត្រឹមត្រូវ

ភ្នាក់ងារប្រើ C# # ថ្នាក់ដើម្បីកំណត់រចនាសម្ព័ន្ធលទ្ធផលនៃការធ្វើផែនការ៖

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

### សេចក្តីណែនាំសម្រាប់ភ្នាក់ងារធ្វើផែនការ

អ្នករៀបចំផែនការទទួលបានសេចក្តីណែនាំអំពីការបញ្ជូនការងាររបស់ខ្លួនតាមរយៈ `ChatOptions.Instructions` ហើយប្រើវាដើម្បីចាត់តាំងកិច្ចការរងទៅឱ្យភ្នាក់ងារដែលបានរាយបញ្ជីខាងក្រោម។

- FlightBooking៖ សម្រាប់កក់ជើងហោះហើរ និងផ្តល់ព័ត៌មានអំពីជើងហោះហើរ
- HotelBooking៖ សម្រាប់កក់សណ្ឋាគារ និងផ្តល់ព័ត៌មានអំពីសណ្ឋាគារ
- CarRental៖ សម្រាប់កក់រថយន្ត និងផ្តល់ព័ត៌មានអំពីការជួលរថយន្ត
- ActivitiesBooking៖ សម្រាប់កក់សកម្មភាព និងផ្តល់ព័ត៌មានអំពីសកម្មភាព
- DestinationInfo៖ សម្រាប់ផ្តល់ព័ត៌មានអំពីគោលដៅទេសចរណ៍
- DefaultAgent៖ សម្រាប់ដោះស្រាយសំណើទូទៅ

## លទ្ធផលដែលរំពឹងទុក

នៅពេលអ្នកដំណើរការភ្នាក់ងារជាមួយសំណើរៀបចំផែនការធ្វើដំណើរ វានឹងវិភាគសំណើ ហើយបង្កើតផែនការដែលមានរចនាសម្ព័ន្ធ ព្រមទាំងចាត់តាំងកិច្ចការសមស្របទៅឱ្យភ្នាក់ងារឯកទេស ដោយរៀបចំជាទម្រង់ JSON ដែលអនុលោមតាម TravelPlan schema។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->