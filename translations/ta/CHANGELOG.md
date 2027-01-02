# மாற்றப் பதிவு

இதில் குறிப்பிடத்தக்க அனைத்து மாற்றங்களும் **தொடக்கநிலையாளர்களுக்கான AI முகவர்கள்** பாடநெறி இந்தக் கோப்பில் ஆவணப்படுத்தப்பட்டுள்ளது.

## [Released] — 2026-12-07

### சேர்க்கப்பட்டது

- **தனிப்பட்ட கணக்கைப் பயன்படுத்தி Azure-இல் உள்நுழைவதற்கான வழிகாட்டுதல்** இல் [பாடநெறி அமைப்பு](./00-course-setup/README.md); இதில் டெனன்ட் தேர்வு, விருப்பத்தேர்வான டெனன்ட் பின் செய்தல், Foundry திட்ட அணுகல், அமைப்பு சரிபார்ப்பு மற்றும் அங்கீகாரச் சிக்கல் தீர்வு ஆகியவை அடங்கும்.
- **இயக்கத் தயாரான Foundry prompt-agent மற்றும் Copilot harness எடுத்துக்காட்டுகள்** பாடம் 02-இல் சேர்க்கப்பட்டுள்ளன; prompt, hosted மற்றும் பிற Microsoft agent வகைகளை ஒப்பிடும் வழிகாட்டுதலும் இதில் உள்ளது.
- **விருப்பத்தேர்வான தொலைநிலை A2A சார்புகள்** இல் [பாடம் 11](./11-agentic-protocols/README.md)இல் சேர்க்கப்பட்டுள்ளன; அதன் workflow notebook செயல்முறைக்குள் நடைபெறும் கூட்டுப்பணியை விளக்குவதால், இயல்புநிலைப் பாடநெறி நிறுவலிலிருந்து தனியாக வைக்கப்பட்டுள்ளன.
- **பாடம் 08-இன் ஒரேநேரப் பயண எடுத்துக்காட்டு திருத்தப்பட்டது** இதனால் திட்டமிடுபவர் தனித்துச் செயல்படுகிறார், ஒவ்வொரு ஸ்ட்ரீம் செய்யப்பட்ட பதிலும் அதன் executor ID-யால் குறிக்கப்படுகிறது, மேலும் வழிகாட்டி notebook-இன் fan-out graph-க்கு ஏற்ப அமைந்து, வரிசைச் சார்பை எப்போது பயன்படுத்துவது என்பதையும் விளக்குகிறது.

### மாற்றப்பட்டது

