# మార్పుల చిట్టా

లోని **ప్రారంభకుల కోసం AI ఏజెంట్లు** కోర్సులోని ముఖ్యమైన మార్పులన్నీ ఈ ఫైల్‌లో నమోదు చేయబడ్డాయి.

## [Released] — 2026-12-07

### జోడించబడింది

- **వ్యక్తిగత ఖాతాతో Azure సైన్-ఇన్ మార్గదర్శకం** లో [కోర్సు సెటప్](./00-course-setup/README.md), టెనెంట్ ఎంపిక, ఐచ్ఛిక టెనెంట్ పిన్నింగ్, Foundry ప్రాజెక్ట్ యాక్సెస్, సెటప్ ధృవీకరణ, అలాగే ప్రామాణీకరణ సమస్యల పరిష్కారం సహా.
- **నడపగల Foundry ప్రాంప్ట్-ఏజెంట్ మరియు Copilot హార్నెస్ ఉదాహరణలు** పాఠం 02లో, ప్రాంప్ట్, హోస్ట్ చేసిన, ఇతర Microsoft ఏజెంట్ రకాల మధ్య పోలిక మార్గదర్శకంతో పాటు.
- **ఐచ్ఛిక రిమోట్ A2A ఆధారితాలు** లో [పాఠం 11](./11-agentic-protocols/README.md)లో చేర్చబడ్డాయి; దాని వర్క్‌ఫ్లో నోట్‌బుక్ ప్రాసెస్‌లోనే జరిగే సహకారాన్ని చూపుతున్నందున, ఇవి డిఫాల్ట్ కోర్సు ఇన్‌స్టాలేషన్‌కు వేరుగా ఉంచబడ్డాయి.
- **పాఠం 08లోని సమాంతర ప్రయాణ ఉదాహరణ సరిదిద్దబడింది** దీంతో ప్లానర్ స్వతంత్రంగా పని చేస్తుంది, స్ట్రీమ్ అయ్యే ప్రతి సమాధానానికి దాన్ని అమలు చేసిన ఎగ్జిక్యూటర్ ID లేబుల్‌గా ఉంటుంది, అలాగే గైడ్ నోట్‌బుక్‌లోని ఫ్యాన్-అవుట్ గ్రాఫ్‌కు సరిపోతుంది మరియు వరుస ఆధారితాన్ని ఎప్పుడు ఉపయోగించాలో వివరిస్తుంది.

### మార్చబడింది

