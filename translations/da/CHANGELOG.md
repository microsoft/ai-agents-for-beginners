# Ændringslog

Alle bemærkelsesværdige ændringer i **AI Agents for Beginners** kurset dokumenteres i denne fil.

## [Released] — 2026-12-07

### Tilføjet

- **Vejledning til Azure-logon med personlig konto** i [Kursusopsætning](./00-course-setup/README.md), herunder valg af tenant, valgfri fastlåsning af tenant, adgang til Foundry-projekter, bekræftelse af opsætning og fejlfinding af godkendelse.
- **Kørbare eksempler på Foundry-promptagenter og Copilot-harness** i lektion 02 sammen med vejledning, der sammenligner prompt-, hostede og andre Microsoft-agenttyper.
- **Valgfrie eksterne A2A-afhængigheder** i [lektion 11](./11-agentic-protocols/README.md), adskilt fra standardinstallationen af kurset, fordi arbejdsprocesnotesbogen demonstrerer samarbejde i processen.
- **Rettet det samtidige rejseeksempel i lektion 08** så planlæggeren fungerer uafhængigt, hvert streamede svar mærkes med dets executor-id, og vejledningen stemmer overens med notesbogens fan-out-graf og forklarer, hvornår en sekventiel afhængighed skal bruges.

### Ændret

