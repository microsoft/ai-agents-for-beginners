# Zoznam zmien

Všetky významné zmeny v kurze **AI Agents for Beginners** sú zaznamenané v tomto súbore.

## [Released] — 2026-12-07

### Pridané

- **Pokyny na prihlasovanie do Azure pomocou osobného konta** v [Nastavenie kurzu](./00-course-setup/README.md), vrátane výberu tenanta, voliteľného pripnutia tenanta, prístupu k projektu Foundry, overenia nastavenia a riešenia problémov s autentifikáciou.
- **Spustiteľné príklady agenta s promptmi Foundry a príklady harnessu Copilot** v lekcii 02 spolu s pokynmi na porovnanie typov agentov s promptmi, hostovaných agentov a ďalších typov agentov Microsoftu.
- **Voliteľné vzdialené závislosti A2A** v [lekcii 11](./11-agentic-protocols/README.md), oddelené od predvolenej inštalácie kurzu, pretože notebook pracovného postupu demonštruje spoluprácu v rámci jedného procesu.
- **Opravený súbežný príklad cestovania v lekcii 08** tak, aby plánovač fungoval samostatne, každá streamovaná odpoveď bola označená ID svojho vykonávateľa a príručka zodpovedala grafu rozvetvenia notebooku a vysvetľovala, kedy použiť sekvenčnú závislosť.

### Zmenené

