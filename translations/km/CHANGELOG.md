# កំណត់ហេតុនៃការផ្លាស់ប្តូរ

ការផ្លាស់ប្តូរសំខាន់ៗទាំងអស់ចំពោះ **AI Agents for Beginners** ត្រូវបានកត់ត្រានៅក្នុងឯកសារនេះ។

## [Released] — 2026-12-07

### បានបន្ថែម

- **ការណែនាំអំពីការចូល Azure ដោយប្រើគណនីផ្ទាល់ខ្លួន** នៅក្នុង [Course Setup](./00-course-setup/README.md)រួមមានការជ្រើសរើស tenant ការកំណត់ tenant ជាជម្រើស ការចូលប្រើគម្រោង Foundry ការផ្ទៀងផ្ទាត់ការរៀបចំ និងការដោះស្រាយបញ្ហាការផ្ទៀងផ្ទាត់។
- **ឧទាហរណ៍ដែលអាចដំណើរការបានសម្រាប់ prompt-agent របស់ Foundry និង Copilot harness** នៅក្នុងមេរៀនទី 02 រួមជាមួយការណែនាំប្រៀបធៀបប្រភេទ agent របស់ Microsoft ដូចជា prompt, hosted និងប្រភេទផ្សេងទៀត។
- **ភាពអាស្រ័យ A2A ពីចម្ងាយជាជម្រើស** នៅក្នុង [មេរៀនទី 11](./11-agentic-protocols/README.md)ដែលដាក់ដាច់ដោយឡែកពីការដំឡើងលំនាំដើមរបស់វគ្គសិក្សា ព្រោះសៀវភៅកត់ត្រាលំហូរការងាររបស់វាបង្ហាញពីការសហការក្នុងដំណើរការតែមួយ។
- **បានកែឧទាហរណ៍ដំណើរកម្សាន្តស្របគ្នានៅមេរៀនទី 08** ដើម្បីឱ្យកម្មវិធីរៀបចំផែនការដំណើរការដោយឯករាជ្យ ចម្លើយដែលបានផ្សាយតាមលំហូរនីមួយៗមានស្លាក ID របស់ executor ហើយការណែនាំត្រូវនឹងក្រាហ្វ fan-out ក្នុងសៀវភៅកត់ត្រា និងពន្យល់ថាតើពេលណាគួរប្រើភាពអាស្រ័យតាមលំដាប់។

### បានផ្លាស់ប្តូរ

