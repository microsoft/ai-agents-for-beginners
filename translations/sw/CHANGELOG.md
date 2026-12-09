# Rekodi ya Mabadiliko

Mabadiliko yote muhimu kwenye kozi ya **Mawakala wa AI kwa Wanaoanza** yameandikwa kwenye faili hii.

## [Imetolewa] — 2026-12-07

### Yaliyoongezwa

- **Mwongozo wa kuingia kwa akaunti binafsi ya Azure** katika [Usanidi wa Kozi](./00-course-setup/README.md), ikijumuisha kuchagua mpangaji, kubandika mpangaji kwa hiari, ufikiaji wa mradi wa Foundry, uthibitishaji wa usanidi, na utatuzi wa matatizo ya uthibitishaji.
- **Mifano inayoweza kuendeshwa ya wakala wa vidokezo wa Foundry na mifumo ya Copilot** katika Somo la 02, pamoja na mwongozo unaolinganisha vidokezo, mawakala wanaopangishwa, na aina nyingine za mawakala wa Microsoft.
- **Vitegemezi vya hiari vya A2A ya mbali** katika [Somo la 11](./11-agentic-protocols/README.md), vimetenganishwa na usakinishaji chaguomsingi wa kozi kwa sababu daftari la mtiririko wa kazi linaonyesha ushirikiano ndani ya mchakato.
- **Mfano wa usafiri wa wakati mmoja wa Somo la 08 umerekebishwa** ili mpangaji afanye kazi kivyake, kila jibu linalotiririshwa liwe na lebo ya kitambulisho cha kitekelezaji chake, na mwongozo ulingane na grafu ya fan-out ya daftari na kueleza wakati wa kutumia utegemezi wa mfuatano.

### Yaliyobadilishwa

