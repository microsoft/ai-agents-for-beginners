# परिवर्तन विवरण

यस **सुरुआतीहरूका लागि AI एजेन्टहरू** पाठ्यक्रमका सबै उल्लेखनीय परिवर्तनहरू यस फाइलमा दस्तावेज गरिएका छन्।

## [Released] — 2026-12-07

### थपियो

- **व्यक्तिगत खाताबाट Azure मा साइन इन गर्ने मार्गदर्शन** मा [पाठ्यक्रम सेटअप](./00-course-setup/README.md)मा, टेनन्ट चयन, वैकल्पिक टेनन्ट पिनिङ, Foundry परियोजनामा पहुँच, सेटअप प्रमाणीकरण र प्रमाणीकरण समस्या समाधानसहित।
- **चलाउन मिल्ने Foundry prompt-agent र Copilot harness उदाहरणहरू** पाठ 02 मा, prompt, hosted र Microsoft का अन्य एजेन्ट प्रकारहरूबीच तुलना गर्ने मार्गदर्शनसँगै।
- **वैकल्पिक remote A2A निर्भरताहरू** मा [पाठ 11](./11-agentic-protocols/README.md)मा, तिनलाई पूर्वनिर्धारित पाठ्यक्रम स्थापनाबाट अलग राखिएको छ, किनकि तिनको कार्यप्रवाह नोटबुकले प्रक्रियाभित्रको सहकार्य देखाउँछ।
- **पाठ 08 को एकैसाथ चल्ने यात्रा उदाहरण सच्याइयो** ताकि planner स्वतन्त्र रूपमा काम गरोस्, प्रत्येक streamed उत्तरमा यसको executor ID लेबल गरियोस्, र मार्गदर्शिका नोटबुकको fan-out graph सँग मेल खाओस् तथा क्रमिक निर्भरता कहिले प्रयोग गर्ने भनेर व्याख्या गरोस्।

### परिवर्तन गरियो