- **បានធ្វើបច្ចុប្បន្នភាពទិដ្ឋភាពទូទៅនៃវគ្គសិក្សា និងការណែនាំអំពីការរៀន** នៅក្នុង README ចម្បង និង [Study Guide](./STUDY_GUIDE.md)ដោយបញ្ជាក់ច្បាស់អំពីផ្លូវ Foundry, Azure OpenAI ផ្ទាល់ និងអ្នកផ្តល់សេវាក្នុងមូលដ្ឋាន ព្រមទាំងភ្ជាប់ទៅតម្រូវការជាមុននៃមេរៀន។
- **បានធ្វើឱ្យការផ្ទៀងផ្ទាត់មានស្តង់ដារសម្រាប់សៀវភៅកត់ត្រា Python Agent Framework ដែលប្រើ Foundry** ដោយប្រើព័ត៌មានសម្គាល់ Azure CLI ជាមួយការកំណត់ tenant ជាជម្រើស និងការត្រួតពិនិត្យជាមុនដែលផ្តល់សារណែនាំអាចអនុវត្តបាន។ មិនមានការកំណត់ Azure ឬព័ត៌មានសម្ងាត់ពិតប្រាកដបញ្ចូលទេ។
- **បានធ្វើបច្ចុប្បន្នភាពការកំណត់ជំនាន់ dependency លំនាំដើមរបស់ SDK** និងបានចងក្រងឯកសារអំពី A2A adapter និង SDK ជាជម្រើសដាច់ដោយឡែកនៅក្នុង `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **បានផ្លាស់ប្តូរ MCP server នៃមេរៀនទី 11 ទៅ MCP SDK 2.x `MCPServer` API**, បានធ្វើបច្ចុប្បន្នភាព client ផ្ទាល់របស់វាសម្រាប់ `streamable_http_client`ហើយបានញែកសំណុំ dependency MCP 1.x របស់ Chainlit demo ដាច់ដោយឡែក។ ឧទាហរណ៍ protocol បង្ហាញពីការជូនដំណឹងអំពីវឌ្ឍនភាព និងការស្នើព័ត៌មាន ដោយមិនប្រើការជូនដំណឹង sampling ឬ logging ដែលចាប់ផ្តើមដោយ server និងត្រូវបានលែងប្រើ។
- **បានកែការណែនាំអំពីសិទ្ធិអនុញ្ញាតសម្រាប់ smoke test** ដើម្បីប្រើ Foundry Agent Consumer សម្រាប់ workload identity ជំនួសឱ្យតួនាទី Foundry User របស់អ្នកអភិវឌ្ឍន៍។

### ការផ្ទៀងផ្ទាត់ និងដែនកំណត់

- សំណុំ dependency បច្ចុប្បន្នរបស់ root និង Chainlit ដែលញែកដាច់ពីគ្នា ត្រូវបានដោះស្រាយដោយជោគជ័យដោយប្រើ `pip install --dry-run`; លិបិក្រមកញ្ចប់ដែលបានបោះផ្សាយបានបញ្ជាក់ថា ជំនាន់ Agent Framework, Azure និង MCP ដែលបានកំណត់គឺជាជំនាន់បច្ចុប្បន្ន។
- ការធ្វើតេស្ត MCP event-store ចំនួនប្រាំមួយបានជោគជ័យ។ ការដំណើរការរួមបញ្ចូលជាមួយ loopback លើ MCP SDK 2.3.0 បានរាយបញ្ជី tools ទទួលយកការស្នើព័ត៌មាន ដំណើរការ server tools ទាំងបី និងទទួលបានការហៅត្រឡប់អំពីវឌ្ឍនភាព។ ក្រាហ្វដំណើរកម្សាន្តស្របគ្នាក៏បានជោគជ័យលើ Agent Framework Core 1.26.0 ដោយប្រើ agent សាកល្បងក្នុងមូលដ្ឋានផងដែរ។
- ការផ្ទៀងផ្ទាត់ផ្ទាល់មុននេះបានគ្របដណ្តប់សៀវភៅកត់ត្រា Python Agent Framework ស្នូលចំនួនដប់ និងឧទាហរណ៍ prompt-agent និង harness នៃមេរៀនទី 02 ដោយមានការធ្វើតេស្តការផ្ទៀងផ្ទាត់ផ្តោតជាក់លាក់ចំនួនប្រាំជោគជ័យ។ ការផ្ទៀងផ្ទាត់នេះធ្វើឡើងមុនការធ្វើបច្ចុប្បន្នភាព dependency បច្ចុប្បន្ន ហើយមិនបញ្ជាក់ថាសៀវភៅកត់ត្រាទាំងអស់ដំណើរការជោគជ័យលើការកំណត់ជំនាន់បច្ចុប្បន្នទេ។
- គូកញ្ចប់ A2A ជាជម្រើសបានឆ្លងកាត់ការត្រួតពិនិត្យ dependency និងការបង្កើត client ក្នុងមូលដ្ឋាន។ មិនបានធ្វើតេស្តអន្តរប្រតិបត្តិការរបស់ A2A ពីចម្ងាយទេ។
- មិនបានធ្វើតេស្តផ្ទាល់លើការចូលដោយប្រើគណនីផ្ទាល់ខ្លួន ការដំណើរការ Foundry ដែលបានបង្ហោះ ការដំណើរការសៀវភៅកត់ត្រាដែលប្រើ Azure លំហូរការងារភ្ជាប់ Bing របស់មេរៀនទី 08 និងការដាក់ឱ្យប្រើ hosted-agent ទេ។ លំហូរការងាររបស់មេរៀនទី 08 ត្រូវបានសាកល្បងដោយប្រើ agent សាកល្បងក្នុងមូលដ្ឋាន។
- មិនបានបន្ថែមការកំណត់គម្រោង ឬព័ត៌មានសម្ងាត់ពិតប្រាកដទេ ហើយក៏មិនបានកែប្រែឯកសារបកប្រែដែរ។

## [Released] — 2026-12-02

### បានបន្ថែម

- **ទិដ្ឋភាពទូទៅអំពីប្រភេទ agent របស់ Microsoft** នៅក្នុង [មេរៀនទី 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance)៖ តារាងប្រៀបធៀបសម្រាប់ declarative agents របស់ Microsoft 365 Copilot/custom engine agents និង prompt agents, voice-based prompt agents និង hosted agents របស់ Microsoft Foundry; Microsoft Copilot harness (មើលជាមុន) ការណែនាំអំពី runtime; មគ្គុទ្ទេសក៍ជ្រើសរើស និងសំណួរត្រួតពិនិត្យចំណេះដឹងចំនួនបី។
- **តំណភ្ជាប់ឆ្លងគ្នា** ពី [មេរៀនទី 01](./01-intro-to-ai-agents/README.md), [មេរៀនទី 14](./14-microsoft-agent-framework/README.md)និង [មេរៀនទី 16](./16-deploying-scalable-agents/README.md)បូកនឹងតំណភ្ជាប់ទៅកាន់ context engineering និង memory នៅក្នុងមេរៀនទី 12 និង 13។

### បានផ្លាស់ប្តូរ

- **ការណែនាំអំពីសេវាកម្មក្នុងមេរៀនទី 02** ឥឡូវប្រើ Microsoft Foundry Agent Service (ពីមុនហៅថា Azure AI Agent Service)លុបចោលការអះអាងទូទៅថាសេវានេះស្ថិតក្នុងការមើលជាមុនជាសាធារណៈ និងបែងចែក stack V2 របស់វគ្គសិក្សាពីឧទាហរណ៍ SDK thread/run ចាស់ ហើយភ្ជាប់ទៅឯកសារបច្ចុប្បន្ន។
- **ការណែនាំអំពី hosting ក្នុងមេរៀនទី 16** ឥឡូវបែងចែកច្បាស់រវាងការគ្រប់គ្រង orchestration ដោយខ្លួនឯងក្នុង hosted agent និង orchestration ដែលគ្រប់គ្រងដោយ Foundry ក្នុង prompt agent។ Microsoft Copilot harness ដែលកំពុងមើលជាមុនមិនត្រូវបានណែនាំសម្រាប់ workload ផលិតកម្មទេ។
- **ការកែតម្រូវតាមប្រភពបច្ចុប្បន្ន** រួមមានការណែនាំឱ្យប្រើ Work IQ Dev Tools ជាផ្លូវ pro-code សម្រាប់សេណារីយ៉ូ declarative-agent របស់ Microsoft 365 ដែលបានគាំទ្រ និងជម្រើសរបស់ Copilot Studio ក្នុងការបង្កើត agent ដែលប្រើ harness ពី agent standard-harness។

### កំណត់ចំណាំ និងដែនកំណត់ដែលគេដឹង

- លំហូរការងារ declarative របស់ Foundry (មើលជាមុន) ត្រូវបានបញ្ឈប់នៅថ្ងៃទី **1 ខែធ្នូ ឆ្នាំ 2026**; ទិដ្ឋភាពទូទៅណែនាំឱ្យប្រើ orchestration ផ្អែកលើកូដរបស់ Microsoft Agent Framework និងការណែនាំអំពីការផ្ទេរ។
- ប្រភពត្រូវបានពិនិត្យនៅថ្ងៃទី **2 ខែធ្នូ ឆ្នាំ 2026**. គំរូកូដ សៀវភៅកត់ត្រា dependency និង CI មិនបានផ្លាស់ប្តូរទេ។ ការបកប្រែ និងរូបភាពដែលបានបកប្រែ ទុកឱ្យ Co-op Translator ធ្វើបន្ទាប់ពី merge។

## [Released] — 2026-07-14

ការចេញផ្សាយនេះផ្លាស់ប្តូរវគ្គសិក្សាឱ្យឈប់ប្រើម៉ូដែលពីរដែលទើបត្រូវបានប្រកាសថានឹងលែងប្រើ ផ្លាស់ប្តូរសៀវភៅកត់ត្រាមេរៀនដែលនៅសល់ទៅ Microsoft Agent Framework API ដែលមានស្ថិរភាព និងផ្ទៀងផ្ទាត់សៀវភៅកត់ត្រា Python ធៀបនឹងការដាក់ឱ្យប្រើ Microsoft Foundry ផ្ទាល់។

### បានផ្លាស់ប្តូរ

- **បានបញ្ឈប់ការប្រើម៉ូដែលដែលនឹងលែងប្រើ (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** ទាំង `gpt-4.1` និង `gpt-4.1-mini` ឥឡូវត្រូវបានប្រកាសថានឹងលែងប្រើ (កាលបរិច្ឆេទបញ្ឈប់ដែលបានផ្សព្វផ្សាយ **14 ខែតុលា ឆ្នាំ 2026**)។ បានជំនួសរាល់ការយោងក្នុងវគ្គសិក្សា (ឯកសារ `.env.example`សៀវភៅកត់ត្រា Python/សៀវភៅកត់ត្រា និងឧទាហរណ៍ .NET) ដោយម៉ូដែលដែលមិនត្រូវបានប្រកាសថានឹងលែងប្រើ `gpt-5-mini`។ ឧទាហរណ៍ model-routing របស់មេរៀនទី 16 នៅតែរក្សាការប្រៀបធៀបខ្លីរវាង/និងធំ ដោយប្រើ `gpt-5-nano` (តូច) និង `gpt-5-mini` (ធំ)។ ឯកសារភាគីទីបីដែលបានដាក់បញ្ចូលក្នុង repo ([15-browser-use/llms.txt](../../15-browser-use/llms.txt))អត្ថបទប្រវត្តិរបស់ GitHub Models និង `azure-openai-to-responses` កំណត់ចំណាំសមត្ថភាពរបស់ skill ត្រូវបានទុកដដែលដោយចេតនា។
- **បានផ្លាស់ប្តូរសៀវភៅកត់ត្រា handoff របស់មេរៀនទី 14 ទៅ API ដែលមានស្ថិរភាព.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) ឥឡូវប្រើ `agent_framework.orchestrations.HandoffBuilder` ជាមួយការផ្សាយតាមលំហូរផ្អែកលើ `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`ហើយ `FoundryChatClient` (ជំនួសសញ្ញា `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` ដែលត្រូវបានដកចេញមុនជំនាន់ 1.0).
- **បានផ្លាស់ប្តូរសៀវភៅកត់ត្រា human-in-the-loop របស់មេរៀនទី 14 ទៅ API ដែលមានស្ថិរភាព.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) ឥឡូវផ្អាកតាមរយៈ `ctx.request_info(...)` + `@response_handler` (ជំនួស `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`)ដែលត្រូវបានដកចេញ ហើយបង្កើតដោយប្រើ `WorkflowBuilder(start_executor=..., output_executors=[...])`បញ្ជូនលទ្ធផលដែលមានរចនាសម្ព័ន្ធតាមរយៈ `default_options={"response_format": ...}`ហើយប្រើចម្លើយដែលសរសេរទុកជាស្គ្រីប ដើម្បីឱ្យសៀវភៅកត់ត្រាដំណើរការដោយមិនចាំបាច់មានអ្នកតាមដាន (ដោយមិនមានការរារាំង `input()`).
- **ការកំណត់រចនាសម្ព័ន្ធបរិស្ថាន** ([.env.example](../../.env.example))៖ បានប្តូរឈ្មោះការដាក់ពង្រាយម៉ូដែលទៅជា `gpt-5-mini`; បានបន្ថែម `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (ការបញ្ជូនតាមផ្លូវរបស់មេរៀនទី 16) និងអ្វីដែលពីមុនខ្វះ `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (ការប្រើ browser របស់មេរៀនទី 15).
- **Dependency** ([requirements.txt](../../requirements.txt))៖ បានកំណត់ជំនាន់ `agent-framework`, `agent-framework-foundry`និង `agent-framework-openai` ទៅជា `~=1.10.0` ដើម្បីទទួលបានសំណុំដែលស៊ីសង្វាក់គ្នា និងបានផ្ទៀងផ្ទាត់ (1.11.0 បញ្ចេញការផ្លាស់ប្តូរបំបែកភាពឆបគ្នាពិសោធន៍លើផ្នែកដែលមេរៀនទាំងនេះប្រើ).

### កំណត់ចំណាំ និងដែនកំណត់ដែលគេដឹង

- **បានផ្ទៀងផ្ទាត់ជាមួយ Microsoft Foundry ផ្ទាល់.** សៀវភៅកត់ត្រា Python ត្រូវបានដំណើរការដោយគ្មាន UI ដោយប្រើ `nbconvert` លើគម្រោង Microsoft Foundry ដោយប្រើ `gpt-5-mini` (និង `gpt-5-nano` សម្រាប់ការបញ្ជូនតាមផ្លូវក្នុងមេរៀនទី 16)។ ដាក់ពង្រាយម៉ូដែលដែលមិនត្រូវបានប្រកាសថានឹងលែងប្រើ និងសមមូលក្នុងគម្រោងផ្ទាល់ខ្លួនរបស់អ្នក។ សៀវភៅកត់ត្រាអានឈ្មោះ deployment ពី `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **នៅតែត្រូវការធនធានបន្ថែមសម្រាប់មេរៀនមួយចំនួន.** មេរៀនទី 05 ត្រូវការ Azure AI Search; លំហូរការងារ Bing-grounding របស់មេរៀនទី 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) ត្រូវការ Bing connection និង hosted tools របស់ Microsoft Foundry Agent Service; មេរៀនទី 13 (Cognee) និងមេរៀនទី 17 (Foundry Local) ត្រូវការ runtime ផ្ទាល់ខ្លួន។

