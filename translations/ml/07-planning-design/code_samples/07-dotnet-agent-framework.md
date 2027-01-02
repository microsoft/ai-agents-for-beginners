# 🎯 Microsoft Foundry ഉപയോഗിച്ചുള്ള ആസൂത്രണവും ഡിസൈൻ പാറ്റേണുകളും (Responses API) (.NET)

## 📋 പഠന ലക്ഷ്യങ്ങൾ

Microsoft Foundry ഉപയോഗിച്ച് .NET-ൽ Microsoft Agent Framework പ്രയോജനപ്പെടുത്തി ബുദ്ധിമാനായ ഏജന്റുകൾ നിർമ്മിക്കുന്നതിനുള്ള എന്റർപ്രൈസ്-തല ആസൂത്രണ, ഡിസൈൻ പാറ്റേണുകൾ ഈ നോട്ട്ബുക്ക് കാണിച്ചുതരുന്നു (Responses API). സങ്കീർണ്ണമായ പ്രശ്നങ്ങൾ വിഭജിക്കാനും, ഒന്നിലധികം ഘട്ടങ്ങളുള്ള പരിഹാരങ്ങൾ ആസൂത്രണം ചെയ്യാനും, .NET-ന്റെ എന്റർപ്രൈസ് സവിശേഷതകൾ ഉപയോഗിച്ച് സങ്കീർണ്ണമായ വർക്ക്ഫ്ലോകൾ നടപ്പിലാക്കാനും കഴിയുന്ന ഏജന്റുകളെ സൃഷ്ടിക്കുന്നത് നിങ്ങൾ പഠിക്കും.

## ⚙️ മുൻവ്യവസ്ഥകളും സജ്ജീകരണവും

ഈ സാമ്പിളിലെ ഏജന്റുകൾ പ്രോസസിനുള്ളിൽ പ്രവർത്തിക്കുന്നു. മോഡൽ അനുമാനത്തിനായി അവ പ്രോജക്റ്റിന്റെ Responses API വിളിക്കുന്നു; Foundry-യിൽ രജിസ്റ്റർ ചെയ്ത ഏജന്റ് പതിപ്പുകളല്ല അവ. പിൻ ചെയ്ത SDK പാക്കേജുകളിലെ ചില Responses, tool തരങ്ങൾ പരീക്ഷണാത്മകമായി അടയാളപ്പെടുത്തിയിരിക്കുന്നു; ഉദാഹരണങ്ങളിൽ ആ ഡയഗ്നോസ്റ്റിക്കുകൾ വ്യക്തമായി ഓപ്റ്റ് ഇൻ ചെയ്യുന്നു.

**വികസന പരിസരം:**
- .NET 10 SDK അല്ലെങ്കിൽ അതിലും ഉയർന്ന പതിപ്പ്
- .NET 10 പിന്തുണയുള്ള Visual Studio അല്ലെങ്കിൽ C ഉള്ള VS Code# എക്സ്റ്റൻഷൻ
- Microsoft Foundry പ്രോജക്റ്റും Responses പിന്തുണയുള്ള മോഡൽ ഡിപ്ലോയ്മെന്റും ഉള്ള ഒരു Azure സബ്സ്ക്രിപ്ഷൻ
- Azure CLI — ഇതുപയോഗിച്ച് സൈൻ ഇൻ ചെയ്യുക `az login`

