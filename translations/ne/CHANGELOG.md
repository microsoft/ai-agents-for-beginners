# परिवर्तन अभिलेख

का सबै उल्लेखनीय परिवर्तनहरू **AI Agents for Beginners** पाठ्यक्रमको यस फाइलमा अभिलेखित छन्।

## [Released] — 2026-12-07

### थपियो

- **व्यक्तिगत खाताबाट Azure मा साइन इन गर्ने मार्गदर्शन** मा [पाठ्यक्रम सेटअप](./00-course-setup/README.md), जसमा टेनन्ट छनोट, वैकल्पिक टेनन्ट पिनिङ, Foundry परियोजनामा पहुँच, सेटअप प्रमाणीकरण र प्रमाणीकरणसम्बन्धी समस्या समाधान समावेश छन्।
- **चलाउन मिल्ने Foundry prompt-agent र Copilot harness उदाहरणहरू** पाठ 02 मा, prompt, hosted र अन्य Microsoft agent प्रकारहरूको तुलना गर्ने मार्गदर्शनसँगै।
- **वैकल्पिक रिमोट A2A निर्भरताहरू** मा [पाठ 11](./11-agentic-protocols/README.md)मा थपियो; यसको workflow notebook ले in-process सहकार्य देखाउने भएकाले यसलाई पाठ्यक्रमको पूर्वनिर्धारित स्थापनाबाट अलग राखिएको छ।
- **पाठ 08 को समवर्ती यात्रा उदाहरण सच्याइयो** ताकि योजनाकारले स्वतन्त्र रूपमा काम गरोस्, प्रत्येक स्ट्रिम गरिएको जवाफमा यसको executor ID लेबल गरियोस्, र मार्गदर्शिका notebook को fan-out ग्राफसँग मेल खाओस् तथा क्रमिक निर्भरता कहिले प्रयोग गर्ने भनेर व्याख्या गरोस्।

### परिवर्तन गरियो

