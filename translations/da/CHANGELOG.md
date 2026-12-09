# Ændringslog

Alle bemærkelsesværdige ændringer af kurset **AI-agenter for begyndere** dokumenteres i denne fil.

## [Udgivet] — 2026-12-07

### Tilføjet

- **Vejledning til Azure-login med personlige konti** i [Kursusopsætning](./00-course-setup/README.md), herunder valg af tenant, valgfri fastlåsning af tenant, adgang til Foundry-projekter, verificering af opsætning og fejlfinding af godkendelse.
- **Kørbare eksempler på Foundry-promptagenter og Copilot-harness** i lektion 02 samt vejledning, der sammenligner promptagenter, hostede agenter og andre Microsoft-agenttyper.
- **Valgfrie eksterne A2A-afhængigheder** i [Lektion 11](./11-agentic-protocols/README.md), adskilt fra standardinstallationen af kurset, fordi dens workflow-notesbog demonstrerer samarbejde i samme proces.
- **Rettede det samtidige rejseeksempel i lektion 08**, så planlæggeren fungerer uafhængigt, hvert streamede svar mærkes med dets eksekverings-ID, og vejledningen stemmer overens med notesbogens fan-out-graf og forklarer, hvornår en sekventiel afhængighed skal bruges.

### Ændret