**ആവശ്യമായ ഡിപെൻഡൻസികൾ:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**പരിസര കോൺഫിഗറേഷൻ (.env ഫയൽ):**
```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## കോഡ് പ്രവർത്തിപ്പിക്കൽ

ഈ പാഠത്തിൽ .NET Single File App ഇംപ്ലിമെന്റേഷൻ ഉൾപ്പെടുന്നു. ഇത് പ്രവർത്തിപ്പിക്കാൻ:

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

## കോഡ് ഇംപ്ലിമെന്റേഷൻ

പൂർണ്ണമായ ഇംപ്ലിമെന്റേഷൻ ഇവിടെ ലഭ്യമാണ് `07-dotnet-agent-framework.cs`, അതിൽ ഇവ കാണിച്ചുതരുന്നു:

- DotNetEnv ഉപയോഗിച്ച് പരിസര കോൺഫിഗറേഷൻ ലോഡ് ചെയ്യൽ
- Microsoft Foundry ക്ലയന്റ് കോൺഫിഗർ ചെയ്യുകയും AI ഏജന്റ് സൃഷ്ടിക്കുകയും ചെയ്യൽ; ഇതിനായി ഉപയോഗിക്കുന്നത് `GetProjectResponsesClientForModel(...).AsIChatClient(...).AsAIAgent()`
- ഘടനാപരമായ ഡാറ്റാ മോഡലുകൾ നിർവചിക്കൽ (Plan, TravelPlan) JSON സീരിയലൈസേഷൻ ഉപയോഗിച്ച്
- JSON schema ഉപയോഗിച്ച് ഘടനാപരമായ ഔട്ട്പുട്ടുള്ള AI ഏജന്റ് സൃഷ്ടിക്കൽ
- തരസുരക്ഷിതമായ പ്രതികരണങ്ങളോടെ ആസൂത്രണ അഭ്യർത്ഥനകൾ നടപ്പിലാക്കൽ

## പ്രധാന ആശയങ്ങൾ

### തരസുരക്ഷിത മോഡലുകൾ ഉപയോഗിച്ചുള്ള ഘടനാപരമായ ആസൂത്രണം

ഏജന്റ് C# ക്ലാസുകൾ ഉപയോഗിച്ച് ആസൂത്രണ ഔട്ട്പുട്ടുകളുടെ ഘടന നിർവചിക്കുന്നു:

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

### ഘടനാപരമായ ഔട്ട്പുട്ടുകൾക്കുള്ള JSON Schema

TravelPlan സ്കീമയുമായി പൊരുത്തപ്പെടുന്ന പ്രതികരണങ്ങൾ നൽകുന്ന രീതിയിലാണ് ഏജന്റ് കോൺഫിഗർ ചെയ്തിരിക്കുന്നത്:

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

താഴെപ്പറയുന്നവയിലൂടെ പ്ലാനറിന് റൂട്ടിംഗ് നിർദ്ദേശങ്ങൾ ലഭിക്കുന്നു `ChatOptions.Instructions` കൂടാതെ, താഴെപ്പറയുന്ന ഏജന്റുകൾക്ക് ഉപജോലികൾ നൽകാൻ അവ ഉപയോഗിക്കുന്നു.

- FlightBooking: വിമാനങ്ങൾ ബുക്ക് ചെയ്യുന്നതിനും വിമാന വിവരങ്ങൾ നൽകുന്നതിനും
- HotelBooking: ഹോട്ടലുകൾ ബുക്ക് ചെയ്യുന്നതിനും ഹോട്ടൽ വിവരങ്ങൾ നൽകുന്നതിനും
- CarRental: കാറുകൾ ബുക്ക് ചെയ്യുന്നതിനും കാർ വാടക വിവരങ്ങൾ നൽകുന്നതിനും
- ActivitiesBooking: പ്രവർത്തനങ്ങൾ ബുക്ക് ചെയ്യുന്നതിനും അവയെക്കുറിച്ചുള്ള വിവരങ്ങൾ നൽകുന്നതിനും
- DestinationInfo: ലക്ഷ്യസ്ഥാനങ്ങളെക്കുറിച്ചുള്ള വിവരങ്ങൾ നൽകുന്നതിനും
- DefaultAgent: പൊതുവായ അഭ്യർത്ഥനകൾ കൈകാര്യം ചെയ്യുന്നതിനും

## പ്രതീക്ഷിക്കുന്ന ഔട്ട്പുട്ട്

യാത്രാ ആസൂത്രണ അഭ്യർത്ഥനയോടെ ഏജന്റിനെ പ്രവർത്തിപ്പിക്കുമ്പോൾ, അത് അഭ്യർത്ഥന വിശകലനം ചെയ്ത്, TravelPlan സ്കീമയ്ക്ക് അനുസൃതമായി JSON രൂപത്തിൽ ഫോർമാറ്റ് ചെയ്ത, പ്രത്യേക ഏജന്റുകൾക്ക് അനുയോജ്യമായ ജോലികൾ നൽകുന്ന ഘടനാപരമായ ഒരു പദ്ധതി സൃഷ്ടിക്കും.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->