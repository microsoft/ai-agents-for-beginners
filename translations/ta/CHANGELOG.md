# மாற்றப் பதிவு

குறிப்பிடத்தக்க அனைத்து மாற்றங்களும் **தொடக்கநிலையாளர்களுக்கான AI முகவர்கள்** பாடநெறிக்கான இந்தக் கோப்பில் ஆவணப்படுத்தப்பட்டுள்ளன.

## [Released] — 2026-12-07

### சேர்க்கப்பட்டவை

- **தனிப்பட்ட கணக்கு மூலம் Azure உள்நுழைவுக்கான வழிகாட்டல்** இடம்பெறும் பகுதி [பாடநெறி அமைப்பு](./00-course-setup/README.md): டெனன்ட் தேர்வு, விருப்பமான டெனன்ட் பிணைப்பு, Foundry திட்ட அணுகல், அமைப்பு சரிபார்ப்பு மற்றும் அங்கீகாரச் சிக்கல்களைத் தீர்ப்பது ஆகியவை இதில் அடங்கும்.
- **இயக்கக்கூடிய Foundry prompt-agent மற்றும் Copilot harness எடுத்துக்காட்டுகள்** பாடம் 02-இல் சேர்க்கப்பட்டுள்ளன; prompt, hosted மற்றும் பிற Microsoft முகவர் வகைகளை ஒப்பிடும் வழிகாட்டலும் உள்ளது.
- **விருப்பமான தொலைநிலை A2A சார்புகள்** இடம்பெறும் பகுதி [பாடம் 11](./11-agentic-protocols/README.md): அதன் workflow notebook செயல்முறைக்குள்ளான ஒத்துழைப்பைக் காட்டுவதால், இவை இயல்புநிலை பாடநெறி நிறுவலில் இருந்து பிரிக்கப்பட்டுள்ளன.
- **பாடம் 08-இன் ஒரே நேர பயண எடுத்துக்காட்டு திருத்தப்பட்டது** இதனால் திட்டமிடும் முகவர் தனியாகச் செயல்படும்; ஸ்ட்ரீம் செய்யப்படும் ஒவ்வொரு பதிலும் அதன் executor ID மூலம் குறிக்கப்படும்; வழிகாட்டி notebook-இன் fan-out வரைபடத்துடன் பொருந்துவதோடு, தொடர்ச்சியான சார்பை எப்போது பயன்படுத்துவது என்பதையும் விளக்குகிறது.

### மாற்றப்பட்டவை

