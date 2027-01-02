# Wijzigingslogboek

Alle noemenswaardige wijzigingen in de **AI Agents for Beginners** cursus zijn in dit bestand gedocumenteerd.

## [Released] — 2026-12-07

### Toegevoegd

- **Richtlijnen voor aanmelden met een persoonlijk account bij Azure** in [Cursus instellen](./00-course-setup/README.md), met onder meer tenantselectie, optionele tenantvastzetting, toegang tot Foundry-projecten, verificatie van de configuratie en probleemoplossing bij authenticatie.
- **Uitvoerbare voorbeelden van Foundry-promptagents en Copilot-harnassen** in les 02, naast richtlijnen voor het vergelijken van promptagents, gehoste agents en andere typen Microsoft-agents.
- **Optionele externe A2A-afhankelijkheden** in [les 11](./11-agentic-protocols/README.md), losgekoppeld van de standaardinstallatie van de cursus omdat het workflownotebook samenwerking binnen hetzelfde proces demonstreert.
- **Het gelijktijdige reisvoorbeeld in les 08 gecorrigeerd** zodat de planner zelfstandig werkt, elk gestreamd antwoord wordt voorzien van het executor-ID en de handleiding overeenkomt met de fan-out-graaf in het notebook en uitlegt wanneer een sequentiële afhankelijkheid moet worden gebruikt.

### Gewijzigd

