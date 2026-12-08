# កំណត់ហេតុនៃការផ្លាស់ប្តូរ

រាល់ការផ្លាស់ប្តូរសំខាន់ៗចំពោះវគ្គសិក្សា **ភ្នាក់ងារ AI សម្រាប់អ្នកចាប់ផ្តើម** ត្រូវបានកត់ត្រានៅក្នុងឯកសារនេះ។

## [ចេញផ្សាយ] — 2026-12-07

### បានបន្ថែម

- **ការណែនាំចូល Azure ដោយប្រើគណនីផ្ទាល់ខ្លួន** នៅក្នុង [ការរៀបចំវគ្គសិក្សា](./00-course-setup/README.md) រួមមានការជ្រើសរើស tenant ការកំណត់ tenant ជាជម្រើស ការចូលប្រើគម្រោង Foundry ការផ្ទៀងផ្ទាត់ការរៀបចំ និងការដោះស្រាយបញ្ហាការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ។
- **ឧទាហរណ៍ Foundry prompt-agent និង Copilot harness ដែលអាចដំណើរការបាន** នៅក្នុងមេរៀន 02 ព្រមទាំងការណែនាំប្រៀបធៀប prompt, hosted និងប្រភេទភ្នាក់ងារ Microsoft ផ្សេងទៀត។
- **ភាពអាស្រ័យ A2A ពីចម្ងាយជាជម្រើស** នៅក្នុង [មេរៀន 11](./11-agentic-protocols/README.md) ដោយបំបែកចេញពីការដំឡើងវគ្គសិក្សាលំនាំដើម ព្រោះសៀវភៅកត់ត្រាលំហូរការងាររបស់វាបង្ហាញការសហការក្នុងដំណើរការតែមួយ។
- **ឧទាហរណ៍ធ្វើដំណើរដំណាលគ្នានៅមេរៀន 08 ត្រូវបានកែតម្រូវ** ដើម្បីឱ្យអ្នករៀបចំផែនការដំណើរការដោយឯករាជ្យ ចម្លើយដែលបានស្ទ្រីមនីមួយៗមានស្លាក ID របស់ executor ហើយមគ្គុទ្ទេសក៍ត្រូវគ្នានឹងក្រាហ្វ fan-out ក្នុងសៀវភៅកត់ត្រា និងពន្យល់ពីពេលដែលគួរប្រើភាពអាស្រ័យតាមលំដាប់។

### បានផ្លាស់ប្តូរ

- **បានធ្វើបច្ចុប្បន្នភាពទិដ្ឋភាពទូទៅវគ្គសិក្សា និងការណែនាំអំពីការរៀន** នៅក្នុង README ចម្បង និង [មគ្គុទ្ទេសក៍សិក្សា](./STUDY_GUIDE.md) ដោយបញ្ជាក់ឱ្យច្បាស់អំពីផ្លូវ Foundry, Azure OpenAI ផ្ទាល់ និង local-provider ហើយភ្ជាប់ទៅតម្រូវការជាមុននៃមេរៀន។
- **បានធ្វើឱ្យការផ្ទៀងផ្ទាត់អត្តសញ្ញាណមានស្តង់ដារ សម្រាប់សៀវភៅកត់ត្រា Python Agent Framework ដែលប្រើ Foundry** ដោយប្រើព័ត៌មានសម្គាល់ Azure CLI និងកំណត់គោលដៅ tenant ជាជម្រើស ព្រមទាំងការត្រួតពិនិត្យជាមុនដែលអាចអនុវត្តបាន។ មិនមានការកំណត់ Azure ផ្ទាល់ ឬព័ត៌មានសម្ងាត់ត្រូវបានដាក់បញ្ចូលទេ។
- **បានធ្វើបច្ចុប្បន្នភាពការកំណត់កំណែភាពអាស្រ័យ SDK លំនាំដើម** និងចងក្រងជាឯកសារដាច់ដោយឡែកអំពី A2A adapter និង SDK ជាជម្រើសនៅក្នុង `11-agentic-protocols/code_samples/requirements-a2a.txt`។
- **បានផ្លាស់ប្តូរ MCP server នៃមេរៀន 11 ទៅ API `MCPServer` របស់ MCP SDK 2.x** បានធ្វើបច្ចុប្បន្នភាព client ផ្ទាល់របស់វាសម្រាប់ `streamable_http_client` និងបំបែកសំណុំភាពអាស្រ័យ MCP 1.x របស់ Chainlit demo។ ឧទាហរណ៍ protocol បង្ហាញពី progress និង elicitation ដោយមិនប្រើការជូនដំណឹង sampling ឬ logging ដែល server ចាប់ផ្តើម និងត្រូវបានលែងប្រើទៀតទេ។
- **បានកែតម្រូវការណែនាំអំពីការអនុញ្ញាតសម្រាប់ការធ្វើតេស្ត smoke** ដោយប្រើ Foundry Agent Consumer សម្រាប់អត្តសញ្ញាណ workload ជំនួសឱ្យតួនាទី Foundry User របស់អ្នកអភិវឌ្ឍន៍។

### ការផ្ទៀងផ្ទាត់ និងដែនកំណត់