- **பாடநெறிக் கண்ணோட்டமும் கற்றல் வழிகாட்டலும் புதுப்பிக்கப்பட்டன** முதன்மை README மற்றும் [படிப்பு வழிகாட்டியில்](./STUDY_GUIDE.md)Foundry, நேரடி Azure OpenAI மற்றும் உள்ளூர் வழங்குநர் வழிகள் தெளிவுபடுத்தப்பட்டு, பாட முன்தேவைகளுக்கான இணைப்புகள் சேர்க்கப்பட்டன.
- **Foundry-ஐ அடிப்படையாகக் கொண்ட Python Agent Framework notebook-களுக்கான அங்கீகாரம் தரப்படுத்தப்பட்டது** Azure CLI நற்சான்றுகள், விருப்பமான டெனன்ட் தேர்வு மற்றும் நடவடிக்கை எடுக்க உதவும் முன்சரிபார்ப்புகள் பயன்படுத்தப்படுகின்றன. நேரடி Azure அமைப்புகளோ நற்சான்றுகளோ சேர்க்கப்படவில்லை.
- **இயல்புநிலை SDK சார்புகளின் நிர்ணயிக்கப்பட்ட பதிப்புகள் புதுப்பிக்கப்பட்டன** மேலும் விருப்பமான A2A adapter மற்றும் SDK தனித்தனியாக ஆவணப்படுத்தப்பட்டுள்ள இடம் `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **பாடம் 11-இன் MCP சேவையகம் MCP SDK 2.x-க்கு மாற்றப்பட்டது `MCPServer` API**, அதன் நேரடி கிளையன்ட் புதுப்பிக்கப்பட்ட இலக்கு `streamable_http_client`; Chainlit செயல்விளக்கத்தின் MCP 1.x சார்புத் தொகுப்பும் தனிமைப்படுத்தப்பட்டது. நீக்கப்படவுள்ள சேவையகத்தால் தொடங்கப்படும் sampling அல்லது logging அறிவிப்புகள் இல்லாமல், முன்னேற்றம் மற்றும் தகவல் கோரலை நெறிமுறை மாதிரி காட்டுகிறது.
- **Smoke test அனுமதிக்கான வழிகாட்டல் திருத்தப்பட்டது** உருவாக்குநரின் Foundry User பங்கிற்குப் பதிலாக பணிச்சுமை அடையாளத்திற்கு Foundry Agent Consumer பயன்படுத்துமாறு மாற்றப்பட்டது.

### சரிபார்ப்பும் வரம்புகளும்

- தற்போதைய ரூட் மற்றும் தனிமைப்படுத்தப்பட்ட Chainlit சார்புத் தொகுப்புகள் வெற்றிகரமாகத் தீர்க்கப்பட்ட கருவி `pip install --dry-run`; நிர்ணயிக்கப்பட்ட Agent Framework, Azure மற்றும் MCP பதிப்புகள் தற்போதையவை என்பதை வெளியிடப்பட்ட தொகுப்பு அட்டவணைகள் உறுதிப்படுத்தின.
- ஆறு MCP event-store சோதனைகள் வெற்றி பெற்றன. MCP SDK 2.3.0-இல் loopback ஒருங்கிணைப்பு இயக்கம் கருவிகளைப் பட்டியலிட்டு, தகவல் கோரலை ஏற்று, மூன்று சேவையகக் கருவிகளையும் இயக்கி, முன்னேற்ற callbacks-ஐப் பெற்றது; ஒரே நேர பயண வரைபடமும் உள்ளூர் சோதனை முகவர்களைப் பயன்படுத்தி Agent Framework Core 1.26.0-இல் வெற்றி பெற்றது.
- முந்தைய நேரடிச் சரிபார்ப்பில் பத்து முதன்மை Python Agent Framework notebook-களும் பாடம் 02-இன் prompt-agent மற்றும் harness எடுத்துக்காட்டுகளும் அடங்கின; ஐந்து குறிப்பிட்ட அங்கீகாரச் சோதனைகள் வெற்றி பெற்றன. இது தற்போதைய சார்புப் புதுப்பிப்புக்கு முந்தையது; தற்போதைய நிர்ணயிக்கப்பட்ட பதிப்புகளில் ஒவ்வொரு notebook-உம் வெற்றி பெறும் என்பதை உறுதிப்படுத்தவில்லை.
- விருப்பமான A2A தொகுப்பு இணை சார்புச் சரிபார்ப்புகளிலும் உள்ளூர் கிளையன்ட் உருவாக்கத்திலும் வெற்றி பெற்றது. தொலைநிலை A2A இடைச்செயல்பாடு சோதிக்கப்படவில்லை.
- தனிப்பட்ட கணக்கு உள்நுழைவு, hosted Foundry இயக்கம், Azure சார்ந்த notebook இயக்கங்கள், பாடம் 08-இன் Bing இணைப்பு workflow மற்றும் hosted-agent பயன்படுத்தல் ஆகியவை நேரடியாகச் சோதிக்கப்படவில்லை; பாடம் 08-இன் workflow உள்ளூர் சோதனை முகவர்களுடன் இயக்கப்பட்டது.
- நேரடி திட்ட அமைப்புகளோ நற்சான்றுகளோ சேர்க்கப்படவில்லை; மொழிபெயர்ப்புக் கோப்புகளும் மாற்றப்படவில்லை.

## [Released] — 2026-12-02

### சேர்க்கப்பட்டவை

- **Microsoft முகவர் வகைகளின் கண்ணோட்டம்** இடம்பெறும் பகுதி [பாடம் 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): Microsoft 365 Copilot declarative/custom engine முகவர்கள் மற்றும் Microsoft Foundry prompt, குரல் சார்ந்த prompt, hosted முகவர்களுக்கான ஒப்பீட்டு அட்டவணைகள்; Microsoft Copilot harness (முன்னோட்டம்) இயக்கநேர வழிகாட்டல்; தேர்வு வழிகாட்டி மற்றும் அறிவைச் சரிபார்க்கும் மூன்று கேள்விகள்.
- **குறுக்கு இணைப்புகள்** இணைக்கப்பட்ட பாடங்கள் [பாடம் 01](./01-intro-to-ai-agents/README.md), [பாடம் 14](./14-microsoft-agent-framework/README.md), மற்றும் [பாடம் 16](./16-deploying-scalable-agents/README.md), அத்துடன் பாடங்கள் 12 மற்றும் 13-இல் context engineering மற்றும் நினைவகத்திற்கான இணைப்புகள்.

### மாற்றப்பட்டவை

- **பாடம் 02 சேவை வழிகாட்டல்** இப்போது Microsoft Foundry Agent Service-ஐப் பயன்படுத்துகிறது (முன்பு Azure AI Agent Service), பொதுவான பொது முன்னோட்டக் கூற்றை நீக்குகிறது, பாடநெறியின் V2 தொகுப்பை பழைய thread/run SDK எடுத்துக்காட்டுகளிலிருந்து வேறுபடுத்துகிறது, மேலும் தற்போதைய ஆவணங்களுடன் இணைக்கிறது.
- **பாடம் 16 hosting வழிகாட்டல்** இப்போது hosted agent-இல் orchestration-ஐத் தாமே நிர்வகிப்பதற்கும் prompt agent-இல் Foundry நிர்வகிக்கும் orchestration-க்கும் உள்ள வேறுபாட்டைக் காட்டுகிறது. Microsoft Copilot harness முன்னோட்டம் உற்பத்திப் பணிச்சுமைகளுக்குப் பரிந்துரைக்கப்படவில்லை.
- **தற்போதைய ஆதாரங்களின் அடிப்படையிலான திருத்தங்கள்** ஆதரிக்கப்படும் Microsoft 365 declarative-agent பயன்பாடுகளுக்குப் பரிந்துரைக்கப்படும் pro-code வழியாக Work IQ Dev Tools-ஐயும், standard-harness முகவரிலிருந்து harness-ஆல் இயங்கும் முகவரை உருவாக்குவதற்கான Copilot Studio விருப்பத்தையும் உள்ளடக்குகின்றன.

### குறிப்புகளும் அறியப்பட்ட வரம்புகளும்

- Foundry declarative workflows (முன்னோட்டம்) நிறுத்தப்பட்ட தேதி **1 டிசம்பர் 2026**; கண்ணோட்டம் Microsoft Agent Framework குறியீட்டு அடிப்படையிலான orchestration மற்றும் இடம்பெயர்வு வழிகாட்டலைச் சுட்டுகிறது.
- ஆதாரங்கள் சரிபார்க்கப்பட்ட தேதி **2 டிசம்பர் 2026**. குறியீட்டு மாதிரிகள், notebook-கள், சார்புகள் மற்றும் CI மாற்றப்படவில்லை. இணைப்புக்குப் பிறகு மொழிபெயர்ப்புகளும் மொழிபெயர்க்கப்பட்ட படங்களும் Co-op Translator-க்கு விடப்பட்டுள்ளன.

## [Released] — 2026-07-14

இந்த வெளியீடு புதிதாக நீக்கப்படவுள்ள இரண்டு மாதிரிகளிலிருந்து பாடநெறியை மாற்றுகிறது, மீதமுள்ள பாட notebook-களை நிலையான Microsoft Agent Framework API-க்கு இடம்பெயர்த்துகிறது, மேலும் நேரடி Microsoft Foundry நிறுவலில் Python notebook-களைச் சரிபார்க்கிறது.

### மாற்றப்பட்டவை

- **நீக்கப்படவுள்ள மாதிரிகளிலிருந்து மாற்றம் (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** இரண்டும் `gpt-4.1` மற்றும் `gpt-4.1-mini` இப்போது நீக்கப்படவுள்ளன (வெளியிடப்பட்ட நிறுத்தத் தேதி **14 அக்டோபர் 2026**). பாடநெறியில் உள்ள அனைத்து குறிப்புகளும் (ஆவணங்கள், `.env.example`, Python/.NET notebook-கள் மற்றும் மாதிரிகள்) நீக்கப்படாத மாதிரியால் மாற்றப்பட்டன `gpt-5-mini`. பாடம் 16-இன் மாதிரி வழிப்படுத்தல் எடுத்துக்காட்டு சிறிய/பெரிய வேறுபாட்டைத் தக்கவைக்கப் பயன்படுத்துவது `gpt-5-nano` (சிறிய) மற்றும் `gpt-5-mini` (பெரிய). தொகுப்புடன் சேர்க்கப்பட்ட மூன்றாம் தரப்புக் கோப்புகள் ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), பழைய GitHub Models உரை மற்றும் `azure-openai-to-responses` திறனின் செயல்திறன் குறிப்புகள் வேண்டுமென்றே மாற்றப்படாமல் விடப்பட்டன.
- **பாடம் 14 handoff notebook நிலையான API-க்கு மாற்றப்பட்டது.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) இப்போது பயன்படுத்துவது `agent_framework.orchestrations.HandoffBuilder` உடன் `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`அடிப்படையிலான streaming, மற்றும் `FoundryChatClient` (நீக்கப்பட்ட 1.0-க்கு முந்தைய `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` குறியீடுகளுக்குப் பதிலாக).
- **பாடம் 14 human-in-the-loop notebook நிலையான API-க்கு மாற்றப்பட்டது.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) இப்போது இதன் மூலம் இடைநிறுத்துகிறது `ctx.request_info(...)` + `@response_handler` (நீக்கப்பட்டவற்றுக்குப் பதிலாக `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), இதன் மூலம் உருவாக்குகிறது `WorkflowBuilder(start_executor=..., output_executors=[...])`, கட்டமைக்கப்பட்ட வெளியீட்டை இதன் வழியாகச் செலுத்துகிறது `default_options={"response_format": ...}`, மேலும் notebook மேற்பார்வையின்றி இயங்க முன்கூட்டியே எழுதப்பட்ட பதிலைப் பயன்படுத்துகிறது (தடைபடும் `input()`).
- **சூழல் கட்டமைப்பு** ([.env.example](../../.env.example)): மாதிரி deployment பெயர்கள் மாற்றப்பட்டன `gpt-5-mini`; சேர்க்கப்பட்டவை `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (பாடம் 16 வழிப்படுத்தல்) மற்றும் முன்பு விடுபட்டிருந்தது `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (பாடம் 15 browser-use).
- **சார்புகள்** ([requirements.txt](../../requirements.txt)): நிர்ணயிக்கப்பட்டவை `agent-framework`, `agent-framework-foundry`, மற்றும் `agent-framework-openai` பதிப்பாக `~=1.10.0` முரண்பாடற்ற, சரிபார்க்கப்பட்ட தொகுப்பிற்காக (1.11.0 இந்தப் பாடங்கள் பயன்படுத்தும் இடைமுகங்களில் சோதனைநிலை முறிவை ஏற்படுத்தும் மாற்றங்களுடன் வருகிறது).

