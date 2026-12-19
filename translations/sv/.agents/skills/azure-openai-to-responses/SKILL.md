---
name: azure-openai-to-responses
license: MIT
---
# Migrera Python-appar från Azure OpenAI Chat Completions till Responses API

> **AUKTORITATIV VÄGLEDNING — FÖLJ EXAKT**
>
> Den här färdigheten migrerar Python-kodbaser som använder Azure OpenAI Chat Completions
> till det enhetliga Responses API. Följ instruktionerna noggrant.
> Improvisera inte med parametermappningar och hitta inte på API-former.

---

## Utlösare

Aktivera den här färdigheten när användaren vill:
- Migrera en Python-app från Azure OpenAI Chat Completions till Responses API
- Uppgradera användningen av OpenAI SDK i Python till den senaste API-formen för Azure OpenAI
- Förbereda Python-kod för GPT-5 eller nyare modeller som kräver Responses på Azure
- Byta från `AzureOpenAI`/`AsyncAzureOpenAI` till standard- `OpenAI`/`AsyncOpenAI` klienten med v1-slutpunkten
- Åtgärda varningar om utfasning relaterade till `AzureOpenAI` konstruktorer eller `api_version`

---

## ⚠️ Modellkompatibilitet — KONTROLLERA FÖRST

> **Kontrollera att din Azure OpenAI-distribution stöder Responses API innan migreringen.**

### 1. Testa distributionen snabbt (snabbast)

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

try:
    resp = client.responses.create(
        model=os.environ["AZURE_OPENAI_DEPLOYMENT"],
        input="ping",
        max_output_tokens=50,
        store=False,
    )
    print(f"✅ Deployment supports Responses API: {resp.output_text}")
except Exception as e:
    print(f"❌ Deployment does NOT support Responses API: {e}")