- សំណុំភាពអាស្រ័យបច្ចុប្បន្ននៅ root និងសំណុំដាច់ដោយឡែករបស់ Chainlit បានដោះស្រាយដោយជោគជ័យជាមួយ `pip install --dry-run`; សន្ទស្សន៍កញ្ចប់ដែលបានបោះពុម្ពផ្សាយបានបញ្ជាក់ថាកំណែ Agent Framework, Azure និង MCP ដែលបានកំណត់គឺជាកំណែបច្ចុប្បន្ន។
- ការធ្វើតេស្ត MCP event-store ចំនួនប្រាំមួយបានជោគជ័យ។ ការដំណើរការរួមបញ្ចូល loopback លើ MCP SDK 2.3.0 បានរាយបញ្ជី tools ទទួលយក elicitation ដំណើរការ tools ទាំងបីរបស់ server និងទទួលបាន progress callbacks; ក្រាហ្វធ្វើដំណើរដំណាលគ្នាក៏បានជោគជ័យលើ Agent Framework Core 1.26.0 ដោយប្រើ test agents មូលដ្ឋាន។
- ការផ្ទៀងផ្ទាត់ផ្ទាល់ពីមុនបានគ្របដណ្តប់លើសៀវភៅកត់ត្រា Python Agent Framework ស្នូលចំនួនដប់ និងឧទាហរណ៍ prompt-agent និង harness នៃមេរៀន 02 ដោយមានការធ្វើតេស្តផ្តោតលើការផ្ទៀងផ្ទាត់អត្តសញ្ញាណចំនួនប្រាំបានជោគជ័យ។ ការផ្ទៀងផ្ទាត់នេះធ្វើឡើងមុនការធ្វើបច្ចុប្បន្នភាពភាពអាស្រ័យបច្ចុប្បន្ន ហើយមិនបញ្ជាក់ថាសៀវភៅកត់ត្រាទាំងអស់ដំណើរការលើកំណែដែលបានកំណត់បច្ចុប្បន្ននោះទេ។
- កញ្ចប់ A2A ជាជម្រើសទាំងពីរបានឆ្លងកាត់ការត្រួតពិនិត្យភាពអាស្រ័យ និងការបង្កើត client មូលដ្ឋាន។ ភាពអន្តរប្រតិបត្តិការរបស់ A2A ពីចម្ងាយមិនត្រូវបានធ្វើតេស្តទេ។
- ការចូលដោយប្រើគណនីផ្ទាល់ខ្លួន ការដំណើរការ Foundry ដែលបានបង្ហោះ ការដំណើរការសៀវភៅកត់ត្រាដោយប្រើ Azure លំហូរការងារការតភ្ជាប់ Bing នៃមេរៀន 08 និងការដាក់ឱ្យប្រើប្រាស់ hosted-agent មិនត្រូវបានធ្វើតេស្តផ្ទាល់ទេ; លំហូរការងាររបស់មេរៀន 08 ត្រូវបានសាកល្បងដោយប្រើ test agents មូលដ្ឋាន។
- មិនមានការកំណត់គម្រោងផ្ទាល់ ឬព័ត៌មានសម្ងាត់ត្រូវបានបន្ថែមទេ ហើយឯកសារបកប្រែក៏មិនត្រូវបានកែប្រែដែរ។

## [ចេញផ្សាយ] — 2026-12-02

### បានបន្ថែម

- **ទិដ្ឋភាពទូទៅអំពីប្រភេទភ្នាក់ងារ Microsoft** នៅក្នុង [មេរៀន 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): តារាងប្រៀបធៀបសម្រាប់ភ្នាក់ងារ Microsoft 365 Copilot ប្រភេទ declarative/custom engine និងភ្នាក់ងារ Microsoft Foundry ប្រភេទ prompt, voice-based prompt និង hosted; ការណែនាំអំពី runtime របស់ Microsoft Copilot harness (preview); មគ្គុទ្ទេសក៍ជ្រើសរើស និងសំណួរត្រួតពិនិត្យចំណេះដឹងចំនួនបី។
- **តំណភ្ជាប់ឆ្លងមេរៀន** ពី [មេរៀន 01](./01-intro-to-ai-agents/README.md), [មេរៀន 14](./14-microsoft-agent-framework/README.md) និង [មេរៀន 16](./16-deploying-scalable-agents/README.md) ព្រមទាំងតំណភ្ជាប់ទៅកាន់ context engineering និង memory នៅក្នុងមេរៀន 12 និង 13។

### បានផ្លាស់ប្តូរ

- **ការណែនាំអំពីសេវាកម្មក្នុងមេរៀន 02** ឥឡូវនេះប្រើ Microsoft Foundry Agent Service (ពីមុនហៅថា Azure AI Agent Service) ដកចេញការបញ្ជាក់ជារួមថាជា public preview បែងចែក stack V2 របស់វគ្គសិក្សាពីឧទាហរណ៍ SDK thread/run ចាស់ និងភ្ជាប់ទៅឯកសារបច្ចុប្បន្ន។
- **ការណែនាំអំពីការបង្ហោះក្នុងមេរៀន 16** ឥឡូវនេះបែងចែករវាងការគ្រប់គ្រង orchestration ដោយខ្លួនឯងនៅក្នុង hosted agent និង orchestration ដែលគ្រប់គ្រងដោយ Foundry នៅក្នុង prompt agent។ Microsoft Copilot harness preview មិនត្រូវបានណែនាំសម្រាប់ workload ផលិតកម្មទេ។
- **ការកែតម្រូវផ្អែកលើប្រភពបច្ចុប្បន្ន** រួមមាន Work IQ Dev Tools ជាផ្លូវ pro-code ដែលបានណែនាំសម្រាប់សេណារីយ៉ូ declarative-agent របស់ Microsoft 365 ដែលគាំទ្រ និងជម្រើសរបស់ Copilot Studio ក្នុងការបង្កើតភ្នាក់ងារដែលប្រើ harness ពីភ្នាក់ងារ standard-harness។

