# మార్పుల చిట్టా

దీనికి సంబంధించిన అన్ని ముఖ్యమైన మార్పులు **AI Agents for Beginners** కోర్సుకు సంబంధించినవి ఈ ఫైల్‌లో నమోదు చేయబడ్డాయి.

## [Released] — 2026-12-07

### జోడించబడింది

- **వ్యక్తిగత ఖాతాతో Azureలో సైన్ ఇన్ చేయడానికి మార్గదర్శకం** దీనిలో [Course Setup](./00-course-setup/README.md)వంటి అంశాలు ఉన్నాయి: tenant ఎంపిక, ఐచ్ఛిక tenant పిన్నింగ్, Foundry ప్రాజెక్ట్ యాక్సెస్, సెటప్ ధృవీకరణ, మరియు ప్రామాణీకరణ సమస్యల పరిష్కారం.
- **అమలు చేయగల Foundry prompt-agent మరియు Copilot harness ఉదాహరణలు** Lesson 02లో, prompt, hosted మరియు ఇతర Microsoft ఏజెంట్ రకాల పోలిక మార్గదర్శకంతో పాటు.
- **ఐచ్ఛిక రిమోట్ A2A డిపెండెన్సీలు** లో [Lesson 11](./11-agentic-protocols/README.md)లో జోడించబడ్డాయి; దాని వర్క్‌ఫ్లో నోట్‌బుక్ ఇన్-ప్రాసెస్ సహకారాన్ని చూపుతుంది కాబట్టి, అవి డిఫాల్ట్ కోర్సు ఇన్‌స్టాలేషన్‌ నుంచి వేరుగా ఉంచబడ్డాయి.
- **Lesson 08లోని సమాంతర ప్రయాణ ఉదాహరణ సరిచేయబడింది** దీంతో ప్లానర్ స్వతంత్రంగా పనిచేస్తుంది, స్ట్రీమ్ చేయబడిన ప్రతి సమాధానానికి దాన్ని అమలు చేసిన executor ID లేబుల్‌గా చూపుతుంది, అలాగే గైడ్ నోట్‌బుక్‌లోని fan-out గ్రాఫ్‌కు సరిపోతుంది మరియు క్రమానుగత డిపెండెన్సీని ఎప్పుడు ఉపయోగించాలో వివరిస్తుంది.

### మార్చబడింది

