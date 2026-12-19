# Protokol změn

Všechny významné změny v kurzu **AI Agents for Beginners** jsou zaznamenány v tomto souboru.

## [Released] — 2026-12-07

### Přidáno

- **Pokyny k přihlášení k Azure pomocí osobního účtu** v [Nastavení kurzu](./00-course-setup/README.md), včetně výběru tenanta, jeho volitelného připnutí, přístupu k projektu Foundry, ověření nastavení a řešení problémů s ověřováním.
- **Spustitelné příklady prompt agentů ve Foundry a harnessu Copilot** v lekci 02, spolu s pokyny k porovnání prompt agentů, hostovaných agentů a dalších typů agentů Microsoft.
- **Volitelné vzdálené závislosti A2A** v [lekci 11](./11-agentic-protocols/README.md), oddělené od výchozí instalace kurzu, protože ukázkový notebook pracovního postupu demonstruje spolupráci v rámci jednoho procesu.
- **Opraven souběžný příklad plánování cest v lekci 08** tak, aby plánovač fungoval samostatně, každá streamovaná odpověď byla označena ID svého vykonavatele a příručka odpovídala grafu rozvětvení v notebooku a vysvětlovala, kdy použít sekvenční závislost.

### Změněno

- **Aktualizován přehled kurzu a pokyny k učení** v hlavním souboru README a v [Studijní příručce](./STUDY_GUIDE.md), upřesněny cesty pro Foundry, přímé Azure OpenAI a místní poskytovatele a přidány odkazy na předpoklady jednotlivých lekcí.
- **Sjednoceno ověřování v noteboocích Python Agent Framework využívajících Foundry** na přihlašovací údaje Azure CLI s volitelným určením tenanta a užitečnými kontrolami před spuštěním. Nejsou zahrnuta žádná živá nastavení ani přihlašovací údaje Azure.
- **Aktualizována výchozí připnutí závislostí SDK** a volitelný adaptér A2A a SDK jsou samostatně popsány v `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Server MCP v lekci 11 převeden na MCP SDK 2.x `MCPServer` API**, a jeho přímý klient byl aktualizován pro `streamable_http_client`, zatímco sada závislostí MCP 1.x pro ukázku Chainlit byla izolována. Ukázka protokolu demonstruje průběh a vyžádání údajů bez zastaralého vzorkování iniciovaného serverem nebo oznámení protokolování.
- **Opraveny pokyny k autorizaci testu smoke** tak, aby pro identitu úlohy používaly Foundry Agent Consumer, nikoli roli Foundry User vývojáře.

### Ověření a omezení

- Aktuální sady závislostí kořenového projektu a izolované sady Chainlit se úspěšně vyřešily pomocí `pip install --dry-run`; indexy publikovaných balíčků potvrdily, že připnuté verze Agent Framework, Azure a MCP jsou aktuální.
- Šest testů úložiště událostí MCP prošlo. Integrační běh na loopbacku s MCP SDK 2.3.0 vypsal nástroje, přijal vyžádání údajů, spustil všechny tři serverové nástroje a obdržel zpětná volání průběhu; souběžný graf cest prošel také s Agent Framework Core 1.26.0 a místními testovacími agenty.
- Dřívější živé ověření zahrnovalo deset základních notebooků Python Agent Framework a příklady prompt agenta a harnessu z lekce 02; prošlo také pět cílených testů ověřování. Předchází aktuální aktualizaci závislostí a nepotvrzuje, že všechny notebooky projdou s nynějšími připnutými verzemi.
- Volitelná dvojice balíčků A2A prošla kontrolami závislostí a vytvořením místního klienta. Interoperabilita vzdáleného A2A nebyla testována.
- Přihlášení pomocí osobního účtu, spouštění hostovaného Foundry, běhy notebooků využívajících Azure, pracovní postup připojení Bing v lekci 08 a nasazení hostovaného agenta nebyly živě testovány; pracovní postup lekce 08 byl vyzkoušen s místními testovacími agenty.
- Nebyla přidána žádná živá nastavení projektu ani přihlašovací údaje a překladové soubory nebyly změněny.

## [Released] — 2026-12-02

### Přidáno

- **Přehled typů agentů Microsoft** v [lekci 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): srovnávací tabulky pro deklarativní agenty Microsoft 365 Copilot/s vlastním modulem a prompt agenty, hlasovými prompt agenty a hostovanými agenty Microsoft Foundry; harness Copilot Microsoft (preview) pokyny k běhovému prostředí; průvodce výběrem a tři otázky na ověření znalostí.
- **Propojení** z [lekce 01](./01-intro-to-ai-agents/README.md), [lekce 14](./14-microsoft-agent-framework/README.md)a [lekce 16](./16-deploying-scalable-agents/README.md), spolu s odkazy na kontextové inženýrství a paměť v lekcích 12 a 13.

### Změněno

- **Pokyny ke službě v lekci 02** nyní používají Microsoft Foundry Agent Service (dříve Azure AI Agent Service), ruší obecné tvrzení o veřejné verzi Preview, rozlišují sadu V2 tohoto kurzu od příkladů staršího SDK vláken/a běhů a odkazují na aktuální dokumentaci.
- **Pokyny k hostování v lekci 16** nyní rozlišují mezi vlastním řízením orchestrace v hostovaném agentovi a orchestrací spravovanou Foundry v prompt agentovi. Preview harnessu Microsoft Copilot se nedoporučuje pro produkční úlohy.
- **Opravy podle aktuálních zdrojů** zahrnují Work IQ Dev Tools jako doporučenou cestu pro profesionální vývoj pro podporované scénáře deklarativních agentů Microsoft 365 a možnost Copilot Studio vytvořit agenta využívajícího harness ze standardního agenta s harnessem.

### Poznámky a známá omezení

- Deklarativní pracovní postupy Foundry ve verzi (Preview) byly ukončeny dne **1. prosince 2026**; ; přehled odkazuje na orchestraci založenou na kódu v Microsoft Agent Framework a pokyny k migraci.
- Zdroje ověřeny dne **2. prosince 2026**. Ukázky kódu, notebooky, závislosti a CI zůstaly beze změny. Překlady a přeložené obrázky po sloučení zajišťuje Co-op Translator.

## [Released] — 2026-07-14

Toto vydání převádí kurz ze dvou nově zastaralých modelů, migruje zbývající notebooky lekcí na stabilní API Microsoft Agent Framework a ověřuje notebooky Python vůči živému nasazení Microsoft Foundry.

### Změněno

- **Přechod ze zastaralých modelů (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Modely `gpt-4.1` a `gpt-4.1-mini` jsou nyní zastaralé (datum jejich ukončení zveřejněné **14. října 2026**). Nahrazeny byly všechny odkazy v kurzu (dokumentace, `.env.example`notebooků Python/notebooků a ukázek .NET) novými, které nejsou zastaralé `gpt-5-mini`. Příklad směrování modelů v lekci 16 zachovává malé/a velké modely jako kontrast pomocí `gpt-5-nano` (malého) a `gpt-5-mini` (velkého). Soubory třetích stran převzaté do repozitáře ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), historický text GitHub Models a `azure-openai-to-responses` poznámky o možnostech dovednosti zůstaly záměrně beze změny.
- **Notebook předávání řízení v lekci 14 převeden na stabilní API.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) nyní používá `agent_framework.orchestrations.HandoffBuilder` s proudovým přenosem založeným na `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`a `FoundryChatClient` (který nahrazuje odstraněné symboly z verzí před 1.0 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` symbolů).
- **Notebook human-in-the-loop v lekci 14 převeden na stabilní API.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) nyní pozastavuje běh pomocí `ctx.request_info(...)` + `@response_handler` (který nahrazuje odstraněné `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), sestavuje se pomocí `WorkflowBuilder(start_executor=..., output_executors=[...])`, předává strukturovaný výstup přes `default_options={"response_format": ...}`a používá naprogramovanou odpověď, aby notebook běžel bez obsluhy (bez blokování `input()`).
- **Konfigurace prostředí** ([.env.example](../../.env.example)): názvy nasazení modelů změněny na `gpt-5-mini`; přidáno `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (směrování v lekci 16) a dříve chybějící `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (použití prohlížeče v lekci 15).
- **Závislosti** ([requirements.txt](../../requirements.txt)): připnuty verze `agent-framework`, `agent-framework-foundry`a `agent-framework-openai` na `~=1.10.0` pro vzájemně kompatibilní a ověřenou sadu (Verze 1.11.0 přináší experimentální změny, které narušují kompatibilitu rozhraní používaných v těchto lekcích).

### Poznámky a známá omezení

- **Ověřeno v živém prostředí Microsoft Foundry.** Notebooky Python byly spuštěny bezobslužně pomocí `nbconvert` v projektu Microsoft Foundry s použitím `gpt-5-mini` (a `gpt-5-nano` pro směrování v lekci 16). Ve vlastním projektu nasaďte odpovídající modely, které nejsou zastaralé; notebooky načítají název nasazení z `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Některé lekce stále vyžadují další prostředky.** Lekce 05 vyžaduje Azure AI Search; pracovní postup ukotvení ve vyhledávání Bing v lekci 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) vyžaduje připojení Bing a hostované nástroje Microsoft Foundry Agent Service; lekce 13 (Cognee) a lekce 17 (Foundry Local) vyžadují vlastní běhová prostředí.

