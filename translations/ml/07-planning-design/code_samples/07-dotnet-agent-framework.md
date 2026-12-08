# 🎯 Microsoft Foundry (Responses API) ഉപയോഗിച്ചുള്ള ആസൂത്രണവും ഡിസൈൻ പാറ്റേണുകളും (.NET)

## 📋 പഠന ലക്ഷ്യങ്ങൾ

Microsoft Foundry (Responses API) ഉപയോഗിച്ച് .NET-ൽ Microsoft Agent Framework പ്രയോജനപ്പെടുത്തി ബുദ്ധിശേഷിയുള്ള ഏജന്റുകൾ നിർമ്മിക്കുന്നതിനുള്ള എന്റർപ്രൈസ്-തലത്തിലുള്ള ആസൂത്രണവും ഡിസൈൻ പാറ്റേണുകളും ഈ നോട്ട്ബുക്ക് പരിചയപ്പെടുത്തുന്നു. സങ്കീർണ്ണമായ പ്രശ്നങ്ങൾ വിഭജിക്കാനും, ഒന്നിലധികം ഘട്ടങ്ങളുള്ള പരിഹാരങ്ങൾ ആസൂത്രണം ചെയ്യാനും, .NET-ന്റെ എന്റർപ്രൈസ് സവിശേഷതകൾ ഉപയോഗിച്ച് സങ്കീർണ്ണമായ വർക്ക്ഫ്ലോകൾ നടപ്പിലാക്കാനും കഴിയുന്ന ഏജന്റുകൾ സൃഷ്ടിക്കുന്നത് നിങ്ങൾ പഠിക്കും.

## ⚙️ മുൻവ്യവസ്ഥകളും സജ്ജീകരണവും

ഈ സാമ്പിളിലെ ഏജന്റുകൾ പ്രോസസ്സിനുള്ളിൽ പ്രവർത്തിക്കുന്നു. മോഡൽ ഇൻഫറൻസിനായി അവ പ്രോജക്റ്റ് Responses API-യെ വിളിക്കുന്നു; Foundry-യിൽ രജിസ്റ്റർ ചെയ്ത ഏജന്റ് പതിപ്പുകളല്ല അവ. പിൻ ചെയ്ത SDK പാക്കേജുകളിലെ ചില Responses, tool തരങ്ങൾ പരീക്ഷണാത്മകമാണെന്ന് അടയാളപ്പെടുത്തിയിരിക്കുന്നു; ഉദാഹരണങ്ങൾ ഈ ഡയഗ്നോസ്റ്റിക്സിന് വ്യക്തമായി അനുമതി നൽകുന്നു.

**വികസന പരിസ്ഥിതി:**
- .NET 10 SDK അല്ലെങ്കിൽ അതിനുശേഷമുള്ള പതിപ്പ്
- .NET 10 പിന്തുണയുള്ള Visual Studio അല്ലെങ്കിൽ C# എക്സ്റ്റൻഷനുള്ള VS Code
- Microsoft Foundry പ്രോജക്റ്റും Responses പിന്തുണയ്ക്കുന്ന മോഡൽ ഡിപ്ലോയ്‌മെന്റും ഉള്ള Azure സബ്‌സ്‌ക്രിപ്ഷൻ
- Azure CLI — `az login` ഉപയോഗിച്ച് സൈൻ ഇൻ ചെയ്യുക

**ആവശ്യമായ ഡിപെൻഡൻസികൾ:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**പരിസ്ഥിതി കോൺഫിഗറേഷൻ (.env ഫയൽ):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## കോഡ് പ്രവർത്തിപ്പിക്കൽ

ഈ പാഠത്തിൽ .NET Single File App നടപ്പാക്കൽ ഉൾപ്പെടുന്നു. ഇത് പ്രവർത്തിപ്പിക്കാൻ:

```bash
# Make the file executable (Linux/macOS)
chmod +x 07-dotnet-agent-framework.cs

# Run the application
./07-dotnet-agent-framework.cs
```

അല്ലെങ്കിൽ dotnet run കമാൻഡ് ഉപയോഗിക്കുക:

```bash
dotnet run 07-dotnet-agent-framework.cs
```

## കോഡ് നടപ്പാക്കൽ

പൂർണ്ണമായ നടപ്പാക്കൽ `07-dotnet-agent-framework.cs` എന്നതിൽ ലഭ്യമാണ്. അതിൽ ഇവ കാണിച്ചിരിക്കുന്നു:

