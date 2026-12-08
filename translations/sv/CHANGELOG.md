# Ändringslogg

Alla viktiga ändringar i kursen **AI-agenter för nybörjare** dokumenteras i den här filen.

## [Släppt] — 2026-12-07

### Tillagt

- **Vägledning för inloggning med Azure-konto** i [Kurskonfigurationen](./00-course-setup/README.md), inklusive val av klientorganisation, valfri fastlåsning av klientorganisation, åtkomst till Foundry-projekt, verifiering av konfiguration och felsökning av autentisering.
- **Körbara exempel på Foundry-promptagenter och Copilot-harnesk** i lektion 02, tillsammans med vägledning som jämför promptagenter, värdbaserade agenter och andra Microsoft-agenttyper.
- **Valfria fjärrberoenden för A2A** i [Lektion 11](./11-agentic-protocols/README.md), åtskilda från kursens standardinstallation eftersom arbetsflödesanteckningsboken demonstrerar samarbete inom samma process.
- **Det samtidiga reseexemplet i lektion 08 korrigerades** så att planeraren fungerar självständigt, varje strömmat svar märks med sitt executor-ID och guiden överensstämmer med anteckningsbokens förgreningsgraf och förklarar när ett sekventiellt beroende ska användas.

### Ändrat

- **Kursöversikten och inlärningsvägledningen uppdaterades** i huvud-README-filen och [Studieguide](./STUDY_GUIDE.md), med förtydliganden om Foundry, direkt Azure OpenAI och lokala leverantörsalternativ samt länkar till lektionsförutsättningar.
- **Autentiseringen standardiserades för Python Agent Framework-anteckningsböcker med Foundry** med Azure CLI-autentiseringsuppgifter, valfri målklientorganisation och användbara kontroller före körning. Inga aktiva Azure-inställningar eller autentiseringsuppgifter ingår.
- **Standardversionerna av SDK-beroenden uppdaterades** och den valfria A2A-adaptern och SDK:n dokumenterades separat i `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **MCP-servern i lektion 11 migrerades till MCP SDK 2.x-API:t `MCPServer`**, dess direkta klient uppdaterades för `streamable_http_client` och MCP 1.x-beroendena för Chainlit-demonstrationen isolerades. Protokollexemplet demonstrerar förlopp och begäran om information utan inaktuella aviseringar om provtagning eller loggning som initieras av servern.
- **Vägledningen om auktorisering för röktester korrigerades** så att Foundry Agent Consumer används för arbetsbelastningens identitet i stället för utvecklarens Foundry User-roll.

### Validering och begränsningar

- De aktuella beroendeuppsättningarna i roten och den isolerade Chainlit-miljön löstes utan problem med `pip install --dry-run`; publicerade paketindex bekräftade att de låsta versionerna av Agent Framework, Azure och MCP är aktuella.
- Sex tester för MCP-händelselagring godkändes. En loopback-integreringskörning med MCP SDK 2.3.0 listade verktygen, accepterade en begäran om information, körde alla tre serververktygen och tog emot återanrop för förlopp; den samtidiga resegraphen godkändes också med Agent Framework Core 1.26.0 med hjälp av lokala testagenter.
- Tidigare livevalidering omfattade tio centrala Python Agent Framework-anteckningsböcker och exemplen på promptagenter och harnesk i lektion 02, med fem godkända fokuserade autentiseringstester. Den föregår den aktuella uppdateringen av beroenden och visar inte att alla anteckningsböcker fungerar med de aktuella låsta versionerna.
- Det valfria A2A-paketparet klarade beroendekontrollerna och lokal klientkonstruktion. Fjärrinteroperabilitet för A2A testades inte.
- Inloggning med personligt konto, körning av värdbaserad Foundry, körning av Azure-baserade anteckningsböcker, arbetsflödet för Bing-anslutning i lektion 08 och distribution av värdbaserade agenter testades inte live; arbetsflödet i lektion 08 provades med lokala testagenter.
- Inga aktiva projektinställningar eller autentiseringsuppgifter lades till, och översättningsfiler ändrades inte.

## [Släppt] — 2026-12-02

### Tillagt

- **Översikt över Microsoft-agenttyper** i [Lektion 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): jämförelsetabeller för deklarativa agenter och agenter med anpassad motor i Microsoft 365 Copilot samt promptagenter, röstbaserade promptagenter och värdbaserade agenter i Microsoft Foundry; vägledning om körmiljön för Microsoft Copilot-harnesk (förhandsversion); en vägledning för val och tre kunskapsfrågor.
- **Korslänkar** från [Lektion 01](./01-intro-to-ai-agents/README.md), [Lektion 14](./14-microsoft-agent-framework/README.md) och [Lektion 16](./16-deploying-scalable-agents/README.md), samt länkar till kontextteknik och minne i lektionerna 12 och 13.

### Ändrat

- **Tjänstevägledningen för lektion 02** använder nu Microsoft Foundry Agent Service (tidigare Azure AI Agent Service), tar bort det generella påståendet om offentlig förhandsversion, skiljer kursens V2-stack från äldre exempel på tråd-/körnings-SDK och länkar till aktuell dokumentation.
- **Vägledningen om värdtjänster i lektion 16** skiljer nu mellan att äga orkestreringen i en värdbaserad agent och Foundry-hanterad orkestrering i en promptagent. Förhandsversionen av Microsoft Copilot-harnesk rekommenderas inte för produktionsarbetsbelastningar.
- **Korrigeringar baserade på aktuella källor** inkluderar Work IQ Dev Tools som den rekommenderade pro-code-vägen för scenarier med deklarativa agenter i Microsoft 365 som stöds, samt Copilot Studios möjlighet att skapa en harneskdriven agent från en agent med standardharnesk.

### Kommentarer och kända begränsningar

- Foundry-deklarativa arbetsflöden (förhandsversion) avvecklades den **1 december 2026**; översikten hänvisar till Microsoft Agent Frameworks kodbaserade orkestrering och migreringsvägledning.
- Källorna kontrollerades den **2 december 2026**. Kodexempel, anteckningsböcker, beroenden och CI är oförändrade. Översättningar och översatta bilder lämnas till Co-op Translator efter sammanslagningen.

## [Släppt] — 2026-07-14

Den här utgåvan flyttar kursen från två nyligen föråldrade modeller, migrerar de återstående lektionsanteckningsböckerna till det stabila Microsoft Agent Framework-API:t och validerar Python-anteckningsböckerna mot en aktiv Microsoft Foundry-distribution.

### Ändrat

- **Lämnade föråldrade modeller (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Både `gpt-4.1` och `gpt-4.1-mini` är nu föråldrade (publicerat avvecklingsdatum **14 oktober 2026**). Alla förekomster i kursen (dokumentation, `.env.example`, Python-/ .NET-anteckningsböcker och exempel) ersattes med den icke-föråldrade `gpt-5-mini`. Exemplet på modellroutning i lektion 16 behåller en kontrast mellan en liten och en stor modell med `gpt-5-nano` (liten) och `gpt-5-mini` (stor). Tredjepartsfiler som följde med leverantörspaketet ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), historisk GitHub Models-text och kapacitetsanteckningarna i färdigheten `azure-openai-to-responses` lämnades avsiktligt oförändrade.
- **Överlämningsanteckningsboken i lektion 14 migrerades till det stabila API:t.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) använder nu `agent_framework.orchestrations.HandoffBuilder` med `.with_start_agent(...)`, strömning baserad på `HandoffAgentUserRequest.create_response(...)` och `event.type` samt `FoundryChatClient` (ersätter de borttagna symbolerna `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` från före version 1.0).
- **Anteckningsboken om människa-i-loopen i lektion 14 migrerades till det stabila API:t.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) pausar nu via `ctx.request_info(...)` + `@response_handler` (ersätter de borttagna `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), bygger med `WorkflowBuilder(start_executor=..., output_executors=[...])`, hanterar strukturerade utdata via `default_options={"response_format": ...}` och använder ett skriptat svar så att anteckningsboken körs utan tillsyn (ingen blockerande `input()`).
- **Miljökonfiguration** ([.env.example](../../.env.example)): ändrade modellernas distributionsnamn till `gpt-5-mini`; lade till `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (modellroutning i lektion 16) och det tidigare saknade `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (browser-use i lektion 15).
- **Beroenden** ([requirements.txt](../../requirements.txt)): låste `agent-framework`, `agent-framework-foundry` och `agent-framework-openai` till `~=1.10.0` för en konsekvent, validerad uppsättning (1.11.0 innehåller experimentella inkompatibla ändringar i de gränssnitt som används i dessa lektioner).

