# 🌍 Microsoft Agent Framework ഉപയോഗിച്ചുള്ള AI ട്രാവൽ ഏജന്റ് (.NET)

## 📋 സാഹചര്യത്തിന്റെ അവലോകനം

.NET-നുള്ള Microsoft Agent Framework ഉപയോഗിച്ച് ബുദ്ധിപരമായ ഒരു യാത്രാ ആസൂത്രണ ഏജന്റ് എങ്ങനെ നിർമ്മിക്കാമെന്ന് ഈ ഉദാഹരണം കാണിക്കുന്നു. ലോകമെമ്പാടുമുള്ള ക്രമരഹിതമായ ലക്ഷ്യസ്ഥാനങ്ങളിലേക്ക് വ്യക്തിഗതമാക്കിയ ഏകദിന യാത്രാപദ്ധതികൾ സ്വയമേവ സൃഷ്ടിക്കാൻ ഈ ഏജന്റിന് കഴിയും.

### പ്രധാന കഴിവുകൾ:

- 🎲 **ക്രമരഹിതമായ ലക്ഷ്യസ്ഥാന തിരഞ്ഞെടുപ്പ്**: അവധിക്കാല കേന്ദ്രങ്ങൾ തിരഞ്ഞെടുക്കാൻ ഒരു കസ്റ്റം ടൂൾ ഉപയോഗിക്കുന്നു
- 🗺️ **ബുദ്ധിപരമായ യാത്രാ ആസൂത്രണം**: ഓരോ ദിവസത്തേക്കും വിശദമായ യാത്രാപദ്ധതികൾ സൃഷ്ടിക്കുന്നു
- 🔄 **തത്സമയ സ്ട്രീമിങ്**: ഉടനടിയുള്ളതും സ്ട്രീം ചെയ്യുന്നതുമായ പ്രതികരണങ്ങളെ പിന്തുണയ്ക്കുന്നു
- 🛠️ **കസ്റ്റം ടൂൾ സംയോജനം**: ഏജന്റിന്റെ കഴിവുകൾ എങ്ങനെ വിപുലീകരിക്കാമെന്ന് കാണിക്കുന്നു

## 🔧 സാങ്കേതിക ആർക്കിടെക്ചർ

### പ്രധാന സാങ്കേതികവിദ്യകൾ

- **Microsoft Agent Framework**: AI ഏജന്റ് വികസനത്തിനായുള്ള ഏറ്റവും പുതിയ .NET ഇംപ്ലിമെന്റേഷൻ
- **Microsoft Foundry (Responses API)**: മോഡൽ ഇൻഫറൻസിനായി Microsoft Foundry Responses API ഉപയോഗിക്കുന്നു
- **Azure Identity**: സുരക്ഷിതമായ സൈൻ ഇൻ ഇതുവഴി: `AzureCliCredential` (`az login`)
- **സുരക്ഷിത കോൺഫിഗറേഷൻ**: എൻവയോൺമെന്റ് അടിസ്ഥാനമാക്കിയുള്ള എൻഡ്‌പോയിന്റ് മാനേജ്മെന്റ്

### പ്രധാന ഘടകങ്ങൾ

1. **AIAgent**: സംഭാഷണത്തിന്റെ ഒഴുക്ക് നിയന്ത്രിക്കുന്ന പ്രധാന ഏജന്റ് ഓർക്കസ്ട്രേറ്റർ
2. **കസ്റ്റം ടൂളുകൾ**: `GetRandomDestination()` ഏജന്റിന് ലഭ്യമായ ഫങ്ഷൻ
3. **Responses ക്ലയന്റ്**: Microsoft Foundry Responses അടിസ്ഥാനമാക്കിയുള്ള സംഭാഷണ ഇന്റർഫേസ്
4. **സ്ട്രീമിങ് പിന്തുണ**: തത്സമയ പ്രതികരണ സൃഷ്ടിക്കുള്ള കഴിവുകൾ

### സംയോജന രീതി

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 ആരംഭിക്കാം

ഈ സാമ്പിളിലെ ഏജന്റുകൾ പ്രോസസിനുള്ളിൽ പ്രവർത്തിക്കുന്നു. മോഡൽ ഇൻഫറൻസിനായി അവ പ്രോജക്റ്റിന്റെ Responses API വിളിക്കുന്നു; അവ Foundry-യിൽ രജിസ്റ്റർ ചെയ്ത ഏജന്റ് പതിപ്പുകളല്ല. പിൻ ചെയ്ത SDK പാക്കേജുകൾ ചില Responses, ടൂൾ തരങ്ങളെ പരീക്ഷണാത്മകമായി അടയാളപ്പെടുത്തുന്നു; ഉദാഹരണങ്ങൾ ആ ഡയഗ്നോസ്റ്റിക്സിന് വ്യക്തമായി അനുമതി നൽകുന്നു.

### മുൻവ്യവസ്ഥകൾ

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) അല്ലെങ്കിൽ അതിലും പുതിയ പതിപ്പ്
- ഒരു [Azure സബ്സ്ക്രിപ്ഷൻ](https://azure.microsoft.com/free/) അതോടൊപ്പം ഒരു Microsoft Foundry പ്രോജക്റ്റും Responses പിന്തുണയ്ക്കുന്ന ഒരു മോഡൽ ഡിപ്ലോയ്മെന്റും
- ആവശ്യമായത്: [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — സൈൻ ഇൻ ചെയ്യാൻ ഉപയോഗിക്കുക: `az login`

### ആവശ്യമായ എൻവയോൺമെന്റ് വേരിയബിളുകൾ

```bash
# zsh/bash
export AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
export AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

```powershell
# PowerShell
$env:AZURE_AI_PROJECT_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>"
$env:AZURE_AI_MODEL_DEPLOYMENT_NAME = "<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

### സാമ്പിൾ കോഡ്

കോഡ് ഉദാഹരണം പ്രവർത്തിപ്പിക്കാൻ,

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

അല്ലെങ്കിൽ dotnet CLI ഉപയോഗിച്ച്:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

കാണുക: [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) പൂർണ്ണ കോഡിനായി.

## 🎓 പ്രധാന കാര്യങ്ങൾ

1. **ഏജന്റ് ആർക്കിടെക്ചർ**: .NET-ൽ AI ഏജന്റുകൾ നിർമ്മിക്കാൻ Microsoft Agent Framework ലളിതവും ടൈപ്പ്-സേഫുമായ ഒരു സമീപനം നൽകുന്നു
2. **ടൂൾ സംയോജനം**: താഴെപ്പറയുന്നവ ഉപയോഗിച്ച് അലങ്കരിച്ച ഫങ്ഷനുകൾ `[Description]` ആട്രിബ്യൂട്ടുകളുള്ളവ ഏജന്റിന് ലഭ്യമായ ടൂളുകളാകുന്നു
3. **കോൺഫിഗറേഷൻ മാനേജ്മെന്റ്**: എൻവയോൺമെന്റ് വേരിയബിളുകളും സുരക്ഷിത ക്രെഡൻഷ്യൽ കൈകാര്യം ചെയ്യലും .NET-ന്റെ മികച്ച രീതികൾ പിന്തുടരുന്നു
4. **Microsoft Foundry Responses API**: ഏജന്റ് Azure.AI.Projects SDK വഴി Microsoft Foundry Responses API ഉപയോഗിക്കുന്നു

## 🔗 അധിക വിഭവങ്ങൾ

- [Microsoft Agent Framework ഡോക്യുമെന്റേഷൻ](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDK-കൾ](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET സിംഗിൾ ഫയൽ ആപ്പുകൾ](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->