- **Opdateret kursusoversigt og læringsvejledning** i hoved-README-filen og [Studievejledning](./STUDY_GUIDE.md), med præcisering af Foundry-, direkte Azure OpenAI- og lokale udbyderforløb samt links til forudsætninger for lektionerne.
- **Standardiseret godkendelse for notesbøger i Python Agent Framework, der bruger Foundry** til Azure CLI-legitimationsoplysninger med valgfri målretning af tenant og nyttige forudgående kontroller. Ingen aktive Azure-indstillinger eller legitimationsoplysninger er inkluderet.
- **Opdaterede standardversionerne for SDK-afhængigheder** og dokumenterede den valgfrie A2A-adapter og SDK separat i `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Overførte MCP-serveren i lektion 11 til MCP SDK 2.x-API'et `MCPServer`**, opdaterede dens direkte klient til `streamable_http_client` og isolerede Chainlit-demoens MCP 1.x-afhængighedssæt. Protokoleksemplet demonstrerer status og anmodning om oplysninger uden forældede serverinitierede sampling- eller logningsnotifikationer.
- **Rettede vejledningen om godkendelse til smoke-tests**, så arbejdsbelastningens identitet bruger Foundry Agent Consumer i stedet for udviklerens Foundry User-rolle.

### Validering og begrænsninger

- De aktuelle rod- og isolerede Chainlit-afhængighedssæt blev løst uden problemer med `pip install --dry-run`; offentliggjorte pakkeindekser bekræftede, at de fastlåste versioner af Agent Framework, Azure og MCP er aktuelle.
- Seks MCP-hændelseslagertests bestod. En loopback-integrationskørsel med MCP SDK 2.3.0 viste værktøjerne, accepterede anmodning om oplysninger, kørte alle tre serverværktøjer og modtog status-callbacks; den samtidige rejsegraf bestod også med Agent Framework Core 1.26.0 ved brug af lokale testagenter.
- Tidligere livevalidering omfattede ti centrale Python Agent Framework-notesbøger og eksemplerne på promptagenter og harness i lektion 02, og fem fokuserede godkendelsestests bestod. Den er fra før den aktuelle opdatering af afhængigheder og dokumenterer ikke, at alle notesbøger består med de aktuelle fastlåste versioner.
- Det valgfrie A2A-pakkepar bestod afhængighedskontrollerne og lokal klientoprettelse. Ekstern A2A-interoperabilitet blev ikke testet.
- Login med personlig konto, kørsel af hostet Foundry, Azure-baserede notesbogskørsler, Bing-forbindelsesworkflowet i lektion 08 og implementering af hostede agenter blev ikke testet live; workflowet i lektion 08 blev afprøvet med lokale testagenter.
- Ingen aktive projektindstillinger eller legitimationsoplysninger blev tilføjet, og oversættelsesfilerne blev ikke ændret.

## [Udgivet] — 2026-12-02

### Tilføjet

- **Oversigt over Microsoft-agenttyper** i [Lektion 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): sammenligningstabeller for Microsoft 365 Copilot-deklarative agenter og agenter med brugerdefineret motor samt Microsoft Foundry-promptagenter, stemmestyrede promptagenter og hostede agenter; vejledning om runtime for Microsoft Copilot-harness (forhåndsvisning); en vejledning til valg og tre spørgsmål til videnskontrol.
- **Krydslinks** fra [Lektion 01](./01-intro-to-ai-agents/README.md), [Lektion 14](./14-microsoft-agent-framework/README.md) og [Lektion 16](./16-deploying-scalable-agents/README.md), plus links til kontekstteknik og hukommelse i lektion 12 og 13.

### Ændret

- **Servicevejledningen i lektion 02** bruger nu Microsoft Foundry Agent Service (tidligere Azure AI Agent Service), fjerner den generelle erklæring om offentlig forhåndsvisning, skelner mellem kursets V2-stak og ældre eksempler på thread/run-SDK'er og linker til aktuel dokumentation.
- **Vejledningen om hosting i lektion 16** skelner nu mellem at eje orkestreringen i en hostet agent og Foundry-administreret orkestrering i en promptagent. Forhåndsvisningen af Microsoft Copilot-harness anbefales ikke til produktionsarbejdsbelastninger.
- **Rettelser baseret på aktuelle kilder** omfatter Work IQ Dev Tools som den anbefalede pro-code-vej til understøttede scenarier med Microsoft 365-deklarative agenter og Copilot Studios mulighed for at oprette en agent drevet af harness fra en agent med standard-harness.

### Bemærkninger og kendte begrænsninger

- Foundry-deklarative workflows (forhåndsvisning) blev udfaset den **1. december 2026**; oversigten henviser til Microsoft Agent Framework-kodebaseret orkestrering og vejledning om migrering.
- Kilder kontrolleret den **2. december 2026**. Kodeeksempler, notesbøger, afhængigheder og CI er uændrede. Oversættelser og oversatte billeder overlades til Co-op Translator efter sammenfletning.

## [Udgivet] — 2026-07-14

Denne udgivelse flytter kurset væk fra to nyligt udfasede modeller, migrerer de resterende notesbøger fra lektionerne til den stabile Microsoft Agent Framework-API og validerer Python-notesbøgerne mod en aktiv Microsoft Foundry-implementering.

### Ændret

- **Flyttet væk fra udfasede modeller (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Både `gpt-4.1` og `gpt-4.1-mini` er nu udfaset (offentliggjort udfasningsdato **14. oktober 2026**). Alle forekomster i kurset (dokumentation, `.env.example`, Python/.NET-notesbøger og eksempler) er erstattet med den ikke-udfasede `gpt-5-mini`. Lektion 16's eksempel på modelrouting bevarer kontrasten mellem lille og stor ved hjælp af `gpt-5-nano` (lille) og `gpt-5-mini` (stor). Tredjepartsfiler, der er inkluderet fra andre kilder ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), historisk tekst om GitHub Models og kapacitetsnoterne for færdigheden `azure-openai-to-responses` blev bevidst ikke ændret.
- **Overført overdragelsesnotesbogen i lektion 14 til den stabile API.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) bruger nu `agent_framework.orchestrations.HandoffBuilder` med `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, streaming baseret på `event.type` og `FoundryChatClient` (som erstatter de fjernede symboler `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` fra før 1.0).
- **Overført human-in-the-loop-notesbogen i lektion 14 til den stabile API.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) sætter nu kørslen på pause via `ctx.request_info(...)` + `@response_handler` (som erstatter de fjernede `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), bygger med `WorkflowBuilder(start_executor=..., output_executors=[...])`, håndterer struktureret output via `default_options={"response_format": ...}` og bruger et scriptbaseret svar, så notesbogen kan køre uden opsyn (uden blokerende `input()`).
- **Miljøkonfiguration** ([.env.example](../../.env.example)): skiftede modelimplementeringsnavnene til `gpt-5-mini`; tilføjede `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (modelrouting i lektion 16) og det tidligere manglende `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (browser-use i lektion 15).
- **Afhængigheder** ([requirements.txt](../../requirements.txt)): fastlåste `agent-framework`, `agent-framework-foundry` og `agent-framework-openai` til `~=1.10.0` for et indbyrdes kompatibelt, valideret sæt (1.11.0 indeholder eksperimentelle, bagudkompatibilitetsbrydende ændringer i de API-overflader, som disse lektioner bruger).

### Bemærkninger og kendte begrænsninger

- **Valideret mod live Microsoft Foundry.** Python-notesbøgerne blev kørt uden brugergrænseflade med `nbconvert` mod et Microsoft Foundry-projekt ved hjælp af `gpt-5-mini` (og `gpt-5-nano` til modelrouting i lektion 16). Implementer tilsvarende ikke-udfasede modeller i dit eget projekt; notesbøgerne læser implementeringsnavnet fra `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Nogle lektioner kræver stadig ekstra ressourcer.** Lektion 05 kræver Azure AI Search; Bing-grounding-workflowet i lektion 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) kræver en Bing-forbindelse og hostede værktøjer fra Microsoft Foundry Agent Service; lektion 13 (Cognee) og lektion 17 (Foundry Local) kræver hver deres runtime.

