# बदलाव विवरण

में हुए सभी उल्लेखनीय बदलाव **AI Agents for Beginners** पाठ्यक्रम का दस्तावेज़ इस फ़ाइल में रखा गया है।

## [Released] — 2026-12-07

### जोड़ा गया

- **व्यक्तिगत खाते से Azure में साइन-इन करने का मार्गदर्शन** में [पाठ्यक्रम सेटअप](./00-course-setup/README.md), जिसमें टेनेंट चुनना, वैकल्पिक रूप से टेनेंट को पिन करना, Foundry प्रोजेक्ट तक पहुँच, सेटअप सत्यापन और प्रमाणीकरण से जुड़ी समस्याओं का निवारण शामिल है।
- **चलाए जा सकने वाले Foundry prompt-agent और Copilot harness उदाहरण** पाठ 02 में, prompt, hosted और अन्य Microsoft agent प्रकारों की तुलना के मार्गदर्शन के साथ।
- **वैकल्पिक रिमोट A2A निर्भरताएँ** में [पाठ 11](./11-agentic-protocols/README.md)में, इन्हें डिफ़ॉल्ट पाठ्यक्रम इंस्टॉलेशन से अलग रखा गया है, क्योंकि इसका workflow notebook इन-प्रोसेस सहयोग प्रदर्शित करता है।
- **पाठ 08 के समवर्ती यात्रा उदाहरण को ठीक किया** ताकि planner स्वतंत्र रूप से काम करे, प्रत्येक streamed उत्तर पर उसके executor ID का लेबल हो, और मार्गदर्शिका notebook के fan-out graph से मेल खाए तथा बताए कि sequential dependency का उपयोग कब करना चाहिए।

### बदला गया