- DotNetEnv ഉപയോഗിച്ച് പരിസ്ഥിതി കോൺഫിഗറേഷൻ ലോഡ് ചെയ്യൽ
- Microsoft Foundry ക്ലയന്റ് കോൺഫിഗർ ചെയ്യുകയും `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()` ഉപയോഗിച്ച് AI ഏജന്റ് സൃഷ്ടിക്കുകയും ചെയ്യൽ
- JSON സീരിയലൈസേഷൻ ഉപയോഗിച്ച് ഘടനാപരമായ ഡാറ്റാ മോഡലുകൾ (Plan, TravelPlan) നിർവചിക്കൽ
- JSON schema ഉപയോഗിച്ച് ഘടനാപരമായ ഔട്ട്‌പുട്ട് നൽകുന്ന AI ഏജന്റ് സൃഷ്ടിക്കൽ
- ടൈപ്പ്-സേഫ് പ്രതികരണങ്ങൾ ഉപയോഗിച്ച് ആസൂത്രണ അഭ്യർത്ഥനകൾ നടപ്പിലാക്കൽ

## പ്രധാന ആശയങ്ങൾ

### ടൈപ്പ്-സേഫ് മോഡലുകൾ ഉപയോഗിച്ചുള്ള ഘടനാപരമായ ആസൂത്രണം

ആസൂത്രണ ഔട്ട്‌പുട്ടുകളുടെ ഘടന നിർവചിക്കാൻ ഏജന്റ് C# ക്ലാസുകൾ ഉപയോഗിക്കുന്നു:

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

### ഘടനാപരമായ ഔട്ട്‌പുട്ടുകൾക്കായുള്ള JSON Schema

TravelPlan schema-യുമായി പൊരുത്തപ്പെടുന്ന പ്രതികരണങ്ങൾ നൽകുന്ന രീതിയിലാണ് ഏജന്റ് കോൺഫിഗർ ചെയ്തിരിക്കുന്നത്:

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

### ആസൂത്രണ ഏജന്റിനുള്ള നിർദ്ദേശങ്ങൾ

`ChatOptions.Instructions` വഴി ആസൂത്രകന് അതിന്റെ റൂട്ടിംഗ് നിർദ്ദേശങ്ങൾ ലഭിക്കുകയും, താഴെപ്പറയുന്ന ഏജന്റുകൾക്ക് ഉപചുമതലകൾ ഏൽപ്പിക്കാൻ അവ ഉപയോഗിക്കുകയും ചെയ്യുന്നു.

- FlightBooking: വിമാനങ്ങൾ ബുക്ക് ചെയ്യുന്നതിനും വിമാനവിവരങ്ങൾ നൽകുന്നതിനും
- HotelBooking: ഹോട്ടലുകൾ ബുക്ക് ചെയ്യുന്നതിനും ഹോട്ടൽ വിവരങ്ങൾ നൽകുന്നതിനും
- CarRental: കാറുകൾ ബുക്ക് ചെയ്യുന്നതിനും കാർ വാടക വിവരങ്ങൾ നൽകുന്നതിനും
- ActivitiesBooking: പ്രവർത്തനങ്ങൾ ബുക്ക് ചെയ്യുന്നതിനും പ്രവർത്തന വിവരങ്ങൾ നൽകുന്നതിനും
- DestinationInfo: ലക്ഷ്യസ്ഥാനങ്ങളെക്കുറിച്ചുള്ള വിവരങ്ങൾ നൽകുന്നതിനും
- DefaultAgent: പൊതുവായ അഭ്യർത്ഥനകൾ കൈകാര്യം ചെയ്യുന്നതിനും

## പ്രതീക്ഷിക്കുന്ന ഔട്ട്‌പുട്ട്

യാത്രാ ആസൂത്രണ അഭ്യർത്ഥനയുമായി ഏജന്റിനെ പ്രവർത്തിപ്പിക്കുമ്പോൾ, അത് അഭ്യർത്ഥന വിശകലനം ചെയ്ത്, പ്രത്യേക ഏജന്റുകൾക്ക് അനുയോജ്യമായ ചുമതലകൾ ഏൽപ്പിച്ചുകൊണ്ടുള്ള ഒരു ഘടനാപരമായ പ്ലാൻ സൃഷ്ടിക്കും. ഇത് TravelPlan schema-യോട് പൊരുത്തപ്പെടുന്ന JSON രൂപത്തിലായിരിക്കും.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->