### កំណត់ចំណាំ និងដែនកំណត់ដែលដឹង

- Foundry declarative workflows (preview) ត្រូវបានបញ្ឈប់នៅ **1 December 2026**; ទិដ្ឋភាពទូទៅចង្អុលទៅ Microsoft Agent Framework សម្រាប់ orchestration ដោយផ្អែកលើកូដ និងការណែនាំអំពីការផ្លាស់ប្តូរ។
- ប្រភពត្រូវបានពិនិត្យនៅ **2 December 2026**។ ឧទាហរណ៍កូដ សៀវភៅកត់ត្រា ភាពអាស្រ័យ និង CI មិនត្រូវបានផ្លាស់ប្តូរទេ។ ការបកប្រែ និងរូបភាពដែលបានបកប្រែទុកឱ្យ Co-op Translator ធ្វើបន្ទាប់ពី merge។

## [ចេញផ្សាយ] — 2026-07-14

ការចេញផ្សាយនេះផ្លាស់ប្តូរវគ្គសិក្សាឱ្យឈប់ប្រើម៉ូដែលពីរដែលទើបត្រូវបានប្រកាសថានឹងលែងប្រើ ផ្លាស់ប្តូរសៀវភៅកត់ត្រាមេរៀនដែលនៅសល់ទៅប្រើ Microsoft Agent Framework API ដែលមានស្ថិរភាព និងផ្ទៀងផ្ទាត់សៀវភៅកត់ត្រា Python ធៀបនឹងការដាក់ប្រើ Microsoft Foundry ផ្ទាល់។

### បានផ្លាស់ប្តូរ