## [Released] — 2026-07-13

Toto vydání přidává dvě nové lekce, které završují cestu nasazení — škálování agentů až na Microsoft Foundry a jejich zmenšení na jedinou pracovní stanici — a také kanál testů smoke, aktualizovanou navigaci kurzem, nové dovednosti pro studenty a upravené značkové prvky.

### Přidáno

- **Lekce 16 — Nasazování škálovatelných agentů pomocí Microsoft Foundry.** Nová lekce [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) a spustitelný notebook [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) pro vytvoření produkčního agenta zákaznické podpory (s nástroji, RAG, pamětí, směrováním modelů, ukládáním odpovědí do mezipaměti, lidským schvalováním, branou pro vyhodnocení a trasováním OpenTelemetry), s diagramy vývoje/nasazení/a běhového prostředí ve formátu Mermaid, ověřením znalostí, zadáním a výzvou.
- **Lekce 17 — Vytváření místních agentů AI pomocí Foundry Local a Qwen.** Nová lekce [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) a notebook [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) pro vytvoření plně lokálního technického asistenta (s voláním funkcí Qwen prostřednictvím Foundry Local, nástroji pro práci se soubory v izolovaném prostředí, místním RAG s Chroma a volitelným místním MCP), s diagramy pouze pro místní prostředí / místního RAG / a volání nástrojů, ověřením znalostí, zadáním a výzvou.
- **Kanál testů smoke.** Nový [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) pracovní postup [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) a katalogy pro jednotlivé lekce v [tests/](./tests/README.md) pro agenty určené k nasazení v lekcích 01, 04, 05 a 16, s úvodním souborem README, který přiřazuje každý katalog k jeho lekci a názvu hostovaného agenta. Do lekce 16 byla přidána část „Ověřování nasazeného agenta pomocí testů smoke“; lekcím 01 a/04/05 byl přidán odkaz na volitelné testy smoke.
- **Dovednosti pro studenty.** Nové dovednosti agenta v rámci `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (obsahují pokyny z lekcí 16 a 17)a [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (jak ověřovat ukázky z notebooků vůči živému prostředí Microsoft Foundry / nastavení Azure OpenAI).
- **Spouštěč ověřování notebooků.** Nový skript [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) spouští každý notebook Python bezobslužně pomocí `nbconvert` a vypisuje matici výsledků PASS/a FAIL (a navíc `results.json`). Automaticky rozpozná kořenový adresář repozitáře a Python, vylučuje notebooky mimo kurz (`.venv`, `site-packages`, `translations`, prostředky šablon dovedností) a `.NET` notebooky ve výchozím nastavení a podporuje `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`a také `-Python`.
- **Navigace kurzem.** Přidány odkazy na předchozí a/následující lekci pro lekce 11–15 (které dříve chyběly) aby byl celý kurz propojen oběma směry od 00 do 18.
- **Nové miniatury.** Miniatury lekcí 16 a 17 a aktualizovaný obrázek repozitáře pro sociální sítě [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (nyní propaguje dvě nové lekce a jejich `aka.ms/ai-agents-beginners` URL).
- **Závislosti** ([requirements.txt](../../requirements.txt)): přidáno `foundry-local-sdk` a `chromadb` pro lekci 17.

### Změněno

- **Hlavní soubor [README.md](./README.md)** tabulka lekcí: lekce 16 a 17 nyní odkazují na svůj obsah (dříve označený jako „Již brzy“); verze obrázku repozitáře zvýšena na `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: do průvodce po jednotlivých lekcích a studijních cest byly přidány lekce 16 a 17 a také část „Ověřování nasazených agentů pomocí testů smoke“.
- **[AGENTS.md](./AGENTS.md)**: byl aktualizován počet lekcí a jejich/popis (00–18), přidána část věnovaná ověřování pomocí testů smoke a příklady pojmenování ukázek pro lekce 16 a/17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "odkaz „Předchozí lekce“ nyní vede na lekci 17 (dříve vedl na lekci 15), čímž se řetězec uzavírá.
- **Standardizované odkazy na modely, jejichž používání nebylo ukončeno.** Nahradili jsme všechny `gpt-4o` / `gpt-4o-mini` odkazy napříč kurzem (dokumentaci, `.env.example`notebooky Python/.NET a ukázky) pomocí `gpt-4.1-mini` — `gpt-4o` (všech verzí) ukončuje provoz v roce 2026. Příklad směrování modelů v lekci 16 zachovává kontrast small/large s použitím `gpt-4.1-mini` (small) a `gpt-4.1` (large). Notebooky Python nyní vybírají model z proměnných prostředí (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) místo pevně zadaného názvu modelu.