```

> **Obs**: `max_output_tokens` har ett **minimum på 16** i Azure OpenAI. Värden under 16 ger ett 400-fel. Använd minst 50 för snabba tester.

Om detta returnerar 404 stöder distributionens modell ännu inte Responses — se referensen nedan eller distribuera om med en modell som stöds.

### 2. Kontrollera tillgängliga modeller i din region (rekommenderas)

Kör det inbyggda verktyget för modellkompatibilitet för att se vad som är tillgängligt med stöd för Responses API i just din region:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

Detta frågar Azure ARM i realtid och visar en kompatibilitetsmatris — vilka modeller som stöder Responses, strukturerade utdata, verktyg osv. Använd `--filter gpt-5.1,gpt-5.2` för att begränsa resultaten eller `--json` för skriptning.

### 3. Fullständig referens för modellstöd

- **Realtidsfråga**: `python migrate.py models` (se ovan — regionspecifik och alltid uppdaterad)
- **Visa tillgänglighet**: [Sammanfattande modelltabell och regional tillgänglighet](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **Snabbstart och vägledning**: **https://aka.ms/openai/start**

### ⚠️ Begränsningar för äldre modeller

> **VARNING**: Äldre modeller (de som kom före `gpt-4.1`) kanske inte har fullt stöd för alla funktioner i Responses API.
>
> Kända begränsningar hos äldre modeller:
> - **`reasoning` parametern**: Stöds inte i många modeller utan resonemang. Migrera endast `reasoning` om den redan fanns i den ursprungliga koden.
> - **`seed` parametern**: Stöds inte alls i Responses API — ta bort den från alla förfrågningar.
> - **Strukturerade utdata via `text.format`**: Äldre modeller kanske inte tillämpar `strict: true` JSON-scheman tillförlitligt.
> - **Verktygsorkestrering**: GPT-5+ orkestrerar verktygsanrop som en del av det interna resonemanget. Äldre modeller fungerar fortfarande med Responses, men saknar den här djupa integrationen.
> - **Temperaturbegränsningar**: Vid migrering till `gpt-5`måste temperature utelämnas eller anges som `1`. Äldre modeller har ingen sådan begränsning.

### O-seriens resonemangsmodeller (o1, o3-mini, o3, o4-mini)

O-seriens modeller har unika parameterbegränsningar. Vid migrering av appar som använder O-seriens modeller:

- **`temperature`**: Måste vara `1` (eller utelämnas). O-seriens modeller godtar inga andra värden.
- **`max_completion_tokens` → `max_output_tokens`**: Appar som använder den Azure-specifika `max_completion_tokens` måste byta till `max_output_tokens`. Ange höga värden (4096+) eftersom resonanstoken räknas in i gränsen.
- **`reasoning_effort`**: Om appen använder `reasoning_effort` (low/medium/high), behåll det — Responses API stöder den här parametern för O-seriens modeller.
- **Strömningsbeteende**: O-seriens modeller kan buffra utdata tills resonemanget är klart innan textdelta-händelser skickas ut. Strömning fungerar fortfarande, men den första `response.output_text.delta` kan komma med längre fördröjning än med GPT-modeller.
- **`top_p`**: Stöds inte på O-serien — ta bort om den finns.
- **Verktygsanvändning**: O-seriens modeller stöder verktyg via Responses API på samma sätt som GPT-modeller, men kvaliteten på orkestreringen av verktygsanrop varierar mellan modellerna.

**Åtgärd — proaktiv modellrekommendation**: Kontrollera under skanningsfasen vilken modell appen använder (distributionsnamn, miljövariabler, konfiguration). Om modellen är äldre än `gpt-4.1` (inte gpt-4.1+), informera användaren proaktivt:
- Migreringen fungerar för grundläggande text, chatt, strömning och verktyg med den nuvarande modellen.
- Nyare modeller (`gpt-5.1`, `gpt-5.2`) erbjuder bättre verktygsorkestrering, tillämpning av strukturerade utdata, resonemang och tillgänglighet i flera regioner.
- De bör överväga att uppgradera distributionen när de är redo — det hindrar inte migreringen.

Hindra eller vägra inte migreringen på grund av modellversionen. Rekommendationen är endast informativ.

### GitHub Models stöder INTE Responses API

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) stöder inte Responses API.**

Om kodbasen har en kodväg för GitHub Models (leta efter `base_url` som pekar på `models.github.ai` eller `models.inference.ai.azure.com`), **ta bort den helt** under migreringen. Responses API kräver Azure OpenAI, OpenAI eller en kompatibel lokal slutpunkt (t.ex. Ollama med stöd för Responses).

Åtgärd under skanningen:
- Markera alla kodvägar för GitHub Models så att de tas bort.

---

## Migrering av ramverk

Många appar använder ramverk på högre nivå ovanpå OpenAI. Vid migrering av sådana appar ändras ramverkets eget API — inte bara de underliggande OpenAI-anropen.

### Microsoft Agent Framework (MAF)

**Kontrollera först din MAF-version** — migreringen beror på om du använder MAF 1.0.0+ eller en betaversion före 1.0.0/rc.

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **använder redan Responses API** — ingen migrering behövs. Om kodbasen använder det äldre `OpenAIChatCompletionClient` (som använder `chat.completions.create`), ersätt det med `OpenAIChatClient`.

| Före | Efter |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

Så här kontrollerar du versionen: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF före 1.0.0 (betaversioner/rc-versioner)

I MAF före 1.0.0 användes `OpenAIChatClient` Chat Completions. Uppgradera till `agent-framework-openai>=1.0.0` där `OpenAIChatClient` använder Responses API som standard.

Inga andra ändringar behövs — `Agent` och verktygs-API:erna förblir desamma.

### LangChain (`langchain-openai`)

Lägg till `use_responses_api=True` i `ChatOpenAI()`. Uppdatera även åtkomsten till svaret från `.content` till `.text`.

| Före | Efter |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

För fullständiga kodexempel före/och efter, se [cheat-sheet.md](./references/cheat-sheet.md).

---

## Vägledning för migrering av frontend

> **Responses API är en fråga för serversidan.** Migrera Python-backenden; frontendens HTTP-kontrakt bör förbli oförändrat om inte backenden endast vidarebefordrar anrop — överväg i så fall att använda Responses-formatet för förfrågningar och ta bort ett översättningslager. Om frontend anropar OpenAI direkt med en nyckel på klientsidan bör anropen först flyttas till en backend.

### `@microsoft/ai-chat-protocol` föråldrad

Paketet `@microsoft/ai-chat-protocol` npm är föråldrat och bör ersättas med [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream). Om du stöter på det i en frontend:

1. Ersätt CDN-skripttaggen:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. Ta bort `AIChatProtocolClient` instansieringen (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. Ersätt `client.getStreamedCompletion(messages)` med ett direkt `fetch()` anrop till backendens strömningsslutpunkt.
4. Ersätt `for await (const response of result)` med `for await (const chunk of readNDJSONStream(response.body))`.
5. Uppdatera egenskapsåtkomsten från `response.delta.content` / `response.error` till `chunk.delta.content` / `chunk.error`.

---

## Mål

- Inventera alla Python-anropsställen som använder Chat Completions eller äldre Completions mot Azure OpenAI.
- Föreslå en migreringsplan och en lämplig ordningsföljd för Python-kodbasen.
- Gör säkra, minimala ändringar för att byta till Responses API.
- Uppdatera anropare så att de använder Responses utdataschema; inga omslag för bakåtkompatibilitet.
- Kör tester/och lint-kontroller; åtgärda triviala problem som migreringen orsakar.
- Förbered små, granskningsbara ändringsuppsättningar och ge en slutlig sammanfattning med diffar (genomför inte).

---

## Skyddsräcken

- Ändra endast filer i Git-arbetsytan. Skriv aldrig utanför den.
- Behåll inga kompatibilitetslösningar för äldre versioner; migrera koden till den nya API-formen.
- Lämna inte kvar inaktuella/övergångskommentarer eller säkerhetskopior.
- Bevara strömningssemantiken om den användes tidigare; använd annars icke-strömning.
- Be om godkännande innan kommandon eller nätverksanrop körs om godkännandeläge är aktiverat.
- Kör inte `git add`/`git commit`/`git push`; gör endast ändringar i arbetskatalogen.

---

## Steg 0: Migrering av Azure OpenAI-klienten (Förutsättning)

Om kodbasen använder `AzureOpenAI` eller `AsyncAzureOpenAI` konstruktorer, migrera först till standard- `OpenAI` / `AsyncOpenAI` konstruktorerna. De Azure-specifika konstruktorerna är föråldrade i `openai>=1.108.1`.

### Varför v1-API-sökvägen?

Den nya `/openai/v1` slutpunkten använder standard- `OpenAI()` klienten i stället för `AzureOpenAI()`, kräver ingen parameter för `api_version` och fungerar likadant med OpenAI och Azure OpenAI. Samma klientkod är framtidssäker — ingen versionshantering behövs.

### Viktiga ändringar

| Före | Efter |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | Ta bort helt |

### Checklista för rensning

- Ta bort `api_version` argumentet från klientkonstruktionen.
- Ta bort `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` miljövariablerna från `.env`, appinställningar och Bicep/infrastrukturfiler.
- Byt namn på `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` i `.env`, appinställningar, Bicep/infrastruktur och testfixturer (standardkonventionen för Azure Identity SDK).
- Säkerställ att `openai>=1.108.1` i `requirements.txt` eller `pyproject.toml`.

### Migrering av miljövariabler

| Gammal miljövariabel | Åtgärd | Kommentarer |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **Ta bort** | Ingen `api_version` behövs med v1-slutpunkten |
| `AZURE_OPENAI_API_VERSION` | **Ta bort** | Samma som ovan |
| `AZURE_OPENAI_CLIENT_ID` | **Byt namn** → `AZURE_CLIENT_ID` | Standardkonventionen för Azure Identity SDK för `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **Behåll** | Krävs fortfarande för konstruktion av `base_url` konstruktion |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **Behåll** | Används som `model` parameter i `responses.create` |
| `AZURE_OPENAI_API_KEY` | **Behåll** | Används som `api_key` för nyckelbaserad autentisering |