- **Het cursusoverzicht en de leerhandleiding vernieuwd** in de hoofd-README en de [Studiegids](./STUDY_GUIDE.md), met verduidelijking van de Foundry-, rechtstreekse Azure OpenAI- en lokale providerpaden en links naar de vereisten voor de lessen.
- **Authenticatie gestandaardiseerd voor notebooks van Python Agent Framework die Foundry gebruiken** met Azure CLI-referenties, optionele tenantselectie en bruikbare controles vooraf. Er zijn geen actieve Azure-instellingen of referenties opgenomen.
- **De standaardpinninversies van SDK-afhankelijkheden bijgewerkt** en de optionele A2A-adapter en SDK afzonderlijk gedocumenteerd in `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **De MCP-server van les 11 gemigreerd naar de MCP SDK 2.x `MCPServer` API**, de rechtstreekse client vernieuwd voor `streamable_http_client`, en de MCP 1.x-afhankelijkhedenset van de Chainlit-demo geïsoleerd. Het protocolvoorbeeld demonstreert voortgang en elicitation zonder verouderde servergestarte sampling- of loggingmeldingen.
- **Richtlijnen voor autorisatie van rooktests gecorrigeerd** zodat voor de workloadidentiteit Foundry Agent Consumer wordt gebruikt in plaats van de Foundry User-rol van de ontwikkelaar.

### Validatie en beperkingen

- De huidige afhankelijkhedensets voor de hoofdmap en de geïsoleerde Chainlit-configuratie zijn succesvol opgelost met `pip install --dry-run`; gepubliceerde pakketindexen bevestigden dat de vastgepinde versies van Agent Framework, Azure en MCP actueel zijn.
- Zes MCP-eventstoretests zijn geslaagd. Een loopback-integratietest met MCP SDK 2.3.0 gaf de tools weer, accepteerde elicitation, voerde alle drie servertools uit en ontving voortgangscallbacks; ook de gelijktijdige reisgraaf slaagde met Agent Framework Core 1.26.0 en lokale testagents.
- Bij eerdere livevalidatie zijn tien kernnotebooks van Python Agent Framework en de promptagent- en harnasvoorbeelden van les 02 getest; vijf gerichte authenticatietests slaagden. Deze validatie dateert van vóór de huidige vernieuwing van afhankelijkheden en bewijst niet dat elk notebook met de huidige vastgepinde versies slaagt.
- Het optionele A2A-paar pakketten slaagde voor afhankelijkheidscontroles en het lokaal aanmaken van clients. Interoperabiliteit met externe A2A-systemen is niet getest.
- Aanmelden met een persoonlijk account, uitvoering van gehoste Foundry-agents, notebookuitvoeringen die Azure gebruiken, de Bing-verbindingsworkflow van les 08 en de implementatie van gehoste agents zijn niet live getest; de workflow van les 08 is met lokale testagents uitgevoerd.
- Er zijn geen actieve projectinstellingen of referenties toegevoegd en de vertaalbestanden zijn niet gewijzigd.

## [Released] — 2026-12-02

### Toegevoegd

- **Overzicht van Microsoft-agenttypen** in [les 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): vergelijkingstabellen voor declaratieve Microsoft 365 Copilot-agents met/een aangepaste engine en prompt-, spraakgestuurde prompt- en gehoste agents van Microsoft Foundry; de Microsoft Copilot-harnas (preview) runtime-richtlijnen; een keuzehulp en drie controlevragen.
- **Kruisverwijzingen** tussen [les 01](./01-intro-to-ai-agents/README.md), [les 14](./14-microsoft-agent-framework/README.md), en [les 16](./16-deploying-scalable-agents/README.md), plus links naar contextengineering en geheugen in lessen 12 en 13.

### Gewijzigd

- **Richtlijnen voor services in les 02** gebruiken nu Microsoft Foundry Agent Service (voorheen Azure AI Agent Service), schrappen de algemene vermelding dat alles in openbare preview is en onderscheiden de V2-stack van de cursus van verouderde thread/run-SDK-voorbeelden; er zijn links naar actuele documentatie toegevoegd.
- **Richtlijnen voor hosting in les 16** maken nu onderscheid tussen het zelf beheren van orkestratie in een gehoste agent en door Foundry beheerde orkestratie in een promptagent. De preview van het Microsoft Copilot-harnas wordt niet aanbevolen voor productieworkloads.
- **Correcties op basis van actuele bronnen** bevelen Work IQ Dev Tools aan als de professionele codegerichte aanpak voor ondersteunde scenario's met declaratieve Microsoft 365-agents, en vermelden de optie in Copilot Studio om vanuit een agent met een standaardharnas een agent met harnasondersteuning te maken.

### Opmerkingen en bekende beperkingen

- Declaratieve Foundry-workflows in preview (preview) is buiten gebruik gesteld op **1 december 2026**; ; het overzicht verwijst naar codegebaseerde orkestratie met Microsoft Agent Framework en migratierichtlijnen.
- Bronnen gecontroleerd op **2 december 2026**. Codevoorbeelden, notebooks, afhankelijkheden en CI zijn ongewijzigd. Vertalingen en vertaalde afbeeldingen worden na samenvoeging overgelaten aan Co-op Translator.

## [Released] — 2026-07-14

Met deze release stapt de cursus af van twee pas verouderd verklaarde modellen, worden de resterende lesnotebooks gemigreerd naar de stabiele Microsoft Agent Framework-API en worden de Python-notebooks gevalideerd aan de hand van een live Microsoft Foundry-implementatie.

### Gewijzigd

- **Overgestapt van verouderde modellen (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Zowel `gpt-4.1` als `gpt-4.1-mini` zijn nu verouderd (gepubliceerde buitengebruikstellingsdatum **14 oktober 2026**). Alle verwijzingen in de cursus zijn vervangen (documentatie, `.env.example`, Python-/.NET-notebooks en -voorbeelden) door de niet-verouderde `gpt-5-mini`. Het modelrouteringsvoorbeeld in les 16 behoudt een klein/groot contrast met behulp van `gpt-5-nano` (klein) en `gpt-5-mini` (groot). Bestanden van derden die zijn opgenomen ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), historische tekst over GitHub Models en de `azure-openai-to-responses` mogelijkheidsnotities van de skill zijn bewust ongewijzigd gelaten.
- **Overdrachtsnotebook van les 14 gemigreerd naar de stabiele API.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) gebruikt nu `agent_framework.orchestrations.HandoffBuilder` met streaming op basis van `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`en `FoundryChatClient` (ter vervanging van de verwijderde symbolen van vóór versie 1.0 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` symbolen).
- **Human-in-the-loop-notebook van les 14 gemigreerd naar de stabiele API.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) pauzeert nu via `ctx.request_info(...)` + `@response_handler` (ter vervanging van de verwijderde `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), bouwt met `WorkflowBuilder(start_executor=..., output_executors=[...])`, stuurt gestructureerde uitvoer aan via `default_options={"response_format": ...}`en gebruikt een gescript antwoord zodat het notebook zonder toezicht kan worden uitgevoerd (zonder blokkering `input()`).
- **Omgevingsconfiguratie** ([.env.example](../../.env.example)): de namen van modelimplementaties gewijzigd in `gpt-5-mini`; toegevoegd `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (routering in les 16) en het eerder ontbrekende `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (browsergebruik in les 15).
- **Afhankelijkheden** ([requirements.txt](../../requirements.txt)): vastgepind `agent-framework`, `agent-framework-foundry`, en `agent-framework-openai` op `~=1.10.0` voor een consistente, gevalideerde set (1.11.0 bevat experimentele, ingrijpende wijzigingen in de interfaces die deze lessen gebruiken).

### Opmerkingen en bekende beperkingen

- **Gevalideerd met live Microsoft Foundry.** De Python-notebooks zijn zonder interface uitgevoerd met `nbconvert` tegen een Microsoft Foundry-project met behulp van `gpt-5-mini` (en `gpt-5-nano` voor de routering in les 16). Implementeer gelijkwaardige, niet-verouderde modellen in je eigen project; de notebooks lezen de naam van de implementatie uit `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Voor sommige lessen zijn nog extra resources nodig.** Voor les 05 is Azure AI Search nodig; voor de Bing-groundingworkflow van les 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) zijn een Bing-verbinding en gehoste tools van Microsoft Foundry Agent Service nodig; les 13 (Cognee) en les 17 (Foundry Local) hebben hun eigen runtimes nodig.

