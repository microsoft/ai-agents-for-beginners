# Záznam zmien

Všetky významné zmeny v kurze **AI Agents for Beginners** sú zdokumentované v tomto súbore.

## [Vydané] — 2026-12-07

### Pridané

- **Pokyny na prihlásenie do Azure pomocou osobného konta** v [Nastavení kurzu](./00-course-setup/README.md) vrátane výberu tenanta, voliteľného pripnutia tenanta, prístupu k projektu Foundry, overenia nastavenia a riešenia problémov s autentifikáciou.
- **Spustiteľné príklady prompt agenta Foundry a harnessu Copilot** v Lekcii 02 spolu s pokynmi na porovnanie typov agentov prompt, hosted a ďalších agentov Microsoftu.
- **Voliteľné vzdialené závislosti A2A** v [Lekcii 11](./11-agentic-protocols/README.md), oddelené od predvolenej inštalácie kurzu, pretože zápisník pracovného postupu demonštruje spoluprácu v rámci jedného procesu.
- **Opravený príklad paralelného plánovania cestovania v Lekcii 08**, aby plánovač fungoval samostatne, každá streamovaná odpoveď bola označená ID vykonávateľa a príručka zodpovedala grafu fan-out v zápisníku a vysvetľovala, kedy použiť sekvenčnú závislosť.

### Zmenené