- **मुख्य README और** में पाठ्यक्रम का अवलोकन और सीखने संबंधी मार्गदर्शन अपडेट किया गया [अध्ययन मार्गदर्शिका](./STUDY_GUIDE.md)में, Foundry, सीधे Azure OpenAI और स्थानीय प्रदाता वाले विकल्पों को स्पष्ट किया गया है और पाठों की पूर्वापेक्षाओं के लिंक जोड़े गए हैं।
- **Foundry-आधारित Python Agent Framework notebooks के लिए प्रमाणीकरण को मानकीकृत किया गया** Azure CLI क्रेडेंशियल पर, वैकल्पिक टेनेंट चयन और उपयोगी प्रीफ़्लाइट जाँचों के साथ। इसमें कोई सक्रिय Azure सेटिंग या क्रेडेंशियल शामिल नहीं हैं।
- **डिफ़ॉल्ट SDK निर्भरता पिन अपडेट किए गए** और वैकल्पिक A2A adapter तथा SDK को अलग से दस्तावेज़ित किया गया `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **पाठ 11 के MCP सर्वर को MCP SDK 2.x पर माइग्रेट किया गया `MCPServer` API**, इसके सीधे क्लाइंट को अपडेट किया गया `streamable_http_client`, और Chainlit डेमो की MCP 1.x निर्भरता-समूह को अलग रखा गया। प्रोटोकॉल नमूना, पुरानी पड़ चुकी सर्वर-आरंभित sampling या logging सूचनाओं के बिना, progress और elicitation प्रदर्शित करता है।
- **smoke-test प्राधिकरण संबंधी मार्गदर्शन ठीक किया गया** ताकि workload identity के लिए डेवलपर की Foundry User भूमिका के बजाय Foundry Agent Consumer का उपयोग हो।

### सत्यापन और सीमाएँ

- वर्तमान root और अलग-थलग Chainlit निर्भरता-समूह सफलतापूर्वक resolve हुए `pip install --dry-run`; प्रकाशित package indexes ने पुष्टि की कि पिन किए गए Agent Framework, Azure और MCP संस्करण नवीनतम हैं।
- MCP event-store के छह परीक्षण पास हुए। MCP SDK 2.3.0 पर loopback एकीकरण चलाने में tools सूचीबद्ध हुए, elicitation स्वीकार हुआ, सर्वर के तीनों tools चले और progress callbacks प्राप्त हुए; समवर्ती यात्रा graph भी स्थानीय परीक्षण agents का उपयोग करके Agent Framework Core 1.26.0 पर पास हुआ।
- पहले किए गए सक्रिय सत्यापन में Agent Framework के दस मुख्य Python notebooks और पाठ 02 के prompt-agent तथा harness उदाहरण शामिल थे; प्रमाणीकरण से जुड़े पाँच लक्षित परीक्षण पास हुए। यह वर्तमान निर्भरता अपडेट से पहले का है और इससे यह साबित नहीं होता कि मौजूदा पिन के साथ हर notebook सफल होता है।
- वैकल्पिक A2A पैकेज-जोड़ी निर्भरता जाँच और स्थानीय client निर्माण में पास हुई। रिमोट A2A अंतरसंचालनीयता का परीक्षण नहीं किया गया।
- व्यक्तिगत खाते से साइन-इन, hosted Foundry निष्पादन, Azure-आधारित notebook रन, पाठ 08 का Bing कनेक्शन workflow और hosted-agent परिनियोजन का सक्रिय परीक्षण नहीं किया गया; पाठ 08 के workflow को स्थानीय परीक्षण agents के साथ चलाया गया।
- कोई सक्रिय प्रोजेक्ट सेटिंग या क्रेडेंशियल नहीं जोड़े गए और अनुवाद फ़ाइलें नहीं बदली गईं।

## [Released] — 2026-12-02

### जोड़ा गया

- **Microsoft agent प्रकारों का अवलोकन** में [पाठ 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): Microsoft 365 Copilot declarative/custom engine agents और Microsoft Foundry prompt, voice-based prompt तथा hosted agents के लिए तुलना तालिकाएँ; Microsoft Copilot harness (पूर्वावलोकन) runtime मार्गदर्शन; विकल्प चुनने की मार्गदर्शिका और ज्ञान-जाँच के तीन प्रश्न।
- **आपसी लिंक** से [पाठ 01](./01-intro-to-ai-agents/README.md), [पाठ 14](./14-microsoft-agent-framework/README.md)और [पाठ 16](./16-deploying-scalable-agents/README.md)के, साथ ही पाठ 12 और 13 में context engineering तथा memory के लिंक।

### बदला गया

- **पाठ 02 की सेवा-संबंधी जानकारी** अब Microsoft Foundry Agent Service का उपयोग करती है (जिसे पहले Azure AI Agent Service कहा जाता था), सामान्य रूप से लागू public-preview कथन हटाती है, और पाठ्यक्रम के V2 stack को legacy thread/run SDK उदाहरणों से अलग बताती है तथा मौजूदा दस्तावेज़ों के लिंक देती है।
- **पाठ 16 का hosting मार्गदर्शन** अब hosted agent में अपना orchestration चलाने और prompt agent में Foundry-प्रबंधित orchestration के बीच अंतर स्पष्ट करता है। Microsoft Copilot harness preview को production workloads के लिए अनुशंसित नहीं किया जाता।
- **मौजूदा स्रोतों के अनुसार किए गए सुधारों में** समर्थित Microsoft 365 declarative-agent परिदृश्यों के लिए अनुशंसित pro-code विकल्प के रूप में Work IQ Dev Tools और standard-harness agent से harness-संचालित agent बनाने का Copilot Studio विकल्प शामिल हैं।

### टिप्पणियाँ और ज्ञात सीमाएँ

- Foundry declarative workflows का (पूर्वावलोकन) सेवानिवृत्त हो गया **1 दिसंबर 2026 को**; अवलोकन में Microsoft Agent Framework के code-based orchestration और माइग्रेशन मार्गदर्शन की ओर संकेत किया गया है।
- स्रोतों की जाँच की गई **2 दिसंबर 2026 को**. कोड नमूने, notebooks, निर्भरताएँ और CI अपरिवर्तित हैं। मर्ज के बाद अनुवाद और अनूदित छवियाँ Co-op Translator पर छोड़ी गई हैं।

## [Released] — 2026-07-14

इस रिलीज़ में पाठ्यक्रम को हाल ही में अप्रचलित घोषित किए गए दो models से हटाया गया है, शेष पाठों के notebooks को स्थिर Microsoft Agent Framework API पर माइग्रेट किया गया है और Python notebooks को सक्रिय Microsoft Foundry deployment के विरुद्ध सत्यापित किया गया है।

### बदला गया

- **अप्रचलित models का उपयोग बंद किया गया (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** दोनों `gpt-4.1` और `gpt-4.1-mini` अब अप्रचलित घोषित किए गए हैं (प्रकाशित सेवानिवृत्ति तिथि **14 अक्टूबर 2026**). पाठ्यक्रम के हर संदर्भ को बदला गया (दस्तावेज़ों, `.env.example`Python/.NET notebooks और नमूनों में) अप्रचलित न हुए `gpt-5-mini`से। पाठ 16 के model-routing उदाहरण में छोटा/और बड़ा अंतर दिखाने के लिए `gpt-5-nano` (छोटा) और `gpt-5-mini` (बड़ा)का उपयोग जारी है। तृतीय-पक्ष की शामिल की गई फ़ाइलें ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), ऐतिहासिक GitHub Models पाठ और `azure-openai-to-responses` skill के क्षमता-संबंधी नोट जानबूझकर अपरिवर्तित रखे गए।
- **पाठ 14 का handoff notebook स्थिर API पर माइग्रेट किया गया.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) अब इसका उपयोग करता है `agent_framework.orchestrations.HandoffBuilder` के साथ `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`-आधारित streaming, और `FoundryChatClient` (हटाए गए pre-1.0 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` चिह्नों की जगह).
- **पाठ 14 का human-in-the-loop notebook स्थिर API पर माइग्रेट किया गया.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) अब इसके माध्यम से रुकता है `ctx.request_info(...)` + `@response_handler` (हटाए गए `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`)की जगह, इसका निर्माण करता है `WorkflowBuilder(start_executor=..., output_executors=[...])`के माध्यम से structured output संचालित करता है `default_options={"response_format": ...}`और notebook को बिना निगरानी चलाने के लिए scripted उत्तर का उपयोग करता है (बिना अवरोध के `input()`).
- **पर्यावरण कॉन्फ़िगरेशन** ([.env.example](../../.env.example))में model deployment नाम बदलकर `gpt-5-mini`कर दिए गए; जोड़ा गया `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (पाठ 16 की routing) और पहले से अनुपस्थित `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (पाठ 15 का browser-use).
- **निर्भरताएँ** ([requirements.txt](../../requirements.txt)): पिन किया गया `agent-framework`, `agent-framework-foundry`और `agent-framework-openai` को `~=1.10.0` एक सुसंगत, सत्यापित सेट के लिए (1.11.0 में इन पाठों द्वारा उपयोग किए जाने वाले interfaces में प्रयोगात्मक और breaking बदलाव शामिल हैं).