## [Released] — 2026-07-13

ការចេញផ្សាយនេះបន្ថែមមេរៀនថ្មីពីរ ដែលបំពេញដំណើរនៃការដាក់ឱ្យប្រើ — ពង្រីក agent ដល់ Microsoft Foundry និងបង្រួមមកត្រឹមកុំព្យូទ័រការងារមួយ — រួមជាមួយ pipeline smoke-test ការរុករកវគ្គសិក្សាដែលបានធ្វើបច្ចុប្បន្នភាព ជំនាញថ្មីសម្រាប់អ្នករៀន និងអត្តសញ្ញាណម៉ាកដែលបានកែប្រែ។

### បានបន្ថែម

- **មេរៀនទី 16 — ដាក់ឱ្យប្រើ Agent ដែលអាចពង្រីកទំហំបានដោយប្រើ Microsoft Foundry.** មេរៀនថ្មី [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) និងសៀវភៅកត់ត្រាដែលអាចដំណើរការបាន [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) សម្រាប់បង្កើត agent ជំនួយអតិថិជនសម្រាប់ផលិតកម្ម (tools, RAG, memory, model routing, response caching, ការអនុម័តដោយមនុស្ស, ច្រកវាយតម្លៃ និងការតាមដាន OpenTelemetry)ជាមួយដ្យាក្រាម Mermaid សម្រាប់ការអភិវឌ្ឍ/ការដាក់ឱ្យប្រើ/និង runtime ព្រមទាំងការត្រួតពិនិត្យចំណេះដឹង កិច្ចការដែលត្រូវធ្វើ និងការប្រកួតប្រជែង។
- **មេរៀនទី 17 — បង្កើត AI Agent ក្នុងមូលដ្ឋានដោយប្រើ Foundry Local និង Qwen.** មេរៀនថ្មី [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) និងសៀវភៅកត់ត្រា [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) សម្រាប់បង្កើតជំនួយការវិស្វកម្មដែលដំណើរការទាំងស្រុងលើឧបករណ៍ផ្ទាល់ (ការហៅមុខងាររបស់ Qwen តាមរយៈ Foundry Local, tools ឯកសារដែលមាន sandbox, RAG ក្នុងមូលដ្ឋានជាមួយ Chroma និង MCP ក្នុងមូលដ្ឋានជាជម្រើស)ជាមួយដ្យាក្រាមសម្រាប់តែការប្រើក្នុងមូលដ្ឋាន / local-RAG / និងការហៅ tool ព្រមទាំងការត្រួតពិនិត្យចំណេះដឹង កិច្ចការដែលត្រូវធ្វើ និងការប្រកួតប្រជែង។
- **Pipeline smoke-test.** ថ្មី [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) workflow [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) បូកនឹងកាតាឡុកតាមមេរៀននៅក្រោម [tests/](./tests/README.md) សម្រាប់ agent ដែលអាចដាក់ឱ្យប្រើបានក្នុងមេរៀនទី 01, 04, 05 និង 16 ព្រមទាំង README លិបិក្រមដែលផ្គូផ្គងកាតាឡុកនីមួយៗទៅនឹងមេរៀន និងឈ្មោះ hosted-agent របស់វា។ មេរៀនទី 16 បន្ថែមផ្នែក "ការផ្ទៀងផ្ទាត់ Agent ដែលបានដាក់ឱ្យប្រើដោយប្រើ Smoke Tests"; មេរៀនទី 01/04/និងទី 05 បន្ថែមតំណភ្ជាប់ smoke-test ជាជម្រើស។
- **ជំនាញសម្រាប់អ្នករៀន.** Agent Skills ថ្មីនៅក្រោម `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (ដែលរៀបចំការណែនាំក្នុងមេរៀនទី 16 និង 17 ជាកញ្ចប់)និង [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (អំពីរបៀបផ្ទៀងផ្ទាត់គំរូសៀវភៅកត់ត្រាធៀបនឹង Microsoft Foundry ផ្ទាល់ / ការដំឡើង Azure OpenAI).
- **កម្មវិធីដំណើរការផ្ទៀងផ្ទាត់សៀវភៅកត់ត្រា.** ថ្មី [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) ដែលដំណើរការសៀវភៅកត់ត្រា Python ទាំងអស់ដោយគ្មាន UI ដោយប្រើ `nbconvert` និងបង្ហាញតារាង PASS/និង FAIL (បូកនឹង `results.json`)។ វារកឃើញ repo root និង Python ដោយស្វ័យប្រវត្តិ ហើយមិនរាប់បញ្ចូលសៀវភៅកត់ត្រាដែលមិនមែនជារបស់វគ្គសិក្សា (`.venv`, `site-packages`, `translations`និងឯកសារទ្រព្យសម្បត្តិគំរូ skill) និង `.NET` សៀវភៅកត់ត្រាតាមលំនាំដើម ព្រមទាំងគាំទ្រ `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`និង `-Python`.
- **ការរុករកវគ្គសិក្សា.** បានបន្ថែមតំណភ្ជាប់មេរៀនមុន/និងមេរៀនបន្ទាប់សម្រាប់មេរៀនទី 11–15 (ដែលពីមុនខ្វះ) ដើម្បីឱ្យមេរៀនទាំងមូលភ្ជាប់គ្នាពី 00 → 18 ទាំងពីរទិស។
- **រូបភាពតូចថ្មី.** រូបភាពតូចសម្រាប់មេរៀនទី 16 និង 17 ព្រមទាំងរូបភាពសង្គមរបស់ repository ដែលបានធ្វើបច្ចុប្បន្នភាព [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (ឥឡូវផ្សព្វផ្សាយមេរៀនថ្មីទាំងពីរ និង `aka.ms/ai-agents-beginners` URL).
- **Dependency** ([requirements.txt](../../requirements.txt))៖ បានបន្ថែម `foundry-local-sdk` និង `chromadb` សម្រាប់មេរៀនទី 17។

### បានផ្លាស់ប្តូរ

- **ចម្បង [README.md](./README.md)** តារាងមេរៀន៖ ឥឡូវមេរៀនទី 16 និង 17 ភ្ជាប់ទៅកាន់ខ្លឹមសាររបស់វា (ពីមុនមានស្លាក "Coming Soon"); រូបភាព repository បានប្តូរទៅ `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: បានបន្ថែមមេរៀនទី 16 និង 17 ទៅក្នុងមគ្គុទ្ទេសក៍តាមមេរៀន និងផ្លូវសិក្សា ព្រមទាំងបន្ថែមផ្នែក "ការផ្ទៀងផ្ទាត់ Agent ដែលបានដាក់ឱ្យប្រើដោយប្រើ Smoke Tests"។
- **[AGENTS.md](./AGENTS.md)**: បានធ្វើបច្ចុប្បន្នភាពចំនួនមេរៀន/ការពិពណ៌នា (00–18)បានបន្ថែមផ្នែកផ្ទៀងផ្ទាត់ smoke-testing និងឧទាហរណ៍ដាក់ឈ្មោះគំរូមេរៀនទី 16/និងទី 17។
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: ""មេរៀនមុន" ឥឡូវភ្ជាប់ទៅមេរៀនទី 17 (ពីមុនគឺមេរៀនទី 15)ដើម្បីបិទបញ្ចប់ខ្សែតំណភ្ជាប់។
- **បានធ្វើឱ្យសេចក្តីយោងទៅម៉ូដែលមានស្តង់ដារលើម៉ូដែលដែលមិនត្រូវបានលែងប្រើ.** បានជំនួសសេចក្តីយោងទាំងអស់ `gpt-4o` / `gpt-4o-mini` នៅទូទាំងវគ្គសិក្សា (ឯកសារ, `.env.example`, Python/សៀវភៅកត់ត្រា និងគំរូ .NET) ដោយ `gpt-4.1-mini` — `gpt-4o` (គ្រប់កំណែទាំងអស់) នឹងត្រូវលែងប្រើនៅឆ្នាំ 2026។ ឧទាហរណ៍ការបញ្ជូនទៅម៉ូដែលក្នុងមេរៀនទី 16 នៅតែរក្សាភាពខុសគ្នារវាងម៉ូដែលតូច/និងម៉ូដែលធំ ដោយប្រើ `gpt-4.1-mini` (តូច) និង `gpt-4.1` (ធំ). ឥឡូវនេះ សៀវភៅកត់ត្រា Python ជ្រើសរើសម៉ូដែលពីអថេរបរិស្ថាន (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) ជំនួសឱ្យការកំណត់ឈ្មោះម៉ូដែលដោយផ្ទាល់។