- **Aktualizovaný prehľad kurzu a pokyny na štúdium** v hlavnom súbore README a v [Sprievodcovi štúdiom](./STUDY_GUIDE.md), s objasnením možností Foundry, priameho Azure OpenAI a lokálneho poskytovateľa a s odkazmi na predpoklady jednotlivých lekcií.
- **Zjednotené overovanie v notebookoch Python Agent Framework využívajúcich Foundry** pomocou prihlasovacích údajov Azure CLI s voliteľným výberom tenanta a užitočnými predbežnými kontrolami. Nie sú zahrnuté žiadne aktívne nastavenia ani prihlasovacie údaje Azure.
- **Aktualizované predvolené pripnuté verzie závislostí SDK** a samostatne zdokumentovaný voliteľný adaptér A2A a SDK v `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Migrovaný server MCP v lekcii 11 na MCP SDK 2.x `MCPServer` API**, a aktualizovaný jeho priamy klient pre `streamable_http_client`, pričom sada závislostí MCP 1.x pre ukážku Chainlit bola oddelená. Ukážka protokolu demonštruje priebeh a vyžiadanie údajov bez zastaraného vzorkovania iniciovaného serverom alebo oznámení o zaznamenávaní.
- **Opravené pokyny na autorizáciu testu smoke** tak, aby sa pre identitu úlohy používala rola Foundry Agent Consumer, a nie rola Foundry User vývojára.

### Overenie a obmedzenia

- Aktuálne koreňové a izolované sady závislostí Chainlit sa úspešne vyriešili pomocou `pip install --dry-run`; indexy publikovaných balíkov potvrdili, že pripnuté verzie Agent Framework, Azure a MCP sú aktuálne.
- Prešlo šesť testov úložiska udalostí MCP. Integračný test so slučkou loopback na MCP SDK 2.3.0 vypísal nástroje, prijal požiadavku na zadanie údajov, spustil všetky tri nástroje servera a prijal spätné volania priebehu; súbežný graf cestovania tiež prešiel na Agent Framework Core 1.26.0 s použitím lokálnych testovacích agentov.
- Pri skoršom živom overení bolo pokrytých desať základných notebookov Python Agent Framework a príklady agenta s promptmi a harnessu v lekcii 02; prešlo aj päť cielených testov autentifikácie. Overenie predchádza aktuálnej aktualizácii závislostí a nepotvrdzuje, že všetky notebooky fungujú s aktuálnymi pripnutými verziami.
- Voliteľná dvojica balíkov A2A prešla kontrolami závislostí a lokálnym vytvorením klienta. Interoperabilita vzdialeného A2A sa netestovala.
- Prihlásenie pomocou osobného konta, vykonávanie v hostovanom Foundry, spustenia notebookov využívajúce Azure, pracovný postup pripojenia Bing v lekcii 08 a nasadenie hostovaného agenta sa netestovali naživo; pracovný postup lekcie 08 bol vyskúšaný s lokálnymi testovacími agentmi.
- Nepridali sa žiadne aktívne nastavenia projektov ani prihlasovacie údaje a prekladové súbory sa nemenili.

## [Released] — 2026-12-02

### Pridané

- **Prehľad typov agentov Microsoftu** v [lekcii 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): porovnávacie tabuľky pre deklaratívnych agentov Microsoft 365 Copilot/s vlastným mechanizmom a agentov s promptmi, hlasovými promptmi a hostovaných agentov Microsoft Foundry; harness Microsoft Copilot (ukážky) pokyny pre behové prostredie; sprievodca výberom a tri otázky na overenie znalostí.
- **Krížové odkazy** z [lekcie 01](./01-intro-to-ai-agents/README.md), [lekcie 14](./14-microsoft-agent-framework/README.md), a [lekcie 16](./16-deploying-scalable-agents/README.md), spolu s odkazmi na inžinierstvo kontextu a pamäť v lekciách 12 a 13.

### Zmenené

- **Pokyny k službám v lekcii 02** teraz používajú Microsoft Foundry Agent Service (predtým Azure AI Agent Service), odstraňujú všeobecné tvrdenie o verejnej ukážkovej verzii, odlišujú zásobník V2 kurzu od príkladov legacy thread/run SDK a odkazujú na aktuálnu dokumentáciu.
- **Pokyny na hostovanie v lekcii 16** teraz rozlišujú medzi riadením vlastnej orchestrácie v hostovanom agentovi a orchestráciou spravovanou službou Foundry v agentovi s promptom. Ukážkový harness Microsoft Copilot sa neodporúča pre produkčné úlohy.
- **Opravy podľa aktuálnych zdrojov** zahŕňajú Work IQ Dev Tools ako odporúčanú cestu pre profesionálnych vývojárov v podporovaných scenároch deklaratívnych agentov Microsoft 365 a možnosť Copilot Studio vytvoriť agenta využívajúceho harness zo štandardného agenta s harnessom.

### Poznámky a známe obmedzenia

- Deklaratívne pracovné postupy Foundry vo verzii (ukážky) boli ukončené **1. decembra 2026**; prehľad odkazuje na orchestráciu založenú na kóde Microsoft Agent Framework a pokyny na migráciu.
- Zdroje skontrolované **2. decembra 2026**. Ukážky kódu, notebooky, závislosti a CI sa nemenia. Preklady a preložené obrázky sa po zlúčení ponechávajú na Co-op Translator.

## [Released] — 2026-07-14

Táto verzia presúva kurz od dvoch modelov, ktorých zastaranie bolo oznámené len nedávno, migruje zostávajúce notebooky lekcií na stabilné API Microsoft Agent Framework a overuje notebooky Python v živom nasadení Microsoft Foundry.

### Zmenené

- **Prechod od zastaraných modelov (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Oba modely `gpt-4.1` aj `gpt-4.1-mini` sú teraz zastarané (dátum ukončenia podpory oznámený v publikovaných informáciách **14. októbra 2026**). Všetky odkazy v kurze boli nahradené (dokumenty, `.env.example`, notebooky Python/a ukážky .NET) nezastaraným modelom `gpt-5-mini`. Príklad smerovania modelov v lekcii 16 zachováva malé/a veľké porovnanie pomocou `gpt-5-nano` (malého) a `gpt-5-mini` (veľkého). Súbory tretích strán zahrnuté priamo v repozitári ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), historický text GitHub Models a poznámky o možnostiach `azure-openai-to-responses` zručnosti boli zámerne ponechané bez zmien.
- **Notebook o odovzdávaní úloh v lekcii 14 migrovaný na stabilné API.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) teraz používa `agent_framework.orchestrations.HandoffBuilder` so streamovaním založeným na `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`a `FoundryChatClient` (nahrádza odstránené symboly z verzie pred 1.0 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` symbolmi).
- **Notebook s človekom v slučke v lekcii 14 migrovaný na stabilné API.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) teraz pozastavuje vykonávanie pomocou `ctx.request_info(...)` + `@response_handler` (a nahrádza odstránené `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), zostavuje sa pomocou `WorkflowBuilder(start_executor=..., output_executors=[...])`, vytvára štruktúrovaný výstup cez `default_options={"response_format": ...}`a používa naprogramovanú odpoveď, aby sa notebook spustil bez obsluhy (bez blokovania `input()`).
- **Konfigurácia prostredia** ([.env.example](../../.env.example)): názvy nasadení modelov boli zmenené na `gpt-5-mini`; pridané `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (smerovanie v lekcii 16) a predtým chýbajúce `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (používanie prehliadača v lekcii 15).
- **Závislosti** ([requirements.txt](../../requirements.txt)): pripnuté verzie `agent-framework`, `agent-framework-foundry`a `agent-framework-openai` na `~=1.10.0` pre konzistentnú a overenú súpravu (verzia 1.11.0 prináša experimentálne nekompatibilné zmeny v rozhraniach používaných týmito lekciami).

### Poznámky a známe obmedzenia

- **Overené v živom prostredí Microsoft Foundry.** Notebooky Python boli spustené bez obsluhy pomocou `nbconvert` v projekte Microsoft Foundry s použitím `gpt-5-mini` (a `gpt-5-nano` na smerovanie v lekcii 16). Vo vlastnom projekte nasaďte ekvivalentné nezastarané modely; notebooky načítavajú názov nasadenia z `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Niektoré lekcie stále vyžadujú ďalšie zdroje.** Lekcia 05 vyžaduje Azure AI Search; pracovný postup ukotvenia v Bing v lekcii 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) vyžaduje pripojenie Bing a hostované nástroje Microsoft Foundry Agent Service; lekcia 13 (Cognee) a lekcia 17 (Foundry Local) vyžadujú vlastné behové prostredia.

