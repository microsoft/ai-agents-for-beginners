# Seznam změn

V tomto souboru jsou zdokumentovány všechny významné změny kurzu **AI Agents for Beginners**.

## [Vydáno] — 2026-12-07

### Přidáno

- **Pokyny k přihlášení pomocí osobního účtu Azure** v [Nastavení kurzu](./00-course-setup/README.md), včetně výběru tenanta, volitelného připnutí tenanta, přístupu k projektu Foundry, ověření nastavení a řešení problémů s ověřováním.
- **Spustitelné příklady agenta promptů Foundry a testovacího prostředí Copilot** v lekci 02 spolu s pokyny pro srovnání agentů založených na promptech, hostovaných agentů a dalších typů agentů Microsoftu.
- **Volitelné vzdálené závislosti A2A** v [lekci 11](./11-agentic-protocols/README.md), oddělené od výchozí instalace kurzu, protože ukázkový poznámkový blok pro tento postup předvádí spolupráci v rámci jednoho procesu.
- **Opravený souběžný příklad cestování v lekci 08**, aby plánovač fungoval nezávisle, každá streamovaná odpověď byla označena ID svého vykonavatele a příručka odpovídala grafu větvení v poznámkovém bloku a vysvětlovala, kdy použít sekvenční závislost.

### Změněno

