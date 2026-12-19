# Változásnapló

Az **AI Agents for Beginners** kurzus minden jelentős változását ez a fájl dokumentálja.

## [Released] — 2026-12-07

### Hozzáadva

- **Útmutató személyes fiókkal történő Azure-bejelentkezéshez** a [Course Setup](./00-course-setup/README.md), beleértve a bérlő kiválasztását, az opcionális bérlőrögzítést, a Foundry-projekthez való hozzáférést, a telepítés ellenőrzését és a hitelesítési hibák elhárítását.
- **Futtatható Foundry promptügynök- és Copilot harness-példák** a 02. leckében, valamint útmutatás a prompt-, hosztolt és egyéb Microsoft-ügynöktípusok összehasonlításához.
- **Opcionális távoli A2A-függőségek** a [11. leckében](./11-agentic-protocols/README.md), az alapértelmezett kurzustelepítéstől elkülönítve, mivel a munkafüzetfolyamat azonos folyamaton belüli együttműködést mutat be.
- **Javítottuk a 08. lecke párhuzamos utazástervezési példáját** így a tervező önállóan működik, minden streamelt válaszon szerepel a végrehajtó azonosítója, az útmutató pedig megfelel a munkafüzet fan-out gráfjának, és ismerteti, mikor érdemes szekvenciális függőséget használni.

### Módosítva

