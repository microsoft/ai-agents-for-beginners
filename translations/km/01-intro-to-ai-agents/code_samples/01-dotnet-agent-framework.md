# 🌍 ភ្នាក់ងារទេសចរណ៍ AI ជាមួយ Microsoft Agent Framework (.NET)

## 📋 ទិដ្ឋភាពទូទៅនៃសេណារីយ៉ូ

ឧទាហរណ៍នេះបង្ហាញពីរបៀបបង្កើតភ្នាក់ងាររៀបចំផែនការធ្វើដំណើរដ៏ឆ្លាតវៃ ដោយប្រើ Microsoft Agent Framework សម្រាប់ .NET។ ភ្នាក់ងារអាចបង្កើតគម្រោងដំណើរកម្សាន្តមួយថ្ងៃដែលមានលក្ខណៈផ្ទាល់ខ្លួន សម្រាប់គោលដៅចៃដន្យនៅជុំវិញពិភពលោកដោយស្វ័យប្រវត្តិ។

### សមត្ថភាពសំខាន់ៗ៖

- 🎲 **ការជ្រើសរើសគោលដៅចៃដន្យ**: ប្រើឧបករណ៍ផ្ទាល់ខ្លួនដើម្បីជ្រើសរើសកន្លែងវិស្សមកាល
- 🗺️ **ការរៀបចំផែនការដំណើរកម្សាន្តដ៏ឆ្លាតវៃ**: បង្កើតគម្រោងលម្អិតតាមថ្ងៃនីមួយៗ
- 🔄 **ការផ្សាយទិន្នន័យតាមពេលវេលាជាក់ស្តែង**: គាំទ្រទាំងការឆ្លើយតបភ្លាមៗ និងការផ្សាយទិន្នន័យ
- 🛠️ **ការរួមបញ្ចូលឧបករណ៍ផ្ទាល់ខ្លួន**: បង្ហាញពីរបៀបពង្រីកសមត្ថភាពរបស់ភ្នាក់ងារ

## 🔧 ស្ថាបត្យកម្មបច្ចេកទេស

### បច្ចេកវិទ្យាស្នូល

- **Microsoft Agent Framework**: ការអនុវត្ត .NET ចុងក្រោយបំផុតសម្រាប់ការអភិវឌ្ឍភ្នាក់ងារ AI
- **Microsoft Foundry (Responses API)**: ប្រើ Microsoft Foundry Responses API សម្រាប់ការសន្និដ្ឋានដោយម៉ូដែល
- **Azure Identity**: ការចូលគណនីដោយសុវត្ថិភាពតាមរយៈ `AzureCliCredential` (`az login`)
- **ការកំណត់រចនាសម្ព័ន្ធដោយសុវត្ថិភាព**: ការគ្រប់គ្រង endpoint ដោយផ្អែកលើបរិស្ថាន

### សមាសធាតុសំខាន់ៗ

1. **AIAgent**: អ្នកសម្របសម្រួលភ្នាក់ងារសំខាន់ ដែលគ្រប់គ្រងលំហូរសន្ទនា
2. **ឧបករណ៍ផ្ទាល់ខ្លួន**: `GetRandomDestination()` function ដែលភ្នាក់ងារអាចប្រើបាន
3. **Responses Client**: ចំណុចប្រទាក់សន្ទនាដែលផ្អែកលើ Microsoft Foundry Responses
4. **ការគាំទ្រការផ្សាយទិន្នន័យ**: សមត្ថភាពបង្កើតការឆ្លើយតបតាមពេលវេលាជាក់ស្តែង

### លំនាំនៃការរួមបញ្ចូល

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 ចាប់ផ្តើម

ភ្នាក់ងារនៅក្នុងគំរូនេះដំណើរការក្នុងដំណើរការតែមួយ។ ពួកវាហៅ project Responses API ដើម្បីធ្វើការសន្និដ្ឋានដោយម៉ូដែល ហើយមិនមែនជាកំណែភ្នាក់ងារដែលបានចុះបញ្ជីក្នុង Foundry ទេ។ កញ្ចប់ SDK ដែលបានកំណត់ជាក់លាក់បង្ហាញថា ប្រភេទ Responses និងឧបករណ៍មួយចំនួនស្ថិតក្នុងស្ថានភាពសាកល្បង។ ឧទាហរណ៍ទាំងនេះបើកការពិនិត្យរោគវិនិច្ឆ័យទាំងនោះយ៉ាងច្បាស់។

### តម្រូវការជាមុន

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ឬខ្ពស់ជាងនេះ
- មាន [ការជាវ Azure](https://azure.microsoft.com/free/) ដែលមាន project Microsoft Foundry និងការដាក់ឱ្យប្រើប្រាស់ម៉ូដែលដែលគាំទ្រ Responses
- ឧបករណ៍ [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — ចូលគណនីដោយប្រើ `az login`

### អថេរបរិស្ថានដែលត្រូវការ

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

### កូដគំរូ

ដើម្បីដំណើរការឧទាហរណ៍កូដ,

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

ឬប្រើ dotnet CLI៖

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

មើល [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) សម្រាប់កូដពេញលេញ។

## 🎓 ចំណុចសំខាន់ៗដែលបានរៀន

1. **ស្ថាបត្យកម្មភ្នាក់ងារ**: Microsoft Agent Framework ផ្តល់វិធីសាស្ត្រដែលមានរចនាសម្ព័ន្ធច្បាស់លាស់ និងសុវត្ថិភាពតាមប្រភេទ ដើម្បីបង្កើតភ្នាក់ងារ AI ក្នុង .NET
2. **ការរួមបញ្ចូលឧបករណ៍**: មុខងារដែលបានដាក់ attribute `[Description]` នឹងក្លាយជាឧបករណ៍ដែលភ្នាក់ងារអាចប្រើបាន
3. **ការគ្រប់គ្រងការកំណត់រចនាសម្ព័ន្ធ**: អថេរបរិស្ថាន និងការគ្រប់គ្រងព័ត៌មានសម្ងាត់ដោយសុវត្ថិភាព អនុវត្តតាមការអនុវត្តល្អបំផុតរបស់ .NET
4. **Microsoft Foundry Responses API**: ភ្នាក់ងារប្រើ Microsoft Foundry Responses API តាមរយៈ SDK Azure.AI.Projects

## 🔗 ធនធានបន្ថែម

- [ឯកសារ Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [SDK របស់ Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->