- **Aktualizovaný přehled kurzu a studijní pokyny** v hlavním souboru README a [Studijní příručce](./STUDY_GUIDE.md), které objasňují možnosti Foundry, přímého Azure OpenAI a místních poskytovatelů a odkazují na předpoklady jednotlivých lekcí.
- **Sjednocené ověřování pro poznámkové bloky Python Agent Framework využívající Foundry** pomocí přihlašovacích údajů Azure CLI s volitelným cílením na tenanta a užitečnými předběžnými kontrolami. Nejsou zahrnuta žádná aktivní nastavení ani přihlašovací údaje Azure.
- **Aktualizované výchozí verze závislostí SDK** a samostatná dokumentace volitelného adaptéru A2A a SDK v `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Server MCP v lekci 11 převeden na API MCP SDK 2.x `MCPServer`**, přímý klient aktualizován pro `streamable_http_client` a sada závislostí MCP 1.x pro ukázku Chainlit izolována. Ukázka protokolu předvádí průběh a vyžádání vstupních údajů bez zastaralého vzorkování iniciovaného serverem nebo oznámení protokolování.
- **Opravené pokyny k autorizaci pro testy smoke** používají pro identitu úlohy roli Foundry Agent Consumer namísto role Foundry User vývojáře.

### Ověření a omezení

- Aktuální kořenová sada závislostí a izolovaná sada pro Chainlit se úspěšně vyřešily pomocí `pip install --dry-run`; publikované indexy balíčků potvrdily, že připnuté verze Agent Framework, Azure a MCP jsou aktuální.
- Prošlo šest testů úložiště událostí MCP. Integrační běh přes rozhraní loopback v MCP SDK 2.3.0 vypsal nástroje, přijal vyžádání vstupních údajů, spustil všechny tři serverové nástroje a obdržel zpětná volání průběhu; souběžný graf cestování rovněž prošel s Agent Framework Core 1.26.0 při použití místních testovacích agentů.
- Dřívější živé ověření zahrnovalo deset základních poznámkových bloků Python Agent Framework a příklady agenta promptů a testovacího prostředí v lekci 02; úspěšně prošlo také pět cílených testů ověřování. Předchází aktuální aktualizaci závislostí a nedokládá, že všechny poznámkové bloky fungují s nynějšími připnutými verzemi.
- Volitelná dvojice balíčků A2A prošla kontrolami závislostí i místním vytvořením klienta. Vzdálená interoperabilita A2A nebyla testována.
- Přihlášení pomocí osobního účtu, spouštění hostovaného Foundry, běhy poznámkových bloků využívající Azure, postup připojení Bing v lekci 08 a nasazení hostovaného agenta nebyly živě testovány; postup lekce 08 byl ověřen pomocí místních testovacích agentů.
- Nebyla přidána žádná aktivní nastavení projektu ani přihlašovací údaje a překladové soubory nebyly změněny.

## [Vydáno] — 2026-12-02

### Přidáno

- **Přehled typů agentů Microsoftu** v [lekci 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): srovnávací tabulky deklarativních agentů Microsoft 365 Copilot a agentů s vlastním enginem, agentů promptů Microsoft Foundry, agentů promptů založených na hlasu a hostovaných agentů; pokyny k běhovému prostředí Microsoft Copilot harness (preview); průvodce výběrem a tři otázky pro ověření znalostí.
- **Křížové odkazy** z [lekce 01](./01-intro-to-ai-agents/README.md), [lekce 14](./14-microsoft-agent-framework/README.md) a [lekce 16](./16-deploying-scalable-agents/README.md), a také odkazy na návrh kontextu a paměť v lekcích 12 a 13.

### Změněno

- **Pokyny ke službě v lekci 02** nyní používají Microsoft Foundry Agent Service (dříve Azure AI Agent Service), odstraňují obecné tvrzení o veřejné verzi Preview, rozlišují zásobník V2 kurzu od starších příkladů SDK pro vlákna a běhy a odkazují na aktuální dokumentaci.
- **Pokyny k hostování v lekci 16** nyní rozlišují mezi vlastním řízením orchestrace v hostovaném agentovi a orchestrací spravovanou Foundry v agentovi promptů. Preview testovacího prostředí Microsoft Copilot se nedoporučuje pro produkční úlohy.
- **Opravy podle aktuálních zdrojů** zahrnují Work IQ Dev Tools jako doporučenou cestu pro profesionální vývoj v podporovaných scénářích deklarativních agentů Microsoft 365 a možnost Copilot Studia vytvářet agenta založeného na testovacím prostředí ze standardního agenta testovacího prostředí.

### Poznámky a známá omezení

- Deklarativní pracovní postupy Foundry (preview) byly vyřazeny **1. prosince 2026**; přehled odkazuje na orchestraci založenou na kódu v Microsoft Agent Framework a pokyny k migraci.
- Zdroje byly ověřeny **2. prosince 2026**. Ukázky kódu, poznámkové bloky, závislosti a CI zůstávají beze změny. Překlady a přeložené obrázky budou po sloučení zpracovány nástrojem Co-op Translator.

## [Vydáno] — 2026-07-14

Toto vydání převádí kurz ze dvou nově zastaralých modelů, migruje zbývající poznámkové bloky lekcí na stabilní API Microsoft Agent Framework a ověřuje poznámkové bloky Pythonu oproti aktivnímu nasazení Microsoft Foundry.

### Změněno

- **Přechod od zastaralých modelů (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Modely `gpt-4.1` i `gpt-4.1-mini` jsou nyní zastaralé (zveřejněné datum vyřazení je **14. října 2026**). Všechny zmínky v kurzu (dokumentace, `.env.example`, poznámkové bloky a ukázky Python/.NET) byly nahrazeny nezastaralým modelem `gpt-5-mini`. Příklad směrování modelů v lekci 16 zachovává kontrast malého a velkého modelu pomocí `gpt-5-nano` (malý) a `gpt-5-mini` (velký). Dodané soubory třetích stran ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), historický text GitHub Models a poznámky o možnostech dovednosti `azure-openai-to-responses` zůstaly záměrně beze změny.
- **Poznámkový blok pro předání v lekci 14 převeden na stabilní API.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) nyní používá `agent_framework.orchestrations.HandoffBuilder` s `.with_start_agent(...)`, streamováním založeným na `HandoffAgentUserRequest.create_response(...)` a `event.type` a také `FoundryChatClient` (nahrazuje odebrané symboly `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` z verzí před 1.0).
- **Poznámkový blok human-in-the-loop v lekci 14 převeden na stabilní API.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) se nyní pozastaví pomocí `ctx.request_info(...)` + `@response_handler` (nahrazuje odebrané `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), sestaví se pomocí `WorkflowBuilder(start_executor=..., output_executors=[...])`, zpracuje strukturovaný výstup prostřednictvím `default_options={"response_format": ...}` a používá naprogramovanou odpověď, aby se poznámkový blok spustil bez obsluhy (bez blokujícího `input()`).
- **Konfigurace prostředí** ([.env.example](../../.env.example)): názvy nasazení modelů byly změněny na `gpt-5-mini`; byly přidány `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (směrování v lekci 16) a dříve chybějící `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (použití prohlížeče v lekci 15).
- **Závislosti** ([requirements.txt](../../requirements.txt)): verze `agent-framework`, `agent-framework-foundry` a `agent-framework-openai` byly připnuty na `~=1.10.0`, aby vznikla vzájemně kompatibilní a ověřená sada (verze 1.11.0 obsahuje experimentální zásadní změny rozhraní, která tyto lekce používají).

### Poznámky a známá omezení