### Kommentarer och kända begränsningar

- **Validerat mot aktiv Microsoft Foundry.** Python-anteckningsböckerna kördes utan grafiskt gränssnitt med `nbconvert` mot ett Microsoft Foundry-projekt med `gpt-5-mini` (och `gpt-5-nano` för modellroutning i lektion 16). Distribuera motsvarande icke-föråldrade modeller i ditt eget projekt; anteckningsböckerna läser distributionsnamnet från `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Vissa lektioner kräver fortfarande extra resurser.** Lektion 05 kräver Azure AI Search; Bing-förankringsarbetsflödet i lektion 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) kräver en Bing-anslutning och värdbaserade verktyg i Microsoft Foundry Agent Service; lektion 13 (Cognee) och lektion 17 (Foundry Local) kräver egna körmiljöer.

## [Släppt] — 2026-07-13

Den här utgåvan lägger till två nya lektioner som slutför distributionsförloppet — skalning av agenter upp till Microsoft Foundry och ned till en enda arbetsstation — samt en röktestpipeline, uppdaterad kursnavigering, nya färdigheter för deltagare och uppdaterad profilering.

### Tillagt

- **Lektion 16 — Distribuera skalbara agenter med Microsoft Foundry.** Ny lektion [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) och körbar anteckningsbok [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) som bygger en kundsupportagent för produktion (verktyg, RAG, minne, modellroutning, cachning av svar, mänskligt godkännande, en utvärderingsgrind och OpenTelemetry-spårning), med Mermaid-diagram för utveckling/distribution/körning, en kunskapskontroll, en uppgift och en utmaning.
- **Lektion 17 — Skapa lokala AI-agenter med Foundry Local och Qwen.** Ny lektion [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) och anteckningsbok [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) som bygger en teknisk assistent som körs helt på enheten (Qwen-funktionsanrop via Foundry Local, verktyg för sandlådefiler, lokal RAG med Chroma och valfri lokal MCP), med diagram för enbart lokal användning/lokal RAG/verktygsanrop, en kunskapskontroll, en uppgift och en utmaning.
- **Röktestpipeline.** Nytt arbetsflöde [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) samt kataloger per lektion under [tests/](./tests/README.md) för de distribuerbara agenterna i lektionerna 01, 04, 05 och 16, med en index-README-fil som kopplar varje katalog till dess lektion och namn på värdbaserad agent. Lektion 16 får avsnittet "Validera en distribuerad agent med röktester"; lektionerna 01/04/05 får en valfri hänvisning till röktester.
- **Färdigheter för deltagare.** Nya Agent Skills under `.agents/skills/`: [distributing-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (paketerar vägledningen för lektion 16 och 17) och [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (hur man validerar anteckningsboksexemplen mot en aktiv konfiguration av Microsoft Foundry / Azure OpenAI).
- **Körprogram för validering av anteckningsböcker.** Nytt [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) som kör varje Python-anteckningsbok utan grafiskt gränssnitt med `nbconvert` och skriver ut en matris med godkända/misslyckade tester (plus `results.json`). Det identifierar automatiskt repo-roten och Python, utesluter som standard anteckningsböcker som inte hör till kursen (`.venv`, `site-packages`, `translations`, tillgångar för färdighetsmallar) samt `.NET`-anteckningsböcker och stöder `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet` och `-Python`.
- **Kursnavigering.** Länkar till föregående/nästa lektion lades till för lektionerna 11–15 (där de tidigare saknades), så att hela kursen länkas samman i båda riktningarna från 00 → 18.
- **Nya miniatyrbilder.** Miniatyrbilder för lektionerna 16 och 17, samt en uppdaterad social bild för kodarkivet [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (marknadsför nu de två nya lektionerna och URL:en `aka.ms/ai-agents-beginners`).
- **Beroenden** ([requirements.txt](../../requirements.txt)): lade till `foundry-local-sdk` och `chromadb` för lektion 17.

### Ändrat

- **Lektionstabellen i huvudfilen [README.md](./README.md)**: länkarna för lektionerna 16 och 17 leder nu till innehållet (tidigare "Kommer snart"); kodarkivets bild uppdaterades till `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: lade till lektionerna 16 och 17 i lektionsguiden och lärvägarna, samt avsnittet "Validera distribuerade agenter med röktester".
- **[AGENTS.md](./AGENTS.md)**: uppdaterade antalet lektioner/beskrivningen (00–18), lade till ett avsnitt om validering med röktester och lade till exempel på namngivning av exempel i lektion 16/17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "Föregående lektion" hänvisar nu till lektion 17 (var lektion 15), vilket sluter kedjan.
- **Standardiserade modellreferenser för modeller som inte är utfasade.** Ersatte alla referenser till `gpt-4o` / `gpt-4o-mini` i kursen (dokumentation, `.env.example`, Python/.NET-anteckningsböcker och exempel) med `gpt-4.1-mini` — `gpt-4o` (alla versioner) fasas ut 2026. Lektion 16:s exempel på modellroutning behåller kontrasten mellan liten och stor med `gpt-4.1-mini` (liten) och `gpt-4.1` (stor). Python-anteckningsböckerna väljer nu modell från miljövariabler (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) i stället för att hårdkoda ett modellnamn.

