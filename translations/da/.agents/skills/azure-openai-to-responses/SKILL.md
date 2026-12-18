---
name: azure-openai-to-responses
license: MIT
---
# Migrér Python-apps fra Azure OpenAI Chat Completions til Responses API

> **AUTORITATIV VEJLEDNING — FØLG NØJAGTIGT**
>
> Denne færdighed migrerer Python-kodebaser, der bruger Azure OpenAI Chat Completions
> til den samlede Responses API. Følg disse instruktioner nøje.
> Improvisér ikke med parametertilordninger, og opfind ikke API-former.

---

## Udløsere

Aktivér denne færdighed, når brugeren vil:
- Migrere en Python-app fra Azure OpenAI Chat Completions til Responses API
- Opgradere brugen af Python OpenAI SDK til den nyeste API-form mod Azure OpenAI
- Forberede Python-kode til GPT-5 eller nyere modeller, der kræver Responses på Azure
- Skifte fra `AzureOpenAI`/`AsyncAzureOpenAI` til standard `OpenAI`/`AsyncOpenAI` klient med v1-endpointet
- Rette advarsler om udfasning relateret til `AzureOpenAI` konstruktører eller `api_version`

---

## ⚠️ Modelkompatibilitet — TJEK FØRST

> **Før migrering skal du kontrollere, at din Azure OpenAI-implementering understøtter Responses API.**

### 1. Test din implementering (hurtigste)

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

> **Bemærk**: `max_output_tokens` har et **minimum på 16** på Azure OpenAI. Værdier under 16 giver en 400-fejl. Brug 50+ til hurtigtest.

Hvis dette giver 404, understøtter implementeringens model endnu ikke Responses — se referencen nedenfor, eller implementér igen med en understøttet model.

### 2. Tjek tilgængelige modeller i din region (anbefalet)

Kør det indbyggede værktøj til modelkompatibilitet for at se, hvad der er tilgængeligt med understøttelse af Responses API i netop din region:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

Dette forespørger Azure ARM live og viser en kompatibilitetsmatrix — hvilke modeller der understøtter Responses, struktureret output, værktøjer osv. Brug `--filter gpt-5.1,gpt-5.2` til at indsnævre resultaterne eller `--json` til scripting.

### 3. Fuld reference til modelunderstøttelse

- **Liveforespørgsel**: `python migrate.py models` (se ovenfor — regionsspecifik og altid opdateret)
- **Gennemse tilgængelighed**: [Oversigtstabel over modeller og regional tilgængelighed](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **Hurtigstart og vejledning**: **https://aka.ms/openai/start**

### ⚠️ Begrænsninger for ældre modeller

> **ADVARSEL**: Ældre modeller (dem, der er ældre end `gpt-4.1`) understøtter muligvis ikke alle funktioner i Responses API fuldt ud.
>
> Kendte begrænsninger ved ældre modeller:
> - **`reasoning` parameteren**: Understøttes ikke på mange modeller uden ræsonnering. Migrér kun `reasoning` hvis den allerede var til stede i den oprindelige kode.
> - **`seed` parameteren**: Understøttes slet ikke i Responses API — fjern den fra alle anmodninger.
> - **Struktureret output via `text.format`**: Ældre modeller håndhæver muligvis ikke `strict: true` JSON-skemaer pålideligt.
> - **Værktøjsorkestrering**: GPT-5+ orkestrerer værktøjskald som en del af den interne ræsonnering. Ældre modeller med Responses fungerer stadig, men mangler denne dybe integration.
> - **Temperaturbegrænsninger**: Ved migrering til `gpt-5`skal temperature udelades eller angives til `1`. Ældre modeller har ikke denne begrænsning.

### O-seriens ræsonneringsmodeller (o1, o3-mini, o3, o4-mini)

Modeller i O-serien har unikke parameterbegrænsninger. Ved migrering af apps, der er målrettet modeller i O-serien:

- **`temperature`**: Skal være `1` (eller udelades). Modeller i O-serien accepterer ikke andre værdier.
- **`max_completion_tokens` → `max_output_tokens`**: Apps, der bruger den Azure-specifikke `max_completion_tokens` skal skifte til `max_output_tokens`. Angiv høje værdier (4096+) fordi ræsonneringstokener tæller med i grænsen.
- **`reasoning_effort`**: Hvis appen bruger `reasoning_effort` (lav/middel/høj), skal den bevares — Responses API understøtter denne parameter for modeller i O-serien.
- **Streamingadfærd**: Modeller i O-serien kan bufferlagre output, indtil ræsonneringen er færdig, før de udsender tekst-delta-hændelser. Streaming fungerer stadig, men den første `response.output_text.delta` kan komme efter en længere forsinkelse end med GPT-modeller.
- **`top_p`**: Understøttes ikke i O-serien — fjern den, hvis den findes.
- **Brug af værktøjer**: Modeller i O-serien understøtter værktøjer via Responses API på samme måde som GPT-modeller, men kvaliteten af orkestreringen af værktøjskald varierer fra model til model.

**Handling — proaktiv modelrådgivning**: Under scanningsfasen skal du tjekke, hvilken model appen er målrettet mod (implementeringsnavne, miljøvariabler, konfiguration). Hvis modellen er ældre end `gpt-4.1` (ikke gpt-4.1+), skal du proaktivt fortælle brugeren:
- Migreringen fungerer til grundlæggende tekst, chat, streaming og værktøjer på den nuværende model.
- Nyere modeller (`gpt-5.1`, `gpt-5.2`) tilbyder bedre værktøjsorkestrering, håndhævelse af struktureret output, ræsonnering og tilgængelighed på tværs af regioner.
- De bør overveje at opgradere deres implementering, når de er klar — det blokerer ikke migreringen.

Blokér eller afvis ikke migrering på baggrund af modelversionen. Rådgivningen er kun til orientering.

### GitHub Models understøtter IKKE Responses API

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) understøtter ikke Responses API.**