- **பாடநெறி மேலோட்டமும் கற்றல் வழிகாட்டுதலும் புதுப்பிக்கப்பட்டன** முதன்மை README மற்றும் [படிப்பு வழிகாட்டி](./STUDY_GUIDE.md)ஆகியவற்றில்; Foundry, நேரடி Azure OpenAI மற்றும் உள்ளூர் வழங்குநர் வழிகளைத் தெளிவுபடுத்தி, பாடங்களுக்கான முன்தேவைகளுக்கான இணைப்புகளும் சேர்க்கப்பட்டன.
- **Foundry-ஐப் பயன்படுத்தும் Python Agent Framework notebook-களுக்கான அங்கீகாரம் ஒருமைப்படுத்தப்பட்டது** விருப்பத்தேர்வான டெனன்ட் இலக்கிடல் மற்றும் செயல்படுத்தக்கூடிய முன்சோதனைகளுடன் Azure CLI சான்றுகளைப் பயன்படுத்தும் வகையில். நேரடி Azure அமைப்புகளோ சான்றுகளோ சேர்க்கப்படவில்லை.
- **இயல்புநிலை SDK சார்பு பதிப்புக் கட்டுப்பாடுகள் புதுப்பிக்கப்பட்டன** மேலும் விருப்பத்தேர்வான A2A adapter மற்றும் SDK ஆகியவை தனித்தனியாக ஆவணப்படுத்தப்பட்டன `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **பாடம் 11 MCP சேவையகம் MCP SDK 2.x-க்கு மாற்றப்பட்டது `MCPServer` API**, மேலும் அதன் நேரடி கிளையண்ட் புதுப்பிக்கப்பட்டது `streamable_http_client`க்காகவும், Chainlit டெமோவின் MCP 1.x சார்புத் தொகுப்பு தனிமைப்படுத்தப்பட்டது. நெறிமுறை எடுத்துக்காட்டு, நீக்கப்பட்ட server-initiated sampling அல்லது logging அறிவிப்புகளைப் பயன்படுத்தாமல் முன்னேற்றத்தையும் elicitation-ஐயும் விளக்குகிறது.
- **smoke-test அங்கீகார வழிகாட்டுதல் திருத்தப்பட்டது** டெவலப்பரின் Foundry User பங்குக்குப் பதிலாக, workload identity-க்கு Foundry Agent Consumer-ஐப் பயன்படுத்தும் வகையில்.

### சரிபார்ப்பும் வரம்புகளும்

- தற்போதைய root மற்றும் தனிமைப்படுத்தப்பட்ட Chainlit சார்புத் தொகுப்புகள் வெற்றிகரமாகத் தீர்க்கப்பட்டன `pip install --dry-run`; வெளியிடப்பட்ட package index-கள், pin செய்யப்பட்ட Agent Framework, Azure மற்றும் MCP பதிப்புகள் தற்போதையவை என்பதை உறுதிப்படுத்தின.
- ஆறு MCP event-store சோதனைகள் வெற்றியடைந்தன. MCP SDK 2.3.0-இல் loopback ஒருங்கிணைப்பு இயக்கம் கருவிகளைப் பட்டியலிட்டது, elicitation-ஐ ஏற்றுக்கொண்டது, மூன்று சேவையகக் கருவிகளையும் இயக்கியது, முன்னேற்ற callback-களையும் பெற்றது; உள்ளூர் சோதனை முகவர்களைப் பயன்படுத்தி Agent Framework Core 1.26.0-இலும் ஒரேநேரப் பயண graph வெற்றியடைந்தது.
- முந்தைய நேரடி சரிபார்ப்பில், பத்து முக்கிய Python Agent Framework notebook-களும் பாடம் 02-இன் prompt-agent மற்றும் harness எடுத்துக்காட்டுகளும் சோதிக்கப்பட்டன; அங்கீகாரத்தை மையமாகக் கொண்ட ஐந்து சோதனைகளும் வெற்றியடைந்தன. இது தற்போதைய சார்புப் புதுப்பிப்புக்கு முந்தையது; தற்போதைய pin-களில் ஒவ்வொரு notebook-உம் வெற்றியடைகிறது என்பதை இது உறுதிப்படுத்தாது.
- விருப்பத்தேர்வான A2A தொகுப்புகள் இரண்டும் சார்புச் சோதனைகளிலும் உள்ளூர் கிளையண்ட் உருவாக்கத்திலும் வெற்றியடைந்தன. தொலைநிலை A2A இயங்குதன்மை சோதிக்கப்படவில்லை.
- தனிப்பட்ட கணக்கில் உள்நுழைதல், hosted Foundry செயலாக்கம், Azure-ஆதரவு notebook இயக்கங்கள், பாடம் 08-இன் Bing இணைப்பு workflow மற்றும் hosted-agent வெளியீடு ஆகியவை நேரடியாகச் சோதிக்கப்படவில்லை; பாடம் 08 workflow உள்ளூர் சோதனை முகவர்களுடன் செயல்படுத்திப் பார்க்கப்பட்டது.
- நேரடி திட்ட அமைப்புகளோ சான்றுகளோ சேர்க்கப்படவில்லை; மொழிபெயர்ப்புக் கோப்புகளும் மாற்றப்படவில்லை.

## [Released] — 2026-12-02

### சேர்க்கப்பட்டது

- **Microsoft agent வகைகளின் மேலோட்டம்** இல் [பாடம் 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): Microsoft 365 Copilot declarative/custom engine agent-களையும் Microsoft Foundry prompt, voice-based prompt மற்றும் hosted agent-களையும் ஒப்பிடும் அட்டவணைகள்; Microsoft Copilot harness (முன்னோட்ட) இயக்கநேர வழிகாட்டுதல்; தேர்வு வழிகாட்டியும் அறிவுச் சரிபார்ப்புக்கான மூன்று கேள்விகளும்.
- **குறுக்கு இணைப்புகள்** இலிருந்து [பாடம் 01](./01-intro-to-ai-agents/README.md), [பாடம் 14](./14-microsoft-agent-framework/README.md)ஆகியவற்றுக்கும் [பாடம் 16](./16-deploying-scalable-agents/README.md)ஆகியவற்றுக்கும்; மேலும் பாடங்கள் 12 மற்றும் 13-இல் context engineering மற்றும் memory பற்றிய இணைப்புகளும் சேர்க்கப்பட்டுள்ளன.

### மாற்றப்பட்டது

- **பாடம் 02 சேவை வழிகாட்டுதல்** இப்போது Microsoft Foundry Agent Service-ஐப் பயன்படுத்துகிறது (முன்பு Azure AI Agent Service என அழைக்கப்பட்டது); பொதுவான public-preview கூற்று நீக்கப்பட்டுள்ளது; பாடநெறியின் V2 stack-ஐ பழைய thread/run SDK எடுத்துக்காட்டுகளிலிருந்து வேறுபடுத்தி, தற்போதைய ஆவணங்களுக்கான இணைப்புகளும் சேர்க்கப்பட்டுள்ளன.
- **பாடம் 16 hosting வழிகாட்டுதல்** hosted agent-இல் orchestration-ஐ சொந்தமாக நிர்வகிப்பதையும் prompt agent-இல் Foundry நிர்வகிக்கும் orchestration-ஐயும் இப்போது வேறுபடுத்திக் காட்டுகிறது. Microsoft Copilot harness முன்னோட்டம், production workload-களுக்குப் பரிந்துரைக்கப்படவில்லை.
- **தற்போதைய மூலத் தகவல் திருத்தங்களில்** ஆதரிக்கப்படும் Microsoft 365 declarative-agent பயன்பாட்டு நிலைகளுக்கான பரிந்துரைக்கப்பட்ட pro-code பாதையாக Work IQ Dev Tools-ஐக் குறிப்பிடுவதும், standard-harness agent-இலிருந்து harness-ஆல் இயக்கப்படும் agent-ஐ உருவாக்கும் Copilot Studio-வின் விருப்பத்தேர்வும் அடங்கும்.

### குறிப்புகளும் அறியப்பட்ட வரம்புகளும்

- Foundry declarative workflow-கள் (முன்னோட்ட) நிறுத்தப்பட்டன **2026 டிசம்பர் 1**; ; மேலோட்டப் பகுதி Microsoft Agent Framework-இன் code-based orchestration மற்றும் இடம்பெயர்வு வழிகாட்டுதலைச் சுட்டுகிறது.
- ஆதாரங்கள் சரிபார்க்கப்பட்ட தேதி **2026 டிசம்பர் 2**. குறியீட்டு எடுத்துக்காட்டுகள், notebook-கள், சார்புகள் மற்றும் CI ஆகியவை மாற்றப்படவில்லை. மொழிபெயர்ப்புகளும் மொழிபெயர்க்கப்பட்ட படங்களும் merge ஆன பிறகு Co-op Translator-க்கு விடப்பட்டுள்ளன.

## [Released] — 2026-07-14

இந்த வெளியீடு, புதிதாக deprecated செய்யப்பட்ட இரண்டு model-களிலிருந்து பாடநெறியை மாற்றி, மீதமுள்ள பாட notebook-களை நிலையான Microsoft Agent Framework API-க்கு மாற்றுகிறது; மேலும் நேரடி Microsoft Foundry deployment-ஐப் பயன்படுத்தி Python notebook-களைச் சரிபார்க்கிறது.

### மாற்றப்பட்டது

- **deprecated செய்யப்பட்ட model-களிலிருந்து மாறியது (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** இரண்டும் `gpt-4.1` மற்றும் `gpt-4.1-mini` இப்போது deprecated செய்யப்பட்டுள்ளன (வெளியிடப்பட்ட நிறுத்தத் தேதி **2026 அக்டோபர் 14**). பாடநெறியில் உள்ள ஒவ்வொரு குறிப்பும் மாற்றப்பட்டது (ஆவணங்கள், `.env.example`Python/.NET notebook-கள் மற்றும் எடுத்துக்காட்டுகள்) deprecated செய்யப்படாத `gpt-5-mini`ஆகியவற்றால். பாடம் 16-இன் model-routing எடுத்துக்காட்டு, சிறிய/மற்றும் பெரியவற்றுக்கு இடையிலான வேறுபாட்டைத் தக்கவைத்து `gpt-5-nano` (சிறிய) மற்றும் `gpt-5-mini` (பெரிய)ஆகியவற்றைப் பயன்படுத்துகிறது. மூன்றாம் தரப்பு கோப்புகள் உள்ளடக்கப்பட்டவை ([15-browser-use/llms.txt](../../15-browser-use/llms.txt))ஆகியவை, வரலாற்று GitHub Models உரை மற்றும் `azure-openai-to-responses` திறனுக்கான குறிப்புகள் ஆகியவை வேண்டுமென்றே மாற்றப்படாமல் விடப்பட்டன.
- **பாடம் 14 handoff notebook நிலையான API-க்கு மாற்றப்பட்டது.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) இப்போது இதைப் பயன்படுத்துகிறது `agent_framework.orchestrations.HandoffBuilder` உடன் `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`அடிப்படையிலான streaming-ஐயும், நீக்கப்பட்ட 1.0-க்கு முந்தையவற்றை மாற்றியமைத்தும் `FoundryChatClient` (நீக்கப்பட்ட `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` குறியீடுகளை).
- **பாடம் 14 human-in-the-loop notebook நிலையான API-க்கு மாற்றப்பட்டது.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) இப்போது இதன் மூலம் இடைநிறுத்துகிறது `ctx.request_info(...)` + `@response_handler` (நீக்கப்பட்டவற்றுக்குப் பதிலாக `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`)உடன் உருவாக்குகிறது `WorkflowBuilder(start_executor=..., output_executors=[...])`கட்டமைக்கப்பட்ட வெளியீட்டை இதன் வழியாக இயக்குகிறது `default_options={"response_format": ...}`மேலும் notebook-ஐக் கண்காணிப்பின்றி இயக்குவதற்காக script செய்யப்பட்ட பதிலைப் பயன்படுத்துகிறது (தடுக்கும் `input()`).
- **சூழல் உள்ளமைவு** ([.env.example](../../.env.example)): model deployment பெயர்கள் மாற்றப்பட்டன `gpt-5-mini`; சேர்க்கப்பட்டது `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (பாடம் 16 routing) முன்பு விடுபட்டிருந்த `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (பாடம் 15 browser-use).
- **சார்புகள்** ([requirements.txt](../../requirements.txt)): pin செய்யப்பட்டது `agent-framework`, `agent-framework-foundry`மற்றும் `agent-framework-openai` க்கு `~=1.10.0` சுயஒத்திசைவான, சரிபார்க்கப்பட்ட தொகுப்பாக (1.11.0-இல், இந்தப் பாடங்கள் பயன்படுத்தும் இடைமுகங்களில் பரிசோதனைக்குரிய முறிவை ஏற்படுத்தும் மாற்றங்கள் உள்ளன).

### குறிப்புகளும் அறியப்பட்ட வரம்புகளும்

- **நேரடி Microsoft Foundry-ஐப் பயன்படுத்திச் சரிபார்க்கப்பட்டது.** Python notebook-கள் தலைப்பில்லா முறையில் இயக்கப்பட்டன `nbconvert` இதைப் பயன்படுத்தி, Microsoft Foundry திட்டத்தில் `gpt-5-mini` (மற்றும் `gpt-5-nano` பாடம் 16 routing-க்காக). உங்கள் சொந்த திட்டத்தில் அதற்குச் சமமான, deprecated செய்யப்படாத model-களை deploy செய்யுங்கள்; notebook-கள் deployment பெயரை இதிலிருந்து வாசிக்கின்றன `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **சில பாடங்களுக்கு இன்னும் கூடுதல் வளங்கள் தேவை.** பாடம் 05-க்கு Azure AI Search தேவை; பாடம் 08-இன் Bing-grounding workflow-க்கு (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) Bing இணைப்பும் Microsoft Foundry Agent Service hosted கருவிகளும் தேவை; பாடம் 13-இல் (Cognee) மற்றும் பாடம் 17-இல் (Foundry Local) ஆகியவற்றுக்கு அவற்றுக்கான தனிப்பட்ட இயக்கநேரங்கள் தேவை.

