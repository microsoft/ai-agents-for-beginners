# Endringslogg

Alle viktige endringer i kurset **AI Agents for Beginners** er dokumentert i denne filen.

## [Utgitt] — 2026-12-07

### Lagt til

- **Veiledning for Azure-pålogging med personlig konto** i [Klargjøring av kurset](./00-course-setup/README.md), inkludert valg av leier, valgfri festing av leier, tilgang til Foundry-prosjekt, bekreftelse av oppsett og feilsøking av autentisering.
- **Kjørbare eksempler på Foundry-promptagenter og Copilot-harness** i leksjon 02, sammen med veiledning som sammenligner promptagenter, vertsbaserte agenter og andre Microsoft-agenttyper.
- **Valgfrie eksterne A2A-avhengigheter** i [Leksjon 11](./11-agentic-protocols/README.md), skilt fra standardinstallasjonen for kurset fordi arbeidsflyt-notatboken demonstrerer samarbeid i prosessen.
- **Rettet det samtidige reiseeksemplet i leksjon 08** slik at planleggeren fungerer uavhengig, hvert strømmede svar merkes med utfører-ID-en sin, og veiledningen samsvarer med notatbokens fan-out-graf og forklarer når en sekvensiell avhengighet bør brukes.

### Endret

- **Oppdatert kursoversikt og læringsveiledning** i hoved-README-filen og [Studieveiledningen](./STUDY_GUIDE.md), med tydeligere beskrivelser av Foundry-, direkte Azure OpenAI- og lokale leverandørbaner, og lenker til forutsetningene for leksjonene.
- **Standardisert autentisering for Python Agent Framework-notatbøker som bruker Foundry** med Azure CLI-legitimasjon, valgfri angivelse av leier og nyttige forhåndskontroller. Ingen aktive Azure-innstillinger eller legitimasjon er inkludert.
- **Oppdatert standardversjonene for SDK-avhengigheter** og dokumentert den valgfrie A2A-adapteren og SDK-en separat i `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Migrert MCP-serveren i leksjon 11 til MCP SDK 2.x-API-et `MCPServer`**, oppdatert den direkte klienten for `streamable_http_client`, og isolert MCP 1.x-avhengighetene for Chainlit-demoen. Protokolleksemplet demonstrerer fremdrift og behovsavklaring uten foreldede varsler om prøvetaking eller logging initiert av serveren.
- **Rettet veiledningen for autorisasjon av røyktester** slik at den bruker Foundry Agent Consumer for arbeidslastidentiteten i stedet for utviklerens Foundry User-rolle.

### Validering og begrensninger

- Gjeldende rotavhengighetssett og det isolerte avhengighetssettet for Chainlit ble løst uten problemer med `pip install --dry-run`; publiserte pakkeindekser bekreftet at de fastlåste versjonene av Agent Framework, Azure og MCP er oppdaterte.
- Seks tester av MCP-hendelseslageret bestod. En loopback-integrasjonstest med MCP SDK 2.3.0 viste verktøyene, godtok behovsavklaring, kjørte alle de tre serververktøyene og mottok fremdriftsanrop; den samtidige reisegrafen bestod også med Agent Framework Core 1.26.0 ved bruk av lokale testagenter.
- Tidligere live-validering omfattet ti sentrale Python Agent Framework-notatbøker og eksemplene på promptagenter og harness i leksjon 02, og fem fokuserte autentiseringstester bestod. Dette ble gjort før den nåværende oppdateringen av avhengigheter og beviser ikke at alle notatbøkene fungerer med de gjeldende versjonene.
- Det valgfrie A2A-paret med pakker bestod avhengighetskontrollene og lokal klientkonstruksjon. Ekstern A2A-kompatibilitet ble ikke testet.
- Pålogging med personlig konto, kjøring av vertsbasert Foundry, kjøring av Azure-baserte notatbøker, Bing-tilkoblingsarbeidsflyten i leksjon 08 og distribusjon av vertsbaserte agenter ble ikke live-testet; arbeidsflyten i leksjon 08 ble kjørt med lokale testagenter.
- Ingen aktive prosjektinnstillinger eller legitimasjon ble lagt til, og oversettelsesfiler ble ikke endret.

## [Utgitt] — 2026-12-02

### Lagt til

- **Oversikt over Microsoft-agenttyper** i [Leksjon 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): sammenligningstabeller for deklarative agenter og agenter med egendefinert motor i Microsoft 365 Copilot, samt promptagenter, stemmebaserte promptagenter og vertsbaserte agenter i Microsoft Foundry; veiledning om kjøretid for Microsoft Copilot harness (forhåndsversjon); en veiledning for valg og tre kontrollspørsmål.
- **Krysslenker** fra [Leksjon 01](./01-intro-to-ai-agents/README.md), [Leksjon 14](./14-microsoft-agent-framework/README.md) og [Leksjon 16](./16-deploying-scalable-agents/README.md), i tillegg til lenker til kontekstteknikk og minne i leksjon 12 og 13.

### Endret

- **Tjenesteveiledningen i leksjon 02** bruker nå Microsoft Foundry Agent Service (tidligere Azure AI Agent Service), fjerner den generelle påstanden om offentlig forhåndsversjon, skiller kursets V2-stakk fra eldre SDK-eksempler med tråd/kjøring og lenker til oppdatert dokumentasjon.
- **Veiledningen om hosting i leksjon 16** skiller nå mellom å eie orkestreringen i en vertsbasert agent og Foundry-administrert orkestrering i en promptagent. Forhåndsversjonen av Microsoft Copilot harness anbefales ikke for produksjonsarbeidslaster.
- **Rettelser basert på oppdaterte kilder** inkluderer Work IQ Dev Tools som anbefalt pro-kodebane for støttede scenarier med deklarative Microsoft 365-agenter, og muligheten i Copilot Studio til å opprette en agent drevet av harness fra en agent med standard-harness.

### Merknader og kjente begrensninger

- Deklarative arbeidsflyter i Foundry (forhåndsversjon) ble avviklet **1. desember 2026**; oversikten viser til kodebasert orkestrering med Microsoft Agent Framework og veiledning for migrering.
- Kilder kontrollert **2. desember 2026**. Kodeeksempler, notatbøker, avhengigheter og CI er uendret. Co-op Translator tar seg av oversettelser og oversatte bilder etter sammenslåing.

## [Utgitt] — 2026-07-14

Denne utgivelsen flytter kurset bort fra to nylig foreldede modeller, migrerer de gjenværende notatbøkene fra leksjonene til det stabile Microsoft Agent Framework-API-et og validerer Python-notatbøkene mot en aktiv Microsoft Foundry-distribusjon.

### Endret

- **Gikk bort fra foreldede modeller (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Både `gpt-4.1` og `gpt-4.1-mini` er nå foreldet (publisert avviklingsdato **14. oktober 2026**). Erstattet alle referanser i kurset (dokumentasjon, `.env.example`, Python/.NET-notatbøker og eksempler) med den ikke-foreldede `gpt-5-mini`. Eksemplet på modellruting i leksjon 16 beholder kontrasten mellom liten og stor ved å bruke `gpt-5-nano` (liten) og `gpt-5-mini` (stor). Tredjepartsfiler levert med kilden ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), historisk tekst om GitHub Models og merknadene om funksjonalitet for `azure-openai-to-responses`-ferdigheten ble med vilje ikke endret.
- **Overleveringsnotatboken i leksjon 14 migrert til det stabile API-et.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) bruker nå `agent_framework.orchestrations.HandoffBuilder` med `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, strømming basert på `event.type` og `FoundryChatClient` (erstatter symbolene `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent`, som ble fjernet før 1.0).
- **Notatboken for menneske-i-løkken i leksjon 14 migrert til det stabile API-et.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) setter nå arbeidet på pause via `ctx.request_info(...)` + `@response_handler` (erstatter `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`, som ble fjernet), bygger med `WorkflowBuilder(start_executor=..., output_executors=[...])`, styrer strukturert utdata gjennom `default_options={"response_format": ...}` og bruker et skriptet svar, slik at notatboken kjører uten tilsyn (ingen blokkerende `input()`).
- **Miljøkonfigurasjon** ([.env.example](../../.env.example)): endret modellutrullingsnavnene til `gpt-5-mini`; la til `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (modellruting i leksjon 16) og den tidligere manglende `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (nettleserbruk i leksjon 15).
- **Avhengigheter** ([requirements.txt](../../requirements.txt)): festet `agent-framework`, `agent-framework-foundry` og `agent-framework-openai` til `~=1.10.0` for et konsistent og validert sett (1.11.0 inneholder eksperimentelle, inkompatible endringer i grensesnittene disse leksjonene bruker).

