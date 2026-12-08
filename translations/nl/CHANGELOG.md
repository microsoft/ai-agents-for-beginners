# Wijzigingslogboek

Alle belangrijke wijzigingen aan de cursus **AI Agents for Beginners** worden in dit bestand gedocumenteerd.

## [Uitgebracht] — 2026-12-07

### Toegevoegd

- **Instructies voor aanmelden met een persoonlijk Azure-account** in [Cursus instellen](./00-course-setup/README.md), inclusief tenantselectie, optionele tenantvergrendeling, toegang tot Foundry-projecten, verificatie van de installatie en probleemoplossing voor verificatie.
- **Uitvoerbare voorbeelden van een Foundry-promptagent en Copilot-harnas** in les 02, naast instructies waarin prompt-, gehoste en andere Microsoft-agenttypen worden vergeleken.
- **Optionele externe A2A-afhankelijkheden** in [les 11](./11-agentic-protocols/README.md), gescheiden van de standaardinstallatie van de cursus omdat het werkstroomnotebook samenwerking binnen hetzelfde proces demonstreert.
- **Het gelijktijdige reisvoorbeeld in les 08 gecorrigeerd**, zodat de planner onafhankelijk werkt, elk gestreamd antwoord wordt gelabeld met de ID van de uitvoerder en de handleiding overeenkomt met de fan-out-grafiek van het notebook en uitlegt wanneer een sequentiële afhankelijkheid moet worden gebruikt.

### Gewijzigd