- **Opdateret kursusoversigt og læringsvejledning** i hoved-README-filen og [studievejledningen](./STUDY_GUIDE.md), med præcisering af Foundry-, direkte Azure OpenAI- og lokale udbyderforløb samt links til forudsætninger for lektionerne.
- **Standardiseret godkendelse for Python-notesbøger med Python Agent Framework, der bruger Foundry** til Azure CLI-legitimationsoplysninger med valgfri tenantmålretning og nyttige kontroller før kørsel. Ingen aktive Azure-indstillinger eller legitimationsoplysninger er inkluderet.
- **Opdateret standardfastlåsning af SDK-afhængigheder** og dokumenteret den valgfrie A2A-adapter og SDK separat i `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Overført MCP-serveren i lektion 11 til MCP SDK 2.x `MCPServer` API**, opdateret dens direkte klient til `streamable_http_client`, og isoleret MCP-afhængighedssættet til Chainlit-demoen til MCP 1.x. Protokoleksemplet demonstrerer status og anmodning om oplysninger uden forældede serverinitierede sampling- eller logmeddelelser.
- **Rettet vejledningen om godkendelse til smoke-tests** så den bruger Foundry Agent Consumer til arbejdsbelastningens identitet i stedet for udviklerens Foundry User-rolle.

### Validering og begrænsninger

- De aktuelle rodafhængigheder og det isolerede Chainlit-afhængighedssæt blev løst uden problemer med `pip install --dry-run`; publicerede pakkeindekser bekræftede, at de fastlåste Agent Framework-, Azure- og MCP-versioner er aktuelle.
- Seks MCP-hændelseslagertests bestod. En loopback-integrationstest med MCP SDK 2.3.0 viste værktøjerne, accepterede anmodning om oplysninger, kørte alle tre serverværktøjer og modtog statuscallbacks; den samtidige rejsegraf bestod også med Agent Framework Core 1.26.0 ved brug af lokale testagenter.
- Tidligere livevalidering omfattede ti centrale Python Agent Framework-notesbøger samt promptagent- og harness-eksemplerne fra lektion 02, og fem fokuserede godkendelsestests bestod. Den blev udført før den aktuelle opdatering af afhængigheder og dokumenterer ikke, at alle notesbøger består med de aktuelle fastlåste versioner.
- Det valgfrie A2A-pakkepar bestod afhængighedskontrollerne og lokal klientoprettelse. Fjerninteroperabilitet med A2A blev ikke testet.
- Logon med personlig konto, kørsel af hostet Foundry, notesbogskørsler med Azure, Bing-forbindelsesarbejdsprocessen i lektion 08 og udrulning af hostede agenter blev ikke testet live; arbejdsprocessen i lektion 08 blev afprøvet med lokale testagenter.
- Der blev ikke tilføjet aktive projektindstillinger eller legitimationsoplysninger, og oversættelsesfilerne blev ikke ændret.

## [Released] — 2026-12-02

### Tilføjet

- **Oversigt over Microsoft-agenttyper** i [lektion 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): sammenligningstabeller for Microsoft 365 Copilot-deklarative/agenter med brugerdefineret motor og Microsoft Foundry-prompt-, stemmebaserede prompt- og hostede agenter; Microsoft Copilot-harness (forhåndsvisning) vejledning om runtime; en vejledning til valg og tre spørgsmål til kontrol af viden.
- **Krydslinks** fra [lektion 01](./01-intro-to-ai-agents/README.md), [lektion 14](./14-microsoft-agent-framework/README.md), og [lektion 16](./16-deploying-scalable-agents/README.md), samt links til kontekstteknik og hukommelse i lektion 12 og 13.

### Ændret

- **Vejledningen om tjenester i lektion 02** bruger nu Microsoft Foundry Agent Service (tidligere Azure AI Agent Service), fjerner den generelle erklæring om offentlig forhåndsvisning, skelner mellem kursets V2-stak og eksempler på det ældre thread/run-SDK og linker til den aktuelle dokumentation.
- **Vejledningen om hosting i lektion 16** skelner nu mellem at eje orkestreringen i en hostet agent og Foundry-administreret orkestrering i en promptagent. Forhåndsvisningen af Microsoft Copilot-harness anbefales ikke til produktionsarbejdsbelastninger.
- **Rettelser baseret på aktuelle kilder** omfatter Work IQ Dev Tools som den anbefalede pro-code-vej til understøttede scenarier med Microsoft 365-deklarative agenter og Copilot Studios mulighed for at oprette en harness-drevet agent ud fra en agent med standardharness.

### Bemærkninger og kendte begrænsninger

- Foundry-deklarative arbejdsprocesser (forhåndsvisning) blev udfaset den **1. december 2026**; oversigten henviser til kodebaseret orkestrering i Microsoft Agent Framework og vejledning om migrering.
- Kilder kontrolleret den **2. december 2026**. Kodeeksempler, notesbøger, afhængigheder og CI er uændrede. Oversættelser og oversatte billeder overlades til Co-op Translator efter sammenfletning.

## [Released] — 2026-07-14

Denne udgivelse flytter kurset væk fra to nyligt udfasede modeller, overfører de resterende notesbøger i lektionerne til den stabile Microsoft Agent Framework-API og validerer Python-notesbøgerne mod en live Microsoft Foundry-udrulning.

### Ændret

- **Fjernet brugen af udfasede modeller (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Både `gpt-4.1` og `gpt-4.1-mini` er nu udfaset (officiel udfasningsdato **14. oktober 2026**). Alle henvisninger i kurset er erstattet (dokumentation, `.env.example`, Python-/.NET-notesbøger og eksempler) med den ikke-udfasede model `gpt-5-mini`. Modelroutingseksemplet i lektion 16 bevarer en lille/stor kontrast ved brug af `gpt-5-nano` (lille) og `gpt-5-mini` (stor). Medfølgende tredjepartsfiler ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), historisk GitHub Models-tekst og `azure-openai-to-responses` kompetencenoternes beskrivelser af funktioner blev bevidst ikke ændret.
- **Overførsel af overdragelsesnotesbogen i lektion 14 til den stabile API.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) bruger nu `agent_framework.orchestrations.HandoffBuilder` med `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`baseret streaming og `FoundryChatClient` (i stedet for de fjernede symboler fra før version 1.0 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` symboler).
- **Overførsel af human-in-the-loop-notesbogen i lektion 14 til den stabile API.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) sætter nu på pause via `ctx.request_info(...)` + `@response_handler` (i stedet for den fjernede `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), bygger med `WorkflowBuilder(start_executor=..., output_executors=[...])`, styrer struktureret output gennem `default_options={"response_format": ...}`og bruger et scriptet svar, så notesbogen kan køre uden opsyn (ingen blokering `input()`).
- **Miljøkonfiguration** ([.env.example](../../.env.example)): ændrede modeludrulningsnavnene til `gpt-5-mini`; tilføjede `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (routing i lektion 16) og den tidligere manglende `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (browser-use i lektion 15).
- **Afhængigheder** ([requirements.txt](../../requirements.txt)): fastlåste `agent-framework`, `agent-framework-foundry`, og `agent-framework-openai` til `~=1.10.0` for et indbyrdes konsistent, valideret sæt (1.11.0 indeholder eksperimentelle, bagudkompatibilitetsbrydende ændringer i de grænseflader, som disse lektioner bruger).

### Bemærkninger og kendte begrænsninger

- **Valideret mod live Microsoft Foundry.** Python-notesbøgerne blev kørt uden brugergrænseflade med `nbconvert` mod et Microsoft Foundry-projekt ved brug af `gpt-5-mini` (og `gpt-5-nano` til routing i lektion 16). Udrul tilsvarende ikke-udfasede modeller i dit eget projekt; notesbøgerne læser udrulningsnavnet fra `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Nogle lektioner kræver stadig ekstra ressourcer.** Lektion 05 kræver Azure AI Search; Bing-grounding-arbejdsprocessen i lektion 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) kræver en Bing-forbindelse og hostede værktøjer i Microsoft Foundry Agent Service; lektion 13 (Cognee) og lektion 17 (Foundry Local) kræver deres egne runtimes.

