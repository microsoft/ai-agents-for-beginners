---
name: azure-openai-to-responses
license: MIT
---
# Python-apps migreren van Azure OpenAI Chat Completions naar de Responses API

> **GEZAGHEBBENDE RICHTLIJNEN — VOLG ZE NAUWKEURIG OP**
>
> Deze skill migreert Python-codebases die Azure OpenAI Chat Completions gebruiken
> naar de uniforme Responses API. Volg deze instructies nauwkeurig op.
> Verzin geen parameterkoppelingen of API-vormen.

---

## Triggers

Activeer deze skill wanneer de gebruiker het volgende wil:
- Een Python-app migreren van Azure OpenAI Chat Completions naar de Responses API
- Het gebruik van de Python OpenAI SDK bijwerken naar de nieuwste API-vorm voor Azure OpenAI
- Python-code voorbereiden voor GPT-5 of nieuwere modellen waarvoor Responses op Azure vereist is
- Overschakelen van `AzureOpenAI`/`AsyncAzureOpenAI` naar de standaard `OpenAI`/`AsyncOpenAI` client met het v1-eindpunt
- Waarschuwingen over verouderde functies oplossen met betrekking tot `AzureOpenAI` constructors of `api_version`

---

## ⚠️ Modelcompatibiliteit — CONTROLEER DIT EERST

> **Controleer vóór de migratie of je Azure OpenAI-implementatie de Responses API ondersteunt.**

### 1. Test je implementatie snel (snelste)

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

> **Let op**: `max_output_tokens` heeft een **minimum van 16** in Azure OpenAI. Waarden lager dan 16 geven een 400-fout. Gebruik 50+ voor snelle tests.

Als dit een 404 oplevert, ondersteunt het model van de implementatie Responses nog niet — raadpleeg de referentie hieronder of implementeer opnieuw met een ondersteund model.

### 2. Controleer welke modellen beschikbaar zijn in je regio (aanbevolen)

Voer de ingebouwde tool voor modelcompatibiliteit uit om te zien welke modellen met ondersteuning voor de Responses API beschikbaar zijn in jouw specifieke regio:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

Hiermee wordt Azure ARM live geraadpleegd en een compatibiliteitsmatrix weergegeven — welke modellen Responses, gestructureerde uitvoer, tools enzovoort ondersteunen. Gebruik `--filter gpt-5.1,gpt-5.2` om de resultaten te verfijnen of `--json` voor scripting.

### 3. Volledig overzicht van modelondersteuning

- **Live query**: `python migrate.py models` (zie hierboven — regiospecifiek en altijd actueel)
- **Beschikbaarheid bekijken**: [Overzichtstabel van modellen en beschikbaarheid per regio](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **Snelstart en richtlijnen**: **https://aka.ms/openai/start**

### ⚠️ Beperkingen van oudere modellen

> **WAARSCHUWING**: Oudere modellen (modellen van vóór `gpt-4.1`) ondersteunen mogelijk niet alle functies van de Responses API volledig.
>
> Bekende beperkingen van oudere modellen:
> - **`reasoning` parameter**: Wordt niet ondersteund door veel niet-redenerende modellen. Migreer `reasoning` alleen als deze al in de oorspronkelijke code aanwezig was.
> - **`seed` parameter**: Wordt helemaal niet ondersteund in de Responses API — verwijder deze uit alle aanvragen.
> - **Gestructureerde uitvoer via `text.format`**: Oudere modellen dwingen `strict: true` JSON-schema's mogelijk niet betrouwbaar af.
> - **Toolorkestratie**: GPT-5+ orkestreert toolaanroepen als onderdeel van de interne redeneerprocessen. Oudere modellen werken ook met Responses, maar missen deze diepgaande integratie.
> - **Beperkingen voor temperatuur**: Bij migratie naar `gpt-5`moet temperature worden weggelaten of ingesteld op `1`. Voor oudere modellen geldt deze beperking niet.

### O-series-redeneermodellen (o1, o3-mini, o3, o4-mini)

O-series-modellen hebben unieke parameterbeperkingen. Houd bij het migreren van apps die op O-series-modellen zijn gericht rekening met het volgende:

- **`temperature`**: Moet `1` (zijn of worden weggelaten). O-series-modellen accepteren geen andere waarden.
- **`max_completion_tokens` → `max_output_tokens`**: Apps die de Azure-specifieke `max_completion_tokens` gebruiken, moeten overschakelen naar `max_output_tokens`. Stel hoge waarden in (4096+) omdat redeneertokens meetellen voor de limiet.
- **`reasoning_effort`**: Als de app `reasoning_effort` (low/medium/high)gebruikt, laat dit dan staan — de Responses API ondersteunt deze parameter voor O-series-modellen.
- **Streamgedrag**: O-series-modellen bufferen de uitvoer mogelijk totdat het redeneren is voltooid, voordat ze tekst-delta-events uitsturen. Streaming werkt nog steeds, maar de eerste `response.output_text.delta` kan later binnenkomen dan bij GPT-modellen.
- **`top_p`**: Wordt niet ondersteund op O-series — verwijder dit indien aanwezig.
- **Toolgebruik**: O-series-modellen ondersteunen tools via de Responses API net als GPT-modellen, maar de kwaliteit van de orkestratie van toolaanroepen verschilt per model.

**Actie — proactief advies over modellen**: Controleer tijdens de scanfase op welk model de app is gericht (implementatienamen, omgevingsvariabelen, configuratie). Als het model dateert van vóór `gpt-4.1` (niet gpt-4.1+), vertel de gebruiker dan proactief:
- De migratie werkt met het huidige model voor basistekst, chat, streaming en tools.
- Nieuwere modellen (`gpt-5.1`, `gpt-5.2`) bieden betere toolorkestratie, afdwinging van gestructureerde uitvoer, redeneermogelijkheden en beschikbaarheid in meerdere regio's.
- Ze kunnen overwegen hun implementatie te upgraden wanneer ze daar klaar voor zijn — dit houdt de migratie niet tegen.

Blokkeer of weiger de migratie niet op basis van de modelversie. Het advies is uitsluitend informatief.

### GitHub Models ondersteunt de Responses API NIET

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) ondersteunt de Responses API niet.**