- **Frissítettük a kurzus áttekintését és a tanulási útmutatót** a fő README-ben és a [Study Guide](./STUDY_GUIDE.md)dokumentumban, tisztázva a Foundry, a közvetlen Azure OpenAI- és a helyi szolgáltatói útvonalakat, valamint hivatkozva a leckék előfeltételeire.
- **Egységesítettük a Foundry-alapú Python Agent Framework-munkafüzetek hitelesítését** Azure CLI-hitelesítő adatokra, opcionális bérlőmegadással és hasznos előzetes ellenőrzésekkel. Élő Azure-beállításokat és hitelesítő adatokat nem tartalmaz.
- **Frissítettük az alapértelmezett SDK-függőségek verziórögzítéseit** és külön dokumentáltuk az opcionális A2A-adaptert és SDK-t a `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **A 11. lecke MCP-kiszolgálóját áttelepítettük az MCP SDK 2.x `MCPServer` API-jára**, és frissítettük a közvetlen kliensét a `streamable_http_client`verzióhoz, a Chainlit bemutató MCP 1.x-es függőségeit pedig különválasztottuk. A protokollpélda az elavult, kiszolgáló által kezdeményezett mintavételezés vagy naplózási értesítések helyett az előrehaladás és az információkérés bemutatására szolgál.
- **Javítottuk a smoke tesztek engedélyezésére vonatkozó útmutatást** hogy a munkaterhelés identitásához a Foundry Agent Consumer szerepkört használja a fejlesztő Foundry User szerepköre helyett.

### Ellenőrzés és korlátozások

- A jelenlegi gyökérszintű és elkülönített Chainlit-függőségi készletek sikeresen feloldódtak a következővel: `pip install --dry-run`; a közzétett csomagindexek megerősítették, hogy a rögzített Agent Framework-, Azure- és MCP-verziók naprakészek.
- Hat MCP-eseménytároló-teszt sikeresen lefutott. Az MCP SDK 2.3.0-val végzett loopback-integrációs futtatás felsorolta az eszközöket, elfogadta az információkérést, mindhárom kiszolgálóeszközt futtatta, és előrehaladási visszahívásokat kapott; a párhuzamos utazástervezési gráf is sikeresen lefutott az Agent Framework Core 1.26.0-val, helyi tesztügynökök használatával.
- A korábbi élő ellenőrzés tíz alapvető Python Agent Framework-munkafüzetre és a 02. lecke promptügynök- és harness-példáira terjedt ki, öt sikeres célzott hitelesítési teszttel. Ez megelőzte a jelenlegi függőségfrissítést, és nem bizonyítja, hogy minden munkafüzet működik a mostani verziórögzítésekkel.
- Az opcionális A2A-csomagpár sikeresen teljesítette a függőségellenőrzéseket és a helyi klienspéldányosítást. A távoli A2A-együttműködést nem teszteltük.
- A személyes fiókkal való bejelentkezést, a hosztolt Foundry-futtatást, az Azure-alapú munkafüzet-futtatásokat, a 08. lecke Bing-kapcsolati munkafolyamatát és a hosztolt ügynökök üzembe helyezését nem teszteltük élő környezetben; a 08. lecke munkafolyamatát helyi tesztügynökökkel próbáltuk ki.
- Nem adtunk hozzá élő projektbeállításokat vagy hitelesítő adatokat, és a fordítási fájlok sem változtak.

## [Released] — 2026-12-02

### Hozzáadva

- **A Microsoft-ügynöktípusok áttekintése** a [02. leckében](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): összehasonlító táblázatok a Microsoft 365 Copilot deklaratív/egyéni motoros ügynökeiről és a Microsoft Foundry prompt-, hangalapú prompt- és hosztolt ügynökeiről; a Microsoft Copilot harness (előzetes verziójának) futtatási útmutatója; választási útmutató és három tudásellenőrző kérdés.
- **Kereszthivatkozások** a [01. leckéből](./01-intro-to-ai-agents/README.md), [a 14. leckére](./14-microsoft-agent-framework/README.md), és [a 16. leckére](./16-deploying-scalable-agents/README.md), továbbá hivatkozások a kontextustervezéshez és a memóriához a 12. és 13. leckében.

### Módosítva

- **A 02. lecke szolgáltatási útmutatója** mostantól a Microsoft Foundry Agent Service-t használja (korábban Azure AI Agent Service), eltávolítja az általános, nyilvános előzetes verzióra vonatkozó kijelentést, megkülönbözteti a kurzus V2-es készletét az örökölt thread/run SDK-példáktól, és hivatkozik az aktuális dokumentációra.
- **A 16. lecke üzemeltetési útmutatója** mostantól megkülönbözteti a hosztolt ügynök saját vezénylését a promptügynök Foundry által kezelt vezénylésétől. A Microsoft Copilot harness előzetes verziója éles munkaterhelésekhez nem ajánlott.
- **A jelenlegi források javításai** közé tartozik a Work IQ Dev Tools ajánlása a támogatott Microsoft 365 deklaratívügynök-forgatókönyvek professzionális kódolási útvonalaként, valamint a Copilot Studio lehetősége, hogy szabványos harness-ügynökből harness-alapú ügynököt hozzon létre.

### Megjegyzések és ismert korlátozások

- A Foundry deklaratív munkafolyamatai (előzetes verziója) 2026. december 1-jén megszűnt **2026. december 1-jén**; az áttekintés a Microsoft Agent Framework kódalapú vezénylésére és az áttelepítési útmutatóra hivatkozik.
- A források ellenőrzésének dátuma: **2026. december 2.**. A kódminták, munkafüzetek, függőségek és CI változatlanok. A fordításokat és a lefordított képeket az egyesítés után a Co-op Translator kezeli.

## [Released] — 2026-07-14

Ez a kiadás két, nemrég elavulttá nyilvánított modell használatát szünteti meg, a fennmaradó lecke-munkafüzeteket áttelepíti a Microsoft Agent Framework stabil API-jára, és élő Microsoft Foundry-telepítés ellenében ellenőrzi a Python-munkafüzeteket.

### Módosítva

- **Átállás az elavult modellekről (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Mindkettő `gpt-4.1` és `gpt-4.1-mini` mostantól elavult (a közzétett kivezetési dátumuk **2026. október 14.**). A kurzus minden hivatkozását lecseréltük (dokumentáció, `.env.example`, Python-/.NET-munkafüzetek és minták) a nem elavult `gpt-5-mini`verzióra. A 16. lecke modellirányítási példája megtart egy kisebb/és nagyobb különbséget, a `gpt-5-nano` (kicsi) és `gpt-5-mini` (nagy)modellek használatával. A külső felektől származó, vendorizált fájlok ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), a korábbi GitHub Models-szöveg és a `azure-openai-to-responses` képességekről szóló megjegyzései szándékosan változatlanok maradtak.
- **A 14. lecke átadási munkafüzetét áttelepítettük a stabil API-ra.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) mostantól a `agent_framework.orchestrations.HandoffBuilder` használja, `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`alapú adatfolyam-kezeléssel, és `FoundryChatClient` (az eltávolított, 1.0 előtti `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` szimbólumok helyett.).
- **A 14. lecke emberi beavatkozást tartalmazó munkafüzetét áttelepítettük a stabil API-ra.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) mostantól a `ctx.request_info(...)` + `@response_handler` (használatával szüneteltet, az eltávolított `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`)helyett, a következővel készül: `WorkflowBuilder(start_executor=..., output_executors=[...])`, a strukturált kimenetet a `default_options={"response_format": ...}`segítségével kezeli, és programozott választ használ, hogy a munkafüzet felügyelet nélkül is lefusson (blokkolás nélkül `input()`).
- **Környezeti konfiguráció** ([.env.example](../../.env.example)): a modelltelepítések nevét erre módosítottuk: `gpt-5-mini`; hozzáadtuk a `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (16. lecke modellirányítását) és a korábban hiányzó `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (15. lecke böngészőhasználatát).
- **Függőségek** ([requirements.txt](../../requirements.txt)): rögzítettük a `agent-framework`, `agent-framework-foundry`és a `agent-framework-openai` verzióját `~=1.10.0` az egymással konzisztens, ellenőrzött készlet érdekében (az 1.11.0 kísérleti, kompatibilitást törő változásokat tartalmaz azokban az API-felületekben, amelyeket ezek a leckék használnak).

### Megjegyzések és ismert korlátozások

- **Élő Microsoft Foundry-környezetben ellenőrizve.** A Python-munkafüzetek felügyelet nélküli futtatása a következővel történt: `nbconvert` egy Microsoft Foundry-projekttel, amely a következőket használta: `gpt-5-mini` (és `gpt-5-nano` a 16. lecke modellirányításához). Saját projektjében telepítsen ezeknek megfelelő, nem elavult modelleket; a munkafüzetek a telepítés nevét innen olvassák be: `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Egyes leckékhez továbbra is további erőforrások szükségesek.** Az 05. leckéhez Azure AI Search szükséges; a 08. lecke Bing-alapú megalapozási munkafolyamatához (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) Bing-kapcsolat és Microsoft Foundry Agent Service által hosztolt eszközök kellenek; a 13. leckében (a Cognee) és a 17. leckében (a Foundry Local) saját futtatókörnyezetet igényel.