## [Udgivet] — 2026-07-13

Denne udgivelse tilføjer to nye lektioner, der fuldender implementeringsforløbet — skalering af agenter op til Microsoft Foundry og ned til én enkelt arbejdsstation — samt en smoke-test-pipeline, opdateret kursusnavigation, nye færdigheder for kursister og opdateret branding.

### Tilføjet

- **Lektion 16 — Implementering af skalerbare agenter med Microsoft Foundry.** Ny lektion [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) og kørbar notesbog [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb), der opbygger en produktionsklar kundesupportagent (værktøjer, RAG, hukommelse, modelrouting, caching af svar, menneskelig godkendelse, en evalueringsport og OpenTelemetry-tracing) med Mermaid-diagrammer over udvikling/implementering/runtime, en vidensprøve, en opgave og en udfordring.
- **Lektion 17 — Oprettelse af lokale AI-agenter med Foundry Local og Qwen.** Ny lektion [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) og notesbog [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb), der opbygger en fuldt lokalt kørende teknisk assistent (Qwen-funktionskald via Foundry Local, sandkassebaserede filværktøjer, lokal RAG med Chroma, valgfri lokal MCP) med diagrammer over kun-lokal, lokal RAG og værktøjskald, en vidensprøve, en opgave og en udfordring.
- **Smoke-test-pipeline.** Ny workflow [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) samt kataloger for hver lektion under [tests/](./tests/README.md) til de agenter, der kan implementeres i lektion 01, 04, 05 og 16, med en indeks-README, der knytter hvert katalog til dets lektion og navn på den hostede agent. Lektion 16 får afsnittet "Validering af en implementeret agent med smoke-tests"; lektion 01/04/05 får en valgfri henvisning til smoke-tests.
- **Færdigheder for kursister.** Nye Agent Skills under `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (pakker vejledningen fra lektion 16 og 17) og [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (sådan valideres notesbogseksemplerne mod en aktiv Microsoft Foundry-/Azure OpenAI-opsætning).
- **Kører til validering af notesbøger.** Nyt [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1), der kører hver Python-notesbog uden brugergrænseflade med `nbconvert` og udskriver en PASS/FAIL-matrix (samt `results.json`). Registrerer automatisk rodmappen i repoet og Python, udelukker som standard notesbøger, der ikke hører til kurset (`.venv`, `site-packages`, `translations`, færdighedsskabelonaktiver) og `.NET` samt understøtter `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet` og `-Python`.
- **Kursusnavigation.** Tilføjede links til forrige/næste lektion for lektion 11–15 (som tidligere manglede), så hele kurset kædes sammen fra 00 → 18 i begge retninger.
- **Nye miniaturebilleder.** Miniaturebilleder til lektion 16 og 17 samt et opdateret socialt billede til repoet [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (reklamerer nu for de to nye lektioner og URL'en `aka.ms/ai-agents-beginners`).
- **Afhængigheder** ([requirements.txt](../../requirements.txt)): tilføjede `foundry-local-sdk` og `chromadb` til lektion 17.

### Ændret

- **Lektionstabellen i hovedfilen [README.md](./README.md):** lektion 16 og 17 linker nu til deres indhold (tidligere "Kommer snart"); repoets billede blev opdateret til `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: tilføjede lektion 16 og 17 til vejledningen lektion for lektion og læringsforløbene samt et afsnit om "Validering af implementerede agenter med smoke-tests".
- **[AGENTS.md](./AGENTS.md)**: opdaterede antallet/beskrivelsen af lektioner (00–18), tilføjede et afsnit om validering med smoke-tests og tilføjede eksempler på navngivning af eksempler fra lektion 16/17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "Forrige lektion" henviser nu til lektion 17 (var lektion 15), hvilket lukker kæden.
- **Standardiserede modelreferencer på modeller, der ikke er udfaset.** Erstattede alle referencer til `gpt-4o` / `gpt-4o-mini` på tværs af kurset (dokumentation, `.env.example`, Python/.NET-notebooks og eksempler) med `gpt-4.1-mini` — `gpt-4o` (alle versioner) udfases i 2026. Lesson 16's eksempel på modelrouting bevarer en kontrast mellem en lille og en stor model ved hjælp af `gpt-4.1-mini` (lille) og `gpt-4.1` (stor). Python-notebooks vælger nu modellen fra miljøvariabler (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) i stedet for at hardcode et modelnavn.

