---
name: microsoft-docs
description: ស្វែងរកក្នុងឯកសារផ្លូវការរបស់ Microsoft ដើម្បីរកមើលគោលគំនិត មេរៀនណែនាំ
  និងឧទាហរណ៍កូដនៅទូទាំង Azure, .NET, Agent Framework, Aspire, VS Code, GitHub និងអ្វីៗជាច្រើនទៀត។
  ប្រើ Microsoft Learn MCP ជាលំនាំដើម ហើយប្រើ Context7 និង Aspire MCP សម្រាប់មាតិកាដែលមាននៅក្រៅ
  learn.microsoft.com។
---
# Microsoft Docs

ជំនាញស្រាវជ្រាវសម្រាប់ប្រព័ន្ធអេកូឡូស៊ីបច្ចេកវិទ្យា Microsoft។ គ្របដណ្តប់លើ learn.microsoft.com និងឯកសារដែលមាននៅក្រៅគេហទំព័រនេះ (ឃ្លាំង VS Code, GitHub, Aspire និង Agent Framework).

---

## លំនាំដើម៖ Microsoft Learn MCP

ប្រើឧបករណ៍ទាំងនេះសម្រាប់ **អ្វីៗទាំងអស់នៅលើ learn.microsoft.com** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows និងអ្វីៗជាច្រើនទៀត។ នេះជាឧបករណ៍ចម្បងសម្រាប់សំណួរឯកសារ Microsoft ភាគច្រើន។

| ឧបករណ៍ | គោលបំណង |
|------|---------|
| `microsoft_docs_search` | ស្វែងរកនៅ learn.microsoft.com — គោលគំនិត មគ្គុទ្ទេសក៍ មេរៀន និងការកំណត់រចនាសម្ព័ន្ធ |
| `microsoft_code_sample_search` | ស្វែងរកកូដគំរូដែលអាចដំណើរការបានពីឯកសារ Learn។ បញ្ចូល `language` (`python`, `csharp`ជាដើម។) ដើម្បីទទួលបានលទ្ធផលល្អបំផុត |
| `microsoft_docs_fetch` | ទាញយកខ្លឹមសារពេញលេញនៃទំព័រពី URL ជាក់លាក់មួយ (នៅពេលអត្ថបទដកស្រង់ពីការស្វែងរកមិនគ្រប់គ្រាន់) |

ប្រើ `microsoft_docs_fetch` បន្ទាប់ពីស្វែងរក នៅពេលត្រូវការមេរៀនពេញលេញ ជម្រើសកំណត់រចនាសម្ព័ន្ធទាំងអស់ ឬនៅពេលអត្ថបទដកស្រង់ពីការស្វែងរកត្រូវបានកាត់ខ្លី។

---

## ករណីលើកលែង៖ ពេលណាត្រូវប្រើឧបករណ៍ផ្សេងទៀត

ប្រភេទខាងក្រោមមាននៅ **ក្រៅពី** learn.microsoft.com។ សូមប្រើឧបករណ៍ដែលបានបញ្ជាក់ជំនួសវិញ។

### Aspire — ប្រើ Aspire MCP Server (ដែលគួរប្រើជាចម្បង) ឬ Context7

ឯកសារ Aspire មាននៅលើ **aspire.dev**, មិនមែន Learn ទេ។ ឧបករណ៍ល្អបំផុតអាស្រ័យលើកំណែ Aspire CLI របស់អ្នក៖

**CLI 13.2+** (ណែនាំ) — ម៉ាស៊ីនមេ Aspire MCP មានឧបករណ៍ស្វែងរកឯកសារដែលភ្ជាប់មកជាមួយ៖

| ឧបករណ៍ MCP | ការពិពណ៌នា |
|----------|-------------|
| `list_docs` | រាយឯកសារទាំងអស់ដែលមាននៅលើ aspire.dev |
| `search_docs` | ស្វែងរកតាមពាក្យគន្លឹះដែលមានការផ្តល់ទម្ងន់នៅទូទាំងខ្លឹមសារ aspire.dev |
| `get_doc` | ទាញយកឯកសារជាក់លាក់មួយតាម slug |