## [Released] — 2026-07-13

Táto verzia pridáva dve nové lekcie, ktoré završujú postup nasadzovania — škálovanie agentov až po Microsoft Foundry a ich zmenšenie na jedinú pracovnú stanicu — a tiež kanál testov smoke, aktualizovanú navigáciu kurzu, nové zručnosti pre študentov a obnovenú značku.

### Pridané

- **Lekcia 16 — Nasadzovanie škálovateľných agentov pomocou Microsoft Foundry.** Nová lekcia [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) a spustiteľný notebook [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) na vytvorenie produkčného agenta zákazníckej podpory (nástroje, RAG, pamäť, smerovanie modelov, ukladanie odpovedí do vyrovnávacej pamäte, schvaľovanie človekom, hodnotiaca brána a sledovanie OpenTelemetry), s diagramami Mermaid pre vývoj/nasadenie/a behové prostredie, overením znalostí, zadaním a výzvou.
- **Lekcia 17 — Vytváranie lokálnych agentov AI pomocou Foundry Local a Qwen.** Nová lekcia [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) a notebook [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) na vytvorenie plne lokálneho technického asistenta (volanie funkcií Qwen cez Foundry Local, nástroje na prácu so súbormi v izolovanom prostredí, lokálne RAG s Chroma a voliteľné lokálne MCP), s diagramami určenými iba na lokálne použitie / lokálneho RAG / a volania nástrojov, overením znalostí, zadaním a výzvou.
- **Kanál testov smoke.** Nový pracovný postup [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) workflow [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) a katalógy pre jednotlivé lekcie v [tests/](./tests/README.md) pre nasaditeľných agentov v lekciách 01, 04, 05 a 16, s indexovým súborom README, ktorý priraďuje každý katalóg k lekcii a názvu hostovaného agenta. V lekcii 16 pribudla sekcia „Overovanie nasadeného agenta pomocou testov smoke“; v lekciách 01/04/a 05 pribudol voliteľný odkaz na test smoke.
- **Zručnosti pre študentov.** Nové zručnosti agenta v `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (zhŕňajúce pokyny z lekcií 16 a 17)a [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (o overovaní ukážok notebookov v živom prostredí Microsoft Foundry / a nastavení Azure OpenAI).
- **Spúšťač overovania notebookov.** Nový skript [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) na spustenie všetkých notebookov Python bez obsluhy pomocou `nbconvert` a vypísanie matice PASS/a FAIL (spolu s `results.json`). Automaticky zisťuje koreňový adresár repozitára a Python, predvolene vynecháva notebooky, ktoré nie sú súčasťou kurzu (`.venv`, `site-packages`, `translations`, ako aj zdroje šablón zručností) a `.NET` notebooky; podporuje `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`a `-Python`.
- **Navigácia v kurze.** Pridané odkazy na predchádzajúcu/a nasledujúcu lekciu pre lekcie 11–15 (ktoré predtým chýbali) aby sa celý kurz dal prechádzať v oboch smeroch od 00 do 18.
- **Nové miniatúry.** Miniatúry lekcií 16 a 17 a aktualizovaný obrázok repozitára pre sociálne siete [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (teraz propagujúci dve nové lekcie a adresu `aka.ms/ai-agents-beginners` URL).
- **Závislosti** ([requirements.txt](../../requirements.txt)): pridané `foundry-local-sdk` a `chromadb` pre lekciu 17.

### Zmenené

- **Hlavný súbor [README.md](./README.md)** : v tabuľke lekcií teraz lekcie 16 a 17 odkazujú na svoj obsah (predtým označený „Už čoskoro“); obrázok repozitára bol aktualizovaný na `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: boli pridané lekcie 16 a 17 do sprievodcu jednotlivými lekciami a študijných ciest, ako aj sekcia „Overovanie nasadených agentov pomocou testov smoke“.
- **[AGENTS.md](./AGENTS.md)**: bol aktualizovaný počet lekcií a/opis (00–18), pridaná sekcia o overovaní pomocou testov smoke a príklady pomenovania vzoriek pre lekcie 16/a 17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "„Predchádzajúca lekcia“ teraz odkazuje na lekciu 17 (predtým na lekciu 15), čím sa reťazec uzatvára.
- **Odkazy na modely štandardizované na modely, ktorých podpora sa nekončí.** Nahradili sme všetky `gpt-4o` / `gpt-4o-mini` odkazy naprieč kurzom (dokumentácii, `.env.example`Python/zápisníkmi a ukážkami .NET) názvami `gpt-4.1-mini` — `gpt-4o` (všetky verzie) sa prestane podporovať v roku 2026. Príklad smerovania modelov v lekcii 16 zachováva malé/veľké porovnanie pomocou `gpt-4.1-mini` (malého) a `gpt-4.1` (veľkého). Zápisníky v Pythone teraz vyberajú model z premenných prostredia (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) namiesto pevne zadaného názvu modelu.

