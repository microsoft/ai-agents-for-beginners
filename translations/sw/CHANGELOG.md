# Rekodi ya Mabadiliko

Mabadiliko yote mashuhuri ya **AI Agents for Beginners** kozi yameandikwa katika faili hili.

## [Released] — 2026-12-07

### Yaliyoongezwa

- **Maelekezo ya kuingia kwa akaunti binafsi ya Azure** katika [Course Setup](./00-course-setup/README.md), yakiwemo kuchagua tenant, kubandika tenant kwa hiari, kufikia mradi wa Foundry, kuthibitisha usanidi na kutatua matatizo ya uthibitishaji.
- **Mifano inayoweza kuendeshwa ya prompt-agent ya Foundry na harness ya Copilot** katika Somo la 02, pamoja na mwongozo unaolinganisha aina za mawakala wa prompt, hosted na wengine wa Microsoft.
- **Vitegemezi vya hiari vya A2A vya mbali** katika [Somo la 11](./11-agentic-protocols/README.md), vikiwa vimetenganishwa na usakinishaji chaguomsingi wa kozi kwa sababu daftari lake la workflow linaonyesha ushirikiano wa ndani ya mchakato.
- **Mfano wa usafiri wa pamoja wa Somo la 08 umerekebishwa** ili kipangaji kifanye kazi kivyake, kila jibu linalotiririshwa liwekwe lebo ya kitambulisho cha kitekelezaji, na mwongozo ulingane na grafu ya fan-out ya daftari na ueleze wakati wa kutumia utegemezi wa mfuatano.

### Yaliyobadilishwa