- **Muhtasari wa kozi na mwongozo wa kujifunza vimefanywa upya** katika README kuu na [Mwongozo wa Kujifunza](./STUDY_GUIDE.md), ikifafanua njia za Foundry, Azure OpenAI ya moja kwa moja, na watoa huduma wa ndani na kuweka viungo vya mahitaji ya awali ya masomo.
- **Uthibitishaji wa daftari za Python Agent Framework zinazotumia Foundry umesawazishwa** kwa kutumia vitambulisho vya Azure CLI pamoja na ulengaji wa mpangaji wa hiari na ukaguzi wa awali unaoeleweka. Hakuna mipangilio wala vitambulisho vya Azure vilivyo hai vilivyojumuishwa.
- **Pini chaguomsingi za vitegemezi vya SDK zimesasishwa** na adapta ya hiari ya A2A pamoja na SDK vimeandikwa kando katika `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Seva ya MCP ya Somo la 11 imehamishiwa kwenye API ya MCP SDK 2.x `MCPServer`**, mteja wake wa moja kwa moja umefanywa upya kwa `streamable_http_client`, na seti ya vitegemezi vya MCP 1.x ya onyesho la Chainlit imetengwa. Sampuli ya itifaki inaonyesha maendeleo na uombaji wa maelezo bila arifa zilizopitwa na wakati za sampuli au uwekaji kumbukumbu ulioanzishwa na seva.
- **Mwongozo wa uidhinishaji wa jaribio la msingi umerekebishwa** ili kutumia Foundry Agent Consumer kwa utambulisho wa mzigo wa kazi badala ya jukumu la Foundry User la msanidi.

### Uthibitishaji na vikwazo

- Seti za vitegemezi za sasa za mzizi na Chainlit iliyotengwa zilisuluhishwa kwa mafanikio kwa kutumia `pip install --dry-run`; faharasa za vifurushi zilizochapishwa zilithibitisha kuwa matoleo yaliyobandikwa ya Agent Framework, Azure, na MCP ni ya sasa.
- Majaribio sita ya hifadhi ya matukio ya MCP yalifaulu. Jaribio la muunganisho wa loopback kwenye MCP SDK 2.3.0 liliorodhesha zana, likakubali uombaji wa maelezo, likatumia zana zote tatu za seva na kupokea miito ya kurudisha taarifa za maendeleo; grafu ya usafiri wa wakati mmoja pia ilifaulu kwenye Agent Framework Core 1.26.0 ikitumia mawakala wa majaribio wa ndani.
- Uthibitishaji wa awali wa moja kwa moja ulijumuisha daftari kumi kuu za Python Agent Framework na mifano ya wakala wa vidokezo na mfumo wa Somo la 02, huku majaribio matano mahususi ya uthibitishaji yakifaulu. Ulifanywa kabla ya uboreshaji wa sasa wa vitegemezi na hauthibitishi kuwa kila daftari litafaulu kwa pini za sasa.
- Jozi ya vifurushi vya hiari vya A2A ilifaulu ukaguzi wa vitegemezi na uundaji wa mteja wa ndani. Ushirikiano wa A2A ya mbali haukujaribiwa.
- Kuingia kwa akaunti binafsi, utekelezaji wa Foundry iliyopangishwa, uendeshaji wa daftari unaotumia Azure, mtiririko wa muunganisho wa Bing wa Somo la 08, na utumaji wa wakala aliyepangishwa havikujaribiwa moja kwa moja; mtiririko wa kazi wa Somo la 08 ulijaribiwa kwa kutumia mawakala wa majaribio wa ndani.
- Hakuna mipangilio wala vitambulisho vya mradi vilivyo hai vilivyoongezwa, na faili za tafsiri hazikubadilishwa.

## [Imetolewa] — 2026-12-02

### Yaliyoongezwa

- **Muhtasari wa aina za mawakala wa Microsoft** katika [Somo la 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): majedwali ya kulinganisha mawakala wa Microsoft 365 Copilot wa aina ya declarative na custom engine, pamoja na mawakala wa Microsoft Foundry wa aina ya prompt, voice-based prompt na hosted; mwongozo wa wakati wa utekelezaji wa Microsoft Copilot harness (preview); mwongozo wa kuchagua na maswali matatu ya kupima maarifa.
- **Viungo vya kurukia maudhui yanayohusiana** kutoka [Somo la 01](./01-intro-to-ai-agents/README.md), [Somo la 14](./14-microsoft-agent-framework/README.md), na [Somo la 16](./16-deploying-scalable-agents/README.md), pamoja na viungo vya uhandisi wa muktadha na kumbukumbu katika Masomo ya 12 na 13.

### Yaliyobadilishwa

- **Mwongozo wa huduma wa Somo la 02** sasa unatumia Microsoft Foundry Agent Service (zamani Azure AI Agent Service), unaondoa kauli ya jumla kuhusu hakikisho la umma, unatofautisha stack ya V2 ya kozi na mifano ya SDK ya thread/run iliyopitwa na wakati, na unaweka viungo vya nyaraka za sasa.
- **Mwongozo wa upangishaji wa Somo la 16** sasa unatofautisha umiliki wa uratibu katika wakala aliyepangishwa na uratibu unaosimamiwa na Foundry katika wakala wa prompt. Microsoft Copilot harness preview haipendekezwi kwa mizigo ya kazi ya uzalishaji.
- **Marekebisho yanayotegemea vyanzo vya sasa** yanajumuisha Work IQ Dev Tools kama njia inayopendekezwa ya pro-code kwa hali zinazotumika za mawakala declarative wa Microsoft 365, na chaguo la Copilot Studio la kuunda wakala unaotumia harness kutoka kwa wakala wa standard-harness.

### Dokezo na vikwazo vinavyojulikana

- Mitiririko ya kazi ya declarative ya Foundry (preview) ilisitishwa tarehe **1 Desemba 2026**; muhtasari unaelekeza kwenye uratibu unaotegemea msimbo wa Microsoft Agent Framework na mwongozo wa uhamishaji.
- Vyanzo vilikaguliwa tarehe **2 Desemba 2026**. Sampuli za msimbo, daftari, vitegemezi na CI havijabadilishwa. Tafsiri na picha zilizotafsiriwa zimeachwa kwa Co-op Translator baada ya kuunganisha.

## [Imetolewa] — 2026-07-14

Toleo hili linaondoa kozi kwenye miundo miwili mipya iliyopitwa na wakati, linahamisha daftari zilizobaki za Somo kwenye API thabiti ya Microsoft Agent Framework, na linathibitisha daftari za Python dhidi ya utumaji wa Microsoft Foundry unaoishi.

### Yaliyobadilishwa

- **Imeondoa miundo iliyopitwa na wakati (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Zote `gpt-4.1` na `gpt-4.1-mini` sasa zimepitwa na wakati (tarehe iliyochapishwa ya kusitishwa ni **14 Oktoba 2026**). Marejeleo yote ya kozi (nyaraka, `.env.example`, daftari na sampuli za Python/.NET) yalibadilishwa na `gpt-5-mini` ambayo hayajapitwa na wakati. Mfano wa kuelekeza miundo wa Somo la 16 unahifadhi ulinganisho wa ndogo/kubwa kwa kutumia `gpt-5-nano` (ndogo) na `gpt-5-mini` (kubwa). Faili za wahusika wengine zilizojumuishwa ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), maandishi ya kihistoria ya GitHub Models, na dokezo la uwezo la ujuzi wa `azure-openai-to-responses` viliachwa bila kubadilishwa kimakusudi.
- **Daftari la kukabidhiana la Somo la 14 limehamishiwa kwenye API thabiti.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) sasa linatumia `agent_framework.orchestrations.HandoffBuilder` pamoja na `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, utiririshaji unaotegemea `event.type`, na `FoundryChatClient` (vikibadilisha alama za kabla ya 1.0 zilizoondolewa: `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent`).
- **Daftari la human-in-the-loop la Somo la 14 limehamishiwa kwenye API thabiti.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) sasa linasitisha kupitia `ctx.request_info(...)` + `@response_handler` (vikibadilisha `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse` vilivyoondolewa), linaunda kwa kutumia `WorkflowBuilder(start_executor=..., output_executors=[...])`, linaendesha matokeo yaliyopangwa kupitia `default_options={"response_format": ...}`, na linatumia jibu lililoandikwa mapema ili daftari liendeshwe bila usimamizi (bila `input()` inayozuia utekelezaji).
- **Usanidi wa mazingira** ([.env.example](../../.env.example)): majina ya utumaji wa modeli yalibadilishwa kuwa `gpt-5-mini`; `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (uelekezaji wa Somo la 16) na `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` iliyokosekana awali (matumizi ya kivinjari ya Somo la 15) viliongezwa.
- **Vitegemezi** ([requirements.txt](../../requirements.txt)): `agent-framework`, `agent-framework-foundry`, na `agent-framework-openai` vilibandikwa kwenye `~=1.10.0` ili kupata seti inayojitegemea na iliyothibitishwa (toleo la 1.11.0 linajumuisha mabadiliko ya majaribio yanayovunja ulinganifu katika sehemu zinazotumiwa na masomo haya).

### Dokezo na vikwazo vinavyojulikana

- **Imethibitishwa dhidi ya Microsoft Foundry inayotumika.** Daftari za Python ziliendeshwa bila kiolesura kwa kutumia `nbconvert` dhidi ya mradi wa Microsoft Foundry kwa kutumia `gpt-5-mini` (na `gpt-5-nano` kwa uelekezaji wa Somo la 16). Tumia miundo sawia isiyopitwa na wakati katika mradi wako mwenyewe; daftari husoma jina la utumaji kutoka `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Baadhi ya masomo bado yanahitaji rasilimali za ziada.** Somo la 05 linahitaji Azure AI Search; mtiririko wa kazi wa kuweka msingi wa Bing wa Somo la 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) unahitaji muunganisho wa Bing na zana zilizopangishwa za Microsoft Foundry Agent Service; Somo la 13 (Cognee) na Somo la 17 (Foundry Local) yanahitaji mazingira yao ya utekelezaji.