- **కోర్సు అవలోకనం మరియు అభ్యాస మార్గదర్శకం నవీకరించబడ్డాయి** ప్రధాన READMEలో మరియు [Study Guide](./STUDY_GUIDE.md)లో; Foundry, నేరుగా Azure OpenAI, మరియు స్థానిక provider మార్గాలను స్పష్టం చేసి, పాఠాల ముందస్తు అవసరాలకు లింకులు జోడించబడ్డాయి.
- **Foundry ఆధారిత Python Agent Framework నోట్‌బుక్‌ల ప్రామాణీకరణ ఏకరీకరించబడింది** ఐచ్ఛిక tenant లక్ష్యీకరణ మరియు ఉపయోగకరమైన ముందస్తు తనిఖీలతో Azure CLI ఆధారాలకు మార్చబడింది. ప్రత్యక్ష Azure సెట్టింగ్‌లు లేదా ఆధారాలు చేర్చబడలేదు.
- **డిఫాల్ట్ SDK డిపెండెన్సీ పిన్‌లు నవీకరించబడ్డాయి** మరియు ఐచ్ఛిక A2A అడాప్టర్, SDKలను విడిగా డాక్యుమెంట్ చేశారు `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Lesson 11 MCP సర్వర్ MCP SDK 2.xకు మార్చబడింది `MCPServer` API**, దాని డైరెక్ట్ క్లయింట్‌ను దీనికోసం నవీకరించారు `streamable_http_client`మరియు Chainlit డెమో యొక్క MCP 1.x డిపెండెన్సీ సముదాయాన్ని వేరు చేశారు. ప్రోటోకాల్ నమూనా, పాతబడిన సర్వర్-ప్రారంభిత sampling లేదా logging నోటిఫికేషన్‌లను ఉపయోగించకుండా, పురోగతి మరియు elicitationను చూపిస్తుంది.
- **స్మోక్-టెస్ట్ ప్రామాణీకరణ మార్గదర్శకం సరిచేయబడింది** workload identity కోసం, డెవలపర్‌ యొక్క Foundry User పాత్రకు బదులుగా Foundry Agent Consumerను ఉపయోగించేలా.

### ధృవీకరణ మరియు పరిమితులు

- ప్రస్తుత root మరియు వేరుచేసిన Chainlit డిపెండెన్సీ సముదాయాలు విజయవంతంగా పరిష్కరించబడ్డాయి `pip install --dry-run`; ప్రచురిత package indexesలో పిన్ చేసిన Agent Framework, Azure, మరియు MCP వెర్షన్‌లు ప్రస్తుతమైనవని నిర్ధారించబడింది.
- ఆరు MCP event-store పరీక్షలు ఉత్తీర్ణమయ్యాయి. MCP SDK 2.3.0లో loopback ఇంటిగ్రేషన్ అమలు, tools జాబితాను చూపింది, elicitationను అంగీకరించింది, మూడు సర్వర్ toolsను అమలు చేసింది, మరియు progress callbacksను అందుకుంది; సమాంతర ప్రయాణ గ్రాఫ్ కూడా స్థానిక పరీక్షా ఏజెంట్లతో Agent Framework Core 1.26.0లో ఉత్తీర్ణమైంది.
- మునుపటి ప్రత్యక్ష ధృవీకరణలో పది ప్రధాన Python Agent Framework నోట్‌బుక్‌లు, Lesson 02 prompt-agent మరియు harness ఉదాహరణలు ఉన్నాయి; ప్రామాణీకరణపై ఐదు లక్ష్యిత పరీక్షలు ఉత్తీర్ణమయ్యాయి. ఇది ప్రస్తుత డిపెండెన్సీ నవీకరణకు ముందుది; ప్రస్తుత పిన్‌లతో ప్రతి నోట్‌బుక్ విజయవంతమవుతుందని ఇది నిర్ధారించదు.
- ఐచ్ఛిక A2A ప్యాకేజీ జత డిపెండెన్సీ తనిఖీలు మరియు స్థానిక క్లయింట్ నిర్మాణంలో ఉత్తీర్ణమైంది. రిమోట్ A2A పరస్పర అనుకూలత పరీక్షించబడలేదు.
- వ్యక్తిగత ఖాతా సైన్-ఇన్, hosted Foundry అమలు, Azure ఆధారిత నోట్‌బుక్ అమలులు, Lesson 08 Bing connection వర్క్‌ఫ్లో, మరియు hosted-agent deployment ప్రత్యక్షంగా పరీక్షించబడలేదు; Lesson 08 వర్క్‌ఫ్లోను స్థానిక పరీక్షా ఏజెంట్లతో పరీక్షించారు.
- ప్రత్యక్ష ప్రాజెక్ట్ సెట్టింగ్‌లు లేదా ఆధారాలు జోడించబడలేదు; అనువాద ఫైల్‌లు మార్చబడలేదు.

## [Released] — 2026-12-02

### జోడించబడింది

- **Microsoft ఏజెంట్ రకాల అవలోకనం** లో [Lesson 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): Microsoft 365 Copilot declarative/custom engine agents, Microsoft Foundry prompt, voice-based prompt, మరియు hosted agents; Microsoft Copilot harness (ప్రివ్యూ) రన్‌టైమ్ మార్గదర్శకం; ఎంపిక గైడ్ మరియు మూడు జ్ఞాన-పరీక్ష ప్రశ్నల పోలిక పట్టికలు.
- **పరస్పర లింకులు** నుండి [Lesson 01](./01-intro-to-ai-agents/README.md), [Lesson 14](./14-microsoft-agent-framework/README.md)మరియు [Lesson 16](./16-deploying-scalable-agents/README.md)నుండి; అలాగే Lessons 12 మరియు 13లోని context engineering, memory అంశాలకు లింకులు.

### మార్చబడింది

- **Lesson 02 సేవా మార్గదర్శకం** ఇప్పుడు Microsoft Foundry Agent Serviceను ఉపయోగిస్తుంది (గతంలో Azure AI Agent Serviceగా పిలిచేవారు); సాధారణ public-preview ప్రకటనను తొలగించి, కోర్సులోని V2 స్టాక్‌ను legacy thread/run SDK ఉదాహరణల నుంచి వేరు చేసి, ప్రస్తుత డాక్యుమెంటేషన్‌కు లింక్‌లు ఇస్తుంది.
- **Lesson 16 hosting మార్గదర్శకం** ఇప్పుడు hosted agentలో orchestrationను స్వంతంగా నిర్వహించడాన్ని, prompt agentలో Foundry నిర్వహించే orchestration నుంచి వేరు చేస్తుంది. Microsoft Copilot harness previewను production workloads కోసం సిఫార్సు చేయడం లేదు.
- **ప్రస్తుత మూలాలకు అనుగుణంగా చేసిన దిద్దుబాట్లలో** మద్దతు ఉన్న Microsoft 365 declarative-agent సందర్భాలకు సిఫార్సు చేయబడిన pro-code మార్గంగా Work IQ Dev Toolsను చేర్చడం, అలాగే standard-harness agent నుంచి harness-powered agentను సృష్టించే Copilot Studio ఎంపికను చేర్చడం ఉన్నాయి.

### గమనికలు మరియు తెలిసిన పరిమితులు

- Foundry declarative workflows (ప్రివ్యూ) నిలిపివేయబడింది **1 డిసెంబర్ 2026న**; ; అవలోకనం Microsoft Agent Framework code-based orchestration మరియు migration మార్గదర్శకాన్ని సూచిస్తుంది.
- మూలాలను తనిఖీ చేసిన తేదీ: **2 డిసెంబర్ 2026**. కోడ్ నమూనాలు, నోట్‌బుక్‌లు, డిపెండెన్సీలు, మరియు CI మారలేదు. అనువాదాలు, అనువదించిన చిత్రాలను merge తర్వాత Co-op Translatorకు వదిలారు.

## [Released] — 2026-07-14

ఈ విడుదల కొత్తగా deprecated అయిన రెండు మోడళ్ల వినియోగాన్ని నిలిపి, మిగిలిన Lesson నోట్‌బుక్‌లను స్థిరమైన Microsoft Agent Framework APIకు మార్చి, ప్రత్యక్ష Microsoft Foundry deploymentకు వ్యతిరేకంగా Python నోట్‌బుక్‌లను ధృవీకరిస్తుంది.

### మార్చబడింది

- **deprecated మోడళ్ల వినియోగం నిలిపివేయబడింది (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** రెండూ `gpt-4.1` మరియు `gpt-4.1-mini` ఇప్పుడు deprecated అయ్యాయి (ప్రచురిత నిలిపివేత తేదీ **14 అక్టోబర్ 2026**). కోర్సులోని ప్రతి సూచనను భర్తీ చేశారు (డాక్స్, `.env.example`, Python/.NET నోట్‌బుక్‌లు మరియు నమూనాలు) deprecated కాని `gpt-5-mini`తో. Lesson 16లోని model-routing ఉదాహరణ చిన్న/మరియు పెద్ద పరిమాణాల మధ్య తేడాను చూపించేందుకు ఉపయోగిస్తుంది `gpt-5-nano` (చిన్న) మరియు `gpt-5-mini` (పెద్ద). విక్రేతతో పాటు వచ్చిన మూడవ పక్ష ఫైల్‌లు ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), పాత GitHub Models పాఠ్యం, మరియు `azure-openai-to-responses` skill సామర్థ్య గమనికలు ఉద్దేశపూర్వకంగా మార్చకుండా వదిలివేయబడ్డాయి.
- **Lesson 14 handoff నోట్‌బుక్ స్థిరమైన APIకు మార్చబడింది.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) ఇప్పుడు దీన్ని ఉపయోగిస్తుంది `agent_framework.orchestrations.HandoffBuilder` దీనితో `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`ఆధారిత streaming, మరియు `FoundryChatClient` (తొలగించిన pre-1.0 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` చిహ్నాల స్థానంలో).
- **Lesson 14 human-in-the-loop నోట్‌బుక్ స్థిరమైన APIకు మార్చబడింది.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) ఇప్పుడు దీని ద్వారా పాజ్ అవుతుంది `ctx.request_info(...)` + `@response_handler` (తొలగించిన `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`)ను భర్తీ చేసి, `WorkflowBuilder(start_executor=..., output_executors=[...])`తో నిర్మిస్తుంది, `default_options={"response_format": ...}`ద్వారా structured outputను అందిస్తుంది, మరియు నోట్‌బుక్‌ను unattendedగా అమలు చేయడానికి script చేసిన సమాధానాన్ని ఉపయోగిస్తుంది (బ్లాక్ చేసే `input()`).
- **పర్యావరణ కాన్ఫిగరేషన్** ([.env.example](../../.env.example)): మోడల్ deployment పేర్లను దీనికి మార్చారు `gpt-5-mini`; జోడించారు `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (Lesson 16 routing) మరియు ఇంతకుముందు లేనిది `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (Lesson 15 browser-use).
- **డిపెండెన్సీలు** ([requirements.txt](../../requirements.txt)): పిన్ చేశారు `agent-framework`, `agent-framework-foundry`, మరియు `agent-framework-openai` కు `~=1.10.0` స్వయంగా సరిపడే, ధృవీకరించిన సముదాయం కోసం (1.11.0లో ఈ పాఠాలు ఉపయోగించే surfaceలకు ప్రయోగాత్మక breaking changes ఉన్నాయి).