Als de codebase een codepad voor GitHub Models bevat (zoek dan naar `base_url` dat verwijst naar `models.github.ai` of `models.inference.ai.azure.com`), **verwijder dit volledig** tijdens de migratie. Voor de Responses API is Azure OpenAI, OpenAI of een compatibel lokaal eindpunt vereist (bijvoorbeeld Ollama met ondersteuning voor Responses).

Actie tijdens de scan:
- Markeer codepaden voor GitHub Models die moeten worden verwijderd.

---

## Frameworkmigratie

Veel apps gebruiken frameworks op een hoger niveau boven op OpenAI. Bij migratie hiervan veranderen de API's van het framework zelf — niet alleen de onderliggende OpenAI-aanroepen.

### Microsoft Agent Framework (MAF)

**Controleer eerst je MAF-versie** — de migratie is afhankelijk van het feit of je MAF 1.0.0+ of een bèta van vóór 1.0.0/rc.

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **gebruikt de Responses API al** — migratie is niet nodig. Als de codebase de verouderde `OpenAIChatCompletionClient` (gebruikt, die `chat.completions.create`)gebruikt, vervang deze dan door `OpenAIChatClient`.

| Voor | Na |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

Je versie controleren: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF van vóór 1.0.0 (bèta/rc-releases)

In MAF van vóór 1.0.0 gebruikte `OpenAIChatClient` Chat Completions. Upgrade naar `agent-framework-openai>=1.0.0` waarbij `OpenAIChatClient` standaard de Responses API gebruikt.

Verder zijn er geen wijzigingen nodig — de `Agent` en de tool-API's blijven hetzelfde.

### LangChain (`langchain-openai`)

Voeg `use_responses_api=True` toe aan `ChatOpenAI()`. Werk ook de toegang tot reacties bij van `.content` naar `.text`.

| Voor | Na |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

Zie voor volledige codevoorbeelden van vóór en/na [cheat-sheet.md](./references/cheat-sheet.md).

---

## Richtlijnen voor frontendmigratie

> **De Responses API is een aangelegenheid voor de server.** Migreer je Python-backend; het HTTP-contract van de frontend moet ongewijzigd blijven, tenzij je backend slechts een dunne doorgeeflaag is — overweeg in dat geval de Responses-aanvraagvorm over te nemen om een vertaallaag te elimineren. Als de frontend OpenAI rechtstreeks aanroept met een clientsleutel, verplaats die aanroepen dan eerst naar een backend.

### `@microsoft/ai-chat-protocol` veroudering

Het `@microsoft/ai-chat-protocol` npm-pakket is verouderd en moet worden vervangen door [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream). Als je dit in een frontend tegenkomt:

1. Vervang de CDN-script-tag:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. Verwijder de `AIChatProtocolClient` instantiëring (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. Vervang `client.getStreamedCompletion(messages)` door een rechtstreekse `fetch()` aanroep van het backend-streaming-eindpunt.
4. Vervang `for await (const response of result)` door `for await (const chunk of readNDJSONStream(response.body))`.
5. Werk de toegang tot eigenschappen bij van `response.delta.content` / `response.error` naar `chunk.delta.content` / `chunk.error`.

---

## Doelen

- Breng alle Python-aanroeppunten in kaart die Chat Completions of verouderde Completions gebruiken met Azure OpenAI.
- Stel een migratieplan en volgorde voor de Python-codebase voor.
- Voer veilige, minimale wijzigingen door om over te schakelen op de Responses API.
- Werk aanroepers bij zodat ze het uitvoerschema van Responses verwerken; gebruik geen wrappers voor achterwaartse compatibiliteit.
- Voer tests uit/en linters; verhelp eenvoudige problemen die door de migratie zijn ontstaan.
- Bereid kleine, goed te beoordelen wijzigingssets voor en geef een eindsamenvatting met diffs (voer geen commit uit).

---

## Randvoorwaarden

- Wijzig alleen bestanden binnen de Git-werkruimte. Schrijf nooit buiten deze werkruimte.
- Behoud geen shims voor achterwaartse compatibiliteit; migreer de code naar de nieuwe API-vorm.
- Laat geen achtergelaten/overgangsopmerkingen of back-upbestanden staan.
- Behoud de streamingsemantiek als die eerder werd gebruikt; gebruik anders niet-streaming.
- Vraag om goedkeuring voordat je opdrachten uitvoert of netwerkoproepen doet als de goedkeuringsmodus actief is.
- Voer geen `git add`/`git commit`/`git push`uit; breng alleen wijzigingen aan in de werkboom.

---

## Stap 0: Azure OpenAI-client migreren (Vereiste)

Als de codebase `AzureOpenAI` of `AsyncAzureOpenAI` constructors gebruikt, migreer dan eerst naar de standaard `OpenAI` / `AsyncOpenAI` constructors. De Azure-specifieke constructors zijn verouderd in `openai>=1.108.1`.

### Waarom het v1-API-pad?

Het nieuwe `/openai/v1` eindpunt gebruikt de standaard `OpenAI()` client in plaats van `AzureOpenAI()`, vereist geen `api_version` parameter en werkt identiek met OpenAI en Azure OpenAI. Dezelfde clientcode is toekomstbestendig — versiebeheer is niet nodig.

### Belangrijkste wijzigingen

| Voor | Na |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | Volledig verwijderen |

### Opruimchecklist

- Verwijder het `api_version` argument uit de clientconstructie.
- Verwijder `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` omgevingsvariabelen uit `.env`, app-instellingen en Bicep/infrastructuurbestanden.
- Hernoem `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` in `.env`, app-instellingen, Bicep/infrastructuur en testfixtures (de standaardconventie van Azure Identity SDK).
- Zorg ervoor dat `openai>=1.108.1` in `requirements.txt` of `pyproject.toml`.

### Migratie van omgevingsvariabelen

| Oude omgevingsvariabele | Actie | Opmerkingen |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **Verwijderen** | Geen `api_version` nodig met het v1-eindpunt |
| `AZURE_OPENAI_API_VERSION` | **Verwijderen** | Hetzelfde als hierboven |
| `AZURE_OPENAI_CLIENT_ID` | **Hernoemen** → `AZURE_CLIENT_ID` | Standaardconventie van Azure Identity SDK voor `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **Behouden** | Nog steeds nodig voor `base_url` constructie |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **Behouden** | Gebruikt als `model` parameter in `responses.create` |
| `AZURE_OPENAI_API_KEY` | **Behouden** | Gebruikt als `api_key` voor verificatie met een sleutel |

Zie voor codevoorbeelden voor clientconfiguratie (sync, async, EntraID, API-sleutel, meerdere tenants), [cheat-sheet.md](./references/cheat-sheet.md).

---

## Stap 1: Verouderde aanroeppunten opsporen

Voer het script [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) uit om alle aanroeppunten te vinden die moeten worden gemigreerd:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

Je kunt deze zoekopdrachten ook handmatig uitvoeren — elke overeenkomst moet worden gemigreerd:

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

### Heuristieken (opsporen en herschrijven)

- **Chat Completions-client**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Azure-clientconstructors**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **Tools**: tooldefinities voor functieaanroepen omzetten van de geneste indeling (`{"type": "function", "function": {"name": ...}}`) naar de platte Responses-indeling (`{"type": "function", "name": ...}`); gebruik `tool_choice`; geef toolresultaten terug als `{"type": "function_call_output", "call_id": ..., "output": ...}` items (niet `{"role": "tool", ...}`).
- **Rondritten van toolaanroepen**: wanneer het model functieaanroepen retourneert, voeg je `response.output` items toe aan het gesprek (geen handmatige `{"role": "assistant", "tool_calls": [...]}` dict)toe en voeg je vervolgens `function_call_output` items toe voor elk resultaat.
- **Few-shot-toolvoorbeelden**: als het gesprek hardgecodeerde voorbeelden van toolaanroepen bevat, zet je die om naar `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` items. ID's moeten beginnen met `fc_`.
- **`pydantic_function_tool()`**: deze helper genereert nog steeds de oude geneste indeling en is **niet compatibel** met `responses.create()`. Vervang deze door handmatige tooldefinities of een wrapper die de indeling afvlakt.
- **Meerdere beurten**: bewaar de gespreksgeschiedenis in de app; geef eerdere beurten door via `input` items.
- **Opmaak**: vervang Chat op het hoogste niveau `response_format` door `text.format` in Responses. De canonieke vorm: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **Contentitems**: vervang Chat `content[].type: "text"` door Responses `content[].type: "input_text"` voor gebruikers- en/systeemberichten.
- **Afbeeldingscontentitems**: vervang Chat `content[].type: "image_url"` door Responses `content[].type: "input_image"`. Het `image_url` veld verandert van een genest object `{"url": "..."}` in een platte tekenreeks. Bekijk het spiekbriefje voor voorbeelden van voor/en na.
- **Redeneerinspanning**: **migreer dit alleen `reasoning` als het al in de oorspronkelijke code voorkomt**.
- **Afhandeling van fouten bij inhoudsfilters**: de structuur van de foutbody is gewijzigd. Chat Completions gebruikte `error.body["innererror"]["content_filter_result"]` (enkelvoud); de Responses API gebruikt `error.body["content_filters"][0]["content_filter_results"]` (meervoud, binnen een array). Code die toegang krijgt tot `innererror` geeft een fout `KeyError`. Pas de code aan zodat het nieuwe pad wordt gebruikt.
- **Ruwe HTTP-aanroepen**: als de app rechtstreeks de Azure OpenAI REST API aanroept (via `requests`, `httpx`, enz.) met behulp van `/openai/deployments/{name}/chat/completions?api-version=...`, pas dit dan aan naar `/openai/v1/responses`. De requestbody verandert: `messages` → `input`, voeg toe `max_output_tokens` en `store: false`, verwijder `api-version` queryparameter. De responsebody verandert: `choices[0].message.content` → `output[0].content[0].text` (let op: `output_text` is een handige SDK-eigenschap die niet voorkomt in onbewerkte REST-JSON).

---

## Stap 2: Migratie toepassen

### Migratienotities (Chat Completions → Responses)

- **Waarom migreren**: Responses is de uniforme API voor tekst, tools en streaming; Chat Completions is verouderd. Met GPT-5 is Responses vereist voor de beste prestaties.
- **HTTP**: Het Azure-eindpunt verandert van `/openai/deployments/{name}/chat/completions` naar `/openai/v1/responses`.
- **Velden**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` blijft behouden.
- **Opmaak**: `response_format` → `text.format` met een correct object.
- **Contentitems**: Vervang Chat `content[].type: "text"` door Responses `content[].type: "input_text"` voor systeem- en/gebruikersberichten.
- **Afbeeldingscontentitems**: Vervang Chat `content[].type: "image_url"` door Responses `content[].type: "input_image"`. Maak het `image_url` veld plat: van `{"image_url": {"url": "..."}}` naar `{"image_url": "..."}` (een gewone tekenreeks — een HTTPS-URL of een `data:image/...;base64,...` data-URI).

### Referentie voor parametertoewijzing

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (array met items) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (object) |
| `temperature` | `temperature` (ongewijzigd) |
| `stop` | `stop` (ongewijzigd) |
| `frequency_penalty` | `frequency_penalty` (ongewijzigd) |
| `presence_penalty` | `presence_penalty` (ongewijzigd) |
| `tools` / functieaanroepen | `tools` (ongewijzigd) |
| `seed` | **Verwijderen** (niet ondersteund) |
| `store` | `store` (ingesteld op `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (platte tekenreeks) |

Volledige codevoorbeelden van voor/en na vind je in [cheat-sheet.md](./references/cheat-sheet.md).

Zie voor de migratie van de testinfrastructuur (mocks, momentopnamen en assertions), [test-migration.md](./references/test-migration.md).

Zie voor het oplossen van fouten en andere aandachtspunten [troubleshooting.md](./references/troubleshooting.md).

---

## Gegevensbewaring en status

- Stel `store: false` in voor alle Responses-aanvragen.
- Vertrouw niet op eerdere bericht-ID's of context die op de server is opgeslagen; beheer de status aan de clientzijde en beperk metadata.

---

## Acceptatiecriteria

### Poortwachters op codeniveau (alles moet slagen)

- [ ] Geen overeenkomsten voor `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` in gemigreerde bestanden.
- [ ] Geen overeenkomsten voor `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — alle constructors gebruiken `OpenAI`/`AsyncOpenAI` met het v1-eindpunt.
- [ ] Geen overeenkomsten voor `rg "models\.github\.ai|models\.inference\.ai\.azure"` — codepaden voor GitHub Models verwijderd.
- [ ] Geen overeenkomsten voor `rg "OpenAIChatCompletionClient"` — MAF 1.0.0+-code gebruikt `OpenAIChatClient` (die de Responses API gebruikt). Upgrade bij versies ouder dan 1.0.0 naar `agent-framework-openai>=1.0.0`.
- [ ] Alle `ChatOpenAI(...)` aanroepen bevatten `use_responses_api=True`.
- [ ] Geen overeenkomsten voor `rg "choices\[0\]"` — alle responsen worden uitgelezen via `resp.output_text` of het uitvoerschema van Responses.
- [ ] Geen `response_format` op het hoogste niveau; alle gestructureerde uitvoer gebruikt `text={"format": {...}}`.
- [ ] `openai>=1.108.1` en `azure-identity` in `requirements.txt` of `pyproject.toml`; afhankelijkheden opnieuw geïnstalleerd.
- [ ] `store=False` ingesteld bij elke `responses.create` aanroep.
- [ ] Geen `api_version` bij het aanmaken van de client; `AZURE_OPENAI_API_VERSION` verwijderd uit omgevingsbestanden en infrastructuur.

### Poortwachters voor de testinfrastructuur (alles moet slagen)

- [ ] Geen overeenkomsten voor `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] Geen overeenkomsten voor `rg "_azure_ad_token_provider" tests/` — assertions bijgewerkt zodat ze controleren op `isinstance(client, AsyncOpenAI)` of `base_url`.
- [ ] Geen overeenkomsten voor `rg "prompt_filter_results|content_filter_results" tests/` — Azure-specifieke filtermocks verwijderd.
- [ ] Mockfixtures gebruiken `kwargs.get("input")` niet `kwargs.get("messages")`.
- [ ] Momentopnamen / goldenbestanden bijgewerkt naar de Responses-streamingindeling (geen `choices[0]`, `function_call`, `logprobs`, enz.).
- [ ] `pytest` slaagt zonder fouten nadat alle tests zijn bijgewerkt.

### Gedragscriteria (handmatig of via een testharnas verifiëren)

- [ ] **Basisscenario voor voltooiing**: niet-streamende `responses.create` retourneert een niet-lege `output_text`.
- [ ] **Streamingpariteit**: als de oorspronkelijke code streaming gebruikte, streamt de gemigreerde code en levert deze `response.output_text.delta` gebeurtenissen met niet-lege delta's.
- [ ] **Gestructureerde uitvoer**: bij gebruik van `text.format` met `json_schema`, `json.loads(resp.output_text)` slaagt en voldoet aan het schema.
- [ ] **Toolaanroeplus**: als tools worden gebruikt, roept het model tools aan, voert de app ze uit en retourneert het vervolgverzoek een definitief `output_text` (geen oneindige lus).
- [ ] **Asynchrone pariteit**: als `AsyncAzureOpenAI` werd gebruikt, `AsyncOpenAI` werkt het equivalent met `await`.
- [ ] **Foutpercentage**: geen nieuwe 400- of/401/404-fouten vergeleken met de uitgangssituatie vóór de migratie.

### Op te leveren resultaten

- De samenvatting bevat de gewijzigde bestanden, aantallen aanroepen van vóór/en na, en vervolgstappen.
- Wijzigingen zijn alleen aanpassingen in de werkboom (geen commits).

---

## SDK-versievereisten

| Pakket | Minimale versie |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | Nieuwste (voor EntraID-verificatie) |

---

## Naslagmateriaal

- [Spiekbriefje — alle codefragmenten](./references/cheat-sheet.md)
- [Testmigratie — mocks, momentopnamen en assertions](./references/test-migration.md)
- [Probleemoplossing — fouten, risicotabel en aandachtspunten](./references/troubleshooting.md)
- [detect_legacy.py — geautomatiseerde scanner](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Azure OpenAI Starter Kit](https://aka.ms/openai/start)
- [Documentatie van de Azure OpenAI Responses API](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Levenscyclus van Azure OpenAI API-versies](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [Referentie voor de OpenAI Responses API](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->