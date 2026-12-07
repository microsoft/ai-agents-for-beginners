# 🎯 Azure OpenAI (Responses API) ഉപയോഗിച്ച് പദ്ധതിയിടൽ & ഡിസൈൻ പാറ്റേണുകൾ (.NET)

## 📋 പഠന ലക്ഷ്യങ്ങൾ

ഈ നോട്ട്‌ബുക്ക്, .NET ലെ Microsoft Agent Framework ഉപയോഗിച്ച് Azure OpenAI (Responses API) ഉപയോഗിച്ച് ബുദ്ധിമുട്ടുള്ള ഏജൻറുകൾ നിർമ്മിക്കുന്നതിനുള്ള സംരംഭ-നിലയിൽ പദ്ധതിയിടലും ഡിസൈൻ പാറ്റേണുകളും പ്രതിപാദിക്കുന്നു. നിങ്ങൾക്ക് പരസ്പരം നിരവധി ഘട്ടങ്ങളുള്ള പരിഹാരങ്ങൾ ഒരുക്കാനും, .NET ന്റെ സംരംഭ ഫീച്ചറുകൾ ഉപയോഗിച്ച് സങ്കീർണ പ്രവൃത്തിപദ്ധതികൾ സൃഷ്ടിക്കാനും കഴിയുന്ന ഏജൻറുകൾ ഉണ്ടാക്കുന്നത് പഠിക്കാം.

## ⚙️ മുൻ‌കരുതലുകളും സജ്ജീകരണങ്ങളും

**വികസന പരിസ്ഥിതി:**
- .NET 9.0 SDK അല്ലെങ്കിൽ അതിന് മുകളിലുള്ള പതിപ്പ്
- Visual Studio 2022 അല്ലെങ്കിൽ C# എക്സ്റ്റൻഷൻ ചേർത്ത VS Code
- Azure OpenAI വിഭവം ഉൾപ്പെടുത്തി ഒരു Azure സബ്‌സ്‌ക്രിപ്ഷൻ കൂടെ മോഡൽ വിന്യസനം
- Azure CLI — `az login` ഉപയോഗിച്ച് സൈൻ ഇൻ ചെയ്യുക

**ആവശ്യമായ ആശ്രിതങ്ങൾ:**
```xml
<PackageReference Include="Microsoft.Extensions.AI" Version="10.*" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.*-*" />
<PackageReference Include="Microsoft.Agents.AI.OpenAI" Version="1.*-*" />
<PackageReference Include="Azure.AI.OpenAI" Version="2.1.0" />
<PackageReference Include="Azure.Identity" Version="1.13.1" />
<PackageReference Include="DotNetEnv" Version="3.1.1" />
```

**പരിസ്ഥിതി ക്രമീകരണം (.env ഫയൽ):**
```env
AZURE_OPENAI_ENDPOINT=https://<your-resource>.openai.azure.com
AZURE_OPENAI_DEPLOYMENT=gpt-5-mini
```

## കോഡ് റൺ ചെയ്യൽ

ഈ പാഠത്തിൽ .NET സെങ്ൾ ഫയൽ ആപ്പ് നടപ്പാക്കല് ഉൾപ്പെടുത്തിയിട്ടുണ്ട്. പ്രവർത്തിപ്പിക്കാൻ:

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

പൂർണ്ണ നടപ്പാക്കൽ `07-dotnet-agent-framework.cs` ൽ ലഭ്യമാണ്, അതിൽ പ്രദർശിപ്പിക്കുന്നു:

- DotNetEnv ഉപയോഗിച്ച് പരിസ്ഥിതി ക്രമീകരണം ലോഡ് ചെയ്യൽ
- Azure OpenAI ക്ലയന്റിനെ ക്രമീകരിച്ചു `GetChatClient().AsAIAgent()` ഉപയോഗിച്ച് AI ഏജന്റ് സൃഷ്ടിക്കൽ
- JSON സീരിയലൈസേഷൻ ഉപയോഗിച്ച് ഘടനയുള്ള ഡാറ്റ മോഡലുകൾ (Plan, TravelPlan) നിർവചിക്കൽ
- JSON സ്കീമ ഉപയോഗിച്ച് ഘടനയുള്ള ഔട്ട്പുട്ട് ഉള്ള AI ഏജന്റ് സൃഷ്ടിക്കുക
- വഴി-സുനിഷ്‌ചിത പ്രതികരണങ്ങളോടെ പദ്ധതി അഭ്യർത്ഥനകൾ പ്രവർത്തിപ്പിക്കൽ

## പ്രധാന ആശയങ്ങൾ

### ടൈപ്പ്-സേഫ് മോഡലുകളുമായി ഘടനാപരമായ പദ്ധതിയിടൽ

ഏജന്റ് പദ്ധതിയിലെ ഔട്ട്പുട്ടുകളുടെ ഘടന നിർവചിക്കാൻ C# ക്ലാസ്സുകൾ ഉപയോഗിക്കുന്നു:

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

### ഘടനാപരമായ ഔട്ട്പുട്ടുകൾക്കായുള്ള JSON സ്കീമ

ഏജന്റ് TravelPlan സ്കീമയ്‌ക്ക് അനുസരിച്ച് പ്രതികരണങ്ങൾ നൽകുന്നതിന് ക്രമീകരിച്ചിരിക്കുന്നു:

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

### പദ്ധതിയിടൽ ഏജന്റിനുള്ള നിർദേശങ്ങൾ

പ്ലാനർ തന്റെ റൂട്ടിംഗ് നിർദ്ദേശങ്ങൾ `ChatOptions.Instructions` വഴി സ്വീകരിച്ച് താഴെപ്പറയുന്ന ഏജൻറുകൾക്ക് ഉപപ്രവൃത്തികൾ ഏർപ്പെടുത്താൻ ഉപയോഗിക്കുന്നു.

- FlightBooking: വിമാനം ബുക്ക് ചെയ്യുന്നതിനും വിമാനം സംബന്ധിച്ച വിവരങ്ങൾ നൽകുന്നതിനും
- HotelBooking: ഹോട്ടൽ ബുക്ക് ചെയ്യുന്നതിനും ഹോട്ടൽ വിവരങ്ങൾ നൽകി
- CarRental: കാർ ബുക്ക് ചെയ്യുന്നതിനും കാർ വാടക വിവരങ്ങൾ നൽകുന്നതിനും
- ActivitiesBooking: പ്രവർത്തനങ്ങൾ ബുക്ക് ചെയ്യുന്നതിനും പ്രവർത്തന വിവരം നൽകുന്നതിനും
- DestinationInfo: ലക്ഷ്യസ്ഥലങ്ങളുടെ വിവരം നൽകാൻ
- DefaultAgent: പൊതുവായ അഭ്യർത്ഥനകൾ കൈകാര്യം ചെയ്യാൻ

## പ്രതീക്ഷിക്കപ്പെട്ട ഔട്ട്‌പുട്ട്

യാത്രാ പദ്ധതിയിടൽ അഭ്യർത്ഥനയോടെ ഏജന്റ് പ്രവർത്തിപ്പിച്ചാൽ, അഭ്യർത്ഥന വിശകലനം ചെയ്ത് പ്രത്യേക ഏജൻറുകൾക്ക് അനുയോജ്യമായ ടാസ്ക് ആദായങ്ങൾ നൽകുന്ന ഘടനാപരമായ പദ്ധതി സൃഷ്ടിക്കുകയും, TravelPlan സ്കീമ അനുസരിച്ചുള്ള JSON രൂപത്തിൽ ഫോർമാറ്റുചെയ്യുകയും ചെയ്യും.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->