ទាំងនេះមានមកជាមួយ Aspire CLI 13.2 ([PR #14028](https://github.com/microsoft/aspire/pull/14028))។ ដើម្បីធ្វើបច្ចុប្បន្នភាព៖ `aspire update --self --channel daily`.

**CLI 13.1** — ម៉ាស៊ីនមេ MCP ផ្តល់ការស្វែងរកអាំងតេក្រាស្យុង (`list_integrations`, `get_integration_docs`) ប៉ុន្តែ **មិនមាន** ការស្វែងរកឯកសារទេ។ ប្រើ Context7 ជាជម្រើសបន្ទាប់៖

| លេខសម្គាល់បណ្ណាល័យ | ប្រើសម្រាប់ |
|---|---|
| `/microsoft/aspire.dev` | ចម្បង — មគ្គុទ្ទេសក៍ អាំងតេក្រាស្យុង ឯកសារយោង CLI និងការដាក់ឱ្យប្រើប្រាស់ |
| `/microsoft/aspire` | កូដប្រភព Runtime — ផ្នែកខាងក្នុង API និងព័ត៌មានលម្អិតអំពីការអនុវត្ត |
| `/communitytoolkit/aspire` | អាំងតេក្រាស្យុងសហគមន៍ — Go, Java, Node.js និង Ollama |

### VS Code — ប្រើ Context7

ឯកសារ VS Code មាននៅលើ **code.visualstudio.com**, មិនមែន Learn ទេ។

| លេខសម្គាល់បណ្ណាល័យ | ប្រើសម្រាប់ |
|---|---|
| `/websites/code_visualstudio` | ឯកសារសម្រាប់អ្នកប្រើ — ការកំណត់ មុខងារ ការបំបាត់កំហុស និងការអភិវឌ្ឍពីចម្ងាយ |
| `/websites/code_visualstudio_api` | Extension API — webviews, TreeViews, ពាក្យបញ្ជា និងចំណុចចូលរួមចំណែក |

### GitHub — ប្រើ Context7

ឯកសារ GitHub មាននៅលើ **docs.github.com** និង **cli.github.com**.

| លេខសម្គាល់បណ្ណាល័យ | ប្រើសម្រាប់ |
|---|---|
| `/websites/github_en` | Actions, API, ឃ្លាំងកូដ, សុវត្ថិភាព, ការគ្រប់គ្រង និង Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) ពាក្យបញ្ជា និងជម្រើស |

### Agent Framework — ប្រើ Learn MCP + Context7

មេរៀន Agent Framework មាននៅលើ learn.microsoft.com (ប្រើ `microsoft_docs_search`)ប៉ុន្តែ **ឃ្លាំង GitHub** មានព័ត៌មានលម្អិតកម្រិត API ដែលជាញឹកញាប់ថ្មីជាងឯកសារដែលបានផ្សព្វផ្សាយ — ជាពិសេសឯកសារយោង DevUI REST API ជម្រើស CLI និងអាំងតេក្រាស្យុង .NET។

| លេខសម្គាល់បណ្ណាល័យ | ប្រើសម្រាប់ |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | មេរៀន — មគ្គុទ្ទេសក៍ DevUI, ការតាមដាន និងការរៀបចំលំហូរការងារ |
| `/microsoft/agent-framework` | ព័ត៌មានលម្អិត API — ចំណុចបញ្ចប់ DevUI REST, ជម្រើស CLI, ការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ និង .NET `AddDevUI`/`MapDevUI` |

**គន្លឹះ DevUI:** ស្វែងរកប្រភពគេហទំព័រ Learn សម្រាប់មគ្គុទ្ទេសក៍របៀបធ្វើ បន្ទាប់មកស្វែងរកប្រភពឃ្លាំងកូដសម្រាប់ព័ត៌មានលម្អិតជាក់លាក់កម្រិត API (គ្រោងការណ៍ endpoint ការកំណត់ proxy និងសញ្ញាសម្ងាត់ផ្ទៀងផ្ទាត់អត្តសញ្ញាណ).

---

## ការដំឡើង Context7

សម្រាប់សំណួរ Context7 ណាមួយ សូមដោះស្រាយលេខសម្គាល់បណ្ណាល័យជាមុន (ម្តងក្នុងមួយសម័យ):

1. ហៅ `mcp_context7_resolve-library-id` ជាមួយឈ្មោះបច្ចេកវិទ្យា
2. ហៅ `mcp_context7_query-docs` ជាមួយលេខសម្គាល់បណ្ណាល័យដែលបានត្រឡប់មកវិញ និងសំណួរជាក់លាក់មួយ

---

## របៀបសរសេរសំណួរដែលមានប្រសិទ្ធភាព

បញ្ជាក់ឱ្យច្បាស់ — រួមបញ្ចូលកំណែ គោលបំណង និងភាសា៖

```
# ❌ Too broad
"Azure Functions"
"agent framework"

# ✅ Specific
"Azure Functions Python v2 programming model"
"Cosmos DB partition key design best practices"
"GitHub Actions workflow_dispatch inputs matrix strategy"
"Aspire AddUvicornApp Python FastAPI integration"
"DevUI serve agents tracing OpenTelemetry directory discovery"
"Agent Framework workflow conditional edges branching handoff"
```

រួមបញ្ចូលបរិបទ៖
- **កំណែ** នៅពេលពាក់ព័ន្ធ (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **គោលបំណងការងារ** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **ភាសា** សម្រាប់ឯកសារពហុភាសា (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->