- **मुख्य README मा पाठ्यक्रमको अवलोकन र सिकाइसम्बन्धी मार्गदर्शन ताजा गरियो** र [अध्ययन मार्गदर्शिका](./STUDY_GUIDE.md)मा, Foundry, प्रत्यक्ष Azure OpenAI र स्थानीय provider का विकल्पहरू स्पष्ट पार्दै तथा पाठका पूर्वापेक्षाहरूसँग लिंक गर्दै।
- **Foundry-आधारित Python Agent Framework नोटबुकहरूको प्रमाणीकरण मानकीकृत गरियो** वैकल्पिक टेनन्ट लक्ष्यीकरण र काम लाग्ने पूर्वजाँचसहित Azure CLI प्रमाणहरूमा। कुनै पनि वास्तविक Azure सेटिङ वा प्रमाणहरू समावेश गरिएका छैनन्।
- **पूर्वनिर्धारित SDK निर्भरता संस्करणहरू अद्यावधिक गरियो** र वैकल्पिक A2A adapter तथा SDK छुट्टाछुट्टै दस्तावेज गरियो `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **पाठ 11 को MCP सर्भरलाई MCP SDK 2.x मा सारियो `MCPServer` API**, र यसको प्रत्यक्ष client ताजा गरियो `streamable_http_client`का लागि, अनि Chainlit demo को MCP 1.x निर्भरता समूहलाई अलग राखियो। प्रोटोकल नमुनाले पुरानो server-initiated sampling वा logging notifications प्रयोग नगरी progress र elicitation प्रदर्शन गर्छ।
- **smoke-test प्राधिकरणसम्बन्धी मार्गदर्शन सच्याइयो** workload identity का लागि विकासकर्ताको Foundry User भूमिकाको सट्टा Foundry Agent Consumer प्रयोग गर्न।

### प्रमाणीकरण र सीमितताहरू

- हालका root र अलग राखिएका Chainlit निर्भरता समूहहरू सफलतापूर्वक समाधान भए `pip install --dry-run`; प्रकाशित package index ले Agent Framework, Azure र MCP का pin गरिएका संस्करणहरू हालकै भएको पुष्टि गरे।
- MCP event-store का छवटा परीक्षण सफल भए। MCP SDK 2.3.0 मा गरिएको loopback एकीकरण परीक्षणले tools सूचीबद्ध गर्‍यो, elicitation स्वीकार गर्‍यो, सर्भरका तीनवटै tools चलायो र progress callbacks प्राप्त गर्‍यो; Agent Framework Core 1.26.0 मा स्थानीय परीक्षण एजेन्टहरू प्रयोग गरेर एकैसाथ चल्ने यात्रा graph पनि सफल भयो।
- अघिल्लो प्रत्यक्ष प्रमाणीकरणमा Python Agent Framework का दस मुख्य नोटबुक र पाठ 02 का prompt-agent तथा harness उदाहरणहरू समेटिएका थिए, र प्रमाणीकरणसम्बन्धी पाँच लक्षित परीक्षण सफल भएका थिए। त्यो हालको निर्भरता अद्यावधिकभन्दा अघिको हो र हालका pin हरूमा सबै नोटबुक सफल हुन्छन् भन्ने प्रमाणित गर्दैन।
- वैकल्पिक A2A package जोडीले निर्भरता जाँच र स्थानीय client निर्माणमा सफलता पायो। Remote A2A अन्तरसञ्चालनीयता परीक्षण गरिएको थिएन।
- व्यक्तिगत खाताबाट साइन इन, hosted Foundry execution, Azure-आधारित नोटबुक सञ्चालन, पाठ 08 को Bing connection workflow र hosted-agent deployment प्रत्यक्ष परीक्षण गरिएका थिएनन्; पाठ 08 को workflow स्थानीय परीक्षण एजेन्टहरूबाट चलाइएको थियो।
- कुनै वास्तविक परियोजना सेटिङ वा प्रमाणहरू थपिएका छैनन्, र अनुवाद फाइलहरू परिवर्तन गरिएका छैनन्।

## [Released] — 2026-12-02

### थपियो

- **Microsoft एजेन्ट प्रकारहरूको अवलोकन** मा [पाठ 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance)मा: Microsoft 365 Copilot declarative/custom engine agents र Microsoft Foundry prompt, voice-based prompt तथा hosted agents का लागि तुलना तालिकाहरू; Microsoft Copilot harness (preview) runtime मार्गदर्शन; विकल्प छान्ने मार्गदर्शिका र ज्ञान जाँच्ने तीन प्रश्न।
- **पारस्परिक लिंकहरू** देखि [पाठ 01](./01-intro-to-ai-agents/README.md), [पाठ 14](./14-microsoft-agent-framework/README.md)र [पाठ 16](./16-deploying-scalable-agents/README.md)सम्म, साथै पाठ 12 र 13 मा context engineering तथा memory का लिंकहरू।

### परिवर्तन गरियो

- **पाठ 02 को सेवा मार्गदर्शन** अब Microsoft Foundry Agent Service प्रयोग गर्छ (पहिले Azure AI Agent Service भनिन्थ्यो), blanket public-preview कथन हटाउँछ, पाठ्यक्रमको V2 stack र पुराना thread/run SDK उदाहरणहरूबीच भिन्नता देखाउँछ, र हालको दस्तावेजीकरणमा लिंक गर्छ।
- **पाठ 16 को hosting मार्गदर्शन** अब hosted agent मा आफ्नै orchestration व्यवस्थापन गर्नु र prompt agent मा Foundry-व्यवस्थापित orchestration प्रयोग गर्नुबीच भिन्नता देखाउँछ। Microsoft Copilot harness preview उत्पादन workload का लागि सिफारिस गरिएको छैन।
- **हालको स्रोतअनुसारका सुधारहरू** मा समर्थित Microsoft 365 declarative-agent परिदृश्यहरूका लागि सिफारिस गरिएको pro-code विकल्पका रूपमा Work IQ Dev Tools र standard-harness agent बाट harness-आधारित agent बनाउने Copilot Studio को विकल्प समावेश छन्।

### टिप्पणी र ज्ञात सीमितताहरू

- Foundry declarative workflows (preview) मा **1 डिसेम्बर 2026**; समाप्त भयो; अवलोकनले Microsoft Agent Framework को code-based orchestration र migration मार्गदर्शनतर्फ निर्देश गर्छ।
- स्रोतहरू जाँचिएको मिति **2 डिसेम्बर 2026**. Code नमुना, नोटबुक, निर्भरता र CI अपरिवर्तित छन्। अनुवाद र अनुवादित तस्बिरहरू merge पछि Co-op Translator का लागि छोडिएका छन्।

## [Released] — 2026-07-14

यस संस्करणले पाठ्यक्रमलाई भर्खरै अप्रचलित घोषित गरिएका दुईवटा model बाट हटाउँछ, बाँकी पाठका नोटबुकहरूलाई स्थिर Microsoft Agent Framework API मा सार्छ, र प्रत्यक्ष Microsoft Foundry deployment विरुद्ध Python नोटबुकहरू प्रमाणीकरण गर्छ।

### परिवर्तन गरियो

- **अप्रचलित model बाट हटाइयो (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** दुवै `gpt-4.1` र `gpt-4.1-mini` अब अप्रचलित घोषित गरिएका छन् (प्रकाशित अवकाश मिति **14 अक्टोबर 2026**)। पाठ्यक्रमका सबै सन्दर्भहरू प्रतिस्थापन गरियो (दस्तावेजहरू, `.env.example`, Python/.NET नोटबुक र नमुनाहरू) गैर-अप्रचलित `gpt-5-mini`ले। पाठ 16 को model-routing उदाहरणले सानो/र ठूलोबीचको भिन्नता देखाउन `gpt-5-nano` (सानो) र `gpt-5-mini` (ठूलो)प्रयोग गर्छ। तेस्रो पक्षबाट समावेश गरिएका फाइलहरू ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), ऐतिहासिक GitHub Models पाठ र `azure-openai-to-responses` skill का क्षमता टिप्पणीहरू जानाजानी अपरिवर्तित राखिएका छन्।
- **पाठ 14 को handoff नोटबुक स्थिर API मा सारियो.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) अब प्रयोग गर्छ `agent_framework.orchestrations.HandoffBuilder` सहित `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`-आधारित streaming, र `FoundryChatClient` (हटाइएको pre-1.0 को सट्टा `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` चिन्हहरू).
- **पाठ 14 को human-in-the-loop नोटबुक स्थिर API मा सारियो.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) अब रोक्न प्रयोग गर्छ `ctx.request_info(...)` + `@response_handler` (हटाइएको `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`)को सट्टा, यसबाट build हुन्छ `WorkflowBuilder(start_executor=..., output_executors=[...])`मार्फत structured output चलाउँछ `default_options={"response_format": ...}`र नोटबुक unattended रूपमा चलोस् भनेर scripted उत्तर प्रयोग गर्छ (अवरुद्ध गर्ने `input()`).
- **वातावरण कन्फिगरेसन** ([.env.example](../../.env.example))मा model deployment नामहरू परिवर्तन गरियो `gpt-5-mini`थपियो `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (पाठ 16 routing) र पहिले छुटेको `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (पाठ 15 browser-use).
- **निर्भरताहरू** ([requirements.txt](../../requirements.txt))pin गरियो `agent-framework`, `agent-framework-foundry`, र `agent-framework-openai` मा `~=1.10.0` सुसंगत तथा प्रमाणीकरण गरिएको समूहका लागि (1.11.0 ले यी पाठहरूले प्रयोग गर्ने सतहहरूमा प्रयोगात्मक, पछाडि-असंगत परिवर्तनहरू ल्याउँछ).

### टिप्पणी र ज्ञात सीमितताहरू

- **प्रत्यक्ष Microsoft Foundry विरुद्ध प्रमाणीकरण गरियो.** Python नोटबुकहरू headless रूपमा चलाइए `nbconvert` यस प्रयोग गरेर Microsoft Foundry परियोजनाविरुद्ध `gpt-5-mini` (र `gpt-5-nano` पाठ 16 routing का लागि)। आफ्नै परियोजनामा सोही प्रकारका गैर-अप्रचलित model deploy गर्नुहोस्; नोटबुकहरूले deployment नाम यहाँबाट पढ्छन् `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **केही पाठहरूका लागि अझै थप स्रोतहरू चाहिन्छ.** पाठ 05 का लागि Azure AI Search चाहिन्छ; पाठ 08 को Bing-grounding workflow (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) का लागि Bing connection र Microsoft Foundry Agent Service का hosted tools चाहिन्छ; पाठ 13 (Cognee) र पाठ 17 (Foundry Local) लाई आफ्नै runtime चाहिन्छ।

