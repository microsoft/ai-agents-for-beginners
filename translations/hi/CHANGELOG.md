# परिवर्तन-लॉग

इस फ़ाइल में **शुरुआती लोगों के लिए AI एजेंट** पाठ्यक्रम के सभी उल्लेखनीय बदलाव दर्ज़ हैं।

## [Released] — 2026-12-07

### जोड़ा गया

- **व्यक्तिगत खाते से Azure में साइन-इन करने के निर्देश** में [पाठ्यक्रम सेटअप](./00-course-setup/README.md), जिसमें टेनेंट चुनना, वैकल्पिक रूप से टेनेंट पिन करना, Foundry प्रोजेक्ट तक पहुँच, सेटअप सत्यापन और प्रमाणीकरण से जुड़ी समस्याओं का निवारण शामिल है।
- **चलाए जा सकने वाले Foundry prompt-agent और Copilot harness के उदाहरण** पाठ 02 में, prompt, hosted और अन्य Microsoft एजेंट प्रकारों की तुलना करने वाले निर्देशों के साथ।
- **वैकल्पिक remote A2A निर्भरताएँ** में [पाठ 11](./11-agentic-protocols/README.md)में जोड़ी गईं। इन्हें डिफ़ॉल्ट पाठ्यक्रम इंस्टॉलेशन से अलग रखा गया है, क्योंकि इसका workflow notebook in-process सहयोग दिखाता है।
- **पाठ 08 के concurrent travel उदाहरण को ठीक किया गया** ताकि planner स्वतंत्र रूप से काम करे, हर streamed उत्तर पर उसके executor ID का लेबल हो, और गाइड notebook के fan-out graph से मेल खाए तथा बताए कि sequential dependency का उपयोग कब करना है।

### बदला गया