För kodexempel på klientkonfiguration (synkront, asynkront, EntraID, API-nyckel, flera klientorganisationer), se [cheat-sheet.md](./references/cheat-sheet.md).

---

## Steg 1: Hitta äldre anropsställen

Kör skriptet [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) för att hitta alla anropsställen som behöver migreras:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

Eller kör sökningarna manuellt — varje träff är ett migreringsmål:

```bash
# Legacy API calls (must rewrite)
rg "chat\.completions\.create"
rg "ChatCompletion\.create"
rg "Completion\.create"

# Deprecated Azure client constructors (must replace)
rg "AzureOpenAI\("
rg "AsyncAzureOpenAI\("

# Response shape access patterns (must update)
rg "choices\[0\]\.message\.content"
rg "choices\[0\]\.delta\.content"
rg "choices\[0\]\.message\.function_call"
rg "choices\[0\]\.message\.tool_calls"

# Tool definitions in old nested format (must flatten)
rg '"function":\s*{\s*"name"'
rg "pydantic_function_tool"

# Tool results in old format (must convert to function_call_output)
rg '"role":\s*"tool"'
rg '"tool_call_id"'

# Deprecated parameters (must remove or rename)
rg "response_format"
rg "max_tokens\b"        # rename to max_output_tokens
rg "['\"]seed['\"]"      # remove entirely

# Deprecated env vars (clean up)
rg "AZURE_OPENAI_API_VERSION|AZURE_OPENAI_VERSION"
rg "AZURE_OPENAI_CLIENT_ID"  # should be AZURE_CLIENT_ID

# GitHub Models endpoints (must remove — Responses API not supported)
rg "models\.github\.ai|models\.inference\.ai\.azure"

# Framework-level legacy patterns (must update)
rg "OpenAIChatCompletionClient"  # MAF 1.0.0+: replace with OpenAIChatClient
rg "ChatOpenAI\(" | grep -v "use_responses_api"  # LangChain: needs use_responses_api=True

# Test infrastructure (must update)
rg "ChatCompletionChunk|AsyncCompletions\.create" tests/
rg "_azure_ad_token_provider" tests/
rg "prompt_filter_results|content_filter_results" tests/
rg "choices\[0\]" tests/

# Content filter error body access (must update — structure changed)
rg 'innererror.*content_filter_result|error\.body\["innererror"\]'
rg "content_filter_result\[" # old singular form — now content_filter_results (plural) inside content_filters array

# Raw HTTP calls to Chat Completions endpoint (must update URL)
rg "/openai/deployments/.*/chat/completions"
rg "api-version="
```