### Anteckningar och kända begränsningar

- **Auktorisering för smoketest.** Konfigurera Azure OIDC-hemligheterna (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) och tilldela arbetsbelastningsidentiteten rollen **Foundry Agent Consumer** för varje målagent, eller på projektnivå när du testar flera agenter. Arbetsflödesidentiteten behöver inte utvecklarens roll **Foundry User**. Se [tests/README.md](./tests/README.md).
- **Lektion 17 körs endast lokalt.** Den har ingen Foundry Responses-slutpunkt, så åtgärden för smoketest gäller inte; validera den genom att köra anteckningsboken på din arbetsstation.

## [Släppt] — 2026-07-06

Den här versionen migrerar kursen till **Azure OpenAI Responses API**, standardiserar produktnamnen till **Microsoft Foundry** och **Microsoft Agent Framework (MAF)**, fasar ut GitHub Models, uppdaterar SDK-versioner och lägger till nytt innehåll om lokala modeller och om att vara värd för andra ramverk på Foundry.

### Tillagt

- **Migreringsfärdighet** — Installerade Agent Skill [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) (från [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) under `.agents/skills/`, inklusive dess referenser och skannerskript.
- **Foundry Local (kör modeller på enheten)** — Nytt avsnitt ”Alternativ leverantör: Foundry Local” i [00-course-setup/README.md](./00-course-setup/README.md) som beskriver installation (`winget` / `brew`), `foundry model run`, `foundry-local-sdk` och kopplingen mellan `FoundryLocalManager` och Microsoft Agent Framework via `OpenAIChatClient`.
- **Värdtjänst för LangChain- / LangGraph-agenter på Microsoft Foundry** — Nytt avsnitt i [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) samt ett körbart exempel [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) med `langchain-azure-ai[hosting]` och `ResponsesHostServer` (protokollet `/responses`), baserat på [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Nytt avsnitt ”Exempel från verkligheten: Microsoft Project Opal” i [15-browser-use/README.md](./15-browser-use/README.md) som beskriver Opal som en agent för datoranvändning i företag och kopplar den till kursens begrepp (människa i loopen, förtroende/säkerhet, planering, Skills).
- **Andra Python-exemplet för lektion 02** — Lade till [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (se ”Ändrat” — migrerat från den tidigare Semantic Kernel-anteckningsboken) och lade till en länk till det i lektionens README.
- Avsnittet **Modeller och leverantörer** har lagts till i [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Ändrat

- **Chat Completions → Responses API (Python).** Exempel som anropade modellen direkt migrerades från Chat Completions till Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`) med klienten `OpenAI` mot den stabila Azure OpenAI-slutpunkten `/openai/v1/` (ingen `api_version`). Följande exempel berörs:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — den fullständiga genomgången av funktionsanrop (verktygsschemat omformat till Responses-formatet, verktygsresultat returneras som `function_call_output`, `max_output_tokens` osv.).
- **GitHub Models → Azure OpenAI.** GitHub Models är föråldrat (fasas ut **juli 2026**) och stöder inte Responses API. Alla kodvägar för GitHub Models konverterades till Azure OpenAI / Microsoft Foundry i Python- och .NET-exemplen:
  - Python: arbetsflödesanteckningsböcker för lektion 08 (`01`–`03`), lektion 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + tillhörande dokumentation för `.md`, samt arbetsflödesanteckningsböcker/`.md` för lektion 08 i dotNET (`01`–`03`) använder nu `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` med `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Den tidigare `02-semantic-kernel.ipynb` skrevs om för att använda Microsoft Agent Framework med Azure OpenAI (Responses API) och fick namnet `02-python-agent-framework-azure-openai.ipynb`.
- **Standardiserat på `FoundryChatClient` + `as_agent`.** README-filer och kod i anteckningsböcker som hänvisade till `AzureAIProjectAgentProvider` standardiserades enligt det kanoniska mönstret som används i lektion 01 och ramverkets egna exempel: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` med `provider.as_agent(...)`. Uppdaterat i README-filer och anteckningsböcker för lektion 02–14 (t.ex. minne i lektion 13, alla anteckningsböcker för lektion 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Produktnamn.** Bytte namn på följande i det engelska innehållet:
  - ”Azure AI Foundry” / ”Azure AI Studio” → **Microsoft Foundry**
  - ”Azure AI Agent Service” → **Microsoft Foundry Agent Service**
  - (Oförändrade: ”Azure OpenAI”, ”Azure AI Search”, ”Azure AI Inference” och miljövariabelnamn.)
- **Beroenden** ([requirements.txt](../../requirements.txt)):
  - Versionslåste `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Versionslåste `openai>=1.108.1` (minimikrav för Responses API).
  - Tog bort `azure-ai-inference` (användes endast av de migrerade exemplen för GitHub Models).
- **Miljökonfiguration** ([.env.example](../../.env.example)): tog bort miljövariablerna för GitHub Models (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); lade till `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT` och valfria `AZURE_OPENAI_API_KEY`; uppdaterade namngivningen till Microsoft Foundry.
- **Dokumentation** — Uppdaterade [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md) och [STUDY_GUIDE.md](./STUDY_GUIDE.md) med ovanstående (konfigurationsvariabler, verifieringskodsnutt, vägledning om leverantörer, namngivning).

### Borttaget

- Introduktionsstegen och miljövariablerna för GitHub Models har tagits bort från konfigurationsdokumentationen (ersatta av Azure OpenAI / Microsoft Foundry).

### Säkerhet / integritet (rensning inför offentlig delning)

- Rensade körningsresultat från Jupyter-anteckningsböcker som röjde ett verkligt **Azure-prenumerations-ID**, resursgrupps- / resursnamn och Bing-anslutnings-ID, samt utvecklarens **lokala filsökvägar och användarnamn**, i:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Verifierade att inga API-nycklar, token, prenumerations-ID:n eller personliga sökvägar finns kvar i det versionshanterade engelska innehållet (de `GITHUB_TOKEN`-referenser som finns kvar är GitHub Actions-token i arbetsflöden och GitHub MCP-serverns PAT i konfigurationen för lektion 11 — båda är legitima och saknar koppling till GitHub Models).

### Anteckningar och kända begränsningar

- **Inte körda/kompilerade.** Det här är utbildningsexempel som uppdaterats för att använda korrekta API:er och namn; de har inte körts mot aktiva Azure-resurser, och .NET-exemplen har inte kompilerats i den här miljön. Validera mot din egen Microsoft Foundry- / Azure OpenAI-distribution.
- **Modelldistributionen måste ha stöd för Responses API.** Använd en distribution som `gpt-4.1-mini`, `gpt-4.1` eller en modell av typen `gpt-5.x`. Äldre modeller stöder grundläggande Responses-funktioner men inte alla funktioner.
- **Agent Framework-version.** Exemplen riktar sig mot den senaste MAF-versionen (`>=1.10.0`). Det kanoniska anropet för att skapa en agent är `client.as_agent(...)`; API:erna validerades mot ramverkets publicerade dokumentation och en installerad version. Om du låser till en annan version bör du bekräfta att metoderna finns (`as_agent` jämfört med `create_agent`).
- **Arbetsflödesanteckningsbok 04 för lektion 08** behåller avsiktligt `AzureAIAgentClient` (från `agent-framework-azure-ai`) eftersom den använder Microsoft Foundry Agent Service-värdverktyg (Bing-grounding, kodtolk); den är redan baserad på Responses.
- **Standarddistribution för .NET.** Två dotNET-arbetsflödesexempel från lektion 08 hade tidigare en specifik modell hårdkodad; nu använder de som standard `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Om ett exempel är beroende av multimodal-/synindata anger du en lämplig modell för `AZURE_OPENAI_DEPLOYMENT`.
- **Foundry Local** tillhandahåller en OpenAI-kompatibel **Chat Completions**-slutpunkt och är avsedd för lokal utveckling; använd Azure OpenAI / Microsoft Foundry för hela funktionsuppsättningen i Responses API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->