### గమనికలు మరియు తెలిసిన పరిమితులు

- **ప్రత్యక్ష Microsoft Foundryతో ధృవీకరించబడింది.** Python నోట్‌బుక్‌లు headlessగా అమలు చేయబడ్డాయి `nbconvert` దీన్ని ఉపయోగించి, Microsoft Foundry ప్రాజెక్ట్‌కు వ్యతిరేకంగా `gpt-5-mini` (మరియు `gpt-5-nano` Lesson 16 routing కోసం). మీ స్వంత ప్రాజెక్ట్‌లో సమానమైన, deprecated కాని మోడళ్లను deploy చేయండి; నోట్‌బుక్‌లు deployment పేరును ఇక్కడి నుంచి చదువుతాయి `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **కొన్ని పాఠాలకు ఇంకా అదనపు వనరులు అవసరం.** Lesson 05కు Azure AI Search అవసరం; Lesson 08 Bing-grounding వర్క్‌ఫ్లోకు (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) Bing connection మరియు Microsoft Foundry Agent Service hosted tools అవసరం; Lesson 13కు (Cognee) మరియు Lesson 17కు (Foundry Local) వాటి స్వంత runtimeలు అవసరం.

## [Released] — 2026-07-13

ఈ విడుదల deployment ప్రయాణాన్ని పూర్తి చేసే రెండు కొత్త పాఠాలను జోడిస్తుంది — ఏజెంట్‌లను Microsoft Foundry వరకు విస్తరించడం, అలాగే ఒకే workstation వరకు తగ్గించడం — వీటితో పాటు smoke-test pipeline, నవీకరించిన కోర్సు నావిగేషన్, అభ్యాసకుల కోసం కొత్త నైపుణ్యాలు, మరియు నవీకరించిన బ్రాండింగ్‌ను అందిస్తుంది.

### జోడించబడింది

- **Lesson 16 — Microsoft Foundryతో విస్తరించగల ఏజెంట్‌ల deployment.** కొత్త పాఠం [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) మరియు అమలు చేయగల నోట్‌బుక్ [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) ఉత్పత్తి-స్థాయి కస్టమర్ సపోర్ట్ ఏజెంట్‌ను నిర్మించడం (tools, RAG, memory, model routing, response caching, human approval, evaluation gate, మరియు OpenTelemetry tracing)తో పాటు development/deployment/runtime Mermaid diagrams, జ్ఞాన-పరీక్ష, అసైన్‌మెంట్, మరియు సవాలును కలిగి ఉంది.
- **Lesson 17 — Foundry Local మరియు Qwenతో స్థానిక AI ఏజెంట్‌లను సృష్టించడం.** కొత్త పాఠం [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) మరియు నోట్‌బుక్ [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) పూర్తిగా పరికరంపైనే పనిచేసే ఇంజినీరింగ్ సహాయకుడిని నిర్మించడం (Foundry Local ద్వారా Qwen function calling, sandbox చేసిన file tools, Chromaతో స్థానిక RAG, ఐచ్ఛిక స్థానిక MCP)తో పాటు స్థానిక-మాత్రమే / local-RAG / tool-calling diagrams, జ్ఞాన-పరీక్ష, అసైన్‌మెంట్, మరియు సవాలును కలిగి ఉంది.
- **Smoke-test pipeline.** కొత్త [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) workflow [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) తో పాటు, [tests/](./tests/README.md) లో Lessons 01, 04, 05, మరియు 16లో deploy చేయగల ఏజెంట్‌ల కోసం ఒక్కో పాఠానికి catalogs ఉన్నాయి; ప్రతి catalogను దాని పాఠం, hosted-agent పేరుతో అనుసంధానించే index README కూడా ఉంది. Lesson 16లో “Smoke Testsతో Deployed Agentను ధృవీకరించడం” విభాగం జోడించబడింది; Lessons 01/04/మరియు 05లో ఐచ్ఛిక smoke-test సూచన జోడించబడింది.
- **అభ్యాసకుల నైపుణ్యాలు.** దీనికింద కొత్త Agent Skills `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (Lesson 16 మరియు 17 మార్గదర్శకాలను ప్యాకేజీగా అందించడం)మరియు [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (ప్రత్యక్ష Microsoft Foundryతో నోట్‌బుక్ నమూనాలను ఎలా ధృవీకరించాలో / Azure OpenAI సెటప్).
- **నోట్‌బుక్ ధృవీకరణ రన్నర్.** కొత్త [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) దీనితో ప్రతి Python నోట్‌బుక్‌ను headlessగా అమలు చేస్తుంది `nbconvert` మరియు PASS/FAIL మ్యాట్రిక్స్‌ను ముద్రిస్తుంది (తో పాటు `results.json`). ఇది స్వయంచాలకంగా repo root, Pythonలను గుర్తించి, కోర్సుకు చెందని నోట్‌బుక్‌లను మినహాయిస్తుంది (`.venv`, `site-packages`, `translations`, skill template ఆస్తులు) మరియు `.NET` డిఫాల్ట్‌గా నోట్‌బుక్‌లు; అలాగే మద్దతు ఇస్తుంది `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, మరియు `-Python`.
- **కోర్సు నావిగేషన్.** మునుపటి/తదుపరి పాఠం లింక్‌లను Lessons 11–15కు జోడించింది (ఇంతకుముందు లేనివి) దీంతో మొత్తం కోర్సు రెండు దిశల్లోనూ 00 → 18 వరకు అనుసంధానమవుతుంది.
- **కొత్త thumbnails.** Lessons 16 మరియు 17 కోసం పాఠాల thumbnails, అలాగే నవీకరించిన repository సామాజిక చిత్రం [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (ఇప్పుడు రెండు కొత్త పాఠాలను మరియు `aka.ms/ai-agents-beginners` URLను ప్రచారం చేస్తోంది).
- **డిపెండెన్సీలు** ([requirements.txt](../../requirements.txt)): జోడించబడింది `foundry-local-sdk` మరియు `chromadb` Lesson 17 కోసం.

### మార్చబడింది

- **ప్రధాన [README.md](./README.md)** పాఠాల పట్టిక: Lessons 16 మరియు 17 ఇప్పుడు వాటి కంటెంట్‌కు లింక్ అవుతున్నాయి (గతంలో “త్వరలో వస్తుంది” అని ఉండేది); repository చిత్రం దీనికి నవీకరించబడింది `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: పాఠాల వారీ మార్గదర్శకం, అభ్యాస మార్గాల్లో Lessons 16 మరియు 17ను జోడించింది; అలాగే “Deployed Agentsను Smoke Testsతో ధృవీకరించడం” అనే విభాగాన్ని చేర్చింది.
- **[AGENTS.md](./AGENTS.md)**: పాఠాల எண்ணிக்கை/వివరణను నవీకరించింది (00–18), smoke-testing ధృవీకరణ విభాగాన్ని జోడించింది, అలాగే Lesson 16/మరియు 17 నమూనా పేర్ల ఉదాహరణలను చేర్చింది.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "మునుపటి పాఠం” ఇప్పుడు Lesson 17కు లింక్ అవుతుంది (గతంలో Lesson 15కు లింక్ అయ్యేది), దీంతో లింకుల క్రమం పూర్తవుతుంది.
- **deprecated కాని మోడళ్లపై మోడల్ సూచనలను ప్రామాణీకరించింది.** కోర్సు అంతటా ఉన్న అన్ని `gpt-4o` / `gpt-4o-mini` సూచనలను భర్తీ చేసింది (డాక్యుమెంట్లు, `.env.example`, Python/.NET నోట్‌బుక్‌లు మరియు నమూనాలు) తో `gpt-4.1-mini` — `gpt-4o` (అన్ని సంస్కరణలు) 2026లో ఉపసంహరించబడుతోంది. పాఠం 16లోని మోడల్ రూటింగ్ ఉదాహరణలో చిన్న/మరియు పెద్ద మోడళ్ల మధ్య తేడా చూపేందుకు `gpt-4.1-mini` (చిన్న) మరియు `gpt-4.1` (పెద్ద)మోడళ్లను ఉపయోగిస్తుంది. Python నోట్‌బుక్‌లు ఇప్పుడు మోడల్ పేరును కోడ్‌లో స్థిరంగా పేర్కొనకుండా, పర్యావరణ వేరియబుల్స్ నుంచి మోడల్‌ను ఎంచుకుంటాయి (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) .

### గమనికలు మరియు తెలిసిన పరిమితులు

- **అనుమతీకరణను త్వరితంగా పరీక్షించండి.** Azure OIDC సీక్రెట్‌లను కాన్ఫిగర్ చేయండి (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) మరియు వర్క్‌లోడ్ ఐడెంటిటీకి ఈ పాత్రను కేటాయించండి **Foundry Agent Consumer** ప్రతి లక్ష్య ఏజెంట్‌లో లేదా అనేక ఏజెంట్‌లను పరీక్షించేటప్పుడు ప్రాజెక్ట్ స్థాయిలో. వర్క్‌ఫ్లో ఐడెంటిటీకి డెవలపర్‌కు ఉన్న **Foundry User** పాత్ర అవసరం లేదు. చూడండి [పరీక్షల/README.md](./tests/README.md).
- **పాఠం 17 స్థానికంగానే అమలవుతుంది.** దీనికి Foundry Responses ఎండ్‌పాయింట్ లేదు కాబట్టి, త్వరిత-పరీక్ష చర్య వర్తించదు; మీ వర్క్‌స్టేషన్‌లో నోట్‌బుక్‌ను అమలు చేసి ధృవీకరించండి.

## [Released] — 2026-07-06

ఈ విడుదల కోర్సును **Azure OpenAI Responses API**, పై ఉత్పత్తి పేర్లను ప్రామాణీకరిస్తుంది **Microsoft Foundry** మరియు **Microsoft Agent Framework (MAF)**, కు మారుస్తుంది; GitHub Models‌ను ఉపసంహరించి, SDK సంస్కరణలను నవీకరించి, స్థానిక మోడళ్లపై మరియు ఇతర ఫ్రేమ్‌వర్క్‌లను Foundryలో హోస్ట్ చేయడంపై కొత్త కంటెంట్‌ను జోడిస్తుంది.

### జోడించినవి

- **మైగ్రేషన్ స్కిల్** — ఇన్‌స్టాల్ చేయబడింది [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (నుండి [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) కింద `.agents/skills/`, దాని సూచనలు మరియు స్కానర్ స్క్రిప్ట్‌తో సహా.
- **Foundry Local (పరికరంలోనే మోడళ్లను అమలు చేయడం)** — కొత్త “ప్రత్యామ్నాయ ప్రొవైడర్: Foundry Local” విభాగం [00-course-setup/README.md](./00-course-setup/README.md) ఇన్‌స్టాలేషన్‌ను వివరిస్తుంది (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`, మరియు వైరింగ్‌ను `FoundryLocalManager` ద్వారా Microsoft Agent Framework‌కు `OpenAIChatClient`.
- **LangChain ఏజెంట్‌లను హోస్ట్ చేయడం / Microsoft Foundryలో LangGraph ఏజెంట్‌లను హోస్ట్ చేయడం** — కొత్త విభాగం [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) తో పాటు అమలు చేయగల నమూనా [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) ఉపయోగించి `langchain-azure-ai[hosting]` మరియు `ResponsesHostServer` (ఈ `/responses` ప్రోటోకాల్), దీని ఆధారంగా [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — “వాస్తవ ప్రపంచ ఉదాహరణ: Microsoft Project Opal” అనే కొత్త విభాగం [15-browser-use/README.md](./15-browser-use/README.md) లో Opal‌ను ఎంటర్‌ప్రైజ్ కంప్యూటర్-యూజ్ ఏజెంట్‌గా చూపిస్తూ, దాన్ని కోర్సు భావనలతో అనుసంధానిస్తుంది (హ్యూమన్-ఇన్-ది-లూప్, నమ్మకం/భద్రత, ప్రణాళిక, Skills).
- **రెండవ పాఠం 02 Python నమూనా** — జోడించబడింది [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (“మార్చినవి” చూడండి — మునుపటి Semantic Kernel నోట్‌బుక్ నుంచి మైగ్రేట్ చేయబడింది) మరియు పాఠం READMEలో లింక్ చేయబడింది.
- **మోడళ్లు మరియు ప్రొవైడర్లు** విభాగం జోడించబడింది [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### మార్చినవి

- **Chat Completions → Responses API (Python).** మోడల్‌ను నేరుగా పిలిచిన నమూనాలు Chat Completions నుంచి Responses APIకి మైగ్రేట్ చేయబడ్డాయి (`client.responses.create(input=..., store=False)`, `resp.output_text`), దీనిలో `OpenAI` క్లయింట్‌ను స్థిరమైన Azure OpenAI `/openai/v1/` ఎండ్‌పాయింట్‌తో ఉపయోగించారు (కాదు `api_version`). ప్రభావితమైన నమూనాలు:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — పూర్తి function-calling మార్గదర్శకం (టూల్ స్కీమాను Responses ఫార్మాట్‌కు సరళీకరించారు; టూల్ ఫలితాలు తిరిగి `function_call_output`, `max_output_tokens`గా వస్తాయి, తదితరాలు.).
- **GitHub Models → Azure OpenAI.** GitHub Models పాతబడినదిగా ప్రకటించబడింది (మరియు విరమించబడుతోంది **జూలై 2026లో**) దీనికి Responses API మద్దతు లేదు. GitHub Models‌కు సంబంధించిన అన్ని కోడ్ మార్గాలు Azure OpenAIకి మార్చబడ్డాయి / Python మరియు .NET నమూనాలన్నింటిలో Microsoft Foundry:
  - Python: పాఠం 08 వర్క్‌ఫ్లో నోట్‌బుక్‌లు (`01`–`03`), పాఠం 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + సంబంధిత `.md` డాక్యుమెంట్లు, మరియు పాఠం 08 dotNET వర్క్‌ఫ్లో నోట్‌బుక్‌లు/`.md` (`01`–`03`) ఇప్పుడు ఉపయోగిస్తున్నాయి `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` ను `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** మునుపటి `02-semantic-kernel.ipynb` ను Azure OpenAIతో Microsoft Agent Framework ఉపయోగించేలా తిరిగి రాశారు (Responses API) గా పేరు మార్చారు `02-python-agent-framework-azure-openai.ipynb`.
- **ప్రామాణీకరించినది `FoundryChatClient` + `as_agent`.** సూచించిన README మరియు నోట్‌బుక్ కోడ్ `AzureAIProjectAgentProvider` పాఠం 01లో మరియు ఫ్రేమ్‌వర్క్ స్వంత నమూనాల్లో ఉపయోగించిన ప్రామాణిక నమూనాకు అనుగుణంగా మార్చబడింది: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` దీనితో `provider.as_agent(...)`. పాఠం 02–14లోని READMEలు, నోట్‌బుక్‌లన్నింటిలో నవీకరించబడింది (ఉదా., పాఠం 13 మెమరీ, పాఠం 14లోని అన్ని నోట్‌బుక్‌లు, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **ఉత్పత్తి పేర్లు.** ఆంగ్ల కంటెంట్ అంతటా పేరు మార్చబడింది:
  - “Azure AI Foundry” / “Azure AI Studio” → **Microsoft Foundry**
  - “Azure AI Agent Service” → **Microsoft Foundry Agent Service**
  - (మార్పులేదు: “Azure OpenAI”, “Azure AI Search”, “Azure AI Inference”, మరియు పర్యావరణ వేరియబుల్ పేర్లు.)
- **డిపెండెన్సీలు** ([requirements.txt](../../requirements.txt)):
  - స్థిరపరచబడింది `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - స్థిరపరచబడింది `openai>=1.108.1` (Responses APIకి అవసరమైన కనీస సంస్కరణకు).
  - తొలగించబడింది `azure-ai-inference` (ఇది మైగ్రేట్ చేసిన GitHub Models నమూనాలకే ఉపయోగించబడింది).
- **పర్యావరణ కాన్ఫిగరేషన్** ([.env.example](../../.env.example)): GitHub Models వేరియబుల్స్ తొలగించబడ్డాయి (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); జోడించబడ్డాయి `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`, మరియు ఐచ్ఛికంగా `AZURE_OPENAI_API_KEY`; Microsoft Foundryకి అనుగుణంగా పేర్లు నవీకరించబడ్డాయి.
- **డాక్యుమెంట్లు** — నవీకరించబడింది [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md), మరియు [STUDY_GUIDE.md](./STUDY_GUIDE.md) పైన పేర్కొన్న వాటి కోసం (సెటప్ పర్యావరణ వేరియబుల్స్, ధృవీకరణ కోడ్, ప్రొవైడర్ మార్గదర్శకం, పేర్లు).

### తొలగించినవి

- సెటప్ డాక్యుమెంట్ల నుంచి GitHub Models ఆన్‌బోర్డింగ్ దశలు మరియు పర్యావరణ వేరియబుల్స్ (వీటి స్థానంలో Azure OpenAI వచ్చింది / Microsoft Foundry).

### భద్రత / గోప్యత (పబ్లిక్ షేరింగ్ శుభ్రపరిచే చర్య)

- నిజమైన **Azure సబ్‌స్క్రిప్షన్ ID**, రిసోర్స్ గ్రూప్ / రిసోర్స్ పేర్లు, Bing కనెక్షన్ IDతో పాటు డెవలపర్‌కి చెందిన **స్థానిక ఫైల్ మార్గాలు మరియు వినియోగదారు పేర్లు**, కిందివాటిలో బహిర్గతమైన Jupyter నోట్‌బుక్ అమలు ఫలితాలను తొలగించారు:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- ట్రాక్ చేయబడిన ఆంగ్ల కంటెంట్‌లో API కీలు, టోకెన్‌లు, సబ్‌స్క్రిప్షన్ IDలు లేదా వ్యక్తిగత మార్గాలు మిగల్లేదని ధృవీకరించారు (మిగిలి ఉన్న `GITHUB_TOKEN` సూచనలు వర్క్‌ఫ్లోలలోని GitHub Actions టోకెన్ మరియు పాఠం 11 సెటప్‌లోని GitHub MCP సర్వర్ PAT మాత్రమే — రెండూ సముచితమైనవి, GitHub Models‌తో సంబంధం లేనివి).

### గమనికలు మరియు తెలిసిన పరిమితులు

- **అమలు చేయలేదు/కంపైల్ చేయలేదు.** ఇవి API పేర్ల సరైన వినియోగాన్ని/అనుగుణంగా నవీకరించిన విద్యా నమూనాలు; ప్రత్యక్ష Azure వనరులపై వీటిని అమలు చేయలేదు, అలాగే ఈ వాతావరణంలో .NET నమూనాలను కంపైల్ చేయలేదు. మీ స్వంత Microsoft Foundry / Azure OpenAI డిప్లాయ్‌మెంట్‌తో ధృవీకరించండి.
- **మోడల్ డిప్లాయ్‌మెంట్ Responses APIకి మద్దతివ్వాలి.** ఇలాంటిదాన్ని ఉపయోగించండి `gpt-4.1-mini`, `gpt-4.1`, లేదా `gpt-5.x` మోడల్. పాత మోడళ్లు Responses యొక్క ప్రాథమిక కార్యాచరణకు మద్దతిస్తాయి, కానీ ప్రతి ఫీచర్‌కూ కాదు.
- **ఏజెంట్ ఫ్రేమ్‌వర్క్ సంస్కరణ.** నమూనాలు తాజా MAFని లక్ష్యంగా చేసుకుంటాయి (`>=1.10.0`). ఏజెంట్‌ను సృష్టించడానికి ప్రామాణిక పిలుపు `client.as_agent(...)`; ఫ్రేమ్‌వర్క్ ప్రచురించిన డాక్యుమెంట్లు మరియు ఇన్‌స్టాల్ చేసిన బిల్డ్‌తో APIలను ధృవీకరించారు. మీరు వేరే సంస్కరణను నిర్దిష్టంగా ఉపయోగిస్తే, మెథడ్ అందుబాటులో ఉందో లేదో నిర్ధారించండి (`as_agent` తో పోలిస్తే `create_agent`).
- **పాఠం 08 వర్క్‌ఫ్లో నోట్‌బుక్ 04** ఉద్దేశపూర్వకంగా అలాగే ఉంచుతుంది `AzureAIAgentClient` (ను `agent-framework-azure-ai`) ఎందుకంటే ఇది Microsoft Foundry Agent Service హోస్ట్ చేసిన టూల్స్‌ను ఉపయోగిస్తుంది (Bing grounding, code interpreter); ఇది ఇప్పటికే Responses ఆధారితమైనది.
- **..NET డిఫాల్ట్ డిప్లాయ్‌మెంట్.** పాఠం 08లోని రెండు dotNET వర్క్‌ఫ్లో నమూనాలు గతంలో నిర్దిష్ట మోడల్‌ను కోడ్‌లో స్థిరంగా పేర్కొన్నాయి; ఇప్పుడు అవి డిఫాల్ట్‌గా `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`)ను ఉపయోగిస్తాయి. ఒక నమూనాకు మల్టీమోడల్/విజన్ ఇన్‌పుట్ అవసరమైతే, సెట్ చేయండి `AZURE_OPENAI_DEPLOYMENT` ను అనుకూలమైన మోడల్‌కు.
- **Foundry Local** OpenAI-అనుకూలమైన **Chat Completions** ఎండ్‌పాయింట్‌ను అందిస్తుంది, స్థానిక అభివృద్ధి కోసం ఉద్దేశించబడింది; పూర్తి Responses API ఫీచర్‌ల కోసం Azure OpenAIని ఉపయోగించండి / Microsoft Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->