### Heuristik (hitta och skriv om)

- **Chat Completions-klient**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Azure-klientkonstruktorer**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **Verktyg**: konvertera funktionsanropsdefinitioner för verktyg från det nästlade formatet (`{"type": "function", "function": {"name": ...}}`) till det platta Responses-formatet (`{"type": "function", "name": ...}`); använd `tool_choice`; returnera verktygsresultat som `{"type": "function_call_output", "call_id": ..., "output": ...}` objekt (inte `{"role": "tool", ...}`).
- **Verktygsrundor**: när modellen returnerar funktionsanrop lägger du till `response.output` objekt i konversationen (inte en manuell `{"role": "assistant", "tool_calls": [...]}` dict), och lägg sedan till `function_call_output` objekt för varje resultat.
- **Few-shot-exempel för verktyg**: om konversationen innehåller hårdkodade exempel på verktygsanrop konverterar du dem till `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` objekt. ID:n måste börja med `fc_`.
- **`pydantic_function_tool()`**: den här hjälpfunktionen genererar fortfarande det gamla nästlade formatet och är **inte kompatibel** med `responses.create()`. Ersätt den med manuella verktygsdefinitioner eller en wrapper som plattar till formatet.
- **Flera turer**: behåll konversationshistoriken i appen; skicka tidigare turer via `input` objekt.
- **Formatering**: ersätt Chats översta `response_format` med `text.format` i Responses. Kanonisk form: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **Innehållsobjekt**: ersätt Chat `content[].type: "text"` med Responses `content[].type: "input_text"` för användar-/systemmeddelanden.
- **Bildinnehållsobjekt**: ersätt Chat `content[].type: "image_url"` med Responses `content[].type: "input_image"`. Fältet `image_url` ändras från ett nästlat objekt `{"url": "..."}` till en platt sträng. Se fusklappen för före-/och efterexempel.
- **Resonemangsansträngning**: **migrera endast `reasoning` om det redan finns i den ursprungliga koden**.
- **Felhantering för innehållsfilter**: felkroppens struktur har ändrats. Chat Completions använde `error.body["innererror"]["content_filter_result"]` (singular); Responses API använder `error.body["content_filters"][0]["content_filter_results"]` (plural, inuti en array). Kod som hämtar `innererror` kommer att orsaka `KeyError`. Skriv om så att den använder den nya sökvägen.
- **Direkta HTTP-anrop**: om appen anropar Azure OpenAI REST API direkt (via `requests`, `httpx`osv.) med `/openai/deployments/{name}/chat/completions?api-version=...`skriver du om till `/openai/v1/responses`Begärandekroppen ändras: `messages` → `input`lägg till `max_output_tokens` och `store: false`ta bort `api-version` frågeparameter. Svarskroppen ändras: `choices[0].message.content` → `output[0].content[0].text` (obs: `output_text` är en praktisk SDK-egenskap som inte finns i rå JSON från REST).

