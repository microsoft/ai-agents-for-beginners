# 🌍 Microsoft Agent Framework ഉപയോഗിച്ചുള്ള AI യാത്രാ ഏജന്റ് (.NET)

## 📋 സാഹചര്യത്തിന്റെ അവലോകനം

ഈ ഉദാഹരണം .NET-നുള്ള Microsoft Agent Framework ഉപയോഗിച്ച് ബുദ്ധിപരമായ ഒരു യാത്രാ ആസൂത്രണ ഏജന്റ് എങ്ങനെ നിർമ്മിക്കാമെന്ന് കാണിക്കുന്നു. ലോകമെമ്പാടുമുള്ള ക്രമരഹിതമായ ലക്ഷ്യസ്ഥാനങ്ങളിലേക്ക് വ്യക്തിഗതമായ ഏകദിന യാത്രാ പരിപാടികൾ ഏജന്റിന് സ്വയമേവ സൃഷ്ടിക്കാനാകും.

### പ്രധാന കഴിവുകൾ:

- 🎲 **ക്രമരഹിത ലക്ഷ്യസ്ഥാനം തിരഞ്ഞെടുക്കൽ**: അവധിക്കാല കേന്ദ്രങ്ങൾ തിരഞ്ഞെടുക്കാൻ ഇഷ്ടാനുസൃത ടൂൾ ഉപയോഗിക്കുന്നു
- 🗺️ **ബുദ്ധിപരമായ യാത്രാ ആസൂത്രണം**: ഓരോ ദിവസത്തെയും വിശദമായ യാത്രാ പരിപാടികൾ സൃഷ്ടിക്കുന്നു
- 🔄 **തത്സമയ സ്ട്രീമിംഗ്**: ഉടനടിയും സ്ട്രീമിംഗായുമുള്ള പ്രതികരണങ്ങളെ പിന്തുണയ്ക്കുന്നു
- 🛠️ **ഇഷ്ടാനുസൃത ടൂൾ സംയോജനം**: ഏജന്റിന്റെ കഴിവുകൾ എങ്ങനെ വിപുലീകരിക്കാമെന്ന് കാണിക്കുന്നു

## 🔧 സാങ്കേതിക ഘടന

### പ്രധാന സാങ്കേതികവിദ്യകൾ

- **Microsoft Agent Framework**: .NET-ൽ AI ഏജന്റുകൾ വികസിപ്പിക്കുന്നതിനുള്ള ഏറ്റവും പുതിയ നടപ്പാക്കൽ
- **Microsoft Foundry (Responses API)**: മോഡൽ അനുമാനത്തിനായി Microsoft Foundry Responses API ഉപയോഗിക്കുന്നു
- **Azure Identity**: ഇതുവഴിയുള്ള സുരക്ഷിത സൈൻ-ഇൻ `AzureCliCredential` (`az login`)
- **സുരക്ഷിത കോൺഫിഗറേഷൻ**: പരിസ്ഥിതി അടിസ്ഥാനമാക്കിയുള്ള എൻഡ്‌പോയിന്റ് മാനേജ്‌മെന്റ്

### പ്രധാന ഘടകങ്ങൾ

1. **AIAgent**: സംഭാഷണ പ്രവാഹം കൈകാര്യം ചെയ്യുന്ന പ്രധാന ഏജന്റ് ഓർക്കസ്ട്രേറ്റർ
2. **ഇഷ്ടാനുസൃത ടൂളുകൾ**: `GetRandomDestination()` ഏജന്റിന് ലഭ്യമായ ഫംഗ്ഷൻ
3. **Responses ക്ലയന്റ്**: Microsoft Foundry Responses അടിസ്ഥാനമാക്കിയുള്ള സംഭാഷണ ഇന്റർഫേസ്
4. **സ്ട്രീമിംഗ് പിന്തുണ**: തത്സമയ പ്രതികരണങ്ങൾ സൃഷ്ടിക്കാനുള്ള കഴിവുകൾ

### സംയോജന മാതൃക

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 തുടങ്ങാം

ഈ സാമ്പിളിലെ ഏജന്റുകൾ പ്രോസസ്സിനുള്ളിൽ പ്രവർത്തിക്കുന്നു. മോഡൽ അനുമാനത്തിനായി അവ പ്രോജക്റ്റ് Responses API-യെ വിളിക്കുന്നു; Foundry-യിലെ രജിസ്റ്റർ ചെയ്ത ഏജന്റ് പതിപ്പുകളല്ല അവ. പിൻ ചെയ്ത SDK പാക്കേജുകളിലെ ചില Responses, ടൂൾ തരങ്ങൾ പരീക്ഷണാത്മകമാണെന്ന് അടയാളപ്പെടുത്തിയിട്ടുണ്ട്; ഉദാഹരണങ്ങളിൽ ഈ ഡയഗ്നോസ്റ്റിക്കുകൾ വ്യക്തമായി അംഗീകരിക്കുന്നു.

### മുൻവ്യവസ്ഥകൾ

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) അല്ലെങ്കിൽ അതിന് ശേഷമുള്ള പതിപ്പ്
- ഒരു [Azure സബ്‌സ്‌ക്രിപ്‌ഷൻ](https://azure.microsoft.com/free/) Microsoft Foundry പ്രോജക്റ്റും Responses പിന്തുണയുള്ള മോഡൽ ഡിപ്ലോയ്‌മെന്റും ഉള്ളത്
- ഇത് [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — ഇതുപയോഗിച്ച് സൈൻ ഇൻ ചെയ്യുക `az login`

### ആവശ്യമായ പരിസ്ഥിതി വേരിയബിളുകൾ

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

കാണുക [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) പൂർണ്ണമായ കോഡിനായി.

## 🎓 പ്രധാന കാര്യങ്ങൾ

1. **ഏജന്റ് ആർക്കിടെക്ചർ**: .NET-ൽ AI ഏജന്റുകൾ നിർമ്മിക്കുന്നതിന് Microsoft Agent Framework വൃത്തിയുള്ളതും ടൈപ്പ്-സുരക്ഷിതവുമായ സമീപനം നൽകുന്നു
2. **ടൂൾ സംയോജനം**: ഇതുപയോഗിച്ച് അലങ്കരിച്ച ഫംഗ്ഷനുകൾ `[Description]` ആട്രിബ്യൂട്ടുകൾ ഏജന്റിന് ലഭ്യമായ ടൂളുകളാകുന്നു
3. **കോൺഫിഗറേഷൻ മാനേജ്‌മെന്റ്**: പരിസ്ഥിതി വേരിയബിളുകളും സുരക്ഷിതമായ ക്രെഡൻഷ്യൽ കൈകാര്യം ചെയ്യലും .NET-ന്റെ മികച്ച രീതികൾ പിന്തുടരുന്നു
4. **Microsoft Foundry Responses API**: Azure.AI.Projects SDK വഴി ഏജന്റ് Microsoft Foundry Responses API ഉപയോഗിക്കുന്നു

## 🔗 അധിക ഉറവിടങ്ങൾ

- [Microsoft Agent Framework ഡോക്യുമെന്റേഷൻ](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDK-കൾ](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->