## [Released] — 2026-07-13

இந்த வெளியீடு, deployment பயணத்தை நிறைவு செய்யும் இரண்டு புதிய பாடங்களைச் சேர்க்கிறது — முகவர்களை Microsoft Foundry-ஐப் பயன்படுத்தி விரிவாக்குவதும், ஒரு workstation-க்கு சுருக்குவதும் — மேலும் smoke-test pipeline, புதுப்பிக்கப்பட்ட பாடநெறி வழிசெலுத்தல், கற்றோருக்கான புதிய திறன்கள் மற்றும் புதுப்பிக்கப்பட்ட branding ஆகியவற்றையும் கொண்டுள்ளது.

### சேர்க்கப்பட்டது

- **பாடம் 16 — Microsoft Foundry மூலம் விரிவாக்கக்கூடிய முகவர்களை deploy செய்தல்.** புதிய பாடம் [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) மற்றும் இயக்கத் தயாரான notebook [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) உற்பத்தி நிலைக்கான வாடிக்கையாளர் ஆதரவு முகவரை உருவாக்குகிறது (கருவிகள், RAG, memory, model routing, பதில் caching, மனித ஒப்புதல், மதிப்பீட்டு வாயில் மற்றும் OpenTelemetry tracing)உடன் development/deployment/இயக்கநேர Mermaid வரைபடங்கள், அறிவுச் சரிபார்ப்பு, பணிப்பணி மற்றும் சவால் ஆகியவற்றையும் கொண்டுள்ளது.
- **பாடம் 17 — Foundry Local மற்றும் Qwen மூலம் உள்ளூர் AI முகவர்களை உருவாக்குதல்.** புதிய பாடம் [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) மற்றும் notebook [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) முழுமையாக சாதனத்திலேயே இயங்கும் பொறியியல் உதவியாளரை உருவாக்குகிறது (Foundry Local வழியாக Qwen function calling, sandbox செய்யப்பட்ட கோப்புக் கருவிகள், Chroma-வுடன் உள்ளூர் RAG, விருப்பத்தேர்வான உள்ளூர் MCP)உடன் உள்ளூரில் மட்டுமே இயங்கும் / உள்ளூர்-RAG / கருவி அழைப்பு வரைபடங்கள், அறிவுச் சரிபார்ப்பு, பணிப்பணி மற்றும் சவால் ஆகியவற்றையும் கொண்டுள்ளது.
- **Smoke-test pipeline.** புதிய [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) workflow [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) மேலும் ஒவ்வொரு பாடத்திற்குமான பட்டியல்கள் [tests/](./tests/README.md) ஆகியவற்றின் கீழ், பாடங்கள் 01, 04, 05 மற்றும் 16-இல் deploy செய்யக்கூடிய முகவர்களுக்காகச் சேர்க்கப்பட்டுள்ளன; ஒவ்வொரு பட்டியலையும் அதன் பாடத்துடனும் hosted-agent பெயருடனும் இணைக்கும் index README-யும் உள்ளது. பாடம் 16-இல் "Smoke Test-களுடன் Deploy செய்யப்பட்ட முகவரைச் சரிபார்த்தல்" என்ற பகுதி சேர்க்கப்பட்டுள்ளது; பாடங்கள் 01/04/மற்றும் 05-இல் விருப்பத்தேர்வான smoke-test சுட்டி சேர்க்கப்பட்டுள்ளது.
- **கற்றோருக்கான திறன்கள்.** இதன் கீழ் புதிய Agent Skills `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (ஆகியவை, பாடங்கள் 16 மற்றும் 17-இன் வழிகாட்டுதலைத் தொகுத்துள்ளன)மேலும் [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (நேரடி Microsoft Foundry மற்றும் / Azure OpenAI அமைப்பைப் பயன்படுத்தி notebook எடுத்துக்காட்டுகளை எவ்வாறு சரிபார்ப்பது என்பதையும் கொண்டுள்ளது).
- **Notebook சரிபார்ப்பு இயக்கி.** புதிய [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) இதன் மூலம் ஒவ்வொரு Python notebook-உம் தலைப்பில்லா முறையில் இயக்கப்படுகிறது `nbconvert` மேலும் PASS/FAIL அட்டவணையையும் (உடன் `results.json`)இது repo root மற்றும் Python-ஐத் தானாகக் கண்டறிந்து, பாடநெறி சாராத notebook-களைத் தவிர்க்கிறது (`.venv`, `site-packages`, `translations`skill template வளங்கள்) மற்றும் `.NET` இயல்புநிலையாக notebook-களைத் தவிர்த்து, ஆதரவையும் வழங்குகிறது `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`மற்றும் `-Python`.
- **பாடநெறி வழிசெலுத்தல்.** முந்தைய/அடுத்த பாட இணைப்புகள் பாடங்கள் 11–15-க்கு சேர்க்கப்பட்டன (முன்பு விடுபட்டிருந்தவை) இதனால் முழுப் பாடநெறியும் இரு திசைகளிலும் 00 → 18 எனத் தொடர்கிறது.
- **புதிய சிறுபடங்கள்.** பாடங்கள் 16 மற்றும் 17-க்கான சிறுபடங்களும், புதுப்பிக்கப்பட்ட களஞ்சிய சமூகப் படமும் [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (இப்போது இரண்டு புதிய பாடங்களையும் விளம்பரப்படுத்துகிறது; `aka.ms/ai-agents-beginners` URL).
- **சார்புகள்** ([requirements.txt](../../requirements.txt)): சேர்க்கப்பட்டது `foundry-local-sdk` மற்றும் `chromadb` பாடம் 17-க்காக.

### மாற்றப்பட்டது

- **முதன்மை [README.md](./README.md)** பாட அட்டவணை: பாடங்கள் 16 மற்றும் 17 இப்போது அவற்றின் உள்ளடக்கத்துடன் இணைக்கப்பட்டுள்ளன (முன்பு "விரைவில்" என்று இருந்தவை); களஞ்சியப் படம் இதற்கு மேம்படுத்தப்பட்டது `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: பாடம்-வாரியான வழிகாட்டி மற்றும் கற்றல் பாதைகளில் பாடங்கள் 16 மற்றும் 17 சேர்க்கப்பட்டன; மேலும் "Deploy செய்யப்பட்ட முகவர்களை Smoke Test-களுடன் சரிபார்த்தல்" என்ற பகுதியும் சேர்க்கப்பட்டது.
- **[AGENTS.md](./AGENTS.md)**: பாடங்களின் எண்ணிக்கை/விளக்கம் (00–18)புதுப்பிக்கப்பட்டது; smoke-test சரிபார்ப்புப் பகுதி சேர்க்கப்பட்டது, மேலும் பாடம் 16/மற்றும் 17-க்கான எடுத்துக்காட்டு பெயரிடும் முறைகளும் சேர்க்கப்பட்டன.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "முந்தைய பாடம்" இப்போது பாடம் 17-ஐச் சுட்டுகிறது (முன்பு பாடம் 15-ஐச் சுட்டியது), இதனால் தொடர் நிறைவடைகிறது.
- **நிராகரிக்கப்படாத மாடல்களில் மாடல் குறிப்புகளைத் தரப்படுத்தியது.** அனைத்து `gpt-4o` / `gpt-4o-mini` குறிப்புகளையும் பாடநெறி முழுவதும் (ஆவணங்கள், `.env.example`Python/.NET நோட்புக்குகள் மற்றும் மாதிரிகள்) இவற்றால் `gpt-4.1-mini` — `gpt-4o` (அனைத்து பதிப்புகளும்) 2026-இல் ஓய்வுபெறுகிறது. பாடம் 16-இன் மாடல் வழிமாற்று எடுத்துக்காட்டு ஒரு சிறிய/பெரிய வேறுபாட்டை `gpt-4.1-mini` (சிறிய) மற்றும் `gpt-4.1` (பெரிய)மாடல்களைப் பயன்படுத்தித் தக்கவைக்கிறது. Python நோட்புக்குகள் இப்போது மாடல் பெயரை நேரடியாகக் குறிப்பிடுவதற்குப் பதிலாகச் சூழல் மாறிகளிலிருந்து தேர்ந்தெடுக்கின்றன (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) .

