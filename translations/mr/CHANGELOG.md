# बदलनोंद

या **AI Agents for Beginners** अभ्यासक्रमातील सर्व महत्त्वाचे बदल या फाइलमध्ये नोंदवले आहेत.

## [Released] — 2026-12-07

### जोडले

- **वैयक्तिक खात्याने Azure मध्ये साइन इन करण्याचे मार्गदर्शन** यामध्ये [अभ्यासक्रमाची मांडणी](./00-course-setup/README.md), ज्यात टेनंट निवड, पर्यायी टेनंट पिनिंग, Foundry प्रकल्प प्रवेश, मांडणीची पडताळणी आणि प्रमाणीकरण समस्यानिवारण समाविष्ट आहे.
- **चालवता येणारी Foundry prompt-agent आणि Copilot harness उदाहरणे** पाठ 02 मध्ये, prompt, hosted आणि इतर Microsoft एजंट प्रकारांची तुलना करणाऱ्या मार्गदर्शनासह.
- **पर्यायी रिमोट A2A अवलंबित्वे** यामध्ये [पाठ 11](./11-agentic-protocols/README.md), जी अभ्यासक्रमाच्या डीफॉल्ट इन्स्टॉलेशनपासून वेगळी ठेवली आहेत, कारण त्याच्या वर्कफ्लो नोटबुकमध्ये इन-प्रोसेस सहकार्य दाखवले आहे.
- **पाठ 08 मधील समवर्ती प्रवासाचे उदाहरण दुरुस्त केले** जेणेकरून प्लॅनर स्वतंत्रपणे काम करतो, प्रत्येक स्ट्रीम केलेल्या उत्तरावर त्याचा एक्झिक्युटर ID असतो आणि मार्गदर्शक नोटबुकच्या फॅन-आउट ग्राफशी जुळतो व क्रमिक अवलंबित्व कधी वापरावे हे स्पष्ट करतो.

### बदलले