- **Obnovený prehľad kurzu a pokyny na učenie** v hlavnom README a [Študijnej príručke](./STUDY_GUIDE.md), ktoré objasňujú možnosti Foundry, priameho Azure OpenAI a lokálneho poskytovateľa a odkazujú na predpoklady jednotlivých lekcií.
- **Zjednotené overovanie v zápisníkoch Python Agent Framework využívajúcich Foundry** pomocou poverení Azure CLI s voliteľným určením tenanta a užitočnými predbežnými kontrolami. Nie sú zahrnuté žiadne aktívne nastavenia Azure ani poverenia.
- **Aktualizované predvolené verzie závislostí SDK** a samostatne zdokumentovaný voliteľný adaptér A2A a SDK v `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Server MCP v Lekcii 11 bol migrovaný na API MCP SDK 2.x `MCPServer`**, jeho priamy klient bol aktualizovaný pre `streamable_http_client` a sada závislostí MCP 1.x pre ukážku Chainlit bola izolovaná. Ukážka protokolu demonštruje priebeh a vyžiadanie vstupu bez zastaraného odberu vzoriek iniciovaného serverom a upozornení na zaznamenávanie.
- **Opravené pokyny na autorizáciu v testoch smoke-test** tak, aby sa pre identitu pracovnej záťaže používala rola Foundry Agent Consumer namiesto roly Foundry User vývojára.

### Overenie a obmedzenia

- Aktuálne koreňové a izolované sady závislostí Chainlit sa úspešne vyriešili pomocou `pip install --dry-run`; zverejnené indexy balíkov potvrdili, že pripnuté verzie Agent Framework, Azure a MCP sú aktuálne.
- Prešlo šesť testov úložiska udalostí MCP. Integračný test cez loopback s MCP SDK 2.3.0 vypísal nástroje, prijal vyžiadanie vstupu, spustil všetky tri nástroje servera a prijal spätné volania priebehu; paralelný graf cestovania tiež prešiel s Agent Framework Core 1.26.0 pomocou lokálnych testovacích agentov.
- Predchádzajúce živé overenie pokrývalo desať základných zápisníkov Python Agent Framework a príklady prompt agenta a harnessu z Lekcie 02; päť cielených testov autentifikácie prešlo. Overenie predchádza aktuálnej aktualizácii závislostí a nepotvrdzuje, že každý zápisník funguje s aktuálnymi pripnutými verziami.
- Voliteľná dvojica balíkov A2A prešla kontrolami závislostí a lokálnym vytvorením klienta. Vzájomná funkčnosť vzdialených A2A nebola testovaná.
- Prihlásenie pomocou osobného konta, vykonávanie v hosted Foundry, spúšťanie zápisníkov s podporou Azure, pracovný postup pripojenia Bing v Lekcii 08 a nasadenie hosted agenta neboli testované naživo; pracovný postup z Lekcie 08 bol vyskúšaný s lokálnymi testovacími agentmi.
- Neboli pridané žiadne aktívne nastavenia projektov ani poverenia a prekladové súbory neboli zmenené.

## [Vydané] — 2026-12-02

### Pridané

- **Prehľad typov agentov Microsoftu** v [Lekcii 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): porovnávacie tabuľky pre deklaratívnych agentov a agentov s vlastným nástrojovým jadrom Microsoft 365 Copilot a prompt agentov, prompt agentov ovládaných hlasom a hosted agentov Microsoft Foundry; pokyny k runtime Microsoft Copilot harness (preview); sprievodca výberom a tri otázky na overenie znalostí.
- **Krížové odkazy** z [Lekcie 01](./01-intro-to-ai-agents/README.md), [Lekcie 14](./14-microsoft-agent-framework/README.md) a [Lekcie 16](./16-deploying-scalable-agents/README.md), ako aj odkazy na inžinierstvo kontextu a pamäť v Lekciách 12 a 13.

### Zmenené

- **Pokyny k službe v Lekcii 02** teraz používajú Microsoft Foundry Agent Service (predtým Azure AI Agent Service), odstraňujú všeobecné tvrdenie o verejnej ukážke, rozlišujú zásobník V2 kurzu od starších príkladov SDK s vláknami/spusteniami a odkazujú na aktuálnu dokumentáciu.
- **Pokyny k hostovaniu v Lekcii 16** teraz rozlišujú medzi vlastnou orchestráciou v hosted agente a orchestráciou spravovanou službou Foundry v prompt agente. Ukážkový Microsoft Copilot harness sa neodporúča pre produkčné pracovné zaťaženia.
- **Opravy podľa aktuálnych zdrojov** zahŕňajú Work IQ Dev Tools ako odporúčanú cestu s profesionálnym kódom pre podporované scenáre deklaratívnych agentov Microsoft 365 a možnosť Copilot Studio vytvoriť agenta s harnessom zo štandardného agenta s harnessom.

### Poznámky a známe obmedzenia

- Deklaratívne pracovné postupy Foundry (preview) boli vyradené **1. decembra 2026**; prehľad odkazuje na orchestráciu založenú na kóde Microsoft Agent Framework a pokyny na migráciu.
- Zdroje skontrolované **2. decembra 2026**. Ukážky kódu, zápisníky, závislosti a CI sa nezmenili. Preklady a preložené obrázky po zlúčení zabezpečí Co-op Translator.

## [Vydané] — 2026-07-14

Táto verzia presúva kurz z dvoch novozastaraných modelov, migruje zostávajúce zápisníky lekcií na stabilné API Microsoft Agent Framework a overuje zápisníky Python voči živému nasadeniu Microsoft Foundry.

### Zmenené

- **Prechod zo zastaraných modelov (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Modely `gpt-4.1` aj `gpt-4.1-mini` sú teraz zastarané (zverejnený dátum vyradenia **14. októbra 2026**). Všetky výskyty v kurze (dokumentácia, `.env.example`, zápisníky a ukážky Python/.NET) boli nahradené nezastaraným modelom `gpt-5-mini`. Príklad smerovania modelov v Lekcii 16 zachováva kontrast medzi malým a veľkým modelom pomocou `gpt-5-nano` (malý) a `gpt-5-mini` (veľký). Súbory tretích strán prevzaté do repozitára ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), historický text GitHub Models a poznámky o schopnostiach nástroja `azure-openai-to-responses` boli zámerne ponechané bez zmien.
- **Zápisník o odovzdávaní riadenia v Lekcii 14 bol migrovaný na stabilné API.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) teraz používa `agent_framework.orchestrations.HandoffBuilder` s `.with_start_agent(...)`, streamovanie založené na `HandoffAgentUserRequest.create_response(...)` a `event.type` a `FoundryChatClient` (nahrádza odstránené symboly `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` spred verzie 1.0).
- **Zápisník human-in-the-loop v Lekcii 14 bol migrovaný na stabilné API.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) teraz pozastavuje vykonávanie pomocou `ctx.request_info(...)` + `@response_handler` (nahrádza odstránené `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), zostavuje pomocou `WorkflowBuilder(start_executor=..., output_executors=[...])`, zabezpečuje štruktúrovaný výstup cez `default_options={"response_format": ...}` a používa naprogramovanú odpoveď, aby sa zápisník spustil bez obsluhy (bez blokujúceho `input()`).
- **Konfigurácia prostredia** ([.env.example](../../.env.example)): názvy nasadenia modelov boli zmenené na `gpt-5-mini`; pridané `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (smerovanie v Lekcii 16) a predtým chýbajúce `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (browser-use v Lekcii 15).
- **Závislosti** ([requirements.txt](../../requirements.txt)): verzie `agent-framework`, `agent-framework-foundry` a `agent-framework-openai` boli pripnuté na `~=1.10.0`, čím vznikla konzistentná a overená sada (verzia 1.11.0 prináša experimentálne zmeny narúšajúce kompatibilitu v rozhraniach používaných týmito lekciami).