- **Ověřeno oproti aktivní službě Microsoft Foundry.** Poznámkové bloky Pythonu byly spuštěny bez grafického rozhraní pomocí `nbconvert` oproti projektu Microsoft Foundry s využitím `gpt-5-mini` (a `gpt-5-nano` pro směrování v lekci 16). Ve vlastním projektu nasaďte odpovídající nezastaralé modely; poznámkové bloky načítají název nasazení z `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Některé lekce stále vyžadují další prostředky.** Lekce 05 potřebuje Azure AI Search; pracovní postup s ukotvením v Bingu v lekci 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) potřebuje připojení k Bingu a hostované nástroje Microsoft Foundry Agent Service; lekce 13 (Cognee) a lekce 17 (Foundry Local) potřebují vlastní běhová prostředí.

## [Vydáno] — 2026-07-13

Toto vydání přidává dvě nové lekce, které završují část kurzu věnovanou nasazení — škálování agentů až na Microsoft Foundry a jejich zmenšení až na jedinou pracovní stanici — a také kanál testů smoke, aktualizovanou navigaci kurzem, nové dovednosti pro studenty a aktualizovanou značku.

### Přidáno

- **Lekce 16 — Nasazování škálovatelných agentů pomocí Microsoft Foundry.** Nová lekce [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) a spustitelný poznámkový blok [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) vytvářejí produkčního agenta zákaznické podpory (nástroje, RAG, paměť, směrování modelů, ukládání odpovědí do mezipaměti, schvalování člověkem, vyhodnocovací brána a trasování OpenTelemetry) a obsahují diagramy Mermaid pro vývoj, nasazení a běh, ověření znalostí, úkol a výzvu.
- **Lekce 17 — Vytváření místních agentů AI pomocí Foundry Local a Qwen.** Nová lekce [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) a poznámkový blok [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) vytvářejí plně lokálního technického asistenta (volání funkcí Qwen přes Foundry Local, nástroje pro práci se soubory v izolovaném prostředí, místní RAG s Chroma a volitelný místní MCP) a obsahují diagramy pouze pro místní provoz, místní RAG a volání nástrojů, ověření znalostí, úkol a výzvu.
- **Kanál testů smoke.** Nový pracovní postup [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) spolu s katalogy pro jednotlivé lekce v [tests/](./tests/README.md) pro nasaditelné agenty v lekcích 01, 04, 05 a 16 a s indexovým souborem README, který propojuje každý katalog s příslušnou lekcí a názvem hostovaného agenta. Lekce 16 přidává část „Ověření nasazeného agenta pomocí testů smoke“; lekce 01/04/05 přidávají volitelný odkaz na testy smoke.
- **Dovednosti pro studenty.** Nové Agent Skills v `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (obsahující pokyny z lekcí 16 a 17) a [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (jak ověřovat ukázky v poznámkových blocích oproti aktivnímu nastavení Microsoft Foundry / Azure OpenAI).
- **Nástroj pro ověřování poznámkových bloků.** Nový [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) spouští každý poznámkový blok Pythonu bez grafického rozhraní pomocí `nbconvert` a vypisuje matici PASS/FAIL (a také `results.json`). Automaticky rozpozná kořenový adresář repozitáře a Python, ve výchozím nastavení vyloučí poznámkové bloky mimo kurz (`.venv`, `site-packages`, `translations`, prostředky šablon dovedností) a poznámkové bloky `.NET` a podporuje `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet` a `-Python`.
- **Navigace kurzem.** Do lekcí 11–15 byly přidány odkazy na předchozí a následující lekci (dříve chyběly), takže celý kurz propojuje lekce 00 → 18 oběma směry.
- **Nové miniatury.** Miniatury lekcí 16 a 17 a aktualizovaný obrázek pro sociální sítě repozitáře [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (nyní propaguje dvě nové lekce a adresu URL `aka.ms/ai-agents-beginners`).
- **Závislosti** ([requirements.txt](../../requirements.txt)): pro lekci 17 byly přidány `foundry-local-sdk` a `chromadb`.

### Změněno

- **Tabulka lekcí v hlavním souboru [README.md](./README.md)**: lekce 16 a 17 nyní odkazují na svůj obsah (dříve „Již brzy“); obrázek repozitáře byl aktualizován na `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: lekce 16 a 17 byly přidány do průvodce jednotlivými lekcemi i studijních cest a byla přidána část „Ověřování nasazených agentů pomocí testů smoke“.
- **[AGENTS.md](./AGENTS.md)**: aktualizován počet a popis lekcí (00–18), přidána část o ověřování pomocí testů smoke a příklady pojmenování ukázek pro lekce 16 a 17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: odkaz „Předchozí lekce“ nyní vede na lekci 17 (dříve na lekci 15), čímž se uzavírá návaznost.
- **Sjednocení odkazů na nezastaralé modely.** Všechny odkazy na `gpt-4o` / `gpt-4o-mini` napříč kurzem (dokumentace, `.env.example`, poznámkové bloky a ukázky pro Python/.NET) byly nahrazeny odkazy na `gpt-4.1-mini` — `gpt-4o` (všechny verze) bude v roce 2026 vyřazen. Příklad směrování modelů v lekci 16 zachovává rozlišení mezi/velkým modelem pomocí `gpt-4.1-mini` (malý) a `gpt-4.1` (velký). Poznámkové bloky pro Python nyní vybírají model z proměnných prostředí (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) namísto pevně zadaného názvu modelu.

### Poznámky a známá omezení

- **Autorizace ověřovacího testu.** Nakonfigurujte tajné údaje Azure OIDC (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) a přiřaďte identitě úlohy roli **Foundry Agent Consumer** u každého cílového agenta nebo na úrovni projektu při testování více agentů. Identita workflow nepotřebuje vývojářskou roli **Foundry User** . Viz [tests/README.md](./tests/README.md).
- **Lekce 17 je pouze lokální.** Nemá koncový bod Foundry Responses, takže se na ni akce ověřovacího testu nevztahuje; ověřte ji spuštěním poznámkového bloku na své pracovní stanici.

## [Released] — 2026-07-06

Toto vydání migruje kurz na **Azure OpenAI Responses API**, sjednocuje názvy produktů na **Microsoft Foundry** a **Microsoft Agent Framework (MAF)**, vyřazuje GitHub Models, aktualizuje verze SDK a přidává nový obsah o lokálních modelech a hostování dalších frameworků ve Foundry.

### Přidáno

- **Migrační dovednost** — Nainstalována dovednost agenta [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (z [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) do `.agents/skills/`, včetně jejích referenčních materiálů a skenovacího skriptu.
- **Foundry Local (spouštění modelů na zařízení)** — Nová část „Alternativní poskytovatel: Foundry Local“ v [00-course-setup/README.md](./00-course-setup/README.md) popisuje instalaci (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`a propojení `FoundryLocalManager` s Microsoft Agent Framework pomocí `OpenAIChatClient`.
- **Hostování agentů LangChain / LangGraph v Microsoft Foundry** — Nová část v [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) a spustitelná ukázka [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) používající `langchain-azure-ai[hosting]` a `ResponsesHostServer` (protokol `/responses` pro komunikaci), na základě [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Nová část „Příklad z praxe: Microsoft Project Opal“ v [15-browser-use/README.md](./15-browser-use/README.md) představuje Opal jako podnikového agenta pro ovládání počítače a propojuje jej s koncepty kurzu (člověk v rozhodovacím procesu, důvěra/zabezpečení, plánování, dovednosti).
- **Druhá ukázka pro Python v lekci 02** — Přidán [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (viz „Změněno“ — migrováno z původního poznámkového bloku Semantic Kernel) a odkaz na něj v souboru README lekce.
- **Modely a poskytovatelé** — část přidána do [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Změněno

- **Chat Completions → Responses API (Python).** Ukázky, které volaly model přímo, byly migrovány z Chat Completions na Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`)pomocí `OpenAI` klienta a stabilního koncového bodu Azure OpenAI `/openai/v1/` pro připojení (bez `api_version`). Mezi dotčené ukázky patří:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — kompletní průvodce voláním funkcí (schéma nástroje převedeno na plochý formát Responses, výsledky nástrojů vraceny jako `function_call_output`, `max_output_tokens`atd.).
- **GitHub Models → Azure OpenAI.** GitHub Models je zastaralý (vyřazení v **červenci 2026**) a nepodporuje Responses API. Všechny části kódu používající GitHub Models byly převedeny na Azure OpenAI / Microsoft Foundry v ukázkách pro Python a .NET:
  - Python: poznámkové bloky workflow v lekci 08 (`01`–`03`), lekce 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + související `.md` dokumentace a poznámkové bloky workflow dotNET v lekci 08/`.md` (`01`–`03`) nyní používají `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` s `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Původní `02-semantic-kernel.ipynb` byl přepsán pro použití Microsoft Agent Framework s Azure OpenAI (Responses API) a přejmenován na `02-python-agent-framework-azure-openai.ipynb`.
- **Sjednocení na `FoundryChatClient` + `as_agent`.** Kód v souborech README a poznámkových blocích, který odkazoval na `AzureAIProjectAgentProvider` byl sjednocen podle kanonického vzoru používaného v lekci 01 a ve vlastních ukázkách frameworku: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` s `provider.as_agent(...)`. Aktualizováno v souborech README a poznámkových blocích lekcí 02–14 (např. paměť v lekci 13, všechny poznámkové bloky lekce 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Názvy produktů.** Přejmenováno v celém anglickém obsahu:
  - „Azure AI Foundry“ / „Azure AI Studio“ → **Microsoft Foundry**
  - „Azure AI Agent Service“ → **Microsoft Foundry Agent Service**
  - (Beze změny: „Azure OpenAI“, „Azure AI Search“, „Azure AI Inference“ a názvy proměnných prostředí.)
- **Závislosti** ([requirements.txt](../../requirements.txt)):
  - Pevně nastavena verze `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Pevně nastavena verze `openai>=1.108.1` (minimum pro Responses API).
  - Odebráno `azure-ai-inference` (používalo se pouze v migrovaných ukázkách GitHub Models).
- **Konfigurace prostředí** ([.env.example](../../.env.example)): odebrány proměnné GitHub Models (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); přidány `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`a volitelná proměnná `AZURE_OPENAI_API_KEY`; název aktualizován na Microsoft Foundry.
- **Dokumentace** — Aktualizovány [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)a [STUDY_GUIDE.md](./STUDY_GUIDE.md) v souvislosti s výše uvedenými změnami (proměnné prostředí pro nastavení, ověřovací úryvek kódu, pokyny k poskytovatelům, názvy).

### Odebráno

- Postup zprovoznění GitHub Models a proměnné prostředí z dokumentace k nastavení (nahrazeno Azure OpenAI / Microsoft Foundry).

### Zabezpečení / Ochrana soukromí (úpravy před veřejným sdílením)

- Vymazány výstupy spuštění poznámkových bloků Jupyter, které obsahovaly skutečné **ID předplatného Azure**, názvy skupin prostředků / prostředků a ID připojení Bing, a také vývojářské **lokální cesty k souborům a uživatelská jména**, v:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Ověřeno, že ve sledovaném anglickém obsahu nezůstaly žádné klíče API, tokeny, ID předplatného ani osobní cesty (zbývající odkazy na `GITHUB_TOKEN` jsou token GitHub Actions ve workflows a PAT serveru GitHub MCP v nastavení lekce 11 — oba jsou legitimní a nesouvisejí s GitHub Models).

### Poznámky a známá omezení

- **Nespuštěno/nezkompilováno.** Jde o výukové ukázky aktualizované kvůli správnosti API/názvů; nebyly spuštěny proti skutečným prostředkům Azure a ukázky pro .NET nebyly v tomto prostředí zkompilovány. Ověřte je proti vlastnímu nasazení Microsoft Foundry / Azure OpenAI.
- **Nasazení modelu musí podporovat Responses API.** Použijte nasazení, například `gpt-4.1-mini`, `gpt-4.1`nebo model `gpt-5.x` . Starší modely podporují základní funkce Responses, ale ne všechny možnosti.
- **Verze frameworku pro agenty.** Ukázky jsou určeny pro nejnovější MAF (`>=1.10.0`). Kanonické volání pro vytvoření agenta je `client.as_agent(...)`; API byla ověřena podle zveřejněné dokumentace frameworku a nainstalovaného sestavení. Pokud pevně nastavíte jinou verzi, ověřte dostupnost metod (`as_agent` oproti `create_agent`).
- **Poznámkový blok workflow 04 v lekci 08** záměrně zachovává `AzureAIAgentClient` (z `agent-framework-azure-ai`) protože používá hostované nástroje Microsoft Foundry Agent Service (uzemnění pomocí Bingu, interpret kódu); již je založen na Responses.
- **.NET – výchozí nasazení.** Dvě ukázky workflow dotNET v lekci 08 dříve obsahovaly pevně zadaný konkrétní model; nyní jako výchozí používají `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Pokud ukázka využívá multimodální/obrazový vstup, nastavte `AZURE_OPENAI_DEPLOYMENT` na vhodný model.
- **Foundry Local** poskytuje koncový bod kompatibilní s OpenAI pro **Chat Completions** a je určen pro lokální vývoj; pro úplnou sadu funkcí Responses API použijte Azure OpenAI / Microsoft Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->