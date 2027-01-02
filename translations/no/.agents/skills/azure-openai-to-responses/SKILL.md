---
name: azure-openai-to-responses
license: MIT
---
# Migrer Python-apper fra Azure OpenAI Chat Completions til Responses API

> **AUTORITATIV VEILEDNING — FØLGES NØYAKTIG**
>
> Denne ferdigheten migrerer Python-kodebaser som bruker Azure OpenAI Chat Completions
> til den enhetlige Responses API. Følg disse instruksjonene nøyaktig.
> Ikke improviser med parameterkoblinger eller finn på API-former.

---

## Utløsere

Aktiver denne ferdigheten når brukeren vil:
- Migrere en Python-app fra Azure OpenAI Chat Completions til Responses API
- Oppgradere bruken av Python OpenAI SDK til den nyeste API-formen med Azure OpenAI
- Klargjøre Python-kode for GPT-5 eller nyere modeller som krever Responses på Azure
- Bytte fra `AzureOpenAI`/`AsyncAzureOpenAI` til standard `OpenAI`/`AsyncOpenAI` klient med v1-endepunktet
- Fikse advarsler om foreldelse knyttet til `AzureOpenAI` konstruktører eller `api_version`

---

## ⚠️ Modellkompatibilitet — SJEKK FØRST

> **Før du migrerer, må du kontrollere at Azure OpenAI-distribusjonen din støtter Responses API.**

### 1. Røyk-test distribusjonen din (raskest)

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

> **Merk**: `max_output_tokens` har et **minimum på 16** i Azure OpenAI. Verdier under 16 gir en 400-feil. Bruk 50+ for røyk-tester.

Hvis dette gir 404, støtter ikke distribusjonens modell Responses ennå — sjekk referansen nedenfor eller distribuer på nytt med en støttet modell.

### 2. Sjekk tilgjengelige modeller i regionen din (anbefalt)

Kjør det innebygde verktøyet for modellkompatibilitet for å se hvilke modeller med støtte for Responses API som er tilgjengelige i den aktuelle regionen din:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

Dette spør Azure ARM direkte og viser en kompatibilitetsmatrise — hvilke modeller som støtter Responses, strukturert utdata, verktøy osv. Bruk `--filter gpt-5.1,gpt-5.2` for å avgrense resultatene eller `--json` for skripting.

### 3. Fullstendig referanse for modellstøtte

- **Direkte spørring**: `python migrate.py models` (se ovenfor — regionspesifikk, alltid oppdatert)
- **Se tilgjengelighet**: [Sammendragstabell over modeller og regional tilgjengelighet](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **Hurtigstart og veiledning**: **https://aka.ms/openai/start**

### ⚠️ Begrensninger for eldre modeller

> **ADVARSEL**: Eldre modeller (de som er eldre enn `gpt-4.1`) støtter kanskje ikke alle funksjonene i Responses API fullt ut.
>
> Kjente begrensninger med eldre modeller:
> - **`reasoning` parameter**: Støttes ikke på mange modeller uten resonnering. Migrer bare `reasoning` hvis den allerede fantes i den opprinnelige koden.
> - **`seed` parameter**: Støttes ikke i Responses API i det hele tatt — fjern den fra alle forespørsler.
> - **Strukturert utdata via `text.format`**: Eldre modeller håndhever kanskje ikke `strict: true` JSON-skjemaer pålitelig.
> - **Verktøyorkestrering**: GPT-5+ orkestrerer verktøykall som en del av intern resonnering. Eldre modeller fungerer fortsatt med Responses, men mangler denne dype integrasjonen.
> - **Begrensninger for temperatur**: Når du migrerer til `gpt-5`, må temperature utelates eller settes til `1`. Eldre modeller har ingen slik begrensning.

### O-seriens resonneringsmodeller (o1, o3-mini, o3, o4-mini)

O-seriens modeller har unike parameterbegrensninger. Når du migrerer apper som bruker O-seriens modeller:

- **`temperature`**: Må være `1` (eller utelatt). O-seriens modeller godtar ingen andre verdier.
- **`max_completion_tokens` → `max_output_tokens`**: Apper som bruker den Azure-spesifikke `max_completion_tokens` må bytte til `max_output_tokens`. Angi høye verdier (4096+) fordi resonneringstokener teller med i grensen.
- **`reasoning_effort`**: Hvis appen bruker `reasoning_effort` (lav/middels/høy), behold den — Responses API støtter denne parameteren for O-seriens modeller.
- **Strømmeatferd**: O-seriens modeller kan bufre utdata til resonneringen er fullført før de sender ut tekst-delta-hendelser. Strømming fungerer fortsatt, men den første `response.output_text.delta` kan komme etter en lengre forsinkelse enn med GPT-modeller.
- **`top_p`**: Støttes ikke på O-serien — fjern den hvis den finnes.
- **Bruk av verktøy**: O-seriens modeller støtter verktøy via Responses API på samme måte som GPT-modeller, men kvaliteten på orkestreringen av verktøykall varierer fra modell til modell.

**Tiltak — proaktiv veiledning om modell**: Kontroller hvilken modell appen bruker i skannefasen (distribusjonsnavn, miljøvariabler, konfigurasjon). Hvis modellen er eldre enn `gpt-4.1` (ikke gpt-4.1+), bør du proaktivt informere brukeren:
- Migreringen vil fungere for grunnleggende tekst, chat, strømming og verktøy med den nåværende modellen.
- Nyere modeller (`gpt-5.1`, `gpt-5.2`) gir bedre verktøyorkestrering, håndheving av strukturert utdata, resonnering og tilgjengelighet på tvers av regioner.
- De bør vurdere å oppgradere distribusjonen når de er klare — dette hindrer ikke migreringen.

Ikke blokker eller avvis migrering basert på modellversjon. Veiledningen er kun til informasjon.

### GitHub Models støtter IKKE Responses API

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) støtter ikke Responses API.**

