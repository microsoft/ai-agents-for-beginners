# Endringslogg

Alle bemerkelsesverdige endringer i **AI Agents for Beginners** kurset er dokumentert i denne filen.

## [Released] — 2026-12-07

### Lagt til

- **Veiledning for Azure-pålogging med personlig konto** i [Kursoppsett](./00-course-setup/README.md), inkludert valg av leier, valgfri festing av leier, tilgang til Foundry-prosjekter, kontroll av oppsettet og feilsøking av autentisering.
- **Kjørbare eksempler på Foundry-promptagenter og Copilot-harness** i leksjon 02, sammen med veiledning som sammenligner prompt-, vertede og andre Microsoft-agenttyper.
- **Valgfrie eksterne A2A-avhengigheter** i [leksjon 11](./11-agentic-protocols/README.md), adskilt fra standardinstallasjonen av kurset fordi arbeidsflytnotatboken viser samarbeid i samme prosess.
- **Rettet eksemplet med samtidige reiser i leksjon 08** slik at planleggeren fungerer uavhengig, hvert strømmede svar merkes med utfører-ID-en sin, og veiledningen samsvarer med notatbokens fan-out-graf og forklarer når en sekvensiell avhengighet bør brukes.

### Endret

- **Oppdatert kursoversikt og læringsveiledning** i hoved-README-filen og [Study Guide](./STUDY_GUIDE.md), med tydeliggjøring av Foundry-, direkte Azure OpenAI- og lokale leverandøralternativer og lenker til forutsetningene for leksjonene.
- **Standardisert autentisering for Python-notatbøker i Python Agent Framework som bruker Foundry** til Azure CLI-legitimasjon med valgfri leierangivelse og nyttige forhåndskontroller. Ingen aktive Azure-innstillinger eller legitimasjon er inkludert.
- **Oppdaterte standardfestingene for SDK-avhengigheter** og dokumenterte den valgfrie A2A-adapteren og SDK-en separat i `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Migrerte MCP-serveren i leksjon 11 til MCP SDK 2.x `MCPServer` API-et**, oppdaterte den direkte klienten for `streamable_http_client`, og isolerte MCP 1.x-avhengighetene for Chainlit-demoen. Protokolleksemplet viser fremdrift og behovsavklaring uten utdaterte varsler om serverinitiert sampling eller logging.
- **Rettet veiledningen om autorisering for røykprøver** slik at Foundry Agent Consumer brukes for arbeidslastidentiteten i stedet for utviklerens Foundry User-rolle.

### Validering og begrensninger

- Gjeldende rot- og isolerte Chainlit-avhengighetssett ble løst uten problemer med `pip install --dry-run`; publiserte pakkeindekser bekreftet at de festede Agent Framework-, Azure- og MCP-versjonene er oppdaterte.
- Seks tester av MCP-hendelseslageret besto. En loopback-integrasjonstest med MCP SDK 2.3.0 listet opp verktøyene, godtok behovsavklaring, kjørte alle de tre serververktøyene og mottok tilbakeringinger for fremdrift; den samtidige reisegrafen besto også med Agent Framework Core 1.26.0 ved bruk av lokale testagenter.
- Tidligere livevalidering omfattet ti sentrale Python-notatbøker for Agent Framework og eksemplene på promptagenter og harness i leksjon 02, og fem målrettede autentiseringstester besto. Dette var før den gjeldende oppdateringen av avhengighetene og viser ikke at alle notatbøker fungerer med de nåværende versjonene.
- Det valgfrie A2A-paret med pakker besto avhengighetskontroller og lokal klientoppretting. Ekstern A2A-kompatibilitet ble ikke testet.
- Pålogging med personlig konto, kjøring av vertede Foundry-agenter, kjøring av notatbøker med Azure, arbeidsflyten for Bing-tilkobling i leksjon 08 og utrulling av vertede agenter ble ikke testet live; arbeidsflyten i leksjon 08 ble prøvd med lokale testagenter.
- Ingen aktive prosjektinnstillinger eller legitimasjon ble lagt til, og oversettelsesfiler ble ikke endret.

## [Released] — 2026-12-02

### Lagt til

- **Oversikt over Microsoft-agenttyper** i [leksjon 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): sammenligningstabeller for Microsoft 365 Copilot-deklarative/agenter med tilpasset motor og Microsoft Foundry-prompt-, stemmebaserte prompt- og vertede agenter; Microsoft Copilot-harness (forhåndsversjon) veiledning om kjøretid; en valgguide og tre kontrollspørsmål.
- **Krysslenker** fra [leksjon 01](./01-intro-to-ai-agents/README.md), [leksjon 14](./14-microsoft-agent-framework/README.md), og [leksjon 16](./16-deploying-scalable-agents/README.md), pluss lenker til kontekstteknikk og minne i leksjon 12 og 13.

### Endret

- **Tjenesteveiledningen i leksjon 02** bruker nå Microsoft Foundry Agent Service (tidligere Azure AI Agent Service), fjerner den generelle erklæringen om offentlig forhåndsversjon, skiller kursets V2-stakk fra eksempler med det eldre tråd-/run-SDK-et og lenker til gjeldende dokumentasjon.
- **Veiledningen om verting i leksjon 16** skiller nå mellom å eie orkestreringen i en vertet agent og Foundry-administrert orkestrering i en promptagent. Forhåndsversjonen av Microsoft Copilot-harness anbefales ikke for produksjonsarbeidslaster.
- **Rettelser basert på gjeldende kilder** omfatter Work IQ Dev Tools som anbefalt prokode-alternativ for støttede scenarioer med Microsoft 365-deklarative agenter, og Copilot Studios mulighet til å opprette en harness-basert agent fra en standard-harness-agent.

### Merknader og kjente begrensninger

- Foundry-deklarative arbeidsflyter i (forhåndsversjon) ble avviklet **1. desember 2026**; oversikten viser til kodebasert orkestrering med Microsoft Agent Framework og veiledning for migrering.
- Kilder kontrollert **2. desember 2026**. Kodeeksempler, notatbøker, avhengigheter og CI er uendret. Oversettelser og oversatte bilder overlates til Co-op Translator etter sammenslåing.

## [Released] — 2026-07-14

Denne utgivelsen flytter kurset bort fra to modeller som nylig ble avskrevet, migrerer de gjenværende notatbøkene for leksjonene til det stabile Microsoft Agent Framework-API-et og validerer Python-notatbøkene mot en aktiv Microsoft Foundry-utrulling.

### Endret

- **Flyttet bort fra avskrevne modeller (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Både `gpt-4.1` og `gpt-4.1-mini` er nå avskrevet (offisiell avviklingsdato **14. oktober 2026**). Erstattet alle referanser i kurset (dokumenter, `.env.example`, Python-/.NET-notatbøker og eksempler) med den ikke-avskrevne `gpt-5-mini`. Eksemplet på modellruting i leksjon 16 beholder en liten/stor kontrast ved bruk av `gpt-5-nano` (liten) og `gpt-5-mini` (stor). Medfølgende tredjepartsfiler ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), historisk tekst fra GitHub Models og `azure-openai-to-responses` ferdighetens merknader om funksjoner ble bevisst ikke endret.
- **Overleveringsnotatboken i leksjon 14 migrert til det stabile API-et.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) bruker nå `agent_framework.orchestrations.HandoffBuilder` med strømming basert på `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`og `FoundryChatClient` (som erstatter de fjernede symbolene fra før versjon 1.0 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` symboler).
- **Human-in-the-loop-notatboken i leksjon 14 migrert til det stabile API-et.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) setter nå på pause via `ctx.request_info(...)` + `@response_handler` (som erstatter den fjernede `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), bygges med `WorkflowBuilder(start_executor=..., output_executors=[...])`, styrer strukturert utdata via `default_options={"response_format": ...}`, og bruker et skriptet svar slik at notatboken kan kjøres uten tilsyn (uten blokkering `input()`).
- **Miljøkonfigurasjon** ([.env.example](../../.env.example)): endret navnene på modellutrullingene til `gpt-5-mini`; la til `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (ruting i leksjon 16) og den tidligere manglende `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (nettleserbruken i leksjon 15).
- **Avhengigheter** ([requirements.txt](../../requirements.txt)): festet versjonene for `agent-framework`, `agent-framework-foundry`, og `agent-framework-openai` til `~=1.10.0` for et konsistent, validert sett (1.11.0 inneholder eksperimentelle, inkompatible endringer i grensesnittene disse leksjonene bruker).

### Merknader og kjente begrensninger

- **Validert mot Microsoft Foundry i drift.** Python-notatbøkene ble kjørt uten brukergrensesnitt med `nbconvert` mot et Microsoft Foundry-prosjekt ved bruk av `gpt-5-mini` (og `gpt-5-nano` for ruting i leksjon 16). Distribuer tilsvarende modeller som ikke er avskrevet i ditt eget prosjekt; notatbøkene leser utrullingsnavnet fra `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Krever fortsatt ekstra ressurser for enkelte leksjoner.** Leksjon 05 trenger Azure AI Search; Bing-grunningsarbeidsflyten i leksjon 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) trenger en Bing-tilkobling og vertede verktøy fra Microsoft Foundry Agent Service; leksjon 13 (Cognee) og leksjon 17 (Foundry Local) trenger egne kjøretidsmiljøer.