### កំណត់ចំណាំ និងដែនកំណត់ដែលគេដឹង

- **សាកល្បងការអនុញ្ញាតជាបឋម.** កំណត់រចនាសម្ព័ន្ធសម្ងាត់ Azure OIDC (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) ហើយផ្ដល់អត្តសញ្ញាណបន្ទុកការងារនូវតួនាទី **Foundry Agent Consumer** លើភ្នាក់ងារគោលដៅនីមួយៗ ឬនៅកម្រិតគម្រោង នៅពេលសាកល្បងភ្នាក់ងារច្រើន។ អត្តសញ្ញាណលំហូរការងារមិនចាំបាច់មានតួនាទី **Foundry User** របស់អ្នកអភិវឌ្ឍន៍ទេ។ សូមមើល [ការសាកល្បង/README.md](./tests/README.md).
- **មេរៀនទី 17 ដំណើរការតែនៅមូលដ្ឋានប៉ុណ្ណោះ.** វាមិនមានចំណុចបញ្ចប់ Foundry Responses ទេ ដូច្នេះសកម្មភាពសាកល្បងជាបឋមមិនអនុវត្តចំពោះវាឡើយ។ ផ្ទៀងផ្ទាត់វាដោយដំណើរការសៀវភៅកត់ត្រានៅលើកុំព្យូទ័រការងាររបស់អ្នក។