- **បានបញ្ឈប់ការប្រើម៉ូដែលដែលត្រូវបានប្រកាសថានឹងលែងប្រើ (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`)។** ទាំង `gpt-4.1` និង `gpt-4.1-mini` ឥឡូវនេះត្រូវបានប្រកាសថានឹងលែងប្រើ (កាលបរិច្ឆេទបញ្ឈប់ដែលបានប្រកាសគឺ **14 October 2026**)។ បានជំនួសរាល់ការយោងនៅក្នុងវគ្គសិក្សា (ឯកសារ `.env.example` សៀវភៅកត់ត្រា និងឧទាហរណ៍ Python/.NET) ដោយប្រើ `gpt-5-mini` ដែលមិនត្រូវបានប្រកាសថានឹងលែងប្រើ។ ឧទាហរណ៍ model-routing ក្នុងមេរៀន 16 រក្សាភាពផ្ទុយគ្នារវាងម៉ូដែលតូច/ធំ ដោយប្រើ `gpt-5-nano` (តូច) និង `gpt-5-mini` (ធំ)។ ឯកសារភាគីទីបីដែលបានដាក់បញ្ចូល ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), អត្ថបទ GitHub Models ប្រវត្តិសាស្ត្រ និងកំណត់សម្គាល់សមត្ថភាពរបស់ skill `azure-openai-to-responses` ត្រូវបានទុកមិនកែប្រែដោយចេតនា។
- **សៀវភៅកត់ត្រា handoff នៃមេរៀន 14 ត្រូវបានផ្លាស់ប្តូរទៅប្រើ API ដែលមានស្ថិរភាព។** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) ឥឡូវនេះប្រើ `agent_framework.orchestrations.HandoffBuilder` ជាមួយ `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, ការស្ទ្រីមផ្អែកលើ `event.type` និង `FoundryChatClient` (ជំនួសនិមិត្តសញ្ញា `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` ដែលត្រូវបានដកចេញពីកំណែមុន 1.0)។
- **សៀវភៅកត់ត្រា human-in-the-loop នៃមេរៀន 14 ត្រូវបានផ្លាស់ប្តូរទៅប្រើ API ដែលមានស្ថិរភាព។** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) ឥឡូវនេះផ្អាកតាមរយៈ `ctx.request_info(...)` + `@response_handler` (ជំនួស `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse` ដែលត្រូវបានដកចេញ) បង្កើតដោយប្រើ `WorkflowBuilder(start_executor=..., output_executors=[...])` ដំណើរការលទ្ធផលមានរចនាសម្ព័ន្ធតាមរយៈ `default_options={"response_format": ...}` និងប្រើចម្លើយដែលបានសរសេរជាស្គ្រីប ដើម្បីឱ្យសៀវភៅកត់ត្រាដំណើរការដោយគ្មានអ្នកមើល (គ្មាន `input()` ដែលរារាំងការដំណើរការ)។
- **ការកំណត់រចនាសម្ព័ន្ធបរិស្ថាន** ([.env.example](../../.env.example)): បានប្តូរឈ្មោះការដាក់ប្រើម៉ូដែលទៅជា `gpt-5-mini`; បានបន្ថែម `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (ការបញ្ជូនតាមផ្លូវក្នុងមេរៀន 16) និង `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` ដែលមុននេះបាត់ (browser-use ក្នុងមេរៀន 15)។
- **ភាពអាស្រ័យ** ([requirements.txt](../../requirements.txt)): បានកំណត់កំណែ `agent-framework`, `agent-framework-foundry` និង `agent-framework-openai` ទៅជា `~=1.10.0` ដើម្បីទទួលបានសំណុំដែលស្របគ្នា និងបានផ្ទៀងផ្ទាត់ (កំណែ 1.11.0 នាំមកនូវការផ្លាស់ប្តូរដែលអាចបំបែកការដំណើរការសាកល្បងទៅកាន់ interface ដែលមេរៀនទាំងនេះប្រើ)។

### កំណត់ចំណាំ និងដែនកំណត់ដែលដឹង

- **បានផ្ទៀងផ្ទាត់ធៀបនឹង Microsoft Foundry ផ្ទាល់។** សៀវភៅកត់ត្រា Python ត្រូវបានដំណើរការដោយគ្មានចំណុចប្រទាក់អ្នកប្រើ ជាមួយ `nbconvert` ធៀបនឹងគម្រោង Microsoft Foundry ដែលប្រើ `gpt-5-mini` (និង `gpt-5-nano` សម្រាប់ការបញ្ជូនតាមផ្លូវក្នុងមេរៀន 16)។ ដាក់ប្រើម៉ូដែលដែលមិនត្រូវបានប្រកាសថានឹងលែងប្រើដែលសមស្របនៅក្នុងគម្រោងផ្ទាល់ខ្លួនរបស់អ្នក; សៀវភៅកត់ត្រាអានឈ្មោះការដាក់ប្រើពី `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`។
- **មេរៀនខ្លះនៅតែត្រូវការធនធានបន្ថែម។** មេរៀន 05 ត្រូវការ Azure AI Search; លំហូរការងារ Bing-grounding របស់មេរៀន 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) ត្រូវការការតភ្ជាប់ Bing និងឧបករណ៍ដែលបានបង្ហោះរបស់ Microsoft Foundry Agent Service; មេរៀន 13 (Cognee) និងមេរៀន 17 (Foundry Local) ត្រូវការ runtime ផ្ទាល់ខ្លួន។

## [ចេញផ្សាយ] — 2026-07-13

ការចេញផ្សាយនេះបន្ថែមមេរៀនថ្មីពីរដែលបំពេញដំណាក់កាលដាក់ឱ្យប្រើ — ពង្រីកភ្នាក់ងារទៅកាន់ Microsoft Foundry និងបង្រួមវាទៅកុំព្យូទ័រកន្លែងធ្វើការតែមួយ — ព្រមទាំង pipeline សម្រាប់តេស្ត smoke ការធ្វើបច្ចុប្បន្នភាពការរុករកក្នុងវគ្គសិក្សា ជំនាញថ្មីសម្រាប់អ្នករៀន និងម៉ាកយីហោដែលបានធ្វើបច្ចុប្បន្នភាព។

### បានបន្ថែម

- **មេរៀន 16 — ការដាក់ឱ្យប្រើភ្នាក់ងារដែលអាចពង្រីកទំហំបានជាមួយ Microsoft Foundry។** មេរៀនថ្មី [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) និងសៀវភៅកត់ត្រាដែលអាចដំណើរការបាន [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) សម្រាប់បង្កើតភ្នាក់ងារជំនួយអតិថិជនកម្រិតផលិតកម្ម (tools, RAG, memory, model routing, response caching, human approval, evaluation gate និង OpenTelemetry tracing) ព្រមទាំងដ្យាក្រាម Mermaid សម្រាប់ការអភិវឌ្ឍ/ការដាក់ឱ្យប្រើ/runtime ការត្រួតពិនិត្យចំណេះដឹង កិច្ចការដែលត្រូវធ្វើ និងបញ្ហាប្រកួតប្រជែង។
- **មេរៀន 17 — ការបង្កើតភ្នាក់ងារ AI មូលដ្ឋានដោយប្រើ Foundry Local និង Qwen។** មេរៀនថ្មី [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) និងសៀវភៅកត់ត្រា [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) សម្រាប់បង្កើតជំនួយការវិស្វកម្មដែលដំណើរការទាំងស្រុងលើឧបករណ៍ (ការហៅ function របស់ Qwen តាមរយៈ Foundry Local, file tools ក្នុង sandbox, RAG មូលដ្ឋានជាមួយ Chroma និង MCP មូលដ្ឋានជាជម្រើស) ព្រមទាំងដ្យាក្រាមសម្រាប់ local-only / local-RAG / tool-calling ការត្រួតពិនិត្យចំណេះដឹង កិច្ចការដែលត្រូវធ្វើ និងបញ្ហាប្រកួតប្រជែង។
- **Pipeline សម្រាប់តេស្ត smoke។** លំហូរការងារ [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) ថ្មី [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) ព្រមទាំងបញ្ជីកាតាឡុកតាមមេរៀននៅក្រោម [tests/](./tests/README.md) សម្រាប់ភ្នាក់ងារដែលអាចដាក់ឱ្យប្រើបាននៅក្នុងមេរៀន 01, 04, 05 និង 16 ដោយមាន README លិបិក្រមដែលផ្គូផ្គងកាតាឡុកនីមួយៗទៅនឹងមេរៀន និងឈ្មោះ hosted-agent។ មេរៀន 16 បន្ថែមផ្នែក "ការផ្ទៀងផ្ទាត់ភ្នាក់ងារដែលបានដាក់ឱ្យប្រើដោយប្រើការធ្វើតេស្ត Smoke"; មេរៀន 01/04/05 បន្ថែមការយោងទៅការធ្វើតេស្ត smoke ជាជម្រើស។
- **ជំនាញសម្រាប់អ្នករៀន។** Agent Skills ថ្មីនៅក្រោម `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (បញ្ចូលការណែនាំពីមេរៀន 16 និង 17) និង [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (របៀបផ្ទៀងផ្ទាត់ឧទាហរណ៍សៀវភៅកត់ត្រាធៀបនឹងការរៀបចំ Microsoft Foundry / Azure OpenAI ផ្ទាល់)។
- **កម្មវិធីដំណើរការផ្ទៀងផ្ទាត់សៀវភៅកត់ត្រា។** មាន [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) ថ្មី ដែលដំណើរការសៀវភៅកត់ត្រា Python ទាំងអស់ដោយគ្មានចំណុចប្រទាក់អ្នកប្រើ ជាមួយ `nbconvert` ហើយបង្ហាញតារាង PASS/FAIL (ព្រមទាំង `results.json`)។ វារកឃើញ root របស់ repo និង Python ដោយស្វ័យប្រវត្តិ មិនរាប់បញ្ចូលសៀវភៅកត់ត្រាដែលមិនមែនជារបស់វគ្គសិក្សា (`.venv`, `site-packages`, `translations`, ឯកសារទ្រព្យសកម្មនៃ skill template) និងសៀវភៅកត់ត្រា `.NET` តាមលំនាំដើម ហើយគាំទ្រ `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet` និង `-Python`។
- **ការរុករកក្នុងវគ្គសិក្សា។** បានបន្ថែមតំណទៅមេរៀនមុន/បន្ទាប់សម្រាប់មេរៀន 11–15 (ដែលពីមុនមិនមាន) ដើម្បីឱ្យមេរៀនទាំងមូលភ្ជាប់គ្នាពី 00 → 18 ក្នុងទិសទាំងពីរ។
- **រូបភាពតូចថ្មី។** រូបភាពតូចសម្រាប់មេរៀន 16 និង 17 ព្រមទាំងរូបភាពសង្គមរបស់ឃ្លាំងដែលបានធ្វើបច្ចុប្បន្នភាព [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (ឥឡូវនេះផ្សព្វផ្សាយមេរៀនថ្មីទាំងពីរ និង URL `aka.ms/ai-agents-beginners`)។
- **ភាពអាស្រ័យ** ([requirements.txt](../../requirements.txt)): បានបន្ថែម `foundry-local-sdk` និង `chromadb` សម្រាប់មេរៀន 17។

### បានផ្លាស់ប្តូរ

- តារាងមេរៀននៅក្នុង **[README.md](./README.md) ចម្បង**៖ មេរៀន 16 និង 17 ឥឡូវនេះមានតំណទៅកាន់មាតិការបស់ពួកវា (ពីមុនបង្ហាញថា "Coming Soon"); រូបភាពរបស់ឃ្លាំងត្រូវបានធ្វើបច្ចុប្បន្នភាពទៅ `repo-thumbnailv3.png`។
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**៖ បានបន្ថែមមេរៀន 16 និង 17 ទៅក្នុងមគ្គុទ្ទេសក៍តាមមេរៀន និងផ្លូវសិក្សា ព្រមទាំងផ្នែក "ការផ្ទៀងផ្ទាត់ភ្នាក់ងារដែលបានដាក់ឱ្យប្រើដោយប្រើការធ្វើតេស្ត Smoke"។
- **[AGENTS.md](./AGENTS.md)**៖ បានធ្វើបច្ចុប្បន្នភាពចំនួន/ការពិពណ៌នាមេរៀន (00–18) បន្ថែមផ្នែកផ្ទៀងផ្ទាត់ការធ្វើតេស្ត smoke និងបន្ថែមឧទាហរណ៍ដាក់ឈ្មោះសម្រាប់គំរូក្នុងមេរៀន 16/17។
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**៖ "មេរៀនមុន" ឥឡូវនេះចង្អុលទៅមេរៀន 17 (ពីមុនទៅមេរៀន 15) ដើម្បីបិទការភ្ជាប់លំដាប់មេរៀន។
- **ការធ្វើឱ្យស្តង់ដារនៃការយោងម៉ូដែលទៅលើម៉ូដែលដែលមិនត្រូវបានដាក់ឱ្យឈប់ប្រើ។** បានជំនួសការយោង `gpt-4o` / `gpt-4o-mini` ទាំងអស់នៅទូទាំងវគ្គសិក្សា (ឯកសារ, `.env.example`, សៀវភៅកត់ត្រា និងគំរូ Python/.NET) ដោយ `gpt-4.1-mini` — `gpt-4o` (គ្រប់កំណែទាំងអស់) នឹងត្រូវដាក់ឱ្យឈប់ប្រើនៅឆ្នាំ 2026។ ឧទាហរណ៍ការបញ្ជូនទៅម៉ូដែលក្នុងមេរៀនទី 16 នៅតែរក្សាភាពផ្ទុយគ្នារវាងម៉ូដែលតូច/ធំ ដោយប្រើ `gpt-4.1-mini` (តូច) និង `gpt-4.1` (ធំ)។ ឥឡូវនេះ សៀវភៅកត់ត្រា Python ជ្រើសរើសម៉ូដែលពីអថេរបរិស្ថាន (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) ជំនួសឱ្យការសរសេរឈ្មោះម៉ូដែលជាប់ក្នុងកូដ។

### កំណត់ចំណាំ និងដែនកំណត់ដែលបានដឹង

- **ការផ្តល់សិទ្ធិសម្រាប់ការធ្វើតេស្ត Smoke។** កំណត់រចនាសម្ព័ន្ធសម្ងាត់ Azure OIDC (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) ហើយផ្តល់តួនាទី **Foundry Agent Consumer** ដល់អត្តសញ្ញាណបន្ទុកការងារនៅលើភ្នាក់ងារគោលដៅនីមួយៗ ឬនៅកម្រិតគម្រោង នៅពេលធ្វើតេស្តភ្នាក់ងារច្រើន។ អត្តសញ្ញាណលំហូរការងារមិនចាំបាច់មានតួនាទី **Foundry User** របស់អ្នកអភិវឌ្ឍន៍ទេ។ មើល [tests/README.md](./tests/README.md)។
- **មេរៀនទី 17 ដំណើរការតែក្នុងមូលដ្ឋានប៉ុណ្ណោះ។** វាមិនមានចំណុចបញ្ចប់ Foundry Responses ទេ ដូច្នេះសកម្មភាពធ្វើតេស្ត Smoke មិនអាចប្រើបានឡើយ។ សូមផ្ទៀងផ្ទាត់វាដោយដំណើរការសៀវភៅកត់ត្រានៅលើស្ថានីយការងាររបស់អ្នក។

## [បានចេញផ្សាយ] — 2026-07-06

ការចេញផ្សាយនេះធ្វើចំណាកស្រុកវគ្គសិក្សាទៅកាន់ **Azure OpenAI Responses API** ធ្វើឱ្យឈ្មោះផលិតផលមានស្តង់ដារលើ **Microsoft Foundry** និង **Microsoft Agent Framework (MAF)** បញ្ឈប់ការប្រើ GitHub Models ធ្វើបច្ចុប្បន្នភាពកំណែ SDK និងបន្ថែមខ្លឹមសារថ្មីអំពីម៉ូដែលក្នុងមូលដ្ឋាន និងការបង្ហោះក្របខណ្ឌផ្សេងទៀតនៅលើ Foundry។

### បានបន្ថែម

- **ជំនាញសម្រាប់ការធ្វើចំណាកស្រុក** — បានដំឡើង Agent Skill [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) (ពី [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) នៅក្រោម `.agents/skills/` រួមទាំងឯកសារយោង និងស្គ្រីបស្កេនរបស់វា។
- **Foundry Local (ដំណើរការម៉ូដែលលើឧបករណ៍)** — បានបន្ថែមផ្នែកថ្មី "អ្នកផ្តល់សេវាជំនួស៖ Foundry Local" នៅក្នុង [00-course-setup/README.md](./00-course-setup/README.md) ដែលគ្របដណ្តប់លើការដំឡើង (`winget` / `brew`), `foundry model run`, `foundry-local-sdk` និងការភ្ជាប់ `FoundryLocalManager` ទៅ Microsoft Agent Framework តាមរយៈ `OpenAIChatClient`។
- **ការបង្ហោះភ្នាក់ងារ LangChain / LangGraph នៅលើ Microsoft Foundry** — បានបន្ថែមផ្នែកថ្មីនៅក្នុង [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) ព្រមទាំងគំរូដែលអាចដំណើរការបាន [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) ដោយប្រើ `langchain-azure-ai[hosting]` និង `ResponsesHostServer` (ពិធីការ `/responses`) ផ្អែកលើ [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents)។
- **Microsoft Project Opal** — បានបន្ថែមផ្នែកថ្មី "ឧទាហរណ៍ក្នុងពិភពជាក់ស្តែង៖ Microsoft Project Opal" នៅក្នុង [15-browser-use/README.md](./15-browser-use/README.md) ដែលបង្ហាញ Opal ជាភ្នាក់ងារប្រើប្រាស់កុំព្យូទ័រសម្រាប់សហគ្រាស និងផ្គូផ្គងវាទៅនឹងគោលគំនិតក្នុងវគ្គសិក្សា (មនុស្សនៅក្នុងដំណើរការ, ភាពជឿទុកចិត្ត/សុវត្ថិភាព, ការធ្វើផែនការ, Skills)។
- **គំរូ Python ទីពីរសម្រាប់មេរៀនទី 02** — បានបន្ថែម [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (មើល "បានផ្លាស់ប្តូរ" — បានធ្វើចំណាកស្រុកពីសៀវភៅកត់ត្រា Semantic Kernel ពីមុន) និងបានភ្ជាប់វានៅក្នុង README របស់មេរៀន។
- បានបន្ថែមផ្នែក **ម៉ូដែល និងអ្នកផ្តល់សេវា** ទៅក្នុង [STUDY_GUIDE.md](./STUDY_GUIDE.md)។

### បានផ្លាស់ប្តូរ

- **Chat Completions → Responses API (Python)។** គំរូដែលហៅម៉ូដែលដោយផ្ទាល់ត្រូវបានធ្វើចំណាកស្រុកពី Chat Completions ទៅ Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`) ដោយប្រើម៉ាស៊ីនភ្ញៀវ `OpenAI` ទល់នឹងចំណុចបញ្ចប់ Azure OpenAI `/openai/v1/` ដែលមានស្ថិរភាព (គ្មាន `api_version`)។ គំរូដែលរងផលប៉ះពាល់រួមមាន៖
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — ការណែនាំពេញលេញអំពីការហៅមុខងារ (ស្គីម៉ាឧបករណ៍ត្រូវបានបម្លែងឱ្យសាមញ្ញទៅជាទម្រង់ Responses ហើយលទ្ធផលឧបករណ៍ត្រូវបានបញ្ជូនត្រឡប់ជា `function_call_output`, `max_output_tokens` ។ល។)។
- **GitHub Models → Azure OpenAI។** GitHub Models ត្រូវបានដាក់ឱ្យឈប់ប្រើ (នឹងឈប់ប្រើនៅ **ខែកក្កដា ឆ្នាំ 2026**) ហើយមិនគាំទ្រ Responses API ទេ។ ផ្លូវកូដ GitHub Models ទាំងអស់ត្រូវបានបម្លែងទៅជា Azure OpenAI / Microsoft Foundry នៅទូទាំងគំរូ Python និង .NET៖
  - Python៖ សៀវភៅកត់ត្រាលំហូរការងារមេរៀនទី 08 (`01`–`03`), មេរៀនទី 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`)។
  - .NET៖ `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + ឯកសារ `.md` ដែលភ្ជាប់មកជាមួយ និងសៀវភៅកត់ត្រាលំហូរការងារ dotNET មេរៀនទី 08/`.md` (`01`–`03`) ឥឡូវនេះប្រើ `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` ជាមួយ `AzureCliCredential`។
- **Semantic Kernel → Microsoft Agent Framework។** `02-semantic-kernel.ipynb` ពីមុនត្រូវបានសរសេរឡើងវិញឱ្យប្រើ Microsoft Agent Framework ជាមួយ Azure OpenAI (Responses API) ហើយប្តូរឈ្មោះទៅជា `02-python-agent-framework-azure-openai.ipynb`។
- **បានធ្វើឱ្យមានស្តង់ដារលើ `FoundryChatClient` + `as_agent`។** README និងកូដសៀវភៅកត់ត្រាដែលយោងទៅ `AzureAIProjectAgentProvider` ត្រូវបានធ្វើឱ្យមានស្តង់ដារតាមលំនាំគោលដែលប្រើក្នុងមេរៀនទី 01 និងគំរូផ្ទាល់របស់ក្របខណ្ឌ៖ `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` ជាមួយ `provider.as_agent(...)`។ បានធ្វើបច្ចុប្បន្នភាពនៅទូទាំង README និងសៀវភៅកត់ត្រាមេរៀនទី 02–14 (ឧ. អង្គចងចាំមេរៀនទី 13, សៀវភៅកត់ត្រាមេរៀនទី 14 ទាំងអស់, `11-agentic-protocols/code_samples/github-mcp/app.py`)។
- **ឈ្មោះផលិតផល។** បានប្តូរឈ្មោះទូទាំងខ្លឹមសារភាសាអង់គ្លេស៖
  - "Azure AI Foundry" / "Azure AI Studio" → **Microsoft Foundry**
  - "Azure AI Agent Service" → **Microsoft Foundry Agent Service**
  - (មិនបានប្តូរ៖ "Azure OpenAI", "Azure AI Search", "Azure AI Inference" និងឈ្មោះអថេរបរិស្ថាន។)
- **ភាពអាស្រ័យ** ([requirements.txt](../../requirements.txt))៖
  - បានកំណត់កំណែ `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`។
  - បានកំណត់កំណែ `openai>=1.108.1` (កំណែអប្បបរមាសម្រាប់ Responses API)។
  - បានលុប `azure-ai-inference` (ធ្លាប់ប្រើតែដោយគំរូ GitHub Models ដែលបានធ្វើចំណាកស្រុក)។
- **ការកំណត់រចនាសម្ព័ន្ធបរិស្ថាន** ([.env.example](../../.env.example))៖ បានលុបអថេរ GitHub Models (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`) និងបានបន្ថែម `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT` និង `AZURE_OPENAI_API_KEY` ជាជម្រើស; បានធ្វើបច្ចុប្បន្នភាពការដាក់ឈ្មោះឱ្យត្រូវនឹង Microsoft Foundry។
- **ឯកសារ** — បានធ្វើបច្ចុប្បន្នភាព [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md) និង [STUDY_GUIDE.md](./STUDY_GUIDE.md) សម្រាប់ចំណុចខាងលើ (អថេរបរិស្ថានសម្រាប់ការរៀបចំ, កូដខ្លីសម្រាប់ការផ្ទៀងផ្ទាត់, ការណែនាំអំពីអ្នកផ្តល់សេវា, ឈ្មោះ)។

### បានលុបចេញ

- ជំហានចាប់ផ្តើមប្រើ GitHub Models និងអថេរបរិស្ថានពីឯកសាររៀបចំ (ត្រូវបានជំនួសដោយ Azure OpenAI / Microsoft Foundry)។

### សុវត្ថិភាព / ឯកជនភាព (ការសម្អាតមុនចែករំលែកជាសាធារណៈ)

- បានសម្អាតលទ្ធផលប្រតិបត្តិពីសៀវភៅកត់ត្រា Jupyter ដែលបង្ហាញ **លេខសម្គាល់ការជាវ Azure** ពិតប្រាកដ ឈ្មោះក្រុមធនធាន / ធនធាន និងលេខសម្គាល់ការតភ្ជាប់ Bing ព្រមទាំង **ផ្លូវឯកសារក្នុងមូលដ្ឋាន និងឈ្មោះអ្នកប្រើ** របស់អ្នកអភិវឌ្ឍន៍ នៅក្នុង៖
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- បានផ្ទៀងផ្ទាត់ថា គ្មានសោ API, ថូខឹន, លេខសម្គាល់ការជាវ ឬផ្លូវផ្ទាល់ខ្លួននៅសេសសល់ក្នុងខ្លឹមសារភាសាអង់គ្លេសដែលបានតាមដានទេ (ឯកសារយោង `GITHUB_TOKEN` ដែលនៅសល់គឺជាថូខឹន GitHub Actions ក្នុងលំហូរការងារ និង PAT របស់ម៉ាស៊ីនមេ GitHub MCP ក្នុងការរៀបចំមេរៀនទី 11 — ទាំងពីរសុទ្ធតែស្របច្បាប់ និងមិនពាក់ព័ន្ធនឹង GitHub Models ទេ)។

### កំណត់ចំណាំ និងដែនកំណត់ដែលបានដឹង

- **មិនបានប្រតិបត្តិ/ចងក្រងទេ។** ទាំងនេះជាគំរូសម្រាប់ការអប់រំ ដែលបានធ្វើបច្ចុប្បន្នភាពដើម្បីឱ្យ API/ការដាក់ឈ្មោះត្រឹមត្រូវ។ ពួកវាមិនត្រូវបានដំណើរការជាមួយធនធាន Azure ផ្ទាល់ទេ ហើយគំរូ .NET ក៏មិនត្រូវបានចងក្រងក្នុងបរិស្ថាននេះដែរ។ សូមផ្ទៀងផ្ទាត់ជាមួយការដាក់ពង្រាយ Microsoft Foundry / Azure OpenAI ផ្ទាល់ខ្លួនរបស់អ្នក។
- **ការដាក់ពង្រាយម៉ូដែលត្រូវតែគាំទ្រ Responses API។** ប្រើការដាក់ពង្រាយដូចជា `gpt-4.1-mini`, `gpt-4.1` ឬម៉ូដែល `gpt-5.x`។ ម៉ូដែលចាស់ៗគាំទ្រមុខងារស្នូលរបស់ Responses ប៉ុន្តែមិនគាំទ្រមុខងារទាំងអស់ទេ។
- **កំណែ Agent Framework។** គំរូទាំងនេះត្រូវបានកំណត់គោលដៅសម្រាប់ MAF ជំនាន់ចុងក្រោយ (`>=1.10.0`)។ ការហៅបង្កើតភ្នាក់ងារតាមគោលគឺ `client.as_agent(...)`។ API ត្រូវបានផ្ទៀងផ្ទាត់តាមឯកសារដែលបានផ្សព្វផ្សាយរបស់ក្របខណ្ឌ និងកំណែដែលបានដំឡើង។ ប្រសិនបើអ្នកកំណត់កំណែផ្សេង សូមបញ្ជាក់ថាមានវិធីសាស្ត្រនោះឬអត់ (`as_agent` ឬ `create_agent`)។
- **សៀវភៅកត់ត្រាលំហូរការងារទី 04 នៃមេរៀនទី 08** រក្សា `AzureAIAgentClient` ដោយចេតនា (ពី `agent-framework-azure-ai`) ព្រោះវាប្រើឧបករណ៍បង្ហោះរបស់ Microsoft Foundry Agent Service (Bing grounding, code interpreter) ហើយវាប្រើ Responses រួចហើយ។
- **ការដាក់ពង្រាយលំនាំដើមរបស់ .NET។** គំរូលំហូរការងារ dotNET ចំនួនពីររបស់មេរៀនទី 08 ពីមុនបានសរសេរម៉ូដែលជាក់លាក់មួយជាប់ក្នុងកូដ។ ឥឡូវនេះ វាកំណត់លំនាំដើមជា `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`)។ ប្រសិនបើគំរូពឹងផ្អែកលើធាតុបញ្ចូលពហុទម្រង់/ចក្ខុវិស័យ សូមកំណត់ `AZURE_OPENAI_DEPLOYMENT` ទៅជាម៉ូដែលសមស្រប។
- **Foundry Local** ផ្តល់ចំណុចបញ្ចប់ **Chat Completions** ដែលត្រូវគ្នាជាមួយ OpenAI ហើយមានគោលបំណងសម្រាប់ការអភិវឌ្ឍក្នុងមូលដ្ឋាន។ សូមប្រើ Azure OpenAI / Microsoft Foundry ដើម្បីទទួលបានសំណុំមុខងារ Responses API ពេញលេញ។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->