### Poznámky a známe obmedzenia

- **Test autorizácie.** Nakonfigurujte tajné údaje Azure OIDC (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) a priraďte identitu úlohy **Foundry Agent Consumer** ku každému cieľovému agentovi alebo na úrovni projektu pri testovaní viacerých agentov. Identita pracovného postupu nepotrebuje rolu vývojára **Foundry User** . Pozrite si [README testov/README.md](./tests/README.md).
- **Lekcia 17 je určená iba na lokálne použitie.** Nemá koncový bod Foundry Responses, preto sa na ňu akcia testu autorizácie nevzťahuje; overte ju spustením zápisníka na pracovnej stanici.

## [Released] — 2026-07-06

Toto vydanie migruje kurz na **Azure OpenAI Responses API**, zjednocuje názvoslovie produktov pod názvom **Microsoft Foundry** a **Microsoft Agent Framework (MAF)**, ukončuje používanie GitHub Models, aktualizuje verzie SDK a pridáva nový obsah o lokálnych modeloch a hostovaní ďalších frameworkov v Foundry.

### Pridané

- **Migračná zručnosť** — Nainštalovaná [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) zručnosť agenta (z [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) do priečinka `.agents/skills/`, vrátane jej referenčných materiálov a skriptu skenera.
- **Foundry Local (spúšťanie modelov na zariadení)** — Nová časť „Alternatívny poskytovateľ: Foundry Local“ v súbore [00-course-setup/README.md](./00-course-setup/README.md) venujúca sa inštalácii (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`a prepojeniu `FoundryLocalManager` s Microsoft Agent Framework prostredníctvom `OpenAIChatClient`.
- **Hostovanie agentov LangChain / a LangGraph v Microsoft Foundry** — Nová časť v súbore [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) a navyše spustiteľná ukážka [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) s použitím `langchain-azure-ai[hosting]` a `ResponsesHostServer` (protokolu `/responses` protokolu), vychádzajúca z [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Nová časť „Príklad z praxe: Microsoft Project Opal“ v súbore [15-browser-use/README.md](./15-browser-use/README.md) predstavujúca Opal ako podnikového agenta na ovládanie počítača a prepájajúca ho s konceptmi kurzu (človek v rozhodovacom procese, dôvera/bezpečnosť, plánovanie, zručnosti).
- **Druhá ukážka Pythonu pre lekciu 02** — Pridaný súbor [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (pozri časť „Zmenené“ — migrovaný z pôvodného zápisníka Semantic Kernel) a prepojený v súbore README lekcie.
- **Modely a poskytovatelia** časť pridaná do súboru [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Zmenené

- **Chat Completions → Responses API (Python).** Ukážky, ktoré volali model priamo, boli migrované z Chat Completions na Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`)pomocou klienta `OpenAI` voči stabilnému koncovému bodu Azure OpenAI `/openai/v1/` koncovému bodu (bez `api_version`). Medzi ovplyvnené ukážky patria:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — kompletný návod na volanie funkcií (schéma nástroja prevedená do formátu Responses, výsledky nástrojov vracané ako `function_call_output`, `max_output_tokens`a podobne.).
- **GitHub Models → Azure OpenAI.** Podpora GitHub Models sa končí (v júli 2026 **v júli 2026**) a nepodporuje Responses API. Všetky cesty kódu používajúce GitHub Models boli prevedené na Azure OpenAI / Microsoft Foundry v ukážkach pre Python aj .NET:
  - Python: zápisníky pracovných postupov lekcie 08 (`01`–`03`), lekcia 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + sprievodná dokumentácia `.md` a zápisníky pracovných postupov dotNET lekcie 08/`.md` (`01`–`03`) teraz používajú `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` spolu s `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Pôvodná ukážka `02-semantic-kernel.ipynb` bola prepísaná tak, aby používala Microsoft Agent Framework s Azure OpenAI (Responses API) a premenovaná na `02-python-agent-framework-azure-openai.ipynb`.
- **Zjednotenie používania `FoundryChatClient` + `as_agent`.** Súbory README a kód zápisníkov, ktoré odkazovali na `AzureAIProjectAgentProvider` boli zjednotené podľa kanonického vzoru používaného v lekcii 01 a vo vlastných ukážkach frameworku: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` s použitím `provider.as_agent(...)`Aktualizované v súboroch README a zápisníkoch lekcií 02–14 (napríklad pamäť v lekcii 13 a všetky zápisníky lekcie 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Názvy produktov.** V celom anglickom obsahu sa názvy zmenili takto:
  - „Azure AI Foundry“ / „Azure AI Studio“ → **Microsoft Foundry**
  - „Azure AI Agent Service“ → **Microsoft Foundry Agent Service**
  - (Nezmenené: „Azure OpenAI“, „Azure AI Search“, „Azure AI Inference“ a názvy premenných prostredia.)
- **Závislosti** ([requirements.txt](../../requirements.txt)):
  - Uzamknutá verzia `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Uzamknutá verzia `openai>=1.108.1` (minimálna verzia pre Responses API).
  - Odstránená závislosť `azure-ai-inference` (používala sa iba v migrovaných ukážkach GitHub Models).
- **Konfigurácia prostredia** ([.env.example](../../.env.example)): odstránené premenné GitHub Models (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`)pridané `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`a voliteľné `AZURE_OPENAI_API_KEY`; názvy aktualizované na Microsoft Foundry.
- **Dokumentácia** — Aktualizované [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)a [STUDY_GUIDE.md](./STUDY_GUIDE.md) v súvislosti s vyššie uvedeným (premenné prostredia nastavenia, úryvok na overenie, pokyny pre poskytovateľov a názvoslovie).

### Odstránené

- kroky na začatie používania GitHub Models a premenné prostredia z dokumentácie nastavenia (nahradené Azure OpenAI / Microsoft Foundry).

### Zabezpečenie / Ochrana súkromia (vyčistenie verejne zdieľaného obsahu)

- Odstránené výstupy spustenia zo zápisníkov Jupyter, ktoré odhaľovali skutočné **ID predplatného Azure**, skupiny prostriedkov / názvy prostriedkov a ID pripojenia Bing, ako aj vývojárske **lokálne cesty k súborom a používateľské mená**, v týchto súboroch:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Overili sme, že v sledovanom anglickom obsahu nezostali žiadne kľúče API, tokeny, ID predplatných ani osobné cesty (jediné `GITHUB_TOKEN` zostávajúce odkazy sú na token GitHub Actions v pracovných postupoch a PAT servera GitHub MCP v nastavení lekcie 11 — oba sú legitímne a nesúvisia s GitHub Models).

### Poznámky a známe obmedzenia

- **Nespustené/ani skompilované.** Ide o vzdelávacie ukážky aktualizované kvôli správnosti názvov API/a názvov; neboli spustené voči živým prostriedkom Azure a ukážky .NET neboli v tomto prostredí skompilované. Overte ich vo vlastnom nasadení Microsoft Foundry / Azure OpenAI.
- **Nasadený model musí podporovať Responses API.** Použite napríklad nasadenie modelu `gpt-4.1-mini`, `gpt-4.1`, prípadne `gpt-5.x` model. Staršie modely podporujú základné funkcie Responses, no nie všetky funkcie.
- **Verzia agent frameworku.** Ukážky sú určené pre najnovšiu verziu MAF (`>=1.10.0`). Kanonické volanie na vytvorenie agenta je `client.as_agent(...)`; rozhrania API boli overené podľa publikovanej dokumentácie frameworku a nainštalovaného zostavenia. Ak používate inú verziu, overte dostupnosť metód (`as_agent` v porovnaní s `create_agent`).
- **Zápisník pracovného postupu 04 v lekcii 08** zámerne ponecháva `AzureAIAgentClient` (z `agent-framework-azure-ai`) pretože používa hostované nástroje Microsoft Foundry Agent Service (ukotvenie v Bingu, interpret kódu); už teraz používa Responses API.
- **.Predvolené nasadenie .NET.** Dve ukážky pracovných postupov dotNET z lekcie 08 predtým natvrdo nastavovali konkrétny model; teraz predvolene používajú `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Ak ukážka využíva multimodálny/vstup s obrazom, nastavte `AZURE_OPENAI_DEPLOYMENT` na vhodný model.
- **Foundry Local** poskytuje koncový bod kompatibilný s OpenAI **Chat Completions** a je určený na lokálny vývoj; pre plnú sadu funkcií Responses API použite Azure OpenAI / Microsoft Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->