- **मुख्य README में पाठ्यक्रम का परिचय और सीखने के निर्देश अपडेट किए गए** और [अध्ययन गाइड](./STUDY_GUIDE.md)में भी, ताकि Foundry, direct Azure OpenAI और local-provider के रास्ते स्पष्ट हों तथा पाठों की पूर्वापेक्षाओं के लिंक दिए जा सकें।
- **Foundry-आधारित Python Agent Framework notebooks के लिए प्रमाणीकरण को मानकीकृत किया गया** ताकि वे वैकल्पिक टेनेंट लक्ष्यीकरण और उपयोगी preflight जाँचों के साथ Azure CLI credentials का उपयोग करें। इसमें कोई live Azure सेटिंग या credential शामिल नहीं है।
- **डिफ़ॉल्ट SDK dependency pins अपडेट किए गए** और वैकल्पिक A2A adapter तथा SDK को अलग से दस्तावेज़ित किया गया `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **पाठ 11 के MCP server को MCP SDK 2.x API पर माइग्रेट किया गया `MCPServer` के लिए**, और उसके direct client को अपडेट किया गया `streamable_http_client`; Chainlit demo की MCP 1.x dependency set को अलग रखा गया। protocol का उदाहरण progress और elicitation दिखाता है, deprecated server-initiated sampling या logging notifications के बिना।
- **smoke-test प्रमाणीकरण निर्देश ठीक किए गए** ताकि workload identity के लिए डेवलपर की Foundry User भूमिका के बजाय Foundry Agent Consumer का उपयोग हो।

### सत्यापन और सीमाएँ

- मौजूदा root और अलग Chainlit dependency sets सफलतापूर्वक resolve हुए `pip install --dry-run`; प्रकाशित package indexes ने पुष्टि की कि pinned Agent Framework, Azure और MCP versions नवीनतम हैं।
- MCP event-store के छह परीक्षण पास हुए। MCP SDK 2.3.0 पर loopback integration run ने tools की सूची दिखाई, elicitation स्वीकार किया, server के तीनों tools चलाए और progress callbacks प्राप्त किए; concurrent travel graph भी Agent Framework Core 1.26.0 पर local test agents का उपयोग करके पास हुआ।
- पहले किए गए live validation में Python Agent Framework के दस मुख्य notebooks और पाठ 02 के prompt-agent तथा harness उदाहरण शामिल थे; प्रमाणीकरण के पाँच लक्षित परीक्षण पास हुए। यह मौजूदा dependency refresh से पहले का है और इससे यह साबित नहीं होता कि मौजूदा pins पर हर notebook पास होता है।
- वैकल्पिक A2A package pair ने dependency checks और local client construction पास किए। Remote A2A interoperability का परीक्षण नहीं हुआ।
- व्यक्तिगत खाते से साइन-इन, hosted Foundry पर निष्पादन, Azure-आधारित notebook runs, पाठ 08 का Bing connection workflow और hosted-agent deployment का live परीक्षण नहीं हुआ; पाठ 08 के workflow को local test agents के साथ चलाया गया।
- कोई live project सेटिंग या credential नहीं जोड़ा गया और अनुवाद फ़ाइलों में बदलाव नहीं किया गया।

## [Released] — 2026-12-02

### जोड़ा गया

- **Microsoft एजेंट प्रकारों का परिचय** में [पाठ 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance)Microsoft 365 Copilot declarative/custom engine agents और Microsoft Foundry prompt, voice-based prompt तथा hosted agents की तुलना करने वाली तालिकाएँ; Microsoft Copilot harness (पूर्वावलोकन) runtime के निर्देश; चयन गाइड और ज्ञान-जाँच के तीन प्रश्न।
- **आपसी लिंक** से [पाठ 01](./01-intro-to-ai-agents/README.md), [पाठ 14](./14-microsoft-agent-framework/README.md)और [पाठ 16](./16-deploying-scalable-agents/README.md)के साथ-साथ, पाठ 12 और 13 में context engineering तथा memory के लिंक।

### बदला गया

- **पाठ 02 में service के निर्देश** अब Microsoft Foundry Agent Service का उपयोग करते हैं (जिसे पहले Azure AI Agent Service कहा जाता था); blanket public-preview कथन हटा दिया गया है और पाठ्यक्रम के V2 stack को legacy thread/run SDK उदाहरणों से अलग बताया गया है, साथ ही मौजूदा दस्तावेज़ों के लिंक दिए गए हैं।
- **पाठ 16 में hosting के निर्देश** अब hosted agent में orchestration का स्वामित्व रखने और prompt agent में Foundry-प्रबंधित orchestration के बीच अंतर बताते हैं। Microsoft Copilot harness preview को production workloads के लिए अनुशंसित नहीं किया जाता।
- **मौजूदा स्रोतों के अनुसार सुधारों** में समर्थित Microsoft 365 declarative-agent परिदृश्यों के लिए अनुशंसित pro-code पथ के रूप में Work IQ Dev Tools और standard-harness agent से harness-संचालित agent बनाने के Copilot Studio विकल्प को शामिल किया गया है।

### टिप्पणियाँ और ज्ञात सीमाएँ

- Foundry declarative workflows का (पूर्वावलोकन) को **1 दिसंबर 2026**; को बंद कर दिया गया; परिचय अब Microsoft Agent Framework के code-based orchestration और migration निर्देशों की ओर संकेत करता है।
- स्रोतों की जाँच की गई **2 दिसंबर 2026**. कोड नमूनों, notebooks, निर्भरताओं और CI में कोई बदलाव नहीं हुआ। अनुवाद और अनूदित छवियाँ merge के बाद Co-op Translator पर छोड़ दी गई हैं।

## [Released] — 2026-07-14

इस रिलीज़ में पाठ्यक्रम को हाल ही में deprecated हुए दो मॉडलों से हटाया गया है, बाकी पाठों के notebooks को stable Microsoft Agent Framework API पर माइग्रेट किया गया है और Python notebooks का live Microsoft Foundry deployment के विरुद्ध सत्यापन किया गया है।

### बदला गया

- **deprecated मॉडलों का उपयोग बंद किया गया (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** दोनों `gpt-4.1` और `gpt-4.1-mini` अब deprecated हैं (प्रकाशित बंदी तिथि **14 अक्टूबर 2026**)। पाठ्यक्रम के सभी संदर्भों को बदलकर (दस्तावेज़ों, `.env.example`Python/.NET notebooks और नमूनों) में गैर-deprecated `gpt-5-mini`का उपयोग किया गया है। पाठ 16 का model-routing उदाहरण/का उपयोग करके small `gpt-5-nano` (small) और `gpt-5-mini` (large)के बीच तुलना बनाए रखता है। vendored तृतीय-पक्ष फ़ाइलें ([15-browser-use/llms.txt](../../15-browser-use/llms.txt))ऐतिहासिक GitHub Models text और `azure-openai-to-responses` skill के क्षमता-संबंधी नोट्स को जानबूझकर अपरिवर्तित रखा गया।
- **पाठ 14 का handoff notebook stable API पर माइग्रेट किया गया.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) अब उपयोग करता है `agent_framework.orchestrations.HandoffBuilder` के साथ `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`-आधारित streaming, और `FoundryChatClient` (हटाए गए pre-1.0 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` symbols की जगह लेता है).
- **पाठ 14 का human-in-the-loop notebook stable API पर माइग्रेट किया गया.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) अब यहाँ रुकता है `ctx.request_info(...)` + `@response_handler` (हटाए गए `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`)की जगह लेता है, `WorkflowBuilder(start_executor=..., output_executors=[...])`के साथ build होता है, `default_options={"response_format": ...}`के ज़रिए structured output देता है और notebook को बिना निगरानी चलाने के लिए scripted उत्तर का उपयोग करता है (बिना रुकावट के `input()`).
- **पर्यावरण कॉन्फ़िगरेशन** ([.env.example](../../.env.example)): model deployment names को बदलकर `gpt-5-mini`किया गया; जोड़ा गया `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (पाठ 16 routing) और पहले से अनुपस्थित `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (पाठ 15 browser-use).
- **निर्भरताएँ** ([requirements.txt](../../requirements.txt)): pin किए गए `agent-framework`, `agent-framework-foundry`और `agent-framework-openai` को `~=1.10.0` एक सुसंगत और सत्यापित set के लिए (1.11.0 में इन पाठों द्वारा उपयोग किए जाने वाले interfaces में प्रयोगात्मक रूप से breaking changes शामिल हैं).

