# बदलांची नोंद

मधील सर्व उल्लेखनीय बदल **AI Agents for Beginners** अभ्यासक्रम या फाइलमध्ये नोंदवले आहेत.

## [Released] — 2026-12-07

### जोडले

- **वैयक्तिक खात्याने Azure मध्ये साइन इन करण्याबाबत मार्गदर्शन** मध्ये [अभ्यासक्रम सेटअप](./00-course-setup/README.md), यात टेनंट निवड, पर्यायी टेनंट पिन करणे, Foundry प्रकल्पाचा प्रवेश, सेटअप पडताळणी आणि प्रमाणीकरण समस्यानिवारण यांचा समावेश आहे.
- **चालवता येण्याजोगी Foundry प्रॉम्प्ट-एजंट आणि Copilot हार्नेस उदाहरणे** Lesson 02 मध्ये, प्रॉम्प्ट, होस्ट केलेले आणि Microsoft चे इतर एजंट प्रकार यांची तुलना करणाऱ्या मार्गदर्शनासह.
- **पर्यायी रिमोट A2A अवलंबित्वे** मध्ये [Lesson 11](./11-agentic-protocols/README.md)मध्ये जोडली; त्यांचा कार्यप्रवाह नोटबुक इन-प्रोसेस सहकार्य दाखवत असल्यामुळे ती डीफॉल्ट अभ्यासक्रम इंस्टॉलेशनपासून वेगळी ठेवली आहेत.
- **Lesson 08 मधील समांतर प्रवासाचे उदाहरण दुरुस्त केले** जेणेकरून प्लॅनर स्वतंत्रपणे कार्य करेल, प्रत्येक स्ट्रीम केलेल्या उत्तराला त्याच्या एक्झिक्युटर ID चे लेबल असेल, आणि मार्गदर्शक नोटबुकच्या फॅन-आउट ग्राफशी जुळेल व क्रमिक अवलंबित्व कधी वापरायचे हे स्पष्ट करेल.

### बदलले