## [Released] — 2026-07-06

ការចេញផ្សាយនេះផ្លាស់ប្ដូរវគ្គសិក្សាទៅប្រើ **Azure OpenAI Responses API**, ធ្វើឱ្យឈ្មោះផលិតផលមានស្តង់ដារដោយប្រើ **Microsoft Foundry** និង **Microsoft Agent Framework (MAF)**, លែងប្រើ GitHub Models ធ្វើបច្ចុប្បន្នភាពកំណែ SDK និងបន្ថែមមាតិកាថ្មីអំពីម៉ូដែលមូលដ្ឋាន និងការបង្ហោះក្របខ័ណ្ឌផ្សេងទៀតនៅលើ Foundry។

### បានបន្ថែម

- **ជំនាញផ្លាស់ប្ដូរ** — បានដំឡើង [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (ពី [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) នៅក្នុង `.agents/skills/`រួមទាំងឯកសារយោង និងស្គ្រីបស្កេនរបស់វា។
- **Foundry Local (ដំណើរការម៉ូដែលនៅលើឧបករណ៍)** — ផ្នែកថ្មី «អ្នកផ្ដល់សេវាជំនួស៖ Foundry Local» នៅក្នុង [00-course-setup/README.md](./00-course-setup/README.md) រៀបរាប់អំពីការដំឡើង (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`និងការភ្ជាប់ `FoundryLocalManager` ទៅ Microsoft Agent Framework តាមរយៈ `OpenAIChatClient`.
- **បង្ហោះ LangChain / ភ្នាក់ងារ LangGraph នៅលើ Microsoft Foundry** — ផ្នែកថ្មីនៅក្នុង [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) ព្រមទាំងគំរូដែលអាចដំណើរការបាន [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) ដោយប្រើ `langchain-azure-ai[hosting]` និង `ResponsesHostServer` (ពិធីការ `/responses` protocol)ដោយផ្អែកលើ [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — ផ្នែកថ្មី «ឧទាហរណ៍ជាក់ស្ដែង៖ Microsoft Project Opal» នៅក្នុង [15-browser-use/README.md](./15-browser-use/README.md) ពន្យល់ពី Opal ជាភ្នាក់ងារប្រើប្រាស់កុំព្យូទ័រសម្រាប់សហគ្រាស និងភ្ជាប់វាទៅនឹងគោលគំនិតក្នុងវគ្គសិក្សា (មនុស្សចូលរួមក្នុងដំណើរការ, ទំនុកចិត្ត/សុវត្ថិភាព, ការរៀបចំផែនការ, ជំនាញ).
- **គំរូ Python ទីពីរសម្រាប់មេរៀនទី 02** — បានបន្ថែម [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (សូមមើល «បានផ្លាស់ប្ដូរ» — បានផ្លាស់ប្ដូរពីសៀវភៅកត់ត្រា Semantic Kernel ចាស់) ហើយបានភ្ជាប់វានៅក្នុង README របស់មេរៀន។
- **ផ្នែកម៉ូដែល និងអ្នកផ្ដល់សេវា** បានបន្ថែមទៅក្នុង [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### បានផ្លាស់ប្ដូរ

- **ពី Chat Completions ទៅ Responses API (Python).** គំរូដែលហៅម៉ូដែលដោយផ្ទាល់ ត្រូវបានផ្លាស់ប្ដូរពី Chat Completions ទៅ Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`)ដោយប្រើ `OpenAI` client ជាមួយចំណុចបញ្ចប់ Azure OpenAI ដែលមានស្ថិរភាព `/openai/v1/` endpoint (មិនមានទេ `api_version`). គំរូដែលរងផលប៉ះពាល់មានដូចជា៖
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — ការណែនាំពេញលេញអំពីការហៅមុខងារ (ស្គីម៉ាឧបករណ៍ត្រូវបានបម្លែងទៅជាទម្រង់ Responses ហើយលទ្ធផលឧបករណ៍ត្រូវបានត្រឡប់ជា `function_call_output`, `max_output_tokens`និងផ្សេងៗទៀត។).
- **ពី GitHub Models ទៅ Azure OpenAI.** GitHub Models ត្រូវបានប្រកាសថានឹងលែងប្រើ (ហើយនឹងត្រូវលែងប្រើនៅ **ខែកក្កដា ឆ្នាំ 2026**) ហើយមិនគាំទ្រ Responses API ទេ។ ផ្លូវកូដ GitHub Models ទាំងអស់ត្រូវបានបម្លែងទៅជា Azure OpenAI / និង Microsoft Foundry នៅក្នុងគំរូ Python និង .NET៖
  - Python៖ សៀវភៅកត់ត្រាលំហូរការងារមេរៀនទី 08 (`01`–`03`)និងមេរៀនទី 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET៖ `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + ឯកសារដៃគូ `.md` និងសៀវភៅកត់ត្រាលំហូរការងារ dotNET របស់មេរៀនទី 08/`.md` (`01`–`03`) ឥឡូវប្រើ `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` ជាមួយ `AzureCliCredential`.
- **ពី Semantic Kernel ទៅ Microsoft Agent Framework.** អ្វីដែលពីមុនជា `02-semantic-kernel.ipynb` ត្រូវបានសរសេរឡើងវិញឱ្យប្រើ Microsoft Agent Framework ជាមួយ Azure OpenAI (Responses API) ហើយប្ដូរឈ្មោះទៅជា `02-python-agent-framework-azure-openai.ipynb`.
- **បានធ្វើឱ្យមានស្តង់ដារលើ `FoundryChatClient` + `as_agent`.** កូដ README និងសៀវភៅកត់ត្រាដែលយោងទៅ `AzureAIProjectAgentProvider` ត្រូវបានធ្វើឱ្យមានស្តង់ដារតាមលំនាំផ្លូវការដែលប្រើក្នុងមេរៀនទី 01 និងគំរូផ្ទាល់របស់ក្របខ័ណ្ឌ៖ `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` ជាមួយ `provider.as_agent(...)`។ បានធ្វើបច្ចុប្បន្នភាពនៅទូទាំង README និងសៀវភៅកត់ត្រានៃមេរៀនទី 02–14 (ឧទាហរណ៍ អង្គចងចាំមេរៀនទី 13 និងសៀវភៅកត់ត្រាទាំងអស់នៃមេរៀនទី 14 `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **ឈ្មោះផលិតផល.** បានប្ដូរឈ្មោះនៅទូទាំងមាតិកាភាសាអង់គ្លេស៖
  - «Azure AI Foundry» / «Azure AI Studio» → **Microsoft Foundry**
  - «Azure AI Agent Service» → **Microsoft Foundry Agent Service**
  - (មិនបានប្ដូរ៖ «Azure OpenAI», «Azure AI Search», «Azure AI Inference» និងឈ្មោះអថេរបរិស្ថាន។)
- **ភាពអាស្រ័យ** ([requirements.txt](../../requirements.txt)):
  - បានកំណត់កំណែ `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - បានកំណត់កំណែ `openai>=1.108.1` (អប្បបរមាសម្រាប់ Responses API).
  - បានដកចេញ `azure-ai-inference` (ត្រូវបានប្រើតែដោយគំរូ GitHub Models ដែលបានផ្លាស់ប្ដូរប៉ុណ្ណោះ).
- **ការកំណត់រចនាសម្ព័ន្ធបរិស្ថាន** ([.env.example](../../.env.example))៖ បានដកអថេរ GitHub Models ចេញ (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); បានបន្ថែម `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`និងជាជម្រើស `AZURE_OPENAI_API_KEY`; បានធ្វើបច្ចុប្បន្នភាពឈ្មោះទៅជា Microsoft Foundry។
- **ឯកសារ** — បានធ្វើបច្ចុប្បន្នភាព [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)និង [STUDY_GUIDE.md](./STUDY_GUIDE.md) សម្រាប់ចំណុចខាងលើ (អថេរបរិស្ថានសម្រាប់ការរៀបចំ, អត្ថបទកូដផ្ទៀងផ្ទាត់, ការណែនាំអំពីអ្នកផ្ដល់សេវា និងការដាក់ឈ្មោះ).

### បានដកចេញ

- ជំហានណែនាំអំពី GitHub Models និងអថេរបរិស្ថានពីឯកសាររៀបចំ (ដែលត្រូវបានជំនួសដោយ Azure OpenAI / និង Microsoft Foundry).

### សុវត្ថិភាព / ឯកជនភាព (ការសម្អាតការចែករំលែកជាសាធារណៈ)

- បានលុបលទ្ធផលប្រតិបត្តិចេញពីសៀវភៅកត់ត្រា Jupyter ដែលបង្ហាញ **លេខសម្គាល់ការជាវ Azure ពិតប្រាកដ**, ឈ្មោះក្រុមធនធាន / ឈ្មោះធនធាន និងលេខសម្គាល់ការតភ្ជាប់ Bing ព្រមទាំង **ផ្លូវឯកសារមូលដ្ឋាន និងឈ្មោះអ្នកប្រើរបស់អ្នកអភិវឌ្ឍន៍**, នៅក្នុង៖
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- បានផ្ទៀងផ្ទាត់ថាមិនមានសោ API, ថូខិន, លេខសម្គាល់ការជាវ ឬផ្លូវឯកសារផ្ទាល់ខ្លួននៅសល់ក្នុងមាតិកាភាសាអង់គ្លេសដែលបានតាមដានទេ (ដែលនៅសល់គឺ `GITHUB_TOKEN` សេចក្តីយោងទៅថូខិន GitHub Actions ក្នុងលំហូរការងារ និង PAT របស់ម៉ាស៊ីនមេ GitHub MCP ក្នុងការរៀបចំមេរៀនទី 11 — ទាំងពីរនេះស្របច្បាប់ និងមិនពាក់ព័ន្ធនឹង GitHub Models ទេ).

### កំណត់ចំណាំ និងដែនកំណត់ដែលគេដឹង

- **មិនបានដំណើរការ/ឬចងក្រងទេ.** ទាំងនេះជាគំរូសម្រាប់ការអប់រំ ដែលបានធ្វើបច្ចុប្បន្នភាពដើម្បីឱ្យ API/និងការដាក់ឈ្មោះមានភាពត្រឹមត្រូវ។ គំរូទាំងនេះមិនត្រូវបានដំណើរការជាមួយធនធាន Azure ផ្ទាល់ទេ ហើយគំរូ .NET ក៏មិនត្រូវបានចងក្រងក្នុងបរិស្ថាននេះដែរ។ សូមផ្ទៀងផ្ទាត់ជាមួយ Microsoft Foundry របស់អ្នក / និងការដាក់ពង្រាយ Azure OpenAI ផ្ទាល់ខ្លួន។
- **ការដាក់ពង្រាយម៉ូដែលត្រូវគាំទ្រ Responses API.** ប្រើការដាក់ពង្រាយដូចជា `gpt-4.1-mini`, `gpt-4.1`ឬ `gpt-5.x` ម៉ូដែល។ ម៉ូដែលចាស់ៗគាំទ្រមុខងារស្នូលរបស់ Responses ប៉ុន្តែមិនគាំទ្រមុខងារទាំងអស់ទេ។
- **កំណែ Agent Framework.** គំរូទាំងនេះប្រើ MAF ជំនាន់ចុងក្រោយ (`>=1.10.0`)។ ការហៅបង្កើតភ្នាក់ងារតាមលំនាំផ្លូវការគឺ `client.as_agent(...)`; API ត្រូវបានផ្ទៀងផ្ទាត់តាមឯកសារដែលបានផ្សព្វផ្សាយរបស់ក្របខ័ណ្ឌ និងបណ្ដុំកម្មវិធីដែលបានដំឡើង។ ប្រសិនបើអ្នកកំណត់កំណែផ្សេង សូមបញ្ជាក់ថាមានវិធីសាស្ត្រដែលត្រូវការឬអត់ (`as_agent` ប្រៀបធៀបនឹង `create_agent`).
- **សៀវភៅកត់ត្រាលំហូរការងារទី 04 នៃមេរៀនទី 08** ចេតនារក្សា `AzureAIAgentClient` (ពី `agent-framework-azure-ai`) ព្រោះវាប្រើឧបករណ៍បង្ហោះរបស់ Microsoft Foundry Agent Service (ដូចជា Bing grounding និង code interpreter); វាប្រើ Responses រួចហើយ។
- **.ការដាក់ពង្រាយលំនាំដើមរបស់ .NET.** គំរូលំហូរការងារ dotNET ពីរនៃមេរៀនទី 08 ពីមុនបានកំណត់ម៉ូដែលជាក់លាក់មួយដោយផ្ទាល់។ ឥឡូវនេះ វាកំណត់លំនាំដើមទៅជា `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`)។ ប្រសិនបើគំរូមួយប្រើការបញ្ចូលរូបភាពពហុទម្រង់/សូមកំណត់ `AZURE_OPENAI_DEPLOYMENT` ទៅម៉ូដែលដែលសមស្រប។
- **Foundry Local** ផ្ដល់ចំណុចបញ្ចប់ដែលឆបគ្នាជាមួយ OpenAI **Chat Completions** ហើយមានបំណងប្រើសម្រាប់ការអភិវឌ្ឍនៅមូលដ្ឋាន។ សូមប្រើ Azure OpenAI / និង Microsoft Foundry ដើម្បីប្រើសំណុំមុខងារ Responses API ពេញលេញ។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->