## [Released] — 2026-07-13

Ez a kiadás két új leckével teszi teljessé az üzembe helyezési folyamatot — az ügynökök Microsoft Foundryval történő felskálázásától az egyetlen munkaállomáson való futtatásukig —, emellett smoke tesztelési folyamatot, frissített kurzusnavigációt, új tanulói készségeket és megújult arculatot ad hozzá.

### Hozzáadva

- **16. lecke — Skálázható ügynökök üzembe helyezése Microsoft Foundryval.** Új lecke [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) és futtatható munkafüzet [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) egy éles ügyféltámogató ügynök létrehozása (eszközökkel, RAG-gel, memóriával, modellirányítással, válaszgyorsítótárazással, emberi jóváhagyással, kiértékelési kapuval és OpenTelemetry-nyomkövetéssel), fejlesztési/üzembe helyezési/futtatókörnyezetet ábrázoló Mermaid-diagramokkal, tudásellenőrzéssel, feladattal és kihívással.
- **17. lecke — Helyi MI-ügynökök létrehozása Foundry Local és Qwen használatával.** Új lecke [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) és munkafüzet [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) egy teljes egészében eszközön futó mérnöki asszisztens létrehozása (Qwen-függvényhívással a Foundry Localon keresztül, elkülönített fájleszközökkel, helyi RAG-gel a Chroma használatával és opcionális helyi MCP-vel), kizárólag helyi / helyi RAG-es / eszközhívási diagramokkal, tudásellenőrzéssel, feladattal és kihívással.
- **Smoke tesztelési folyamat.** Új [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) munkafolyamat [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) valamint leckénkénti katalógusok a [tests/](./tests/README.md) mappában az 01., 04., 05. és 16. leckében üzembe helyezhető ügynökökhöz, továbbá egy index-README, amely minden katalógust a leckéjéhez és a hosztolt ügynök nevéhez rendel. A 16. lecke „Üzembe helyezett ügynök ellenőrzése smoke tesztekkel” című szakasszal bővül; az 01./04/és 05. lecke opcionális hivatkozást kap a smoke tesztekre.
- **Tanulói készségek.** Új Agent Skills a következő helyen: `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (a 16. és 17. lecke útmutatójának csomagolásához), valamint a [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (a munkafüzetminták élő Microsoft Foundryval való ellenőrzéséhez / Azure OpenAI-beállítás).
- **Munkafüzet-ellenőrző futtató.** Új [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) amely minden Python-munkafüzetet felügyelet nélkül futtat a következővel: `nbconvert` és PASS/FAIL mátrixot (ír ki `results.json`). Automatikusan felismeri a tárház gyökérkönyvtárát és a Pythont, alapértelmezés szerint kihagyja a nem kurzushoz tartozó munkafüzeteket (`.venv`, `site-packages`, `translations`, a készségsablonok eszközeit) és `.NET` munkafüzeteket, továbbá támogatja a `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`lehetőséget is, és `-Python`.
- **Kurzusnavigáció.** Hozzáadtuk az Előző/és Következő lecke hivatkozásokat a 11–15. leckéhez (amelyek korábban hiányoztak) így a teljes kurzus mindkét irányban összekapcsolja a 00–18. leckéket.
- **Új bélyegképek.** A 16. és 17. lecke bélyegképei, valamint frissített közösségi tárházkép [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (most már az új leckéket és a `aka.ms/ai-agents-beginners` URL-címet hirdeti).
- **Függőségek** ([requirements.txt](../../requirements.txt)): hozzáadtuk a `foundry-local-sdk` és a `chromadb` csomagot a 17. leckéhez.

### Módosítva

- **A fő [README.md](./README.md)** leckéket felsoroló táblázatában a 16. és 17. lecke most már a saját tartalmára hivatkozik (korábban „Hamarosan” állt); a tárház képe frissült erre: `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: hozzáadtuk a 16. és 17. leckét a leckénkénti útmutatóhoz és a tanulási útvonalakhoz, valamint egy „Üzembe helyezett ügynökök ellenőrzése smoke tesztekkel” című szakaszt.
- **[AGENTS.md](./AGENTS.md)**: frissítettük a leckék számát/leírását (00–18), hozzáadtunk egy smoke tesztelési ellenőrzési szakaszt, valamint példákat a 16./és 17. lecke mintáinak elnevezésére.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "Az „Előző lecke” hivatkozás most már a 17. leckére mutat (korábban a 15. leckére mutatott), így teljessé vált a lánc.
- **Szabványos modellhivatkozások nem elavult modellekhez.** Az összes `gpt-4o` / `gpt-4o-mini` hivatkozást a kurzusban (dokumentációban, `.env.example`, Python/.NET-jegyzetfüzetekben és -példákban) a következőkkel: `gpt-4.1-mini` — `gpt-4o` (minden verzió) és nagy közötti kontrasztot használva/kis `gpt-4.1-mini` (kicsi) és `gpt-4.1` (nagy). A Python-jegyzetfüzetek most környezeti változókból választják ki a modellt (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) a modellnév rögzítése helyett.