- **मुख्य README मधील अभ्यासक्रमाचा आढावा आणि शिकण्यासंबंधी मार्गदर्शन अद्ययावत केले** आणि [अभ्यास मार्गदर्शिका](./STUDY_GUIDE.md)यात Foundry, थेट Azure OpenAI आणि स्थानिक प्रदाता पर्याय स्पष्ट केले आहेत आणि धड्यांच्या पूर्वअटींचे दुवे दिले आहेत.
- **Foundry-आधारित Python Agent Framework नोटबुकसाठी प्रमाणीकरण प्रमाणित केले** पर्यायी टेनंट लक्ष्यीकरण आणि कृतीयोग्य प्रीफ्लाइट तपासण्यांसह Azure CLI क्रेडेन्शियल्स वापरण्यासाठी. कोणतीही थेट Azure सेटिंग्ज किंवा क्रेडेन्शियल्स समाविष्ट केलेली नाहीत.
- **डीफॉल्ट SDK अवलंबित्व पिन अद्ययावत केले** आणि पर्यायी A2A अडॅप्टर व SDK यांचे स्वतंत्र दस्तऐवजीकरण केले `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Lesson 11 मधील MCP सर्व्हर MCP SDK 2.x वर स्थलांतरित केला `MCPServer` API**, त्याचा थेट क्लायंट अद्ययावत केला `streamable_http_client`, आणि Chainlit डेमोचा MCP 1.x अवलंबित्व संच वेगळा ठेवला. प्रोटोकॉल नमुन्यात कालबाह्य सर्व्हर-आरंभित सॅम्पलिंग किंवा लॉगिंग सूचना न वापरता प्रगती आणि एलिसिटेशन दाखवले आहे.
- **स्मोक-टेस्ट अधिकृततेचे मार्गदर्शन दुरुस्त केले** वर्कलोड आयडेंटिटीसाठी डेव्हलपरच्या Foundry User भूमिकेऐवजी Foundry Agent Consumer वापरण्यासाठी.

### पडताळणी आणि मर्यादा

- सध्याचे रूट आणि वेगळे ठेवलेले Chainlit अवलंबित्व संच यशस्वीरित्या रिझॉल्व झाले `pip install --dry-run`; प्रकाशित पॅकेज इंडेक्सने पुष्टी केली की पिन केलेल्या Agent Framework, Azure आणि MCP आवृत्त्या सध्याच्या आहेत.
- MCP इव्हेंट-स्टोअरच्या सहा चाचण्या यशस्वी झाल्या. MCP SDK 2.3.0 वरील लूपबॅक इंटिग्रेशन रनमध्ये टूल्सची यादी मिळाली, एलिसिटेशन स्वीकारले गेले, सर्व्हरवरील तिन्ही टूल्स चालली आणि प्रगती कॉलबॅक मिळाले; स्थानिक चाचणी एजंट वापरून Agent Framework Core 1.26.0 वर समांतर प्रवासाचा ग्राफही यशस्वी झाला.
- यापूर्वीच्या थेट पडताळणीत मुख्य Python Agent Framework ची दहा नोटबुक आणि Lesson 02 मधील प्रॉम्प्ट-एजंट व हार्नेस उदाहरणे समाविष्ट होती; प्रमाणीकरणाच्या पाच लक्ष्यित चाचण्याही यशस्वी झाल्या. ही पडताळणी सध्याच्या अवलंबित्व अद्ययावतीकरणापूर्वीची आहे आणि सध्याच्या पिनवर प्रत्येक नोटबुक यशस्वी होते याची खात्री देत नाही.
- पर्यायी A2A पॅकेज जोडीने अवलंबित्व तपासण्या आणि स्थानिक क्लायंट तयार करण्याची चाचणी उत्तीर्ण केली. रिमोट A2A परस्परकार्यक्षमतेची चाचणी केली नाही.
- वैयक्तिक खात्याने साइन इन करणे, होस्ट केलेले Foundry चालवणे, Azure-आधारित नोटबुक रन, Lesson 08 मधील Bing कनेक्शन कार्यप्रवाह आणि होस्ट केलेले एजंट तैनात करणे यांची थेट चाचणी केली नाही; Lesson 08 चा कार्यप्रवाह स्थानिक चाचणी एजंटसह वापरून पाहिला.
- कोणतीही थेट प्रकल्प सेटिंग्ज किंवा क्रेडेन्शियल्स जोडलेली नाहीत आणि भाषांतर फाइल्स बदललेल्या नाहीत.

## [Released] — 2026-12-02

### जोडले

- **Microsoft एजंट प्रकारांचा आढावा** मध्ये [Lesson 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): Microsoft 365 Copilot declarative/custom engine agents आणि Microsoft Foundry prompt, voice-based prompt व hosted agents यांच्यासाठी तुलना तक्ते; Microsoft Copilot harness (पूर्वावलोकन) रनटाइम मार्गदर्शन; निवड मार्गदर्शक आणि ज्ञान-पडताळणीचे तीन प्रश्न.
- **आंतर-दुवे** यांच्याकडून [Lesson 01](./01-intro-to-ai-agents/README.md), [Lesson 14](./14-microsoft-agent-framework/README.md)आणि [Lesson 16](./16-deploying-scalable-agents/README.md)यांच्याशी, तसेच Lessons 12 आणि 13 मधील संदर्भ अभियांत्रिकी व मेमरीचे दुवे.

### बदलले

- **Lesson 02 मधील सेवा मार्गदर्शन** आता Microsoft Foundry Agent Service वापरते (पूर्वी Azure AI Agent Service); सर्वसाधारण सार्वजनिक-पूर्वावलोकन विधान काढून टाकते, अभ्यासक्रमाचा V2 स्टॅक लेगसी thread/run SDK उदाहरणांपासून वेगळा दाखवते आणि सध्याच्या दस्तऐवजांचे दुवे देते.
- **Lesson 16 मधील होस्टिंग मार्गदर्शन** आता होस्ट केलेल्या एजंटमधील स्वतःचे ऑर्केस्ट्रेशन आणि प्रॉम्प्ट एजंटमधील Foundry-व्यवस्थापित ऑर्केस्ट्रेशन यांतील फरक स्पष्ट करते. Microsoft Copilot harness पूर्वावलोकन उत्पादन वर्कलोडसाठी शिफारस केलेले नाही.
- **सध्याच्या स्रोतांनुसार केलेल्या दुरुस्त्यांमध्ये** समर्थित Microsoft 365 declarative-agent परिस्थितींसाठी शिफारस केलेला pro-code मार्ग म्हणून Work IQ Dev Tools, तसेच standard-harness agent पासून harness-आधारित एजंट तयार करण्याचा Copilot Studio चा पर्याय यांचा समावेश आहे.

### नोंदी आणि ज्ञात मर्यादा

- Foundry declarative कार्यप्रवाहांचे (पूर्वावलोकन) रद्द झाले **1 डिसेंबर 2026 रोजी**; आढाव्यात Microsoft Agent Framework कोड-आधारित ऑर्केस्ट्रेशन आणि स्थलांतर मार्गदर्शन दिले आहे.
- स्रोत तपासले: **2 डिसेंबर 2026**. कोड नमुने, नोटबुक, अवलंबित्वे आणि CI बदललेले नाहीत. भाषांतरे आणि भाषांतरित प्रतिमा मर्जनंतर Co-op Translator कडे सोपवली आहेत.

## [Released] — 2026-07-14

या प्रकाशनात अभ्यासक्रम दोन नव्याने कालबाह्य ठरलेल्या मॉडेल्सपासून दूर नेला आहे, उर्वरित Lesson नोटबुक स्थिर Microsoft Agent Framework API वर स्थलांतरित केली आहेत आणि थेट Microsoft Foundry तैनातीच्या आधारे Python नोटबुकची पडताळणी केली आहे.

### बदलले

- **कालबाह्य मॉडेल्सचा वापर थांबवला (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** दोन्ही `gpt-4.1` आणि `gpt-4.1-mini` आता कालबाह्य ठरली आहेत (प्रकाशित निवृत्तीची तारीख **14 ऑक्टोबर 2026**). अभ्यासक्रमातील प्रत्येक संदर्भ बदलला (दस्तऐवज, `.env.example`, Python/.NET नोटबुक आणि नमुने) कालबाह्य नसलेल्या `gpt-5-mini`ने. Lesson 16 मधील मॉडेल-राउटिंग उदाहरणात लहान/आणि मोठा फरक दाखवण्यासाठी `gpt-5-nano` (लहान) आणि `gpt-5-mini` (मोठे)ठेवले आहेत. समाविष्ट केलेल्या तृतीय-पक्ष फाइल्स ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), ऐतिहासिक GitHub Models मजकूर आणि `azure-openai-to-responses` skill च्या क्षमता नोंदी जाणीवपूर्वक बदलल्या नाहीत.
- **Lesson 14 मधील हँडऑफ नोटबुक स्थिर API वर स्थलांतरित केले.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) आता वापरते `agent_framework.orchestrations.HandoffBuilder` यासह `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`-आधारित स्ट्रीमिंग, आणि `FoundryChatClient` (काढून टाकलेल्या pre-1.0 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` चिन्हांच्या जागी).
- **Lesson 14 मधील human-in-the-loop नोटबुक स्थिर API वर स्थलांतरित केले.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) आता यामार्फत थांबते `ctx.request_info(...)` + `@response_handler` (काढून टाकलेल्या `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`)च्या जागी तयार करते `WorkflowBuilder(start_executor=..., output_executors=[...])`वापरून संरचित आउटपुट हाताळते `default_options={"response_format": ...}`आणि नोटबुक विनापर्यवेक्षण चालण्यासाठी स्क्रिप्ट केलेले उत्तर वापरते (अवरोधित करणारे नाही `input()`).
- **पर्यावरण कॉन्फिगरेशन** ([.env.example](../../.env.example)): मॉडेल तैनातीची नावे बदलून `gpt-5-mini`केली; जोडले `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (Lesson 16 राउटिंग) आणि आधी अनुपस्थित असलेले `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (Lesson 15 browser-use).
- **अवलंबित्वे** ([requirements.txt](../../requirements.txt)): पिन केले `agent-framework`, `agent-framework-foundry`आणि `agent-framework-openai` यांना `~=1.10.0` स्वतःशी सुसंगत आणि पडताळलेल्या संचासाठी (1.11.0 मध्ये या धड्यांनी वापरलेल्या इंटरफेसमध्ये प्रायोगिक, विसंगत बदल आहेत).