## [Released] — 2026-07-13

Denne utgivelsen legger til to nye leksjoner som fullfører utrullingsløpet — skalering av agenter opp til Microsoft Foundry og ned til én enkelt arbeidsstasjon — i tillegg til en røykprøve-pipeline, oppdatert kursnavigasjon, nye ferdigheter for elever og oppdatert profilering.

### Lagt til

- **Leksjon 16 — Distribusjon av skalerbare agenter med Microsoft Foundry.** Ny leksjon [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) og kjørbar notatbok [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) som bygger en kundestøtteagent for produksjon (verktøy, RAG, minne, modellruting, svarbufring, menneskelig godkjenning, en evalueringsport og OpenTelemetry-sporing), med Mermaid-diagrammer for utvikling/utrulling/og kjøretid, en kunnskapstest, en oppgave og en utfordring.
- **Leksjon 17 — Oppretting av lokale AI-agenter med Foundry Local og Qwen.** Ny leksjon [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) og notatbok [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) som bygger en teknisk assistent som kjører fullstendig på enheten (Qwen-funksjonskall via Foundry Local, sandkassede filverktøy, lokal RAG med Chroma og valgfri lokal MCP), med diagrammer som bare bruker lokale ressurser for / lokal-RAG / verktøykall, en kunnskapstest, en oppgave og en utfordring.
- **Røykprøve-pipeline.** Ny [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) arbeidsflyt [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) pluss kataloger for hver leksjon under [tests/](./tests/README.md) for agentene som kan distribueres i leksjon 01, 04, 05 og 16, med en README-indeks som kobler hver katalog til leksjonen og navnet på den vertede agenten. Leksjon 16 får avsnittet «Validering av en distribuert agent med røykprøver»; leksjon 01/04/og 05 får en valgfri henvisning til røykprøver.
- **Ferdigheter for elever.** Nye Agent Skills under `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (som samler veiledningen fra leksjon 16 og 17), og [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (om hvordan man validerer notatbokeeksemplene mot en aktiv Microsoft Foundry- / eller Azure OpenAI-konfigurasjon).
- **Kjører for validering av notatbøker.** Nytt [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) som kjører alle Python-notatbøkene uten brukergrensesnitt med `nbconvert` og skriver ut en BESTÅTT/IKKE BESTÅTT-matrise (pluss `results.json`). Oppdager automatisk rotmappen til repoet og Python, utelater notatbøker som ikke tilhører kurset (`.venv`, `site-packages`, `translations`, ressurser for ferdighetsmaler) og `.NET` notatbøker som standard, og støtter `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, og `-Python`.
- **Kursnavigasjon.** La til lenker til forrige/og neste leksjon for leksjon 11–15 (som tidligere manglet) slik at hele kurset kobles sammen fra 00 til 18 i begge retninger.
- **Nye miniatyrbilder.** Miniatyrbilder for leksjon 16 og 17, pluss et oppdatert sosialt bilde for repoet [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (viser nå de to nye leksjonene og `aka.ms/ai-agents-beginners` URL-en).
- **Avhengigheter** ([requirements.txt](../../requirements.txt)): la til `foundry-local-sdk` og `chromadb` for leksjon 17.

### Endret

- **Hoved- [README.md](./README.md)** leksjonstabell: leksjon 16 og 17 lenker nå til innholdet sitt (tidligere «Kommer snart»); repo-bildet er oppdatert til `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: la til leksjon 16 og 17 i leksjonsoversikten og læringsløpene, samt et avsnitt om «Validering av distribuerte agenter med røykprøver».
- **[AGENTS.md](./AGENTS.md)**: oppdaterte antallet leksjoner/beskrivelse (00–18), la til et avsnitt om validering med røykprøver og la til eksempler på navngiving av eksempler for leksjon 16/og 17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "«Forrige leksjon» peker nå på leksjon 17 (tidligere leksjon 15), og fullfører lenkekjeden.
- **Standardiserte modellreferanser til modeller som ikke er avviklet.** Erstattet alle `gpt-4o` / `gpt-4o-mini` referanser gjennom hele kurset (dokumentasjonen, `.env.example`, Python/.NET-notatbøker og eksempler) med `gpt-4.1-mini` — `gpt-4o` (alle versjoner) avvikles i 2026. Eksempelet på modellruting i leksjon 16 beholder en liten/– stor kontrast ved bruk av `gpt-4.1-mini` (liten) og `gpt-4.1` (stor). Python-notatbøkene velger nå modell fra miljøvariabler (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) i stedet for å hardkode et modellnavn.

### Merknader og kjente begrensninger

- **Test autorisasjonen.** Konfigurer Azure OIDC-hemmelighetene (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) og tilordne arbeidsbelastningsidentiteten **Foundry Agent Consumer** til hver målagent, eller på prosjektnivå når du tester flere agenter. Arbeidsflytidentiteten trenger ikke utviklerens **Foundry User** rolle. Se [tester/README.md](./tests/README.md).
- **Leksjon 17 er kun lokal.** Den har ikke noe Foundry Responses-endepunkt, så handlingen for røyketest gjelder ikke. Valider den ved å kjøre notatboken på arbeidsstasjonen din.

## [Released] — 2026-07-06

Denne utgivelsen migrerer kurset til **Azure OpenAI Responses API**, standardiserer produktnavngivningen til **Microsoft Foundry** og **Microsoft Agent Framework (MAF)**, avvikler GitHub Models, oppdaterer SDK-versjoner og legger til nytt innhold om lokale modeller og verting av andre rammeverk på Foundry.

### Lagt til

- **Migreringsferdighet** — Installerte [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (fra [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) under `.agents/skills/`, inkludert referansene og skannerskriptet.
- **Foundry Local (kjør modeller på enheten)** — Ny del «Alternativ leverandør: Foundry Local» i [00-course-setup/README.md](./00-course-setup/README.md) som dekker installasjon (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`og tilkobling `FoundryLocalManager` til Microsoft Agent Framework via `OpenAIChatClient`.
- **Verting av LangChain / LangGraph-agenter på Microsoft Foundry** — Ny del i [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) samt et kjørbart eksempel [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) som bruker `langchain-azure-ai[hosting]` og `ResponsesHostServer` (protokollen `/responses` protokollen), basert på [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Ny del «Eksempel fra virkeligheten: Microsoft Project Opal» i [15-browser-use/README.md](./15-browser-use/README.md) som presenterer Opal som en bedriftsagent for datamaskinbruk og knytter den til kurskonsepter (menneske i løkken, tillit/sikkerhet, planlegging, ferdigheter).
- **Andre Python-eksempel for leksjon 02** — La til [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (se «Endret» — migrert fra den tidligere Semantic Kernel-notatboken) og lenket til den i leksjonens README.
- **Modeller og leverandører** del lagt til i [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Endret

- **Chat Completions → Responses API (Python).** Eksempler som kalte modellen direkte, ble migrert fra Chat Completions til Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), ved bruk av `OpenAI` klienten mot det stabile Azure OpenAI `/openai/v1/` endepunktet (ikke `api_version`). Berørte eksempler omfatter:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — den fullstendige gjennomgangen av funksjonskall (verktøyskjemaet flatet ut til Responses-formatet, og verktøyresultater returneres som `function_call_output`, `max_output_tokens`, osv.).
- **GitHub Models → Azure OpenAI.** GitHub Models er avviklet (avvikles **juli 2026**) og støtter ikke Responses API. Alle kodebaner for GitHub Models ble konvertert til Azure OpenAI / Microsoft Foundry i Python- og .NET-eksemplene:
  - Python: arbeidsflytnotatbøkene for leksjon 08 (`01`–`03`), leksjon 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + tilhørende `.md` dokumentasjon og dotNET-arbeidsflytnotatbøkene for leksjon 08/`.md` (`01`–`03`) bruker nå `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` med `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Den tidligere `02-semantic-kernel.ipynb` ble skrevet om til å bruke Microsoft Agent Framework med Azure OpenAI (Responses API) og fikk nytt navn til `02-python-agent-framework-azure-openai.ipynb`.
- **Standardisert på `FoundryChatClient` + `as_agent`.** README- og notatbokkode som refererte til `AzureAIProjectAgentProvider` ble standardisert til det kanoniske mønsteret som brukes av leksjon 01 og rammeverkets egne eksempler: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` med `provider.as_agent(...)`. Oppdatert i README-filene og notatbøkene for leksjon 02–14 (f.eks. minne i leksjon 13, alle notatbøkene for leksjon 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Produktnavngivning.** Endret gjennom hele det engelske innholdet:
  - «Azure AI Foundry» / «Azure AI Studio» → **Microsoft Foundry**
  - «Azure AI Agent Service» → **Microsoft Foundry Agent Service**
  - (Uendret: «Azure OpenAI», «Azure AI Search», «Azure AI Inference» og navn på miljøvariabler.)
- **Avhengigheter** ([requirements.txt](../../requirements.txt)):
  - Festet versjon `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Festet versjon `openai>=1.108.1` (minimumskrav for Responses API).
  - Fjernet `azure-ai-inference` (ble bare brukt av de migrerte GitHub Models-eksemplene).
- **Miljøkonfigurasjon** ([.env.example](../../.env.example)): fjernet GitHub Models-variablene (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); la til `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`og valgfri `AZURE_OPENAI_API_KEY`; oppdaterte navngivningen til Microsoft Foundry.
- **Dokumentasjon** — Oppdaterte [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)og [STUDY_GUIDE.md](./STUDY_GUIDE.md) for det ovennevnte (oppsettmiljøvariabler, verifiseringssnutt, leverandørveiledning, navngivning).

### Fjernet

- introduksjonstrinn og miljøvariabler for GitHub Models fra oppsettsdokumentasjonen (erstattet av Azure OpenAI / Microsoft Foundry).

### Sikkerhet / Personvern (opprydding i offentlig deling)

- Fjernet kjøringsutdata fra Jupyter-notatbøker som lekket en ekte **Azure-abonnements-ID**, ressursgruppe- / ressursnavn og Bing-tilkoblings-ID, samt utviklerens **lokale filbaner og brukernavn**, i:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Bekreftet at det ikke finnes API-nøkler, tokener, abonnements-ID-er eller personlige filbaner i det sporede engelske innholdet (de `GITHUB_TOKEN` gjenværende referansene er GitHub Actions-tokenet i arbeidsflyter og PAT-en for GitHub MCP-serveren i oppsettet for leksjon 11 — begge er legitime og uten tilknytning til GitHub Models).

### Merknader og kjente begrensninger

- **Ikke kjørt/kompilert.** Dette er opplæringseksempler oppdatert for korrekt API-/navngivning. De ble ikke kjørt mot aktive Azure-ressurser, og .NET-eksemplene ble ikke kompilert i dette miljøet. Valider mot din egen Microsoft Foundry / Azure OpenAI-distribusjon.
- **Modellimplementeringen må støtte Responses API.** Bruk en distribusjon som `gpt-4.1-mini`, `gpt-4.1`, eller en `gpt-5.x` modell. Eldre modeller støtter grunnleggende Responses-funksjonalitet, men ikke alle funksjoner.
- **Versjon av agentrammeverket.** Eksemplene retter seg mot den nyeste MAF-versjonen (`>=1.10.0`). Det kanoniske kallet for oppretting av agent er `client.as_agent(...)`. API-ene ble validert mot rammeverkets publiserte dokumentasjon og en installert versjon. Hvis du låser til en annen versjon, må du kontrollere at metodene er tilgjengelige (`as_agent` mot `create_agent`).
- **Arbeidsflytnotatbok 04 for leksjon 08** beholder med hensikt `AzureAIAgentClient` (fra `agent-framework-azure-ai`) fordi den bruker vertede verktøy i Microsoft Foundry Agent Service (Bing-grunnlag, kodefortolker); den er allerede basert på Responses API.
- **.Standarddistribusjon for .NET.** To .NET-arbeidsflyteksempler for leksjon 08 hadde tidligere hardkodet en bestemt modell; nå bruker de som standard `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Hvis et eksempel er avhengig av multimodal/synsinndata, angir du `AZURE_OPENAI_DEPLOYMENT` til en egnet modell.
- **Foundry Local** tilbyr et OpenAI-kompatibelt **Chat Completions** endepunkt og er ment for lokal utvikling. Bruk Azure OpenAI / Microsoft Foundry for hele funksjonssettet i Responses API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->