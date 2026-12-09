# Változásnapló

Az **AI Agents for Beginners** kurzus minden jelentős változását ez a fájl dokumentálja.

## [Kiadva] — 2026-12-07

### Hozzáadva

- **Útmutató a személyes fiókkal történő Azure-bejelentkezéshez** a [Kurzus beállítása](./00-course-setup/README.md) részben, amely kitér a bérlő kiválasztására, a bérlő opcionális rögzítésére, a Foundry-projekthez való hozzáférésre, a beállítás ellenőrzésére és a hitelesítési hibák elhárítására.
- **Futtatható Foundry promptügynök- és Copilot-harness-példák** a 02. leckében, valamint útmutató a promptügynökök, a hosztolt ügynökök és más Microsoft-ügynöktípusok összehasonlításához.
- **Opcionális távoli A2A-függőségek** a [11. leckében](./11-agentic-protocols/README.md), elkülönítve az alapértelmezett kurzustelepítéstől, mivel a munkafolyamat-jegyzetfüzet a folyamaton belüli együttműködést mutatja be.
- **A 08. lecke egyidejű utazási példájának javítása**: így az útvonaltervező önállóan működik, minden streamelt válasz meg van címkézve a végrehajtó azonosítójával, az útmutató pedig megfelel a jegyzetfüzet fan-out gráfjának, és elmagyarázza, mikor érdemes szekvenciális függőséget használni.

### Módosítva

- **A kurzus áttekintésének és tanulási útmutatójának frissítése** a fő README-ben és a [Tanulási útmutatóban](./STUDY_GUIDE.md), tisztázva a Foundry, a közvetlen Azure OpenAI- és a helyi szolgáltatói lehetőségeket, valamint hivatkozva a leckék előfeltételeire.
- **A Foundry-alapú Python Agent Framework-jegyzetfüzetek hitelesítésének szabványosítása** Azure CLI-hitelesítő adatok használatával, opcionális bérlőmegadással és hasznos előzetes ellenőrzésekkel. Nem tartalmaz élő Azure-beállításokat vagy hitelesítő adatokat.
- **Az alapértelmezett SDK-függőségek verzióinak frissítése**, valamint az opcionális A2A-adapter és SDK külön dokumentálása a `11-agentic-protocols/code_samples/requirements-a2a.txt` fájlban.
- **A 11. lecke MCP-kiszolgálójának átállítása az MCP SDK 2.x `MCPServer` API-jára**, a közvetlen kliens frissítése a `streamable_http_client` verzióra, valamint a Chainlit-demó MCP 1.x-függőségeinek elkülönítése. A protokollminta az elavult, kiszolgáló által kezdeményezett mintavételezési vagy naplózási értesítések nélkül mutatja be az előrehaladást és az adatbekérést.
- **A füsttesztelés engedélyezési útmutatójának javítása**: a munkaterhelés-identitáshoz a Foundry Agent Consumer szerepkört kell használni a fejlesztő Foundry User szerepköre helyett.

### Ellenőrzés és korlátozások

- A jelenlegi gyökérszintű és elkülönített Chainlit-függőségi készletek sikeresen feloldódtak a `pip install --dry-run` használatával; a közzétett csomagindexek megerősítették, hogy a rögzített Agent Framework-, Azure- és MCP-verziók naprakészek.
- Hat MCP-eseménytároló-teszt sikeresen lefutott. Az MCP SDK 2.3.0-val végzett loopback-integrációs futtatás listázta az eszközöket, elfogadta az adatbekérést, futtatta mindhárom kiszolgálóeszközt, és előrehaladási visszahívásokat kapott; az egyidejű utazási gráf is sikeresen lefutott az Agent Framework Core 1.26.0-val, helyi tesztügynökök használatával.
- A korábbi élő ellenőrzés tíz alapvető Python Agent Framework-jegyzetfüzetre, valamint a 02. lecke promptügynök- és harness-példáira terjedt ki; öt célzott hitelesítési teszt is sikeresen lefutott. Ez megelőzte a jelenlegi függőségek frissítését, ezért nem igazolja, hogy minden jegyzetfüzet lefut a jelenlegi verziókkal.
- Az opcionális A2A-csomagpár megfelelt a függőség-ellenőrzéseknek, és a helyi kliens is létrehozható volt. A távoli A2A-együttműködési képességet nem teszteltük.
- A személyes fiókkal történő bejelentkezést, a hosztolt Foundry-végrehajtást, az Azure-háttérrel végzett jegyzetfüzet-futtatásokat, a 08. lecke Bing-kapcsolati munkafolyamatát és a hosztolt ügynökök üzembe helyezését nem teszteltük élő környezetben; a 08. lecke munkafolyamatát helyi tesztügynökökkel próbáltuk ki.
- Nem adtunk hozzá élő projektbeállításokat vagy hitelesítő adatokat, és a fordítási fájlokat sem módosítottuk.

