# Ändringslogg

Alla anmärkningsvärda ändringar i **AI Agents for Beginners** kursen dokumenteras i den här filen.

## [Released] — 2026-12-07

### Tillagt

- **Vägledning för inloggning med personligt Azure-konto** i [Kurskonfiguration](./00-course-setup/README.md), inklusive val av klientorganisation, valfri låsning till klientorganisation, åtkomst till Foundry-projekt, verifiering av konfigurationen och felsökning av autentisering.
- **Körbara exempel på Foundry-promptagenter och Copilot-harness** i lektion 02, tillsammans med vägledning som jämför prompt-, hostade och andra Microsoft-agenttyper.
- **Valfria fjärrberoenden för A2A** i [lektion 11](./11-agentic-protocols/README.md), åtskilda från kursens standardinstallation eftersom arbetsflödesanteckningsboken visar samarbete i processen.
- **Korrigerade det samtidiga reseexemplet i lektion 08** så att planeraren fungerar oberoende, varje strömmat svar märks med sitt executor-ID och guiden stämmer överens med anteckningsbokens fan-out-graf och förklarar när ett sekventiellt beroende ska användas.

### Ändrat

- **Uppdaterad kursöversikt och vägledning för lärande** i huvudfilen README och [Studieguide](./STUDY_GUIDE.md), med tydligare vägar för Foundry, direkt Azure OpenAI och lokala leverantörer samt länkar till förkunskaper för lektionerna.
- **Autentisering för anteckningsböcker med Python Agent Framework och Foundry-standardiserad** till Azure CLI-uppgifter med valfri målklientorganisation och användbara kontroller före körning. Inga aktiva Azure-inställningar eller autentiseringsuppgifter ingår.
- **Uppdaterade standardversionerna av SDK-beroenden** och dokumenterade A2A-adaptern och SDK:t separat som valfria i `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Migrerade MCP-servern i lektion 11 till MCP SDK 2.x `MCPServer` API:t**, uppdaterade dess direkta klient för `streamable_http_client`, och isolerade MCP 1.x-beroendeuppsättningen för Chainlit-demon. Protokollexemplet demonstrerar förlopp och begäran om indata utan föråldrade meddelanden om serverinitierad sampling eller loggning.
- **Korrigerade vägledningen för behörighet vid smoke-test** så att Foundry Agent Consumer används för arbetsbelastningens identitet i stället för utvecklarens Foundry User-roll.

### Validering och begränsningar

- Aktuella beroendeuppsättningar i roten och för den isolerade Chainlit-miljön löstes utan problem med `pip install --dry-run`; publicerade paketindex bekräftade att de fastlåsta versionerna av Agent Framework, Azure och MCP är aktuella.
- Sex tester av MCP-händelselagret godkändes. En loopback-integrationskörning med MCP SDK 2.3.0 listade verktygen, accepterade begäran om indata, körde alla tre serververktygen och tog emot förloppsåteranrop; den samtidiga reseplaneringsgrafen godkändes också med Agent Framework Core 1.26.0 och lokala testagenter.
- Tidigare livevalidering omfattade tio centrala anteckningsböcker för Python Agent Framework samt promptagent- och harness-exemplen i lektion 02, och fem fokuserade autentiseringstester godkändes. Den utfördes före den aktuella uppdateringen av beroenden och visar inte att alla anteckningsböcker fungerar med de nuvarande fastlåsta versionerna.
- Det valfria A2A-paketparet klarade beroendekontrollerna och lokal klientkonstruktion. Fjärrinteroperabilitet för A2A testades inte.
- Inloggning med personligt konto, körning av hostat Foundry, körning av Azure-baserade anteckningsböcker, arbetsflödet för Bing-anslutning i lektion 08 och distribution av hostade agenter testades inte live; arbetsflödet i lektion 08 provades med lokala testagenter.
- Inga aktiva projektinställningar eller autentiseringsuppgifter lades till, och översättningsfiler ändrades inte.

## [Released] — 2026-12-02

### Tillagt

- **Översikt över Microsoft-agenttyper** i [lektion 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): jämförelsetabeller för Microsoft 365 Copilots deklarativa/agenter med anpassad motor samt Microsoft Foundrys prompt-, röstbaserade prompt- och hostade agenter; Microsoft Copilot-harness (förhandsversion) vägledning för körning; en vägledning för val och tre kunskapskontrollfrågor.
- **Korslänkar** från [lektion 01](./01-intro-to-ai-agents/README.md), [lektion 14](./14-microsoft-agent-framework/README.md), och [lektion 16](./16-deploying-scalable-agents/README.md), samt länkar till kontextteknik och minne i lektion 12 och 13.

### Ändrat

- **Servicevägledningen i lektion 02** använder nu Microsoft Foundry Agent Service (tidigare Azure AI Agent Service), tar bort det generella påståendet om offentlig förhandsversion, skiljer kursens V2-stack från äldre exempel på tråd/och körnings-SDK och länkar till aktuell dokumentation.
- **Vägledningen för värdtjänster i lektion 16** skiljer nu mellan att äga orkestreringen i en hostad agent och Foundry-hanterad orkestrering i en promptagent. Förhandsversionen av Microsoft Copilot-harness rekommenderas inte för produktionsarbetsbelastningar.
- **Korrigeringar utifrån aktuella källor** innefattar Work IQ Dev Tools som rekommenderad pro-code-väg för scenarier med Microsoft 365-deklarativa agenter som stöds, samt Copilot Studios möjlighet att skapa en harness-driven agent från en standard-harness-agent.

### Kommentarer och kända begränsningar

- Deklarativa Foundry-arbetsflöden i (förhandsversion) upphörde den **1 december 2026**; ; översikten hänvisar till kodbaserad orkestrering med Microsoft Agent Framework och migreringsvägledning.
- Källor kontrollerade den **2 december 2026**. Kodexempel, anteckningsböcker, beroenden och CI är oförändrade. Översättningar och översatta bilder lämnas till Co-op Translator efter sammanslagningen.

## [Released] — 2026-07-14

Den här versionen flyttar kursen från två nyligen föråldrade modeller, migrerar de återstående lektionsanteckningsböckerna till det stabila Microsoft Agent Framework-API:t och validerar Python-anteckningsböckerna mot en aktiv Microsoft Foundry-distribution.

### Ändrat

- **Bort från föråldrade modeller (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Både `gpt-4.1` och `gpt-4.1-mini` är nu föråldrade (publicerat slutdatum **14 oktober 2026**). Ersatte varje hänvisning i kursen (dokumentation, `.env.example`, Python-/.NET-anteckningsböcker och exempel) med den icke föråldrade `gpt-5-mini`. Exemplet med modellroutning i lektion 16 behåller en liten/stor kontrast med hjälp av `gpt-5-nano` (liten) och `gpt-5-mini` (stor). Tredjepartsfiler som följer med i paketet ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), historisk text från GitHub Models och `azure-openai-to-responses` färdighetens kapacitetsanteckningar lämnades avsiktligt oförändrade.
- **Överlämningsanteckningsboken i lektion 14 migrerad till det stabila API:t.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) använder nu `agent_framework.orchestrations.HandoffBuilder` med `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`baserad strömning, och `FoundryChatClient` (ersätter de borttagna symbolerna före version 1.0 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` symboler).
- **Anteckningsboken med människa i loopen i lektion 14 migrerad till det stabila API:t.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) pausar nu via `ctx.request_info(...)` + `@response_handler` (och ersätter de borttagna `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), bygger med `WorkflowBuilder(start_executor=..., output_executors=[...])`, hanterar strukturerad utdata genom `default_options={"response_format": ...}`och använder ett skriptat svar så att anteckningsboken körs utan tillsyn (ingen blockering `input()`).
- **Miljökonfiguration** ([.env.example](../../.env.example)): ändrade modellernas distributionsnamn till `gpt-5-mini`; lade till `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (routning i lektion 16) och den tidigare saknade `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (webbläsaranvändningen i lektion 15).
- **Beroenden** ([requirements.txt](../../requirements.txt)): låste versionen för `agent-framework`, `agent-framework-foundry`, och `agent-framework-openai` till `~=1.10.0` för en konsekvent och validerad uppsättning (1.11.0 innehåller experimentella ändringar som bryter kompatibiliteten i de ytor som dessa lektioner använder).

### Kommentarer och kända begränsningar

- **Validerat mot Microsoft Foundry i drift.** Python-anteckningsböckerna kördes utan gränssnitt med `nbconvert` mot ett Microsoft Foundry-projekt med hjälp av `gpt-5-mini` (och `gpt-5-nano` för routning i lektion 16). Distribuera motsvarande modeller som inte är föråldrade i ditt eget projekt; anteckningsböckerna läser distributionsnamnet från `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Vissa lektioner kräver fortfarande ytterligare resurser.** Lektion 05 kräver Azure AI Search; Bing-förankringsarbetsflödet i lektion 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) kräver en Bing-anslutning och hostade verktyg från Microsoft Foundry Agent Service; lektion 13 (Cognee) och lektion 17 (Foundry Local) kräver egna körningsmiljöer.