### Megjegyzések és ismert korlátozások

- **Hitelesítés smoke-tesztje.** Állítsd be az Azure OIDC titkokat (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) és rendeld hozzá a munkaterhelés-identitást **Foundry Agent Consumer** minden célügynökhöz, vagy projekt szinten több ügynök tesztelésekor. A munkafolyamat-identitásnak nincs szüksége a fejlesztő **Foundry User** szerepkörére. Lásd: [tesztek/README.md](./tests/README.md).
- **A 17. lecke csak helyben futtatható.** Nincs hozzá Foundry Responses-végpont, ezért a smoke-tesztelési művelet nem alkalmazható; ellenőrizd a jegyzetfüzet futtatásával a saját gépeden.

## [Released] — 2026-07-06

Ez a kiadás átállítja a kurzust a **Azure OpenAI Responses API-ra**, a termékneveket a következőre szabványosítja: **Microsoft Foundry** és a **Microsoft Agent Frameworkre (MAF)**, kivezeti a GitHub Modelst, frissíti az SDK-verziókat, és új tartalmat ad hozzá a helyi modellekről, valamint más keretrendszerek Foundryn történő üzemeltetéséről.

### Hozzáadva

- **Migrációs készség** — Telepítve az [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (a következőből: [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) alá `.agents/skills/`, beleértve a hivatkozásait és a szkenner parancsfájlját.
- **Foundry Local (modelleket futtat az eszközön)** — Új „Alternatív szolgáltató: Foundry Local” szakasz a következőben: [00-course-setup/README.md](./00-course-setup/README.md) azt ismerteti, hogyan telepítsd (`winget` / `brew`), `foundry model run`, a `foundry-local-sdk`és hogyan kösd össze `FoundryLocalManager` a Microsoft Agent Frameworkkel a következőn keresztül: `OpenAIChatClient`.
- **LangChain-ügynökök üzemeltetése / és LangGraph-ügynökök Microsoft Foundryn** — Új szakasz a következőben: [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) valamint egy futtatható minta [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) a következőt használva: `langchain-azure-ai[hosting]` és `ResponsesHostServer` (a `/responses` protokollt), a következő alapján: [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Új „Valós példa: Microsoft Project Opal” szakasz a következőben: [15-browser-use/README.md](./15-browser-use/README.md) az Opalt vállalati számítógép-használati ügynökként mutatja be, és összekapcsolja a kurzus fogalmaival: (human-in-the-loop, bizalom,/biztonság, tervezés, készségek).
- **Második Python-minta a 02. leckéhez** — Hozzáadva: [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (lásd a „Módosítva” részt — a korábbi Semantic Kernel-jegyzetfüzetből migrálva) és hivatkozás került rá a lecke README-fájljában.
- **Modellek és szolgáltatók** szakasz hozzáadva a következőhöz: [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Módosítva

- **Chat Completions → Responses API (Python).** A modellt közvetlenül hívó mintákat a Chat Completions használatáról átállítottuk a Responses API-ra (`client.responses.create(input=..., store=False)`, `resp.output_text`), a `OpenAI` ügyféllel, a stabil Azure OpenAI `/openai/v1/` végpontot (nem `api_version`). Az érintett minták:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — a teljes függvényhívási útmutató (az eszközséma Responses-formátumra lapítva, az eszközeredmények pedig `function_call_output`, `max_output_tokens`stb.).
- **GitHub Models → Azure OpenAI.** A GitHub Models elavult (kivezetése **2026 júliusában**) történik, és nem támogatja a Responses API-t. Minden GitHub Models-kódelérési útvonal Azure OpenAI-ra lett átállítva, / Microsoft Foundry használatával a Python- és .NET-mintákban:
  - Python: a 08. lecke munkafolyamat-jegyzetfüzetei (`01`–`03`), a 14. lecke (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` és a hozzá tartozó `.md` dokumentációk, valamint a 08. lecke dotNET munkafolyamat-jegyzetfüzetei/`.md` (`01`–`03`) most a következőt `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` használják `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** A korábbi `02-semantic-kernel.ipynb` át lett írva a Microsoft Agent Framework használatára Azure OpenAI-val (Responses API-val) és átnevezve erre: `02-python-agent-framework-azure-openai.ipynb`.
- **Szabványosítás a következőre: `FoundryChatClient` + `as_agent`.** A README-fájlokban és jegyzetfüzetekben szereplő, erre hivatkozó kódot `AzureAIProjectAgentProvider` a 01. leckében és a keretrendszer saját mintáiban használt kanonikus mintához igazítottuk: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` a következővel: `provider.as_agent(...)`A frissítés a 02–14. leckék README-fájljaiban és jegyzetfüzeteiben történt (például a 13. lecke memóriája, a 14. lecke összes jegyzetfüzete, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Terméknevek.** Az angol tartalomban mindenütt átnevezve:
  - „Azure AI Foundry” / „Azure AI Studio” → **Microsoft Foundry**
  - „Azure AI Agent Service” → **Microsoft Foundry Agent Service**
  - (Változatlan maradt: „Azure OpenAI”, „Azure AI Search”, „Azure AI Inference” és a környezeti változók nevei.)
- **Függőségek** ([requirements.txt](../../requirements.txt)):
  - Rögzített `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Rögzített `openai>=1.108.1` (minimális verzió a Responses API-hoz).
  - Eltávolítva `azure-ai-inference` (csak a migrált GitHub Models-minták használták).
- **Környezeti konfiguráció** ([.env.example](../../.env.example)): eltávolítva a GitHub Models változóit (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); hozzáadva `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`, valamint opcionálisan `AZURE_OPENAI_API_KEY`; a névhasználat Microsoft Foundryra frissítve.
- **Dokumentáció** — Frissítve: [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md), valamint [STUDY_GUIDE.md](./STUDY_GUIDE.md) a fentiekhez (beállítási környezeti változók, ellenőrző kódrészlet, szolgáltatói útmutatás, elnevezések).

### Eltávolítva

- A GitHub Models beállítási lépései és környezeti változói a beállítási dokumentációból (az Azure OpenAI miatt elavulttá váltak / Microsoft Foundry).

### Biztonság / Adatvédelem (a nyilvános megosztások megtisztítása)

- Töröltük a Jupyter-jegyzetfüzetek végrehajtási kimeneteit, amelyek kiszivárogtattak egy valós **Azure-előfizetés-azonosítót**, erőforráscsoport- / erőforrásneveket és Bing-kapcsolatazonosítót, valamint fejlesztői **helyi fájlútvonalakat és felhasználóneveket**, a következő helyekről:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Ellenőriztük, hogy a nyomon követett angol tartalomban nem maradt API-kulcs, token, előfizetés-azonosító vagy személyes útvonal (azok a `GITHUB_TOKEN` hivatkozások, amelyek megmaradtak, a munkafolyamatok GitHub Actions-tokenje és a 11. lecke beállításában szereplő GitHub MCP server PAT — mindkettő indokolt, és egyiknek sincs köze a GitHub Modelshöz).

### Megjegyzések és ismert korlátozások

- **Nem futtattuk/nem fordítottuk le.** Ezek oktatási minták, amelyeket az API-/elnevezések pontossága érdekében frissítettünk; nem futtattuk őket éles Azure-erőforrásokon, és a .NET-mintákat sem fordítottuk le ebben a környezetben. Ellenőrizd őket a saját Microsoft Foundry- / Azure OpenAI-telepítéseddel.
- **A modelltelepítésnek támogatnia kell a Responses API-t.** Használj például ilyen telepítést: `gpt-4.1-mini`, `gpt-4.1`, vagy egy `gpt-5.x` modellt. A régebbi modellek támogatják a Responses alapvető funkcióit, de nem minden szolgáltatását.
- **Az ügynökkeretrendszer verziója.** A minták a legújabb MAF-verzióra készültek (`>=1.10.0`)A kanonikus ügynöklétrehozási hívás `client.as_agent(...)`; az API-kat a keretrendszer közzétett dokumentációja és egy telepített build alapján ellenőriztük. Ha más verziót rögzítesz, ellenőrizd a metódusok elérhetőségét (`as_agent` a következővel szemben: `create_agent`).
- **A 08. lecke 04-es munkafolyamat-jegyzetfüzete** szándékosan megtartja a `AzureAIAgentClient` (következőt `agent-framework-azure-ai`) mert a Microsoft Foundry Agent Service által üzemeltetett eszközöket használja (Bing grounding, code interpreter); már most is Responses-alapú.
- **..NET-alapértelmezett telepítés.** A 08. lecke két dotNET-munkafolyamat-mintája korábban egy konkrét modellt rögzített; most alapértelmezésként ezt használják: `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Ha egy minta multimodális/képbemenettől függ, állítsd be a következőt: `AZURE_OPENAI_DEPLOYMENT` egy megfelelő modellre.
- **A Foundry Local** OpenAI-kompatibilis **Chat Completions** végpontot tesz elérhetővé, és helyi fejlesztésre szolgál; a teljes Responses API-funkciókészlethez az Azure OpenAI / Microsoft Foundry szolgáltatást használd.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->