---

## Steg 2: Tillämpa migreringen

### Migreringsanteckningar (Chat Completions → Responses)

- **Varför migrera**: Responses är det enhetliga API:et för text, verktyg och strömning; Chat Completions är äldre. Med GPT-5 krävs Responses för bästa prestanda.
- **HTTP**: Azure-slutpunkten ändras från `/openai/deployments/{name}/chat/completions` till `/openai/v1/responses`.
- **Fält**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` förblir oförändrat.
- **Formatering**: `response_format` → `text.format` med ett korrekt objekt.
- **Innehållsobjekt**: Ersätt Chat `content[].type: "text"` med Responses `content[].type: "input_text"` för system-/och användarmeddelanden.
- **Bildinnehållsobjekt**: Ersätt Chat `content[].type: "image_url"` med Responses `content[].type: "input_image"`. Platta till fältet `image_url` från `{"image_url": {"url": "..."}}` till `{"image_url": "..."}` (en vanlig sträng — antingen en HTTPS-URL eller en `data:image/...;base64,...` data-URI).

### Referens för parametermappning

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (array med objekt) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (objekt) |
| `temperature` | `temperature` (oförändrat) |
| `stop` | `stop` (oförändrat) |
| `frequency_penalty` | `frequency_penalty` (oförändrat) |
| `presence_penalty` | `presence_penalty` (oförändrat) |
| `tools` / funktionsanrop | `tools` (oförändrat) |
| `seed` | **Ta bort** (stöds inte) |
| `store` | `store` (ställ in på `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (platt sträng) |

För fullständiga kodexempel före/och efter migreringen, se [cheat-sheet.md](./references/cheat-sheet.md).

För migrering av testinfrastrukturen (mocks, ögonblicksbilder, kontroller), se [test-migration.md](./references/test-migration.md).

För felsökning av fel och fallgropar, se [troubleshooting.md](./references/troubleshooting.md).

---

## Datalagring och tillstånd

- Ange `store: false` på alla Responses-begäranden.
- Förlita dig inte på tidigare meddelande-ID:n eller kontext som lagras på servern; hantera tillståndet på klientsidan och minimera metadata.

---

## Acceptanskriterier

### Kontroller på kodnivå (alla måste godkännas)