- **కోర్సు అవలోకనం మరియు అభ్యాస మార్గదర్శకం నవీకరించబడ్డాయి** ప్రధాన README మరియు [అధ్యయన మార్గదర్శి](./STUDY_GUIDE.md)లో; Foundry, నేరుగా Azure OpenAI, స్థానిక ప్రొవైడర్ మార్గాలను స్పష్టం చేసి, పాఠాల ముందస్తు అవసరాలకు లింక్‌లు జోడించబడ్డాయి.
- **Foundry ఆధారిత Python Agent Framework నోట్‌బుక్‌ల ప్రామాణీకరణ ఏకరీకృతం చేయబడింది** ఐచ్ఛిక టెనెంట్ లక్ష్యీకరణ, ఉపయోగకరమైన ప్రీ-ఫ్లైట్ తనిఖీలతో Azure CLI ఆధారాలను ఉపయోగించేలా. ప్రత్యక్ష Azure సెట్టింగ్‌లు లేదా ఆధారాలు చేర్చబడలేదు.
- **డిఫాల్ట్ SDK డిపెండెన్సీ పిన్‌లు నవీకరించబడ్డాయి** మరియు ఐచ్ఛిక A2A అడాప్టర్, SDKలను వేరుగా వివరించారు `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **పాఠం 11 MCP సర్వర్ MCP SDK 2.xకు మార్చబడింది `MCPServer` API**, దాని నేరుగా ఉపయోగించే క్లయింట్‌ను నవీకరించారు `streamable_http_client`కోసం, అలాగే Chainlit డెమో MCP 1.x డిపెండెన్సీల సముదాయాన్ని వేరుగా ఉంచారు. ప్రోటోకాల్ నమూనా, పాతబడిన సర్వర్-ప్రారంభిత శాంప్లింగ్ లేదా లాగింగ్ నోటిఫికేషన్‌లు లేకుండా, ప్రోగ్రెస్ మరియు ఎలిసిటేషన్‌ను చూపిస్తుంది.
- **స్మోక్-టెస్ట్ ఆథరైజేషన్ మార్గదర్శకం సరిదిద్దబడింది** వర్క్‌లోడ్ ఐడెంటిటీకి డెవలపర్‌కి ఉన్న Foundry User పాత్రకు బదులుగా Foundry Agent Consumer పాత్రను ఉపయోగించేలా.

### ధృవీకరణ మరియు పరిమితులు

- ప్రస్తుత రూట్, వేరుచేసిన Chainlit డిపెండెన్సీ సముదాయాలు విజయవంతంగా పరిష్కరించబడ్డాయి; ఉపయోగించినవి `pip install --dry-run`; ప్రచురిత ప్యాకేజీ సూచికలు, పిన్ చేసిన Agent Framework, Azure, MCP సంచికలు తాజావని నిర్ధారించాయి.
- ఆరు MCP ఈవెంట్-స్టోర్ పరీక్షలు ఉత్తీర్ణమయ్యాయి. MCP SDK 2.3.0లోని లూప్‌బ్యాక్ ఇంటిగ్రేషన్ రన్ టూల్‌లను జాబితా చేసింది, ఎలిసిటేషన్‌ను స్వీకరించింది, మూడు సర్వర్ టూల్‌లనూ నడిపింది, ప్రోగ్రెస్ కాల్‌బ్యాక్‌లను అందుకుంది; స్థానిక పరీక్ష ఏజెంట్‌లను ఉపయోగించి Agent Framework Core 1.26.0లో సమాంతర ప్రయాణ గ్రాఫ్ కూడా ఉత్తీర్ణమైంది.
- మునుపటి ప్రత్యక్ష ధృవీకరణలో పది ప్రధాన Python Agent Framework నోట్‌బుక్‌లు, పాఠం 02 ప్రాంప్ట్-ఏజెంట్ మరియు హార్నెస్ ఉదాహరణలు ఉన్నాయి; ఐదు నిర్దిష్ట ప్రామాణీకరణ పరీక్షలు కూడా ఉత్తీర్ణమయ్యాయి. ఇది ప్రస్తుత డిపెండెన్సీ నవీకరణకు ముందటిది; ప్రస్తుత పిన్‌లతో ప్రతి నోట్‌బుక్ ఉత్తీర్ణమవుతుందని నిర్ధారించదు.
- ఐచ్ఛిక A2A ప్యాకేజీ జంట డిపెండెన్సీ తనిఖీలు, స్థానిక క్లయింట్ నిర్మాణ పరీక్షల్లో ఉత్తీర్ణమైంది. రిమోట్ A2A పరస్పర అనుకూలత పరీక్షించబడలేదు.
- వ్యక్తిగత ఖాతా సైన్-ఇన్, హోస్ట్ చేసిన Foundry అమలు, Azure ఆధారిత నోట్‌బుక్ రన్‌లు, పాఠం 08 Bing కనెక్షన్ వర్క్‌ఫ్లో, హోస్ట్ చేసిన ఏజెంట్ డిప్లాయ్‌మెంట్ ప్రత్యక్షంగా పరీక్షించబడలేదు; పాఠం 08 వర్క్‌ఫ్లోను స్థానిక పరీక్ష ఏజెంట్‌లతో పరీక్షించారు.
- ప్రత్యక్ష ప్రాజెక్ట్ సెట్టింగ్‌లు లేదా ఆధారాలు జోడించలేదు; అనువాద ఫైళ్లను మార్చలేదు.

## [Released] — 2026-12-02

### జోడించబడింది

- **Microsoft ఏజెంట్ రకాల అవలోకనం** లో [పాఠం 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): Microsoft 365 Copilot డిక్లరేటివ్/కస్టమ్ ఇంజిన్ ఏజెంట్‌లు, Microsoft Foundry ప్రాంప్ట్, వాయిస్-ఆధారిత ప్రాంప్ట్, హోస్ట్ చేసిన ఏజెంట్‌లు; Microsoft Copilot హార్నెస్ (ప్రివ్యూ) రన్‌టైమ్ మార్గదర్శకం; ఎంపిక మార్గదర్శి మరియు మూడు జ్ఞాన-తనిఖీ ప్రశ్నలు.
- **పరస్పర లింక్‌లు** నుంచి [పాఠం 01](./01-intro-to-ai-agents/README.md), [పాఠం 14](./14-microsoft-agent-framework/README.md)మరియు [పాఠం 16](./16-deploying-scalable-agents/README.md)నుంచి; అలాగే పాఠాలు 12, 13లోని కాంటెక్స్ట్ ఇంజినీరింగ్, మెమరీకి లింక్‌లు.

### మార్చబడింది

- **పాఠం 02లోని సర్వీస్ మార్గదర్శకం** ఇప్పుడు Microsoft Foundry Agent Serviceను ఉపయోగిస్తుంది (గతంలో Azure AI Agent Service); సాధారణంగా వర్తిస్తుందని చెప్పిన పబ్లిక్ ప్రివ్యూ ప్రకటనను తొలగించి, కోర్సులోని V2 స్టాక్‌ను పాత thread/run SDK ఉదాహరణల నుంచి వేరు చేసి, ప్రస్తుత డాక్యుమెంటేషన్‌కు లింక్ చేస్తుంది.
- **పాఠం 16 హోస్టింగ్ మార్గదర్శకం** ఇప్పుడు హోస్ట్ చేసిన ఏజెంట్‌లో ఆర్కెస్ట్రేషన్‌ను మనమే నిర్వహించడానికీ, ప్రాంప్ట్ ఏజెంట్‌లో Foundry నిర్వహించే ఆర్కెస్ట్రేషన్‌కీ మధ్య తేడాను వివరిస్తుంది. Microsoft Copilot హార్నెస్ ప్రివ్యూను ప్రొడక్షన్ వర్క్‌లోడ్‌ల కోసం సిఫారసు చేయము.
- **ప్రస్తుత మూలాల ఆధారంగా చేసిన సవరణల్లో** మద్దతు ఉన్న Microsoft 365 డిక్లరేటివ్-ఏజెంట్ సందర్భాల కోసం సిఫారసు చేసిన ప్రో-కోడ్ మార్గంగా Work IQ Dev Toolsను చేర్చడం, అలాగే ప్రామాణిక-హార్నెస్ ఏజెంట్ నుంచి హార్నెస్-ఆధారిత ఏజెంట్‌ను సృష్టించే Copilot Studio ఎంపికను చేర్చడం ఉన్నాయి.

### గమనికలు మరియు తెలిసిన పరిమితులు

- Foundry డిక్లరేటివ్ వర్క్‌ఫ్లోలు (ప్రివ్యూ) విరమించబడ్డాయి: **1 డిసెంబర్ 2026**; అవలోకనం Microsoft Agent Framework కోడ్-ఆధారిత ఆర్కెస్ట్రేషన్, మైగ్రేషన్ మార్గదర్శకాలకు సూచిస్తుంది.
- మూలాలను తనిఖీ చేసిన తేదీ: **2 డిసెంబర్ 2026**. కోడ్ నమూనాలు, నోట్‌బుక్‌లు, డిపెండెన్సీలు, CIలో మార్పులేదు. మెర్జ్ తర్వాత అనువాదాలు, అనువదించిన చిత్రాలను Co-op Translatorకు వదిలేశాం.

## [Released] — 2026-07-14

ఈ విడుదల, ఇటీవలే పాతబడిన రెండు మోడళ్ల వినియోగాన్ని కోర్సు నుంచి తొలగిస్తుంది, మిగిలిన పాఠాల నోట్‌బుక్‌లను స్థిరమైన Microsoft Agent Framework APIకు మారుస్తుంది, ప్రత్యక్ష Microsoft Foundry డిప్లాయ్‌మెంట్‌తో Python నోట్‌బుక్‌లను ధృవీకరిస్తుంది.

### మార్చబడింది

- **పాతబడిన మోడళ్ల వినియోగం నిలిపివేయబడింది (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** రెండూ `gpt-4.1` మరియు `gpt-4.1-mini` ఇప్పుడు పాతబడినవిగా ప్రకటించబడ్డాయి (ప్రకటించిన విరమణ తేదీ **14 అక్టోబర్ 2026**). కోర్సులోని ప్రతి సూచనను భర్తీ చేశారు (డాక్స్, `.env.example`, Python/.NET నోట్‌బుక్‌లు, నమూనాలు) పాతబడని దానితో `gpt-5-mini`. పాఠం 16లోని మోడల్-రూటింగ్ ఉదాహరణ చిన్న/పెద్ద తేడాను ఉపయోగిస్తూ అలాగే ఉంచుతుంది `gpt-5-nano` (చిన్న) మరియు `gpt-5-mini` (పెద్ద). విక్రేతతో పాటు వచ్చిన మూడవ పక్ష ఫైళ్లు ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), చారిత్రక GitHub Models టెక్స్ట్, `azure-openai-to-responses` సామర్థ్య గమనికలు ఉద్దేశపూర్వకంగా అలాగే ఉంచబడ్డాయి.
- **పాఠం 14 హ్యాండ్ఆఫ్ నోట్‌బుక్ స్థిరమైన APIకు మార్చబడింది.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) ఇప్పుడు ఉపయోగిస్తుంది `agent_framework.orchestrations.HandoffBuilder` తో `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`ఆధారిత స్ట్రీమింగ్, అలాగే `FoundryChatClient` (తొలగించబడిన 1.0కు ముందు నాటి `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` సింబల్స్ స్థానంలో).
- **పాఠం 14లోని హ్యూమన్-ఇన్-ది-లూప్ నోట్‌బుక్ స్థిరమైన APIకు మార్చబడింది.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) ఇప్పుడు దీని ద్వారా పాజ్ అవుతుంది `ctx.request_info(...)` + `@response_handler` (తొలగించబడిన `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`)స్థానంలో, `WorkflowBuilder(start_executor=..., output_executors=[...])`ద్వారా స్ట్రక్చర్డ్ అవుట్‌పుట్‌ను నడిపిస్తుంది `default_options={"response_format": ...}`మరియు నోట్‌బుక్‌ను పర్యవేక్షణ లేకుండా నడిపించేందుకు స్క్రిప్ట్ చేసిన సమాధానాన్ని ఉపయోగిస్తుంది (నిరోధించే `input()`).
- **పర్యావరణ కాన్ఫిగరేషన్** ([.env.example](../../.env.example))లో: మోడల్ డిప్లాయ్‌మెంట్ పేర్లు మార్చబడ్డాయి `gpt-5-mini`; జోడించబడింది `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (పాఠం 16 రూటింగ్) మరియు ఇంతకుముందు లేని `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (పాఠం 15 బ్రౌజర్ వినియోగం).
- **డిపెండెన్సీలు** ([requirements.txt](../../requirements.txt))లో: పిన్ చేశారు `agent-framework`, `agent-framework-foundry`, మరియు `agent-framework-openai` కు `~=1.10.0` స్థిరంగా సరిపోలే, ధృవీకరించిన సముదాయం కోసం (1.11.0లో ఈ పాఠాలు ఉపయోగించే భాగాలకు ప్రయోగాత్మకంగా బ్రేకింగ్ మార్పులు ఉన్నాయి).

### గమనికలు మరియు తెలిసిన పరిమితులు

- **ప్రత్యక్ష Microsoft Foundryతో ధృవీకరించబడింది.** Python నోట్‌బుక్‌లను హెడ్‌లెస్‌గా అమలు చేశారు; ఉపయోగించినది `nbconvert` తో, Microsoft Foundry ప్రాజెక్ట్‌పై `gpt-5-mini` (మరియు `gpt-5-nano` పాఠం 16 రూటింగ్ కోసం). మీ స్వంత ప్రాజెక్ట్‌లో సమానమైన, పాతబడని మోడళ్లను డిప్లాయ్ చేయండి; నోట్‌బుక్‌లు డిప్లాయ్‌మెంట్ పేరును ఇక్కడి నుంచి చదువుతాయి `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **కొన్ని పాఠాలకు ఇంకా అదనపు వనరులు అవసరం.** పాఠం 05కు Azure AI Search అవసరం; పాఠం 08 Bing గ్రౌండింగ్ వర్క్‌ఫ్లోకు (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) Bing కనెక్షన్, Microsoft Foundry Agent Service హోస్ట్ చేసిన టూల్‌లు అవసరం; పాఠం 13కు (Cognee) మరియు పాఠం 17కు (Foundry Local) వాటి స్వంత రన్‌టైమ్‌లు అవసరం.