- **पाठ्यक्रमको अद्यावधिक गरिएको परिचय र सिकाइ मार्गदर्शन** मुख्य README र [अध्ययन मार्गदर्शिका](./STUDY_GUIDE.md)मा, Foundry, प्रत्यक्ष Azure OpenAI र स्थानीय प्रदायकका विकल्पहरू स्पष्ट पार्दै तथा पाठका पूर्वापेक्षाहरूका लिङ्कहरू थप्दै।
- **Foundry-आधारित Python Agent Framework notebook हरूको प्रमाणीकरणलाई एकरूप बनाइयो** Azure CLI प्रमाणहरूमा, वैकल्पिक टेनन्ट छनोट र काम लाग्ने पूर्व-जाँचसहित। कुनै पनि सक्रिय Azure सेटिङ वा प्रमाणहरू समावेश गरिएका छैनन्।
- **पूर्वनिर्धारित SDK निर्भरता पिनहरू अद्यावधिक गरियो** र वैकल्पिक A2A adapter र SDK लाई छुट्टै दस्तावेजीकरण गरियो `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **पाठ 11 को MCP सर्भरलाई MCP SDK 2.x मा सारियो `MCPServer` API मा**, यसको प्रत्यक्ष client अद्यावधिक गरियो `streamable_http_client`, र Chainlit डेमोको MCP 1.x निर्भरता सेटलाई अलग राखियो। प्रोटोकल नमुनाले पुराना server-initiated sampling वा logging सूचनाहरू प्रयोग नगरी प्रगति र elicitation देखाउँछ।
- **smoke-test प्रमाणीकरण मार्गदर्शन सच्याइयो** workload identity का लागि विकासकर्ताको Foundry User भूमिकाको सट्टा Foundry Agent Consumer प्रयोग गर्न।

### प्रमाणीकरण र सीमितताहरू

- हालका मूल र छुट्ट्याइएको Chainlit निर्भरता सेटहरू सफलतापूर्वक समाधान भए `pip install --dry-run`; प्रकाशित package index हरूले पिन गरिएका Agent Framework, Azure र MCP संस्करणहरू अद्यावधिक रहेको पुष्टि गरे।
- MCP event-store का छ वटा परीक्षण सफल भए। MCP SDK 2.3.0 मा गरिएको loopback एकीकरण परीक्षणले tools सूचीबद्ध गर्‍यो, elicitation स्वीकार गर्‍यो, सर्भरका तीनवटै tools चलायो र progress callback हरू प्राप्त गर्‍यो; समवर्ती यात्रा ग्राफले स्थानीय परीक्षण agent हरू प्रयोग गरी Agent Framework Core 1.26.0 मा पनि सफलता पायो।
- अघिल्लो प्रत्यक्ष प्रमाणीकरणमा Python Agent Framework का दस मुख्य notebook र पाठ 02 का prompt-agent तथा harness उदाहरणहरू समेटिएका थिए, र प्रमाणीकरणका पाँच केन्द्रित परीक्षण सफल भएका थिए। यो हालको निर्भरता अद्यावधिक हुनुअघिको हो र हालका पिनहरूमा सबै notebook सफल हुन्छन् भन्ने प्रमाणित गर्दैन।
- वैकल्पिक A2A package जोडीले निर्भरता जाँच र स्थानीय client निर्माण सफलतापूर्वक पार गर्‍यो। रिमोट A2A अन्तरसञ्चालन परीक्षण गरिएको थिएन।
- व्यक्तिगत खाताबाट साइन इन, hosted Foundry कार्यान्वयन, Azure-आधारित notebook सञ्चालन, पाठ 08 को Bing connection workflow र hosted-agent परिनियोजनको प्रत्यक्ष परीक्षण गरिएको थिएन; पाठ 08 को workflow स्थानीय परीक्षण agent हरूबाट चलाइएको थियो।
- कुनै सक्रिय परियोजना सेटिङ वा प्रमाणहरू थपिएनन्, र अनुवाद फाइलहरू परिवर्तन गरिएनन्।

## [Released] — 2026-12-02

### थपियो

- **Microsoft agent प्रकारहरूको परिचय** मा [पाठ 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): Microsoft 365 Copilot declarative/custom engine agent र Microsoft Foundry prompt, आवाजमा आधारित prompt तथा hosted agent का तुलना तालिकाहरू; Microsoft Copilot harness (पूर्वावलोकन) को runtime मार्गदर्शन; छनोट मार्गदर्शिका र ज्ञान-जाँचका तीन प्रश्नहरू।
- **आपसी लिङ्कहरू** देखि [पाठ 01](./01-intro-to-ai-agents/README.md), [पाठ 14](./14-microsoft-agent-framework/README.md)र [पाठ 16](./16-deploying-scalable-agents/README.md)बाट पनि थपिए, साथै पाठ 12 र 13 का context engineering र memory सम्बन्धी लिङ्कहरू।

### परिवर्तन गरियो

- **पाठ 02 को सेवा मार्गदर्शन** अब Microsoft Foundry Agent Service प्रयोग गर्छ (पहिले Azure AI Agent Service); सबैलाई लागू हुने सार्वजनिक-पूर्वावलोकनको भनाइ हटाउँछ, पाठ्यक्रमको V2 stack लाई पुराना thread/run SDK उदाहरणहरूबाट छुट्याउँछ र हालको दस्तावेजमा लिङ्क गर्छ।
- **पाठ 16 को hosting मार्गदर्शन** अब hosted agent भित्र आफ्नै orchestration हुनु र prompt agent मा Foundry-व्यवस्थापित orchestration हुनुबीचको भिन्नता स्पष्ट पार्छ। Microsoft Copilot harness को पूर्वावलोकन उत्पादनका कामका लागि सिफारिस गरिँदैन।
- **हालको स्रोतअनुसारका सुधारहरू** समर्थित Microsoft 365 declarative-agent अवस्थाहरूका लागि सिफारिस गरिएको pro-code विकल्पका रूपमा Work IQ Dev Tools, र standard-harness agent बाट harness-आधारित agent बनाउने Copilot Studio को विकल्प समावेश छन्।

### टिप्पणी र ज्ञात सीमितताहरू

- Foundry declarative workflow हरू (पूर्वावलोकनमा रहेका) सेवाबाट हटाइए **1 डिसेम्बर 2026 मा**; यस परिचयले Microsoft Agent Framework को code-based orchestration र migration मार्गदर्शनतर्फ निर्देशित गर्छ।
- स्रोतहरू जाँचिएको मिति **2 डिसेम्बर 2026**. कोड नमुना, notebook, निर्भरता र CI अपरिवर्तित छन्। मर्ज भएपछि अनुवाद र अनुवादित तस्बिरहरू Co-op Translator का लागि छोडिएका छन्।

## [Released] — 2026-07-14

यस संस्करणले पाठ्यक्रमलाई हालै बहिष्कृत गरिएका दुई मोडेलबाट हटाउँछ, बाँकी पाठका notebook हरूलाई स्थिर Microsoft Agent Framework API मा सार्छ र प्रत्यक्ष Microsoft Foundry deployment मा Python notebook हरू प्रमाणीकरण गर्छ।

### परिवर्तन गरियो

- **बहिष्कृत मोडेलहरूको प्रयोग बन्द गरियो (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** दुवै `gpt-4.1` र `gpt-4.1-mini` अब बहिष्कृत छन् (प्रकाशित रूपमा सेवा-समाप्ति हुने मिति **14 अक्टोबर 2026**). पाठ्यक्रमका सबै सन्दर्भहरूलाई बदलियो (दस्तावेजहरू, `.env.example`, Python/.NET notebook र नमुनाहरू) गैर-बहिष्कृत `gpt-5-mini`ले। पाठ 16 को model-routing उदाहरणले सानो/र ठूलोबीचको भिन्नता राख्छ, जसमा `gpt-5-nano` (सानो) र `gpt-5-mini` (ठूलो)प्रयोग गरिन्छ। विक्रेताले समावेश गरेका तेस्रो-पक्षका फाइलहरू ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), ऐतिहासिक GitHub Models पाठ र `azure-openai-to-responses` skill का क्षमता टिप्पणीहरू जानीजानी अपरिवर्तित राखिए।
- **पाठ 14 को handoff notebook स्थिर API मा सारियो.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) अब प्रयोग गर्छ `agent_framework.orchestrations.HandoffBuilder` र `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`-आधारित streaming, र `FoundryChatClient` (हटाइएको pre-1.0 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` चिन्हहरूको ठाउँमा).
- **पाठ 14 को human-in-the-loop notebook स्थिर API मा सारियो.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) अब यसमार्फत रोकिन्छ `ctx.request_info(...)` + `@response_handler` (हटाइएको `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`)को ठाउँमा, यसबाट build हुन्छ `WorkflowBuilder(start_executor=..., output_executors=[...])`, संरचित output यसमार्फत चलाउँछ `default_options={"response_format": ...}`, र notebook लाई मानवीय हस्तक्षेपबिना चलाउन पूर्वनिर्धारित जवाफ प्रयोग गर्छ (रोक्ने `input()`).
- **वातावरण कन्फिगरेसन** ([.env.example](../../.env.example)): मोडेल deployment नामहरूलाई यसमा परिवर्तन गरियो `gpt-5-mini`; थपियो `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (पाठ 16 को routing) र पहिले छुटेको `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (पाठ 15 को browser-use).
- **निर्भरताहरू** ([requirements.txt](../../requirements.txt)): पिन गरियो `agent-framework`, `agent-framework-foundry`, र `agent-framework-openai` मा `~=1.10.0` आत्मसुसंगत र प्रमाणीकरण गरिएको सेटका लागि (1.11.0 मा यी पाठहरूले प्रयोग गर्ने सतहहरूमा प्रयोगात्मक रूपमा तोडफोडकारी परिवर्तनहरू समावेश छन्).