### குறிப்புகளும் அறியப்பட்ட வரம்புகளும்

- **அனுமதியைச் சோதித்துப் பார்க்கவும்.** Azure OIDC ரகசியங்களை உள்ளமைக்கவும் (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) மற்றும் பணிச்சுமை அடையாளத்திற்கு **Foundry Agent Consumer** என ஒவ்வொரு இலக்கு முகவரிலும் அல்லது பல முகவர்களைச் சோதிக்கும்போது திட்ட அளவிலும் ஒதுக்கவும். பணிச்சுமை அடையாளத்திற்கு உருவாக்குநரின் **Foundry User** பங்கு தேவையில்லை. காண்க: [சோதனைகள்/README.md](./tests/README.md).
- **பாடம் 17 உள்ளகப் பயன்பாட்டுக்கு மட்டுமே.** இதற்கு Foundry Responses endpoint இல்லை; எனவே சோதனைச் செயல் பொருந்தாது. உங்கள் கணினியில் நோட்புக்கை இயக்கி சரிபார்க்கவும்.

## [Released] — 2026-07-06

இந்த வெளியீடு பாடநெறியை **Azure OpenAI Responses API**, எனும் பெயருக்கு மாற்றுகிறது; தயாரிப்புப் பெயரிடலை **Microsoft Foundry** எனவும் **Microsoft Agent Framework (MAF)**, எனவும் தரப்படுத்துகிறது; GitHub Models-ஐ ஓய்வுபெறச் செய்து, SDK பதிப்புகளைப் புதுப்பித்து, உள்ளக மாடல்கள் மற்றும் பிற கட்டமைப்புகளை Foundry-இல் வழங்குவது குறித்த புதிய உள்ளடக்கத்தையும் சேர்க்கிறது.