- **अभ्यासक्रमाचा आढावा आणि शिकण्याचे मार्गदर्शन अद्ययावत केले** मुख्य README आणि [अभ्यास मार्गदर्शकात](./STUDY_GUIDE.md), Foundry, थेट Azure OpenAI आणि लोकल प्रोव्हायडरचे मार्ग स्पष्ट करून पाठांच्या पूर्वआवश्यकतांच्या लिंक दिल्या.
- **Foundry-आधारित Python Agent Framework नोटबुक्ससाठी प्रमाणीकरण प्रमाणित केले** पर्यायी टेनंट लक्ष्यीकरण आणि कृतीयोग्य पूर्वतपासण्यांसह Azure CLI क्रेडेन्शियल्सवर आधारित. कोणत्याही प्रत्यक्ष Azure सेटिंग्ज किंवा क्रेडेन्शियल्स समाविष्ट नाहीत.
- **डीफॉल्ट SDK अवलंबित्वांच्या पिन केलेल्या आवृत्त्या अद्ययावत केल्या** आणि पर्यायी A2A अडॅप्टर व SDK यांचे स्वतंत्र दस्तऐवजीकरण केले `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **पाठ 11 मधील MCP सर्व्हर MCP SDK 2.x वर स्थलांतरित केला `MCPServer` API**, त्याचा थेट क्लायंट यासाठी अद्ययावत केला `streamable_http_client`, आणि Chainlit डेमोचा MCP 1.x अवलंबित्व संच वेगळा ठेवला. प्रोटोकॉल नमुन्यात कालबाह्य सर्व्हर-प्रारंभित सॅम्पलिंग किंवा लॉगिंग सूचना न वापरता प्रगती आणि एलिसिटेशन दाखवले आहे.
- **स्मोक-टेस्ट प्राधिकरणाचे मार्गदर्शन दुरुस्त केले** जेणेकरून विकसकाच्या Foundry User भूमिकेऐवजी वर्कलोड आयडेंटिटीसाठी Foundry Agent Consumer वापरला जाईल.

### पडताळणी आणि मर्यादा

- सध्याचे रूट आणि वेगळे ठेवलेले Chainlit अवलंबित्व संच याच्या साहाय्याने यशस्वीरीत्या सोडवले गेले `pip install --dry-run`; प्रकाशित पॅकेज इंडेक्सनी पिन केलेल्या Agent Framework, Azure आणि MCP आवृत्त्या अद्ययावत असल्याची पुष्टी केली.
- सहा MCP इव्हेंट-स्टोअर चाचण्या उत्तीर्ण झाल्या. MCP SDK 2.3.0 वरील लूपबॅक इंटिग्रेशन चाचणीत टूल्सची यादी मिळाली, एलिसिटेशन स्वीकारले गेले, सर्व तीन सर्व्हर टूल्स चालवली गेली आणि प्रगती कॉलबॅक मिळाले; समवर्ती प्रवास ग्राफही लोकल चाचणी एजंट वापरून Agent Framework Core 1.26.0 वर उत्तीर्ण झाला.
- याआधीच्या प्रत्यक्ष पडताळणीत दहा मुख्य Python Agent Framework नोटबुक्स आणि पाठ 02 मधील prompt-agent व harness उदाहरणे तपासली गेली; प्रमाणीकरणाच्या पाच केंद्रित चाचण्या उत्तीर्ण झाल्या. ही पडताळणी सध्याच्या अवलंबित्व अद्ययावत करण्यापूर्वीची आहे आणि सध्याच्या पिन केलेल्या आवृत्त्यांवर प्रत्येक नोटबुक उत्तीर्ण होते हे सिद्ध करत नाही.
- पर्यायी A2A पॅकेज जोडी अवलंबित्व तपासण्या आणि लोकल क्लायंट निर्मितीत उत्तीर्ण झाली. रिमोट A2A इंटरऑपरेबिलिटी तपासली गेली नाही.
- वैयक्तिक खात्याने साइन इन, होस्ट केलेली Foundry अंमलबजावणी, Azure-आधारित नोटबुक चालवणे, पाठ 08 मधील Bing कनेक्शन वर्कफ्लो आणि होस्ट केलेल्या एजंटचे डिप्लॉयमेंट यांची प्रत्यक्ष चाचणी झाली नाही; पाठ 08 चा वर्कफ्लो लोकल चाचणी एजंट वापरून तपासला गेला.
- कोणत्याही प्रत्यक्ष प्रकल्प सेटिंग्ज किंवा क्रेडेन्शियल्स जोडल्या नाहीत आणि भाषांतर फाइल्स बदलल्या नाहीत.

## [Released] — 2026-12-02

### जोडले

- **Microsoft एजंट प्रकारांचा आढावा** यामध्ये [पाठ 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): Microsoft 365 Copilot डिक्लेरेटिव्ह/कस्टम इंजिन एजंट आणि Microsoft Foundry prompt, आवाज-आधारित prompt व hosted एजंट यांची तुलना सारणी; Microsoft Copilot harness (पूर्वावलोकन) रनटाइम मार्गदर्शन; निवड मार्गदर्शक आणि ज्ञान तपासणीचे तीन प्रश्न.
- **परस्पर लिंक** येथून [पाठ 01](./01-intro-to-ai-agents/README.md), [पाठ 14](./14-microsoft-agent-framework/README.md), आणि [पाठ 16](./16-deploying-scalable-agents/README.md), तसेच पाठ 12 आणि 13 मधील कॉन्टेक्स्ट इंजिनिअरिंग व मेमरीच्या लिंक.

### बदलले

- **पाठ 02 मधील सेवा मार्गदर्शन** आता Microsoft Foundry Agent Service वापरते (पूर्वी Azure AI Agent Service), सरसकट सार्वजनिक पूर्वावलोकन विधान काढते, अभ्यासक्रमातील V2 स्टॅक आणि जुन्या thread/run SDK उदाहरणांमधील फरक स्पष्ट करते आणि सध्याच्या दस्तऐवजीकरणाच्या लिंक देते.
- **पाठ 16 मधील होस्टिंग मार्गदर्शन** आता होस्ट केलेल्या एजंटमध्ये स्वतः ऑर्केस्ट्रेशन हाताळणे आणि prompt एजंटमध्ये Foundry-व्यवस्थापित ऑर्केस्ट्रेशन यांतील फरक स्पष्ट करते. Microsoft Copilot harness पूर्वावलोकन उत्पादन वर्कलोडसाठी शिफारस केलेले नाही.
- **सध्याच्या स्रोतांनुसार दुरुस्त्या** यांत समर्थित Microsoft 365 डिक्लेरेटिव्ह-एजंट परिस्थितींसाठी Work IQ Dev Tools हा शिफारस केलेला pro-code मार्ग आणि standard-harness एजंटपासून harness-आधारित एजंट तयार करण्याचा Copilot Studio पर्याय समाविष्ट आहे.

### टिपा आणि ज्ञात मर्यादा

- Foundry डिक्लेरेटिव्ह वर्कफ्लो (पूर्वावलोकन) या दिवशी निवृत्त झाले **1 डिसेंबर 2026**; आढाव्यात Microsoft Agent Framework कोड-आधारित ऑर्केस्ट्रेशन आणि स्थलांतर मार्गदर्शनाकडे निर्देश केले आहेत.
- स्रोत तपासले **2 डिसेंबर 2026 रोजी**. कोड नमुने, नोटबुक्स, अवलंबित्वे आणि CI बदललेले नाहीत. मर्जनंतर भाषांतरे आणि भाषांतरित प्रतिमा Co-op Translator कडे सोपवल्या आहेत.

## [Released] — 2026-07-14

या प्रकाशनात अभ्यासक्रम दोन नव्याने कालबाह्य घोषित केलेल्या मॉडेल्सवरून हलवला आहे, उर्वरित पाठ नोटबुक्स स्थिर Microsoft Agent Framework API वर स्थलांतरित केली आहेत आणि Python नोटबुक्सची प्रत्यक्ष Microsoft Foundry डिप्लॉयमेंटवर पडताळणी केली आहे.

### बदलले

- **कालबाह्य मॉडेल्सवरून स्थलांतर (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** दोन्ही `gpt-4.1` आणि `gpt-4.1-mini` आता कालबाह्य घोषित आहेत (प्रकाशित निवृत्ती तारीख **14 ऑक्टोबर 2026**). अभ्यासक्रमातील प्रत्येक संदर्भ (दस्तऐवज, `.env.example`, Python/.NET नोटबुक्स आणि नमुने) कालबाह्य नसलेल्या याने बदलला `gpt-5-mini`. पाठ 16 मधील मॉडेल-रूटिंग उदाहरणात छोटे/मोठे असा फरक राखण्यासाठी हे वापरले आहे `gpt-5-nano` (छोटे) आणि `gpt-5-mini` (मोठे). समाविष्ट तृतीय-पक्ष फाइल्स ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), ऐतिहासिक GitHub Models मजकूर आणि `azure-openai-to-responses` कौशल्याच्या क्षमता टिपा मुद्दाम अपरिवर्तित ठेवल्या.
- **पाठ 14 चे handoff नोटबुक स्थिर API वर स्थलांतरित केले.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) आता वापरते `agent_framework.orchestrations.HandoffBuilder` यासह `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`-आधारित स्ट्रीमिंग, आणि `FoundryChatClient` (काढून टाकलेल्या 1.0-पूर्व `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` सिम्बॉल्सच्या जागी).
- **पाठ 14 चे human-in-the-loop नोटबुक स्थिर API वर स्थलांतरित केले.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) आता याद्वारे थांबते `ctx.request_info(...)` + `@response_handler` (काढून टाकलेल्याच्या जागी `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), याने बिल्ड करते `WorkflowBuilder(start_executor=..., output_executors=[...])`, याद्वारे संरचित आउटपुट चालवते `default_options={"response_format": ...}`, आणि नोटबुक विनादेखरेख चालावे म्हणून स्क्रिप्टेड उत्तर वापरते (ब्लॉकिंग नाही `input()`).
- **एन्व्हायर्नमेंट कॉन्फिगरेशन** ([.env.example](../../.env.example)): मॉडेल डिप्लॉयमेंटची नावे यावर बदलली `gpt-5-mini`; जोडले `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (पाठ 16 रूटिंग) आणि पूर्वी नसलेले `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (पाठ 15 browser-use).
- **अवलंबित्वे** ([requirements.txt](../../requirements.txt)): पिन केले `agent-framework`, `agent-framework-foundry`, आणि `agent-framework-openai` या आवृत्तीवर `~=1.10.0` सुसंगत, पडताळलेल्या संचासाठी (1.11.0 मध्ये या पाठांद्वारे वापरल्या जाणाऱ्या इंटरफेसमध्ये प्रायोगिक ब्रेकिंग बदल आहेत).

