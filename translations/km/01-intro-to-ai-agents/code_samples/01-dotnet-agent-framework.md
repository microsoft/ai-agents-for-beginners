# 🌍 ភ្នាក់ងារទេសចរណ៍ AI ជាមួយ Microsoft Agent Framework (.NET)

## 📋 ទិដ្ឋភាពទូទៅនៃសេណារីយ៉ូ

ឧទាហរណ៍នេះបង្ហាញពីរបៀបបង្កើតភ្នាក់ងាររៀបចំផែនការធ្វើដំណើរដ៏ឆ្លាតវៃ ដោយប្រើ Microsoft Agent Framework សម្រាប់ .NET។ ភ្នាក់ងារអាចបង្កើតកាលវិភាគធ្វើដំណើរមួយថ្ងៃទៅកាន់គោលដៅចៃដន្យនានាជុំវិញពិភពលោក ដែលត្រូវបានរៀបចំតាមបំណងដោយស្វ័យប្រវត្តិ។

### សមត្ថភាពសំខាន់ៗ៖

- 🎲 **ការជ្រើសរើសគោលដៅចៃដន្យ**៖ ប្រើឧបករណ៍ផ្ទាល់ខ្លួនដើម្បីជ្រើសរើសកន្លែងវិស្សមកាល
- 🗺️ **ការរៀបចំផែនការធ្វើដំណើរដ៏ឆ្លាតវៃ**៖ បង្កើតកាលវិភាគលម្អិតប្រចាំថ្ងៃ
- 🔄 **ការផ្សាយទិន្នន័យតាមពេលវេលាជាក់ស្តែង**៖ គាំទ្រទាំងការឆ្លើយតបភ្លាមៗ និងការផ្សាយជាបន្តបន្ទាប់
- 🛠️ **ការរួមបញ្ចូលឧបករណ៍ផ្ទាល់ខ្លួន**៖ បង្ហាញពីរបៀបពង្រីកសមត្ថភាពភ្នាក់ងារ

## 🔧 ស្ថាបត្យកម្មបច្ចេកទេស

### បច្ចេកវិទ្យាស្នូល

- **Microsoft Agent Framework**៖ ការអនុវត្ត .NET ចុងក្រោយបំផុតសម្រាប់ការអភិវឌ្ឍភ្នាក់ងារ AI
- **Microsoft Foundry (Responses API)**៖ ប្រើ Microsoft Foundry Responses API សម្រាប់ការសន្និដ្ឋានរបស់ម៉ូដែល
- **Azure Identity**៖ ការចូលប្រើប្រាស់ដោយសុវត្ថិភាពតាមរយៈ `AzureCliCredential` (`az login`)
- **ការកំណត់រចនាសម្ព័ន្ធប្រកបដោយសុវត្ថិភាព**៖ ការគ្រប់គ្រងចំណុចបញ្ចប់ដោយផ្អែកលើបរិស្ថាន

### សមាសធាតុសំខាន់ៗ

1. **AIAgent**៖ អ្នកសម្របសម្រួលភ្នាក់ងារសំខាន់ ដែលគ្រប់គ្រងលំហូរសន្ទនា
2. **ឧបករណ៍ផ្ទាល់ខ្លួន**៖ មុខងារ `GetRandomDestination()` ដែលអាចប្រើបានដោយភ្នាក់ងារ
3. **Responses Client**៖ ចំណុចប្រទាក់សន្ទនាដែលផ្អែកលើ Microsoft Foundry Responses
4. **ការគាំទ្រការផ្សាយជាបន្តបន្ទាប់**៖ សមត្ថភាពបង្កើតការឆ្លើយតបតាមពេលវេលាជាក់ស្តែង

### លំនាំនៃការរួមបញ្ចូល

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 ចាប់ផ្តើមប្រើប្រាស់

ភ្នាក់ងារនៅក្នុងគំរូនេះដំណើរការក្នុងដំណើរការកម្មវិធី។ ពួកវាហៅ API Responses របស់គម្រោងសម្រាប់ការសន្និដ្ឋានរបស់ម៉ូដែល ហើយមិនមែនជាកំណែភ្នាក់ងារដែលបានចុះឈ្មោះក្នុង Foundry ទេ។ កញ្ចប់ SDK ដែលបានកំណត់កំណែជាក់លាក់សម្គាល់ប្រភេទ Responses និងឧបករណ៍មួយចំនួនថាជាប្រភេទពិសោធន៍។ ឧទាហរណ៍ទាំងនេះបើកការត្រួតពិនិត្យរោគវិនិច្ឆ័យទាំងនោះយ៉ាងច្បាស់លាស់។

### តម្រូវការជាមុន

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ឬខ្ពស់ជាងនេះ
- [ការជាវ Azure](https://azure.microsoft.com/free/) ដែលមានគម្រោង Microsoft Foundry និងការដាក់ឱ្យប្រើប្រាស់ម៉ូដែលដែលគាំទ្រ Responses
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — ចូលប្រើដោយប្រើ `az login`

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

ដើម្បីដំណើរការឧទាហរណ៍កូដ៖

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

ឬប្រើ dotnet CLI៖

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

សូមមើល [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) សម្រាប់កូដពេញលេញ។

## 🎓 ចំណុចសំខាន់ៗដែលត្រូវចងចាំ

1. **ស្ថាបត្យកម្មភ្នាក់ងារ**៖ Microsoft Agent Framework ផ្តល់វិធីសាស្ត្រដែលស្អាត និងមានសុវត្ថិភាពប្រភេទទិន្នន័យ សម្រាប់បង្កើតភ្នាក់ងារ AI ក្នុង .NET
2. **ការរួមបញ្ចូលឧបករណ៍**៖ មុខងារដែលបានកំណត់គុណលក្ខណៈ `[Description]` ក្លាយជាឧបករណ៍ដែលភ្នាក់ងារអាចប្រើបាន
3. **ការគ្រប់គ្រងការកំណត់រចនាសម្ព័ន្ធ**៖ អថេរបរិស្ថាន និងការគ្រប់គ្រងព័ត៌មានសម្គាល់សុវត្ថិភាព អនុវត្តតាមការអនុវត្តល្អបំផុតរបស់ .NET
4. **Microsoft Foundry Responses API**៖ ភ្នាក់ងារប្រើ Microsoft Foundry Responses API តាមរយៈ Azure.AI.Projects SDK

## 🔗 ធនធានបន្ថែម

- [ឯកសារណែនាំ Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDKs](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->