### குறிப்புகளும் அறியப்பட்ட வரம்புகளும்

- **நேரடி Microsoft Foundry-இல் சரிபார்க்கப்பட்டது.** Python notebook-கள் வரைகலை இடைமுகமின்றி இயக்கப்பட்ட கருவி `nbconvert` Microsoft Foundry திட்டத்தில் பயன்படுத்தப்பட்டது `gpt-5-mini` (மற்றும் `gpt-5-nano` பாடம் 16 வழிப்படுத்தலுக்கு). உங்கள் சொந்தத் திட்டத்தில் நீக்கப்படாத சமமான மாதிரிகளைப் பயன்படுத்தவும்; notebook-கள் deployment பெயரைப் படிக்கும் இடம் `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **சில பாடங்களுக்கு இன்னும் கூடுதல் வளங்கள் தேவை.** பாடம் 05-க்கு Azure AI Search தேவை; பாடம் 08-இன் Bing-grounding workflow (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) Bing இணைப்பும் Microsoft Foundry Agent Service hosted கருவிகளும் தேவை; பாடம் 13 (Cognee) மற்றும் பாடம் 17 (Foundry Local) ஆகியவற்றுக்குத் தனித்தனி இயக்கச் சூழல்கள் தேவை.

## [Released] — 2026-07-13

இந்த வெளியீடு முகவர்களை Microsoft Foundry வரை விரிவுபடுத்துவதும் தனி workstation வரை குறைப்பதுமான பயன்பாட்டுப் பயணத்தை நிறைவுசெய்யும் இரண்டு புதிய பாடங்களையும், smoke-test pipeline, புதுப்பிக்கப்பட்ட பாடநெறி வழிசெலுத்தல், புதிய கற்றல் திறன்கள் மற்றும் புதுப்பிக்கப்பட்ட அடையாள வடிவமைப்பையும் சேர்க்கிறது.

### சேர்க்கப்பட்டவை

- **பாடம் 16 — Microsoft Foundry மூலம் விரிவாக்கக்கூடிய முகவர்களைப் பயன்படுத்துதல்.** புதிய பாடம் [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) மற்றும் இயக்கக்கூடிய notebook [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) உற்பத்திக்கான வாடிக்கையாளர் ஆதரவு முகவரை உருவாக்குகிறது (கருவிகள், RAG, நினைவகம், மாதிரி வழிப்படுத்தல், பதில் தேக்ககம், மனித ஒப்புதல், மதிப்பீட்டுத் தடைநிலை மற்றும் OpenTelemetry tracing), உருவாக்கம்/பயன்படுத்தல்/இயக்கநேர Mermaid வரைபடங்கள், அறிவுச் சரிபார்ப்பு, ஒப்படைப்பு மற்றும் சவால் ஆகியவற்றுடன்.
- **பாடம் 17 — Foundry Local மற்றும் Qwen மூலம் உள்ளூர் AI முகவர்களை உருவாக்குதல்.** புதிய பாடம் [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) மற்றும் notebook [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) முழுவதுமாகச் சாதனத்தில் இயங்கும் பொறியியல் உதவியாளரை உருவாக்குகிறது (Foundry Local வழியாக Qwen function calling, தனிமைப்படுத்தப்பட்ட கோப்புக் கருவிகள், Chroma உடன் உள்ளூர் RAG, விருப்பமான உள்ளூர் MCP), உள்ளூர் மட்டும் / உள்ளூர் RAG / tool-calling வரைபடங்கள், அறிவுச் சரிபார்ப்பு, ஒப்படைப்பு மற்றும் சவால் ஆகியவற்றுடன்.
- **Smoke-test pipeline.** புதிய [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) workflow [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) அத்துடன் ஒவ்வொரு பாடத்திற்குமான பட்டியல்கள் உள்ள இடம் [tests/](./tests/README.md) பாடங்கள் 01, 04, 05 மற்றும் 16-இல் பயன்படுத்தக்கூடிய முகவர்களுக்காக; ஒவ்வொரு பட்டியலையும் அதன் பாடம் மற்றும் hosted-agent பெயருடன் இணைக்கும் குறியீட்டு README-உடன். பாடம் 16-இல் "Smoke Tests மூலம் பயன்படுத்தப்பட்ட முகவரைச் சரிபார்த்தல்" பகுதி சேர்க்கப்பட்டுள்ளது; பாடங்கள் 01/04/05-இல் விருப்பமான smoke-test குறிப்பு சேர்க்கப்பட்டுள்ளது.
- **கற்றல் திறன்கள்.** புதிய Agent Skills உள்ள இடம் `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (பாடங்கள் 16 மற்றும் 17-இன் வழிகாட்டலைத் தொகுக்கின்றன), மற்றும் [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (நேரடி Microsoft Foundry-இல் notebook மாதிரிகளை எவ்வாறு சரிபார்ப்பது / Azure OpenAI அமைப்பு).
- **Notebook சரிபார்ப்பு இயக்கி.** புதிய [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) ஒவ்வொரு Python notebook-ஐயும் வரைகலை இடைமுகமின்றி இயக்கும் கருவி `nbconvert` மற்றும் PASS/FAIL அட்டவணையை அச்சிடுகிறது (மேலும் `results.json`). இது repo ரூட் மற்றும் Python-ஐத் தானாகக் கண்டறிந்து, பாடநெறி அல்லாத notebook-களை விலக்குகிறது (`.venv`, `site-packages`, `translations`, திறன் வார்ப்புரு வளங்கள்) மற்றும் `.NET` notebook-களை இயல்பாக விலக்குகிறது; ஆதரிக்கப்படுபவை `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, மற்றும் `-Python`.
- **பாடநெறி வழிசெலுத்தல்.** முந்தைய/அடுத்த பாட இணைப்புகள் பாடங்கள் 11–15-இல் சேர்க்கப்பட்டன (முன்பு விடுபட்டவை) இதனால் முழுப் பாடநெறியும் இரு திசைகளிலும் 00 → 18 என இணைகிறது.
- **புதிய சிறுபடங்கள்.** பாடங்கள் 16 மற்றும் 17-க்கான பாடச் சிறுபடங்கள் மற்றும் புதுப்பிக்கப்பட்ட repository சமூகப் படம் [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (இப்போது இரண்டு புதிய பாடங்களையும் பின்வருவதையும் விளம்பரப்படுத்துகிறது `aka.ms/ai-agents-beginners` URL).
- **சார்புகள்** ([requirements.txt](../../requirements.txt)): சேர்க்கப்பட்டவை `foundry-local-sdk` மற்றும் `chromadb` பாடம் 17-க்காக.

### மாற்றப்பட்டவை

- **முதன்மை [README.md](./README.md)** பாட அட்டவணை: பாடங்கள் 16 மற்றும் 17 இப்போது அவற்றின் உள்ளடக்கத்துடன் இணைக்கப்பட்டுள்ளன (முன்பு "விரைவில் வரும்"); repository படம் மாற்றப்பட்ட இலக்கு `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: பாட வாரியான வழிகாட்டி மற்றும் கற்றல் பாதைகளில் பாடங்கள் 16 மற்றும் 17 சேர்க்கப்பட்டன; "Smoke Tests மூலம் பயன்படுத்தப்பட்ட முகவர்களைச் சரிபார்த்தல்" பகுதியும் சேர்க்கப்பட்டது.
- **[AGENTS.md](./AGENTS.md)**: பாட எண்ணிக்கை/விளக்கம் புதுப்பிக்கப்பட்டது (00–18), smoke-testing சரிபார்ப்புப் பகுதி மற்றும் பாடம் 16/17 மாதிரிப் பெயரிடல் எடுத்துக்காட்டுகள் சேர்க்கப்பட்டன.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "முந்தைய பாடம்" இப்போது பாடம் 17-ஐச் சுட்டுகிறது (முன்பு பாடம் 15), இதனால் இணைப்புத் தொடர் முழுமையடைந்தது.
- **நீக்கப்படாத மாடல்களுக்கான மாடல் குறிப்புகளைத் தரப்படுத்தியது.** அனைத்து `gpt-4o` / `gpt-4o-mini` குறிப்புகளையும் (ஆவணங்கள், `.env.example`, Python/.NET நோட்புக்குகள் மற்றும் மாதிரிகள்) என `gpt-4.1-mini` — `gpt-4o` (அனைத்து பதிப்புகளும்) 2026-இல் ஓய்வுபெறுகிறது. பாடம் 16-இன் மாடல் வழிமாற்று எடுத்துக்காட்டு, சிறிய/பெரிய வேறுபாட்டை `gpt-4.1-mini` (சிறிய) மற்றும் `gpt-4.1` (பெரிய). Python நோட்புக்குகள் இப்போது சூழல் மாறிகளிலிருந்து மாடலைத் தேர்ந்தெடுக்கின்றன (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) மாடலின் பெயரை நேரடியாகக் குறிப்பிடுவதற்குப் பதிலாக.

### குறிப்புகள் மற்றும் அறியப்பட்ட வரம்புகள்

- **அங்கீகாரத்தைச் சோதித்தல்.** Azure OIDC ரகசியங்களை உள்ளமைக்கவும் (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) பணிச்சுமை அடையாளத்திற்கு ஒதுக்கவும் **Foundry Agent Consumer** ஒவ்வொரு இலக்கு முகவரிலும், அல்லது பல முகவர்களைச் சோதிக்கும்போது திட்டத்தின் மட்டத்திலும். பணிப்பாய்வு அடையாளத்திற்கு டெவலப்பரின் **Foundry User** பங்கு தேவையில்லை. காண்க: [சோதனைகள்/README.md](./tests/README.md).
- **பாடம் 17 உள்ளூரில் மட்டுமே இயங்கும்.** இதற்கு Foundry Responses முனையம் இல்லை; எனவே புகைச் சோதனைச் செயல் பொருந்தாது. உங்கள் பணிநிலையத்தில் நோட்புக்கை இயக்கி சரிபார்க்கவும்.

## [Released] — 2026-07-06

இந்த வெளியீடு பாடத்திட்டத்தை **Azure OpenAI Responses API**, தயாரிப்புப் பெயரிடலை **Microsoft Foundry** மற்றும் **Microsoft Agent Framework (MAF)**, எனத் தரப்படுத்துகிறது; GitHub Models-ஐ நிறுத்தி, SDK பதிப்புகளைப் புதுப்பித்து, உள்ளூர் மாடல்கள் மற்றும் பிற கட்டமைப்புகளை Foundry-இல் ஹோஸ்ட் செய்வது குறித்த புதிய உள்ளடக்கத்தைச் சேர்க்கிறது.

### சேர்க்கப்பட்டது

- **இடமாற்றத் திறன்** நிறுவப்பட்ட [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (இதிலிருந்து [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) இன் கீழ் `.agents/skills/`; இதில் அதன் குறிப்புகளும் ஸ்கேனர் ஸ்கிரிப்டும் அடங்கும்.
- **Foundry Local (சாதனத்திலேயே மாடல்களை இயக்குதல்)** — புதிய “மாற்று வழங்குநர்: Foundry Local” பகுதி [00-course-setup/README.md](./00-course-setup/README.md) நிறுவலை உள்ளடக்கியது (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`மற்றும் இணைப்பை அமைத்தல் `FoundryLocalManager` Microsoft Agent Framework-உடன் `OpenAIChatClient`.
- **LangChain-ஐ ஹோஸ்ட் செய்தல் / Microsoft Foundry-இல் LangGraph முகவர்களை ஹோஸ்ட் செய்தல்** — புதிய பகுதி [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) மேலும் இயக்கக்கூடிய ஒரு மாதிரி [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) பயன்படுத்தி `langchain-azure-ai[hosting]` மற்றும் `ResponsesHostServer` (நெறிமுறையை `/responses` பயன்படுத்துகிறது)அடிப்படையாகக் கொண்டது [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — புதிய “நிஜ உலக எடுத்துக்காட்டு: Microsoft Project Opal” பகுதி [15-browser-use/README.md](./15-browser-use/README.md) Opal-ஐ நிறுவனங்களுக்கான கணினிப் பயன்பாட்டு முகவராகக் காட்டி, பாடத்திட்டக் கருத்துகளுடன் அதை இணைக்கிறது (மனிதர்-செயல்பாட்டில்-பங்கேற்பு, நம்பிக்கை/பாதுகாப்பு, திட்டமிடல், Skills).
- **இரண்டாவது பாடம் 02 Python மாதிரி** — சேர்க்கப்பட்டது [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (“மாற்றப்பட்டது” பகுதியைப் பார்க்கவும் — முந்தைய Semantic Kernel நோட்புக்கிலிருந்து மாற்றப்பட்டது) மேலும் பாடத்தின் README-இல் இணைக்கப்பட்டது.
- **மாடல்கள் மற்றும் வழங்குநர்கள்** பகுதி சேர்க்கப்பட்டது [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### மாற்றப்பட்டது

- **Chat Completions → Responses API (Python).** மாடலை நேரடியாக அழைத்த மாதிரிகள் Chat Completions-இலிருந்து Responses API-க்கு மாற்றப்பட்டன (`client.responses.create(input=..., store=False)`, `resp.output_text`)நிலையான Azure OpenAI முனையத்துடன் கிளையண்டைப் பயன்படுத்தி `OpenAI` நிலையான Azure OpenAI `/openai/v1/` முனையம் (இல்லை `api_version`). பாதிக்கப்பட்ட மாதிரிகள்:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — முழுமையான function-calling வழிகாட்டி (கருவி ஸ்கீமா Responses வடிவத்திற்கு மாற்றப்பட்டது; கருவி முடிவுகள் `function_call_output`, `max_output_tokens`ஆகத் திருப்பி அனுப்பப்படுகின்றன, போன்றவை.).
- **GitHub Models → Azure OpenAI.** GitHub Models பயன்பாடு நிறுத்தப்படுகிறது (2026 ஜூலையில் ஓய்வுபெறுகிறது **ஜூலை 2026**) மேலும் Responses API-ஐ ஆதரிக்காது. GitHub Models-ஐப் பயன்படுத்திய அனைத்து குறியீட்டுப் பாதைகளும் Azure OpenAI-க்கு மாற்றப்பட்டன / Python மற்றும் .NET மாதிரிகள் முழுவதும் Microsoft Foundry-க்கு:
  - Python: பாடம் 08 பணிப்பாய்வு நோட்புக்குகள் (`01`–`03`), பாடம் 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + துணை `.md` ஆவணங்கள், மற்றும் பாடம் 08-இன் dotNET பணிப்பாய்வு நோட்புக்குகள்/`.md` (`01`–`03`) இப்போது பயன்படுத்துகின்றன `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` உடன் `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** முந்தையது `02-semantic-kernel.ipynb` Azure OpenAI உடன் Microsoft Agent Framework-ஐப் பயன்படுத்தும் வகையில் மறுஎழுதப்பட்டது (Responses API) என மறுபெயரிடப்பட்டது `02-python-agent-framework-azure-openai.ipynb`.
- **தரப்படுத்தப்பட்டது `FoundryChatClient` + `as_agent`.** குறிப்பிட்ட README மற்றும் நோட்புக் குறியீடு `AzureAIProjectAgentProvider` பாடம் 01 மற்றும் கட்டமைப்பின் சொந்த மாதிரிகளில் பயன்படுத்தப்படும் அதிகாரப்பூர்வ வடிவத்திற்குத் தரப்படுத்தப்பட்டது: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` உடன் `provider.as_agent(...)`. பாடம் 02–14-இன் README-கள் மற்றும் நோட்புக்குகள் முழுவதும் புதுப்பிக்கப்பட்டது (எ.கா., பாடம் 13 நினைவகம், பாடம் 14-இன் அனைத்து நோட்புக்குகளும், `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **தயாரிப்புப் பெயரிடல்.** ஆங்கில உள்ளடக்கம் முழுவதும் பெயர்கள் மாற்றப்பட்டன:
  - “Azure AI Foundry” / “Azure AI Studio” → **Microsoft Foundry**
  - “Azure AI Agent Service” → **Microsoft Foundry Agent Service**
  - (மாற்றமில்லை: “Azure OpenAI”, “Azure AI Search”, “Azure AI Inference”, மற்றும் சூழல் மாறிகளின் பெயர்கள்.)
- **சார்புகள்** ([requirements.txt](../../requirements.txt)):
  - குறிப்பிட்ட பதிப்பில் நிலைநிறுத்தப்பட்டது `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - குறிப்பிட்ட பதிப்பில் நிலைநிறுத்தப்பட்டது `openai>=1.108.1` (Responses API-க்கான குறைந்தபட்ச பதிப்பு).
  - நீக்கப்பட்டது `azure-ai-inference` (இது இடமாற்றம் செய்யப்பட்ட GitHub Models மாதிரிகளில் மட்டுமே பயன்படுத்தப்பட்டது).
- **சூழல் உள்ளமைவு** ([.env.example](../../.env.example)): GitHub Models மாறிகள் நீக்கப்பட்டன (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); சேர்க்கப்பட்டது `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`, மற்றும் விருப்பத்தேர்வாக `AZURE_OPENAI_API_KEY`; பெயரிடல் Microsoft Foundry எனப் புதுப்பிக்கப்பட்டது.
- **ஆவணங்கள்** — புதுப்பிக்கப்பட்டவை [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)மற்றும் [STUDY_GUIDE.md](./STUDY_GUIDE.md) மேற்கண்டவற்றுக்காக (அமைப்பு சூழல் மாறிகள், சரிபார்ப்புத் துணுக்குக் குறியீடு, வழங்குநர் வழிகாட்டுதல், பெயரிடல்).

### நீக்கப்பட்டது

- அமைப்பு ஆவணங்களிலிருந்து GitHub Models அறிமுகப் படிகளும் சூழல் மாறிகளும் (Azure OpenAI-ஆல் மாற்றப்பட்டவை / Microsoft Foundry).

### பாதுகாப்பு / தனியுரிமை (பொதுப் பகிர்வு சுத்திகரிப்பு)

- உண்மையான **Azure சந்தா ID**, வளக் குழு / வளப் பெயர்கள் மற்றும் Bing இணைப்பு ID ஆகியவற்றை வெளிப்படுத்திய Jupyter நோட்புக் இயக்க வெளியீடுகள், மேலும் டெவலப்பரின் **உள்ளூர் கோப்புப் பாதைகள் மற்றும் பயனர்பெயர்கள்**, இவற்றில் இருந்து அழிக்கப்பட்டன:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- கண்காணிக்கப்படும் ஆங்கில உள்ளடக்கத்தில் API விசைகள், டோக்கன்கள், சந்தா ID-கள் அல்லது தனிப்பட்ட பாதைகள் எதுவும் எஞ்சியிருக்கவில்லை எனச் சரிபார்க்கப்பட்டது (அந்த `GITHUB_TOKEN` மீதமுள்ள குறிப்புகள் பணிப்பாய்வுகளில் உள்ள GitHub Actions டோக்கனும், பாடம் 11 அமைப்பில் உள்ள GitHub MCP சர்வர் PAT-உம் மட்டுமே — இவை இரண்டும் முறையானவை; GitHub Models-உடன் தொடர்பற்றவை).

### குறிப்புகள் மற்றும் அறியப்பட்ட வரம்புகள்

- **இயக்கப்படவில்லை/தொகுக்கப்படவில்லை.** இவை API பெயரிடல் சரியானதாக இருக்கும்படி புதுப்பிக்கப்பட்ட கல்வி மாதிரிகள்/இவை நேரடி Azure வளங்களில் இயக்கப்படவில்லை; இந்தச் சூழலில் .NET மாதிரிகளும் தொகுக்கப்படவில்லை. உங்கள் சொந்த Microsoft Foundry / Azure OpenAI வரிசைப்படுத்தலில் சரிபார்க்கவும்.
- **மாடல் வரிசைப்படுத்தல் Responses API-ஐ ஆதரிக்க வேண்டும்.** போன்ற வரிசைப்படுத்தலைப் பயன்படுத்தவும் `gpt-4.1-mini`, `gpt-4.1`, அல்லது `gpt-5.x` மாடலைப் பயன்படுத்தவும். பழைய மாடல்கள் Responses-இன் அடிப்படைச் செயல்பாடுகளை ஆதரிக்கும்; ஆனால் அனைத்து அம்சங்களையும் ஆதரிக்காது.
- **Agent-framework பதிப்பு.** இந்த மாதிரிகள் சமீபத்திய MAF-ஐ இலக்காகக் கொண்டுள்ளன (`>=1.10.0`). முகவரை உருவாக்குவதற்கான அதிகாரப்பூர்வ அழைப்பு `client.as_agent(...)`; API-கள் கட்டமைப்பின் வெளியிடப்பட்ட ஆவணங்களுடனும் நிறுவப்பட்ட உருவாக்கத்துடனும் சரிபார்க்கப்பட்டன. வேறு பதிப்பைக் குறிப்பிட்டால், முறை கிடைக்கிறதா என்பதை உறுதிப்படுத்தவும் (`as_agent` இதனுடன் ஒப்பிடுகையில் `create_agent`).
- **பாடம் 08 பணிப்பாய்வு நோட்புக் 04** வேண்டுமென்றே வைத்திருக்கிறது `AzureAIAgentClient` (இலிருந்து `agent-framework-azure-ai`) ஏனெனில் இது Microsoft Foundry Agent Service-இல் ஹோஸ்ட் செய்யப்பட்ட கருவிகளைப் பயன்படுத்துகிறது (Bing grounding, code interpreter); இது ஏற்கெனவே Responses-ஐ அடிப்படையாகக் கொண்டது.
- **..NET இயல்புநிலை வரிசைப்படுத்தல்.** பாடம் 08-இன் இரண்டு dotNET பணிப்பாய்வு மாதிரிகள் முன்பு குறிப்பிட்ட மாடலை நேரடியாகப் பயன்படுத்தின; இப்போது இயல்புநிலையாக `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`)ஆக அமைக்கப்பட்டுள்ளன. ஒரு மாதிரி பல்வகை ஊடக/பட உள்ளீட்டைப் பயன்படுத்தினால், `AZURE_OPENAI_DEPLOYMENT` பொருத்தமான மாடலாக அமைக்கவும்.
- **Foundry Local** OpenAI-உடன் இணக்கமான **Chat Completions** முனையத்தை வழங்குகிறது; உள்ளூர் மேம்பாட்டிற்காக வடிவமைக்கப்பட்டுள்ளது. முழுமையான Responses API அம்சத் தொகுப்பிற்கு Azure OpenAI-ஐப் பயன்படுத்தவும் / Microsoft Foundry-ஐப் பயன்படுத்தவும்.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->