### Poznámky a známá omezení

- **Ověření autorizace.** Nakonfigurujte tajné údaje Azure OIDC (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) a přiřaďte identitu úlohy **Foundry Agent Consumer** každému cílovému agentovi, případně na úrovni projektu při testování více agentů. Identita workflow nepotřebuje roli vývojáře **Foundry User** . Viz [README testů/README.md](./tests/README.md).
- **Lekce 17 je pouze lokální.** Nemá koncový bod Foundry Responses, takže akce ověřovacího testu se na ni nevztahuje; ověřte ji spuštěním notebooku na své pracovní stanici.

## [Released] — 2026-07-06

Tato verze převádí kurz na **Azure OpenAI Responses API**, sjednocuje názvy produktů podle označení **Microsoft Foundry** a **Microsoft Agent Framework (MAF)**, ukončuje používání GitHub Models, aktualizuje verze SDK a přidává nový obsah o lokálních modelech a hostování dalších frameworků ve Foundry.

### Přidáno

- **Migrační dovednost** — Nainstalována [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (z [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) do `.agents/skills/`, včetně referencí a skriptu skeneru.
- **Foundry Local (spouštění modelů přímo v zařízení)** — Nová část „Alternativní poskytovatel: Foundry Local“ v souboru [00-course-setup/README.md](./00-course-setup/README.md) popisuje instalaci (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`a propojení `FoundryLocalManager` s Microsoft Agent Framework prostřednictvím `OpenAIChatClient`.
- **Hostování agentů LangChain / a LangGraph v Microsoft Foundry** — Nová část v souboru [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) a navíc spustitelná ukázka [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) pomocí `langchain-azure-ai[hosting]` a `ResponsesHostServer` (protokolu `/responses` protokol), založená na [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Nová část „Příklad z praxe: Microsoft Project Opal“ v souboru [15-browser-use/README.md](./15-browser-use/README.md) představuje Opal jako podnikového agenta pro ovládání počítače a propojuje jej s koncepty kurzu (human-in-the-loop, důvěra/zabezpečení, plánování, Skills).
- **Druhá ukázka Pythonu pro lekci 02** — Přidán soubor [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (viz „Změněno“ — převedeno z dřívějšího notebooku Semantic Kernel) a odkaz na něj byl přidán do README lekce.
- **Modely a poskytovatelé** část přidaná do souboru [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Změněno

- **Chat Completions → Responses API (Python).** Ukázky, které volaly model přímo, byly převedeny z Chat Completions na Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), přičemž používají klienta `OpenAI` pro stabilní koncový bod Azure OpenAI `/openai/v1/` koncový bod (žádné `api_version`). Mezi ovlivněné ukázky patří:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — kompletní návod k volání funkcí (schéma nástroje převedené do formátu Responses, výsledky nástroje vracené jako `function_call_output`, `max_output_tokens`atd.).
- **GitHub Models → Azure OpenAI.** Používání GitHub Models je ukončeno (a služba bude vyřazena **v červenci 2026**) a nepodporuje Responses API. Všechny cesty kódu využívající GitHub Models byly převedeny na Azure OpenAI / Microsoft Foundry v ukázkách Pythonu i .NET:
  - Python: notebooky workflow lekce 08 (`01`–`03`), lekce 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + doprovodná `.md` dokumentace a notebooky workflow dotNET lekce 08/`.md` (`01`–`03`) nyní používají `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` s `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Původní ukázka `02-semantic-kernel.ipynb` byla přepsána tak, aby používala Microsoft Agent Framework s Azure OpenAI (Responses API) a přejmenována na `02-python-agent-framework-azure-openai.ipynb`.
- **Sjednocení podle `FoundryChatClient` + `as_agent`.** README a kód notebooků, které odkazovaly na `AzureAIProjectAgentProvider` byly sjednoceny podle kanonického vzoru používaného v lekci 01 a ve vlastních ukázkách frameworku: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` s `provider.as_agent(...)`. Aktualizováno v souborech README a noteboocích lekcí 02–14 (například paměť v lekci 13 a všechny notebooky lekce 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Názvy produktů.** Přejmenováno v celém anglickém obsahu:
  - „Azure AI Foundry“ / „Azure AI Studio“ → **Microsoft Foundry**
  - „Azure AI Agent Service“ → **Microsoft Foundry Agent Service**
  - (Beze změny: „Azure OpenAI“, „Azure AI Search“, „Azure AI Inference“ a názvy proměnných prostředí.)
- **Závislosti** ([requirements.txt](../../requirements.txt)):
  - Uzamčeny verze `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Uzamčeny verze `openai>=1.108.1` (na minimum potřebné pro Responses API).
  - Odebráno `azure-ai-inference` (používal se pouze v převedených ukázkách GitHub Models).
- **Konfigurace prostředí** ([.env.example](../../.env.example)): odebrány proměnné GitHub Models (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); přidány `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`a volitelné `AZURE_OPENAI_API_KEY`; názvy aktualizovány na Microsoft Foundry.
- **Dokumentace** — Aktualizovány [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)a [STUDY_GUIDE.md](./STUDY_GUIDE.md) v souvislosti s výše uvedenými (proměnnými prostředí pro nastavení, ukázkou ověření, pokyny pro poskytovatele a názvy).

### Odebráno

- kroky pro začlenění do GitHub Models a proměnné prostředí z dokumentace k nastavení (nahrazeno Azure OpenAI / Microsoft Foundry).

### Zabezpečení / Ochrana soukromí (odstranění citlivých údajů z veřejného sdílení)

- Z výstupů notebooků Jupyter byly odstraněny údaje odhalující skutečné **ID předplatného Azure**, ID skupiny prostředků / názvy prostředků a ID připojení Bing, jakož i vývojářské **místní cesty k souborům a uživatelská jména**, v těchto souborech:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Ověřeno, že ve sledovaném anglickém obsahu nezůstaly žádné klíče API, tokeny, ID předplatných ani osobní cesty (jediné zbývající `GITHUB_TOKEN` odkazy se týkají tokenu GitHub Actions ve workflow a PAT serveru GitHub MCP v nastavení lekce 11 — obojí je legitimní a nesouvisí s GitHub Models).

### Poznámky a známá omezení

- **Nespouštěno/ani kompilováno.** Jde o výukové ukázky aktualizované kvůli správnosti API/a názvů; nebyly spuštěny proti aktivním prostředkům Azure a ukázky .NET nebylo možné v tomto prostředí zkompilovat. Ověřte je ve vlastním nasazení Microsoft Foundry / Azure OpenAI.
- **Nasazení modelu musí podporovat Responses API.** Použijte například nasazení `gpt-4.1-mini`, `gpt-4.1`, případně `gpt-5.x` model. Starší modely podporují základní funkce Responses, ale ne všechny funkce.
- **Verze agent frameworku.** Ukázky jsou určeny pro nejnovější MAF (`>=1.10.0`). Kanonické volání pro vytvoření agenta je `client.as_agent(...)`; rozhraní API byla ověřena podle publikované dokumentace frameworku a nainstalovaného sestavení. Pokud připnete jinou verzi, ověřte dostupnost metod (`as_agent` oproti `create_agent`).
- **Notebook workflow 04 lekce 08** záměrně zachovává `AzureAIAgentClient` (původní `agent-framework-azure-ai`) protože používá hostované nástroje Microsoft Foundry Agent Service (uzemnění Bingem, interpret kódu); již používá Responses.
- **.Výchozí nasazení .NET.** Dvě ukázky workflow dotNET lekce 08 dříve měly natvrdo zadaný konkrétní model; nyní jako výchozí používají `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Pokud ukázka využívá multimodální/vstup s obrazem, nastavte `AZURE_OPENAI_DEPLOYMENT` na vhodný model.
- **Foundry Local** poskytuje koncový bod kompatibilní s OpenAI **Chat Completions** a je určena pro místní vývoj; pro plnou sadu funkcí Responses API použijte Azure OpenAI / Microsoft Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->