### Poznámky a známe obmedzenia

- **Overené voči živému Microsoft Foundry.** Zápisníky Python sa spustili bez grafického rozhrania pomocou `nbconvert` voči projektu Microsoft Foundry s použitím `gpt-5-mini` (a `gpt-5-nano` na smerovanie v Lekcii 16). Vo vlastnom projekte nasaďte ekvivalentné nezastarané modely; zápisníky načítavajú názov nasadenia z `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Niektoré lekcie stále vyžadujú dodatočné zdroje.** Lekcia 05 potrebuje Azure AI Search; pracovný postup Bing-grounding v Lekcii 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) potrebuje pripojenie Bing a hosted nástroje Microsoft Foundry Agent Service; Lekcia 13 (Cognee) a Lekcia 17 (Foundry Local) potrebujú vlastné runtime prostredia.

## [Vydané] — 2026-07-13

Táto verzia pridáva dve nové lekcie, ktoré završujú cestu nasadzovania — rozšírenie agentov pre Microsoft Foundry a ich zmenšenie na jednu pracovnú stanicu — ako aj kanál testov smoke-test, obnovenú navigáciu kurzu, nové zručnosti pre študentov a aktualizovanú značku.

### Pridané

- **Lekcia 16 — Nasadzovanie škálovateľných agentov pomocou Microsoft Foundry.** Nová lekcia [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) a spustiteľný zápisník [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb), ktoré vytvárajú produkčného agenta zákazníckej podpory (nástroje, RAG, pamäť, smerovanie modelov, ukladanie odpovedí do vyrovnávacej pamäte, schvaľovanie človekom, hodnotiaca brána a trasovanie OpenTelemetry), s diagramami Mermaid pre vývoj/nasadenie/runtime, overením znalostí, zadaním a výzvou.
- **Lekcia 17 — Vytváranie lokálnych AI agentov pomocou Foundry Local a Qwen.** Nová lekcia [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) a zápisník [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb), ktoré vytvárajú plne lokálneho technického asistenta (volanie funkcií Qwen cez Foundry Local, nástroje na prácu so súbormi v izolovanom prostredí, lokálne RAG s Chroma, voliteľné lokálne MCP), s diagramami režimov iba lokálne/lokálne RAG/volanie nástrojov, overením znalostí, zadaním a výzvou.
- **Kanál testov smoke-test.** Nový pracovný postup [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) a katalógy pre jednotlivé lekcie v [tests/](./tests/README.md) pre nasaditeľných agentov v Lekciách 01, 04, 05 a 16, s README s registrom, ktorý priraďuje každý katalóg k lekcii a názvu hosted agenta. V Lekcii 16 pribudla sekcia „Overovanie nasadeného agenta pomocou testov Smoke Test“; v Lekciách 01/04/05 pribudol voliteľný odkaz na testy smoke-test.
- **Zručnosti pre študentov.** Nové Agent Skills v `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (obsahuje pokyny z Lekcií 16 a 17) a [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (ako overovať ukážky zápisníkov voči živému nastaveniu Microsoft Foundry / Azure OpenAI).
- **Nástroj na spúšťanie overovania zápisníkov.** Nový [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1), ktorý spúšťa každý zápisník Python bez grafického rozhrania pomocou `nbconvert` a vypisuje maticu PASS/FAIL (spolu s `results.json`). Automaticky zisťuje koreňový adresár repozitára a Python, predvolene vylučuje zápisníky, ktoré nie sú súčasťou kurzu (`.venv`, `site-packages`, `translations`, šablóny zdrojov zručností) a zápisníky `.NET` a podporuje `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet` a `-Python`.
- **Navigácia kurzu.** Do Lekcií 11–15 boli pridané odkazy na predchádzajúcu/nasledujúcu lekciu (predtým chýbali), takže celý kurz vytvára reťazec 00 → 18 v oboch smeroch.
- **Nové miniatúry.** Miniatúry lekcií 16 a 17 a obnovený obrázok repozitára pre sociálne siete [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (teraz propaguje dve nové lekcie a URL `aka.ms/ai-agents-beginners`).
- **Závislosti** ([requirements.txt](../../requirements.txt)): pridané `foundry-local-sdk` a `chromadb` pre Lekciu 17.

### Zmenené

- **Tabuľka lekcií v hlavnom súbore [README.md](./README.md):** Lekcie 16 a 17 teraz odkazujú na svoj obsah (predtým „Už čoskoro“); obrázok repozitára bol aktualizovaný na `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md):** Lekcie 16 a 17 boli pridané do sprievodcu jednotlivými lekciami a študijných plánov, ako aj sekcia „Overovanie nasadených agentov pomocou testov Smoke Test“.
- **[AGENTS.md](./AGENTS.md):** aktualizovaný počet a opis lekcií (00–18), pridaná sekcia o overovaní pomocou testov smoke-test a príklady pomenovania ukážok pre Lekcie 16 a 17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md):** odkaz „Predchádzajúca lekcia“ teraz smeruje na Lekciu 17 (predtým Lekcia 15), čím sa uzatvára reťazec.
- **Zjednotili odkazy na modely tak, aby smerovali na nezastarané modely.** Nahradili sme všetky `gpt-4o` / `gpt-4o-mini` odkazy v celom kurze (dokumentácii, `.env.example`, Python/.NET notebookoch a ukážkach) výrazom `gpt-4.1-mini` — `gpt-4o` (všetky verzie) sa prestanú používať v roku 2026. Príklad smerovania modelov v lekcii 16 zachováva kontrast medzi malým/a veľkým modelom pomocou `gpt-4.1-mini` (malého) a `gpt-4.1` (veľkého). Notebooky Python teraz vyberajú model z premenných prostredia (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) namiesto pevne zakódovaného názvu modelu.

### Poznámky a známe obmedzenia

- **Autorizácia smoke testu.** Nakonfigurujte tajomstvá Azure OIDC (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) a priraďte identite úlohy rolu **Foundry Agent Consumer** pre každého cieľového agenta alebo na úrovni projektu pri testovaní viacerých agentov. Identita pracovného postupu nepotrebuje rolu vývojára **Foundry User** . Pozrite si [testy/README.md](./tests/README.md).
- **Lekcia 17 je určená iba na lokálne použitie.** Nemá koncový bod Foundry Responses, takže akcia smoke testu sa na ňu nevzťahuje; overte ju spustením notebooku na svojej pracovnej stanici.

## [Released] — 2026-07-06

Toto vydanie prevádza kurz na **Azure OpenAI Responses API**, zjednocuje názvoslovie produktov podľa **Microsoft Foundry** a **Microsoft Agent Framework (MAF)**, ukončuje podporu GitHub Models, aktualizuje verzie SDK a pridáva nový obsah o lokálnych modeloch a hostovaní iných frameworkov v prostredí Foundry.

### Pridané

- **Migračná zručnosť** — Nainštalovaná [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) zručnosť agenta (z [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) v `.agents/skills/`, vrátane referenčných materiálov a skriptu skenera.
- **Foundry Local (spúšťanie modelov priamo v zariadení)** — Nová sekcia „Alternatívny poskytovateľ: Foundry Local“ v súbore [00-course-setup/README.md](./00-course-setup/README.md) s informáciami o inštalácii (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`a prepojení `FoundryLocalManager` s Microsoft Agent Framework prostredníctvom `OpenAIChatClient`.
- **Hostovanie agentov LangChain / a LangGraph v Microsoft Foundry** — Nová sekcia v súbore [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) a spustiteľná ukážka [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) využívajúca `langchain-azure-ai[hosting]` a `ResponsesHostServer` (protokol `/responses` protokol), vychádzajúca z [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Nová sekcia „Príklad z praxe: Microsoft Project Opal“ v súbore [15-browser-use/README.md](./15-browser-use/README.md) predstavujúca Opal ako podnikového agenta na ovládanie počítača a prepájajúca ho s konceptmi kurzu (človek v slučke, dôvera/bezpečnosť, plánovanie, zručnosti).
- **Druhá ukážka v jazyku Python pre lekciu 02** — Pridaný súbor [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (pozri časť „Zmenené“ — migrovaný z pôvodného notebooku Semantic Kernel) a prepojený v súbore README lekcie.
- **Modely a poskytovatelia** — sekcia pridaná do súboru [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Zmenené

- **Chat Completions → Responses API (Python).** Ukážky, ktoré volali model priamo, boli migrované z Chat Completions na Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), pričom používali `OpenAI` klienta so stabilným Azure OpenAI `/openai/v1/` koncovým bodom (bez `api_version`). Ovplyvnené ukážky:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — kompletný postup volania funkcií (schéma nástroja prevedená do formátu Responses, výsledky nástrojov vracané ako `function_call_output`, `max_output_tokens`atď.).
- **GitHub Models → Azure OpenAI.** GitHub Models je zastaraný (jeho používanie sa ukončí v **júli 2026**) a nepodporuje Responses API. Všetky časti kódu používajúce GitHub Models boli prevedené na Azure OpenAI / a Microsoft Foundry vo vzorkách Python aj .NET:
  - Python: notebooky pracovných postupov lekcie 08 (`01`–`03`), lekcia 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + sprievodná `.md` dokumentácia a notebooky pracovných postupov dotNET lekcie 08/`.md` (`01`–`03`) teraz používajú `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` v spojení s `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Pôvodný `02-semantic-kernel.ipynb` bol prepísaný tak, aby používal Microsoft Agent Framework s Azure OpenAI (Responses API) a premenovaný na `02-python-agent-framework-azure-openai.ipynb`.
- **Zjednotené na `FoundryChatClient` + `as_agent`.** Kód v súboroch README a notebookoch, ktorý odkazoval na `AzureAIProjectAgentProvider` bol zjednotený podľa kanonického vzoru používaného v lekcii 01 a vo vlastných ukážkach frameworku: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` s `provider.as_agent(...)`. Aktualizované v súboroch README a notebookoch lekcií 02 až 14 (napríklad pamäť v lekcii 13, všetky notebooky lekcie 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Názvoslovie produktov.** Premenované v celom anglickom obsahu:
  - „Azure AI Foundry“ / „Azure AI Studio“ → **Microsoft Foundry**
  - „Azure AI Agent Service“ → **Microsoft Foundry Agent Service**
  - (Nezmenené: „Azure OpenAI“, „Azure AI Search“, „Azure AI Inference“ a názvy premenných prostredia.)
- **Závislosti** ([requirements.txt](../../requirements.txt)):
  - Verzia uzamknutá na `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Verzia uzamknutá na `openai>=1.108.1` (minimálnu požadovanú verziu pre Responses API).
  - Odstránené `azure-ai-inference` (používal sa iba v ukážkach GitHub Models, ktoré boli migrované).
- **Konfigurácia prostredia** ([.env.example](../../.env.example)): odstránené premenné GitHub Models (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); pridané `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`a voliteľný `AZURE_OPENAI_API_KEY`; aktualizované názvoslovie na Microsoft Foundry.
- **Dokumentácia** — Aktualizované [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)a [STUDY_GUIDE.md](./STUDY_GUIDE.md) v súvislosti s vyššie uvedeným (premenné prostredia nastavenia, úryvok na overenie, pokyny pre poskytovateľov, názvoslovie).

### Odstránené

- Kroky úvodného nastavenia GitHub Models a premenné prostredia z dokumentácie nastavenia (nahradené Azure OpenAI / a Microsoft Foundry).

### Zabezpečenie / Ochrana súkromia (vyčistenie obsahu určeného na verejné zdieľanie)

- Vymazané výstupy z vykonávania v notebookoch Jupyter, ktoré odhaľovali skutočné **ID predplatného Azure**, názvy skupín prostriedkov / názvy prostriedkov a ID pripojenia Bing, ako aj vývojárske **miestne cesty k súborom a používateľské mená**, v:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Overili sme, že v sledovanom anglickom obsahu nezostali žiadne kľúče API, tokeny, ID predplatného ani osobné cesty (jediné `GITHUB_TOKEN` zostávajúce odkazy sú token GitHub Actions v pracovných postupoch a PAT servera GitHub MCP v nastavení lekcie 11 — oba sú legitímne a nesúvisia s GitHub Models).

### Poznámky a známe obmedzenia

- **Nespustené/neskompilované.** Ide o vzdelávacie ukážky aktualizované z hľadiska správnosti názvov/API; neboli spustené oproti aktívnym prostriedkom Azure a ukážky .NET sa v tomto prostredí neskompilovali. Overte ich nasadením vo vlastnom prostredí Microsoft Foundry / alebo Azure OpenAI.
- **Nasadený model musí podporovať Responses API.** Použite napríklad nasadenie modelu `gpt-4.1-mini`, `gpt-4.1`, prípadne `gpt-5.x` model. Staršie modely podporujú základné funkcie Responses, ale nie všetky funkcie.
- **Verzia frameworku agentov.** Ukážky sú určené pre najnovšiu verziu MAF (`>=1.10.0`). Kanonické volanie na vytvorenie agenta je `client.as_agent(...)`; rozhrania API boli overené podľa publikovanej dokumentácie frameworku a nainštalovanej zostavy. Ak používate inú verziu, overte dostupnosť metód (`as_agent` v porovnaní s `create_agent`).
- **Notebook pracovného postupu 04 lekcie 08** zámerne ponecháva `AzureAIAgentClient` (z `agent-framework-azure-ai`) pretože používa hostované nástroje služby Microsoft Foundry Agent Service (uzemnenie Bing, interpret kódu); už je založený na Responses API.
- **.Predvolené nasadenie .NET.** Dve ukážky pracovných postupov .NET lekcie 08 predtým mali natvrdo zakódovaný konkrétny model; teraz predvolene používajú `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`)Ak ukážka využíva multimodálny/vstup pre videnie, nastavte `AZURE_OPENAI_DEPLOYMENT` na vhodný model.
- **Foundry Local** poskytuje koncový bod kompatibilný s OpenAI **Chat Completions** a je určený na lokálny vývoj; použite Azure OpenAI / alebo Microsoft Foundry, ak chcete využívať úplnú sadu funkcií Responses API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->