- **Het cursusoverzicht en de leerinstructies vernieuwd** in de hoofd-README en de [Studiegids](./STUDY_GUIDE.md), met verduidelijking van de Foundry-, directe Azure OpenAI- en lokale-providertrajecten en links naar de vereisten per les.
- **Verificatie voor Python Agent Framework-notebooks die op Foundry zijn gebaseerd gestandaardiseerd** op Azure CLI-referenties met optionele tenantselectie en bruikbare controles vooraf. Er zijn geen actuele Azure-instellingen of referenties opgenomen.
- **De standaardversies van de SDK-afhankelijkheden bijgewerkt** en de optionele A2A-adapter en SDK afzonderlijk gedocumenteerd in `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **De MCP-server van les 11 gemigreerd naar de MCP SDK 2.x-API `MCPServer`**, de directe client voor `streamable_http_client` vernieuwd en de MCP 1.x-afhankelijkhedenset van de Chainlit-demo geïsoleerd. Het protocolvoorbeeld demonstreert voortgang en uitvraag zonder verouderde, door de server geïnitieerde sampling- of logboekmeldingen.
- **De autorisatie-instructies voor rooktests gecorrigeerd**, zodat voor de workloadidentiteit Foundry Agent Consumer wordt gebruikt in plaats van de Foundry User-rol van de ontwikkelaar.

### Validatie en beperkingen

- De huidige root- en geïsoleerde Chainlit-afhankelijkhedensets zijn succesvol opgelost met `pip install --dry-run`; gepubliceerde pakketindexen bevestigden dat de vastgezette Agent Framework-, Azure- en MCP-versies actueel zijn.
- Zes tests voor de MCP-eventstore zijn geslaagd. Een loopback-integratietest met MCP SDK 2.3.0 heeft de tools weergegeven, uitvraag geaccepteerd, alle drie de servertools uitgevoerd en voortgangscallbacks ontvangen; de gelijktijdige reisgrafiek is ook geslaagd met Agent Framework Core 1.26.0 en lokale testagents.
- Eerdere livevalidatie omvatte tien Python Agent Framework-kernnotebooks en de promptagent- en harnasvoorbeelden van les 02; vijf gerichte verificatietests zijn geslaagd. Deze validatie dateert van vóór de huidige vernieuwing van afhankelijkheden en toont niet aan dat elk notebook met de huidige versies slaagt.
- Het optionele A2A-paar pakketten is geslaagd voor afhankelijkheidscontroles en lokale clientconstructie. Interoperabiliteit met externe A2A-systemen is niet getest.
- Aanmelden met een persoonlijk account, uitvoering van gehoste Foundry, Azure-notebookuitvoeringen, de Bing-verbindingswerkstroom van les 08 en implementatie van gehoste agents zijn niet live getest; de werkstroom van les 08 is uitgevoerd met lokale testagents.
- Er zijn geen actuele projectinstellingen of referenties toegevoegd en vertaalbestanden zijn niet gewijzigd.

## [Uitgebracht] — 2026-12-02

### Toegevoegd

- **Overzicht van Microsoft-agenttypen** in [les 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): vergelijkingstabellen voor declaratieve agents en agents met een aangepaste engine in Microsoft 365 Copilot en promptagents, spraakgestuurde promptagents en gehoste agents in Microsoft Foundry; runtime-instructies voor het Microsoft Copilot-harnas (preview); een keuzegids en drie kennisvragen.
- **Kruisverwijzingen** vanuit [les 01](./01-intro-to-ai-agents/README.md), [les 14](./14-microsoft-agent-framework/README.md) en [les 16](./16-deploying-scalable-agents/README.md), plus links naar context-engineering en geheugen in lessen 12 en 13.

### Gewijzigd

- **Service-instructies voor les 02** gebruiken nu Microsoft Foundry Agent Service (voorheen Azure AI Agent Service), verwijderen de algemene uitspraak over openbare preview, maken onderscheid tussen de V2-stack van de cursus en verouderde SDK-voorbeelden met thread/run, en linken naar actuele documentatie.
- **Instructies voor hosting in les 16** maken nu onderscheid tussen het beheren van orkestratie in een gehoste agent en door Foundry beheerde orkestratie in een promptagent. Het Microsoft Copilot-harnas in preview wordt niet aanbevolen voor productieworkloads.
- **Correcties op basis van actuele bronnen** omvatten Work IQ Dev Tools als aanbevolen pro-code-traject voor ondersteunde scenario's met declaratieve Microsoft 365-agents en de mogelijkheid in Copilot Studio om een agent op basis van een standaardharnas te maken die door een harnas wordt aangedreven.

### Opmerkingen en bekende beperkingen

- Declaratieve Foundry-werkstromen (preview) zijn op **1 december 2026** buiten gebruik gesteld; het overzicht verwijst naar codegebaseerde orkestratie met Microsoft Agent Framework en migratie-instructies.
- Bronnen gecontroleerd op **2 december 2026**. Codevoorbeelden, notebooks, afhankelijkheden en CI zijn ongewijzigd. Co-op Translator verzorgt de vertalingen en vertaalde afbeeldingen na het samenvoegen.

## [Uitgebracht] — 2026-07-14

In deze release wordt de cursus gemigreerd van twee pas verouderde modellen, worden de resterende notebooks van de lessen overgezet naar de stabiele Microsoft Agent Framework-API en worden de Python-notebooks gevalideerd aan de hand van een live Microsoft Foundry-implementatie.

### Gewijzigd

- **Gemigreerd van verouderde modellen (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Zowel `gpt-4.1` als `gpt-4.1-mini` zijn nu verouderd (gepubliceerde uitfaseringsdatum **14 oktober 2026**). Alle verwijzingen in de cursus (documentatie, `.env.example`, Python-/.NET-notebooks en voorbeelden) zijn vervangen door het niet-verouderde `gpt-5-mini`. Het modelrouteringsvoorbeeld in les 16 behoudt een contrast tussen klein en groot met `gpt-5-nano` (klein) en `gpt-5-mini` (groot). Bestanden van derden die zijn opgenomen ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), historische tekst over GitHub Models en de vaardigheidsnotities over mogelijkheden van `azure-openai-to-responses` zijn bewust ongewijzigd gelaten.
- **Overdrachtsnotebook van les 14 gemigreerd naar de stabiele API.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) gebruikt nu `agent_framework.orchestrations.HandoffBuilder` met `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, streaming op basis van `event.type` en `FoundryChatClient` (ter vervanging van de verwijderde symbolen `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` van vóór versie 1.0).
- **Human-in-the-loop-notebook van les 14 gemigreerd naar de stabiele API.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) pauzeert nu met `ctx.request_info(...)` + `@response_handler` (ter vervanging van de verwijderde `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), wordt opgebouwd met `WorkflowBuilder(start_executor=..., output_executors=[...])`, verwerkt gestructureerde uitvoer via `default_options={"response_format": ...}` en gebruikt een geprogrammeerd antwoord zodat het notebook zonder toezicht wordt uitgevoerd (geen blokkerende `input()`).
- **Omgevingsconfiguratie** ([.env.example](../../.env.example)): de modelimplementatienamen zijn gewijzigd naar `gpt-5-mini`; `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (routering in les 16) en de eerder ontbrekende `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (browsergebruik in les 15) zijn toegevoegd.
- **Afhankelijkheden** ([requirements.txt](../../requirements.txt)): `agent-framework`, `agent-framework-foundry` en `agent-framework-openai` zijn vastgezet op `~=1.10.0` voor een consistente, gevalideerde set (versie 1.11.0 bevat experimentele ingrijpende wijzigingen in de interfaces die deze lessen gebruiken).

### Opmerkingen en bekende beperkingen

- **Gevalideerd met live Microsoft Foundry.** De Python-notebooks zijn headless uitgevoerd met `nbconvert` in een Microsoft Foundry-project met `gpt-5-mini` (en `gpt-5-nano` voor de modelroutering in les 16). Implementeer vergelijkbare niet-verouderde modellen in je eigen project; de notebooks lezen de implementatienaam uit `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Voor sommige lessen zijn nog extra resources nodig.** Voor les 05 is Azure AI Search nodig; voor de Bing-grounding-werkstroom van les 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) zijn een Bing-verbinding en gehoste tools van Microsoft Foundry Agent Service nodig; voor les 13 (Cognee) en les 17 (Foundry Local) zijn eigen runtimes nodig.