### नोंदी आणि ज्ञात मर्यादा

- **थेट Microsoft Foundry च्या आधारे पडताळले.** Python नोटबुक हेडलेस पद्धतीने चालवली `nbconvert` Microsoft Foundry प्रकल्पाविरुद्ध, वापरून `gpt-5-mini` (आणि `gpt-5-nano` Lesson 16 राउटिंगसाठी). तुमच्या स्वतःच्या प्रकल्पात समतुल्य, कालबाह्य नसलेली मॉडेल्स तैनात करा; नोटबुक तैनातीचे नाव येथून वाचतात `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **काही धड्यांसाठी अजूनही अतिरिक्त संसाधने आवश्यक.** Lesson 05 साठी Azure AI Search आवश्यक आहे; Lesson 08 मधील Bing-grounding कार्यप्रवाहाला (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) Bing कनेक्शन आणि Microsoft Foundry Agent Service होस्टेड टूल्स आवश्यक आहेत; Lesson 13 मधील (Cognee) आणि Lesson 17 मधील (Foundry Local) यांना स्वतंत्र रनटाइम आवश्यक आहेत.

## [Released] — 2026-07-13

या प्रकाशनात तैनातीचा प्रवास पूर्ण करणारे दोन नवीन धडे जोडले आहेत — एजंट्सना Microsoft Foundry पर्यंत मोठ्या प्रमाणावर नेणे आणि एका वर्कस्टेशनवर स्थानिकरीत्या चालवणे — तसेच स्मोक-टेस्ट पाइपलाइन, अद्ययावत अभ्यासक्रम नेव्हिगेशन, शिकणाऱ्यांसाठी नवीन कौशल्ये आणि अद्ययावत ब्रँडिंग जोडले आहे.

### जोडले

- **Lesson 16 — Microsoft Foundry वापरून विस्तारक्षम एजंट तैनात करणे.** नवीन धडा [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) आणि चालवता येण्याजोगी नोटबुक [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) उत्पादनासाठी ग्राहक-सहाय्य एजंट तयार करते (टूल्स, RAG, मेमरी, मॉडेल राउटिंग, प्रतिसाद कॅशिंग, मानवी मंजुरी, मूल्यांकन गेट आणि OpenTelemetry ट्रेसिंग)यांसह विकास/तैनाती/रनटाइम Mermaid आकृत्या, ज्ञान-पडताळणी, असाइनमेंट आणि आव्हान.
- **Lesson 17 — Foundry Local आणि Qwen वापरून स्थानिक AI एजंट तयार करणे.** नवीन धडा [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) आणि नोटबुक [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) पूर्णपणे डिव्हाइसवर चालणारा अभियांत्रिकी सहाय्यक तयार करते (Foundry Local द्वारे Qwen function calling, सँडबॉक्स केलेली फाइल टूल्स, Chroma सह स्थानिक RAG, पर्यायी स्थानिक MCP)यांसह केवळ स्थानिक / स्थानिक-RAG / टूल-कॉलिंग आकृत्या, ज्ञान-पडताळणी, असाइनमेंट आणि आव्हान.
- **स्मोक-टेस्ट पाइपलाइन.** नवीन [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) कार्यप्रवाह [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) तैनात करता येण्याजोग्या एजंट्ससाठी प्रत्येक धड्यानुसार कॅटलॉग [tests/](./tests/README.md) येथे Lessons 01, 04, 05 आणि 16 साठी; प्रत्येक कॅटलॉगचा धडा आणि होस्ट केलेल्या एजंटच्या नावाशी संबंध दाखवणारी अनुक्रमणिका README देखील आहे. Lesson 16 मध्ये "स्मोक टेस्टद्वारे तैनात एजंटची पडताळणी" हा विभाग जोडला; Lessons 01/04/आणि 05 मध्ये पर्यायी स्मोक-टेस्ट संदर्भ जोडला.
- **शिकणाऱ्यांची कौशल्ये.** खाली नवीन Agent Skills `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (यांत Lesson 16 आणि 17 चे मार्गदर्शन पॅकेज केले आहे), आणि [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (थेट Microsoft Foundry च्या आधारे नोटबुक नमुन्यांची पडताळणी कशी करावी हे सांगते / Azure OpenAI सेटअप).
- **नोटबुक पडताळणी रनर.** नवीन [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) हे प्रत्येक Python नोटबुक हेडलेस पद्धतीने चालवते `nbconvert` आणि PASS/FAIL मॅट्रिक्स (तसेच `results.json`)मुद्रित करते. ते रेपोचे रूट आणि Python आपोआप शोधते, अभ्यासक्रमाबाहेरील नोटबुक वगळते (`.venv`, `site-packages`, `translations`, skill टेम्पलेट मालमत्ता) आणि `.NET` डीफॉल्टनुसार नोटबुक, तसेच समर्थन देते `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, आणि `-Python`.
- **अभ्यासक्रम नेव्हिगेशन.** जोडले: मागील/आणि पुढील धड्यांचे दुवे Lessons 11–15 साठी (जे आधी नव्हते) जेणेकरून संपूर्ण अभ्यासक्रम दोन्ही दिशांनी 00 → 18 असा जोडला जाईल.
- **नवीन थंबनेल्स.** Lessons 16 आणि 17 साठी धड्यांची थंबनेल्स, तसेच अद्ययावत रेपॉझिटरी सोशल प्रतिमा [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (आता दोन नवीन धडे आणि `aka.ms/ai-agents-beginners` URL).
- **अवलंबित्वे** ([requirements.txt](../../requirements.txt)): जोडले `foundry-local-sdk` आणि `chromadb` Lesson 17 साठी.

### बदलले

- **मुख्य [README.md](./README.md)** धड्यांचा तक्ता: Lessons 16 आणि 17 आता त्यांच्या मजकुराचे दुवे देतात (पूर्वी "लवकरच येत आहे" असे होते); रेपॉझिटरी प्रतिमा अद्ययावत करून `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: धड्यानुसार मार्गदर्शिका आणि शिकण्याच्या मार्गांमध्ये Lessons 16 आणि 17 जोडले, तसेच "तैनात एजंट्सची स्मोक टेस्टद्वारे पडताळणी" हा विभाग जोडला.
- **[AGENTS.md](./AGENTS.md)**: धड्यांची संख्या/वर्णन (00–18)अद्ययावत केले, स्मोक-टेस्ट पडताळणी विभाग जोडला आणि Lesson 16/आणि 17 साठी नमुन्यांची नामकरण उदाहरणे जोडली.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: ""मागील धडा" आता Lesson 17 कडे निर्देशित करतो (पूर्वी Lesson 15 कडे होता), त्यामुळे धड्यांची साखळी पूर्ण होते.
- **अप्रचलित नसलेल्या मॉडेल्सवरील मॉडेल संदर्भ प्रमाणित केले.** सर्व `gpt-4o` / `gpt-4o-mini` कोर्समधील संदर्भ बदलले (दस्तऐवज, `.env.example`, Python/.NET नोटबुक्स आणि नमुने) यांनी `gpt-4.1-mini` — `gpt-4o` (सर्व आवृत्त्या) 2026 मध्ये निवृत्त होत आहे. धडा 16 मधील मॉडेल-रूटिंग उदाहरणात छोट्या/आणि मोठ्या मॉडेलमधील फरक दाखवण्यासाठी `gpt-4.1-mini` (छोटे) आणि `gpt-4.1` (मोठे)मॉडेल वापरले आहे. Python नोटबुक्स आता मॉडेलचे नाव थेट कोडमध्ये लिहिण्याऐवजी पर्यावरणीय व्हेरिएबल्समधून मॉडेल निवडतात (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) .

### टिपा आणि ज्ञात मर्यादा

- **प्राधिकरणाची स्मोक टेस्ट.** Azure OIDC सिक्रेट्स कॉन्फिगर करा (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) आणि वर्कलोड आयडेंटिटीला लक्ष्य एजंटवर **Foundry Agent Consumer** भूमिका द्या; अनेक एजंट्सची चाचणी करताना प्रोजेक्ट स्तरावरही ही भूमिका देता येते. वर्कफ्लो आयडेंटिटीला विकसकाची **Foundry User** भूमिका आवश्यक नाही. पाहा [चाचण्यांचे/README.md](./tests/README.md).
- **धडा 17 फक्त स्थानिक वापरासाठी आहे.** यासाठी Foundry Responses endpoint नाही, त्यामुळे स्मोक-टेस्ट कृती लागू होत नाही; तुमच्या वर्कस्टेशनवर नोटबुक चालवून ते प्रमाणित करा.

## [Released] — 2026-07-06

या आवृत्तीत कोर्सचे स्थलांतर **Azure OpenAI Responses API**, यावर उत्पादन नामकरण प्रमाणित केले आहे **Microsoft Foundry** आणि **Microsoft Agent Framework (MAF)**, यावर केले आहे; GitHub Models निवृत्त केले आहेत, SDK आवृत्त्या अद्ययावत केल्या आहेत आणि स्थानिक मॉडेल्स तसेच Foundry वर इतर फ्रेमवर्क होस्ट करण्यावरील नवी सामग्री जोडली आहे.

### जोडले

- **स्थलांतर कौशल्य** — स्थापित केले [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (येथून [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) या ठिकाणी `.agents/skills/`, त्याच्या संदर्भांसह आणि स्कॅनर स्क्रिप्टसह.
- **Foundry Local (डिव्हाइसवरच मॉडेल्स चालवणे)** — "पर्यायी प्रदाता: Foundry Local" हा नवीन विभाग [00-course-setup/README.md](./00-course-setup/README.md) स्थापनेची माहिती देतो (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`आणि जोडणी `FoundryLocalManager` Microsoft Agent Framework शी `OpenAIChatClient`.
- **LangChain होस्ट करणे / Microsoft Foundry वरील LangGraph एजंट्स** — नवीन विभाग [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) तसेच चालवता येणारा नमुना [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) याचा वापर करून `langchain-azure-ai[hosting]` आणि `ResponsesHostServer` (हा `/responses` प्रोटोकॉल)यावर आधारित [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — "वास्तविक उदाहरण: Microsoft Project Opal" हा नवीन विभाग [15-browser-use/README.md](./15-browser-use/README.md) Opal ला एंटरप्राइझमधील संगणक-वापर एजंट म्हणून मांडतो आणि त्याचा कोर्समधील संकल्पनांशी संबंध जोडतो (मानवी सहभाग, विश्वास/सुरक्षा, नियोजन, Skills).
- **धडा 02 मधील दुसरा Python नमुना** — जोडले [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) ("बदलले" पाहा — आधीच्या Semantic Kernel नोटबुकमधून स्थलांतरित केले) आणि धड्याच्या README मध्ये त्याची लिंक दिली.
- **मॉडेल्स आणि प्रदाते** विभाग जोडला [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### बदलले

- **Chat Completions → Responses API (Python).** मॉडेलला थेट कॉल करणारे नमुने Chat Completions वरून Responses API वर स्थलांतरित केले (`client.responses.create(input=..., store=False)`, `resp.output_text`), वापरून `OpenAI` स्थिर Azure OpenAI क्लायंट `/openai/v1/` एंडपॉइंट (नाही `api_version`). प्रभावित नमुन्यांमध्ये हे समाविष्ट आहे:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — संपूर्ण फंक्शन-कॉलिंग मार्गदर्शक (टूल स्कीमा Responses स्वरूपात रूपांतरित केले, टूलचे परिणाम परत केले जातात `function_call_output`, `max_output_tokens`, इत्यादी.).
- **GitHub Models → Azure OpenAI.** GitHub Models निवृत्त होत आहे (जुलै 2026 मध्ये **निवृत्त होणार**) आणि Responses API ला समर्थन देत नाही. GitHub Models वापरणारे सर्व कोड मार्ग Azure OpenAI मध्ये रूपांतरित केले / सर्व Python आणि .NET नमुन्यांमध्ये Microsoft Foundry वापरण्यासाठी:
  - Python: धडा 08 मधील वर्कफ्लो नोटबुक्स (`01`–`03`), धडा 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + संबंधित `.md` दस्तऐवज, आणि धडा 08 मधील dotNET वर्कफ्लो नोटबुक्स/`.md` (`01`–`03`) आता वापरतात `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` यासह `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** पूर्वीचे `02-semantic-kernel.ipynb` Azure OpenAI सह Microsoft Agent Framework वापरण्यासाठी पुन्हा लिहिले (Responses API) आणि त्याचे नाव बदलून केले `02-python-agent-framework-azure-openai.ipynb`.
- **यावर प्रमाणित केले `FoundryChatClient` + `as_agent`.** ज्या README आणि नोटबुक कोडमध्ये संदर्भ होते `AzureAIProjectAgentProvider` त्यांना धडा 01 आणि फ्रेमवर्कच्या स्वतःच्या नमुन्यांमध्ये वापरल्या जाणाऱ्या प्रमाणित पद्धतीनुसार रूप दिले: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` यासह `provider.as_agent(...)`. धडा 02–14 मधील README आणि नोटबुक्समध्ये अद्ययावत केले (उदा., धडा 13 मधील मेमरी, धडा 14 मधील सर्व नोटबुक्स, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **उत्पादन नामकरण.** इंग्रजी सामग्रीमध्ये सर्वत्र नावे बदलली:
  - "Azure AI Foundry" / "Azure AI Studio" → **Microsoft Foundry**
  - "Azure AI Agent Service" → **Microsoft Foundry Agent Service**
  - (बदललेले नाहीत: "Azure OpenAI", "Azure AI Search", "Azure AI Inference" आणि पर्यावरणीय व्हेरिएबलची नावे.)
- **अवलंबित्वे** ([requirements.txt](../../requirements.txt)):
  - आवृत्ती निश्चित केली `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - आवृत्ती निश्चित केली `openai>=1.108.1` (Responses API साठी किमान आवृत्ती).
  - काढून टाकले `azure-ai-inference` (हे फक्त स्थलांतरित GitHub Models नमुन्यांमध्ये वापरले जात होते).
- **पर्यावरण कॉन्फिगरेशन** ([.env.example](../../.env.example)): GitHub Models व्हेरिएबल्स काढून टाकले (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`)जोडले `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`, आणि पर्यायी `AZURE_OPENAI_API_KEY`; Microsoft Foundry नुसार नामकरण अद्ययावत केले.
- **दस्तऐवज** — अद्ययावत केले [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md), आणि [STUDY_GUIDE.md](./STUDY_GUIDE.md) वरील बाबींसाठी (सेटअप पर्यावरणीय व्हेरिएबल्स, पडताळणी स्निपेट, प्रदाता मार्गदर्शन, नामकरण).

### काढून टाकले

- सेटअप दस्तऐवजांमधील GitHub Models ची सुरुवातीची पावले आणि पर्यावरणीय व्हेरिएबल्स (Azure OpenAI मुळे अप्रचलित झाले / Microsoft Foundry).

### सुरक्षा / गोपनीयता (सार्वजनिक शेअरिंगची स्वच्छता)

- खरे **Azure सबस्क्रिप्शन ID**, रिसोर्स-ग्रुपची / रिसोर्सची नावे आणि Bing कनेक्शन ID तसेच विकसकाचे **स्थानिक फाइल पथ आणि वापरकर्तानावे**, यांबद्दल उघड करणारे Jupyter नोटबुकचे कार्यान्वयन आउटपुट काढून टाकले:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- ट्रॅक केलेल्या इंग्रजी सामग्रीमध्ये API की, टोकन्स, सबस्क्रिप्शन ID किंवा वैयक्तिक पथ शिल्लक नसल्याची पडताळणी केली (या `GITHUB_TOKEN` उरलेल्या संदर्भांमध्ये वर्कफ्लोमधील GitHub Actions टोकन आणि धडा 11 च्या सेटअपमधील GitHub MCP सर्व्हर PAT यांचा समावेश आहे — दोन्ही वैध असून GitHub Models शी संबंधित नाहीत).

### टिपा आणि ज्ञात मर्यादा

- **चालवलेले नाहीत/कंपाइल केलेले नाहीत.** हे API आणि/नामकरणाची अचूकता सुधारण्यासाठी अद्ययावत केलेले शैक्षणिक नमुने आहेत; ते प्रत्यक्ष Azure संसाधनांवर चालवलेले नाहीत आणि या वातावरणात .NET नमुने कंपाइल केलेले नाहीत. तुमच्या स्वतःच्या Microsoft Foundry मधील / Azure OpenAI डिप्लॉयमेंटवर त्यांची पडताळणी करा.
- **मॉडेल डिप्लॉयमेंटने Responses API ला समर्थन देणे आवश्यक आहे.** उदाहरणार्थ, असे डिप्लॉयमेंट वापरा `gpt-4.1-mini`, `gpt-4.1`, किंवा असा `gpt-5.x` मॉडेल. जुन्या मॉडेल्सना Responses ची मुख्य कार्यक्षमता समर्थित असते, पण प्रत्येक वैशिष्ट्य नाही.
- **एजंट-फ्रेमवर्क आवृत्ती.** नमुने नवीनतम MAF ला लक्ष्य करतात (`>=1.10.0`). एजंट तयार करण्यासाठीची प्रमाणित कॉल पद्धत आहे `client.as_agent(...)`; फ्रेमवर्कच्या प्रकाशित दस्तऐवजांनुसार आणि स्थापित बिल्डनुसार API ची पडताळणी केली आहे. तुम्ही वेगळी आवृत्ती निश्चित केल्यास, पद्धती उपलब्ध आहेत याची खात्री करा (`as_agent` च्या तुलनेत `create_agent`).
- **धडा 08 मधील वर्कफ्लो नोटबुक 04** जाणीवपूर्वक ठेवते `AzureAIAgentClient` (येथून `agent-framework-azure-ai`) कारण ते Microsoft Foundry Agent Service वरील होस्ट केलेली साधने वापरते (Bing grounding, code interpreter); हे आधीपासूनच Responses-आधारित आहे.
- **..NET चे डीफॉल्ट डिप्लॉयमेंट.** धडा 08 मधील दोन dotNET वर्कफ्लो नमुन्यांमध्ये आधी विशिष्ट मॉडेलचे नाव थेट कोडमध्ये लिहिलेले होते; आता त्यांचे डीफॉल्ट असे आहे `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). नमुन्याला मल्टिमोडल/दृश्य इनपुटची आवश्यकता असल्यास, `AZURE_OPENAI_DEPLOYMENT` योग्य मॉडेलवर सेट करा.
- **Foundry Local** OpenAI-सुसंगत **Chat Completions** एंडपॉइंट उपलब्ध करते आणि स्थानिक विकासासाठी आहे; पूर्ण Responses API वैशिष्ट्य संचासाठी Azure OpenAI / Microsoft Foundry वापरा.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->