## [Kiadva] — 2026-12-02

### Hozzáadva

- **A Microsoft ügynöktípusainak áttekintése** a [02. leckében](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): összehasonlító táblázatok a Microsoft 365 Copilot deklaratív és egyéni motorral működő ügynökeiről, valamint a Microsoft Foundry prompt-, hangalapú prompt- és hosztolt ügynökeiről; útmutató a Microsoft Copilot harness (előzetes verzió) futtatókörnyezetéhez; választást segítő útmutató és három tudásellenőrző kérdés.
- **Kereszthivatkozások** az [01. leckéből](./01-intro-to-ai-agents/README.md), a [14. leckéből](./14-microsoft-agent-framework/README.md) és a [16. leckéből](./16-deploying-scalable-agents/README.md), valamint hivatkozások a kontextustervezésre és a memóriára a 12. és 13. leckében.

### Módosítva

- **A 02. lecke szolgáltatási útmutatója** most a Microsoft Foundry Agent Service-t használja (korábbi nevén Azure AI Agent Service), eltávolítja az általános, nyilvános előzetes verzióra vonatkozó kijelentést, megkülönbözteti a kurzus V2-veremét az örökölt thread/run SDK-példáktól, és hivatkozik az aktuális dokumentációra.
- **A 16. lecke hosztolási útmutatója** most megkülönbözteti a hosztolt ügynök saját ütemezését a promptügynök Foundry által kezelt ütemezésétől. A Microsoft Copilot harness előzetes verziója éles munkaterhelésekhez nem ajánlott.
- **Az aktuális forrásoknak megfelelő javítások** közé tartozik a Work IQ Dev Tools ajánlása támogatott Microsoft 365 deklaratívügynök-forgatókönyvek professzionális kódolási megoldásaként, valamint a Copilot Studio lehetősége, amellyel standard harness-ügynökből harness-alapú ügynök hozható létre.

### Megjegyzések és ismert korlátozások

- A Foundry deklaratív munkafolyamatai (előzetes verzió) **2026. december 1-jén** megszűntek; az áttekintés a Microsoft Agent Framework kódalapú ütemezésére és az átállási útmutatóra mutat.
- A forrásokat **2026. december 2-án** ellenőriztük. A kódminták, jegyzetfüzetek, függőségek és a CI változatlanok. A fordításokat és a lefordított képeket az összevonás után a Co-op Translator készíti el.

## [Kiadva] — 2026-07-14

Ez a kiadás eltávolítja a kurzusból a két újonnan elavulttá nyilvánított modellt, a fennmaradó leckék jegyzetfüzeteit átállítja a stabil Microsoft Agent Framework API-ra, és ellenőrzi a Python-jegyzetfüzeteket egy élő Microsoft Foundry-környezetben.

### Módosítva