### टिप्पणियाँ और ज्ञात सीमाएँ

- **सक्रिय Microsoft Foundry के विरुद्ध सत्यापित.** Python notebooks को headless तरीके से चलाया गया `nbconvert` Microsoft Foundry प्रोजेक्ट के विरुद्ध, जिसमें उपयोग किया गया `gpt-5-mini` (और `gpt-5-nano` पाठ 16 की routing के लिए)। अपने प्रोजेक्ट में इनके समकक्ष अप्रचलित न हुए models deploy करें; notebooks deployment नाम यहाँ से पढ़ते हैं `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **कुछ पाठों के लिए अभी भी अतिरिक्त संसाधनों की आवश्यकता है.** पाठ 05 के लिए Azure AI Search आवश्यक है; पाठ 08 के Bing-grounding workflow (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) के लिए Bing connection और Microsoft Foundry Agent Service hosted tools आवश्यक हैं; पाठ 13 (Cognee) और पाठ 17 (Foundry Local) को अपने-अपने runtime की आवश्यकता है।

## [Released] — 2026-07-13

इस रिलीज़ में दो नए पाठ जोड़े गए हैं, जो परिनियोजन की यात्रा को पूरा करते हैं—agents को Microsoft Foundry तक स्केल करना और एक ही workstation तक सीमित करना। साथ ही, smoke-test pipeline, अपडेटेड पाठ्यक्रम नेविगेशन, शिक्षार्थियों के लिए नए skills और अद्यतन ब्रांडिंग भी जोड़ी गई है।

### जोड़ा गया

- **पाठ 16 — Microsoft Foundry के साथ स्केलेबल Agents परिनियोजित करना.** नया पाठ [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) और चलाया जा सकने वाला notebook [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) जिसमें एक production customer-support agent बनाया गया है (tools, RAG, memory, model routing, response caching, human approval, evaluation gate और OpenTelemetry tracing के साथ), जिसमें development/परिनियोजन/runtime के Mermaid आरेख, ज्ञान-जाँच, असाइनमेंट और चुनौती शामिल हैं।
- **पाठ 17 — Foundry Local और Qwen के साथ स्थानीय AI Agents बनाना.** नया पाठ [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) और notebook [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) जिसमें पूरी तरह डिवाइस पर चलने वाला engineering assistant बनाया गया है (Foundry Local के ज़रिए Qwen function calling, sandboxed file tools, Chroma के साथ स्थानीय RAG और वैकल्पिक स्थानीय MCP के साथ), साथ में केवल-स्थानीय / स्थानीय-RAG / tool-calling आरेख, ज्ञान-जाँच, असाइनमेंट और चुनौती शामिल हैं।
- **Smoke-test pipeline.** नया [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) workflow [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) और पाठ 01, 04, 05 तथा 16 में deploy किए जा सकने वाले agents के लिए प्रति-पाठ catalogs [tests/](./tests/README.md) में, जिसमें हर catalog को उसके पाठ और hosted-agent नाम से जोड़ने वाला index README शामिल है। पाठ 16 में "Smoke Tests से Deployed Agent का सत्यापन" नामक अनुभाग जोड़ा गया है; पाठ 01/04/और 05 में वैकल्पिक smoke-test संदर्भ जोड़ा गया है।
- **शिक्षार्थियों के skills.** के अंतर्गत नए Agent Skills `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (पाठ 16 और 17 के मार्गदर्शन को पैकेज करने के लिए)और [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (यह बताने के लिए कि सक्रिय Microsoft Foundry के विरुद्ध notebook नमूनों का सत्यापन कैसे करें / Azure OpenAI सेटअप).
- **Notebook सत्यापन runner.** नया [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) जो हर Python notebook को headless तरीके से चलाता है `nbconvert` और PASS/FAIL मैट्रिक्स प्रिंट करता है (साथ ही `results.json`)। यह अपने-आप repo root और Python का पता लगाता है, गैर-पाठ्यक्रम notebooks को बाहर रखता है (`.venv`, `site-packages`, `translations`, skill template assets को) और `.NET` डिफ़ॉल्ट रूप से notebooks को बाहर रखता है, और इनका समर्थन करता है `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, तथा `-Python`.
- **पाठ्यक्रम नेविगेशन.** पिछले और/पाठ 11–15 के लिए अगले पाठ के लिंक जोड़े गए (जो पहले छूट गए थे) ताकि पूरा पाठ्यक्रम दोनों दिशाओं में 00 → 18 तक जुड़ा रहे।
- **नए thumbnails.** पाठ 16 और 17 के लिए पाठ thumbnails, साथ ही अपडेट की गई repository social image [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (अब दो नए पाठों और `aka.ms/ai-agents-beginners` URL का प्रचार करती है).
- **निर्भरताएँ** ([requirements.txt](../../requirements.txt)): जोड़ा गया `foundry-local-sdk` और `chromadb` पाठ 17 के लिए।

### बदला गया

- **मुख्य [README.md](./README.md)** की पाठ तालिका: पाठ 16 और 17 अब अपनी सामग्री से लिंक होते हैं (पहले "जल्द आ रहा है" दिखाते थे); repository image को अपडेट करके `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: में पाठ-दर-पाठ मार्गदर्शिका और सीखने के पथों में पाठ 16 और 17 जोड़े गए, साथ ही "Deployed Agents का Smoke Tests से सत्यापन" अनुभाग जोड़ा गया।
- **[AGENTS.md](./AGENTS.md)**: में पाठों की संख्या/विवरण (00–18)अपडेट किया गया, smoke-testing सत्यापन अनुभाग जोड़ा गया और पाठ 16/और 17 के नमूनों के नामकरण के उदाहरण जोड़े गए।
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "पिछला पाठ" अब पाठ 17 की ओर संकेत करता है (पहले पाठ 15 की ओर संकेत करता था), जिससे पाठ्यक्रम की कड़ी पूरी होती है।
- **अप्रचलित नहीं किए गए मॉडलों के मॉडल संदर्भों को मानकीकृत किया.** सभी `gpt-4o` / `gpt-4o-mini` संदर्भों को पूरे पाठ्यक्रम में बदलकर (दस्तावेज़ों, `.env.example`Python/.NET नोटबुक और नमूनों) से `gpt-4.1-mini` — `gpt-4o` (सभी संस्करण) 2026 में सेवा बंद कर रहा है। Lesson 16 का मॉडल-रूटिंग उदाहरण एक छोटा/बड़े के साथ अंतर बनाए रखता है, जिसमें `gpt-4.1-mini` (छोटे) और `gpt-4.1` (बड़े)का उपयोग होता है। Python नोटबुक अब मॉडल का चयन पर्यावरण चरों से करती हैं (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) मॉडल का नाम हार्ड-कोड करने के बजाय।

### टिप्पणियाँ और ज्ञात सीमाएँ

- **स्मोक-टेस्ट प्राधिकरण.** Azure OIDC सीक्रेट कॉन्फ़िगर करें (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) और वर्कलोड आइडेंटिटी को दें **Foundry Agent Consumer** प्रत्येक लक्षित एजेंट पर, या कई एजेंटों का परीक्षण करते समय प्रोजेक्ट स्तर पर। वर्कफ़्लो आइडेंटिटी को डेवलपर की **Foundry User** भूमिका की आवश्यकता नहीं है। देखें [परीक्षण/README.md](./tests/README.md).
- **Lesson 17 केवल स्थानीय उपयोग के लिए है.** इसका कोई Foundry Responses एंडपॉइंट नहीं है, इसलिए स्मोक-टेस्ट कार्रवाई लागू नहीं होती; इसे अपने वर्कस्टेशन पर नोटबुक चलाकर सत्यापित करें।

## [Released] — 2026-07-06

यह रिलीज़ पाठ्यक्रम को **Azure OpenAI Responses API**, पर ले जाती है, उत्पादों के नामों को **Microsoft Foundry** और **Microsoft Agent Framework (MAF)**, के अनुसार मानकीकृत करती है, GitHub Models को सेवा से हटाती है, SDK संस्करण अपडेट करती है और स्थानीय मॉडलों तथा Foundry पर अन्य फ़्रेमवर्क होस्ट करने से जुड़ी नई सामग्री जोड़ती है।

### जोड़ा गया

- **माइग्रेशन स्किल** — इंस्टॉल किया गया [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (से [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) के अंतर्गत `.agents/skills/`, जिसमें इसके संदर्भ और स्कैनर स्क्रिप्ट शामिल हैं।
- **Foundry Local (डिवाइस पर मॉडल चलाना)** — नया "वैकल्पिक प्रदाता: Foundry Local" अनुभाग [00-course-setup/README.md](./00-course-setup/README.md) जिसमें इंस्टॉल करना शामिल है (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`और वायरिंग `FoundryLocalManager` के ज़रिए Microsoft Agent Framework से जोड़ना `OpenAIChatClient`.
- **LangChain को होस्ट करना / Microsoft Foundry पर LangGraph एजेंट** — नया अनुभाग [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) के साथ चलाने योग्य नमूना [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) जो उपयोग करता है `langchain-azure-ai[hosting]` और `ResponsesHostServer` (प्रोटोकॉल `/responses` का)पर आधारित [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — नया "वास्तविक दुनिया का उदाहरण: Microsoft Project Opal" अनुभाग [15-browser-use/README.md](./15-browser-use/README.md) जिसमें Opal को एंटरप्राइज़ कंप्यूटर-उपयोग एजेंट के रूप में प्रस्तुत किया गया है और इसे पाठ्यक्रम की अवधारणाओं से जोड़ा गया है (मानव-निगरानी, भरोसा/सुरक्षा, योजना, Skills).
- **दूसरा Lesson 02 Python नमूना** — जोड़ा गया [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) ("बदला गया" देखें — पुराने Semantic Kernel नोटबुक से माइग्रेट किया गया) और इसे पाठ के README में लिंक किया गया।
- **मॉडल और प्रदाता** अनुभाग जोड़ा गया [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### बदला गया

- **Chat Completions → Responses API (Python).** मॉडल को सीधे कॉल करने वाले नमूनों को Chat Completions से Responses API पर माइग्रेट किया गया (`client.responses.create(input=..., store=False)`, `resp.output_text`), स्थिर Azure OpenAI `OpenAI` एंडपॉइंट के साथ `/openai/v1/` क्लाइंट का उपयोग करते हुए (नहीं `api_version`)। प्रभावित नमूनों में शामिल हैं:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — पूरा फ़ंक्शन-कॉलिंग चरण-दर-चरण विवरण (टूल स्कीमा को Responses फ़ॉर्मैट में समतल किया गया, टूल के परिणाम इस रूप में लौटाए गए `function_call_output`, `max_output_tokens`, आदि।).
- **GitHub Models → Azure OpenAI.** GitHub Models को अप्रचलित घोषित किया गया है (और इसकी सेवा बंद हो रही है **जुलाई 2026**) में; यह Responses API का समर्थन नहीं करता। GitHub Models वाले सभी कोड पथों को Azure OpenAI में बदला गया / Python और .NET नमूनों में Microsoft Foundry के लिए:
  - Python: Lesson 08 वर्कफ़्लो नोटबुक (`01`–`03`), Lesson 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + साथ के `.md` दस्तावेज़, और Lesson 08 dotNET वर्कफ़्लो नोटबुक/`.md` (`01`–`03`) अब उपयोग करते हैं `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` के साथ `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** पुराने `02-semantic-kernel.ipynb` को Azure OpenAI के साथ Microsoft Agent Framework का उपयोग करने के लिए फिर से लिखा गया (Responses API) और इसका नाम बदलकर `02-python-agent-framework-azure-openai.ipynb`.
- **मानकीकृत किया गया `FoundryChatClient` + `as_agent`.** README और नोटबुक कोड में जहाँ भी संदर्भ था `AzureAIProjectAgentProvider` उसे Lesson 01 और फ़्रेमवर्क के अपने नमूनों में उपयोग किए गए मानक पैटर्न के अनुसार मानकीकृत किया गया: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` के साथ `provider.as_agent(...)`। Lesson 02–14 के README और नोटबुक में अपडेट किया गया (जैसे, Lesson 13 की मेमोरी, Lesson 14 की सभी नोटबुक, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **उत्पादों के नाम.** अंग्रेज़ी सामग्री में हर जगह बदले गए:
  - "Azure AI Foundry" / "Azure AI Studio" → **Microsoft Foundry**
  - "Azure AI Agent Service" → **Microsoft Foundry Agent Service**
  - (अपरिवर्तित: "Azure OpenAI", "Azure AI Search", "Azure AI Inference" और पर्यावरण-चर के नाम।)
- **निर्भरताएँ** ([requirements.txt](../../requirements.txt)):
  - पिन किया गया `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - पिन किया गया `openai>=1.108.1` (Responses API के लिए न्यूनतम संस्करण).
  - हटाया गया `azure-ai-inference` (इसका उपयोग केवल माइग्रेट किए गए GitHub Models नमूनों में होता था).
- **पर्यावरण कॉन्फ़िगरेशन** ([.env.example](../../.env.example)): GitHub Models के चर हटाए गए (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`)जोड़े गए `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`और वैकल्पिक `AZURE_OPENAI_API_KEY`; नामकरण को Microsoft Foundry के अनुसार अपडेट किया गया।
- **दस्तावेज़** — अपडेट किए गए [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md), और [STUDY_GUIDE.md](./STUDY_GUIDE.md) ऊपर बताए गए (सेटअप पर्यावरण चर, सत्यापन स्निपेट, प्रदाता मार्गदर्शन, नामकरण के लिए).

### हटाया गया

- सेटअप दस्तावेज़ों से GitHub Models के ऑनबोर्डिंग चरण और पर्यावरण चर (जिनकी जगह Azure OpenAI ने ली / Microsoft Foundry).

### सुरक्षा / गोपनीयता (सार्वजनिक-साझाकरण की सफ़ाई)

- Jupyter नोटबुक के निष्पादन आउटपुट हटाए गए, जिनमें वास्तविक **Azure सब्सक्रिप्शन ID**, रिसोर्स-ग्रुप / रिसोर्स के नाम और Bing कनेक्शन ID **के साथ डेवलपर के**, स्थानीय फ़ाइल पथ और उपयोगकर्ता नाम उजागर हो गए थे, जो इनमें थे:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- पुष्टि की गई कि ट्रैक की गई अंग्रेज़ी सामग्री में कोई API कुंजी, टोकन, सब्सक्रिप्शन ID या व्यक्तिगत पथ शेष नहीं है (जो `GITHUB_TOKEN` संदर्भ शेष हैं, वे वर्कफ़्लो में GitHub Actions टोकन और Lesson 11 सेटअप में GitHub MCP सर्वर PAT हैं — दोनों वैध हैं और GitHub Models से असंबंधित हैं).

### टिप्पणियाँ और ज्ञात सीमाएँ

- **निष्पादित नहीं किए गए/कम्पाइल.** ये API/और नामकरण की शुद्धता के लिए अपडेट किए गए शैक्षिक नमूने हैं; इन्हें लाइव Azure संसाधनों के विरुद्ध नहीं चलाया गया और इस परिवेश में .NET नमूनों को कम्पाइल नहीं किया गया। अपने Microsoft Foundry / Azure OpenAI डिप्लॉयमेंट के साथ सत्यापित करें।
- **मॉडल डिप्लॉयमेंट में Responses API का समर्थन होना चाहिए.** ऐसा डिप्लॉयमेंट उपयोग करें, जैसे `gpt-4.1-mini`, `gpt-4.1`, या कोई `gpt-5.x` मॉडल। पुराने मॉडल Responses की मुख्य कार्यक्षमता का समर्थन करते हैं, लेकिन हर सुविधा का नहीं।
- **एजेंट-फ़्रेमवर्क संस्करण.** नमूनों में नवीनतम MAF का उपयोग किया गया है (`>=1.10.0`)। एजेंट बनाने की मानक कॉल है `client.as_agent(...)`; API की पुष्टि फ़्रेमवर्क के प्रकाशित दस्तावेज़ों और इंस्टॉल किए गए बिल्ड के आधार पर की गई। यदि आप कोई अलग संस्करण पिन करते हैं, तो विधि की उपलब्धता की पुष्टि करें (`as_agent` बनाम `create_agent`).
- **Lesson 08 वर्कफ़्लो नोटबुक 04** जानबूझकर बनाए रखता है `AzureAIAgentClient` (से `agent-framework-azure-ai`) क्योंकि यह Microsoft Foundry Agent Service के होस्ट किए गए टूल का उपयोग करता है (Bing ग्राउंडिंग, कोड इंटरप्रेटर); यह पहले से ही Responses-आधारित है।
- **.NET का डिफ़ॉल्ट डिप्लॉयमेंट.** Lesson 08 के दो dotNET वर्कफ़्लो नमूनों में पहले एक विशिष्ट मॉडल हार्ड-कोड किया गया था; अब वे डिफ़ॉल्ट रूप से उपयोग करते हैं `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`)। यदि कोई नमूना मल्टीमॉडल/विज़न इनपुट पर निर्भर है, तो `AZURE_OPENAI_DEPLOYMENT` को उपयुक्त मॉडल पर सेट करें।
- **Foundry Local** OpenAI-संगत **Chat Completions** एंडपॉइंट देता है और स्थानीय विकास के लिए बनाया गया है; Azure OpenAI का उपयोग करें / पूर्ण Responses API सुविधा-समूह के लिए Microsoft Foundry।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->