- **Muhtasari wa kozi na mwongozo wa kujifunza vimeboreshwa** katika README kuu na [Study Guide](./STUDY_GUIDE.md), vikifafanua njia za Foundry, Azure OpenAI ya moja kwa moja na watoa huduma wa ndani, na kutoa viungo vya masharti ya awali ya masomo.
- **Uthibitishaji umewekwa kwenye kiwango kimoja kwa daftari za Python za Agent Framework zinazotumia Foundry** kwa kutumia vitambulisho vya Azure CLI na ulengaji wa tenant wa hiari pamoja na ukaguzi wa awali unaotoa maelekezo yanayoweza kutekelezwa. Hakuna mipangilio au vitambulisho halisi vya Azure vilivyojumuishwa.
- **Vibandiko vya utegemezi wa SDK chaguomsingi vimesasishwa** na adapta ya hiari ya A2A na SDK zimeandikwa kando katika `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Seva ya MCP ya Somo la 11 imehamishwa hadi MCP SDK 2.x `MCPServer` API**, mteja wake wa moja kwa moja umesasishwa kwa `streamable_http_client`, na seti ya vitegemezi vya MCP 1.x ya onyesho la Chainlit imetengwa. Sampuli ya itifaki inaonyesha maendeleo na uombaji wa taarifa bila kutumia arifa zilizopitwa na wakati za sampling au logging zinazoanzishwa na seva.
- **Mwongozo wa uidhinishaji wa jaribio la smoke umerekebishwa** ili kutumia Foundry Agent Consumer kwa utambulisho wa mzigo wa kazi badala ya jukumu la Foundry User la msanidi programu.

### Uthibitishaji na vikwazo

- Seti za sasa za vitegemezi vya msingi na Chainlit iliyotengwa zilisuluhishwa kwa mafanikio kwa kutumia `pip install --dry-run`; faharasa za vifurushi zilizochapishwa zilithibitisha kuwa matoleo yaliyobandikwa ya Agent Framework, Azure na MCP ni ya sasa.
- Majaribio sita ya hifadhi ya matukio ya MCP yalifaulu. Uendeshaji wa ujumuishaji wa loopback kwenye MCP SDK 2.3.0 uliorodhesha zana, ukakubali uombaji wa taarifa, ukaendesha zana zote tatu za seva na kupokea miito ya kuripoti maendeleo; grafu ya usafiri wa pamoja pia ilifaulu kwenye Agent Framework Core 1.26.0 kwa kutumia mawakala wa majaribio wa ndani.
- Uthibitishaji wa awali wa moja kwa moja ulihusisha daftari kumi kuu za Python za Agent Framework na mifano ya prompt-agent na harness ya Somo la 02, huku majaribio matano mahususi ya uthibitishaji yakifaulu. Ulifanyika kabla ya usasishaji wa sasa wa vitegemezi na hauthibitishi kuwa kila daftari litafaulu kwa vibandiko vya sasa.
- Jozi ya vifurushi vya hiari vya A2A ilifaulu ukaguzi wa vitegemezi na uundaji wa mteja wa ndani. Ushirikiano wa A2A wa mbali haukujaribiwa.
- Kuingia kwa akaunti binafsi, utekelezaji wa Foundry iliyohostiwa, uendeshaji wa daftari unaotumia Azure, workflow ya muunganisho wa Bing ya Somo la 08 na uenezaji wa wakala aliyohostiwa havikujaribiwa moja kwa moja; workflow ya Somo la 08 ilijaribiwa kwa mawakala wa majaribio wa ndani.
- Hakuna mipangilio ya mradi au vitambulisho halisi vilivyoongezwa, na faili za tafsiri hazikubadilishwa.

## [Released] — 2026-12-02

### Yaliyoongezwa

- **Muhtasari wa aina za mawakala wa Microsoft** katika [Somo la 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): majedwali ya ulinganisho ya mawakala declarative wa Microsoft 365 Copilot/mawakala wa custom engine na mawakala wa prompt, prompt za sauti na hosted wa Microsoft Foundry; harness ya Microsoft Copilot (ya majaribio) mwongozo wa runtime; mwongozo wa kuchagua na maswali matatu ya kupima maarifa.
- **Viungo vya mada zinazohusiana** kutoka [Somo la 01](./01-intro-to-ai-agents/README.md), [Somo la 14](./14-microsoft-agent-framework/README.md), na [Somo la 16](./16-deploying-scalable-agents/README.md), pamoja na viungo vya uhandisi wa muktadha na kumbukumbu katika Masomo ya 12 na 13.

### Yaliyobadilishwa

- **Mwongozo wa huduma wa Somo la 02** sasa unatumia Microsoft Foundry Agent Service (zamani Azure AI Agent Service), unaondoa kauli ya jumla kuwa ni toleo la majaribio la umma, unatofautisha stack ya V2 ya kozi na mifano ya SDK ya thread/run ya zamani, na unaunganisha na nyaraka za sasa.
- **Mwongozo wa uhosting wa Somo la 16** sasa unatofautisha umiliki wa orchestration katika wakala aliyohostiwa na orchestration inayosimamiwa na Foundry katika prompt agent. Harness ya Microsoft Copilot ya majaribio haipendekezwi kwa mizigo ya kazi ya uzalishaji.
- **Marekebisho kutoka vyanzo vya sasa** yanajumuisha kupendekeza Work IQ Dev Tools kama njia ya pro-code kwa hali zinazoungwa mkono za mawakala declarative wa Microsoft 365, na chaguo la Copilot Studio la kuunda wakala unaotumia harness kutoka kwa wakala wa standard-harness.

### Maelezo na vikwazo vinavyojulikana

- Workflows za Foundry declarative (za majaribio) zilikomeshwa tarehe **1 Desemba 2026**; muhtasari unaelekeza kwenye orchestration inayotegemea msimbo ya Microsoft Agent Framework na mwongozo wa uhamishaji.
- Vyanzo vilivyokaguliwa tarehe **2 Desemba 2026**. Sampuli za msimbo, daftari, vitegemezi na CI havijabadilika. Tafsiri na picha zilizotafsiriwa zitaachwa kwa Co-op Translator baada ya kuunganishwa.

## [Released] — 2026-07-14

Toleo hili linaondoa matumizi ya kozi ya modeli mbili zilizotangazwa kuwa zimepitwa na wakati hivi karibuni, linahamisha daftari zilizobaki za Somo hadi API thabiti ya Microsoft Agent Framework, na kuthibitisha daftari za Python dhidi ya uenezaji halisi wa Microsoft Foundry.

### Yaliyobadilishwa

- **Kuacha kutumia modeli zilizopitwa na wakati (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Zote mbili `gpt-4.1` na `gpt-4.1-mini` sasa zimetangazwa kuwa zimepitwa na wakati (tarehe iliyochapishwa ya kukomesha matumizi **14 Oktoba 2026**). Kila marejeleo ya kozi yamebadilishwa (nyaraka, `.env.example`, Python/daftari na sampuli za .NET) kwa ile ambayo haijapitwa na wakati `gpt-5-mini`. Mfano wa uelekezaji wa modeli wa Somo la 16 unadumisha ulinganisho mdogo wa/kubwa kwa kutumia `gpt-5-nano` (ndogo) na `gpt-5-mini` (kubwa). Faili za wahusika wengine zilizowekwa ndani ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), maandishi ya kihistoria ya GitHub Models na `azure-openai-to-responses` maelezo ya uwezo wa skill yaliachwa bila kubadilishwa kimakusudi.
- **Daftari la makabidhiano la Somo la 14 limehamishiwa kwenye API thabiti.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) sasa linatumia `agent_framework.orchestrations.HandoffBuilder` pamoja na utiririshaji unaotegemea `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`, na `FoundryChatClient` (kuchukua nafasi ya `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` alama zilizotolewa kabla ya 1.0).
- **Daftari la human-in-the-loop la Somo la 14 limehamishiwa kwenye API thabiti.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) sasa husitisha kwa kutumia `ctx.request_info(...)` + `@response_handler` (kuchukua nafasi ya zilizotolewa `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), huunda kwa kutumia `WorkflowBuilder(start_executor=..., output_executors=[...])`, hupitisha matokeo yaliyopangwa kupitia `default_options={"response_format": ...}`, na hutumia jibu lililoandikwa mapema ili daftari liendeshwe bila uangalizi (bila kusubiri `input()`).
- **Usanidi wa mazingira** ([.env.example](../../.env.example)): majina ya uenezaji wa modeli yamebadilishwa kuwa `gpt-5-mini`; imeongezwa `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (uelekezaji wa Somo la 16) na ile iliyokosekana hapo awali ya `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (matumizi ya kivinjari ya Somo la 15).
- **Vitegemezi** ([requirements.txt](../../requirements.txt)): imebandikwa `agent-framework`, `agent-framework-foundry`, na `agent-framework-openai` hadi `~=1.10.0` kwa seti inayojitosheleza na iliyothibitishwa (1.11.0 inajumuisha mabadiliko ya majaribio yanayovunja uoanifu kwenye sehemu zinazotumiwa na masomo haya).