- **Átállás az elavult modellekről (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** A `gpt-4.1` és a `gpt-4.1-mini` egyaránt elavulttá vált (a közzétett kivezetési dátum **2026. október 14.**). A kurzus minden hivatkozását (dokumentáció, `.env.example`, Python- és .NET-jegyzetfüzetek, valamint minták) lecseréltük a nem elavult `gpt-5-mini` értékre. A 16. lecke modellirányítási példája a `gpt-5-nano` (kicsi) és a `gpt-5-mini` (nagy) használatával megtartja a kis és nagy modell közötti különbségtételt. A külső felektől származó, a projektben tárolt fájlokat ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), a korábbi GitHub Models-szöveget és a `azure-openai-to-responses` készség képességekről szóló megjegyzéseit szándékosan változatlanul hagytuk.
- **A 14. lecke átadási jegyzetfüzetének átállítása a stabil API-ra.** A [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) most a `agent_framework.orchestrations.HandoffBuilder` használatával működik, a következőkkel: `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`-alapú streamelés és `FoundryChatClient` (a megszüntetett, 1.0 előtti `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` szimbólumok helyett).
- **A 14. lecke emberi közreműködést bemutató jegyzetfüzetének átállítása a stabil API-ra.** A [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) most a `ctx.request_info(...)` + `@response_handler` használatával szünetel (a megszüntetett `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse` helyett), a `WorkflowBuilder(start_executor=..., output_executors=[...])` használatával épül fel, a strukturált kimenetet a `default_options={"response_format": ...}` segítségével kezeli, és szkriptelt választ használ, hogy a jegyzetfüzet felügyelet nélkül is lefusson (blokkoló `input()` nélkül).
- **Környezeti konfiguráció** ([.env.example](../../.env.example)): a modelltelepítési neveket a `gpt-5-mini` értékre cseréltük; hozzáadtuk a `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` változókat (a 16. lecke modellirányításához) és a korábban hiányzó `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` változót (a 15. lecke böngészőhasználatához).
- **Függőségek** ([requirements.txt](../../requirements.txt)): a `agent-framework`, a `agent-framework-foundry` és a `agent-framework-openai` verzióját `~=1.10.0` értékre rögzítettük az egymással konzisztens, ellenőrzött készlet érdekében (az 1.11.0 kísérleti, visszafelé nem kompatibilis változtatásokat tartalmaz az órák által használt felületeken).

### Megjegyzések és ismert korlátozások

- **Élő Microsoft Foundry-környezetben ellenőrizve.** A Python-jegyzetfüzeteket felügyelet nélkül futtattuk a `nbconvert` használatával egy Microsoft Foundry-projekten, a `gpt-5-mini` modellel (és a `gpt-5-nano` modellel a 16. lecke modellirányításához). Telepítsen hasonló, nem elavult modelleket a saját projektjébe; a jegyzetfüzetek a telepítés nevét a `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT` változóból olvassák be.
- **Egyes leckékhez továbbra is további erőforrások szükségesek.** Az 05. leckéhez Azure AI Search szükséges; a 08. lecke Bing-alapú megalapozási munkafolyamatához (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) Bing-kapcsolat és a Microsoft Foundry Agent Service által hosztolt eszközök kellenek; a 13. leckének (Cognee) és a 17. leckének (Foundry Local) saját futtatókörnyezetre van szüksége.

## [Kiadva] — 2026-07-13

Ez a kiadás két új leckével egészíti ki az üzembe helyezésről szóló részt: bemutatja az ügynökök felskálázását Microsoft Foundryra és leskálázását egyetlen munkaállomásra, továbbá füsttesztelési folyamatot, frissített kurzusnavigációt, új tanulói készségeket és megújult arculatot ad hozzá.

### Hozzáadva