## [Released] — 2026-07-13

Deze release voegt twee nieuwe lessen toe die het implementatietraject afronden — agents opschalen met Microsoft Foundry en terugbrengen tot één werkstation — plus een rooktestpipeline, vernieuwde cursusnavigatie, nieuwe leervaardigheden en bijgewerkte huisstijl.

### Toegevoegd

- **Les 16 — Schaalbare agents implementeren met Microsoft Foundry.** Nieuwe les [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) en uitvoerbaar notebook [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) voor het bouwen van een productieklare klantenserviceagent (tools, RAG, geheugen, modelroutering, caching van antwoorden, menselijke goedkeuring, een evaluatiepoort en OpenTelemetry-tracering), met Mermaid-diagrammen voor/implementatie/en runtime, een controlevraag, een opdracht en een uitdaging.
- **Les 17 — Lokale AI-agents maken met Foundry Local en Qwen.** Nieuwe les [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) en notebook [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) voor het bouwen van een volledig lokaal draaiende technische assistent (Qwen-functieaanroepen via Foundry Local, afgeschermde bestandstools, lokale RAG met Chroma, optionele lokale MCP), met diagrammen voor uitsluitend lokaal gebruik / lokale RAG / en toolaanroepen, een controlevraag, een opdracht en een uitdaging.
- **Rooktestpipeline.** Nieuwe [AI-rooktest](https://github.com/marketplace/actions/ai-smoke-test) workflow [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) plus catalogi per les onder [tests/](./tests/README.md) voor de implementeerbare agents in lessen 01, 04, 05 en 16, met een index-README die elke catalogus koppelt aan de bijbehorende les en gehoste agent. Les 16 krijgt een sectie 'Een geïmplementeerde agent valideren met rooktests'; lessen 01/04/en 05 krijgen een optionele verwijzing naar rooktests.
- **Leervaardigheden.** Nieuwe Agent Skills onder `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (met de richtlijnen van les 16 en 17), en [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (voor het valideren van de notebookvoorbeelden aan de hand van een live Microsoft Foundry / Azure OpenAI-configuratie).
- **Runner voor notebookvalidatie.** Nieuwe [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) die elk Python-notebook zonder interface uitvoert met `nbconvert` en een PASS-/FAIL-matrix weergeeft (plus `results.json`). Detecteert automatisch de hoofdmap van de repository en Python, en sluit standaard notebooks uit die niet bij de cursus horen (`.venv`, `site-packages`, `translations`, evenals assets van sjablonen voor skills) en `.NET` notebooks, en ondersteunt `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, en `-Python`.
- **Cursusnavigatie.** Toegevoegd: links naar de vorige/en volgende les voor lessen 11–15 (die eerder ontbraken) zodat de hele cursus in beide richtingen van 00 tot en met 18 doorloopt.
- **Nieuwe miniaturen.** Miniaturen voor lessen 16 en 17, plus een vernieuwde sociale afbeelding voor de repository [afbeeldingen/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (die nu de twee nieuwe lessen aankondigt en de `aka.ms/ai-agents-beginners` URL).
- **Afhankelijkheden** ([requirements.txt](../../requirements.txt)): toegevoegd `foundry-local-sdk` en `chromadb` voor les 17.

### Gewijzigd

- **De hoofd- [README.md](./README.md)** : in de lestabel verwijzen lessen 16 en 17 nu naar hun inhoud (eerder aangeduid als 'Binnenkort beschikbaar'); de afbeelding van de repository is vernieuwd naar `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: lessen 16 en 17 toegevoegd aan de les-voor-lesgids en leertrajecten, plus een sectie 'Geïmplementeerde agents valideren met rooktests'.
- **[AGENTS.md](./AGENTS.md)**: het aantal lessen bijgewerkt/beschrijving (00–18), een sectie over validatie met rooktests toegevoegd en voorbeelden voor het benoemen van samples voor les 16/en 17 toegevoegd.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "'Vorige les' verwijst nu naar les 17 (was les 15), waarmee de reeks compleet is.
- **Modelverwijzingen gestandaardiseerd naar niet-verouderde modellen.** Alle `gpt-4o` / `gpt-4o-mini` verwijzingen in de cursus (documentatie, `.env.example`, Python/.NET-notebooks en voorbeelden) door `gpt-4.1-mini` — `gpt-4o` (alle versies) wordt in 2026 uitgefaseerd. Het modelrouteringsvoorbeeld in les 16 behoudt een klein/groot contrast met `gpt-4.1-mini` (klein) en `gpt-4.1` (groot). Python-notebooks selecteren het model nu op basis van omgevingsvariabelen (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) in plaats van een modelnaam hard te coderen.

### Aantekeningen en bekende beperkingen

- **Autorisatie testen.** Configureer de Azure OIDC-geheimen (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) en wijs de workloadidentiteit de rol **Foundry Agent Consumer** toe aan elke doelagent, of op projectniveau wanneer meerdere agents worden getest. De workflowidentiteit heeft de rol van de ontwikkelaar **Foundry User** niet nodig. Zie de [README voor/tests](./tests/README.md).
- **Les 17 is alleen lokaal.** Deze les heeft geen Foundry Responses-eindpunt, dus de smoke-testactie is niet van toepassing; valideer de les door het notebook op uw werkstation uit te voeren.

## [Released] — 2026-07-06

Deze release migreert de cursus naar de **Azure OpenAI Responses API**, standaardiseert de productnaamgeving op **Microsoft Foundry** en het **Microsoft Agent Framework (MAF)**, faseert GitHub Models uit, werkt SDK-versies bij en voegt nieuwe inhoud toe over lokale modellen en het hosten van andere frameworks op Foundry.

### Toegevoegd

- **Migratievaardigheid** — De [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (geïnstalleerd uit [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) in `.agents/skills/`, inclusief de referenties en het scannerscript.
- **Foundry Local (modellen op het apparaat uitvoeren)** — Nieuwe sectie "Alternatieve provider: Foundry Local" in [00-course-setup/README.md](./00-course-setup/README.md) over de installatie (`winget` / `brew`), `foundry model run`, de `foundry-local-sdk`en de koppeling `FoundryLocalManager` met Microsoft Agent Framework via `OpenAIChatClient`.
- **LangChain-agenten hosten / LangGraph-agenten op Microsoft Foundry** — Nieuwe sectie in [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) plus een uitvoerbaar voorbeeld [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) met behulp van `langchain-azure-ai[hosting]` en het `ResponsesHostServer` (de `/responses` protocol), gebaseerd op [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Nieuwe sectie "Praktijkvoorbeeld: Microsoft Project Opal" in [15-browser-use/README.md](./15-browser-use/README.md) waarin Opal wordt gepresenteerd als een enterprise-agent voor computergebruik en wordt gekoppeld aan cursusconcepten (menselijke tussenkomst, vertrouwen/beveiliging, planning, Skills).
- **Tweede Python-voorbeeld voor les 02** — Toegevoegd [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (zie "Gewijzigd" — gemigreerd vanuit het voormalige Semantic Kernel-notebook) en toegevoegd aan de README van de les.
- **Modellen en providers** sectie toegevoegd aan [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Gewijzigd

- **Chat Completions → Responses API (Python).** Voorbeelden die het model rechtstreeks aanriepen, zijn gemigreerd van Chat Completions naar de Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), met gebruik van de `OpenAI` client met het stabiele Azure OpenAI `/openai/v1/` eindpunt (geen `api_version`). De aangepaste voorbeelden zijn onder andere:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — de volledige uitleg over het aanroepen van functies (het toolschema afgevlakt naar de Responses-indeling, toolresultaten teruggegeven als `function_call_output`, `max_output_tokens`, enz.).
- **GitHub Models → Azure OpenAI.** GitHub Models is verouderd (en wordt uitgefaseerd in **juli 2026**) en ondersteunt de Responses API niet. Alle codepaden voor GitHub Models zijn omgezet naar Azure OpenAI / Microsoft Foundry in Python- en .NET-voorbeelden:
  - Python: workflow-notebooks van les 08 (`01`–`03`), les 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + bijbehorende `.md` documentatie en de dotNET-workflow-notebooks van les 08/`.md` (`01`–`03`) gebruiken nu `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` met `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** De voormalige `02-semantic-kernel.ipynb` is herschreven voor Microsoft Agent Framework met Azure OpenAI (Responses API) en hernoemd naar `02-python-agent-framework-azure-openai.ipynb`.
- **Gestandaardiseerd op `FoundryChatClient` + `as_agent`.** README- en notebookcode waarin werd verwezen naar `AzureAIProjectAgentProvider` is gestandaardiseerd naar het canonieke patroon uit les 01 en de eigen voorbeelden van het framework: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` met `provider.as_agent(...)`. Bijgewerkt in de README's en notebooks van les 02–14 (bijvoorbeeld het geheugen in les 13 en alle notebooks van les 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Productnaamgeving.** Overal in de Engelse inhoud hernoemd:
  - "Azure AI Foundry" / "Azure AI Studio" → **Microsoft Foundry**
  - "Azure AI Agent Service" → **Microsoft Foundry Agent Service**
  - (Ongewijzigd: "Azure OpenAI", "Azure AI Search", "Azure AI Inference" en namen van omgevingsvariabelen.)
- **Afhankelijkheden** ([requirements.txt](../../requirements.txt)):
  - Vastgezette versie `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Vastgezette versie `openai>=1.108.1` (minimum voor de Responses API).
  - Verwijderd `azure-ai-inference` (werd alleen gebruikt door de gemigreerde voorbeelden voor GitHub Models).
- **Omgevingsconfiguratie** ([.env.example](../../.env.example)): GitHub Models-variabelen verwijderd (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); toegevoegd `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`en optioneel `AZURE_OPENAI_API_KEY`; naamgeving bijgewerkt naar Microsoft Foundry.
- **Documentatie** — Bijgewerkt [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)en [STUDY_GUIDE.md](./STUDY_GUIDE.md) voor het bovenstaande (omgevingsvariabelen voor de installatie, verificatiefragment, providerrichtlijnen en naamgeving).

### Verwijderd

- De onboardingstappen en omgevingsvariabelen voor GitHub Models zijn verwijderd uit de installatiedocumentatie (vervangen door Azure OpenAI / Microsoft Foundry).

### Beveiliging / Privacy (opschoning van openbaar gedeelde inhoud)

- Jupyter-notebookuitvoer verwijderd waarin een echte **Azure-abonnements-ID**, resourcegroep- / resource-ID's en Bing-verbindings-ID uitlekten, evenals ontwikkelaars- **lokale bestandspaden en gebruikersnamen**, in:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Gecontroleerd en bevestigd dat er geen API-sleutels, tokens, abonnements-ID's of persoonlijke paden zijn achtergebleven in de gevolgde Engelse inhoud (De `GITHUB_TOKEN` resterende verwijzingen betreffen het GitHub Actions-token in workflows en het PAT voor de GitHub MCP-server in de installatie van les 11 — beide zijn legitiem en niet gerelateerd aan GitHub Models).

### Aantekeningen en bekende beperkingen

- **Niet uitgevoerd/gecompileerd.** Dit zijn educatieve voorbeelden die zijn bijgewerkt voor correcte API-/naamgeving; ze zijn niet uitgevoerd met actieve Azure-resources en de .NET-voorbeelden zijn in deze omgeving niet gecompileerd. Valideer ze met uw eigen Microsoft Foundry / Azure OpenAI-implementatie.
- **De modelimplementatie moet de Responses API ondersteunen.** Gebruik een implementatie zoals `gpt-4.1-mini`, `gpt-4.1`, of een `gpt-5.x` model. Oudere modellen ondersteunen de basisfunctionaliteit van Responses, maar niet alle functies.
- **Versie van het agentframework.** De voorbeelden zijn bedoeld voor de nieuwste MAF (`>=1.10.0`). De canonieke aanroep voor het maken van een agent is `client.as_agent(...)`; API's zijn gecontroleerd aan de hand van de gepubliceerde documentatie van het framework en een geïnstalleerde build. Als u een andere versie vastzet, controleer dan of de methoden beschikbaar zijn (`as_agent` tegenover `create_agent`).
- **Workflow-notebook 04 van les 08** behoudt bewust `AzureAIAgentClient` (van `agent-framework-azure-ai`) omdat het gehoste tools van Microsoft Foundry Agent Service gebruikt (Bing-grounding, code-interpreter); dit notebook is al gebaseerd op Responses.
- **.Standaardimplementatie voor .NET.** Twee .NET-workflowvoorbeelden van les 08 hadden eerder een specifiek model hard gecodeerd; ze gebruiken nu standaard `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Als een voorbeeld multimodale/visie-invoer gebruikt, stel dan `AZURE_OPENAI_DEPLOYMENT` in op een geschikt model.
- **Foundry Local** biedt een OpenAI-compatibel **Chat Completions-** eindpunt en is bedoeld voor lokale ontwikkeling; gebruik Azure OpenAI / Microsoft Foundry voor de volledige functionaliteit van de Responses API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->