## [Imetolewa] — 2026-07-13

Toleo hili linaongeza masomo mawili mapya yanayokamilisha mkondo wa utumaji — kupanua mawakala hadi Microsoft Foundry na kuwashusha hadi kituo kimoja cha kazi — pamoja na mchakato wa majaribio ya msingi, urambazaji wa kozi ulioboreshwa, ujuzi mpya kwa wanafunzi, na chapa iliyosasishwa.

### Yaliyoongezwa

- **Somo la 16 — Kutuma Mawakala Wanaoweza Kupanuliwa kwa Microsoft Foundry.** Somo jipya [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) na daftari linaloweza kuendeshwa [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) linalounda wakala wa uzalishaji wa usaidizi kwa wateja (zana, RAG, kumbukumbu, uelekezaji wa modeli, uhifadhi wa majibu kwenye kache, idhini ya binadamu, lango la tathmini, na ufuatiliaji wa OpenTelemetry), pamoja na michoro ya Mermaid ya uundaji/utumaji/wakati wa utekelezaji, jaribio la maarifa, kazi, na changamoto.
- **Somo la 17 — Kuunda Mawakala wa AI wa Ndani kwa Foundry Local na Qwen.** Somo jipya [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) na daftari [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) linalounda msaidizi wa uhandisi unaotumia kifaa pekee (kuita vitendaji vya Qwen kupitia Foundry Local, zana za faili zilizowekwa kwenye sandbox, RAG ya ndani kwa Chroma, MCP ya ndani ya hiari), pamoja na michoro ya ya ndani pekee/RAG ya ndani/kuita zana, jaribio la maarifa, kazi, na changamoto.
- **Mchakato wa majaribio ya msingi.** Mtiririko mpya wa kazi wa [Jaribio la Msingi la AI](https://github.com/marketplace/actions/ai-smoke-test) [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) pamoja na katalogi za kila somo chini ya [tests/](./tests/README.md) kwa mawakala wanaoweza kutumwa katika Masomo ya 01, 04, 05, na 16, zikiwa na README ya faharasa inayounganisha kila katalogi na somo lake pamoja na jina la wakala aliyepangishwa. Somo la 16 linaongeza sehemu ya "Kuthibitisha Wakala Aliyetumwa kwa Majaribio ya Msingi"; Masomo ya 01/04/05 yanaongeza kiungo cha hiari cha majaribio ya msingi.
- **Ujuzi wa wanafunzi.** Ujuzi mpya wa Agent Skills chini ya `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (unaokusanya mwongozo wa Masomo ya 16 na 17), na [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (jinsi ya kuthibitisha sampuli za daftari dhidi ya usanidi hai wa Microsoft Foundry / Azure OpenAI).
- **Kichochezi cha uthibitishaji wa daftari.** Kipya [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) kinachoendesha kila daftari la Python bila kiolesura kwa kutumia `nbconvert` na kuchapisha jedwali la PASS/FAIL (pamoja na `results.json`). Hutambua kiotomatiki mzizi wa repo na Python, huondoa daftari zisizo za kozi (`.venv`, `site-packages`, `translations`, vipengee vya kiolezo cha ujuzi) na daftari za `.NET` kwa chaguomsingi, na kinaauni `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, na `-Python`.
- **Urambazaji wa kozi.** Viungo vya somo Lililotangulia/Linalofuata viliongezwa kwenye Masomo ya 11–15 (vilivyokosekana awali) ili kozi nzima iunganishwe kutoka 00 → 18 katika pande zote mbili.
- **Vijipicha vipya.** Vijipicha vya masomo ya 16 na 17, pamoja na picha mpya ya kijamii ya hazina [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (sasa inatangaza masomo mawili mapya na URL ya `aka.ms/ai-agents-beginners`).
- **Vitegemezi** ([requirements.txt](../../requirements.txt)): `foundry-local-sdk` na `chromadb` viliongezwa kwa Somo la 17.

### Yaliyobadilishwa

- **Jedwali la masomo la [README.md](./README.md) kuu**: Masomo ya 16 na 17 sasa yana viungo vya maudhui yake (awali yalikuwa "Yanakuja Hivi Karibuni"); picha ya hazina ilisasishwa hadi `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: Masomo ya 16 na 17 yaliongezwa kwenye mwongozo wa kila somo na njia za kujifunza, pamoja na sehemu ya "Kuthibitisha Mawakala Waliotumwa kwa Majaribio ya Msingi".
- **[AGENTS.md](./AGENTS.md)**: idadi/maelezo ya masomo yalisasishwa (00–18), sehemu ya uthibitishaji wa majaribio ya msingi iliongezwa, na mifano ya kutaja sampuli za Somo la 16/17 iliongezwa.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "Somo Lililotangulia" sasa linaelekeza kwenye Somo la 17 (awali lilikuwa Somo la 15), na kukamilisha mfuatano.
- **Marejeleo ya modeli sanifu kwenye modeli ambazo hazijaacha kutumika.** Yalibadilisha marejeleo yote ya `gpt-4o` / `gpt-4o-mini` katika kozi nzima (nyaraka, `.env.example`, daftari na sampuli za Python/.NET) na `gpt-4.1-mini` — `gpt-4o` (matoleo yote) itaacha kutumika mwaka wa 2026. Mfano wa kuelekeza modeli katika Somo la 16 unaendelea kuonyesha tofauti kati ya modeli ndogo/kubwa kwa kutumia `gpt-4.1-mini` (ndogo) na `gpt-4.1` (kubwa). Daftari za Python sasa huchagua modeli kutoka kwa vigezo vya mazingira (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) badala ya kuweka jina la modeli moja kwa moja kwenye msimbo.

### Vidokezo na vikwazo vinavyojulikana

- **Uidhinishaji wa jaribio la moshi.** Sanidi siri za Azure OIDC (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) na upe utambulisho wa mzigo wa kazi jukumu la **Foundry Agent Consumer** kwa kila wakala lengwa, au katika upeo wa mradi unapojaribu mawakala wengi. Utambulisho wa mtiririko wa kazi hauhitaji jukumu la msanidi programu la **Foundry User**. Tazama [tests/README.md](./tests/README.md).
- **Somo la 17 ni la ndani pekee.** Halina kipeo cha Foundry Responses, kwa hivyo kitendo cha jaribio la moshi hakitumiki; lithibitishe kwa kuendesha daftari kwenye kompyuta yako.

## [Imetolewa] — 2026-07-06

Toleo hili linahamishia kozi kwenye **Azure OpenAI Responses API**, linabainisha majina ya bidhaa kuwa **Microsoft Foundry** na **Microsoft Agent Framework (MAF)**, linaacha kutumia GitHub Models, linasasisha matoleo ya SDK, na linaongeza maudhui mapya kuhusu modeli za ndani na upangishaji wa mifumo mingine kwenye Foundry.

### Vilivyoongezwa

- **Ujuzi wa uhamishaji** — Lilisakinisha Ujuzi wa Wakala wa [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) (kutoka [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) chini ya `.agents/skills/`, pamoja na marejeleo yake na hati ya kichanganuzi.
- **Foundry Local (endesha modeli kwenye kifaa)** — Sehemu mpya ya "Mtoa Huduma Mbadala: Foundry Local" katika [00-course-setup/README.md](./00-course-setup/README.md) inayohusu usakinishaji (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`, na kuunganisha `FoundryLocalManager` na Microsoft Agent Framework kupitia `OpenAIChatClient`.
- **Kupangisha mawakala wa LangChain / LangGraph kwenye Microsoft Foundry** — Sehemu mpya katika [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) pamoja na sampuli inayoweza kuendeshwa [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) inayotumia `langchain-azure-ai[hosting]` na `ResponsesHostServer` (itifaki ya `/responses`), kwa kutegemea [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Sehemu mpya ya "Mfano wa Ulimwengu Halisi: Microsoft Project Opal" katika [15-browser-use/README.md](./15-browser-use/README.md) inayowasilisha Opal kama wakala wa biashara wa kutumia kompyuta na kuhusisha na dhana za kozi (binadamu-katika-mzunguko, uaminifu/usalama, upangaji, Ujuzi).
- **Sampuli ya pili ya Python ya Somo la 02** — Iliongeza [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (tazama "Vilivyobadilishwa" — ilihamishwa kutoka daftari la awali la Semantic Kernel) na kuiunganisha katika README ya somo.
- Sehemu ya **Modeli na Watoa Huduma** imeongezwa kwenye [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Vilivyobadilishwa

- **Chat Completions → Responses API (Python).** Sampuli zilizoiita modeli moja kwa moja zilihamishwa kutoka Chat Completions kwenda Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), zikitumia mteja wa `OpenAI` dhidi ya kipeo thabiti cha Azure OpenAI `/openai/v1/` (bila `api_version`). Sampuli zilizoathiriwa ni pamoja na:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — maelezo kamili ya hatua kwa hatua ya kuita vitendaji (muundo wa zana umebadilishwa kuwa muundo wa Responses, matokeo ya zana yanarejeshwa kama `function_call_output`, `max_output_tokens`, n.k.).
- **GitHub Models → Azure OpenAI.** GitHub Models imeacha kutumika (itaondolewa **Julai 2026**) na haitumii Responses API. Njia zote za msimbo za GitHub Models zilibadilishwa kuwa Azure OpenAI / Microsoft Foundry katika sampuli za Python na .NET:
  - Python: Madaftari ya mtiririko wa kazi ya Somo la 08 (`01`–`03`), Somo la 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + nyaraka zake zinazoambatana za `.md`, na madaftari/`.md` ya mtiririko wa kazi wa dotNET wa Somo la 08 (`01`–`03`) sasa zinatumia `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` na `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** `02-semantic-kernel.ipynb` ya awali iliandikwa upya ili kutumia Microsoft Agent Framework pamoja na Azure OpenAI (Responses API) na kubadilishwa jina kuwa `02-python-agent-framework-azure-openai.ipynb`.
- **Imesanifishwa kwa `FoundryChatClient` + `as_agent`.** Msimbo wa README na daftari uliotumia `AzureAIProjectAgentProvider` ulisanifishwa kwa kufuata muundo wa kawaida uliotumiwa na Somo la 01 na sampuli za mfumo wenyewe: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` pamoja na `provider.as_agent(...)`. Ulisasishwa katika README na madaftari ya Masomo ya 02–14 (k.m., kumbukumbu ya Somo la 13, madaftari yote ya Somo la 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Majina ya bidhaa.** Yalibadilishwa katika maudhui yote ya Kiingereza:
  - "Azure AI Foundry" / "Azure AI Studio" → **Microsoft Foundry**
  - "Azure AI Agent Service" → **Microsoft Foundry Agent Service**
  - (Hayajabadilika: "Azure OpenAI", "Azure AI Search", "Azure AI Inference", na majina ya vigezo vya mazingira.)
- **Vitegemezi** ([requirements.txt](../../requirements.txt)):
  - Yaliweka matoleo ya `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0` kuwa maalum.
  - Liliweka `openai>=1.108.1` kuwa maalum (kiwango cha chini kinachohitajika kwa Responses API).
  - Liliondoa `azure-ai-inference` (ilitumiwa tu na sampuli za GitHub Models zilizohamishwa).
- **Usanidi wa mazingira** ([.env.example](../../.env.example)): liliondoa vigezo vya GitHub Models (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); likaongeza `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`, na `AZURE_OPENAI_API_KEY` ya hiari; likasasisha majina ya Microsoft Foundry.
- **Nyaraka** — Lilisasaisha [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md), na [STUDY_GUIDE.md](./STUDY_GUIDE.md) kuhusu yaliyotajwa hapo juu (vigezo vya mazingira vya usanidi, kipande cha msimbo cha uthibitishaji, mwongozo wa watoa huduma, majina).

### Vilivyoondolewa

- Hatua za kuanza kutumia GitHub Models na vigezo vya mazingira vimeondolewa kwenye nyaraka za usanidi (vimebadilishwa na Azure OpenAI / Microsoft Foundry).

### Usalama / Faragha (usafishaji wa kushiriki hadharani)

- Matokeo ya utekelezaji wa daftari za Jupyter yaliyofichua **kitambulisho halisi cha usajili wa Azure**, majina ya kikundi cha rasilimali / rasilimali na kitambulisho cha muunganisho wa Bing, pamoja na **njia za faili za ndani na majina ya watumiaji** ya msanidi programu, yalifutwa katika:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Ilithibitishwa kuwa hakuna funguo za API, tokeni, vitambulisho vya usajili, au njia za kibinafsi zilizosalia katika maudhui ya Kiingereza yanayofuatiliwa (marejeleo ya `GITHUB_TOKEN` yaliyosalia ni tokeni ya GitHub Actions katika mitiririko ya kazi na PAT ya seva ya GitHub MCP katika usanidi wa Somo la 11 — yote ni halali na hayahusiani na GitHub Models).

### Vidokezo na vikwazo vinavyojulikana

- **Haikuendeshwa/kukompiliwa.** Hizi ni sampuli za kielimu zilizosasishwa ili API/majina yawe sahihi; hazikuendeshwa dhidi ya rasilimali za Azure zinazotumika, na sampuli za .NET hazikukompiliwa katika mazingira haya. Zithibitishe dhidi ya uwekaji wako mwenyewe wa Microsoft Foundry / Azure OpenAI.
- **Uwekaji wa modeli lazima utumie Responses API.** Tumia uwekaji kama `gpt-4.1-mini`, `gpt-4.1`, au modeli ya `gpt-5.x`. Modeli za zamani zinaunga mkono utendaji msingi wa Responses lakini si kila kipengele.
- **Toleo la mfumo wa mawakala.** Sampuli zinalenga MAF ya hivi karibuni (`>=1.10.0`). Wito wa kawaida wa kuunda wakala ni `client.as_agent(...)`; API zilithibitishwa kwa kutumia nyaraka zilizochapishwa za mfumo na toleo lililosakinishwa. Ukiweka toleo tofauti, thibitisha upatikanaji wa mbinu (`as_agent` dhidi ya `create_agent`).
- **Daftari la 04 la mtiririko wa kazi wa Somo la 08** linaacha `AzureAIAgentClient` kimakusudi (kutoka `agent-framework-azure-ai`) kwa sababu linatumia zana zinazopangishwa na Microsoft Foundry Agent Service (Bing grounding, mkalimani wa msimbo); tayari linatumia Responses.
- **Uwekaji chaguomsingi wa .NET.** Sampuli mbili za mtiririko wa kazi wa dotNET katika Somo la 08 hapo awali ziliweka modeli mahususi moja kwa moja kwenye msimbo; sasa zinatumia `AZURE_OPENAI_DEPLOYMENT` chaguomsingi (`gpt-4.1-mini`). Ikiwa sampuli inategemea ingizo la multimodal/maono, weka `AZURE_OPENAI_DEPLOYMENT` kuwa modeli inayofaa.
- **Foundry Local** hutoa kipeo cha **Chat Completions** kinachooana na OpenAI na kimekusudiwa kwa uendelezaji wa ndani; tumia Azure OpenAI / Microsoft Foundry ili kupata seti kamili ya vipengele vya Responses API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->