### சேர்க்கப்பட்டவை

- **இடமாற்றத் திறன்** — நிறுவப்பட்டது: [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (இலிருந்து [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) என்பதன் கீழ் `.agents/skills/`, அதன் குறிப்புகள் மற்றும் ஸ்கேனர் ஸ்கிரிப்ட் உட்பட.
- **Foundry Local (சாதனத்திலேயே மாடல்களை இயக்குதல்)** — புதிய “மாற்று வழங்குநர்: Foundry Local” பகுதி [00-course-setup/README.md](./00-course-setup/README.md) நிறுவலை உள்ளடக்கியது (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`மற்றும் இணைப்பதையும் `FoundryLocalManager` Microsoft Agent Framework-க்கு, இதன் வழியாக `OpenAIChatClient`.
- **LangChain வழங்கல் / Microsoft Foundry-இல் LangGraph முகவர்கள்** — புதிய பகுதி [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) மேலும் இயக்கக்கூடிய மாதிரி [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) பயன்படுத்துகிறது `langchain-azure-ai[hosting]` மற்றும் `ResponsesHostServer` (எனும் `/responses` நெறிமுறையை), இதன் அடிப்படையில் [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — புதிய “நிஜ உலக எடுத்துக்காட்டு: Microsoft Project Opal” பகுதி [15-browser-use/README.md](./15-browser-use/README.md) Opal-ஐ நிறுவனங்களுக்கான கணினிப் பயன்பாட்டு முகவராகக் காட்டி, பாடநெறிக் கருத்துகளுடன் தொடர்புபடுத்துகிறது (மனிதர்-செயல்முறை இடையீடு, நம்பிக்கை/பாதுகாப்பு, திட்டமிடல், திறன்கள்).
- **பாடம் 02-க்கான இரண்டாவது Python மாதிரி** — சேர்க்கப்பட்டது [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (“மாற்றப்பட்டவை” பகுதியைக் காண்க — முந்தைய Semantic Kernel நோட்புக்கிலிருந்து மாற்றப்பட்டது) மேலும் பாடத்தின் README-இல் இணைக்கப்பட்டது.
- **மாடல்கள் மற்றும் வழங்குநர்கள்** பகுதி சேர்க்கப்பட்டது [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### மாற்றப்பட்டவை

- **Chat Completions → Responses API (Python).** மாடலை நேரடியாக அழைத்த மாதிரிகள் Chat Completions-இலிருந்து Responses API-க்கு மாற்றப்பட்டன (`client.responses.create(input=..., store=False)`, `resp.output_text`), பயன்படுத்தி `OpenAI` நிலையான Azure OpenAI-க்கு எதிரான client `/openai/v1/` endpoint (இல்லை `api_version`). பாதிக்கப்பட்ட மாதிரிகள்:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — முழுமையான function-calling வழிகாட்டி (கருவி schema Responses வடிவத்திற்கு மாற்றப்பட்டது; கருவி முடிவுகள் `function_call_output`, `max_output_tokens`ஆகத் திருப்பி வழங்கப்படுகின்றன, முதலியன.).
- **GitHub Models → Azure OpenAI.** GitHub Models காலாவதியானது (ஓய்வுபெறும் **ஜூலை 2026**) மற்றும் Responses API-ஐ ஆதரிக்காது. GitHub Models-ஐப் பயன்படுத்திய அனைத்து குறியீட்டுப் பாதைகளும் Azure OpenAI-க்கு மாற்றப்பட்டன / Python மற்றும் .NET மாதிரிகள் முழுவதும் Microsoft Foundry:
  - Python: பாடம் 08 பணிச்சுற்று நோட்புக்குகள் (`01`–`03`), பாடம் 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + துணை `.md` ஆவணங்கள், மற்றும் பாடம் 08-இன் dotNET பணிச்சுற்று நோட்புக்குகள்/`.md` (`01`–`03`) இப்போது பயன்படுத்துகின்றன `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` உடன் `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** முந்தையது `02-semantic-kernel.ipynb` Azure OpenAI உடன் Microsoft Agent Framework-ஐப் பயன்படுத்துமாறு மறுஎழுதப்பட்டது (Responses API) என மறுபெயரிடப்பட்டது `02-python-agent-framework-azure-openai.ipynb`.
- **தரப்படுத்தப்பட்டது `FoundryChatClient` + `as_agent`.** குறிப்பிட்ட README மற்றும் நோட்புக் குறியீடு `AzureAIProjectAgentProvider` பாடம் 01 மற்றும் கட்டமைப்பின் சொந்த மாதிரிகளில் பயன்படுத்தப்படும் நிலையான முறைக்கு: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` உடன் `provider.as_agent(...)`பாடம் 02–14-இன் README-கள் மற்றும் நோட்புக்குகள் முழுவதும் புதுப்பிக்கப்பட்டது (எ.கா., பாடம் 13 நினைவகம், பாடம் 14-இன் அனைத்து நோட்புக்குகளும், `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **தயாரிப்புப் பெயரிடல்.** ஆங்கில உள்ளடக்கம் முழுவதும் மறுபெயரிடப்பட்டது:
  - “Azure AI Foundry” / “Azure AI Studio” → **Microsoft Foundry**
  - “Azure AI Agent Service” → **Microsoft Foundry Agent Service**
  - (மாற்றமின்றி: “Azure OpenAI”, “Azure AI Search”, “Azure AI Inference” மற்றும் சூழல் மாறிப் பெயர்கள்.)
- **சார்புகள்** ([requirements.txt](../../requirements.txt)):
  - நிலையான பதிப்புக்குக் கட்டுப்படுத்தப்பட்டது `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - நிலையான பதிப்புக்குக் கட்டுப்படுத்தப்பட்டது `openai>=1.108.1` (Responses API-க்கான குறைந்தபட்சம்).
  - நீக்கப்பட்டது `azure-ai-inference` (இது மாற்றப்பட்ட GitHub Models மாதிரிகளில் மட்டுமே பயன்படுத்தப்பட்டது).
- **சூழல் உள்ளமைவு** ([.env.example](../../.env.example)): GitHub Models மாறிகள் நீக்கப்பட்டன (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`)சேர்க்கப்பட்டது `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`, விருப்பத்தேர்வாக `AZURE_OPENAI_API_KEY`; பெயரிடல் Microsoft Foundry எனப் புதுப்பிக்கப்பட்டது.
- **ஆவணங்கள்** — புதுப்பிக்கப்பட்டது [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md), மற்றும் [STUDY_GUIDE.md](./STUDY_GUIDE.md) மேற்கண்டவற்றுக்காக (அமைப்பு சூழல் மாறிகள், சரிபார்ப்புத் துணுக்கு, வழங்குநர் வழிகாட்டல், பெயரிடல்).

### நீக்கப்பட்டது

- அமைப்பு ஆவணங்களிலிருந்து GitHub Models அறிமுகப் படிகளும் சூழல் மாறிகளும் (Azure OpenAI-ஆல் மாற்றப்பட்டவை / Microsoft Foundry).

### பாதுகாப்பு / தனியுரிமை (பொதுப் பகிர்வு சுத்திகரிப்பு)

- உண்மையான **Azure சந்தா ID**, வளக் குழு / வளப் பெயர்கள் மற்றும் Bing இணைப்பு ID ஆகியவற்றை வெளியிட்டிருந்த Jupyter நோட்புக் இயக்க வெளியீடுகள்; மேலும் உருவாக்குநரின் **உள்ளகக் கோப்பு பாதைகள் மற்றும் பயனர்பெயர்கள்**, இதில்:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- கண்காணிக்கப்படும் ஆங்கில உள்ளடக்கத்தில் API விசைகள், டோக்கன்கள், சந்தா ID-கள் அல்லது தனிப்பட்ட பாதைகள் எதுவும் மீதமில்லை எனச் சரிபார்க்கப்பட்டது (மீதமுள்ளவை `GITHUB_TOKEN` என்பவை பணிச்சுற்றுகளில் உள்ள GitHub Actions டோக்கனும், பாடம் 11 அமைப்பில் உள்ள GitHub MCP server PAT-உம் ஆகும் — இவை இரண்டும் முறையானவை; GitHub Models-உடன் தொடர்பற்றவை).

### குறிப்புகளும் அறியப்பட்ட வரம்புகளும்

- **இயக்கப்படவில்லை/தொகுக்கப்படவில்லை.** இவை API/பெயரிடல் துல்லியத்திற்காகப் புதுப்பிக்கப்பட்ட கல்வி மாதிரிகள்; நேரடி Azure வளங்களில் இயக்கப்படவில்லை, மேலும் இந்தச் சூழலில் .NET மாதிரிகள் தொகுக்கப்படவில்லை. உங்கள் சொந்த Microsoft Foundry / Azure OpenAI deployment-ஐக் கொண்டு சரிபார்க்கவும்.
- **மாடல் deployment, Responses API-ஐ ஆதரிக்க வேண்டும்.** போன்ற deployment-ஐப் பயன்படுத்தவும் `gpt-4.1-mini`, `gpt-4.1`, அல்லது `gpt-5.x` மாடலைப் பயன்படுத்தவும். பழைய மாடல்கள் Responses-இன் அடிப்படைச் செயல்பாடுகளை ஆதரிக்கும்; ஆனால் எல்லா அம்சங்களையும் ஆதரிக்காது.
- **முகவர் கட்டமைப்புப் பதிப்பு.** மாதிரிகள் சமீபத்திய MAF-ஐ இலக்காகக் கொண்டுள்ளன (`>=1.10.0`). நிலையான முகவர் உருவாக்க அழைப்பு `client.as_agent(...)`; API-கள் கட்டமைப்பின் வெளியிடப்பட்ட ஆவணங்கள் மற்றும் நிறுவப்பட்ட உருவாக்கத்துடன் சரிபார்க்கப்பட்டன. வேறு பதிப்பைக் குறிப்பிட்டால், முறைகள் கிடைப்பதை உறுதிப்படுத்தவும் (`as_agent` எதிராக `create_agent`).
- **பாடம் 08 பணிச்சுற்று நோட்புக் 04** வேண்டுமென்றே தக்கவைக்கிறது `AzureAIAgentClient` (இலிருந்து `agent-framework-azure-ai`) ஏனெனில் இது Microsoft Foundry Agent Service வழங்கும் கருவிகளைப் பயன்படுத்துகிறது (Bing grounding, code interpreter); இது ஏற்கெனவே Responses அடிப்படையிலானது.
- **..NET இயல்புநிலை deployment.** பாடம் 08-இன் இரண்டு dotNET பணிச்சுற்று மாதிரிகள் முன்பு குறிப்பிட்ட மாடலை நேரடியாகப் பயன்படுத்தின; இப்போது அவை இயல்பாக `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`)என மாறுகின்றன. ஒரு மாதிரி பல்மாதிரி/பார்வை உள்ளீட்டைப் பயன்படுத்தினால், அமைக்கவும் `AZURE_OPENAI_DEPLOYMENT` பொருத்தமான மாடலுக்கு.
- **Foundry Local** OpenAI-உடன் இணக்கமான **Chat Completions** endpoint-ஐ வழங்குகிறது; இது உள்ளக மேம்பாட்டுக்காக உருவாக்கப்பட்டது. முழுமையான Responses API அம்சத் தொகுப்புக்கு Azure OpenAI-ஐப் பயன்படுத்தவும் / Microsoft Foundry-ஐப் பயன்படுத்தவும்.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->