## [Uitgebracht] — 2026-07-13

Deze release voegt twee nieuwe lessen toe die de implementatielijn afronden — agents opschalen naar Microsoft Foundry en terugbrengen tot één werkstation — plus een rooktestpijplijn, vernieuwde cursusnavigatie, nieuwe vaardigheden voor cursisten en bijgewerkte huisstijl.

### Toegevoegd

- **Les 16 — Schaalbare agents implementeren met Microsoft Foundry.** Nieuwe les [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) en uitvoerbaar notebook [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) voor het bouwen van een productieklare klantenserviceagent (tools, RAG, geheugen, modelroutering, responscaching, menselijke goedkeuring, een evaluatiepoort en OpenTelemetry-tracering), met Mermaid-diagrammen voor ontwikkeling/implementatie/runtime, een kennisvraag, een opdracht en een uitdaging.
- **Les 17 — Lokale AI-agents maken met Foundry Local en Qwen.** Nieuwe les [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) en notebook [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) voor het bouwen van een volledig lokaal uitgevoerde technische assistent (Qwen-functieaanroepen via Foundry Local, sandboxbestands­tools, lokale RAG met Chroma, optionele lokale MCP), met diagrammen voor uitsluitend lokaal gebruik/lokale RAG/toolaanroepen, een kennisvraag, een opdracht en een uitdaging.
- **Rooktestpijplijn.** Nieuwe werkstroom [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) plus catalogi per les onder [tests/](./tests/README.md) voor de implementeerbare agents in lessen 01, 04, 05 en 16, met een index-README die elke catalogus koppelt aan de bijbehorende les en naam van de gehoste agent. Les 16 krijgt een sectie 'Een geïmplementeerde agent valideren met rooktests'; lessen 01/04/05 krijgen een optionele verwijzing naar rooktests.
- **Vaardigheden voor cursisten.** Nieuwe Agent Skills onder `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (met de richtlijnen van les 16 en 17) en [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (hoe je de notebookvoorbeelden valideert aan de hand van een live Microsoft Foundry-/Azure OpenAI-configuratie).
- **Runner voor notebookvalidatie.** Nieuw [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1), dat elk Python-notebook headless uitvoert met `nbconvert` en een PASS/FAIL-matrix afdrukt (plus `results.json`). Detecteert automatisch de hoofdmap van de repository en Python, sluit standaard niet-cursusnotebooks uit (`.venv`, `site-packages`, `translations`, assets van vaardigheidssjablonen) en `.NET`-notebooks, en ondersteunt `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet` en `-Python`.
- **Cursusnavigatie.** Links naar de vorige/volgende les toegevoegd aan lessen 11–15 (ontbraken eerder), zodat de hele cursus in beide richtingen doorloopt van 00 → 18.
- **Nieuwe miniaturen.** Miniaturen voor lessen 16 en 17, plus een vernieuwde sociale afbeelding voor de repository [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (met nu reclame voor de twee nieuwe lessen en de URL `aka.ms/ai-agents-beginners`).
- **Afhankelijkheden** ([requirements.txt](../../requirements.txt)): `foundry-local-sdk` en `chromadb` toegevoegd voor les 17.

### Gewijzigd

- **Lessenoverzicht in de hoofd-[README.md](./README.md)**: lessen 16 en 17 linken nu naar hun inhoud (eerder stond er "Binnenkort beschikbaar"); de repositoryafbeelding is bijgewerkt naar `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: lessen 16 en 17 toegevoegd aan het les-voor-lesoverzicht en de leertrajecten, evenals een sectie 'Geïmplementeerde agents valideren met rooktests'.
- **[AGENTS.md](./AGENTS.md)**: het aantal en de beschrijving van lessen bijgewerkt (00–18), een sectie over validatie met rooktests toegevoegd en voorbeelden van naamgeving voor les 16/17 toegevoegd.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: 'Vorige les' verwijst nu naar les 17 (was les 15), waarmee de reeks is gesloten.
- **Gestandaardiseerde modelverwijzingen voor niet-afgeschreven modellen.** Alle verwijzingen naar `gpt-4o` / `gpt-4o-mini` in de cursus (documentatie, `.env.example`, Python/.NET-notebooks en voorbeelden) zijn vervangen door `gpt-4.1-mini` — `gpt-4o` (alle versies) wordt in 2026 uitgefaseerd. Het modelrouteringsvoorbeeld in les 16 behoudt een contrast tussen klein en groot met `gpt-4.1-mini` (klein) en `gpt-4.1` (groot). Python-notebooks selecteren nu het model uit omgevingsvariabelen (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) in plaats van een modelnaam hard te coderen.

