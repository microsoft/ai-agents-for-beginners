# Wijzigingslogboek

Alle belangrijke wijzigingen in de cursus **AI Agents voor Beginners** worden in dit bestand gedocumenteerd.

## [Uitgebracht] — 2026-12-02

### Toegevoegd

- **Overzicht Microsoft-agenttypes** in [Les 02](./02-explore-agentic-frameworks/README.md#microsoft-agenttypes-in-één-oogopslag): vergelijkingstabellen voor Microsoft 365 Copilot declaratieve/aangepaste engine agenten en Microsoft Foundry prompt-, spraakgestuurde prompt- en gehoste agenten; Microsoft Copilot harness (preview) runtime begeleiding; een keuzehulp en drie kenniscontrolevragen.
- **Kruisverwijzingen** vanuit [Les 01](./01-intro-to-ai-agents/README.md), [Les 14](./14-microsoft-agent-framework/README.md), en [Les 16](./16-deploying-scalable-agents/README.md), plus links naar contextengineering en geheugen in lessen 12 en 13.

### Gewijzigd

- **Les 02 service begeleiding** gebruikt nu Microsoft Foundry Agent Service (voorheen Azure AI Agent Service), verwijdert de algemene public-preview verklaring, maakt onderscheid tussen de V2-stack van de cursus en legacy thread/run SDK voorbeelden, en linkt naar actuele documentatie.
- **Les 16 hosting begeleiding** maakt nu onderscheid tussen eigendom van orkestratie in een gehoste agent en orkestratie beheerd door Foundry in een prompt agent. De Microsoft Copilot harness preview wordt niet aanbevolen voor productieomgevingen.
- **Correcties van huidige bronnen** omvatten Work IQ Dev Tools als aanbevolen pro-code pad voor ondersteunde Microsoft 365 declaratieve agent scenario’s en de optie van Copilot Studio om een met harness aangedreven agent te creëren vanuit een standaard harness agent.

### Opmerkingen en bekende beperkingen

- Foundry declaratieve workflows (preview) buiten gebruik gesteld op **1 december 2026**; het overzicht verwijst naar Microsoft Agent Framework code-gebaseerde orkestratie en migratie begeleiding.
- Bronnen gecontroleerd op **2 december 2026**. Codevoorbeelden, notebooks, afhankelijkheden en CI zijn ongewijzigd. Vertalingen en vertaalde afbeeldingen worden aan Co-op Translator overgelaten na samenvoeging.

## [Uitgebracht] — 2026-07-14

Deze uitgave verplaatst de cursus van twee recent uitgefaseerde modellen, migreert de resterende les-notebooks naar de stabiele Microsoft Agent Framework API, en valideert de Python notebooks tegen een live Microsoft Foundry deployment.

### Gewijzigd

- **Overgestapt van uitgefaseerde modellen (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Zowel `gpt-4.1` als `gpt-4.1-mini` zijn nu uitgefaseerd (gepubliceerde uitfasedatum **14 oktober 2026**). Vervangen elke verwijzing in de cursus (docs, `.env.example`, Python/.NET notebooks en voorbeelden) door het niet-uitgefaseerde `gpt-5-mini`. Les 16's model-routeringsvoorbeeld behoudt een klein/groot contrast met `gpt-5-nano` (klein) en `gpt-5-mini` (groot). Derden-bestanden ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), historische GitHub Models tekst, en de capaciteitsnotities van `azure-openai-to-responses` skill zijn bewust ongewijzigd gelaten.
- **Les 14 overdrachtsnotebook gemigreerd naar de stabiele API.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) maakt nu gebruik van `agent_framework.orchestrations.HandoffBuilder` met `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, op `event.type` gebaseerde streaming, en `FoundryChatClient` (ter vervanging van de verwijderde pre-1.0 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` symbolen).
- **Les 14 human-in-the-loop notebook gemigreerd naar de stabiele API.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) pauzeert nu via `ctx.request_info(...)` + `@response_handler` (ter vervanging van de verwijderde `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), bouwt op met `WorkflowBuilder(start_executor=..., output_executors=[...])`, stuurt gestructureerde output door middel van `default_options={"response_format": ...}`, en gebruikt een gescripte antwoord zodat de notebook ongehinderd kan draaien (geen blokkering door `input()`).
- **Omgevingsconfiguratie** ([.env.example](../../.env.example)): gewijzigd de model deployment namen naar `gpt-5-mini`; toegevoegd `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (Les 16 routering) en de eerder missende `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (Les 15 browser-use).
- **Afhankelijkheden** ([requirements.txt](../../requirements.txt)): gefixeerd `agent-framework`, `agent-framework-foundry`, en `agent-framework-openai` op `~=1.10.0` voor een zelf-consistente, gevalideerde set (1.11.0 bevat experimentele breaking changes aan de oppervlakken die deze lessen gebruiken).

### Opmerkingen en bekende beperkingen

- **Gevalideerd tegen live Microsoft Foundry.** De Python notebooks zijn headless uitgevoerd met `nbconvert` tegen een Microsoft Foundry project gebruikmakend van `gpt-5-mini` (en `gpt-5-nano` voor Les 16 routering). Implementeer equivalent niet-uitgefaseerde modellen in je eigen project; de notebooks lezen de deployment naam uit `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Nog steeds extra resources vereist voor sommige lessen.** Les 05 heeft Azure AI Search nodig; de Les 08 Bing-grondslag workflow (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) heeft een Bing verbinding en Microsoft Foundry Agent Service gehoste tools nodig; Les 13 (Cognee) en Les 17 (Foundry Local) hebben hun eigen runtimes.

## [Uitgebracht] — 2026-07-13

Deze release voegt twee nieuwe lessen toe die de implementatie-boog voltooien — het opschalen van agenten tot Microsoft Foundry en het afschalen tot een enkele werkplek — plus een rooktest-pijplijn, vernieuwde cursusnavigatie, nieuwe vaardigheden voor leerlinge, en bijgewerkte branding.

### Toegevoegd

- **Les 16 - Schaalbare agenten implementeren met Microsoft Foundry.** Nieuwe les [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) en uitvoerbare notebook [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) bouwen een productieklantondersteuning agent (tools, RAG, geheugen, modelroutering, responscaching, menselijke goedkeuring, een evaluatiepoort, en OpenTelemetry-tracing), met ontwikkel-/implementatie-/runtime Mermaid diagrammen, een kenniscontrole, een opdracht, en een uitdaging.
- **Les 17 - Lokale AI-agenten maken met Foundry Local en Qwen.** Nieuwe les [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) en notebook [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) bouwen een volledig op apparaat gebaseerde engineering assistent (Qwen functieoproepen via Foundry Local, gesandboxte bestandstools, lokale RAG met Chroma, optionele lokale MCP), met lokale-only / lokale-RAG / tool-oproep diagrammen, een kenniscontrole, een opdracht, en een uitdaging.
- **Rooktest-pijplijn.** Nieuwe [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) workflow [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) plus per-les catalogi onder [tests/](./tests/README.md) voor de deploybare agenten in Lessen 01, 04, 05, en 16, met een index README die elke catalogus aan zijn les en gehoste agent naam koppelt. Les 16 krijgt een "Een Geïmplementeerde Agent Valideren met Rooktests" sectie; Lessen 01/04/05 krijgen een optionele rooktest verwijzing.
- **Leerling-vaardigheden.** Nieuwe Agent Skills onder `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (verpakt de begeleiding van Les 16 en 17), en [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (hoe de notebookvoorbeelden te valideren tegen een live Microsoft Foundry / Azure OpenAI setup).
- **Notebook validatie-runner.** Nieuwe [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) die elke Python notebook headless uitvoert met `nbconvert` en een PASS/FAIL matrix afdrukt (plus `results.json`). Detecteert automatisch de repo-root en Python, sluit standaard niet-cursus notebooks uit (`.venv`, `site-packages`, `translations`, vaardigheid templates) en `.NET` notebooks, en ondersteunt `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, en `-Python`.
- **Cursusnavigatie.** Toegevoegd Vorige/Volgende les links aan Lessen 11–15 (voorheen ontbraken) zodat de hele cursus keten 00 → 18 in beide richtingen vormt.
- **Nieuwe miniaturen.** Les miniaturen voor Lessen 16 en 17, plus een vernieuwde repository sociale afbeelding [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (nu reclame makend voor de twee nieuwe lessen en de `aka.ms/ai-agents-beginners` URL).
- **Afhankelijkheden** ([requirements.txt](../../requirements.txt)): toegevoegd `foundry-local-sdk` en `chromadb` voor Les 17.

### Gewijzigd

- **Hoofd [README.md](./README.md)** lestabel: Lessen 16 en 17 linken nu naar hun content (voorheen "Binnenkort beschikbaar"); repository-afbeelding verhoogd naar `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: toegevoegd Lessen 16 en 17 aan de les-voor-les gids en leerpaden, en een sectie "Geïmplementeerde Agenten Valideren met Rooktests".
- **[AGENTS.md](./AGENTS.md)**: bijgewerkt lesaantal/beschrijving (00–18), toegevoegd een rooktest-validatie sectie, en toegevoegd voorbeeldnamen voor lessen 16/17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "Vorige Les" verwijst nu naar Les 17 (was Les 15), waarmee de keten wordt gesloten.
- **Gestandaardiseerde modelverwijzingen op niet-uitgefaseerde modellen.** Alle `gpt-4o` / `gpt-4o-mini` verwijzingen in de cursus (docs, `.env.example`, Python/.NET notebooks en voorbeelden) vervangen door `gpt-4.1-mini` — `gpt-4o` (alle versies) wordt in 2026 uitgefaseerd. Les 16's model-routeringsvoorbeeld behoudt een klein/groot contrast met `gpt-4.1-mini` (klein) en `gpt-4.1` (groot). Python-notebooks selecteren nu het model uit omgevingsvariabelen (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) in plaats van een modelnaam hard te coderen.

### Opmerkingen en bekende beperkingen

- **Niet uitgevoerd tegen live Azure.** De nieuwe lessen notebooks zijn educatieve voorbeelden; voer ze uit en valideer ze tegen je eigen Microsoft Foundry / Foundry Local setup. De rooktest workflow vereist dat je de lesagent implementeert en configureert met Azure OIDC geheime gegevens (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) met de **Azure AI User** rol op Foundry projectniveau.
- **Les 17 is alleen lokaal.** Het heeft geen Foundry Responses eindpunt, dus de rooktest actie is niet van toepassing; valideer het door de notebook op je werkplek uit te voeren.

## [Uitgebracht] — 2026-07-06

Deze release migreert de cursus naar de **Azure OpenAI Responses API**, standaardiseert productnamen op **Microsoft Foundry** en de **Microsoft Agent Framework (MAF)**, retireert GitHub Models, werkt SDK versies bij, en voegt nieuwe inhoud toe over lokale modellen en het hosten van andere frameworks op Foundry.

### Toegevoegd

- **Migratievaardigheid** — Geïnstalleerd de [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (van [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) onder `.agents/skills/`, inclusief verwijzingen en scanner script.
- **Foundry Local (modellen op apparaat draaien)** — Nieuwe sectie "Alternatieve provider: Foundry Local" in [00-course-setup/README.md](./00-course-setup/README.md) met installatie (`winget` / `brew`), `foundry model run`, de `foundry-local-sdk`, en het aansluiten van `FoundryLocalManager` op het Microsoft Agent Framework via `OpenAIChatClient`.
- **LangChain / LangGraph agenten hosten op Microsoft Foundry** — Nieuwe sectie in [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) plus uitvoerbaar voorbeeld [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) met `langchain-azure-ai[hosting]` en `ResponsesHostServer` (het `/responses` protocol), gebaseerd op [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Nieuwe sectie "Reëel Voorbeeld: Microsoft Project Opal" in [15-browser-use/README.md](./15-browser-use/README.md) die Opal positioneert als een enterprise computergebruik agent en het koppelt aan cursusconcepten (human-in-the-loop, vertrouwen/beveiliging, planning, vaardigheden).
- **Tweede Les 02 Python voorbeeld** — Toegevoegd [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (zie "Gewijzigd" — gemigreerd van het voormalige Semantic Kernel-notebook) en gekoppeld in de les README.
- Sectie **Modellen en Providers** toegevoegd aan [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Gewijzigd

- **Chat Completions → Responses API (Python).** Voorbeelden die het model direct aanriepen zijn gemigreerd van Chat Completions naar de Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), met gebruik van de `OpenAI` client tegen de stabiele Azure OpenAI `/openai/v1/` endpoint (geen `api_version`). Getroffen voorbeelden omvatten:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — de volledige walkthrough van functie-aanroepen (tool-schema afgevlakt naar het Responses-formaat, toolresultaten geretourneerd als `function_call_output`, `max_output_tokens`, enz.).
- **GitHub Modellen → Azure OpenAI.** GitHub Modellen is verouderd (uitfasering **juli 2026**) en ondersteunt de Responses API niet. Alle GitHub Modellen codepaden zijn geconverteerd naar Azure OpenAI / Microsoft Foundry over Python en .NET voorbeelden:
  - Python: workflow-notebooks van Les 08 (`01`–`03`), Les 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + begeleidende `.md` documenten, en de Les 08 dotNET workflow-notebooks/`.md` (`01`–`03`) gebruiken nu `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` met `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Het voormalige `02-semantic-kernel.ipynb` is herschreven om het Microsoft Agent Framework met Azure OpenAI (Responses API) te gebruiken en hernoemd naar `02-python-agent-framework-azure-openai.ipynb`.
- **Gestandaardiseerd op `FoundryChatClient` + `as_agent`.** README en notebook-code die verwezen naar `AzureAIProjectAgentProvider` zijn gestandaardiseerd op het canonieke patroon gebruikt door Les 01 en de eigen voorbeelden van het framework: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` met `provider.as_agent(...)`. Bijgewerkt in de Les 02–14 READMEs en notebooks (bijv. geheugen van Les 13, alle notebooks van Les 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Productnamen.** Doorheen de Engelse inhoud hernoemd:
  - "Azure AI Foundry" / "Azure AI Studio" → **Microsoft Foundry**
  - "Azure AI Agent Service" → **Microsoft Foundry Agent Service**
  - (Onveranderd: "Azure OpenAI", "Azure AI Search", "Azure AI Inference" en namen van omgevingsvariabelen.)
- **Afhankelijkheden** ([requirements.txt](../../requirements.txt)):
  - Vastgezet `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Vastgezet `openai>=1.108.1` (minimaal voor de Responses API).
  - Verwijderd `azure-ai-inference` (werd alleen gebruikt door de gemigreerde GitHub Modellen voorbeelden).
- **Omgevingsconfiguratie** ([.env.example](../../.env.example)): verwijderde de GitHub Modellen variabelen (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); toegevoegd `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`, en optioneel `AZURE_OPENAI_API_KEY`; bijgewerkte naamgeving naar Microsoft Foundry.
- **Documentatie** — Bijgewerkt [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md), en [STUDY_GUIDE.md](./STUDY_GUIDE.md) voor het bovenstaande (env-vars instellen, verificatiesnippet, provider-richtlijnen, naamgeving).

### Verwijderd

- GitHub Modellen onboarding-stappen en omgevingsvariabelen uit de setup-documentatie (verouderd door Azure OpenAI / Microsoft Foundry).

### Beveiliging / Privacy (opschoning openbare deling)

- Verwijderde Jupyter notebook uitvoerresultaten die een echte **Azure abonnement-ID**, resourcegroep / resourcenamen, en Bing-verbinding ID, plus ontwikkelaar **lokale bestandspaden en gebruikersnamen** leken te bevatten, in:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Gecontroleerd dat geen API-sleutels, tokens, abonnements-ID's of persoonlijke paden meer aanwezig zijn in de getrackte Engelse inhoud (de resterende `GITHUB_TOKEN` verwijzingen zijn de GitHub Actions token in workflows en de GitHub MCP server PAT in Les 11 setup — beide legitiem en niet gerelateerd aan GitHub Modellen).

### Notities en bekende beperkingen

- **Niet uitgevoerd/gecompileerd.** Dit zijn educatieve voorbeelden bijgewerkt voor API/naamgevingscorrectheid; ze zijn niet uitgevoerd tegen live Azure-resources, en de .NET voorbeelden zijn niet gecompileerd in deze omgeving. Valideer met uw eigen Microsoft Foundry / Azure OpenAI implementatie.
- **Modelimplementatie moet de Responses API ondersteunen.** Gebruik een implementatie zoals `gpt-4.1-mini`, `gpt-4.1`, of een `gpt-5.x` model. Oudere modellen ondersteunen de kernfuncties van Responses maar niet elke functie.
- **Agent-framework versie.** De voorbeelden zijn gericht op de nieuwste MAF (`>=1.10.0`). De canonieke agent-creatie-aanroep is `client.as_agent(...)`; API's zijn gevalideerd tegenover de gepubliceerde documentatie van het framework en een geïnstalleerde build. Als u een andere versie gebruikt, bevestig de beschikbaarheid van methoden (`as_agent` vs `create_agent`).
- **Lesson 08 workflow notebook 04** houdt bewust `AzureAIAgentClient` (van `agent-framework-azure-ai`) omdat het Microsoft Foundry Agent Service gehoste tools gebruikt (Bing grounding, code-interpreter); het is al op Responses gebaseerd.
- **.NET standaardimplementatie.** Twee Les 08 dotNET workflow-voorbeelden hadden eerder een specifiek model hardgecodeerd; ze gebruiken nu standaard `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Als een voorbeeld multimodale/vision-input vereist, stel `AZURE_OPENAI_DEPLOYMENT` in op een geschikt model.
- **Foundry Local** biedt een OpenAI-compatibele **Chat Completions** endpoint en is bedoeld voor lokale ontwikkeling; gebruik Azure OpenAI / Microsoft Foundry voor de volledige Responses API functionaliteit.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->