## [Released] — 2026-07-13

ఈ విడుదల, డిప్లాయ్‌మెంట్ ప్రయాణాన్ని పూర్తి చేసే రెండు కొత్త పాఠాలను జోడిస్తుంది — ఏజెంట్‌లను Microsoft Foundry వరకు విస్తరించడం, ఒకే వర్క్‌స్టేషన్‌ వరకు కుదించడం — అలాగే స్మోక్-టెస్ట్ పైప్‌లైన్, నవీకరించిన కోర్సు నావిగేషన్, కొత్త అభ్యాసకుల నైపుణ్యాలు, తాజా బ్రాండింగ్‌ను అందిస్తుంది.

### జోడించబడింది

- **పాఠం 16 — Microsoft Foundryతో విస్తరించగల ఏజెంట్‌లను డిప్లాయ్ చేయడం.** కొత్త పాఠం [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) మరియు నడపగల నోట్‌బుక్ [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) ప్రొడక్షన్ కస్టమర్-సపోర్ట్ ఏజెంట్‌ను రూపొందించడం (టూల్‌లు, RAG, మెమరీ, మోడల్ రూటింగ్, ప్రతిస్పందన క్యాషింగ్, మానవ ఆమోదం, మూల్యాంకన గేట్, OpenTelemetry ట్రేసింగ్)తో పాటు అభివృద్ధి,/డిప్లాయ్‌మెంట్/రన్‌టైమ్ Mermaid రేఖాచిత్రాలు, జ్ఞాన తనిఖీ, అసైన్‌మెంట్, ఛాలెంజ్.
- **పాఠం 17 — Foundry Local, Qwenతో స్థానిక AI ఏజెంట్‌లను సృష్టించడం.** కొత్త పాఠం [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) మరియు నోట్‌బుక్ [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) పరికరంలోనే పూర్తిగా నడిచే ఇంజినీరింగ్ అసిస్టెంట్‌ను రూపొందించడం (Foundry Local ద్వారా Qwen ఫంక్షన్ కాలింగ్, శాండ్‌బాక్స్ చేసిన ఫైల్ టూల్‌లు, Chromaతో స్థానిక RAG, ఐచ్ఛిక స్థానిక MCP)తో పాటు, స్థానికంగా మాత్రమే ఉండే / స్థానిక-RAG / టూల్-కాలింగ్ రేఖాచిత్రాలు, జ్ఞాన తనిఖీ, అసైన్‌మెంట్, ఛాలెంజ్.
- **స్మోక్-టెస్ట్ పైప్‌లైన్.** కొత్త [AI స్మోక్ టెస్ట్](https://github.com/marketplace/actions/ai-smoke-test) వర్క్‌ఫ్లో [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) అలాగే, పాఠం 01, 04, 05, 16లో డిప్లాయ్ చేయగల ఏజెంట్‌ల కోసం ఒక్కో పాఠానికి కాటలాగ్‌లు [tests/](./tests/README.md) లో; ప్రతి కాటలాగ్‌ను దాని పాఠం, హోస్ట్ చేసిన ఏజెంట్ పేరుతో అనుసంధానించే సూచిక READMEతో. పాఠం 16లో “స్మోక్ టెస్ట్‌లతో డిప్లాయ్ చేసిన ఏజెంట్‌ను ధృవీకరించడం” అనే విభాగం జోడించబడింది; పాఠాలు 01/04/05లో ఐచ్ఛిక స్మోక్-టెస్ట్ సూచన జోడించబడింది.
- **అభ్యాసకుల నైపుణ్యాలు.** కింద కొత్త Agent Skills `.agents/skills/`: [డిప్లాయ్ చేయగల ఏజెంట్‌లను విస్తరించడం](./.agents/skills/deploying-scalable-agents/SKILL.md), [స్థానిక AI ఏజెంట్‌లు](./.agents/skills/local-ai-agents/SKILL.md) (పాఠం 16, 17 మార్గదర్శకాలను ప్యాకేజీ చేయడం)మరియు [కోర్సు నమూనాలను పరీక్షించడం](./.agents/skills/testing-course-samples/SKILL.md) (ప్రత్యక్ష Microsoft Foundryతో నోట్‌బుక్ నమూనాలను ఎలా ధృవీకరించాలో / Azure OpenAI సెటప్).
- **నోట్‌బుక్ ధృవీకరణ రన్నర్.** కొత్త [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) ప్రతి Python నోట్‌బుక్‌ను హెడ్‌లెస్‌గా అమలు చేసి `nbconvert` PASS/FAIL పట్టికను ముద్రిస్తుంది (తో పాటు `results.json`). ఇది రిపో రూట్, Pythonను ఆటోమేటిక్‌గా గుర్తించి, కోర్సుకు చెందని నోట్‌బుక్‌లను మినహాయిస్తుంది (`.venv`, `site-packages`, `translations`, Skill టెంప్లేట్ ఆస్తులు) మరియు `.NET` డిఫాల్ట్‌గా నోట్‌బుక్‌లను; అలాగే మద్దతు ఇస్తుంది `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, మరియు `-Python`.
- **కోర్సు నావిగేషన్.** పాఠం 11–15కు మునుపటి/తదుపరి పాఠం లింక్‌లను జోడించారు (గతంలో లేనివి) దీంతో మొత్తం కోర్సు రెండు దిశల్లోనూ 00 → 18 క్రమంలో అనుసంధానమవుతుంది.
- **కొత్త థంబ్‌నెయిల్‌లు.** పాఠాలు 16, 17 కోసం పాఠం థంబ్‌నెయిల్‌లు, అలాగే నవీకరించిన రిపాజిటరీ సోషల్ చిత్రం [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (ఇప్పుడు రెండు కొత్త పాఠాలను ప్రచారం చేస్తోంది; దాని `aka.ms/ai-agents-beginners` URL).
- **డిపెండెన్సీలు** ([requirements.txt](../../requirements.txt))కు జోడించబడింది `foundry-local-sdk` మరియు `chromadb` పాఠం 17 కోసం.

### మార్చబడింది

- **ప్రధాన [README.md](./README.md)** పాఠాల పట్టిక: పాఠాలు 16, 17 ఇప్పుడు వాటి కంటెంట్‌కు లింక్ చేస్తాయి (గతంలో “త్వరలో వస్తుంది” అని ఉన్నవి); రిపాజిటరీ చిత్రం నవీకరించి `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: పాఠాల వారీ మార్గదర్శి, అభ్యాస మార్గాల్లో పాఠాలు 16, 17 జోడించబడ్డాయి; అలాగే “డిప్లాయ్ చేసిన ఏజెంట్‌లను స్మోక్ టెస్ట్‌లతో ధృవీకరించడం” అనే విభాగం జోడించబడింది.
- **[AGENTS.md](./AGENTS.md)**: పాఠాల సంఖ్యను నవీకరించారు/వివరణ (00–18), స్మోక్-టెస్టింగ్ ధృవీకరణ విభాగం, పాఠం 16/17 నమూనా పేర్ల ఉదాహరణలు జోడించారు.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "మునుపటి పాఠం” ఇప్పుడు పాఠం 17కు సూచిస్తుంది (గతంలో పాఠం 15కు సూచించేది), దీంతో క్రమం పూర్తయింది.
- **నిరుపయోగం కాని మోడళ్లకు మోడల్ సూచనలను ప్రామాణీకరించారు.** అన్ని `gpt-4o` / `gpt-4o-mini` కోర్సు అంతటా ఉన్న సూచనలను (డాక్యుమెంట్లు, `.env.example`, Python/.NET నోట్‌బుక్‌లు మరియు నమూనాలు) తో `gpt-4.1-mini` — `gpt-4o` (అన్ని వెర్షన్‌లు) 2026లో నిలిపివేయబడుతోంది. పాఠం 16లోని మోడల్-రూటింగ్ ఉదాహరణలో చిన్న/పెద్ద వ్యత్యాసాన్ని ఉపయోగించి `gpt-4.1-mini` (చిన్న) మరియు `gpt-4.1` (పెద్ద). Python నోట్‌బుక్‌లు ఇప్పుడు మోడల్ పేరును హార్డ్‌కోడ్ చేయడానికి బదులుగా ఎన్విరాన్‌మెంట్ వేరియబుల్స్ నుంచి మోడల్‌ను ఎంచుకుంటాయి (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) .

### గమనికలు మరియు తెలిసిన పరిమితులు

- **అనుమతుల స్మోక్-టెస్ట్.** Azure OIDC సీక్రెట్‌లను కాన్ఫిగర్ చేయండి (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) మరియు వర్క్‌లోడ్ ఐడెంటిటీకి ఈ పాత్రను కేటాయించండి **Foundry Agent Consumer** ప్రతి లక్ష్య ఏజెంట్‌పై, లేదా అనేక ఏజెంట్‌లను పరీక్షిస్తున్నప్పుడు ప్రాజెక్ట్ స్థాయిలో. వర్క్‌ఫ్లో ఐడెంటిటీకి డెవలపర్‌ది అవసరం లేదు **Foundry User** పాత్రను చూడండి [పరీక్షల/README.md](./tests/README.md).
- **పాఠం 17 స్థానికంగా మాత్రమే నడుస్తుంది.** దీనికి Foundry Responses ఎండ్‌పాయింట్ లేదు, కాబట్టి స్మోక్-టెస్ట్ చర్య వర్తించదు; మీ వర్క్‌స్టేషన్‌లో నోట్‌బుక్‌ను నడిపి దీన్ని ధ్రువీకరించండి.

## [Released] — 2026-07-06

ఈ విడుదల కోర్సును **Azure OpenAI Responses API**, ఉత్పత్తి పేర్లను ప్రామాణీకరించి **Microsoft Foundry** మరియు **Microsoft Agent Framework (MAF)**, కు మార్చుతుంది, GitHub Models‌ను నిలిపివేస్తుంది, SDK వెర్షన్‌లను నవీకరిస్తుంది, అలాగే స్థానిక మోడళ్లు మరియు ఇతర ఫ్రేమ్‌వర్క్‌లను Foundryలో హోస్ట్ చేయడం గురించి కొత్త కంటెంట్‌ను జోడిస్తుంది.

### జోడించినవి

- **మైగ్రేషన్ స్కిల్** — ఇన్‌స్టాల్ చేసిన [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (నుంచి [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) లో `.agents/skills/`, దాని రిఫరెన్స్‌లు మరియు స్కానర్ స్క్రిప్ట్‌తో సహా.
- **Foundry Local (పరికరంలోనే మోడళ్లను నడపడం)** — కొత్త “ప్రత్యామ్నాయ ప్రొవైడర్: Foundry Local” విభాగం [00-course-setup/README.md](./00-course-setup/README.md) ఇన్‌స్టాలేషన్‌ను వివరిస్తూ (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`మరియు Microsoft Agent Framework ద్వారా దీనికి అనుసంధానించే విధానాన్ని `FoundryLocalManager` తో `OpenAIChatClient`.
- **Microsoft Foundryలో LangChain / LangGraph ఏజెంట్‌లను హోస్ట్ చేయడం** — కొత్త విభాగం [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) అలాగే అమలు చేయగల నమూనా [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) ను ఉపయోగిస్తూ `langchain-azure-ai[hosting]` మరియు `ResponsesHostServer` (ను `/responses` ప్రోటోకాల్)ఆధారంగా [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — కొత్త “నిజ జీవిత ఉదాహరణ: Microsoft Project Opal” విభాగం [15-browser-use/README.md](./15-browser-use/README.md) Opal‌ను ఎంటర్‌ప్రైజ్ కంప్యూటర్-యూజ్ ఏజెంట్‌గా చూపిస్తూ, కోర్సు భావనలకు అనుసంధానించడం (మానవ ప్రమేయం, నమ్మకం/భద్రత, ప్రణాళిక, Skills).
- **పాఠం 02లో రెండవ Python నమూనా** — జోడించినది [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (“మార్చినవి” చూడండి — మునుపటి Semantic Kernel నోట్‌బుక్ నుంచి మైగ్రేట్ చేయబడింది) మరియు పాఠం READMEలో దానికి లింక్ జోడించబడింది.
- **మోడళ్లు మరియు ప్రొవైడర్లు** విభాగం జోడించబడింది [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### మార్చినవి

- **Chat Completions → Responses API (Python).** మోడల్‌ను నేరుగా పిలిచే నమూనాలు Chat Completions నుంచి Responses APIకి మైగ్రేట్ చేయబడ్డాయి (`client.responses.create(input=..., store=False)`, `resp.output_text`), దీనిలో `OpenAI` క్లయింట్‌తో స్థిరమైన Azure OpenAI `/openai/v1/` ఎండ్‌పాయింట్‌ను (లేదు `api_version`). ప్రభావిత నమూనాలు:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — పూర్తి ఫంక్షన్-కాలింగ్ మార్గదర్శి (టూల్ స్కీమాను Responses ఫార్మాట్‌కు సరళీకరించారు, టూల్ ఫలితాలు ఇలా తిరిగి ఇవ్వబడతాయి `function_call_output`, `max_output_tokens`, మొదలైనవి.).
- **GitHub Models → Azure OpenAI.** GitHub Models నిలిపివేయబడుతోంది (దీనిని నిలిపివేస్తున్నారు **జూలై 2026లో**) మరియు Responses APIకి మద్దతు ఇవ్వదు. GitHub Models‌కు సంబంధించిన అన్ని కోడ్ మార్గాలు Azure OpenAIకి మార్చబడ్డాయి / Python మరియు .NET నమూనాలన్నింటిలో Microsoft Foundry:
  - Python: పాఠం 08 వర్క్‌ఫ్లో నోట్‌బుక్‌లు (`01`–`03`), పాఠం 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + అనుబంధ `.md` డాక్యుమెంట్లు, అలాగే పాఠం 08లోని dotNET వర్క్‌ఫ్లో నోట్‌బుక్‌లు/`.md` (`01`–`03`) ఇప్పుడు ఉపయోగిస్తున్నాయి `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` తో `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** మునుపటి `02-semantic-kernel.ipynb` Azure OpenAIతో Microsoft Agent Framework‌ను ఉపయోగించేలా తిరిగి రాయబడింది (Responses API) మరియు పేరు మార్చబడింది `02-python-agent-framework-azure-openai.ipynb`.
- **ప్రామాణీకరించినవి `FoundryChatClient` + `as_agent`.** ప్రస్తావించిన README మరియు నోట్‌బుక్ కోడ్ `AzureAIProjectAgentProvider` పాఠం 01లో మరియు ఫ్రేమ్‌వర్క్ స్వంత నమూనాల్లో ఉపయోగించే ప్రామాణిక నమూనాకు అనుగుణంగా మార్చబడ్డాయి: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` తో `provider.as_agent(...)`. పాఠం 02–14లోని READMEలు మరియు నోట్‌బుక్‌లన్నింటిలో నవీకరించబడింది (ఉదా., పాఠం 13 మెమరీ, పాఠం 14లోని అన్ని నోట్‌బుక్‌లు, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **ఉత్పత్తి పేర్లు.** ఆంగ్ల కంటెంట్ అంతటా పేర్లు మార్చబడ్డాయి:
  - “Azure AI Foundry” / “Azure AI Studio” → **Microsoft Foundry**
  - “Azure AI Agent Service” → **Microsoft Foundry Agent Service**
  - (మార్చలేదు: “Azure OpenAI”, “Azure AI Search”, “Azure AI Inference”, అలాగే ఎన్విరాన్‌మెంట్ వేరియబుల్ పేర్లు.)
- **డిపెండెన్సీలు** ([requirements.txt](../../requirements.txt)):
  - స్థిర వెర్షన్‌కు పరిమితం చేసినవి `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - స్థిర వెర్షన్‌కు పరిమితం చేసినవి `openai>=1.108.1` (Responses APIకి అవసరమైన కనిష్ఠ వెర్షన్).
  - తొలగించినది `azure-ai-inference` (ఇది మైగ్రేట్ చేసిన GitHub Models నమూనాలకే ఉపయోగించబడింది).
- **ఎన్విరాన్‌మెంట్ కాన్ఫిగరేషన్** ([.env.example](../../.env.example)): GitHub Models వేరియబుల్స్ తొలగించబడ్డాయి (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); జోడించినవి `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`, మరియు ఐచ్ఛిక `AZURE_OPENAI_API_KEY`; Microsoft Foundry పేర్లకు అనుగుణంగా నవీకరించబడింది.
- **డాక్యుమెంట్లు** — నవీకరించినవి [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md), మరియు [STUDY_GUIDE.md](./STUDY_GUIDE.md) పైన పేర్కొన్న వాటి కోసం (సెటప్ ఎన్విరాన్‌మెంట్ వేరియబుల్స్, ధ్రువీకరణ కోడ్ స్నిపెట్, ప్రొవైడర్ మార్గదర్శకం, పేర్లు).

### తొలగించినవి

- సెటప్ డాక్యుమెంట్ల నుంచి GitHub Models ఆన్‌బోర్డింగ్ దశలు మరియు ఎన్విరాన్‌మెంట్ వేరియబుల్స్ (Azure OpenAI ద్వారా భర్తీ చేయబడినవి / Microsoft Foundry).

### భద్రత / గోప్యత (పబ్లిక్ షేరింగ్ శుభ్రపరచడం)

- నిజమైన **Azure సబ్‌స్క్రిప్షన్ ID**, రిసోర్స్ గ్రూప్ / రిసోర్స్ పేర్లు, Bing కనెక్షన్ ID, అలాగే డెవలపర్‌కు చెందిన **స్థానిక ఫైల్ పాత్‌లు మరియు యూజర్ పేర్లు**, వీటిలో లీక్ అయిన Jupyter నోట్‌బుక్ అమలు అవుట్‌పుట్‌లను తొలగించారు:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- ట్రాక్ చేయబడిన ఆంగ్ల కంటెంట్‌లో API కీలు, టోకెన్‌లు, సబ్‌స్క్రిప్షన్ IDలు లేదా వ్యక్తిగత పాత్‌లు ఏవీ మిగలలేదని ధ్రువీకరించారు (ఆ `GITHUB_TOKEN` మిగిలి ఉన్న సూచనలు వర్క్‌ఫ్లోల్లోని GitHub Actions టోకెన్ మరియు పాఠం 11 సెటప్‌లోని GitHub MCP సర్వర్ PAT — రెండూ సముచితమైనవి, GitHub Models‌కు సంబంధం లేనివి).

### గమనికలు మరియు తెలిసిన పరిమితులు

- **అమలు చేయలేదు/కంపైల్ చేయలేదు.** ఇవి API మరియు/పేర్ల ఖచ్చితత్వం కోసం నవీకరించిన విద్యా నమూనాలు; వీటిని ప్రత్యక్ష Azure రిసోర్స్‌లపై అమలు చేయలేదు, అలాగే ఈ పరిసరంలో .NET నమూనాలను కంపైల్ చేయలేదు. మీ స్వంత Microsoft Foundry / Azure OpenAI డిప్లాయ్‌మెంట్‌తో ధ్రువీకరించండి.
- **మోడల్ డిప్లాయ్‌మెంట్ Responses APIకి మద్దతు ఇవ్వాలి.** ఇలాంటి డిప్లాయ్‌మెంట్‌ను ఉపయోగించండి `gpt-4.1-mini`, `gpt-4.1`, లేదా ఒక `gpt-5.x` మోడల్‌ను. పాత మోడళ్లు Responses యొక్క ప్రధాన కార్యాచరణలకు మద్దతు ఇస్తాయి, కానీ ప్రతి ఫీచర్‌కు కాదు.
- **ఏజెంట్-ఫ్రేమ్‌వర్క్ వెర్షన్.** నమూనాలు తాజా MAFని లక్ష్యంగా చేసుకుంటాయి (`>=1.10.0`). ఏజెంట్‌ను సృష్టించడానికి ప్రామాణిక కాల్ `client.as_agent(...)`; ఫ్రేమ్‌వర్క్ ప్రచురించిన డాక్యుమెంట్లు మరియు ఇన్‌స్టాల్ చేసిన బిల్డ్‌తో APIలను ధ్రువీకరించారు. మీరు వేరే వెర్షన్‌ను నిర్దిష్టంగా ఉపయోగిస్తే, మెథడ్ అందుబాటులో ఉందో లేదో నిర్ధారించుకోండి (`as_agent` తో పోలిస్తే `create_agent`).
- **పాఠం 08 వర్క్‌ఫ్లో నోట్‌బుక్ 04** ఉద్దేశపూర్వకంగా అలాగే ఉంచుతుంది `AzureAIAgentClient` (నుంచి `agent-framework-azure-ai`) ఎందుకంటే ఇది Microsoft Foundry Agent Service హోస్ట్ చేసిన టూల్‌లను ఉపయోగిస్తుంది (Bing గ్రౌండింగ్, కోడ్ ఇంటర్‌ప్రెటర్); ఇది ఇప్పటికే Responses ఆధారంగా ఉంది.
- **..NET డిఫాల్ట్ డిప్లాయ్‌మెంట్.** పాఠం 08లోని రెండు dotNET వర్క్‌ఫ్లో నమూనాలు గతంలో నిర్దిష్ట మోడల్‌ను హార్డ్‌కోడ్ చేశాయి; ఇప్పుడు డిఫాల్ట్‌గా `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`)ఉపయోగిస్తాయి. ఒక నమూనాకు మల్టీమోడల్/విజన్ ఇన్‌పుట్ అవసరమైతే, `AZURE_OPENAI_DEPLOYMENT` ను అనువైన మోడల్‌కు సెట్ చేయండి.
- **Foundry Local** OpenAI-అనుకూలమైన **Chat Completions** ఎండ్‌పాయింట్‌ను అందిస్తుంది; ఇది స్థానిక అభివృద్ధి కోసం ఉద్దేశించబడింది. Azure OpenAIని ఉపయోగించండి / పూర్తి Responses API ఫీచర్ సెట్ కోసం Microsoft Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->