Hvis kodebasen har en kodevej for GitHub Models (så kig efter `base_url` der peger på `models.github.ai` eller `models.inference.ai.azure.com`), **fjern den helt** under migreringen. Responses API kræver Azure OpenAI, OpenAI eller et kompatibelt lokalt endpoint (f.eks. Ollama med understøttelse af Responses).

Handling under scanningen:
- Markér eventuelle kodeveje for GitHub Models, der skal fjernes.

---

## Frameworkmigrering

Mange apps bruger frameworks på højere niveau oven på OpenAI. Ved migrering af disse ændres frameworkets egen API — ikke kun de underliggende OpenAI-kald.

### Microsoft Agent Framework (MAF)

**Tjek først din MAF-version** — migreringen afhænger af, om du bruger MAF 1.0.0+ eller en beta før 1.0.0/rc.

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **bruger allerede Responses API** — ingen migrering nødvendig. Hvis kodebasen bruger den ældre `OpenAIChatCompletionClient` (som bruger `chat.completions.create`), skal den erstattes med `OpenAIChatClient`.

| Før | Efter |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

Sådan tjekker du din version: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF før 1.0.0 (beta/rc-udgivelser)

I MAF før 1.0.0 `OpenAIChatClient` brugte Chat Completions. Opgradér til `agent-framework-openai>=1.0.0` hvor `OpenAIChatClient` bruger Responses API som standard.

Ingen andre ændringer er nødvendige — `Agent` og værktøjs-API'erne forbliver de samme.

### LangChain (`langchain-openai`)

Tilføj `use_responses_api=True` til `ChatOpenAI()`. Opdatér også adgangen til svar fra `.content` til `.text`.

| Før | Efter |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

Se komplette kodeeksempler før/efter i [cheat-sheet.md](./references/cheat-sheet.md).

---

## Vejledning til frontendmigrering

> **Responses API er en serverbaseret funktion.** Migrér din Python-backend; frontendens HTTP-kontrakt bør forblive uændret, medmindre din backend blot videresender kald — i så fald kan du overveje at bruge Responses-anmodningsformatet for at fjerne et oversættelseslag. Hvis frontenden kalder OpenAI direkte med en klientnøgle, skal disse kald først flyttes til en backend.

### `@microsoft/ai-chat-protocol` udfasning

Pakken `@microsoft/ai-chat-protocol` npm er udfaset og bør erstattes med [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream). Hvis du støder på den i en frontend:

1. Erstat CDN-scriptmærket:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. Fjern `AIChatProtocolClient` instansen (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. Erstat `client.getStreamedCompletion(messages)` med et direkte `fetch()` kald til backendens streaming-endpoint.
4. Erstat `for await (const response of result)` med `for await (const chunk of readNDJSONStream(response.body))`.
5. Opdatér egenskabsadgang fra `response.delta.content` / `response.error` til `chunk.delta.content` / `chunk.error`.

---

## Mål

- Find alle Python-kaldesteder, der bruger Chat Completions eller ældre Completions mod Azure OpenAI.
- Foreslå en migreringsplan og rækkefølge for Python-kodebasen.
- Foretag sikre, minimale ændringer for at skifte til Responses API.
- Opdatér kaldende kode, så den bruger Responses-outputskemaet; ingen kompatibilitetsomslag bagud.
- Kør tests/og lint; ret trivielle brud, der skyldes migreringen.
- Forbered små, gennemgåelige ændringssæt, og giv en afsluttende opsummering med diff'er (foretag ikke commit).

---

## Sikkerhedsforanstaltninger

- Redigér kun filer i git-arbejdsområdet. Skriv aldrig uden for det.
- Bevar ikke shims til bagudkompatibilitet; migrér koden til den nye API-form.
- Efterlad ikke forældede/overgangskommentarer eller sikkerhedskopifiler.
- Bevar streamingsemantikken, hvis den blev brugt tidligere; ellers skal du bruge ikke-streaming.
- Bed om godkendelse, før du kører kommandoer eller netværkskald, hvis godkendelsestilstand er slået til.
- Kør ikke `git add`/`git commit`/`git push`; foretag kun ændringer i arbejdstræet.

---

## Trin 0: Azure OpenAI-klientmigrering (Forudsætning)

Hvis kodebasen bruger `AzureOpenAI` eller `AsyncAzureOpenAI` konstruktører, skal du først migrere til standard- `OpenAI` / `AsyncOpenAI` konstruktørerne. De Azure-specifikke konstruktører er udfaset i `openai>=1.108.1`.

### Hvorfor v1-API-stien?

Det nye `/openai/v1` endpoint bruger standard- `OpenAI()` klienten i stedet for `AzureOpenAI()`, kræver ingen `api_version` parameter og fungerer på samme måde med OpenAI og Azure OpenAI. Den samme klientkode er fremtidssikret — ingen versionsstyring er nødvendig.

### Vigtige ændringer

| Før | Efter |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | Fjern helt |

### Oprydningstjekliste

- Fjern `api_version` argumentet fra klientkonstruktionen.
- Fjern `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` miljøvariabler fra `.env`, appindstillinger og Bicep-/infrastrukturfiler.
- Omdøb `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` i `.env`, appindstillinger, Bicep-/infrastruktur og testfixtures (standardkonventionen for Azure Identity SDK).
- Sørg for `openai>=1.108.1` i `requirements.txt` eller `pyproject.toml`.

### Migrering af miljøvariabler

| Gammel miljøvariabel | Handling | Bemærkninger |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **Fjern** | Intet `api_version` nødvendigt med v1-endpointet |
| `AZURE_OPENAI_API_VERSION` | **Fjern** | Samme som ovenfor |
| `AZURE_OPENAI_CLIENT_ID` | **Omdøb** → `AZURE_CLIENT_ID` | Standardkonventionen for Azure Identity SDK for `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **Behold** | Stadig nødvendig til `base_url` konstruktion |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **Behold** | Bruges som `model` parameter i `responses.create` |
| `AZURE_OPENAI_API_KEY` | **Behold** | Bruges som `api_key` til nøglebaseret godkendelse |

Se kodeeksempler til klientopsætning (synkron, asynkron, EntraID, API-nøgle, flere lejere), se [cheat-sheet.md](./references/cheat-sheet.md).

---

## Trin 1: Find kaldesteder med ældre API'er

Kør [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) scriptet for at finde alle kaldesteder, der skal migreres:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

Eller kør disse søgninger manuelt — hvert match er et mål for migrering:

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

### Heuristikker (find og omskriv)

- **Chat Completions-klient**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Azure-klientkonstruktører**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **Værktøjer**: konvertér funktionskaldsværktøjsdefinitioner fra det indlejrede format (`{"type": "function", "function": {"name": ...}}`) til det flade Responses-format (`{"type": "function", "name": ...}`); brug `tool_choice`; returnér værktøjsresultater som `{"type": "function_call_output", "call_id": ..., "output": ...}` elementer (ikke `{"role": "tool", ...}`).
- **Værktøjskald i flere omgange**: når modellen returnerer funktionskald, skal du tilføje `response.output` items til samtalen (ikke en manuel `{"role": "assistant", "tool_calls": [...]}` dict), og derefter tilføje `function_call_output` items for hvert resultat.
- **Few-shot-eksempler på værktøjskald**: hvis samtalen indeholder hardcodede eksempler på værktøjskald, skal du konvertere dem til `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` items. ID'er skal begynde med `fc_`.
- **`pydantic_function_tool()`**: denne hjælpefunktion genererer stadig det gamle indlejrede format og er **ikke kompatibel** med `responses.create()`. Erstat den med manuelle værktøjsdefinitioner eller en wrapper, der flader formatet ud.
- **Flere omgange**: vedligehold samtalehistorikken i appen; send tidligere omgange via `input` items.
- **Formatering**: erstat Chats øverste `response_format` med `text.format` i Responses. Kanonisk format: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **Indholdselementer**: erstat Chat `content[].type: "text"` med Responses `content[].type: "input_text"` for bruger-/og systemomgange.
- **Billedindholdselementer**: erstat Chat `content[].type: "image_url"` med Responses `content[].type: "input_image"`. Feltet `image_url` ændres fra et indlejret objekt `{"url": "..."}` til en flad streng. Se oversigten med eksempler på før/og efter.
- **Reasoning-indsats**: **migrer kun `reasoning` hvis det allerede findes i den oprindelige kode**.
- **Håndtering af fejl i indholdsfilter**: fejlens brødtekststruktur er ændret. Chat Completions brugte `error.body["innererror"]["content_filter_result"]` (ental); Responses API bruger `error.body["content_filters"][0]["content_filter_results"]` (flertal, inde i et array). Kode, der tilgår `innererror` vil udløse `KeyError`. Omskriv, så den bruger den nye sti.
- **Direkte HTTP-kald**: hvis appen kalder Azure OpenAI REST API direkte (via `requests`, `httpx`, osv.) med `/openai/deployments/{name}/chat/completions?api-version=...`, omskriv til `/openai/v1/responses`. Anmodningens brødtekst ændres: `messages` → `input`, tilføj `max_output_tokens` og `store: false`, fjern `api-version` forespørgselsparameter. Svarets brødtekst ændres: `choices[0].message.content` → `output[0].content[0].text` (bemærk: `output_text` er en bekvemmelighedsegenskab i SDK'et, som ikke findes i rå REST-JSON).

---

## Trin 2: Anvend migreringen

### Migreringsnoter (Chat Completions → Responses)

- **Hvorfor migrere**: Responses er den samlede API til tekst, værktøjer og streaming; Chat Completions er forældet. Med GPT-5 kræves Responses for at opnå den bedste ydeevne.
- **HTTP**: Azure-slutpunktet ændres fra `/openai/deployments/{name}/chat/completions` til `/openai/v1/responses`.
- **Felter**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` forbliver uændret.
- **Formatering**: `response_format` → `text.format` med et korrekt objekt.
- **Indholdselementer**: Erstat Chat `content[].type: "text"` med Responses `content[].type: "input_text"` for system-/og brugeromgange.
- **Billedindholdselementer**: Erstat Chat `content[].type: "image_url"` med Responses `content[].type: "input_image"`. Udflad feltet `image_url` fra `{"image_url": {"url": "..."}}` til `{"image_url": "..."}` (en almindelig streng — enten en HTTPS-URL eller en `data:image/...;base64,...` data-URI).

### Reference til parameterkortlægning

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (array med elementer) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (objekt) |
| `temperature` | `temperature` (uændret) |
| `stop` | `stop` (uændret) |
| `frequency_penalty` | `frequency_penalty` (uændret) |
| `presence_penalty` | `presence_penalty` (uændret) |
| `tools` / funktionskald | `tools` (uændret) |
| `seed` | **Fjern** (ikke understøttet) |
| `store` | `store` (angivet til `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (flad streng) |

Du finder komplette kodeeksempler på før/og efter i [cheat-sheet.md](./references/cheat-sheet.md).

Se oplysninger om migrering af testinfrastrukturen (mocks, snapshots, assertions)i [test-migration.md](./references/test-migration.md).

Se oplysninger om fejlfinding, fejl og faldgruber i [troubleshooting.md](./references/troubleshooting.md).

---

## Opbevaring af data og tilstand

- Angiv `store: false` for alle Responses-anmodninger.
- Stol ikke på tidligere meddelelses-id'er eller kontekst, der er gemt på serveren; administrer tilstanden på klienten, og begræns metadata.

---

## Acceptkriterier

### Krav til kode (alle skal bestås)

- [ ] Ingen forekomster af `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` i migrerede filer.
- [ ] Ingen forekomster af `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — alle konstruktører bruger `OpenAI`/`AsyncOpenAI` med v1-slutpunktet.
- [ ] Ingen forekomster af `rg "models\.github\.ai|models\.inference\.ai\.azure"` — GitHub Models-kodestier er fjernet.
- [ ] Ingen forekomster af `rg "OpenAIChatCompletionClient"` — MAF 1.0.0+ bruger `OpenAIChatClient` (som bruger Responses API). I versioner før 1.0.0 skal du opgradere til `agent-framework-openai>=1.0.0`.
- [ ] Alle `ChatOpenAI(...)` kald inkluderer `use_responses_api=True`.
- [ ] Ingen forekomster af `rg "choices\[0\]"` — al adgang til svar bruger `resp.output_text` eller Responses-outputskemaet.
- [ ] Ingen `response_format` på øverste niveau; al struktureret output bruger `text={"format": {...}}`.
- [ ] `openai>=1.108.1` og `azure-identity` i `requirements.txt` eller `pyproject.toml`; afhængigheder geninstalleret.
- [ ] `store=False` angivet ved hvert `responses.create` kald.
- [ ] Ingen `api_version` i klientkonstruktionen; `AZURE_OPENAI_API_VERSION` fjernet fra miljøfiler og infrastruktur.

### Krav til testinfrastruktur (alle skal bestås)

- [ ] Ingen forekomster af `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] Ingen forekomster af `rg "_azure_ad_token_provider" tests/` — assertions er opdateret til at kontrollere `isinstance(client, AsyncOpenAI)` eller `base_url`.
- [ ] Ingen forekomster af `rg "prompt_filter_results|content_filter_results" tests/` — Azure-specifikke filter-mocks er fjernet.
- [ ] Mock-fixtures bruger `kwargs.get("input")` ikke `kwargs.get("messages")`.
- [ ] Snapshot- / golden-filer er opdateret til Responses-streamingformatet (ingen `choices[0]`, `function_call`, `logprobs`, osv.).
- [ ] `pytest` bestås uden fejl, når alle testopdateringer er udført.

### Krav til funktionalitet (verificeres manuelt eller via en testramme)

- [ ] **Grundlæggende fuldførelse**: ikke-streaming `responses.create` returnerer ikke-tom `output_text`.
- [ ] **Streamingparitet**: hvis den oprindelige kode brugte streaming, streamer den migrerede kode og udsender `response.output_text.delta` hændelser med ikke-tomme deltaer.
- [ ] **Struktureret output**: hvis `text.format` med `json_schema`, `json.loads(resp.output_text)` bruges, lykkes det, og resultatet overholder skemaet.
- [ ] **Værktøjskaldsloop**: hvis der bruges værktøjer, foretager modellen værktøjskald, appen udfører dem, og den efterfølgende anmodning returnerer et endeligt `output_text` (ingen uendelig løkke).
- [ ] **Asynkron paritet**: hvis `AsyncAzureOpenAI` blev brugt, `AsyncOpenAI` fungerer tilsvarende med `await`.
- [ ] **Fejlrate**: ingen nye 400-/401/eller 404-fejl sammenlignet med grundlinjen før migreringen.

### Leverancer

- Resuméet indeholder redigerede filer, antal før/og efter for ældre kaldesteder samt næste trin.
- Ændringerne er kun redigeringer i arbejdstræet (ingen commits).

---

## Krav til SDK-version

| Pakke | Minimumsversion |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | Seneste (til EntraID-godkendelse) |

---

## Referencer

- [Oversigt — alle kodestykker](./references/cheat-sheet.md)
- [Testmigrering — mocks, snapshots, assertions](./references/test-migration.md)
- [Fejlfinding — fejl, risikotabel, faldgruber](./references/troubleshooting.md)
- [detect_legacy.py — automatisk scanner](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Azure OpenAI-startsæt](https://aka.ms/openai/start)
- [Dokumentation til Azure OpenAI Responses API](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Azure OpenAI API-versioners livscyklus](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [OpenAI Responses API-reference](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->