## [Released] — 2026-07-13

यस संस्करणले deployment यात्रालाई पूरा गर्ने दुई नयाँ पाठ थप्छ — एजेन्टहरूलाई Microsoft Foundry मा विस्तार गर्ने र एउटै workstation मा सीमित गर्ने — साथै smoke-test pipeline, ताजा पाठ्यक्रम नेभिगेसन, सिक्नेहरूका लागि नयाँ सीप र अद्यावधिक branding थप्छ।

### थपियो

- **पाठ 16 — Microsoft Foundry बाट विस्तार गर्न मिल्ने एजेन्टहरू deploy गर्ने.** नयाँ पाठ [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) र चलाउन मिल्ने नोटबुक [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) उत्पादन-स्तरको ग्राहक सहायता एजेन्ट निर्माण गर्ने (tools, RAG, memory, model routing, response caching, मानव स्वीकृति, evaluation gate र OpenTelemetry tracing सहित), विकास/deployment/runtime Mermaid diagram, ज्ञान जाँच, असाइनमेन्ट र चुनौतीसहित।
- **पाठ 17 — Foundry Local र Qwen बाट स्थानीय AI एजेन्टहरू बनाउने.** नयाँ पाठ [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) र नोटबुक [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) पूर्ण रूपमा उपकरणमै चल्ने engineering assistant निर्माण गर्ने (Foundry Local मार्फत Qwen function calling, sandbox गरिएका file tools, Chroma मार्फत स्थानीय RAG, वैकल्पिक स्थानीय MCP), स्थानीय-मात्र / स्थानीय-RAG / tool-calling diagram, ज्ञान जाँच, असाइनमेन्ट र चुनौतीसहित।
- **Smoke-test pipeline.** नयाँ [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) workflow [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) साथै प्रत्येक पाठका catalog हरू [tests/](./tests/README.md) मा, पाठ 01, 04, 05 र 16 का deploy गर्न मिल्ने एजेन्टहरूका लागि; प्रत्येक catalog लाई त्यसको पाठ र hosted-agent नामसँग जोड्ने index README सहित। पाठ 16 मा "Smoke Tests बाट Deployed Agent प्रमाणीकरण गर्ने" खण्ड थपिएको छ; पाठ 01/04/र 05 मा वैकल्पिक smoke-test सन्दर्भ थपिएको छ।
- **सिक्नेहरूका सीपहरू.** नयाँ Agent Skills यहाँ `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (पाठ 16 र 17 को मार्गदर्शनलाई package गर्ने), र [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (प्रत्यक्ष Microsoft Foundry विरुद्ध नोटबुक नमुनाहरू कसरी प्रमाणीकरण गर्ने / Azure OpenAI सेटअप).
- **नोटबुक प्रमाणीकरण runner.** नयाँ [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) जसले प्रत्येक Python नोटबुकलाई headless रूपमा चलाउँछ `nbconvert` र PASS/FAIL matrix (सहित `results.json`)। यसले repo root र Python स्वतः पत्ता लगाउँछ, पाठ्यक्रमबाहिरका नोटबुकहरू हटाउँछ (`.venv`, `site-packages`, `translations`, skill template का सामग्रीहरू) र `.NET` पूर्वनिर्धारित रूपमा नोटबुकहरू हटाउँछ, र समर्थन गर्छ `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, तथा `-Python`.
- **पाठ्यक्रम नेभिगेसन.** पाठ 11–15 का लागि अघिल्लो/र अर्को पाठका लिंकहरू थपियो (पहिले छुटेका) ताकि दुवैतर्फबाट पूरा पाठ्यक्रम 00 → 18 सम्म जोडियोस्।
- **नयाँ thumbnail हरू.** पाठ 16 र 17 का पाठ thumbnail, साथै ताजा बनाइएको repository सामाजिक तस्बिर [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (अब दुई नयाँ पाठको प्रचार गर्छ र `aka.ms/ai-agents-beginners` URL).
- **निर्भरताहरू** ([requirements.txt](../../requirements.txt))थपियो `foundry-local-sdk` र `chromadb` पाठ 17 का लागि।

### परिवर्तन गरियो

- **मुख्य [README.md](./README.md)** को पाठ तालिका: पाठ 16 र 17 अब तिनका सामग्रीमा लिंक गर्छन् (पहिले "चाँडै आउँदैछ" लेखिएको थियो); repository तस्बिरको संस्करण बढाएर `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: मा पाठअनुसारको मार्गदर्शिका र सिकाइका बाटोहरूमा पाठ 16 र 17 थपिए, साथै "Deployed Agent हरूलाई Smoke Tests बाट प्रमाणीकरण गर्ने" खण्ड थपियो।
- **[AGENTS.md](./AGENTS.md)**: मा पाठको संख्या/विवरण (00–18)अद्यावधिक गरियो, smoke-testing प्रमाणीकरण खण्ड थपियो, र पाठ 16/17 का नमुना नामकरणका उदाहरणहरू थपिए।
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "अघिल्लो पाठ" अब पाठ 17 तर्फ निर्देश गर्छ (पहिले पाठ 15 थियो)र पाठहरूको शृङ्खला पूरा गर्छ।
- **अप्रचलित नभएका मोडेलहरूमा मोडेल सन्दर्भहरू एकरूप बनाइयो.** सबै `gpt-4o` / `gpt-4o-mini` सन्दर्भहरूलाई पाठ्यक्रमभरि (कागजातहरू, `.env.example`, Python/.NET नोटबुक र नमुनाहरू) मा `gpt-4.1-mini` — `gpt-4o` (सबै संस्करणहरू) सन् २०२६ मा सेवा बन्द हुँदैछ। पाठ १६ को मोडेल-राउटिङ उदाहरणमा सानो/ठूलोको तुलना गर्न `gpt-4.1-mini` (सानो) र `gpt-4.1` (ठूलो)प्रयोग गरिन्छ। Python नोटबुकहरूले अब मोडेलको नाम हार्ड-कोड गर्नुको सट्टा वातावरणीय चलहरूबाट मोडेल छान्छन् (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) ।

### टिप्पणी र ज्ञात सीमितताहरू

- **प्राधिकरणको स्मोक-परीक्षण.** Azure OIDC गोप्यहरू कन्फिगर गर्नुहोस् (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) र वर्कलोड आइडेन्टिटी तोक्नुहोस् **Foundry Agent Consumer** प्रत्येक लक्षित एजेन्टमा, वा धेरै एजेन्टहरू परीक्षण गर्दा परियोजनाको तहमा। वर्कफ्लो आइडेन्टिटीलाई विकासकर्ताको **Foundry User** भूमिका आवश्यक पर्दैन। हेर्नुहोस् [परीक्षणहरू/README.md](./tests/README.md).
- **पाठ १७ स्थानीय रूपमा मात्र चल्छ.** यसमा Foundry Responses endpoint छैन, त्यसैले स्मोक-परीक्षण कार्य लागू हुँदैन; आफ्नो वर्कस्टेसनमा नोटबुक चलाएर यसको प्रमाणीकरण गर्नुहोस्।

## [Released] — 2026-07-06

यस विमोचनले पाठ्यक्रमलाई **Azure OpenAI Responses API**, मा उत्पादनको नामलाई एकरूप बनाउँछ **Microsoft Foundry** र **Microsoft Agent Framework (MAF)**, मा मानकीकृत गर्छ, GitHub Models को सेवा बन्द गर्छ, SDK संस्करणहरू अद्यावधिक गर्छ, र स्थानीय मोडेलहरू तथा Foundry मा अन्य फ्रेमवर्कहरू होस्ट गर्नेबारे नयाँ सामग्री थप्छ।

### थपियो

- **माइग्रेसन स्किल** — स्थापना गरिएको [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (बाट [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) अन्तर्गत `.agents/skills/`, यसका सन्दर्भहरू र स्क्यानर स्क्रिप्टसहित।
- **Foundry Local (डिभाइसमा नै मोडेलहरू चलाउनुहोस्)** — नयाँ "वैकल्पिक प्रदायक: Foundry Local" खण्ड [00-course-setup/README.md](./00-course-setup/README.md) मा, जसमा स्थापना (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`र Microsoft Agent Framework सँग जडान गर्ने तरिका `FoundryLocalManager` समेटिएको छ `OpenAIChatClient`.
- **Microsoft Foundry मा LangChain / र LangGraph एजेन्टहरू होस्ट गर्ने** — नयाँ खण्ड [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) र चलाउन मिल्ने नमुना [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) प्रयोग गरेर `langchain-azure-ai[hosting]` र `ResponsesHostServer` (प्रोटोकल `/responses` प्रयोग गर्दै), यसमा आधारित [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — नयाँ "वास्तविक संसारको उदाहरण: Microsoft Project Opal" खण्ड [15-browser-use/README.md](./15-browser-use/README.md) मा, Opal लाई उद्यमस्तरीय कम्प्युटर-प्रयोग एजेन्टका रूपमा प्रस्तुत गर्दै र यसलाई पाठ्यक्रमका अवधारणाहरूसँग जोड्दै (मानव-सहभागिता, विश्वास/सुरक्षा, योजना, Skills).
- **पाठ ०२ को दोस्रो Python नमुना** — थपियो [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) ("परिवर्तन गरिएको" हेर्नुहोस् — पहिलेको Semantic Kernel नोटबुकबाट माइग्रेट गरिएको) र पाठको README मा लिङ्क गरिएको।
- **मोडेल र प्रदायकहरू** खण्ड थपियो [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### परिवर्तन गरियो

- **Chat Completions → Responses API (Python).** मोडेललाई सिधै कल गर्ने नमुनाहरूलाई Chat Completions बाट Responses API मा माइग्रेट गरियो (`client.responses.create(input=..., store=False)`, `resp.output_text`), प्रयोग गर्दै `OpenAI` स्थिर Azure OpenAI क्लाइन्ट `/openai/v1/` endpoint (बिना `api_version`)। प्रभावित नमुनाहरूमा यी समावेश छन्:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — पूर्ण function-calling मार्गदर्शन (टुल स्किमा Responses ढाँचामा रूपान्तरण गरियो, र टुलका नतिजाहरू फर्काइयो `function_call_output`, `max_output_tokens`, आदि।).
- **GitHub Models → Azure OpenAI.** GitHub Models को सेवा बन्द हुँदैछ (जुलाई २०२६ मा **जुलाई २०२६**) र यसले Responses API समर्थन गर्दैन। GitHub Models का सबै कोड पथहरू Azure OpenAI मा रूपान्तरण गरियो / Python र .NET नमुनाहरूमा Microsoft Foundry प्रयोग गरेर:
  - Python: पाठ ०८ का वर्कफ्लो नोटबुकहरू (`01`–`03`), पाठ १४ (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + सहायक `.md` कागजातहरू, र पाठ ०८ का dotNET वर्कफ्लो नोटबुकहरू/`.md` (`01`–`03`) अब प्रयोग गर्छन् `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` सँग `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** पहिलेको `02-semantic-kernel.ipynb` लाई Azure OpenAI र Microsoft Agent Framework प्रयोग गर्न पुनर्लेखन गरियो (Responses API) र नाम परिवर्तन गरी `02-python-agent-framework-azure-openai.ipynb`.
- **यसमा मानकीकरण गरियो `FoundryChatClient` + `as_agent`.** सन्दर्भ गर्ने README र नोटबुक कोडलाई `AzureAIProjectAgentProvider` पाठ ०१ र फ्रेमवर्कका आफ्नै नमुनाहरूमा प्रयोग गरिएको आधिकारिक ढाँचाअनुसार मानकीकृत गरियो: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` सँग `provider.as_agent(...)`। पाठ ०२–१४ का README र नोटबुकहरूमा अद्यावधिक गरियो (जस्तै, पाठ १३ को मेमोरी, पाठ १४ का सबै नोटबुकहरू, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **उत्पादनको नाम.** अङ्ग्रेजी सामग्रीभरि नाम परिवर्तन गरियो:
  - "Azure AI Foundry" / "Azure AI Studio" → **Microsoft Foundry**
  - "Azure AI Agent Service" → **Microsoft Foundry Agent Service**
  - (अपरिवर्तित: "Azure OpenAI", "Azure AI Search", "Azure AI Inference", र वातावरणीय चलका नामहरू।)
- **निर्भरताहरू** ([requirements.txt](../../requirements.txt)):
  - पिन गरियो `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - पिन गरियो `openai>=1.108.1` (Responses API का लागि न्यूनतम संस्करण).
  - हटाइयो `azure-ai-inference` (यसलाई माइग्रेट गरिएका GitHub Models नमुनाहरूमा मात्र प्रयोग गरिएको थियो).
- **वातावरण कन्फिगरेसन** ([.env.example](../../.env.example)): GitHub Models का चलहरू हटाइयो (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); थपियो `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`, र वैकल्पिक `AZURE_OPENAI_API_KEY`; नामकरणलाई Microsoft Foundry अनुसार अद्यावधिक गरियो।
- **कागजातहरू** — अद्यावधिक गरियो [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md), र [STUDY_GUIDE.md](./STUDY_GUIDE.md) माथिका कुराहरूका लागि (सेटअपका वातावरणीय चलहरू, प्रमाणीकरण स्निपेट, प्रदायकसम्बन्धी मार्गदर्शन, नामकरण).

### हटाइयो

- सेटअप कागजातहरूबाट GitHub Models का सुरुआती चरणहरू र वातावरणीय चलहरू (जसको ठाउँ Azure OpenAI ले लिएको छ / Microsoft Foundry).

### सुरक्षा / गोपनीयता (सार्वजनिक साझेदारीसम्बन्धी सफाइ)

- वास्तविक **Azure subscription ID**, स्रोत समूहका / स्रोतका नामहरू, र Bing connection ID, साथै विकासकर्ताका **स्थानीय फाइल पथ र प्रयोगकर्ता नामहरू**, यहाँबाट हटाइयो:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- ट्र्याक गरिएका अङ्ग्रेजी सामग्रीमा API कुञ्जी, टोकन, subscription ID वा व्यक्तिगत पथ बाँकी नरहेको पुष्टि गरियो (मा `GITHUB_TOKEN` बाँकी रहेका सन्दर्भहरू वर्कफ्लोमा GitHub Actions टोकन र पाठ ११ को सेटअपमा GitHub MCP server PAT हुन् — दुवै वैध छन् र GitHub Models सँग असम्बन्धित छन्).

### टिप्पणी र ज्ञात सीमितताहरू

- **चलाइएको छैन/कम्पाइल गरिएको छैन.** यी API र नामकरणको शुद्धता अद्यावधिक गर्न बनाइएका शैक्षिक नमुनाहरू हुन्/; तिनलाई प्रत्यक्ष Azure स्रोतहरूमा चलाइएको थिएन, र यस वातावरणमा .NET नमुनाहरू कम्पाइल गरिएका थिएनन्। आफ्नै Microsoft Foundry / Azure OpenAI डिप्लोयमेन्टमा परीक्षण गर्नुहोस्।
- **मोडेल डिप्लोयमेन्टले Responses API समर्थन गर्नुपर्छ.** जस्तै डिप्लोयमेन्ट प्रयोग गर्नुहोस् `gpt-4.1-mini`, `gpt-4.1`, वा `gpt-5.x` मोडेल। पुराना मोडेलहरूले Responses का मुख्य कार्यक्षमता समर्थन गर्छन्, तर सबै सुविधा समर्थन गर्दैनन्।
- **एजेन्ट-फ्रेमवर्क संस्करण.** नमुनाहरूले नवीनतम MAF लाई लक्ष्य गर्छन् (`>=1.10.0`)। एजेन्ट सिर्जना गर्ने आधिकारिक कल `client.as_agent(...)`हो; API हरू फ्रेमवर्कका प्रकाशित कागजात र स्थापना गरिएको बिल्डका आधारमा प्रमाणित गरिएका थिए। तपाईंले फरक संस्करण पिन गर्नुभएको छ भने, विधि उपलब्ध छ कि छैन जाँच गर्नुहोस् (`as_agent` को तुलनामा `create_agent`).
- **पाठ ०८ को वर्कफ्लो नोटबुक ०४** जानाजानी कायम राख्छ `AzureAIAgentClient` (बाट `agent-framework-azure-ai`) किनकि यसले Microsoft Foundry Agent Service का होस्ट गरिएका टुलहरू प्रयोग गर्छ (Bing grounding, code interpreter); यो पहिले नै Responses-आधारित छ।
- **..NET को पूर्वनिर्धारित डिप्लोयमेन्ट.** पाठ ०८ का दुई dotNET वर्कफ्लो नमुनाले पहिले कुनै खास मोडेललाई हार्ड-कोड गरेका थिए; अब तिनले पूर्वनिर्धारित रूपमा `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`)प्रयोग गर्छन्। नमुनाले मल्टिमोडल/भिजन इनपुटमा निर्भर भए `AZURE_OPENAI_DEPLOYMENT` उपयुक्त मोडेलमा सेट गर्नुहोस्।
- **Foundry Local** OpenAI-सँग मिल्दो **Chat Completions** endpoint उपलब्ध गराउँछ र स्थानीय विकासका लागि बनाइएको हो; Azure OpenAI / पूर्ण Responses API सुविधा प्रयोग गर्न Microsoft Foundry प्रयोग गर्नुहोस्।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->