### टिप्पणियाँ और ज्ञात सीमाएँ

- **live Microsoft Foundry के विरुद्ध सत्यापित.** Python notebooks को headless ढंग से चलाया गया `nbconvert` एक Microsoft Foundry project के विरुद्ध, जिसमें उपयोग किया गया `gpt-5-mini` (और `gpt-5-nano` पाठ 16 routing के लिए)। अपने project में इनके समकक्ष गैर-deprecated models deploy करें; notebooks deployment name यहाँ से पढ़ते हैं `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **कुछ पाठों के लिए अभी भी अतिरिक्त संसाधनों की आवश्यकता है.** पाठ 05 के लिए Azure AI Search चाहिए; पाठ 08 के Bing-grounding workflow (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) के लिए Bing connection और Microsoft Foundry Agent Service के hosted tools चाहिए; पाठ 13 (Cognee) और पाठ 17 (Foundry Local) को अपने-अपने runtimes चाहिए।

## [Released] — 2026-07-13

इस रिलीज़ में deployment यात्रा पूरी करने वाले दो नए पाठ जोड़े गए हैं — agents को Microsoft Foundry तक बढ़ाना और एक workstation तक सीमित करना — साथ ही smoke-test pipeline, अपडेटेड पाठ्यक्रम नेविगेशन, शिक्षार्थियों के लिए नए skills और अपडेटेड branding भी जोड़ी गई है।

### जोड़ा गया

- **पाठ 16 — Microsoft Foundry के साथ बड़े पैमाने पर विस्तार करने योग्य agents deploy करना.** नया पाठ [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) और चलाया जा सकने वाला notebook [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) एक production customer-support agent बनाने के लिए (tools, RAG, memory, model routing, response caching, मानवीय अनुमोदन, evaluation gate और OpenTelemetry tracing)के साथ development,/deployment/और runtime के Mermaid diagrams, ज्ञान-जाँच, assignment और challenge।
- **पाठ 17 — Foundry Local और Qwen के साथ स्थानीय AI agents बनाना.** नया पाठ [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) और notebook [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) पूरी तरह डिवाइस पर चलने वाला engineering assistant बनाने के लिए (Foundry Local के ज़रिए Qwen function calling, sandboxed file tools, Chroma के साथ local RAG और वैकल्पिक local MCP)के साथ केवल local / local-RAG / और tool-calling diagrams, ज्ञान-जाँच, assignment और challenge।
- **Smoke-test pipeline.** नया [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) workflow [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) के साथ-साथ Lessons 01, 04, 05 और 16 में deploy किए जा सकने वाले agents के लिए प्रति-पाठ catalogs [tests/](./tests/README.md) के अंतर्गत, और एक index README जो हर catalog को उसके पाठ और hosted-agent name से जोड़ता है। पाठ 16 में "Smoke Tests से Deployed Agent का सत्यापन" अनुभाग जोड़ा गया है; पाठ 01/04/और 05 में वैकल्पिक smoke-test संदर्भ जोड़ा गया है।
- **शिक्षार्थियों के skills.** के अंतर्गत नए Agent Skills `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (पाठ 16 और 17 के निर्देशों को पैकेज करने के लिए)और [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (live Microsoft Foundry के विरुद्ध notebook नमूनों को सत्यापित करने के लिए / Azure OpenAI setup).
- **Notebook validation runner.** नई [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) जो हर Python notebook को headless ढंग से चलाती है `nbconvert` और PASS/FAIL matrix प्रिंट करती है (साथ में `results.json`)यह repo root और Python का अपने आप पता लगाती है, पाठ्यक्रम से बाहर के notebooks को शामिल नहीं करती (`.venv`, `site-packages`, `translations`, skill template assets) और `.NET` डिफ़ॉल्ट रूप से notebooks को शामिल नहीं करती, और समर्थन करती है `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, और `-Python`.
- **पाठ्यक्रम नेविगेशन.** पाठ 11–15 के लिए पिछले/और अगले पाठ के लिंक जोड़े गए (जो पहले छूट गए थे) ताकि पूरा पाठ्यक्रम दोनों दिशाओं में 00 → 18 तक क्रम से जुड़ जाए।
- **नए thumbnails.** पाठ 16 और 17 के लिए lesson thumbnails, और repository की अपडेटेड social image [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (अब दो नए पाठों और `aka.ms/ai-agents-beginners` URL का प्रचार करती है).
- **निर्भरताएँ** ([requirements.txt](../../requirements.txt)): जोड़े गए `foundry-local-sdk` और `chromadb` पाठ 17 के लिए।

### बदला गया

- **मुख्य [README.md](./README.md)** में पाठ तालिका: पाठ 16 और 17 अब अपनी सामग्री से लिंक होते हैं (पहले "जल्द आ रहा है" था); repository image को अपडेट कर दिया गया है `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: में पाठ-दर-पाठ गाइड और learning paths में पाठ 16 और 17 जोड़े गए, साथ ही "Deployed Agents का Smoke Tests से सत्यापन" अनुभाग भी जोड़ा गया।
- **[AGENTS.md](./AGENTS.md)**: में पाठों की संख्या/का विवरण अपडेट किया गया (00–18), smoke-testing validation अनुभाग और पाठ 16/और 17 के नमूनों के नामकरण के उदाहरण जोड़े गए।
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "Previous Lesson" अब पाठ 17 की ओर संकेत करता है (पहले पाठ 15 था), जिससे क्रम पूरा हो जाता है।
- **अप्रचलित न किए गए मॉडलों पर मॉडल संदर्भों को मानकीकृत किया.** सभी `gpt-4o` / `gpt-4o-mini` पाठ्यक्रम में संदर्भों को (दस्तावेज़ों, `.env.example`Python/.NET नोटबुक और नमूनों) से बदलकर `gpt-4.1-mini` — `gpt-4o` (सभी संस्करणों) को 2026 में बंद किया जा रहा है। पाठ 16 के मॉडल-रूटिंग उदाहरण में एक छोटा/और बड़ा अंतर दिखाने के लिए `gpt-4.1-mini` (छोटे) और `gpt-4.1` (बड़े)का उपयोग जारी है। Python नोटबुक अब मॉडल का नाम हार्ड-कोड करने के बजाय परिवेश चरों से मॉडल चुनते हैं (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) .

### नोट्स और ज्ञात सीमाएँ

- **प्राधिकरण का स्मोक टेस्ट.** Azure OIDC सीक्रेट कॉन्फ़िगर करें (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) और वर्कलोड पहचान को असाइन करें **Foundry Agent Consumer** हर लक्षित एजेंट पर, या कई एजेंटों का परीक्षण करते समय प्रोजेक्ट स्तर पर। वर्कफ़्लो पहचान को डेवलपर की **Foundry User** भूमिका की आवश्यकता नहीं है। देखें [परीक्षणों की/README.md](./tests/README.md).
- **पाठ 17 केवल स्थानीय उपयोग के लिए है.** इसमें Foundry Responses एंडपॉइंट नहीं है, इसलिए स्मोक-टेस्ट कार्रवाई लागू नहीं होती; अपने वर्कस्टेशन पर नोटबुक चलाकर इसे सत्यापित करें।

## [Released] — 2026-07-06

यह रिलीज़ पाठ्यक्रम को **Azure OpenAI Responses API**, पर ले जाती है, उत्पादों के नामों को **Microsoft Foundry** और **Microsoft Agent Framework (MAF)**, के अनुरूप मानकीकृत करती है, GitHub Models को बंद करती है, SDK संस्करण अपडेट करती है, और स्थानीय मॉडलों तथा Foundry पर अन्य फ़्रेमवर्क होस्ट करने से संबंधित नई सामग्री जोड़ती है।

### जोड़ा गया

- **माइग्रेशन स्किल** — इंस्टॉल किया गया [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (से [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) के अंतर्गत `.agents/skills/`, जिसमें इसके संदर्भ और स्कैनर स्क्रिप्ट शामिल हैं।
- **Foundry Local (डिवाइस पर मॉडल चलाएँ)** — इसमें नया “वैकल्पिक प्रदाता: Foundry Local” अनुभाग [00-course-setup/README.md](./00-course-setup/README.md) जो इंस्टॉल करने की जानकारी (`winget` / `brew`), `foundry model run`के `foundry-local-sdk`और Microsoft Agent Framework के साथ जोड़ने की प्रक्रिया `FoundryLocalManager` को कवर करता है `OpenAIChatClient`.
- **LangChain होस्ट करना / Microsoft Foundry पर LangGraph एजेंट** — इसमें नया अनुभाग [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) के साथ-साथ चलाने योग्य नमूना [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) जो उपयोग करता है `langchain-azure-ai[hosting]` और `ResponsesHostServer` (इस `/responses` प्रोटोकॉल)पर आधारित [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — इसमें नया “वास्तविक दुनिया का उदाहरण: Microsoft Project Opal” अनुभाग [15-browser-use/README.md](./15-browser-use/README.md) जो Opal को एंटरप्राइज़ कंप्यूटर-उपयोग एजेंट के रूप में प्रस्तुत करता है और इसे पाठ्यक्रम की अवधारणाओं से जोड़ता है (मानव-इन-द-लूप, भरोसा/सुरक्षा, योजना, Skills).
- **पाठ 02 का दूसरा Python नमूना** — जोड़ा गया [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (“बदला गया” देखें — पुराने Semantic Kernel नोटबुक से माइग्रेट किया गया) और पाठ के README में लिंक किया गया।
- **मॉडल और प्रदाता** अनुभाग जोड़ा गया [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### बदला गया

- **Chat Completions → Responses API (Python).** जिन नमूनों ने मॉडल को सीधे कॉल किया, उन्हें Chat Completions से Responses API पर माइग्रेट किया गया (`client.responses.create(input=..., store=False)`, `resp.output_text`), जिसमें उपयोग किया गया `OpenAI` स्थिर Azure OpenAI के साथ क्लाइंट `/openai/v1/` एंडपॉइंट (नहीं `api_version`). प्रभावित नमूनों में शामिल हैं:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — फ़ंक्शन-कॉलिंग का पूरा वॉकथ्रू (टूल स्कीमा को Responses फ़ॉर्मैट में समतल किया गया, टूल के नतीजे इस रूप में लौटाए गए `function_call_output`, `max_output_tokens`, इत्यादि।).
- **GitHub Models → Azure OpenAI.** GitHub Models को अप्रचलित घोषित कर दिया गया है (और यह जुलाई 2026 में बंद हो रहा है **जुलाई 2026**) और Responses API का समर्थन नहीं करता। GitHub Models वाले सभी कोड पथों को Azure OpenAI में बदला गया / Python और .NET के नमूनों में Microsoft Foundry का उपयोग करने के लिए:
  - Python: पाठ 08 के वर्कफ़्लो नोटबुक (`01`–`03`), पाठ 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` और उसके साथ के `.md` दस्तावेज़, और पाठ 08 के dotNET वर्कफ़्लो नोटबुक/`.md` (`01`–`03`) अब उपयोग करते हैं `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` के साथ `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** पहले वाला `02-semantic-kernel.ipynb` Azure OpenAI के साथ Microsoft Agent Framework का उपयोग करने के लिए फिर से लिखा गया (Responses API) और इसका नाम बदलकर `02-python-agent-framework-azure-openai.ipynb`.
- **इस पर मानकीकृत किया गया `FoundryChatClient` + `as_agent`.** README और नोटबुक कोड में जिनका संदर्भ था `AzureAIProjectAgentProvider` उन्हें पाठ 01 और फ़्रेमवर्क के अपने नमूनों में उपयोग किए गए मानक पैटर्न के अनुरूप बनाया गया: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` के साथ `provider.as_agent(...)`. पाठ 02–14 के README और नोटबुक में अपडेट किया गया (उदाहरण के लिए, पाठ 13 की मेमोरी, पाठ 14 के सभी नोटबुक, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **उत्पादों के नाम.** अंग्रेज़ी सामग्री में हर जगह इनके नाम बदले गए:
  - “Azure AI Foundry” / “Azure AI Studio” → **Microsoft Foundry**
  - “Azure AI Agent Service” → **Microsoft Foundry Agent Service**
  - (अपरिवर्तित: “Azure OpenAI”, “Azure AI Search”, “Azure AI Inference”, और परिवेश-चर के नाम।)
- **निर्भरताएँ** ([requirements.txt](../../requirements.txt)):
  - पिन किया गया `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - पिन किया गया `openai>=1.108.1` (Responses API के लिए न्यूनतम संस्करण).
  - हटाया गया `azure-ai-inference` (इसका उपयोग केवल माइग्रेट किए गए GitHub Models नमूनों में होता था).
- **परिवेश कॉन्फ़िगरेशन** ([.env.example](../../.env.example)): GitHub Models के चर हटाए गए (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); जोड़े गए `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`, और वैकल्पिक `AZURE_OPENAI_API_KEY`; नामकरण को Microsoft Foundry के अनुरूप अपडेट किया गया।
- **दस्तावेज़** — अपडेट किए गए [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md), और [STUDY_GUIDE.md](./STUDY_GUIDE.md) ऊपर दी गई जानकारी के लिए (सेटअप परिवेश चर, सत्यापन स्निपेट, प्रदाता मार्गदर्शन, नामकरण).

### हटाया गया

- सेटअप दस्तावेज़ों से GitHub Models के ऑनबोर्डिंग चरण और परिवेश चर (जिनकी जगह Azure OpenAI ने ले ली / Microsoft Foundry).

### सुरक्षा / गोपनीयता (सार्वजनिक साझाकरण की सफ़ाई)

- Jupyter नोटबुक के निष्पादन आउटपुट हटाए गए, जिनमें एक वास्तविक **Azure सदस्यता ID**, संसाधन समूह के / संसाधनों के नाम और Bing कनेक्शन ID, साथ ही डेवलपर के **स्थानीय फ़ाइल पथ और उपयोगकर्ता नाम**, जो इनमें थे:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- सत्यापित किया गया कि ट्रैक की गई अंग्रेज़ी सामग्री में अब कोई API कुंजी, टोकन, सदस्यता ID या निजी पथ नहीं हैं (जो `GITHUB_TOKEN` संदर्भ अब भी मौजूद हैं, वे वर्कफ़्लो में GitHub Actions टोकन और पाठ 11 के सेटअप में GitHub MCP सर्वर PAT हैं — दोनों वैध हैं और GitHub Models से असंबंधित हैं).

### नोट्स और ज्ञात सीमाएँ

- **निष्पादित नहीं किए गए/कंपाइल नहीं किए गए.** ये API और नामकरण की शुद्धता अपडेट करने के लिए शैक्षिक नमूने हैं/; इन्हें लाइव Azure संसाधनों पर चलाया नहीं गया, और इस परिवेश में .NET नमूनों को कंपाइल नहीं किया गया। अपने Microsoft Foundry / Azure OpenAI डिप्लॉयमेंट के साथ सत्यापित करें।
- **मॉडल डिप्लॉयमेंट में Responses API का समर्थन होना चाहिए.** ऐसा डिप्लॉयमेंट उपयोग करें, जैसे `gpt-4.1-mini`, `gpt-4.1`, या कोई `gpt-5.x` मॉडल। पुराने मॉडल Responses की मुख्य सुविधाओं का समर्थन करते हैं, लेकिन हर सुविधा का नहीं।
- **एजेंट-फ़्रेमवर्क संस्करण.** नमूने नवीनतम MAF को लक्षित करते हैं (`>=1.10.0`). एजेंट बनाने के लिए मानक कॉल है `client.as_agent(...)`; API को फ़्रेमवर्क के प्रकाशित दस्तावेज़ों और इंस्टॉल किए गए बिल्ड के आधार पर सत्यापित किया गया। यदि आप कोई दूसरा संस्करण पिन करते हैं, तो विधियों की उपलब्धता की पुष्टि करें (`as_agent` की तुलना में `create_agent`).
- **पाठ 08 का वर्कफ़्लो नोटबुक 04** जानबूझकर उपयोग करता है `AzureAIAgentClient` (से `agent-framework-azure-ai`) क्योंकि इसमें Microsoft Foundry Agent Service के होस्ट किए गए टूल इस्तेमाल होते हैं (Bing ग्राउंडिंग, कोड इंटरप्रेटर); यह पहले से ही Responses पर आधारित है।
- **..NET का डिफ़ॉल्ट डिप्लॉयमेंट.** पाठ 08 के .NET वर्कफ़्लो के दो नमूनों में पहले एक विशिष्ट मॉडल हार्ड-कोड किया गया था; अब वे डिफ़ॉल्ट रूप से `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`)का उपयोग करते हैं। यदि कोई नमूना मल्टीमॉडल/विज़न इनपुट पर निर्भर करता है, तो सेट करें `AZURE_OPENAI_DEPLOYMENT` को किसी उपयुक्त मॉडल पर।
- **Foundry Local** OpenAI-संगत **Chat Completions** एंडपॉइंट उपलब्ध कराता है और स्थानीय विकास के लिए बनाया गया है; पूर्ण Responses API सुविधा-समूह के लिए Azure OpenAI / Microsoft Foundry का उपयोग करें।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->