### Maelezo na vikwazo vinavyojulikana

- **Imethibitishwa dhidi ya Microsoft Foundry halisi.** Daftari za Python ziliendeshwa bila kiolesura cha picha kwa kutumia `nbconvert` dhidi ya mradi wa Microsoft Foundry kwa kutumia `gpt-5-mini` (na `gpt-5-nano` kwa uelekezaji wa Somo la 16). Eneza modeli sawia ambazo hazijapitwa na wakati katika mradi wako; daftari husoma jina la uenezaji kutoka `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Baadhi ya masomo bado yanahitaji rasilimali za ziada.** Somo la 05 linahitaji Azure AI Search; workflow ya Bing-grounding ya Somo la 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) inahitaji muunganisho wa Bing na zana zilizohostiwa za Microsoft Foundry Agent Service; Somo la 13 (Cognee) na Somo la 17 (Foundry Local) zinahitaji runtime zao wenyewe.

## [Released] — 2026-07-13

Toleo hili linaongeza masomo mawili mapya yanayokamilisha mkondo wa uenezaji — kuongeza ukubwa wa mawakala kwa kutumia Microsoft Foundry na kupunguza ukubwa hadi kituo kimoja cha kazi — pamoja na pipeline ya majaribio ya smoke, urambazaji wa kozi ulioboreshwa, ujuzi mpya wa wanafunzi na chapa iliyosasishwa.

### Yaliyoongezwa

- **Somo la 16 — Kuweka Mawakala Wanaoweza Kuongezwa kwa Microsoft Foundry.** Somo jipya [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) na daftari linaloweza kuendeshwa [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) la kujenga wakala wa uzalishaji wa usaidizi kwa wateja (zana, RAG, kumbukumbu, uelekezaji wa modeli, uhifadhi wa majibu kwenye akiba, idhini ya binadamu, kigezo cha tathmini na ufuatiliaji wa OpenTelemetry), likiwa na michoro ya Mermaid ya uendelezaji/uenezaji/na runtime, jaribio la maarifa, kazi na changamoto.
- **Somo la 17 — Kuunda Mawakala wa AI wa Ndani kwa Foundry Local na Qwen.** Somo jipya [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) na daftari [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) la kujenga msaidizi wa uhandisi unaofanya kazi kikamilifu kwenye kifaa (uitaji wa vitendaji wa Qwen kupitia Foundry Local, zana za faili zilizotengwa, RAG ya ndani kwa kutumia Chroma na MCP ya hiari ya ndani), likiwa na michoro ya ndani pekee ya / RAG ya ndani / na uitaji wa zana, jaribio la maarifa, kazi na changamoto.
- **Pipeline ya majaribio ya smoke.** Mpya [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) workflow [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) pamoja na katalogi za kila somo chini ya [tests/](./tests/README.md) kwa mawakala wanaoweza kuenezwa katika Masomo ya 01, 04, 05 na 16, ikiwa na README ya faharasa inayounganisha kila katalogi na somo lake na jina la wakala aliyohostiwa. Sehemu ya "Kuthibitisha Wakala Aliyeenezwa kwa Majaribio ya Smoke" imeongezwa kwenye Somo la 16; Masomo ya 01/04/na 05 yameongezewa kiungo cha hiari cha majaribio ya smoke.
- **Ujuzi wa wanafunzi.** Agent Skills mpya chini ya `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (zimeweka mwongozo wa Masomo ya 16 na 17 katika vifurushi), na [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (jinsi ya kuthibitisha sampuli za daftari dhidi ya Microsoft Foundry halisi / na usanidi wa Azure OpenAI).
- **Kitekelezaji cha uthibitishaji wa daftari.** Mpya [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) kinachoendesha kila daftari la Python bila kiolesura cha picha kwa kutumia `nbconvert` na kuchapisha jedwali la PASS/na FAIL (pamoja na `results.json`). Hutambua kiotomatiki mzizi wa repo na Python, huondoa daftari zisizo za kozi (`.venv`, `site-packages`, `translations`, vipengee vya kiolezo cha skill) na `.NET` daftari kwa chaguomsingi, na kinaunga mkono `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, na `-Python`.
- **Urambazaji wa kozi.** Viungo vya Somo lililotangulia na/Somo linalofuata vimeongezwa kwa Masomo ya 11–15 (ambavyo havikuwepo hapo awali) ili kozi nzima iunganishwe kutoka 00 → 18 katika pande zote mbili.
- **Vijipicha vipya.** Vijipicha vya Masomo ya 16 na 17, pamoja na picha ya kijamii ya repo iliyoboreshwa [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (sasa ikitangaza masomo mawili mapya na `aka.ms/ai-agents-beginners` URL).
- **Vitegemezi** ([requirements.txt](../../requirements.txt)): imeongezwa `foundry-local-sdk` na `chromadb` kwa Somo la 17.

### Yaliyobadilishwa

- **Kuu [README.md](./README.md)** jedwali la masomo: Masomo ya 16 na 17 sasa yana viungo vya maudhui yake (hapo awali yalikuwa "Yanakuja Hivi Karibuni"); picha ya repo imeboreshwa hadi `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: masomo ya 16 na 17 yameongezwa kwenye mwongozo wa kila somo na njia za kujifunza, pamoja na sehemu ya "Kuthibitisha Mawakala Walioenezwa kwa Majaribio ya Smoke".
- **[AGENTS.md](./AGENTS.md)**: idadi ya masomo imesasishwa/maelezo (00–18), sehemu ya uthibitishaji wa majaribio ya smoke imeongezwa, na mifano ya majina ya sampuli za Somo la 16/na 17 imeongezwa.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: ""Somo Lililotangulia" sasa linaelekeza kwenye Somo la 17 (hapo awali lilikuwa Somo la 15), na kukamilisha mnyororo.
- **Marejeleo ya modeli yalisawazishwa ili kutumia modeli ambazo hazijaondolewa.** Zilibadilishwa zote `gpt-4o` / `gpt-4o-mini` marejeleo katika kozi nzima (hati, `.env.example`, daftari za Python/na sampuli za .NET) kwa `gpt-4.1-mini` — `gpt-4o` (matoleo yote) itaondolewa mwaka wa 2026. Mfano wa kuelekeza modeli katika Somo la 16 unatumia utofauti mdogo/mkubwa kwa kutumia `gpt-4.1-mini` (ndogo) na `gpt-4.1` (kubwa). Daftari za Python sasa huchagua modeli kutoka kwenye vigeu vya mazingira (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) badala ya kuweka jina la modeli moja kwa moja kwenye msimbo.

### Vidokezo na vikwazo vinavyojulikana

- **Jaribio la haraka la uidhinishaji.** Sanidi siri za Azure OIDC (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) na uweke utambulisho wa mzigo wa kazi **Foundry Agent Consumer** kwa kila wakala lengwa, au katika kiwango cha mradi unapojaribu mawakala wengi. Utambulisho wa mtiririko wa kazi hauhitaji jukumu la msanidi **Foundry User** Jukumu. Tazama [majaribio/README.md](./tests/README.md).
- **Somo la 17 ni la ndani pekee.** Halina sehemu ya mwisho ya Foundry Responses, kwa hiyo kitendo cha jaribio la haraka hakitumiki; lithibitishe kwa kuendesha daftari kwenye kompyuta yako.

## [Released] — 2026-07-06

Toleo hili linahamishia kozi kwenye **Azure OpenAI Responses API**, linaweka viwango vya majina ya bidhaa kwenye **Microsoft Foundry** na **Microsoft Agent Framework (MAF)**, linaondoa GitHub Models, linasasisha matoleo ya SDK, na kuongeza maudhui mapya kuhusu modeli za ndani na kupangisha mifumo mingine kwenye Foundry.

### Yaliyoongezwa

- **Ujuzi wa uhamishaji** — Imesakinisha [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Ujuzi wa Wakala (kutoka [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) chini ya `.agents/skills/`, pamoja na marejeleo yake na hati ya kichanganuzi.
- **Foundry Local (kuendesha modeli kwenye kifaa)** — Sehemu mpya ya "Mtoa Huduma Mbadala: Foundry Local" katika [00-course-setup/README.md](./00-course-setup/README.md) inayohusu usakinishaji (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`, na kuunganisha `FoundryLocalManager` kwenye Microsoft Agent Framework kupitia `OpenAIChatClient`.
- **Kupangisha LangChain / mawakala wa LangGraph kwenye Microsoft Foundry** — Sehemu mpya katika [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) pamoja na sampuli inayoweza kuendeshwa [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) inayotumia `langchain-azure-ai[hosting]` na `ResponsesHostServer` (itifaki ya `/responses` itifaki), kwa msingi wa [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Sehemu mpya ya "Mfano Halisi: Microsoft Project Opal" katika [15-browser-use/README.md](./15-browser-use/README.md) inayoeleza Opal kama wakala wa matumizi ya kompyuta wa biashara na kuhusisha na dhana za kozi (binadamu-katika-mzunguko, uaminifu/usalama, upangaji, Skills).
- **Sampuli ya pili ya Python ya Somo la 02** — Imeongezwa [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (tazama "Yaliyobadilishwa" — imehamishwa kutoka kwenye daftari la awali la Semantic Kernel) na kuunganishwa katika README ya somo.
- **Modeli na Watoa Huduma** sehemu imeongezwa kwenye [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Yaliyobadilishwa

- **Chat Completions → Responses API (Python).** Sampuli zilizoiita modeli moja kwa moja zimehamishwa kutoka Chat Completions hadi Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), zikitumia `OpenAI` kiteja dhidi ya sehemu thabiti ya mwisho ya Azure OpenAI `/openai/v1/` sehemu ya mwisho (hakuna `api_version`). Sampuli zilizoathiriwa ni pamoja na:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — maelezo kamili ya hatua kwa hatua ya kuitisha vitendaji (muundo wa zana umebadilishwa kuwa muundo wa Responses, matokeo ya zana yanarejeshwa kama `function_call_output`, `max_output_tokens`, na kadhalika.).
- **GitHub Models → Azure OpenAI.** GitHub Models imeondolewa (itakayoondolewa **Julai 2026**) na haiungi mkono Responses API. Njia zote za msimbo za GitHub Models zimebadilishwa kuwa Azure OpenAI / Microsoft Foundry katika sampuli za Python na .NET:
  - Python: daftari za mtiririko wa kazi za Somo la 08 (`01`–`03`), Somo la 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + hati zinazoambatana `.md` na daftari za mtiririko wa kazi za dotNET za Somo la 08/`.md` (`01`–`03`) sasa zinatumia `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` pamoja na `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Ya awali `02-semantic-kernel.ipynb` iliandikwa upya ili kutumia Microsoft Agent Framework pamoja na Azure OpenAI (Responses API) na kupewa jina jipya kuwa `02-python-agent-framework-azure-openai.ipynb`.
- **Kuweka viwango `FoundryChatClient` + `as_agent`.** msimbo wa README na daftari uliorejelea `AzureAIProjectAgentProvider` uliwekwa kwenye muundo sanifu unaotumika katika Somo la 01 na sampuli za mfumo wenyewe: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` pamoja na `provider.as_agent(...)`. Imesasishwa katika README na daftari za Somo la 02–14 (kwa mfano, kumbukumbu ya Somo la 13, daftari zote za Somo la 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Majina ya bidhaa.** Yamepewa majina mapya katika maudhui yote ya Kiingereza:
  - "Azure AI Foundry" / "Azure AI Studio" → **Microsoft Foundry**
  - "Azure AI Agent Service" → **Microsoft Foundry Agent Service**
  - (Hayajabadilika: "Azure OpenAI", "Azure AI Search", "Azure AI Inference", na majina ya vigeu vya mazingira.)
- **Vitegemezi** ([requirements.txt](../../requirements.txt)):
  - Toleo limefungwa `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Toleo limefungwa `openai>=1.108.1` (kiwango cha chini kinachohitajika kwa Responses API).
  - Imeondolewa `azure-ai-inference` (ilitumika tu katika sampuli za GitHub Models zilizohamishwa).
- **Usanidi wa mazingira** ([.env.example](../../.env.example)): vigeu vya GitHub Models vimeondolewa (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); vimeongezwa `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`, na vya hiari `AZURE_OPENAI_API_KEY`; majina yamesasishwa kuwa Microsoft Foundry.
- **Hati** — Zimesasishwa [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md), na [STUDY_GUIDE.md](./STUDY_GUIDE.md) kwa yaliyotajwa hapo juu (vigeu vya mazingira vya usanidi, kipande cha msimbo cha uthibitishaji, mwongozo wa watoa huduma, majina).

### Yaliyoondolewa

- Hatua za kuanza kutumia GitHub Models na vigeu vya mazingira kutoka kwenye hati za usanidi (zimepitwa na wakati kutokana na Azure OpenAI / Microsoft Foundry).

### Usalama / Faragha (usafishaji wa taarifa za umma zilizoshirikiwa)

- Matokeo ya utekelezaji wa daftari za Jupyter yaliyofichua kitambulisho halisi cha **usajili wa Azure**, kikundi cha rasilimali / majina ya rasilimali, na kitambulisho cha muunganisho wa Bing, pamoja na ya msanidi **njia za faili za ndani na majina ya watumiaji**, katika:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Imethibitishwa kuwa hakuna funguo za API, tokeni, vitambulisho vya usajili, au njia binafsi zilizosalia kwenye maudhui ya Kiingereza yanayofuatiliwa (ya `GITHUB_TOKEN` marejeleo yaliyosalia ni tokeni ya GitHub Actions katika mtiririko wa kazi na PAT ya seva ya GitHub MCP katika usanidi wa Somo la 11 — yote ni halali na hayahusiani na GitHub Models).

### Vidokezo na vikwazo vinavyojulikana

- **Haijaendeshwa/haijakusanywa.** Hizi ni sampuli za elimu zilizosasishwa kwa usahihi wa API/na majina; hazikuendeshwa dhidi ya rasilimali halisi za Azure, na sampuli za .NET hazikukusanywa katika mazingira haya. Zithibitishe dhidi ya Microsoft Foundry yako mwenyewe / na utumaji wa Azure OpenAI.
- **Utumaji wa modeli lazima uunge mkono Responses API.** Tumia utumaji kama vile `gpt-4.1-mini`, `gpt-4.1`, au `gpt-5.x` modeli. Modeli za zamani zinaunga mkono utendaji mkuu wa Responses lakini si kila kipengele.
- **Toleo la mfumo wa wakala.** Sampuli zinalenga MAF ya hivi karibuni (`>=1.10.0`). Mwito sanifu wa kuunda wakala ni `client.as_agent(...)`; API zilithibitishwa dhidi ya hati zilizochapishwa za mfumo na toleo lililosakinishwa. Ukiweka toleo tofauti, thibitisha upatikanaji wa mbinu (`as_agent` dhidi ya `create_agent`).
- **Daftari la nne la mtiririko wa kazi la Somo la 08** linabakiza kwa makusudi `AzureAIAgentClient` (kutoka `agent-framework-azure-ai`) kwa sababu linatumia zana zilizopangishwa za Microsoft Foundry Agent Service (Bing grounding, code interpreter); tayari linatumia Responses.
- **.Utumaji chaguomsingi wa .NET.** Sampuli mbili za mtiririko wa kazi wa dotNET za Somo la 08 hapo awali zilikuwa na modeli mahususi iliyoandikwa moja kwa moja; sasa zinatumia chaguomsingi ya `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Ikiwa sampuli inategemea/ingizo la picha, weka `AZURE_OPENAI_DEPLOYMENT` kuwa modeli inayofaa.
- **Foundry Local** hutoa sehemu ya mwisho inayooana na OpenAI **Chat Completions** na imekusudiwa kwa uendelezaji wa ndani; tumia Azure OpenAI / Microsoft Foundry ili kupata seti kamili ya vipengele vya Responses API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->