### Noter og kendte begrænsninger

- **Autorisation af smoke-test.** Konfigurer Azure OIDC-hemmelighederne (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`), og tildel arbejdsbelastningsidentiteten rollen **Foundry Agent Consumer** for hver målagent eller på projektniveau, når du tester flere agenter. Workflow-identiteten behøver ikke udviklerens rolle **Foundry User**. Se [tests/README.md](./tests/README.md).
- **Lesson 17 er kun lokal.** Den har ikke et Foundry Responses-slutpunkt, så smoke-test-handlingen gælder ikke; validér den ved at køre notebooken på din arbejdsstation.

## [Udgivet] — 2026-07-06

Denne udgivelse migrerer kurset til **Azure OpenAI Responses API**, standardiserer produktnavngivningen til **Microsoft Foundry** og **Microsoft Agent Framework (MAF)**, udfaser GitHub Models, opdaterer SDK-versioner og tilføjer nyt indhold om lokale modeller og hosting af andre frameworks på Foundry.

### Tilføjet

- **Migrationsfærdighed** — Installerede Agent Skill [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) (fra [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) under `.agents/skills/`, herunder dens referencer og scannerscript.
- **Foundry Local (kør modeller på enheden)** — Nyt afsnit "Alternative Provider: Foundry Local" i [00-course-setup/README.md](./00-course-setup/README.md), der dækker installation (`winget` / `brew`), `foundry model run`, `foundry-local-sdk` og tilslutning af `FoundryLocalManager` til Microsoft Agent Framework via `OpenAIChatClient`.
- **Hosting af LangChain- / LangGraph-agenter på Microsoft Foundry** — Nyt afsnit i [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) samt et kørbart eksempel [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py), der bruger `langchain-azure-ai[hosting]` og `ResponsesHostServer` (protokollen `/responses`), baseret på [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Nyt afsnit "Real-World Example: Microsoft Project Opal" i [15-browser-use/README.md](./15-browser-use/README.md), der præsenterer Opal som en agent til computerbrug i virksomheder og knytter den til kursets begreber (menneske i løkken, tillid/sikkerhed, planlægning, Skills).
- **Andet Python-eksempel til Lesson 02** — Tilføjede [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (se "Ændret" — migreret fra den tidligere Semantic Kernel-notebook) og linkede til den i lektionens README.
- Tilføjede afsnittet **Models and Providers** i [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Ændret

- **Chat Completions → Responses API (Python).** Eksempler, der kaldte modellen direkte, blev migreret fra Chat Completions til Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`) ved hjælp af klienten `OpenAI` mod det stabile Azure OpenAI-slutpunkt `/openai/v1/` (uden `api_version`). Berørte eksempler omfatter:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — den fulde gennemgang af funktionskald (værktøjsskemaet fladet ud til Responses-formatet, værktøjsresultater returneret som `function_call_output`, `max_output_tokens` osv.).
- **GitHub Models → Azure OpenAI.** GitHub Models er udfaset (udfases **juli 2026**) og understøtter ikke Responses API. Alle kodespor til GitHub Models blev konverteret til Azure OpenAI / Microsoft Foundry på tværs af Python- og .NET-eksempler:
  - Python: workflow-notebooks i Lesson 08 (`01`–`03`), Lesson 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + tilhørende `.md`-dokumentation, og dotNET-workflow-notebooks/`.md` i Lesson 08 (`01`–`03`) bruger nu `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` med `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Den tidligere `02-semantic-kernel.ipynb` blev omskrevet til at bruge Microsoft Agent Framework med Azure OpenAI (Responses API) og omdøbt til `02-python-agent-framework-azure-openai.ipynb`.
- **Standardiseret til `FoundryChatClient` + `as_agent`.** README- og notebookkode, der refererede til `AzureAIProjectAgentProvider`, blev standardiseret efter det kanoniske mønster, der bruges af Lesson 01 og frameworkets egne eksempler: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` med `provider.as_agent(...)`. Opdateret på tværs af README-filer og notebooks i Lesson 02–14 (f.eks. hukommelse i Lesson 13, alle notebooks i Lesson 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Produktnavngivning.** Omdøbt i hele det engelske indhold:
  - "Azure AI Foundry" / "Azure AI Studio" → **Microsoft Foundry**
  - "Azure AI Agent Service" → **Microsoft Foundry Agent Service**
  - (Uændret: "Azure OpenAI", "Azure AI Search", "Azure AI Inference" og miljøvariabelnavne.)
- **Afhængigheder** ([requirements.txt](../../requirements.txt)):
  - Fastlåste versionerne af `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Fastlåste versionen af `openai>=1.108.1` (minimumskrav til Responses API).
  - Fjernede `azure-ai-inference` (blev kun brugt af de migrerede GitHub Models-eksempler).
- **Miljøkonfiguration** ([.env.example](../../.env.example)): fjernede GitHub Models-variablerne (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); tilføjede `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT` og valgfri `AZURE_OPENAI_API_KEY`; opdaterede navngivningen til Microsoft Foundry.
- **Dokumentation** — Opdaterede [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md) og [STUDY_GUIDE.md](./STUDY_GUIDE.md) i forbindelse med ovenstående (miljøvariabler til opsætning, verificeringskodestump, vejledning om udbydere, navngivning).

### Fjernet

- Introduktionstrin til GitHub Models og miljøvariabler fjernet fra opsætningsdokumentationen (erstattet af Azure OpenAI / Microsoft Foundry).

### Sikkerhed / privatliv (oprydning før offentlig deling)

- Ryddede Jupyter-notebooks for kørselsresultater, der afslørede et ægte **Azure-abonnements-id**, ressourcegruppenavne / ressourcenavne og Bing-forbindelses-id samt udviklerens **lokale filstier og brugernavne**, i:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Bekræftede, at der ikke er API-nøgler, tokens, abonnements-id'er eller personlige stier tilbage i det sporede engelske indhold (de resterende referencer til `GITHUB_TOKEN` er GitHub Actions-tokenet i workflows og GitHub MCP-serverens PAT i opsætningen af Lesson 11 — begge er legitime og ikke relateret til GitHub Models).

### Noter og kendte begrænsninger

- **Ikke kørt/kompileret.** Dette er undervisningseksempler, der er opdateret for at sikre korrekte API'er og navne; de blev ikke kørt mod aktive Azure-ressourcer, og .NET-eksemplerne blev ikke kompileret i dette miljø. Validér mod din egen Microsoft Foundry- / Azure OpenAI-udrulning.
- **Modeludrulningen skal understøtte Responses API.** Brug en udrulning som `gpt-4.1-mini`, `gpt-4.1` eller en `gpt-5.x`-model. Ældre modeller understøtter centrale Responses-funktioner, men ikke alle funktioner.
- **Agent-framework-version.** Eksemplerne er målrettet den nyeste MAF (`>=1.10.0`). Det kanoniske kald til agentoprettelse er `client.as_agent(...)`; API'erne blev valideret mod frameworkets offentliggjorte dokumentation og et installeret build. Hvis du fastlåser en anden version, skal du bekræfte, at metoderne er tilgængelige (`as_agent` vs. `create_agent`).
- **Workflow-notebook 04 i Lesson 08** beholder bevidst `AzureAIAgentClient` (fra `agent-framework-azure-ai`), fordi den bruger Microsoft Foundry Agent Service-værktøjer, der hostes af tjenesten (Bing grounding, kodefortolker); den er allerede baseret på Responses.
- **Standardudrulning for .NET.** To dotNET-workfloweksempler i Lesson 08 havde tidligere en bestemt model hardcodet; nu bruger de som standard `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Hvis et eksempel bruger multimodalt input/syn, skal du indstille `AZURE_OPENAI_DEPLOYMENT` til en passende model.
- **Foundry Local** eksponerer et OpenAI-kompatibelt **Chat Completions**-slutpunkt og er beregnet til lokal udvikling; brug Azure OpenAI / Microsoft Foundry for at få det fulde funktionssæt i Responses API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->