- [ ] Inga träffar för `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` i migrerade filer.
- [ ] Inga träffar för `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — alla konstruktorer använder `OpenAI`/`AsyncOpenAI` med v1-slutpunkten.
- [ ] Inga träffar för `rg "models\.github\.ai|models\.inference\.ai\.azure"` — kodvägar för GitHub Models har tagits bort.
- [ ] Inga träffar för `rg "OpenAIChatCompletionClient"` — MAF 1.0.0+ använder `OpenAIChatClient` (som använder Responses API). För versioner före 1.0.0 ska du uppgradera till `agent-framework-openai>=1.0.0`.
- [ ] Alla `ChatOpenAI(...)` anrop inkluderar `use_responses_api=True`.
- [ ] Inga träffar för `rg "choices\[0\]"` — all åtkomst till svar använder `resp.output_text` eller Responses-utdataschemat.
- [ ] Ingen `response_format` på toppnivå; all strukturerad utdata använder `text={"format": {...}}`.
- [ ] `openai>=1.108.1` och `azure-identity` i `requirements.txt` eller `pyproject.toml`; beroenden har installerats om.
- [ ] `store=False` anges vid varje `responses.create` anrop.
- [ ] Ingen `api_version` vid konstruktion av klienten; `AZURE_OPENAI_API_VERSION` har tagits bort från miljöfiler och infrastruktur.

### Kontroller för testinfrastruktur (alla måste godkännas)

- [ ] Inga träffar för `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] Inga träffar för `rg "_azure_ad_token_provider" tests/` — kontrollerna har uppdaterats för att verifiera `isinstance(client, AsyncOpenAI)` eller `base_url`.
- [ ] Inga träffar för `rg "prompt_filter_results|content_filter_results" tests/` — Azure-specifika filtermocks har tagits bort.
- [ ] Mock-fixtures använder `kwargs.get("input")` inte `kwargs.get("messages")`.
- [ ] Ögonblicksbilder / golden-filer har uppdaterats till Responses-formatet för strömning (inga `choices[0]`, `function_call`, `logprobs`osv.).
- [ ] `pytest` godkänns utan fel efter alla testuppdateringar.

### Beteendekontroller (verifiera manuellt eller med en testharness)

- [ ] **Grundläggande komplettering**: icke-strömmande `responses.create` returnerar icke-tomt `output_text`.
- [ ] **Likvärdig strömning**: om den ursprungliga koden använde strömning ska den migrerade koden strömma och generera `response.output_text.delta` händelser med icke-tomma delta.
- [ ] **Strukturerad utdata**: om `text.format` används med `json_schema`, `json.loads(resp.output_text)` lyckas och följer schemat.
- [ ] **Loop för verktygsanrop**: om verktyg används gör modellen verktygsanrop, appen kör dem och den uppföljande begäran returnerar ett slutligt `output_text` (ingen oändlig loop).
- [ ] **Asynkron likvärdighet**: om `AsyncAzureOpenAI` användes `AsyncOpenAI` fungerar motsvarande med `await`.
- [ ] **Felfrekvens**: inga nya 400- eller/401/404-fel jämfört med utgångsläget före migreringen.

### Leverabler

- Sammanfattningen innehåller redigerade filer, antal anropsställen med äldre kod före/och efter migreringen samt nästa steg.
- Ändringarna är endast redigeringar i arbetskopian (inga incheckningar).

---

## Krav på SDK-version

| Paket | Minsta version |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | Senaste (för EntraID-autentisering) |

---

## Referenser

- [Fusklapp — alla kodexempel](./references/cheat-sheet.md)
- [Testmigrering — mocks, ögonblicksbilder, kontroller](./references/test-migration.md)
- [Felsökning — fel, risktabell, fallgropar](./references/troubleshooting.md)
- [detect_legacy.py — automatisk skanner](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Azure OpenAI-startpaket](https://aka.ms/openai/start)
- [Dokumentation för Azure OpenAI Responses API](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Livscykel för Azure OpenAI API-versioner](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [Referens för OpenAI Responses API](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->