### टिपा आणि ज्ञात मर्यादा

- **प्रत्यक्ष Microsoft Foundry वर पडताळले.** Python नोटबुक्स हेडलेस पद्धतीने चालवली `nbconvert` Microsoft Foundry प्रकल्पावर हे वापरून `gpt-5-mini` (आणि `gpt-5-nano` पाठ 16 रूटिंगसाठी). तुमच्या प्रकल्पात समतुल्य कालबाह्य नसलेली मॉडेल्स डिप्लॉय करा; नोटबुक्स डिप्लॉयमेंटचे नाव येथून वाचतात `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **काही पाठांसाठी अजूनही अतिरिक्त संसाधने आवश्यक आहेत.** पाठ 05 साठी Azure AI Search आवश्यक आहे; पाठ 08 मधील Bing-grounding वर्कफ्लो (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) यासाठी Bing कनेक्शन आणि Microsoft Foundry Agent Service होस्टेड टूल्स आवश्यक आहेत; पाठ 13 (Cognee) आणि पाठ 17 (Foundry Local) यांना त्यांचे स्वतःचे रनटाइम आवश्यक आहेत.

## [Released] — 2026-07-13

या प्रकाशनात डिप्लॉयमेंटचा प्रवास पूर्ण करणारे दोन नवीन पाठ जोडले आहेत — एजंटना Microsoft Foundry पर्यंत वाढवणे आणि एका वर्कस्टेशनपर्यंत मर्यादित करणे — तसेच स्मोक-टेस्ट पाइपलाइन, अद्ययावत अभ्यासक्रम नेव्हिगेशन, नवीन शिकाऊ कौशल्ये आणि अद्ययावत ब्रँडिंग जोडले आहे.

### जोडले

- **पाठ 16 — Microsoft Foundry सह स्केलेबल एजंट डिप्लॉय करणे.** नवीन पाठ [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) आणि चालवता येणारे नोटबुक [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) उत्पादनासाठी ग्राहक-सहाय्य एजंट तयार करणारे (टूल्स, RAG, मेमरी, मॉडेल रूटिंग, प्रतिसाद कॅशिंग, मानवी मंजुरी, मूल्यमापन गेट आणि OpenTelemetry ट्रेसिंग), विकास/डिप्लॉयमेंट/रनटाइम Mermaid आकृत्या, ज्ञान तपासणी, स्वाध्याय आणि आव्हान यांसह.
- **पाठ 17 — Foundry Local आणि Qwen सह लोकल AI एजंट तयार करणे.** नवीन पाठ [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) आणि नोटबुक [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) पूर्णपणे डिव्हाइसवर चालणारा इंजिनिअरिंग असिस्टंट तयार करणारे (Foundry Local द्वारे Qwen फंक्शन कॉलिंग, सँडबॉक्स केलेली फाइल टूल्स, Chroma सह लोकल RAG, पर्यायी लोकल MCP), केवळ-लोकल / लोकल-RAG / टूल-कॉलिंग आकृत्या, ज्ञान तपासणी, स्वाध्याय आणि आव्हान यांसह.
- **स्मोक-टेस्ट पाइपलाइन.** नवीन [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) वर्कफ्लो [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) तसेच प्रत्येक पाठासाठी येथील कॅटलॉग [tests/](./tests/README.md) पाठ 01, 04, 05 आणि 16 मधील डिप्लॉय करता येणाऱ्या एजंटसाठी, प्रत्येक कॅटलॉग त्याच्या पाठाशी आणि होस्ट केलेल्या एजंटच्या नावाशी जोडणाऱ्या इंडेक्स README सह. पाठ 16 मध्ये "स्मोक टेस्टसह डिप्लॉय केलेल्या एजंटची पडताळणी" विभाग जोडला; पाठ 01/04/05 मध्ये पर्यायी स्मोक-टेस्ट संदर्भ जोडला.
- **शिकाऊ कौशल्ये.** येथील नवीन Agent Skills `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (पाठ 16 आणि 17 चे मार्गदर्शन एकत्र करणारी), आणि [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (प्रत्यक्ष Microsoft Foundry वर नोटबुक नमुन्यांची पडताळणी कशी करावी / Azure OpenAI मांडणी).
- **नोटबुक पडताळणी रनर.** नवीन [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) जे प्रत्येक Python नोटबुक हेडलेस पद्धतीने चालवते `nbconvert` आणि PASS/FAIL मॅट्रिक्स छापते (तसेच `results.json`). ते रेपॉचे रूट आणि Python आपोआप शोधते, अभ्यासक्रमाबाहेरील नोटबुक्स वगळते (`.venv`, `site-packages`, `translations`, कौशल्य टेम्पलेट अॅसेट्स) आणि `.NET` नोटबुक्स डीफॉल्टनुसार, आणि यांना समर्थन देते `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, आणि `-Python`.
- **अभ्यासक्रम नेव्हिगेशन.** मागील/पुढील पाठाच्या लिंक पाठ 11–15 मध्ये जोडल्या (पूर्वी अनुपस्थित) जेणेकरून संपूर्ण अभ्यासक्रम 00 → 18 दोन्ही दिशांनी जोडला जातो.
- **नवीन थंबनेल्स.** पाठ 16 आणि 17 साठी पाठ थंबनेल्स, तसेच अद्ययावत रेपॉझिटरी सोशल प्रतिमा [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (आता दोन नवीन पाठांची आणि या `aka.ms/ai-agents-beginners` URL ची माहिती देते).
- **अवलंबित्वे** ([requirements.txt](../../requirements.txt)): जोडले `foundry-local-sdk` आणि `chromadb` पाठ 17 साठी.

### बदलले

- **मुख्य [README.md](./README.md)** पाठ सारणी: पाठ 16 आणि 17 आता त्यांच्या मजकुराशी जोडले आहेत (पूर्वी "लवकरच येत आहे"); रेपॉझिटरी प्रतिमा यावर अद्ययावत केली `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: पाठनिहाय मार्गदर्शक आणि शिकण्याच्या मार्गांमध्ये पाठ 16 व 17 जोडले, तसेच "स्मोक टेस्टसह डिप्लॉय केलेल्या एजंटची पडताळणी" विभाग जोडला.
- **[AGENTS.md](./AGENTS.md)**: पाठांची संख्या अद्ययावत केली/वर्णन (00–18), स्मोक-टेस्टिंग पडताळणी विभाग जोडला आणि पाठ 16/17 मधील नमुन्यांच्या नामकरणाची उदाहरणे जोडली.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "मागील पाठ" आता पाठ 17 कडे निर्देश करतो (पूर्वी पाठ 15 होता), त्यामुळे साखळी पूर्ण झाली.
- **अवमूल्यन न केलेल्या मॉडेल्सवरील मॉडेल संदर्भ प्रमाणित केले.** सर्व `gpt-4o` / `gpt-4o-mini` अभ्यासक्रमातील संदर्भ बदलले (दस्तऐवज, `.env.example`, Python/.NET नोटबुक्स आणि नमुन्यांमध्ये) यांनी बदलले `gpt-4.1-mini` — `gpt-4o` (सर्व आवृत्त्या) 2026 मध्ये निवृत्त होत आहे. धडा 16 मधील मॉडेल-रूटिंग उदाहरणात छोट्या/मोठ्या फरकासाठी `gpt-4.1-mini` (छोटे) आणि `gpt-4.1` (मोठे)मॉडेल वापरले आहे. Python नोटबुक्स आता मॉडेलचे नाव थेट कोडमध्ये लिहिण्याऐवजी पर्यावरणीय चलांमधून मॉडेल निवडतात (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) —

### नोंदी आणि ज्ञात मर्यादा

- **अधिकृततेची स्मोक चाचणी.** Azure OIDC सिक्रेट्स कॉन्फिगर करा (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) आणि वर्कलोड आयडेंटिटीला द्या **Foundry Agent Consumer** प्रत्येक लक्ष्य एजंटवर, किंवा अनेक एजंट्सची चाचणी करताना प्रोजेक्ट स्तरावर. वर्कफ्लो आयडेंटिटीला डेव्हलपरची **Foundry User** भूमिका आवश्यक नाही. पहा [चाचण्यांचे/README.md](./tests/README.md).
- **धडा 17 फक्त स्थानिक वापरासाठी आहे.** याला Foundry Responses एंडपॉइंट नाही, त्यामुळे स्मोक-चाचणी क्रिया लागू होत नाही; तुमच्या वर्कस्टेशनवर नोटबुक चालवून त्याची पडताळणी करा.

## [Released] — 2026-07-06

या प्रकाशनात अभ्यासक्रमाचे स्थलांतर **Azure OpenAI Responses API**, उत्पादनांची नावे प्रमाणित करून **Microsoft Foundry** आणि **Microsoft Agent Framework (MAF)**, यांचा वापर केला आहे; GitHub Models निवृत्त केले आहेत, SDK आवृत्त्या अद्ययावत केल्या आहेत आणि स्थानिक मॉडेल्स तसेच Foundry वर इतर फ्रेमवर्क होस्ट करण्याबद्दल नवी सामग्री जोडली आहे.

### जोडले

- **स्थलांतर कौशल्य** — स्थापित केलेले [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (येथून [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) अंतर्गत `.agents/skills/`, त्याच्या संदर्भांसह आणि स्कॅनर स्क्रिप्टसह.
- **Foundry Local (डिव्हाइसवर मॉडेल्स चालवा)** — "Alternative Provider: Foundry Local" हा नवा विभाग [00-course-setup/README.md](./00-course-setup/README.md) इंस्टॉल करण्याची माहिती (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`आणि जोडणी `FoundryLocalManager` Microsoft Agent Framework द्वारे `OpenAIChatClient`.
- **LangChain होस्ट करणे / Microsoft Foundry वरील LangGraph एजंट्स** — नवा विभाग [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) आणि चालवता येणारा नमुना [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) वापरून `langchain-azure-ai[hosting]` आणि `ResponsesHostServer` (प्रोटोकॉल `/responses` आधारित)वर [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — "वास्तविक उदाहरण: Microsoft Project Opal" हा नवा विभाग [15-browser-use/README.md](./15-browser-use/README.md) Opal ला एंटरप्राइझ संगणक-वापर एजंट म्हणून मांडतो आणि त्याचा अभ्यासक्रमातील संकल्पनांशी संबंध जोडतो (मानवी सहभाग, विश्वास/सुरक्षा, नियोजन, Skills).
- **धडा 02 मधील दुसरा Python नमुना** — जोडले [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) ("बदलले" पहा — जुन्या Semantic Kernel नोटबुकमधून स्थलांतरित केले) आणि धड्याच्या README मध्ये त्याची लिंक जोडली.
- **मॉडेल्स आणि प्रदाते** विभाग जोडला [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### बदलले

- **Chat Completions → Responses API (Python).** मॉडेलला थेट कॉल करणारे नमुने Chat Completions मधून Responses API कडे स्थलांतरित केले (`client.responses.create(input=..., store=False)`, `resp.output_text`), यामध्ये `OpenAI` क्लायंटचा वापर स्थिर Azure OpenAI `/openai/v1/` एंडपॉइंटसह केला आहे (नाही `api_version`). प्रभावित नमुन्यांमध्ये समाविष्ट आहेत:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — संपूर्ण फंक्शन-कॉलिंग मार्गदर्शक (टूल स्कीमा Responses स्वरूपात सपाट केले; टूलचे परिणाम परत केले `function_call_output`, `max_output_tokens`, इत्यादी.).
- **GitHub Models → Azure OpenAI.** GitHub Models अवमूल्यित झाले आहे (निवृत्त होणार **जुलै 2026 मध्ये**) आणि Responses API ला समर्थन देत नाही. GitHub Models वापरणारे सर्व कोड मार्ग Azure OpenAI मध्ये रूपांतरित केले / Python आणि .NET नमुन्यांमध्ये Microsoft Foundry वापरण्यासाठी:
  - Python: धडा 08 मधील वर्कफ्लो नोटबुक्स (`01`–`03`), धडा 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + संबंधित `.md` दस्तऐवज आणि धडा 08 मधील dotNET वर्कफ्लो नोटबुक्स/`.md` (`01`–`03`) आता वापरतात `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` सोबत `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** पूर्वीचे `02-semantic-kernel.ipynb` Azure OpenAI सोबत Microsoft Agent Framework वापरण्यासाठी पुन्हा लिहिले (Responses API) आणि याचे नाव बदलून `02-python-agent-framework-azure-openai.ipynb`.
- **यावर प्रमाणित केले `FoundryChatClient` + `as_agent`.** संदर्भ देणारा README आणि नोटबुकमधील कोड `AzureAIProjectAgentProvider` धडा 01 आणि फ्रेमवर्कच्या स्वतःच्या नमुन्यांमध्ये वापरलेल्या अधिकृत पद्धतीनुसार प्रमाणित केला: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` सोबत `provider.as_agent(...)`. धडा 02–14 मधील README आणि नोटबुक्समध्ये अद्ययावत केले (उदा., धडा 13 मधील मेमरी, धडा 14 मधील सर्व नोटबुक्स, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **उत्पादनांची नावे.** संपूर्ण इंग्रजी सामग्रीत नावे बदलली:
  - "Azure AI Foundry" / "Azure AI Studio" → **Microsoft Foundry**
  - "Azure AI Agent Service" → **Microsoft Foundry Agent Service**
  - (बदलले नाहीत: "Azure OpenAI", "Azure AI Search", "Azure AI Inference" आणि पर्यावरणीय चलांची नावे.)
- **अवलंबित्वे** ([requirements.txt](../../requirements.txt)):
  - आवृत्ती निश्चित केली `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - आवृत्ती निश्चित केली `openai>=1.108.1` (Responses API साठी किमान आवश्यक आवृत्ती).
  - काढून टाकले `azure-ai-inference` (हे फक्त स्थलांतरित GitHub Models नमुन्यांमध्ये वापरले जात होते).
- **पर्यावरण कॉन्फिगरेशन** ([.env.example](../../.env.example)): GitHub Models चे चल काढले (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); जोडले `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`, आणि ऐच्छिक `AZURE_OPENAI_API_KEY`; नावे Microsoft Foundry प्रमाणे अद्ययावत केली.
- **दस्तऐवज** — अद्ययावत केले [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)आणि [STUDY_GUIDE.md](./STUDY_GUIDE.md) वरील बाबींसाठी (सेटअपमधील पर्यावरणीय चल, पडताळणीचा कोड नमुना, प्रदात्याबद्दल मार्गदर्शन आणि नावे).

### काढून टाकले

- सेटअप दस्तऐवजांमधून GitHub Models सुरू करण्याच्या पायऱ्या आणि पर्यावरणीय चल (Azure OpenAI ने त्यांची जागा घेतली / Microsoft Foundry).

### सुरक्षा / गोपनीयता (सार्वजनिक शेअरिंगमधील संवेदनशील माहितीची साफसफाई)

- Jupyter नोटबुकमधील प्रत्यक्ष **Azure सदस्यता ID**, रिसोर्स ग्रुपची / रिसोर्सची नावे आणि Bing कनेक्शन ID, तसेच डेव्हलपरचे **स्थानिक फाइल मार्ग आणि वापरकर्तानावे**, यांतील उघड करणारे रन आउटपुट काढून टाकले:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- ट्रॅक केलेल्या इंग्रजी सामग्रीत कोणत्याही API की, टोकन, सदस्यता ID किंवा वैयक्तिक मार्ग शिल्लक नसल्याची पडताळणी केली (उरलेले `GITHUB_TOKEN` संदर्भ म्हणजे वर्कफ्लोमधील GitHub Actions टोकन आणि धडा 11 च्या सेटअपमधील GitHub MCP सर्व्हर PAT — हे दोन्ही योग्य आहेत आणि GitHub Models शी संबंधित नाहीत).

### नोंदी आणि ज्ञात मर्यादा

- **चालवलेले नाहीत/कंपाइल केलेले नाहीत.** हे API आणि/नामकरणातील अचूकतेसाठी अद्ययावत केलेले शैक्षणिक नमुने आहेत; ते प्रत्यक्ष Azure रिसोर्सेसवर चालवलेले नाहीत आणि या वातावरणात .NET नमुने कंपाइल केलेले नाहीत. तुमच्या स्वतःच्या Microsoft Foundry / Azure OpenAI डिप्लॉयमेंटवर पडताळणी करा.
- **मॉडेल डिप्लॉयमेंटने Responses API ला समर्थन दिले पाहिजे.** यासारखे डिप्लॉयमेंट वापरा `gpt-4.1-mini`, `gpt-4.1`, किंवा एखादे `gpt-5.x` मॉडेल. जुन्या मॉडेल्समध्ये Responses ची मूलभूत कार्यक्षमता असते, परंतु प्रत्येक वैशिष्ट्याला समर्थन नसते.
- **एजंट-फ्रेमवर्क आवृत्ती.** नमुने नवीनतम MAF ला लक्ष्य करतात (`>=1.10.0`). एजंट तयार करण्यासाठीची अधिकृत कॉल पद्धत आहे `client.as_agent(...)`; फ्रेमवर्कच्या प्रकाशित दस्तऐवजांनुसार आणि स्थापित बिल्डनुसार API ची पडताळणी केली. तुम्ही वेगळी आवृत्ती निश्चित केल्यास, पद्धती उपलब्ध आहेत याची खात्री करा (`as_agent` याउलट `create_agent`).
- **धडा 08 मधील वर्कफ्लो नोटबुक 04** जाणूनबुजून वापरते `AzureAIAgentClient` (येथून `agent-framework-azure-ai`) कारण ते Microsoft Foundry Agent Service मधील होस्ट केलेली टूल्स वापरते (Bing grounding, code interpreter); ते आधीपासूनच Responses-आधारित आहे.
- **..NET चे डीफॉल्ट डिप्लॉयमेंट.** धडा 08 मधील .NET वर्कफ्लोच्या दोन नमुन्यांमध्ये आधी विशिष्ट मॉडेलचे नाव थेट कोडमध्ये लिहिले होते; आता ते डीफॉल्टने वापरतात `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). नमुन्याला मल्टिमोडल/व्हिजन इनपुटची आवश्यकता असल्यास, सेट करा `AZURE_OPENAI_DEPLOYMENT` योग्य मॉडेलवर.
- **Foundry Local** OpenAI-सुसंगत **Chat Completions** एंडपॉइंट उपलब्ध करून देते आणि स्थानिक विकासासाठी आहे; पूर्ण Responses API वैशिष्ट्यांसाठी Azure OpenAI / Microsoft Foundry वापरा.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->