## [Released] — 2026-07-13

Denne udgivelse tilføjer to nye lektioner, der fuldender udrulningsforløbet — skalering af agenter op til Microsoft Foundry og ned til en enkelt arbejdsstation — samt en smoke-test-pipeline, opdateret kursusnavigation, nye færdigheder for kursister og opdateret branding.

### Tilføjet

- **Lektion 16 — Udrulning af skalerbare agenter med Microsoft Foundry.** Ny lektion [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) og en kørbar notesbog [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) til opbygning af en kundesupportagent til produktion (værktøjer, RAG, hukommelse, modelrouting, caching af svar, menneskelig godkendelse, en evalueringsport og OpenTelemetry-sporing), med Mermaid-diagrammer for udvikling/udrulning/runtime, en videnskontrol, en opgave og en udfordring.
- **Lektion 17 — Oprettelse af lokale AI-agenter med Foundry Local og Qwen.** Ny lektion [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) og notesbog [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) til opbygning af en teknisk assistent, der kører fuldt ud på enheden (Qwen-funktionskald via Foundry Local, sandkassebaserede filværktøjer, lokal RAG med Chroma, valgfri lokal MCP), med diagrammer kun til lokal / lokal RAG / værktøjskald, en videnskontrol, en opgave og en udfordring.
- **Smoke-test-pipeline.** Ny [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) arbejdsproces [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) samt kataloger for hver lektion under [tests/](./tests/README.md) til de agenter, der kan udrulles i lektion 01, 04, 05 og 16, med en indeks-README, der knytter hvert katalog til dets lektion og navn på den hostede agent. Lektion 16 får afsnittet »Validering af en udrullet agent med smoke-tests«; lektion 01/04/og 05 får en valgfri henvisning til smoke-tests.
- **Færdigheder for kursister.** Nye agentfærdigheder under `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (med pakning af vejledningen til lektion 16 og 17), og [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (om validering af notesbogseksemplerne mod et live Microsoft Foundry / Azure OpenAI-opsætning).
- **Runner til validering af notesbøger.** Ny [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) der kører alle Python-notesbøger uden brugergrænseflade med `nbconvert` og udskriver en BESTÅET/IKKE BESTÅET-matrix (samt `results.json`). Den registrerer automatisk roden af repoet og Python, udelader notesbøger, der ikke tilhører kurset (`.venv`, `site-packages`, `translations`, skabelonressourcer til færdigheder) og `.NET` notesbøger som standard og understøtter `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, og `-Python`.
- **Kursnavigation.** Tilføjet links til forrige/og næste lektion for lektion 11–15 (som tidligere manglede) så hele kurset kan følges i begge retninger fra 00 til 18.
- **Nye miniaturebilleder.** Miniaturebilleder til lektion 16 og 17 samt et opdateret socialt billede til repoet [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (som nu promoverer de to nye lektioner og `aka.ms/ai-agents-beginners` URL).
- **Afhængigheder** ([requirements.txt](../../requirements.txt)): tilføjede `foundry-local-sdk` og `chromadb` til lektion 17.

### Ændret

- **Hoved- [README.md](./README.md)** lektionstabel: lektion 16 og 17 linker nu til deres indhold (tidligere »Kommer snart«); repoets billede blev opdateret til `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: tilføjede lektion 16 og 17 til vejledningen for hver enkelt lektion og læringsforløbene samt et afsnit om »Validering af udrullede agenter med smoke-tests«.
- **[AGENTS.md](./AGENTS.md)**: opdaterede antallet af lektioner/beskrivelse (00–18), tilføjede et afsnit om validering med smoke-tests og tilføjede eksempler på navngivning af eksempler for lektion 16/og 17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "»Forrige lektion« peger nu på lektion 17 (var lektion 15), så forløbet er fuldendt.
- **Standardiserede modelreferencer til modeller, der ikke er udfaset.** Erstattede alle `gpt-4o` / `gpt-4o-mini` referencer i hele kurset (dokumenter, `.env.example`, Python-/.NET-notesbøger og eksempler) med `gpt-4.1-mini` — `gpt-4o` (alle versioner) udfases i 2026. Eksemplet på modelrouting i lektion 16 beholder en lille/stor kontrast ved hjælp af `gpt-4.1-mini` (lille) og `gpt-4.1` (stor). Python-notesbøger vælger nu modellen ud fra miljøvariabler (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) i stedet for at hardcode et modelnavn.

### Noter og kendte begrænsninger

- **Autorisationstest.** Konfigurer Azure OIDC-hemmelighederne (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) og tildel arbejdsbelastningsidentiteten rollen **Foundry Agent Consumer** for hver målagent eller på projektniveau, når du tester flere agenter. Workflow-identiteten behøver ikke udviklerens rolle **Foundry User** . Se [testenes/README.md](./tests/README.md).
- **Lektion 17 kan kun køres lokalt.** Den har ikke noget Foundry Responses-endpoint, så handlingen til autorisationstest gælder ikke; validér den ved at køre notesbogen på din arbejdsstation.

## [Released] — 2026-07-06

Denne udgivelse overfører kurset til **Azure OpenAI Responses API**, standardiserer produktnavngivningen til **Microsoft Foundry** og **Microsoft Agent Framework (MAF)**, udfaser GitHub Models, opdaterer SDK-versioner og tilføjer nyt indhold om lokale modeller og hosting af andre frameworks på Foundry.

### Tilføjet

- **Migreringsfærdighed** — Installerede [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (fra [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) under `.agents/skills/`, herunder dens referencer og scanner-script.
- **Foundry Local (kører modeller på enheden)** — Nyt afsnit, "Alternativ udbyder: Foundry Local", i [00-course-setup/README.md](./00-course-setup/README.md) med oplysninger om installation (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`og tilslutning `FoundryLocalManager` til Microsoft Agent Framework via `OpenAIChatClient`.
- **Hosting af LangChain / LangGraph-agenter på Microsoft Foundry** — Nyt afsnit i [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) samt et eksempel, der kan køres [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) ved hjælp af `langchain-azure-ai[hosting]` og `ResponsesHostServer` (protokollen `/responses` protokol), baseret på [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Nyt afsnit, "Eksempel fra virkeligheden: Microsoft Project Opal", i [15-browser-use/README.md](./15-browser-use/README.md) der præsenterer Opal som en virksomhedsagent til computerbrug og knytter den til kursets begreber (human-in-the-loop, tillid/sikkerhed, planlægning, Skills).
- **Andet Python-eksempel til lektion 02** — Tilføjet [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (se "Ændret" — migreret fra den tidligere Semantic Kernel-notesbog) og linket til det i lektionens README.
- **Modeller og udbydere** afsnit tilføjet til [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Ændret

- **Chat Completions → Responses API (Python).** Eksempler, der kaldte modellen direkte, blev migreret fra Chat Completions til Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), med `OpenAI` klienten mod det stabile Azure OpenAI `/openai/v1/` endpoint (ikke `api_version`). Berørte eksempler omfatter:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — hele gennemgangen af funktionskald (værktøjsskemaet blev konverteret til Responses-formatet, og værktøjsresultater returneres som `function_call_output`, `max_output_tokens`osv.).
- **GitHub Models → Azure OpenAI.** GitHub Models er udfaset (udfases **juli 2026**) og understøtter ikke Responses API. Alle kodeforløb med GitHub Models blev konverteret til Azure OpenAI / Microsoft Foundry i Python- og .NET-eksemplerne:
  - Python: workflow-notesbøger til lektion 08 (`01`–`03`), lektion 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + tilhørende `.md` dokumentation samt dotNET-workflow-notesbøgerne til lektion 08/`.md` (`01`–`03`) bruger nu `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` med `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Den tidligere `02-semantic-kernel.ipynb` blev omskrevet til at bruge Microsoft Agent Framework med Azure OpenAI (Responses API) og omdøbt til `02-python-agent-framework-azure-openai.ipynb`.
- **Standardisering af `FoundryChatClient` + `as_agent`.** README- og notesbogskode, der henviste til `AzureAIProjectAgentProvider` blev standardiseret efter det kanoniske mønster, der bruges i lektion 01 og frameworkets egne eksempler: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` med `provider.as_agent(...)`. Opdateret i README-filerne og notesbøgerne for lektion 02–14 (f.eks. hukommelse i lektion 13 og alle notesbøger til lektion 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Produktnavngivning.** Omdøbt i hele det engelske indhold:
  - "Azure AI Foundry" / "Azure AI Studio" → **Microsoft Foundry**
  - "Azure AI Agent Service" → **Microsoft Foundry Agent Service**
  - (Uændret: "Azure OpenAI", "Azure AI Search", "Azure AI Inference" og navne på miljøvariabler.)
- **Afhængigheder** ([requirements.txt](../../requirements.txt)):
  - Fastlåst version `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Fastlåst version `openai>=1.108.1` (minimumsversion for Responses API).
  - Fjernet `azure-ai-inference` (blev kun brugt af de migrerede GitHub Models-eksempler).
- **Miljøkonfiguration** ([.env.example](../../.env.example)): GitHub Models-variablerne blev fjernet (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); tilføjet `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`og valgfri `AZURE_OPENAI_API_KEY`; navngivningen blev opdateret til Microsoft Foundry.
- **Dokumentation** — Opdateret [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)samt [STUDY_GUIDE.md](./STUDY_GUIDE.md) for ovenstående (opsætningsmiljøvariabler, verifikationskodestykke, vejledning om udbydere og navngivning).

### Fjernet

- introduktionstrin og miljøvariabler for GitHub Models fra opsætningsdokumentationen (erstattet af Azure OpenAI / Microsoft Foundry).

### Sikkerhed / Beskyttelse af personlige oplysninger (oprydning i offentligt delte data)

- Ryddede Jupyter-notesbøgernes kørselsresultater, som afslørede et ægte **Azure-abonnements-id**, ressourcegruppe- / ressourcenavne og Bing-forbindelses-id samt udviklerens **lokale filstier og brugernavne**, i:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Verificerede, at der ikke er API-nøgler, tokens, abonnements-id'er eller personlige stier tilbage i det versionssporede engelske indhold (de `GITHUB_TOKEN` resterende referencer er GitHub Actions-tokenet i workflows og GitHub MCP-serverens PAT i opsætningen til lektion 11 — begge er legitime og ikke relateret til GitHub Models).

### Noter og kendte begrænsninger

- **Ikke kørt/kompileret.** Dette er undervisningseksempler, der er opdateret for at sikre korrekt API-/navngivning; de blev ikke kørt mod aktive Azure-ressourcer, og .NET-eksemplerne blev ikke kompileret i dette miljø. Validér mod din egen Microsoft Foundry / Azure OpenAI-implementering.
- **Modelimplementeringen skal understøtte Responses API.** Brug en implementering såsom `gpt-4.1-mini`, `gpt-4.1`, eller en `gpt-5.x` model. Ældre modeller understøtter de grundlæggende Responses-funktioner, men ikke alle funktioner.
- **Agent-framework-version.** Eksemplerne er målrettet den nyeste MAF (`>=1.10.0`). Det kanoniske kald til oprettelse af en agent er `client.as_agent(...)`; API'erne blev valideret mod frameworkets offentliggjorte dokumentation og en installeret build. Hvis du fastlåser en anden version, skal du bekræfte, at metoderne er tilgængelige (`as_agent` sammenlignet med `create_agent`).
- **Workflow-notesbog 04 til lektion 08** beholder med vilje `AzureAIAgentClient` (fra `agent-framework-azure-ai`) fordi den bruger værktøjer, der hostes af Microsoft Foundry Agent Service (Bing-grounding, code interpreter); den er allerede baseret på Responses.
- **..NET-standardimplementering.** To .NET-workfloweksempler til lektion 08 havde tidligere en specifik model hardcodet; nu bruger de som standard `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Hvis et eksempel er afhængigt af multimodalt/visionsinput, skal du angive `AZURE_OPENAI_DEPLOYMENT` til en passende model.
- **Foundry Local** udstiller et OpenAI-kompatibelt **Chat Completions** endpoint og er beregnet til lokal udvikling; brug Azure OpenAI / Microsoft Foundry for at få det fulde funktionssæt i Responses API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->