### टिप्पणी र ज्ञात सीमितताहरू

- **प्रत्यक्ष Microsoft Foundry मा प्रमाणीकरण गरियो.** Python notebook हरूलाई headless रूपमा चलाइयो `nbconvert` Microsoft Foundry परियोजनामा, यसलाई प्रयोग गरेर `gpt-5-mini` (र `gpt-5-nano` पाठ 16 को routing का लागि). आफ्नै परियोजनामा यस्तै गैर-बहिष्कृत मोडेलहरू deploy गर्नुहोस्; notebook हरूले deployment नाम यहाँबाट पढ्छन् `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **केही पाठका लागि अझै थप स्रोतसाधन आवश्यक छन्.** पाठ 05 का लागि Azure AI Search आवश्यक छ; पाठ 08 को Bing-grounding workflow (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) का लागि Bing connection र Microsoft Foundry Agent Service का hosted tools आवश्यक छन्; पाठ 13 (Cognee) र पाठ 17 (Foundry Local) का लागि आफ्नै runtime आवश्यक पर्छ।

## [Released] — 2026-07-13

यस संस्करणले परिनियोजन यात्रालाई पूर्ण बनाउने दुई नयाँ पाठ थप्छ—agent हरूलाई Microsoft Foundry मा विस्तार गर्ने र एउटै workstation मा सीमित गर्ने—साथै smoke-test pipeline, अद्यावधिक पाठ्यक्रम नेभिगेसन, सिक्नेहरूका लागि नयाँ सीप र अद्यावधिक ब्रान्डिङ पनि थप्छ।

### थपियो

- **पाठ 16 — Microsoft Foundry बाट विस्तारयोग्य Agent परिनियोजन.** नयाँ पाठ [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) र चलाउन मिल्ने notebook [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) उत्पादन-स्तरको ग्राहक-समर्थन agent निर्माण गर्ने (tools, RAG, memory, model routing, response caching, मानवीय स्वीकृति, मूल्याङ्कन gate र OpenTelemetry tracing सहित), विकास/परिनियोजन/र runtime का Mermaid चित्रहरू, ज्ञान-जाँच, अभ्यास र चुनौतीसहित।
- **पाठ 17 — Foundry Local र Qwen प्रयोग गरी स्थानीय AI Agent निर्माण.** नयाँ पाठ [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) र notebook [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) पूर्ण रूपमा उपकरणमै चल्ने इन्जिनियरिङ सहायक निर्माण गर्ने (Foundry Local मार्फत Qwen function calling, sandbox गरिएका file tools, Chroma प्रयोग गरेर स्थानीय RAG र वैकल्पिक स्थानीय MCP सहित), स्थानीय-मात्र / स्थानीय-RAG / र tool-calling का चित्रहरू, ज्ञान-जाँच, अभ्यास र चुनौतीसहित।
- **Smoke-test pipeline.** नयाँ [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) workflow [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) र पाठ 01, 04, 05 र 16 का deploy गर्न मिल्ने agent हरूका लागि हरेक पाठअन्तर्गतका catalog हरू [tests/](./tests/README.md) मा थपिए; साथै प्रत्येक catalog लाई यसको पाठ र hosted-agent नामसँग जोड्ने index README पनि थपियो। पाठ 16 मा "Smoke Test बाट परिनियोजित Agent प्रमाणीकरण" खण्ड थपियो; पाठ 01/04/र 05 मा वैकल्पिक smoke-test सन्दर्भ थपियो।
- **सिक्नेहरूका सीप.** अन्तर्गत नयाँ Agent Skills `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (ले पाठ 16 र 17 को मार्गदर्शनलाई package गर्छ)र [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (ले notebook नमुनाहरूलाई प्रत्यक्ष Microsoft Foundry मा कसरी प्रमाणीकरण गर्ने भन्ने बताउँछ / Azure OpenAI सेटअप).
- **Notebook प्रमाणीकरण runner.** नयाँ [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) जसले हरेक Python notebook लाई headless रूपमा चलाउँछ `nbconvert` र PASS/FAIL म्याट्रिक्स (सहित छाप्छ `results.json`). यसले repo root र Python आफैँ पत्ता लगाउँछ, पाठ्यक्रमबाहिरका notebook हरूलाई समावेश गर्दैन (`.venv`, `site-packages`, `translations`, skill template का सम्पत्तिहरू) र `.NET` पूर्वनिर्धारित रूपमा notebook हरू, र समर्थन गर्छ `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, र `-Python`.
- **पाठ्यक्रम नेभिगेसन.** पाठ 11–15 का अघिल्लो/र अर्को पाठका लिङ्कहरू थपिए (जुन पहिले छुटेका थिए) ताकि सम्पूर्ण पाठ्यक्रम दुवै दिशामा 00 → 18 सम्म जोडियोस्।
- **नयाँ थम्बनेलहरू.** पाठ 16 र 17 का पाठ-थम्बनेलहरू, साथै अद्यावधिक गरिएको repository सामाजिक तस्बिर [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (अब दुई नयाँ पाठ र `aka.ms/ai-agents-beginners` URL).
- **निर्भरताहरू** ([requirements.txt](../../requirements.txt)): थपियो `foundry-local-sdk` र `chromadb` पाठ 17 का लागि।

### परिवर्तन गरियो

- **मुख्य [README.md](./README.md)** को पाठ तालिका: पाठ 16 र 17 अब तिनका सामग्रीमा लिङ्क गर्छन् (पहिले "चाँडै आउँदैछ" लेखिएको); repository तस्बिरलाई अद्यावधिक गरी `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: मा पाठ 16 र 17 लाई पाठअनुसारको मार्गदर्शिका र सिकाइ मार्गहरूमा थपियो, साथै "परिनियोजित Agent हरूलाई Smoke Test बाट प्रमाणीकरण" खण्ड थपियो।
- **[AGENTS.md](./AGENTS.md)**: मा पाठहरूको सङ्ख्या/विवरण (00–18)अद्यावधिक गरियो, smoke-testing प्रमाणीकरण खण्ड थपियो, र पाठ 16/र 17 का नमुना-नामकरण उदाहरणहरू थपिए।
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "अघिल्लो पाठ" अब पाठ 17 मा जान्छ (पहिले पाठ 15 मा जान्थ्यो), जसले शृङ्खला पूरा गर्छ।
- **बहिष्कृत नगरिएका मोडेलहरूमा मोडेल सन्दर्भहरू मानकीकृत गरियो.** सबै `gpt-4o` / `gpt-4o-mini` पाठ्यक्रमभरिका सन्दर्भहरू (कागजातहरू, `.env.example`, Python/.NET नोटबुक र नमूनाहरू) ले प्रतिस्थापन गरियो `gpt-4.1-mini` — `gpt-4o` (सबै संस्करणहरू) २०२६ मा अवकाश हुँदैछ। पाठ १६ को मोडेल-राउटिङ उदाहरणमा सानो/ठूलोसँगको भिन्नता राखिएको छ, जहाँ `gpt-4.1-mini` (सानो) र `gpt-4.1` (ठूलो)प्रयोग गरिन्छ। Python नोटबुकहरूले अब वातावरणीय चरहरूबाट मोडेल चयन गर्छन् (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) मोडेलको नाम हार्ड-कोड गर्नुको सट्टा।

### टिप्पणी र ज्ञात सीमाहरू

- **प्राधिकरणको स्मोक टेस्ट गर्नुहोस्.** Azure OIDC secrets कन्फिगर गर्नुहोस् (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) र workload identity लाई तोक्नुहोस् **Foundry Agent Consumer** प्रत्येक लक्ष्य एजेन्टमा, वा धेरै एजेन्टहरू परीक्षण गर्दा परियोजना-स्तरमा। वर्कफ्लो आइडेन्टिटीलाई विकासकर्ताको **Foundry User** भूमिका आवश्यक पर्दैन। हेर्नुहोस् [परीक्षणहरू/README.md](./tests/README.md).
- **पाठ १७ स्थानीय रूपमा मात्र चल्छ.** यसमा Foundry Responses endpoint छैन, त्यसैले स्मोक-टेस्ट कार्य लागू हुँदैन; आफ्नो workstation मा नोटबुक चलाएर यसलाई प्रमाणित गर्नुहोस्।

## [Released] — 2026-07-06

यस संस्करणले पाठ्यक्रमलाई **Azure OpenAI Responses API**, मा उत्पादनका नामहरूलाई **Microsoft Foundry** र **Microsoft Agent Framework (MAF)**, मा मानकीकृत गर्छ, GitHub Models लाई अवकाश दिन्छ, SDK संस्करणहरू अद्यावधिक गर्छ, र स्थानीय मोडेल तथा Foundry मा अन्य फ्रेमवर्कहरू होस्ट गर्नेबारे नयाँ सामग्री थप्छ।

### थपियो

- **माइग्रेसन सीप** — स्थापना गरिएको [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (बाट [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) अन्तर्गत `.agents/skills/`, यसका सन्दर्भहरू र स्क्यानर स्क्रिप्टसहित।
- **Foundry Local (डिभाइसमा मोडेलहरू चलाउनुहोस्)** — नयाँ "Alternative Provider: Foundry Local" खण्ड [00-course-setup/README.md](./00-course-setup/README.md) मा, जसमा स्थापना (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`र जडान गर्ने तरिका `FoundryLocalManager` मार्फत Microsoft Agent Framework समावेश छन् `OpenAIChatClient`.
- **LangChain होस्ट गर्ने / Microsoft Foundry मा LangGraph एजेन्टहरू** — नयाँ खण्ड [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) साथै चलाउन मिल्ने नमूना [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) प्रयोग गर्दै `langchain-azure-ai[hosting]` र `ResponsesHostServer` (प्रोटोकल `/responses` प्रोटोकल)मा आधारित [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — नयाँ "Real-World Example: Microsoft Project Opal" खण्ड [15-browser-use/README.md](./15-browser-use/README.md) Opal लाई उद्यमस्तरीय कम्प्युटर-प्रयोग एजेन्टका रूपमा प्रस्तुत गर्दै र यसलाई पाठ्यक्रमका अवधारणाहरूसँग जोड्दै (मानवको संलग्नता, विश्वास/सुरक्षा, योजना, सीपहरू).
- **दोस्रो Lesson 02 Python नमूना** — थपियो [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) ("परिवर्तन गरियो" हेर्नुहोस् — पहिलेको Semantic Kernel नोटबुकबाट माइग्रेट गरिएको) र पाठको README मा लिङ्क गरिएको।
- **मोडेल र प्रदायकहरू** खण्ड थपियो [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### परिवर्तन गरियो

- **Chat Completions → Responses API (Python).** मोडेललाई सिधै कल गर्ने नमूनाहरूलाई Chat Completions बाट Responses API मा माइग्रेट गरियो (`client.responses.create(input=..., store=False)`, `resp.output_text`), प्रयोग गर्दै `OpenAI` स्थिर Azure OpenAI सँगको client `/openai/v1/` endpoint (नभएको `api_version`). प्रभावित नमूनाहरूमा यी पर्छन्:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — पूर्ण function-calling निर्देशिका (tool schema लाई Responses ढाँचामा समतल पारियो, tool का नतिजाहरू फर्काइयो `function_call_output`, `max_output_tokens`, आदि।).
- **GitHub Models → Azure OpenAI.** GitHub Models बहिष्कृत गरिएको छ (जुलाई २०२६ मा **अवकाश हुँदै**) र यसले Responses API समर्थन गर्दैन। GitHub Models प्रयोग गर्ने सबै कोड पथहरू Azure OpenAI मा रूपान्तरण गरिए / Python र .NET नमूनाहरूभरि Microsoft Foundry मा:
  - Python: Lesson 08 का वर्कफ्लो नोटबुकहरू (`01`–`03`), Lesson 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + सम्बन्धित `.md` कागजातहरू, र Lesson 08 का dotNET वर्कफ्लो नोटबुकहरू/`.md` (`01`–`03`) अब प्रयोग गर्छन् `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` सँग `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** पहिलेको `02-semantic-kernel.ipynb` लाई Azure OpenAI सँग Microsoft Agent Framework प्रयोग गर्ने गरी पुनर्लेखन गरियो (Responses API) र नाम परिवर्तन गरियो `02-python-agent-framework-azure-openai.ipynb`.
- **मानकीकरण गरियो `FoundryChatClient` + `as_agent`.** सन्दर्भ गर्ने README र नोटबुक कोडलाई `AzureAIProjectAgentProvider` Lesson 01 र फ्रेमवर्कका आफ्नै नमूनाहरूमा प्रयोग भएको मानक ढाँचामा मानकीकृत गरियो: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` सँग `provider.as_agent(...)`. Lesson 02–14 का README र नोटबुकहरूमा अद्यावधिक गरियो (जस्तै, Lesson 13 को memory, Lesson 14 का सबै नोटबुकहरू, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **उत्पादनका नामहरू.** अंग्रेजी सामग्रीभरि नाम परिवर्तन गरियो:
  - "Azure AI Foundry" / "Azure AI Studio" → **Microsoft Foundry**
  - "Azure AI Agent Service" → **Microsoft Foundry Agent Service**
  - (परिवर्तन गरिएको छैन: "Azure OpenAI", "Azure AI Search", "Azure AI Inference", र वातावरणीय चरका नामहरू।)
- **निर्भरताहरू** ([requirements.txt](../../requirements.txt)):
  - निश्चित संस्करण तोकियो `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - निश्चित संस्करण तोकियो `openai>=1.108.1` (Responses API का लागि न्यूनतम संस्करण).
  - हटाइयो `azure-ai-inference` (यो माइग्रेट गरिएका GitHub Models नमूनाहरूमा मात्र प्रयोग भएको थियो).
- **वातावरण कन्फिगरेसन** ([.env.example](../../.env.example)): GitHub Models का चरहरू हटाइयो (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`)थपियो `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`, र वैकल्पिक `AZURE_OPENAI_API_KEY`; नामकरण Microsoft Foundry अनुसार अद्यावधिक गरियो।
- **कागजातहरू** — अद्यावधिक गरियो [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md), र [STUDY_GUIDE.md](./STUDY_GUIDE.md) माथिका कुराहरूका लागि (सेटअप वातावरणीय चरहरू, प्रमाणीकरण स्निपेट, प्रदायकसम्बन्धी मार्गदर्शन, नामकरण).

### हटाइयो

- सेटअप कागजातहरूबाट GitHub Models सुरु गर्ने चरणहरू र वातावरणीय चरहरू (Azure OpenAI ले प्रतिस्थापन गरेको / Microsoft Foundry).

### सुरक्षा / गोपनीयता (सार्वजनिक साझेदारी सफाइ)

- वास्तविक **Azure सदस्यता ID**, स्रोत समूहका / स्रोतका नामहरू र Bing जडान ID, साथै विकासकर्ताका **स्थानीय फाइल पथ र प्रयोगकर्ता नामहरू**, यी ठाउँहरूबाट हटाइयो:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- ट्र्याक गरिएका अंग्रेजी सामग्रीमा कुनै API key, token, सदस्यता ID वा व्यक्तिगत पथ बाँकी नरहेको पुष्टि गरियो (यी `GITHUB_TOKEN` बाँकी रहेका सन्दर्भहरू वर्कफ्लोहरूमा रहेको GitHub Actions token र Lesson 11 सेटअपमा रहेको GitHub MCP server PAT हुन् — दुवै वैध छन् र GitHub Models सँग सम्बन्धित छैनन्).

### टिप्पणी र ज्ञात सीमाहरू

- **कार्यान्वयन गरिएको छैन/कम्पाइल गरिएको छैन.** यी शैक्षिक नमूनाहरू API/नामकरणको शुद्धताका लागि अद्यावधिक गरिएका हुन्; तिनलाई प्रत्यक्ष Azure स्रोतहरूमा चलाइएको छैन, र यस वातावरणमा .NET नमूनाहरू कम्पाइल गरिएका छैनन्। आफ्नै Microsoft Foundry / Azure OpenAI deployment मा प्रमाणित गर्नुहोस्।
- **मोडेल deployment ले Responses API समर्थन गर्नुपर्छ.** जस्तै deployment प्रयोग गर्नुहोस् `gpt-4.1-mini`, `gpt-4.1`, वा `gpt-5.x` मोडेल। पुराना मोडेलहरूले Responses का मुख्य सुविधाहरू समर्थन गर्छन्, तर सबै सुविधाहरू होइन।
- **Agent-framework संस्करण.** नमूनाहरूले नवीनतम MAF लक्षित गर्छन् (`>=1.10.0`). एजेन्ट सिर्जना गर्ने मानक कल `client.as_agent(...)`हो; API हरू फ्रेमवर्कका प्रकाशित कागजात र स्थापित बिल्डका आधारमा प्रमाणित गरिएका थिए। फरक संस्करण पिन गर्नुभएको छ भने, विधि उपलब्ध छ कि छैन पुष्टि गर्नुहोस् (`as_agent` को सट्टा `create_agent`).
- **Lesson 08 को workflow notebook 04** जानाजानी कायम राख्छ `AzureAIAgentClient` (बाट `agent-framework-azure-ai`) किनभने यसले Microsoft Foundry Agent Service का होस्ट गरिएका उपकरणहरू प्रयोग गर्छ (Bing grounding, code interpreter); यो पहिले नै Responses-आधारित छ।
- **.NET को पूर्वनिर्धारित deployment.** Lesson 08 का दुई dotNET workflow नमूनाहरूमा पहिले एउटा निर्दिष्ट मोडेल हार्ड-कोड गरिएको थियो; अब तिनको पूर्वनिर्धारित मान `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`)हो। यदि कुनै नमूनाले बहुविध-माध्यमीय/दृश्य इनपुट प्रयोग गर्छ भने, उपयुक्त मोडेलमा सेट गर्नुहोस् `AZURE_OPENAI_DEPLOYMENT` मा
- **Foundry Local** OpenAI-compatible **Chat Completions** endpoint उपलब्ध गराउँछ र स्थानीय विकासका लागि बनाइएको हो; पूर्ण Responses API सुविधा प्रयोग गर्न Azure OpenAI / Microsoft Foundry प्रयोग गर्नुहोस्।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->