## [Released] — 2026-07-13

Den här versionen lägger till två nya lektioner som fullbordar distributionskedjan – från att skala upp agenter med Microsoft Foundry till att köra dem på en enda arbetsstation – samt en smoke-test-pipeline, uppdaterad kursnavigering, nya färdigheter för deltagare och uppdaterad profilering.

### Tillagt

- **Lektion 16 — Distribuera skalbara agenter med Microsoft Foundry.** Ny lektion [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) och körbar anteckningsbok [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) som bygger en produktionsklar kundsupportagent (med verktyg, RAG, minne, modellroutning, svarscachning, mänskligt godkännande, en utvärderingsgrind och OpenTelemetry-spårning), med utvecklings-/distributions-/och körningsdiagram i Mermaid, en kunskapskontroll, en uppgift och en utmaning.
- **Lektion 17 — Skapa lokala AI-agenter med Foundry Local och Qwen.** Ny lektion [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) och anteckningsbok [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) som bygger en helt lokal teknisk assistent (med Qwen-funktionsanrop via Foundry Local, sandlådeskyddade filverktyg, lokal RAG med Chroma och valfri lokal MCP), med diagram som endast visar lokala / lokal RAG / och verktygsanrop, en kunskapskontroll, en uppgift och en utmaning.
- **Smoke-test-pipeline.** Nytt [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) arbetsflöde [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) samt kataloger per lektion under [tests/](./tests/README.md) för de distribuerbara agenterna i lektion 01, 04, 05 och 16, med en README-indexfil som kopplar varje katalog till dess lektion och namn på den hostade agenten. Lektion 16 får avsnittet ”Validera en distribuerad agent med smoke-test”; lektion 01/04/och 05 får en valfri hänvisning till smoke-test.
- **Färdigheter för deltagare.** Nya Agent Skills under `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (som paketerar vägledningen för lektion 16 och 17), samt [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (om hur anteckningsboksexemplen valideras mot ett aktivt Microsoft Foundry / och Azure OpenAI-konfiguration).
- **Körprogram för validering av anteckningsböcker.** Nytt [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) som kör varje Python-anteckningsbok utan gränssnitt med `nbconvert` och skriver ut en matris med GODKÄNT/UNDERKÄNT (samt `results.json`). Det identifierar automatiskt repots rot och Python, utesluter anteckningsböcker som inte hör till kursen (`.venv`, `site-packages`, `translations`, mallresurser för färdigheter) och `.NET` anteckningsböcker som standard, och har stöd för `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, samt `-Python`.
- **Kursnavigering.** Lade till länkar till föregående/och nästa lektion för lektion 11–15 (som tidigare saknades) så att hela kursen länkas samman från 00 till 18 i båda riktningarna.
- **Nya miniatyrbilder.** Miniatyrbilder för lektion 16 och 17 samt en uppdaterad social bild för repot [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (som nu marknadsför de två nya lektionerna och deras `aka.ms/ai-agents-beginners` URL).
- **Beroenden** ([requirements.txt](../../requirements.txt)): lade till `foundry-local-sdk` och `chromadb` för lektion 17.

### Ändrat

- **Huvudfilen [README.md](./README.md)** lektionstabell: lektion 16 och 17 länkar nu till sitt innehåll (tidigare ”Kommer snart”); repots bild uppdaterades till `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: lade till lektion 16 och 17 i lektionsguiden och lärvägarna, samt ett avsnitt om ”Validera distribuerade agenter med smoke-test”.
- **[AGENTS.md](./AGENTS.md)**: uppdaterade antalet lektioner/beskrivningen (00–18), lade till ett avsnitt om validering med smoke-test och lade till exempel på namngivning av exempel i lektion 16/och 17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "”Föregående lektion” länkar nu till lektion 17 (tidigare lektion 15), vilket sluter kedjan.
- **Standardiserade modellreferenser till modeller som inte är föråldrade.** Ersatte alla `gpt-4o` / `gpt-4o-mini` referenser i hela kursen (dokumentationen, `.env.example`, Python/.NET-anteckningsböcker och exempel) med `gpt-4.1-mini` — `gpt-4o` (alla versioner) tas ur bruk 2026. Exemplet med modellroutning i lektion 16 behåller en liten/stor kontrast med `gpt-4.1-mini` (liten) och `gpt-4.1` (stor). Python-anteckningsböcker väljer nu modell från miljövariabler (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) i stället för att hårdkoda ett modellnamn.

### Anteckningar och kända begränsningar

- **Auktoriseringstest.** Konfigurera Azure OIDC-hemligheterna (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) och tilldela arbetsbelastningsidentiteten rollen **Foundry Agent Consumer** för varje målagent, eller på projektnivå när du testar flera agenter. Arbetsflödesidentiteten behöver inte utvecklarens roll **Foundry User** Se [testernas/README.md](./tests/README.md).
- **Lektion 17 är endast lokal.** Den har ingen Foundry Responses-slutpunkt, så teståtgärden gäller inte; validera den genom att köra anteckningsboken på din arbetsstation.

## [Released] — 2026-07-06

Den här versionen migrerar kursen till **Azure OpenAI Responses API**, standardiserar produktnamnen till **Microsoft Foundry** och **Microsoft Agent Framework (MAF)**, tar bort GitHub Models, uppdaterar SDK-versioner och lägger till nytt innehåll om lokala modeller och om att vara värd för andra ramverk på Foundry.

### Tillagt

- **Migreringsskill** — Installerade [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (från [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) i `.agents/skills/`, inklusive dess referenser och skannerskript.
- **Foundry Local (kör modeller på enheten)** — Nytt avsnitt ”Alternativ leverantör: Foundry Local” i [00-course-setup/README.md](./00-course-setup/README.md) som beskriver installation (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`och koppling `FoundryLocalManager` till Microsoft Agent Framework via `OpenAIChatClient`.
- **Värdhantering av LangChain- / och LangGraph-agenter på Microsoft Foundry** — Nytt avsnitt i [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) samt ett körbart exempel [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) med `langchain-azure-ai[hosting]` och `ResponsesHostServer` (protokollet `/responses` protokollet), baserat på [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Nytt avsnitt ”Exempel från verkligheten: Microsoft Project Opal” i [15-browser-use/README.md](./15-browser-use/README.md) som beskriver Opal som en agent för datoranvändning i företag och kopplar den till kursens begrepp (människa i loopen, förtroende/säkerhet, planering, Skills).
- **Andra Python-exemplet för lektion 02** — Lade till [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (se ”Ändrat” — migrerat från den tidigare Semantic Kernel-anteckningsboken) och länkade till den i lektionens README.
- **Modeller och leverantörer** avsnitt tillagt i [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Ändrat

- **Chat Completions → Responses API (Python).** Exempel som anropade modellen direkt migrerades från Chat Completions till Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), med `OpenAI` klienten mot den stabila Azure OpenAI `/openai/v1/` slutpunkten (ingen `api_version`). Berörda exempel omfattar:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — den fullständiga genomgången av funktionsanrop (verktygsschemat plattades ut till Responses-formatet, verktygsresultat returnerades som `function_call_output`, `max_output_tokens`, osv.).
- **GitHub Models → Azure OpenAI.** GitHub Models är föråldrat (och tas ur bruk **i juli 2026**) och stöder inte Responses API. Alla kodvägar för GitHub Models konverterades till Azure OpenAI / Microsoft Foundry i Python- och .NET-exemplen:
  - Python: arbetsflödesanteckningsböckerna för lektion 08 (`01`–`03`), lektion 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + tillhörande `.md` dokumentation samt arbetsflödesanteckningsböckerna för lektion 08 i dotNET/`.md` (`01`–`03`) använder nu `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` med `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Den tidigare `02-semantic-kernel.ipynb` skrevs om för att använda Microsoft Agent Framework med Azure OpenAI (Responses API) och döptes om till `02-python-agent-framework-azure-openai.ipynb`.
- **Standardiserat till `FoundryChatClient` + `as_agent`.** README- och anteckningsbokskod som hänvisade till `AzureAIProjectAgentProvider` standardiserades till det kanoniska mönster som används i lektion 01 och ramverkets egna exempel: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` med `provider.as_agent(...)`. Uppdaterat i README-filerna och anteckningsböckerna för lektion 02–14 (t.ex. minne i lektion 13 och alla anteckningsböcker i lektion 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Produktnamn.** Bytte namn i hela det engelska innehållet:
  - ”Azure AI Foundry” / ”Azure AI Studio” → **Microsoft Foundry**
  - ”Azure AI Agent Service” → **Microsoft Foundry Agent Service**
  - (Oförändrade: ”Azure OpenAI”, ”Azure AI Search”, ”Azure AI Inference” och namn på miljövariabler.)
- **Beroenden** ([requirements.txt](../../requirements.txt)):
  - Fäste versionen för `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Fäste versionen för `openai>=1.108.1` (minimiversionen för Responses API).
  - Tog bort `azure-ai-inference` (användes endast av de migrerade GitHub Models-exemplen).
- **Miljökonfiguration** ([.env.example](../../.env.example)): tog bort GitHub Models-variablerna (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); lade till `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`och valfri `AZURE_OPENAI_API_KEY`; uppdaterade namngivningen till Microsoft Foundry.
- **Dokumentation** — Uppdaterade [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)och [STUDY_GUIDE.md](./STUDY_GUIDE.md) för ovanstående (installationsmiljövariabler, verifieringskodsnutt, leverantörsvägledning och namngivning).

### Borttaget

- Introduktionssteg och miljövariabler för GitHub Models från installationsdokumentationen (ersatta av Azure OpenAI / Microsoft Foundry).

### Säkerhet / Integritet (rensning inför offentlig delning)

- Rensade körningsresultat från Jupyter-anteckningsböcker som röjde ett verkligt **Azure-prenumerations-ID**, resursgruppsnamn / resursnamn och Bing-anslutnings-ID, samt utvecklarens **lokala filsökvägar och användarnamn**, i:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Verifierade att inga API-nycklar, token, prenumerations-ID:n eller personliga sökvägar finns kvar i det spårade engelska innehållet (de `GITHUB_TOKEN` referenser som finns kvar är GitHub Actions-token i arbetsflöden och GitHub MCP-serverns PAT i installationsanvisningarna för lektion 11 — båda legitima och orelaterade till GitHub Models).

### Anteckningar och kända begränsningar

- **Inte körda/kompilerade.** Det här är utbildningsexempel som uppdaterats för korrekt API-/namngivning; de kördes inte mot aktiva Azure-resurser och .NET-exemplen kompilerades inte i den här miljön. Validera mot din egen Microsoft Foundry / Azure OpenAI-distribution.
- **Modelldistributionen måste ha stöd för Responses API.** Använd en distribution som `gpt-4.1-mini`, `gpt-4.1`, eller en `gpt-5.x` modell. Äldre modeller stöder grundläggande Responses-funktioner men inte alla funktioner.
- **Agentramverkets version.** Exemplen är avsedda för den senaste versionen av MAF (`>=1.10.0`). Det kanoniska anropet för att skapa en agent är `client.as_agent(...)`; API:erna validerades mot ramverkets publicerade dokumentation och en installerad version. Om du låser fast en annan version bör du kontrollera att metoderna är tillgängliga (`as_agent` jämfört med `create_agent`).
- **arbetsflödesanteckningsbok 04 i lektion 08** behåller avsiktligt `AzureAIAgentClient` (från `agent-framework-azure-ai`) eftersom den använder värdbaserade verktyg i Microsoft Foundry Agent Service (Bing-grundning, kodtolk); den är redan baserad på Responses.
- **.Standarddistribution för .NET.** Två dotNET-arbetsflödesexempel i lektion 08 hade tidigare ett specifikt modellnamn hårdkodat; de använder nu som standard `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Om ett exempel använder multimodal/visuell indata anger du `AZURE_OPENAI_DEPLOYMENT` till en lämplig modell.
- **Foundry Local** tillhandahåller en OpenAI-kompatibel **Chat Completions** slutpunkt och är avsedd för lokal utveckling; använd Azure OpenAI / Microsoft Foundry för hela funktionsuppsättningen i Responses API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->