### Merknader og kjente begrensninger

- **Validert mot aktiv Microsoft Foundry.** Python-notatbøkene ble kjørt uten grafisk grensesnitt med `nbconvert` mot et Microsoft Foundry-prosjekt som brukte `gpt-5-mini` (og `gpt-5-nano` for modellruting i leksjon 16). Distribuer tilsvarende ikke-foreldede modeller i ditt eget prosjekt; notatbøkene leser utrullingsnavnet fra `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Noen leksjoner krever fortsatt ekstra ressurser.** Leksjon 05 trenger Azure AI Search; Bing-forankringsarbeidsflyten i leksjon 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) trenger en Bing-tilkobling og vertsbaserte verktøy fra Microsoft Foundry Agent Service; leksjon 13 (Cognee) og leksjon 17 (Foundry Local) trenger egne kjøremiljøer.

## [Utgitt] — 2026-07-13

Denne utgivelsen legger til to nye leksjoner som fullfører distribusjonsløpet — fra skalering av agenter opp til Microsoft Foundry til nedskalering til én enkelt arbeidsstasjon — i tillegg til en røyk-testpipeline, oppdatert kursnavigasjon, nye ferdigheter for lærende og oppdatert profilering.

### Lagt til

- **Leksjon 16 — Distribuere skalerbare agenter med Microsoft Foundry.** Ny leksjon [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) og kjørbar notatbok [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) som bygger en kundestøtteagent for produksjon (verktøy, RAG, minne, modellruting, svarbufring, menneskelig godkjenning, en evalueringsport og OpenTelemetry-sporing), med Mermaid-diagrammer for utvikling/distribusjon/kjøretid, en kunnskapstest, en oppgave og en utfordring.
- **Leksjon 17 — Opprette lokale AI-agenter med Foundry Local og Qwen.** Ny leksjon [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) og notatbok [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) som bygger en teknisk assistent som kjører fullstendig på enheten (Qwen-funksjonskall via Foundry Local, sandkassebaserte filverktøy, lokal RAG med Chroma og valgfri lokal MCP), med diagrammer for kun lokal bruk / lokal RAG / verktøykall, en kunnskapstest, en oppgave og en utfordring.
- **Røyk-testpipeline.** Ny arbeidsflyt for [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test), [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml), samt kataloger per leksjon under [tests/](./tests/README.md) for agentene som kan distribueres i leksjon 01, 04, 05 og 16, med en README-indeks som knytter hver katalog til leksjonen og navnet på den vertsbaserte agenten. Leksjon 16 får en del kalt «Validering av en distribuert agent med røyktester»; leksjon 01/04/05 får en valgfri henvisning til røyktester.
- **Ferdigheter for lærende.** Nye Agent Skills under `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (som samler veiledningen fra leksjon 16 og 17), og [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (hvordan du validerer notatbokeksemplene mot et aktivt Microsoft Foundry- / Azure OpenAI-oppsett).
- **Kjører for validering av notatbøker.** Ny [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) som kjører hver Python-notatbok uten grafisk grensesnitt med `nbconvert` og skriver ut en PASS/FAIL-matrise (samt `results.json`). Den finner automatisk roten til repositoriet og Python, utelater notatbøker som ikke tilhører kurset (`.venv`, `site-packages`, `translations`, malressurser for ferdigheter) og `.NET`-notatbøker som standard, og støtter `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet` og `-Python`.
- **Kursnavigasjon.** La til lenker til forrige/neste leksjon i leksjon 11–15 (manglet tidligere), slik at hele kurset er lenket fra 00 → 18 i begge retninger.
- **Nye miniatyrbilder.** Miniatyrbilder for leksjon 16 og 17, samt et oppdatert sosialt bilde for repositoriet [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (nå med omtale av de to nye leksjonene og `aka.ms/ai-agents-beginners`-URL-en).
- **Avhengigheter** ([requirements.txt](../../requirements.txt)): la til `foundry-local-sdk` og `chromadb` for leksjon 17.

### Endret

- **Leksjonstabellen i hovedfilen [README.md](./README.md)**: leksjon 16 og 17 lenker nå til innholdet sitt (tidligere «Kommer snart»); bildet for repositoriet ble oppgradert til `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: la til leksjon 16 og 17 i veiledningen for hver enkelt leksjon og læringsløpene, samt en del kalt «Validering av distribuerte agenter med røyktester».
- **[AGENTS.md](./AGENTS.md)**: oppdaterte antallet leksjoner og beskrivelsen (00–18), la til en del om validering med røyktester og eksempler på navngivning av eksempler fra leksjon 16/17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: «Forrige leksjon» viser nå til leksjon 17 (var leksjon 15), og kjeden er dermed komplett.
- **Standardiserte modellreferanser til modeller som ikke er foreldet.** Erstattet alle referanser til `gpt-4o` / `gpt-4o-mini` i hele kurset (dokumentasjon, `.env.example`, Python/.NET-notatbøker og eksempler) med `gpt-4.1-mini` — `gpt-4o` (alle versjoner) fases ut i 2026. Eksempelet på modellruting i leksjon 16 beholder en kontrast mellom liten og stor modell ved å bruke `gpt-4.1-mini` (liten) og `gpt-4.1` (stor). Python-notatbøkene velger nå modell fra miljøvariabler (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) i stedet for å hardkode et modellnavn.

### Merknader og kjente begrensninger

- **Autorisasjon for røyketest.** Konfigurer Azure OIDC-hemmelighetene (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) og tildel arbeidslastidentiteten rollen **Foundry Agent Consumer** for hver målagent, eller på prosjektnivå når du tester flere agenter. Arbeidsflytidentiteten trenger ikke utviklerens **Foundry User**-rolle. Se [tests/README.md](./tests/README.md).
- **Leksjon 17 kan bare kjøres lokalt.** Den har ikke noe Foundry Responses-endepunkt, så handlingen for røyketest gjelder ikke; valider den ved å kjøre notatboken på arbeidsstasjonen din.

## [Utgitt] — 2026-07-06

Denne utgivelsen migrerer kurset til **Azure OpenAI Responses API**, standardiserer produktnavnene til **Microsoft Foundry** og **Microsoft Agent Framework (MAF)**, avvikler GitHub Models, oppdaterer SDK-versjoner og legger til nytt innhold om lokale modeller og hosting av andre rammeverk på Foundry.

### Lagt til

- **Migreringsferdighet** — Installerte Agent Skill [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) (fra [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) under `.agents/skills/`, inkludert referansene og skannerskriptet.
- **Foundry Local (kjør modeller på enheten)** — Ny del med tittelen "Alternative Provider: Foundry Local" i [00-course-setup/README.md](./00-course-setup/README.md), som dekker installasjon (`winget` / `brew`), `foundry model run`, `foundry-local-sdk` og tilkobling av `FoundryLocalManager` til Microsoft Agent Framework via `OpenAIChatClient`.
- **Hosting av LangChain- / LangGraph-agenter på Microsoft Foundry** — Ny del i [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md), pluss et kjørbart eksempel [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) som bruker `langchain-azure-ai[hosting]` og `ResponsesHostServer` (protokollen `/responses`), basert på [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Ny del med tittelen "Real-World Example: Microsoft Project Opal" i [15-browser-use/README.md](./15-browser-use/README.md), som presenterer Opal som en agent for datamaskinbruk i bedrifter og knytter den til konsepter fra kurset (menneske i loopen, tillit/sikkerhet, planlegging, ferdigheter).
- **Andre Python-eksempel for leksjon 02** — La til [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (se «Endret» — migrert fra den tidligere Semantic Kernel-notatboken) og lenket til den i leksjonens README.
- La til delen **Modeller og leverandører** i [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Endret

- **Chat Completions → Responses API (Python).** Eksempler som kalte modellen direkte, ble migrert fra Chat Completions til Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), med `OpenAI`-klienten mot det stabile Azure OpenAI-endepunktet `/openai/v1/` (ingen `api_version`). Berørte eksempler inkluderer:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — den fullstendige gjennomgangen av funksjonskall (verktøyskjemaet er tilpasset Responses-formatet, verktøyresultater returneres som `function_call_output`, `max_output_tokens` osv.).
- **GitHub Models → Azure OpenAI.** GitHub Models er foreldet (avvikles **juli 2026**) og støtter ikke Responses API. Alle kodespor for GitHub Models ble konvertert til Azure OpenAI / Microsoft Foundry i Python- og .NET-eksemplene:
  - Python: arbeidsflytnotatbøkene for leksjon 08 (`01`–`03`), leksjon 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + tilhørende dokumentasjon for `.md`, samt dotNET-arbeidsflytnotatbøkene/`.md` for leksjon 08 (`01`–`03`), bruker nå `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` med `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Den tidligere `02-semantic-kernel.ipynb` ble skrevet om for å bruke Microsoft Agent Framework med Azure OpenAI (Responses API) og fikk navnet `02-python-agent-framework-azure-openai.ipynb`.
- **Standardisert på `FoundryChatClient` + `as_agent`.** README-filer og kode i notatbøker som refererte til `AzureAIProjectAgentProvider`, ble standardisert på det kanoniske mønsteret som brukes i leksjon 01 og rammeverkets egne eksempler: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` med `provider.as_agent(...)`. Oppdatert i README-filene og notatbøkene for leksjon 02–14 (f.eks. minne i leksjon 13, alle notatbøkene for leksjon 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Produktnavn.** Endret gjennom hele det engelske innholdet:
  - «Azure AI Foundry» / «Azure AI Studio» → **Microsoft Foundry**
  - «Azure AI Agent Service» → **Microsoft Foundry Agent Service**
  - (Uendret: «Azure OpenAI», «Azure AI Search», «Azure AI Inference» og navn på miljøvariabler.)
- **Avhengigheter** ([requirements.txt](../../requirements.txt)):
  - Festet versjonene for `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Festet versjonen for `openai>=1.108.1` (minimumskrav for Responses API).
  - Fjernet `azure-ai-inference` (ble bare brukt av de migrerte GitHub Models-eksemplene).
- **Miljøkonfigurasjon** ([.env.example](../../.env.example)): fjernet GitHub Models-variablene (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); la til `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT` og valgfri `AZURE_OPENAI_API_KEY`; oppdaterte navngivingen til Microsoft Foundry.
- **Dokumentasjon** — Oppdaterte [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md) og [STUDY_GUIDE.md](./STUDY_GUIDE.md) i tråd med det ovennevnte (oppsett av miljøvariabler, verifiseringssnutt, veiledning om leverandører, navngiving).

### Fjernet

- Introduksjonstrinn og miljøvariabler for GitHub Models fra oppsettdokumentasjonen (erstattet av Azure OpenAI / Microsoft Foundry).

### Sikkerhet / personvern (opprydding før offentlig deling)

- Fjernet utdata fra kjøring av Jupyter-notatbøker som avslørte en ekte **Azure-abonnements-ID**, navn på ressursgrupper/-ressurser og Bing-tilkoblings-ID, samt utviklerens **lokale filbaner og brukernavn**, fra:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Bekreftet at ingen API-nøkler, tokener, abonnements-ID-er eller personlige filbaner finnes igjen i det sporede engelske innholdet (referansene til `GITHUB_TOKEN` som står igjen, gjelder GitHub Actions-tokenet i arbeidsflyter og PAT-en for GitHub MCP-serveren i oppsettet for leksjon 11 — begge er legitime og ikke relatert til GitHub Models).

### Merknader og kjente begrensninger

- **Ikke kjørt/kompilert.** Dette er opplæringseksempler som er oppdatert for å sikre riktige API-er og navn; de ble ikke kjørt mot aktive Azure-ressurser, og .NET-eksemplene ble ikke kompilert i dette miljøet. Valider dem mot din egen Microsoft Foundry- / Azure OpenAI-distribusjon.
- **Modellutrullingen må støtte Responses API.** Bruk en utrulling som `gpt-4.1-mini`, `gpt-4.1` eller en `gpt-5.x`-modell. Eldre modeller støtter grunnleggende Responses-funksjonalitet, men ikke alle funksjoner.
- **Versjon av agentrammeverket.** Eksemplene er laget for den nyeste MAF-versjonen (`>=1.10.0`). Det kanoniske kallet for å opprette en agent er `client.as_agent(...)`; API-ene ble validert mot rammeverkets publiserte dokumentasjon og en installert versjon. Hvis du låser til en annen versjon, må du bekrefte at metodene er tilgjengelige (`as_agent` kontra `create_agent`).
- **Arbeidsflytnotatbok 04 for leksjon 08** beholder med hensikt `AzureAIAgentClient` (fra `agent-framework-azure-ai`), fordi den bruker verktøy driftet av Microsoft Foundry Agent Service (Bing grounding, kodefortolker); den er allerede basert på Responses.
- **Standarddistribusjon for .NET.** To dotNET-arbeidsflyteksempler for leksjon 08 hardkodet tidligere en bestemt modell; nå bruker de som standard `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Hvis et eksempel er avhengig av multimodale inndata/synsinndata, angir du `AZURE_OPENAI_DEPLOYMENT` til en egnet modell.
- **Foundry Local** tilbyr et OpenAI-kompatibelt endepunkt for **Chat Completions** og er beregnet på lokal utvikling; bruk Azure OpenAI / Microsoft Foundry for hele funksjonssettet i Responses API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->