Hvis kodebasen har en kodebane for GitHub Models (se etter `base_url` som peker til `models.github.ai` eller `models.inference.ai.azure.com`), **fjern den helt** under migreringen. Responses API krever Azure OpenAI, OpenAI eller et kompatibelt lokalt endepunkt (f.eks. Ollama med støtte for Responses).

Tiltak under skanningen:
- Merk alle kodebaner for GitHub Models for fjerning.

---

## Migrering av rammeverk

Mange apper bruker rammeverk på høyt nivå oppå OpenAI. Når du migrerer disse, endres rammeverkets eget API — ikke bare de underliggende OpenAI-kallene.

### Microsoft Agent Framework (MAF)

**Sjekk MAF-versjonen først** — migreringen avhenger av om du bruker MAF 1.0.0+ eller en beta før 1.0.0/rc.

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **bruker allerede Responses API** — ingen migrering er nødvendig. Hvis kodebasen bruker den eldre `OpenAIChatCompletionClient` (som bruker `chat.completions.create`), erstatt den med `OpenAIChatClient`.

| Før | Etter |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

Slik sjekker du versjonen: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF før 1.0.0 (beta/rc-utgivelser)

I MAF før 1.0.0 `OpenAIChatClient` brukte Chat Completions. Oppgrader til `agent-framework-openai>=1.0.0` der `OpenAIChatClient` bruker Responses API som standard.

Ingen andre endringer er nødvendige — `Agent` og verktøy-API-ene forblir de samme.

### LangChain (`langchain-openai`)

Legg til `use_responses_api=True` i `ChatOpenAI()`. Oppdater også tilgangen til svaret fra `.content` til `.text`.

| Før | Etter |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

For fullstendige kodeeksempler før/og etter, se [cheat-sheet.md](./references/cheat-sheet.md).

---

## Veiledning for migrering av frontend

> **Responses API er en sak for serversiden.** Migrer Python-bakenden; HTTP-kontrakten for frontend skal forbli uendret med mindre bakenden bare videresender forespørsler — i så fall bør du vurdere å ta i bruk forespørselsformen til Responses for å fjerne et oversettelseslag. Hvis frontend kaller OpenAI direkte med en nøkkel på klientsiden, flytt disse kallene til en backend først.

### `@microsoft/ai-chat-protocol` foreldelse

Pakken `@microsoft/ai-chat-protocol` npm er foreldet og bør erstattes med [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream). Hvis du finner den i en frontend:

1. Erstatt CDN-skript-taggen:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. Fjern `AIChatProtocolClient` instansieringen (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. Erstatt `client.getStreamedCompletion(messages)` med et direkte `fetch()` kall til strømmeendepunktet i bakenden.
4. Erstatt `for await (const response of result)` med `for await (const chunk of readNDJSONStream(response.body))`.
5. Oppdater tilgang til egenskaper fra `response.delta.content` / `response.error` til `chunk.delta.content` / `chunk.error`.

---

## Mål

- Kartlegg alle Python-kallsteder som bruker Chat Completions eller eldre Completions med Azure OpenAI.
- Foreslå en migreringsplan og rekkefølge for Python-kodebasen.
- Gjør trygge, minimale endringer for å bytte til Responses API.
- Oppdater kallere slik at de bruker Responses-utdataskjemaet; ingen omslag for bakoverkompatibilitet.
- Kjør tester/lint-verktøy; rett opp enkle feil som migreringen forårsaker.
- Klargjør små endringssett som er enkle å gjennomgå, og gi et endelig sammendrag med diff-er (ikke gjør commit).

---

## Sikkerhetsregler

- Endre bare filer i Git-arbeidsområdet. Skriv aldri utenfor det.
- Ikke behold mellomlag for bakoverkompatibilitet; migrer koden til den nye API-formen.
- Ikke la igjen foreldede/overgangskommentarer eller sikkerhetskopifiler.
- Behold strømmesemantikken hvis den ble brukt tidligere; bruk ellers ikke-strømming.
- Be om godkjenning før du kjører kommandoer eller nettverkskall hvis godkjenningsmodus er aktivert.
- Ikke kjør `git add`/`git commit`/`git push`; gjør bare endringer i arbeidskopien.

---

## Trinn 0: Migrering av Azure OpenAI-klient (Forutsetning)

Hvis kodebasen bruker `AzureOpenAI` eller `AsyncAzureOpenAI` konstruktører, migrer først til standard `OpenAI` / `AsyncOpenAI` konstruktører. De Azure-spesifikke konstruktørene er foreldet i `openai>=1.108.1`.

### Hvorfor v1 API-banen?

Det nye `/openai/v1` endepunktet bruker standard `OpenAI()` klient i stedet for `AzureOpenAI()`, krever ingen `api_version` parameter og fungerer likt med OpenAI og Azure OpenAI. Den samme klientkoden er fremtidssikker — ingen versjonshåndtering er nødvendig.

### Viktige endringer

| Før | Etter |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | Fjern helt |

### Sjekkliste for opprydding

- Fjern `api_version` argumentet fra klientkonstruksjonen.
- Fjern `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` miljøvariabler fra `.env`, appinnstillinger og Bicep/infrastrukturfiler.
- Gi nytt navn til `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` i `.env`, appinnstillinger, Bicep/infrastruktur og test-fixtures (standardkonvensjonen for Azure Identity SDK).
- Sørg for at `openai>=1.108.1` i `requirements.txt` eller `pyproject.toml`.

### Migrering av miljøvariabler

| Gammel miljøvariabel | Handling | Merknader |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **Fjern** | Ingen `api_version` nødvendig med v1-endepunktet |
| `AZURE_OPENAI_API_VERSION` | **Fjern** | Samme som ovenfor |
| `AZURE_OPENAI_CLIENT_ID` | **Gi nytt navn** → `AZURE_CLIENT_ID` | Standardkonvensjon for Azure Identity SDK for `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **Behold** | Fortsatt nødvendig for `base_url` konstruksjon |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **Behold** | Brukes som `model` parameter i `responses.create` |
| `AZURE_OPENAI_API_KEY` | **Behold** | Brukes som `api_key` for nøkkelbasert autentisering |

For kodeeksempler på klientoppsett (synkron, asynkron, EntraID, API-nøkkel, flere leietakere), se [cheat-sheet.md](./references/cheat-sheet.md).

---

## Trinn 1: Finn eldre kallsteder

Kjør [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) skriptet for å finne alle kallsteder som må migreres:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

Eller kjør disse søkene manuelt — hvert treff er et migreringsmål:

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

### Heuristikker (finn og skriv om)

- **Chat Completions-klient**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Azure-klientkonstruktører**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **Verktøy**: konverter definisjoner av verktøy for funksjonskall fra nestet format (`{"type": "function", "function": {"name": ...}}`) til flatt Responses-format (`{"type": "function", "name": ...}`); bruk `tool_choice`; returner verktøyresultater som `{"type": "function_call_output", "call_id": ..., "output": ...}` elementer (ikke `{"role": "tool", ...}`).
- **Verktøy-rundturer**: når modellen returnerer funksjonskall, legg til `response.output` elementer i samtalen (ikke en manuell `{"role": "assistant", "tool_calls": [...]}` dict), og legg deretter til `function_call_output` elementer for hvert resultat.
- **Few-shot-eksempler for verktøy**: hvis samtalen inneholder hardkodede eksempler på verktøykall, konverter dem til `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` elementer. ID-er må begynne med `fc_`.
- **`pydantic_function_tool()`**: denne hjelpefunksjonen genererer fortsatt det gamle nestede formatet og er **ikke kompatibel** med `responses.create()`. Erstatt med manuelle verktøydefinisjoner eller en wrapper som flater ut formatet.
- **Flere meldingsrunder**: behold samtalehistorikken i appen; send tidligere meldingsrunder via `input` elementer.
- **Formatering**: erstatt Chat sitt toppnivå- `response_format` med `text.format` i Responses. Kanonisk form: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **Innholdselementer**: erstatt Chat `content[].type: "text"` med Responses `content[].type: "input_text"` for bruker-/og systemturer.
- **Bildeinnholdselementer**: erstatt Chat `content[].type: "image_url"` med Responses `content[].type: "input_image"`. Feltet `image_url` endres fra et nestet objekt `{"url": "..."}` til en flat streng. Se juksearket for før-/og etter-eksempler.
- **Resonneringsinnsats**: **migrer bare `reasoning` hvis det allerede finnes i den opprinnelige koden**.
- **Håndtering av innholdsfilterfeil**: strukturen til feilresponsen er endret. Chat Completions brukte `error.body["innererror"]["content_filter_result"]` (entallsformen); Responses API bruker `error.body["content_filters"][0]["content_filter_results"]` (flertallsformen, inne i en matrise). Kode som bruker `innererror` vil utløse `KeyError`. Skriv om til å bruke den nye banen.
- **Direkte HTTP-kall**: hvis appen kaller Azure OpenAI REST API direkte (via `requests`, `httpx`osv.) med `/openai/deployments/{name}/chat/completions?api-version=...`skriv om til `/openai/v1/responses`. Forespørselsteksten endres: `messages` → `input`, legg til `max_output_tokens` og `store: false`, fjern `api-version` spørringsparameter. Svarteksten endres: `choices[0].message.content` → `output[0].content[0].text` (merk: `output_text` er en praktisk SDK-egenskap som ikke finnes i rå REST-JSON).

---

## Trinn 2: Utfør migreringen

### Migreringsmerknader (Chat Completions → Responses)

- **Hvorfor migrere**: Responses er det enhetlige API-et for tekst, verktøy og strømming; Chat Completions er utdatert. Med GPT-5 er Responses nødvendig for å oppnå best ytelse.
- **HTTP**: Azure-endepunktet endres fra `/openai/deployments/{name}/chat/completions` til `/openai/v1/responses`.
- **Felter**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` forblir.
- **Formatering**: `response_format` → `text.format` med et ordentlig objekt.
- **Innholdselementer**: Erstatt Chat `content[].type: "text"` med Responses `content[].type: "input_text"` for system-/og brukerturer.
- **Bildeinnholdselementer**: Erstatt Chat `content[].type: "image_url"` med Responses `content[].type: "input_image"`. Flat ut `image_url` feltet fra `{"image_url": {"url": "..."}}` til `{"image_url": "..."}` (en vanlig streng – enten en HTTPS-URL eller en `data:image/...;base64,...` data-URI).

### Referanse for parameterkobling

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (matrise med elementer) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (objekt) |
| `temperature` | `temperature` (uendret) |
| `stop` | `stop` (uendret) |
| `frequency_penalty` | `frequency_penalty` (uendret) |
| `presence_penalty` | `presence_penalty` (uendret) |
| `tools` / funksjonskall | `tools` (uendret) |
| `seed` | **Fjern** (støttes ikke) |
| `store` | `store` (satt til `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (flat streng) |

For fullstendige før-/og etter-kodeeksempler, se [cheat-sheet.md](./references/cheat-sheet.md).

For migrering av testinfrastrukturen (mocker, øyeblikksbilder, påstander), se [test-migration.md](./references/test-migration.md).

For feilsøking av feil og fallgruver, se [troubleshooting.md](./references/troubleshooting.md).

---

## Datalagring og tilstand

- Angi `store: false` for alle Responses-forespørsler.
- Ikke stol på tidligere meldings-ID-er eller serverlagret kontekst; administrer tilstanden på klientsiden, og begrens metadata.

---

## Godkjenningskriterier

### Kriterier på kodenivå (alle må bestås)

- [ ] Ingen treff på `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` i migrerte filer.
- [ ] Ingen treff på `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — alle konstruktører bruker `OpenAI`/`AsyncOpenAI` med v1-endepunktet.
- [ ] Ingen treff på `rg "models\.github\.ai|models\.inference\.ai\.azure"` — kodebaner for GitHub Models er fjernet.
- [ ] Ingen treff på `rg "OpenAIChatCompletionClient"` — kode for MAF 1.0.0+ bruker `OpenAIChatClient` (som bruker Responses API). For versjoner før 1.0.0 må du oppgradere til `agent-framework-openai>=1.0.0`.
- [ ] Alle `ChatOpenAI(...)` kall inkluderer `use_responses_api=True`.
- [ ] Ingen treff på `rg "choices\[0\]"` — all tilgang til svar bruker `resp.output_text` eller Responses-utdataskjemaet.
- [ ] Ingen `response_format` på toppnivå; alle strukturerte utdata bruker `text={"format": {...}}`.
- [ ] `openai>=1.108.1` og `azure-identity` i `requirements.txt` eller `pyproject.toml`; avhengighetene er installert på nytt.
- [ ] `store=False` angitt for hvert `responses.create` kall.
- [ ] Ingen `api_version` ved opprettelse av klienten; `AZURE_OPENAI_API_VERSION` fjernet fra miljøfiler og infrastruktur.

### Kriterier for testinfrastruktur (alle må bestås)

- [ ] Ingen treff på `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] Ingen treff på `rg "_azure_ad_token_provider" tests/` — påstander er oppdatert til å kontrollere `isinstance(client, AsyncOpenAI)` eller `base_url`.
- [ ] Ingen treff på `rg "prompt_filter_results|content_filter_results" tests/` — Azure-spesifikke filtermocker er fjernet.
- [ ] Mock-fixtures bruker `kwargs.get("input")` ikke `kwargs.get("messages")`.
- [ ] Øyeblikksbilder / golden-filer er oppdatert til Responses-formatet for strømming (ingen `choices[0]`, `function_call`, `logprobs`, osv.).
- [ ] `pytest` bestås uten feil etter at alle tester er oppdatert.

### Atferdskriterier (verifiser manuelt eller med en testrigg)

- [ ] **Grunnleggende fullføring**: uten strømming `responses.create` returnerer et ikke-tomt `output_text`.
- [ ] **Paritet for strømming**: hvis den opprinnelige koden brukte strømming, strømmer den migrerte koden og gir `response.output_text.delta` hendelser med ikke-tomme deltaer.
- [ ] **Strukturerte utdata**: hvis `text.format` med `json_schema`, `json.loads(resp.output_text)` lykkes og samsvarer med skjemaet.
- [ ] **Løkke for verktøykall**: hvis verktøy brukes, sender modellen verktøykall, appen utfører dem, og den påfølgende forespørselen returnerer et endelig `output_text` (ingen uendelig løkke).
- [ ] **Asynkron paritet**: hvis `AsyncAzureOpenAI` ble brukt, `AsyncOpenAI` tilsvarende fungerer med `await`.
- [ ] **Feilrate**: ingen nye 400-/401/eller 404-feil sammenlignet med grunnlinjen før migreringen.

### Leveranser

- Sammendraget inneholder redigerte filer, antall før-/og etter migreringen av eldre kallesteder, samt neste steg.
- Endringene er kun redigeringer i arbeidstreet (ingen commits).

---

## Krav til SDK-versjon

| Pakke | Minimumsversjon |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | Nyeste (for EntraID-autentisering) |

---

## Referanser

- [Jukseark – alle kodeeksempler](./references/cheat-sheet.md)
- [Testmigrering – mocker, øyeblikksbilder, påstander](./references/test-migration.md)
- [Feilsøking – feil, risikotabell, fallgruver](./references/troubleshooting.md)
- [detect_legacy.py – automatisk skanner](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Azure OpenAI-startsett](https://aka.ms/openai/start)
- [Dokumentasjon for Azure OpenAI Responses API](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Livssyklus for Azure OpenAI API-versjoner](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [Referanse for OpenAI Responses API](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->