### Aantekeningen en bekende beperkingen

- **Autorisatie voor rooktests.** Configureer de Azure OIDC-geheimen (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) en wijs de workloadidentiteit de rol **Foundry Agent Consumer** toe voor elke doelagent, of op projectniveau wanneer u meerdere agents test. De workflowidentiteit heeft de rol **Foundry User** van de ontwikkelaar niet nodig. Zie [tests/README.md](./tests/README.md).
- **Les 17 is alleen lokaal.** Deze les heeft geen Foundry Responses-eindpunt, dus de rooktestactie is niet van toepassing; valideer de les door de notebook op uw werkstation uit te voeren.

## [Uitgebracht] — 2026-07-06

Deze release migreert de cursus naar de **Azure OpenAI Responses API**, standaardiseert de productnamen op **Microsoft Foundry** en het **Microsoft Agent Framework (MAF)**, beëindigt het gebruik van GitHub Models, werkt SDK-versies bij en voegt nieuwe inhoud toe over lokale modellen en het hosten van andere frameworks op Foundry.

### Toegevoegd

- **Migratievaardigheid** — De Agent Skill [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) (van [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) is geïnstalleerd onder `.agents/skills/`, inclusief de referenties en het scannerscript.
- **Foundry Local (modellen op het apparaat uitvoeren)** — Nieuwe sectie "Alternatieve provider: Foundry Local" in [00-course-setup/README.md](./00-course-setup/README.md) over installatie (`winget` / `brew`), `foundry model run`, de `foundry-local-sdk` en het verbinden van `FoundryLocalManager` met het Microsoft Agent Framework via `OpenAIChatClient`.
- **LangChain- / LangGraph-agents hosten op Microsoft Foundry** — Nieuwe sectie in [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) plus een uitvoerbaar voorbeeld [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) met `langchain-azure-ai[hosting]` en `ResponsesHostServer` (het `/responses`-protocol), gebaseerd op [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Nieuwe sectie "Praktijkvoorbeeld: Microsoft Project Opal" in [15-browser-use/README.md](./15-browser-use/README.md), waarin Opal wordt gepresenteerd als een zakelijke agent voor computergebruik en wordt gekoppeld aan cursusconcepten (mens-in-de-lus, vertrouwen/beveiliging, planning, Skills).
- **Tweede Python-voorbeeld voor les 02** — [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) toegevoegd (zie "Gewijzigd" — gemigreerd vanuit de voormalige Semantic Kernel-notebook) en gekoppeld in de README van de les.
- Sectie **Modellen en providers** toegevoegd aan [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Gewijzigd

- **Chat Completions → Responses API (Python).** Voorbeelden die het model rechtstreeks aanriepen, zijn gemigreerd van Chat Completions naar de Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), met de `OpenAI`-client tegen het stabiele Azure OpenAI `/openai/v1/`-eindpunt (zonder `api_version`). De gewijzigde voorbeelden zijn onder andere:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — de volledige uitleg over het aanroepen van functies (het toolschema is afgevlakt naar de Responses-indeling, toolresultaten worden geretourneerd als `function_call_output`, `max_output_tokens`, enz.).
- **GitHub Models → Azure OpenAI.** GitHub Models is verouderd (wordt **juli 2026** uitgefaseerd) en biedt geen ondersteuning voor de Responses API. Alle codepaden voor GitHub Models zijn in Python- en .NET-voorbeelden omgezet naar Azure OpenAI / Microsoft Foundry:
  - Python: workflow-notebooks van les 08 (`01`–`03`), les 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + bijbehorende `.md`-documentatie, en de dotNET-workflow-notebooks/`.md` van les 08 (`01`–`03`) gebruiken nu `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` met `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** De voormalige `02-semantic-kernel.ipynb` is herschreven met het Microsoft Agent Framework en Azure OpenAI (Responses API) en hernoemd naar `02-python-agent-framework-azure-openai.ipynb`.
- **Gestandaardiseerd op `FoundryChatClient` + `as_agent`.** README-bestanden en notebookcode met verwijzingen naar `AzureAIProjectAgentProvider` zijn gestandaardiseerd op het canonieke patroon dat wordt gebruikt in les 01 en in de eigen voorbeelden van het framework: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` met `provider.as_agent(...)`. Bijgewerkt in de README-bestanden en notebooks van les 02–14 (bijvoorbeeld geheugen in les 13, alle notebooks van les 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Productnamen.** In de Engelstalige inhoud overal hernoemd:
  - "Azure AI Foundry" / "Azure AI Studio" → **Microsoft Foundry**
  - "Azure AI Agent Service" → **Microsoft Foundry Agent Service**
  - (Ongewijzigd: "Azure OpenAI", "Azure AI Search", "Azure AI Inference" en namen van omgevingsvariabelen.)
- **Afhankelijkheden** ([requirements.txt](../../requirements.txt)):
  - `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0` vastgezet.
  - `openai>=1.108.1` vastgezet (minimumversie voor de Responses API).
  - `azure-ai-inference` verwijderd (werd alleen gebruikt door de gemigreerde GitHub Models-voorbeelden).
- **Omgevingsconfiguratie** ([.env.example](../../.env.example)): de GitHub Models-variabelen (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`) verwijderd; `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT` en de optionele `AZURE_OPENAI_API_KEY` toegevoegd; naamgeving bijgewerkt naar Microsoft Foundry.
- **Documentatie** — [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md) en [STUDY_GUIDE.md](./STUDY_GUIDE.md) bijgewerkt voor het bovenstaande (installatie van omgevingsvariabelen, verificatiefragment, provideradvies, naamgeving).

### Verwijderd

- Stappen voor het instellen van GitHub Models en omgevingsvariabelen uit de installatiedocumentatie verwijderd (vervangen door Azure OpenAI / Microsoft Foundry).

### Beveiliging / privacy (opschoning voor openbaar delen)

- Uitvoeringsresultaten van Jupyter-notebooks verwijderd die een echte **Azure-abonnements-ID**, namen van resourcegroepen/resources en een Bing-verbindings-ID bevatten, evenals **lokale bestandspaden en gebruikersnamen** van ontwikkelaars, in:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Gecontroleerd dat er geen API-sleutels, tokens, abonnements-ID's of persoonlijke paden meer voorkomen in de bijgehouden Engelstalige inhoud (de resterende verwijzingen naar `GITHUB_TOKEN` zijn het GitHub Actions-token in workflows en het PAT voor de GitHub MCP-server in de installatie van les 11 — beide legitiem en niet gerelateerd aan GitHub Models).

### Aantekeningen en bekende beperkingen

- **Niet uitgevoerd/gecompileerd.** Dit zijn educatieve voorbeelden die zijn bijgewerkt voor correct gebruik van API's en naamgeving; ze zijn niet uitgevoerd met actieve Azure-resources en de .NET-voorbeelden zijn niet gecompileerd in deze omgeving. Valideer ze met uw eigen Microsoft Foundry-implementatie / Azure OpenAI-implementatie.
- **Modelimplementatie moet de Responses API ondersteunen.** Gebruik een implementatie zoals `gpt-4.1-mini`, `gpt-4.1` of een `gpt-5.x`-model. Oudere modellen ondersteunen de basisfunctionaliteit van Responses, maar niet alle functies.
- **Versie van het agentframework.** De voorbeelden zijn bedoeld voor de nieuwste MAF (`>=1.10.0`). De canonieke aanroep voor het maken van een agent is `client.as_agent(...)`; de API's zijn gevalideerd aan de hand van de gepubliceerde documentatie van het framework en een geïnstalleerde build. Als u een andere versie vastzet, controleer dan of de methoden beschikbaar zijn (`as_agent` versus `create_agent`).
- **Workflow-notebook 04 van les 08** behoudt bewust `AzureAIAgentClient` (van `agent-framework-azure-ai`), omdat het gehoste hulpprogramma's van Microsoft Foundry Agent Service gebruikt (Bing-grounding, code-interpreter); het is al gebaseerd op Responses.
- **Standaardimplementatie voor .NET.** Twee dotNET-workflowvoorbeelden van les 08 hadden eerder een specifiek model hard gecodeerd; ze gebruiken nu standaard `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Als een voorbeeld multimodale/visuele invoer vereist, stelt u `AZURE_OPENAI_DEPLOYMENT` in op een geschikt model.
- **Foundry Local** biedt een OpenAI-compatibel **Chat Completions**-eindpunt en is bedoeld voor lokale ontwikkeling; gebruik Azure OpenAI / Microsoft Foundry voor de volledige functieset van de Responses API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->