- **16. lecke — Skálázható ügynökök üzembe helyezése Microsoft Foundryval.** Új lecke: [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md), valamint futtatható jegyzetfüzet: [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb), amely egy éles környezetbe szánt ügyféltámogató ügynököt épít fel (eszközökkel, RAG-gel, memóriával, modellirányítással, válaszgyorsítótárazással, emberi jóváhagyással, kiértékelési kapuval és OpenTelemetry-nyomkövetéssel), fejlesztési/üzembe helyezési/futtatókörnyezeti Mermaid-diagramokkal, tudásellenőrzéssel, feladattal és kihívással.
- **17. lecke — Helyi MI-ügynökök létrehozása Foundry Local és Qwen használatával.** Új lecke: [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md), valamint jegyzetfüzet: [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb), amely egy teljesen eszközön futó mérnöki asszisztenst épít fel (Qwen-függvényhívás a Foundry Local használatával, izolált fájleszközök, helyi RAG Chroma használatával, opcionális helyi MCP), kizárólag helyi futtatást, helyi RAG-et és eszközhívást bemutató diagramokkal, tudásellenőrzéssel, feladattal és kihívással.
- **Füsttesztelési folyamat.** Új [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) munkafolyamat: [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml), valamint leckénkénti katalógusok a [tests/](./tests/README.md) könyvtárban az 01., 04., 05. és 16. leckék üzembe helyezhető ügynökeihez; egy index-README minden katalógust összekapcsol a leckéjével és a hosztolt ügynök nevével. A 16. lecke egy „Üzembe helyezett ügynök ellenőrzése füsttesztekkel” című szakasszal bővül; az 01., 04. és 05. lecke opcionális hivatkozást kap a füsttesztekre.
- **Tanulói készségek.** Új Agent Skills a `.agents/skills/` alatt: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (a 16. és 17. lecke útmutatójának becsomagolása), valamint [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (a jegyzetfüzetminták ellenőrzése élő Microsoft Foundry- vagy Azure OpenAI-beállítással).
- **Jegyzetfüzet-ellenőrző futtatóprogram.** Új [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) szkript, amely felügyelet nélkül futtat minden Python-jegyzetfüzetet a `nbconvert` használatával, majd PASS/FAIL mátrixot ír ki (a `results.json` értékével együtt). Automatikusan felismeri a repó gyökérkönyvtárát és a Pythont, alapértelmezés szerint kizárja a kurzuson kívüli jegyzetfüzeteket (`.venv`, `site-packages`, `translations`, készségsablon-eszközök), valamint a `.NET` jegyzetfüzeteket, és támogatja a következőket: `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet` és `-Python`.
- **Kurzusnavigáció.** Előző/Következő lecke hivatkozások kerültek a 11–15. leckékbe (ahonnan korábban hiányoztak), így a teljes kurzus mindkét irányban összekapcsolja a 00–18. leckéket.
- **Új bélyegképek.** Bélyegképek a 16. és 17. leckéhez, valamint a repó frissített közösségi képe: [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (most már az új leckéket és a `aka.ms/ai-agents-beginners` URL-t is hirdeti).
- **Függőségek** ([requirements.txt](../../requirements.txt)): a `foundry-local-sdk` és a `chromadb` hozzáadása a 17. leckéhez.

### Módosítva

- **A fő [README.md](./README.md) leckéket tartalmazó táblázata:** a 16. és 17. lecke most már a saját tartalmára hivatkozik (korábban „Hamarosan” szerepelt); a repóképet a `repo-thumbnailv3.png` értékre frissítettük.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md):** a 16. és 17. lecke bekerült a leckénkénti útmutatóba és a tanulási útvonalakba, valamint egy „Üzembe helyezett ügynökök ellenőrzése füsttesztekkel” című szakasszal bővült.
- **[AGENTS.md](./AGENTS.md):** frissítettük a leckék számát és leírását (00–18), füsttesztelési ellenőrzési szakaszt adtunk hozzá, valamint példákat a 16. és 17. lecke mintáinak elnevezésére.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md):** az „Előző lecke” most a 17. leckére mutat (korábban a 15.-re), lezárva a láncot.
- **Nem elavult modellekre mutató modellhivatkozások egységesítése.** Az összes `gpt-4o` / `gpt-4o-mini` hivatkozást lecseréltük a kurzusban (dokumentációban, `.env.example`, Python-/.NET-jegyzetfüzetekben és -mintákban) erre: `gpt-4.1-mini` — `gpt-4o` (minden verzió) 2026-ban kivezetésre kerül. A 16. lecke modellútválasztási példája egy kis/és nagy összehasonlítást alkalmaz `gpt-4.1-mini` (kis) és `gpt-4.1` (nagy). A Python-jegyzetfüzetek most környezeti változókból választják ki a modellt (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) a modell nevének rögzített beégetése helyett.

### Megjegyzések és ismert korlátozások

- **Az engedélyezés füsttesztelése.** Állítsd be az Azure OIDC titkait (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) és rendeld hozzá a munkaterhelési identitást a **Foundry Agent Consumer** szerepkört minden célügynökhöz, vagy projekt szinten, ha több ügynököt tesztelsz. A munkafolyamat-identitásnak nincs szüksége a fejlesztő **Foundry User** szerepkörére. Lásd a [tesztek/README.md](./tests/README.md).
- **A 17. lecke csak helyben futtatható.** Nincs hozzá Foundry Responses-végpont, ezért a füsttesztelési művelet nem alkalmazható; ellenőrizd a jegyzetfüzet futtatásával a saját gépeden.

## [Released] — 2026-07-06

Ez a kiadás átállítja a kurzust az **Azure OpenAI Responses API**, szabványosítja a termékneveket a **Microsoft Foundry** és a **Microsoft Agent Framework (MAF)**, elnevezésére, kivezeti a GitHub Modelst, frissíti az SDK-verziókat, valamint új tartalmat ad a helyi modellekről és más keretrendszerek Foundryon történő üzemeltetéséről.

### Hozzáadva

- **Migrációs készség** — Telepítve az [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (a következőből: [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) alá `.agents/skills/`, a hivatkozásaival és a keresőszkriptjével együtt.
- **Foundry Local (modellek futtatása az eszközön)** — Új „Alternatív szolgáltató: Foundry Local” szakasz a következőben: [00-course-setup/README.md](./00-course-setup/README.md) a telepítésről (`winget` / `brew`), `foundry model run`, a `foundry-local-sdk`és az `FoundryLocalManager` Microsoft Agent Frameworkbe való bekötéséről a következőn keresztül: `OpenAIChatClient`.
- **LangChain ügynökök üzemeltetése / LangGraph-ügynökök Microsoft Foundryon történő üzemeltetése** — Új szakasz a következőben: [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) valamint egy futtatható példa [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) amely a következőt használja: `langchain-azure-ai[hosting]` és `ResponsesHostServer` (a `/responses` protokollt), a következő alapján: [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Új „Valós példa: Microsoft Project Opal” szakasz a következőben: [15-browser-use/README.md](./15-browser-use/README.md) az Opalt vállalati számítógép-használati ügynökként bemutatva, és összekapcsolva a kurzus fogalmaival (emberi felügyelet, bizalom/biztonság, tervezés, Skills).
- **Második 02. lecke Python-mintája** — Hozzáadva: [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (lásd a „Módosítva” részt — az előző Semantic Kernel-jegyzetfüzetből migrálva) és a leckéhez tartozó README-ben hivatkozva rá.
- **Modellek és szolgáltatók** szakasz hozzáadva a következőhöz: [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Módosítva

- **Chat Completions → Responses API (Python).** A modellt közvetlenül meghívó mintákat a Chat Completions használatáról átállítottuk a Responses API használatára (`client.responses.create(input=..., store=False)`, `resp.output_text`), a `OpenAI` kliens használatával a stabil Azure OpenAI `/openai/v1/` végponton (nincs `api_version`). Az érintett minták többek között:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — a teljes függvényhívási útmutató (az eszköz sémája a Responses formátumra alakítva, az eszköz eredményei pedig `function_call_output`, `max_output_tokens`formátumban visszaadva stb.).
- **GitHub Models → Azure OpenAI.** A GitHub Models elavult (kivezetésére 2026 júliusában kerül sor **2026. július**) és nem támogatja a Responses API-t. A GitHub Modelst használó összes kódútvonalat Azure OpenAI-ra alakítottuk át / a Python- és .NET-mintákban, a Microsoft Foundry használatával:
  - Python: a 08. lecke munkafolyamat-jegyzetfüzetei (`01`–`03`), a 14. lecke (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + a hozzá tartozó `.md` dokumentáció és a 08. lecke dotNET-munkafolyamat-jegyzetfüzetei/`.md` (`01`–`03`) most a következőt használják: `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` a következővel: `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** A korábbi `02-semantic-kernel.ipynb` át lett írva, hogy az Azure OpenAI-val a Microsoft Agent Frameworköt használja (Responses API) és át lett nevezve erre: `02-python-agent-framework-azure-openai.ipynb`.
- **Egységesítés a következőre: `FoundryChatClient` + `as_agent`.** A README-kben és a jegyzetfüzetekben szereplő kód, amely a következőre hivatkozott: `AzureAIProjectAgentProvider` egységesítve lett a 01. lecke és a keretrendszer saját mintái által használt, kanonikus megoldással: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` a következővel: `provider.as_agent(...)`. Frissítve a 02–14. leckék README-fájljaiban és jegyzetfüzeteiben (például a 13. lecke memóriakezelésében és a 14. lecke összes jegyzetfüzetében, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Terméknevek.** Az angol tartalomban mindenütt átnevezve:
  - „Azure AI Foundry” / „Azure AI Studio” → **Microsoft Foundry**
  - „Azure AI Agent Service” → **Microsoft Foundry Agent Service**
  - (Változatlan: „Azure OpenAI”, „Azure AI Search”, „Azure AI Inference” és a környezeti változók nevei.)
- **Függőségek** ([requirements.txt](../../requirements.txt)):
  - Rögzített verziójú `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Rögzített verziójú `openai>=1.108.1` (minimális verzió a Responses API-hoz).
  - Eltávolítva `azure-ai-inference` (csak a migrált GitHub Models-minták használták).
- **Környezeti konfiguráció** ([.env.example](../../.env.example)): eltávolítva a GitHub Models-változókat (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); hozzáadva `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`, valamint az opcionális `AZURE_OPENAI_API_KEY`; a nevek frissítve Microsoft Foundryra.
- **Dokumentáció** — Frissítve: [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)és [STUDY_GUIDE.md](./STUDY_GUIDE.md) a fentiekhez (beállítási környezeti változók, ellenőrző kódrészlet, szolgáltatói útmutató, elnevezések).

### Eltávolítva

- a GitHub Models bevezető lépéseit és környezeti változóit a beállítási dokumentációból (az Azure OpenAI és a Microsoft Foundry váltotta fel / Microsoft Foundry).

### Biztonság / Adatvédelem (nyilvános megosztások megtisztítása)

- Töröltük a Jupyter-jegyzetfüzetek kimeneteit, amelyekből egy valódi **Azure-előfizetés-azonosító**, erőforráscsoport- / erőforrásnevek és Bing-kapcsolatazonosító, továbbá a fejlesztő **helyi fájlútvonalai és felhasználónevei**, a következőből:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Ellenőriztük, hogy a követett angol tartalomban nem maradt API-kulcs, token, előfizetés-azonosító vagy személyes útvonal (a `GITHUB_TOKEN` megmaradt hivatkozások a munkafolyamatok GitHub Actions-tokenje és a 11. lecke beállításában szereplő GitHub MCP-kiszolgáló PAT-je — mindkettő jogos, és egyik sem kapcsolódik a GitHub Modelshoz).

### Megjegyzések és ismert korlátozások

- **Nem futtattuk/lefordítva.** Ezek oktatási célú minták, amelyeket az API/elnevezéseinek helyessége miatt frissítettünk; nem futtattuk őket éles Azure-erőforrásokon, és ebben a környezetben a .NET-mintákat sem fordítottuk le. Ellenőrizd őket a saját Microsoft Foundry- / Azure OpenAI-telepítéseddel.
- **A modelltelepítésnek támogatnia kell a Responses API-t.** Használj például egy ilyen telepítést: `gpt-4.1-mini`, `gpt-4.1`, vagy egy `gpt-5.x` modellt. A régebbi modellek támogatják a Responses alapvető funkcióit, de nem minden képességét.
- **Az ügynökkeretrendszer verziója.** A minták a MAF legújabb verzióját célozzák (`>=1.10.0`). Az ügynöklétrehozás kanonikus hívása a következő: `client.as_agent(...)`; az API-kat a keretrendszer közzétett dokumentációja és egy telepített build alapján ellenőriztük. Ha másik verziót rögzítesz, ellenőrizd, hogy a metódus elérhető-e (`as_agent` a ... verzióval szemben `create_agent`).
- **A 08. lecke 04. munkafolyamat-jegyzetfüzete** szándékosan megtartja a `AzureAIAgentClient` (következőt: `agent-framework-azure-ai`) mert a Microsoft Foundry Agent Service által üzemeltetett eszközöket használja (Bing grounding, code interpreter); már a Responses API-t használja.
- **..NET alapértelmezett telepítése.** A 08. lecke két dotNET-munkafolyamat-mintája korábban egy konkrét modellt adott meg rögzítetten; most az alapértelmezett érték `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Ha egy minta multimodális/képi bemenetet használ, állítsd be a `AZURE_OPENAI_DEPLOYMENT` változót egy megfelelő modellre.
- **A Foundry Local** OpenAI-kompatibilis **Chat Completions** végpontot biztosít, és helyi fejlesztéshez készült; az Azure OpenAI-t vagy a / Microsoft Foundryt használd a Responses API teljes funkciókészletéhez.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->