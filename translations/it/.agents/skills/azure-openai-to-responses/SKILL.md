---
name: azure-openai-to-responses
license: MIT
---
# Migrare app Python da Azure OpenAI Chat Completions a Responses API

> **GUIDA AUTOREVOLE — SEGUIRE ALLA LETTERA**
>
> Questa skill migra codebase Python che usano Azure OpenAI Chat Completions
> alla Responses API unificata. Segui queste istruzioni alla lettera.
> Non improvvisare le mappature dei parametri né inventare forme API.

---

## Attivazione

Attiva questa skill quando l'utente vuole:
- Migrare un'app Python da Azure OpenAI Chat Completions a Responses API
- Aggiornare l'uso dell'SDK OpenAI in Python alla forma API più recente per Azure OpenAI
- Preparare codice Python per modelli GPT-5 o successivi che su Azure richiedono Responses
- Passare da `AzureOpenAI`/`AsyncAzureOpenAI` al client standard `OpenAI`/`AsyncOpenAI` con l'endpoint v1
- Correggere gli avvisi di deprecazione relativi ai costruttori `AzureOpenAI` o `api_version`

---

## ⚠️ Compatibilità dei modelli — VERIFICA PRIMA

> **Prima della migrazione, verifica che la distribuzione Azure OpenAI supporti la Responses API.**

### 1. Esegui uno smoke test della distribuzione (più rapido)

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

> **Nota**: `max_output_tokens` ha un minimo di **16** su Azure OpenAI. Valori inferiori a 16 restituiscono un errore 400. Per gli smoke test usa 50 o più.

Se restituisce 404, il modello della distribuzione non supporta ancora Responses: consulta il riferimento qui sotto oppure ridistribuisci usando un modello supportato.

### 2. Verifica i modelli disponibili nella tua area geografica (consigliato)

Esegui lo strumento integrato di compatibilità dei modelli per vedere quali sono disponibili con il supporto di Responses API nella tua area geografica specifica:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

Esegue una query live su Azure ARM e mostra una matrice di compatibilità: quali modelli supportano Responses, output strutturato, strumenti ecc. Usa `--filter gpt-5.1,gpt-5.2` per restringere i risultati oppure `--json` per gli script.

### 3. Riferimento completo sul supporto dei modelli

- **Query live**: `python migrate.py models` (vedi sopra: specifica per area geografica, sempre aggiornata)
- **Esplora la disponibilità**: [Tabella riepilogativa dei modelli e disponibilità per area geografica](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **Guida introduttiva e indicazioni**: **https://aka.ms/openai/start**

### ⚠️ Limitazioni dei modelli meno recenti

> **AVVISO**: I modelli meno recenti (quelli precedenti a `gpt-4.1`) potrebbero non supportare pienamente tutte le funzionalità della Responses API.
>
> Limitazioni note dei modelli meno recenti:
> - **`reasoning` parametro**: Non supportato in molti modelli non orientati al ragionamento. Migra `reasoning` solo se era già presente nel codice originale.
> - **`seed` parametro**: Non supportato affatto nella Responses API: rimuovilo da tutte le richieste.
> - **Output strutturato tramite `text.format`**: I modelli meno recenti potrebbero non applicare in modo affidabile gli schemi `strict: true` JSON.
> - **Orchestrazione degli strumenti**: GPT-5+ orchestra le chiamate agli strumenti come parte del ragionamento interno. I modelli meno recenti che usano Responses funzionano comunque, ma non offrono questa integrazione approfondita.
> - **Vincoli sulla temperatura**: Durante la migrazione a `gpt-5`, la temperatura deve essere omessa o impostata su `1`. I modelli meno recenti non hanno questo vincolo.

### Modelli di ragionamento serie O (o1, o3-mini, o3, o4-mini)

I modelli della serie O hanno vincoli specifici sui parametri. Quando migri app che usano modelli della serie O:

- **`temperature`**: Deve essere `1` (oppure omesso). I modelli della serie O non accettano altri valori.
- **`max_completion_tokens` → `max_output_tokens`**: Le app che usano il parametro specifico di Azure `max_completion_tokens` devono passare a `max_output_tokens`. Imposta valori alti (4096+) perché i token di ragionamento concorrono al limite.
- **`reasoning_effort`**: Se l'app usa `reasoning_effort` (basso/medio/alto), mantienilo: la Responses API supporta questo parametro per i modelli della serie O.
- **Comportamento dello streaming**: I modelli della serie O potrebbero trattenere l'output finché non termina il ragionamento, prima di emettere gli eventi delta di testo. Lo streaming funziona comunque, ma il primo `response.output_text.delta` potrebbe arrivare con un ritardo maggiore rispetto ai modelli GPT.
- **`top_p`**: Non supportato sui modelli della serie O: rimuovilo se presente.
- **Uso degli strumenti**: I modelli della serie O supportano gli strumenti tramite Responses API come i modelli GPT, ma la qualità dell'orchestrazione delle chiamate agli strumenti varia da modello a modello.

**Azione — avviso proattivo sul modello**: Durante la fase di scansione, controlla quale modello usa l'app (nomi delle distribuzioni, variabili d'ambiente, configurazione). Se il modello è precedente a `gpt-4.1` (non gpt-4.1+), informa proattivamente l'utente:
- La migrazione funzionerà per testo di base, chat, streaming e strumenti con il modello attuale.
- I modelli più recenti (`gpt-5.1`, `gpt-5.2`) offrono una migliore orchestrazione degli strumenti, applicazione degli output strutturati, capacità di ragionamento e disponibilità in più aree geografiche.
- Quando sarà il momento, dovrebbe valutare l'aggiornamento della distribuzione: non è un requisito per la migrazione.

Non bloccare né rifiutare la migrazione in base alla versione del modello. L'avviso è solo informativo.

### GitHub Models NON supporta la Responses API

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) non supporta la Responses API.**

Se nella codebase è presente un percorso di codice per GitHub Models (cerca `base_url` che punta a `models.github.ai` o `models.inference.ai.azure.com`), **rimuovilo completamente** durante la migrazione. La Responses API richiede Azure OpenAI, OpenAI o un endpoint locale compatibile (ad es. Ollama con supporto per Responses).

Azione durante la scansione:
- Segnala gli eventuali percorsi di codice per GitHub Models da rimuovere.

---

## Migrazione dei framework

Molte app usano framework di livello superiore basati su OpenAI. Quando li migri, cambiano le API proprie del framework, non solo le chiamate OpenAI sottostanti.

### Microsoft Agent Framework (MAF)

**Controlla prima la versione di MAF** : la migrazione dipende dal fatto che tu usi MAF 1.0.0+ o una versione beta precedente alla 1.0.0/rc.

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **usa già la Responses API** : non è necessaria alcuna migrazione. Se la codebase usa il componente legacy `OpenAIChatCompletionClient` (che usa `chat.completions.create`), sostituiscilo con `OpenAIChatClient`.

| Prima | Dopo |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

Per controllare la versione: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF precedente alla 1.0.0 (versioni beta/release rc)

Nelle versioni MAF precedenti alla 1.0.0, `OpenAIChatClient` usava Chat Completions. Aggiorna a `agent-framework-openai>=1.0.0` dove `OpenAIChatClient` usa Responses API per impostazione predefinita.

Non sono necessarie altre modifiche: le API `Agent` e degli strumenti rimangono invariate.

### LangChain (`langchain-openai`)

Aggiungi `use_responses_api=True` a `ChatOpenAI()`. Aggiorna anche l'accesso alla risposta da `.content` a `.text`.

| Prima | Dopo |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

Per esempi di codice completi, prima e/dopo, consulta [cheat-sheet.md](./references/cheat-sheet.md).

---

## Indicazioni per la migrazione del frontend

> **La Responses API riguarda il server.** Migra il backend Python; il contratto HTTP del frontend dovrebbe rimanere invariato, a meno che il backend non sia un semplice pass-through: in tal caso, valuta l'adozione della forma della richiesta Responses per eliminare un livello di traduzione. Se il frontend chiama direttamente OpenAI usando una chiave lato client, sposta prima quelle chiamate nel backend.

### `@microsoft/ai-chat-protocol` deprecato

Il pacchetto `@microsoft/ai-chat-protocol` npm è deprecato e dovrebbe essere sostituito con [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream). Se lo trovi in un frontend:

1. Sostituisci il tag script CDN:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. Rimuovi l'istanza di `AIChatProtocolClient` creazione (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. Sostituisci `client.getStreamedCompletion(messages)` con una chiamata diretta `fetch()` all'endpoint di streaming del backend.
4. Sostituisci `for await (const response of result)` con `for await (const chunk of readNDJSONStream(response.body))`.
5. Aggiorna l'accesso alle proprietà da `response.delta.content` / `response.error` a `chunk.delta.content` / `chunk.error`.

---

## Obiettivi

- Individuare tutti i punti di chiamata Python che usano Chat Completions o Completions legacy con Azure OpenAI.
- Proporre un piano di migrazione e la relativa sequenza per la codebase Python.
- Applicare modifiche sicure e minime per passare alla Responses API.
- Aggiornare i chiamanti affinché utilizzino lo schema di output di Responses; niente wrapper di retrocompatibilità.
- Eseguire test/e lint; correggere le regressioni banali introdotte dalla migrazione.
- Preparare modifiche piccole e facili da revisionare e fornire un riepilogo finale con le differenze (non eseguire commit).

---

## Vincoli

- Modifica solo i file all'interno dell'area di lavoro Git. Non scrivere mai al di fuori di essa.
- Non mantenere shim di retrocompatibilità; migra il codice alla nuova forma API.
- Non lasciare commenti di transizione/residui né file di backup.
- Mantieni la semantica dello streaming se era già in uso; altrimenti usa modalità non streaming.
- Se è attiva la modalità di approvazione, chiedi l'autorizzazione prima di eseguire comandi o chiamate di rete.
- Non eseguire `git add`/`git commit`/`git push`; applica solo modifiche nell'albero di lavoro.

---

## Passaggio 0: migrazione del client Azure OpenAI (Prerequisito)

Se la codebase usa i costruttori `AzureOpenAI` o `AsyncAzureOpenAI` , migra prima ai costruttori standard del client `OpenAI` / `AsyncOpenAI` . I costruttori specifici di Azure sono deprecati in `openai>=1.108.1`.

### Perché il percorso API v1?

Il nuovo endpoint `/openai/v1` usa il client standard `OpenAI()` anziché `AzureOpenAI()`, non richiede il parametro `api_version` e funziona allo stesso modo con OpenAI e Azure OpenAI. Lo stesso codice client è pronto per il futuro: non serve gestire le versioni.

### Modifiche principali

| Prima | Dopo |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | Rimuovi del tutto |

### Lista di controllo per la pulizia

- Rimuovi `api_version` l'argomento dalla creazione del client.
- Rimuovi le variabili d'ambiente `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` da `.env`, dalle impostazioni dell'app e dai file Bicep/dell'infrastruttura.
- Rinomina `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` in `.env`, nelle impostazioni dell'app, nell'infrastruttura Bicep/e nei fixture dei test (secondo la convenzione standard di Azure Identity SDK).
- Assicurati che `openai>=1.108.1` in `requirements.txt` o `pyproject.toml`.

### Migrazione delle variabili d'ambiente

| Variabile d'ambiente precedente | Azione | Note |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **Rimuovi** | Non `api_version` necessario con l'endpoint v1 |
| `AZURE_OPENAI_API_VERSION` | **Rimuovi** | Come sopra |
| `AZURE_OPENAI_CLIENT_ID` | **Rinomina** → `AZURE_CLIENT_ID` | Convenzione standard di Azure Identity SDK per `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **Mantieni** | Ancora necessario per la creazione di `base_url` costruzione |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **Mantieni** | Usato come parametro `model` in `responses.create` |
| `AZURE_OPENAI_API_KEY` | **Mantieni** | Usato come `api_key` per l'autenticazione basata su chiave |

Per esempi di codice per la configurazione del client (sincrono, asincrono, EntraID, chiave API, multi-tenant), consulta [cheat-sheet.md](./references/cheat-sheet.md).

---

## Passaggio 1: individuare i punti di chiamata legacy

Esegui lo script [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) per trovare tutti i punti di chiamata da migrare:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

In alternativa, esegui manualmente queste ricerche: ogni corrispondenza è un elemento da migrare:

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

### Euristiche (individua e riscrivi)

- **client Chat Completions**: `client.chat.completions.create` → `client.responses.create(...)`.
- **costruttori del client Azure**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **Strumenti**: converti le definizioni degli strumenti con chiamata a funzione dal formato annidato (`{"type": "function", "function": {"name": ...}}`) al formato Responses piatto (`{"type": "function", "name": ...}`); usa `tool_choice`; restituisci i risultati degli strumenti come elementi `{"type": "function_call_output", "call_id": ..., "output": ...}` items (non `{"role": "tool", ...}`).
- **Chiamate agli strumenti round-trip**: quando il modello restituisce chiamate di funzione, aggiungi `response.output` elementi alla conversazione (non un `{"role": "assistant", "tool_calls": [...]}` dict), quindi aggiungi `function_call_output` elementi per ogni risultato.
- **Esempi few-shot degli strumenti**: se la conversazione include esempi hardcoded di chiamate agli strumenti, convertili in `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` elementi. Gli ID devono iniziare con `fc_`.
- **`pydantic_function_tool()`**: questo helper genera ancora il vecchio formato annidato e non è **compatibile** con `responses.create()`. Sostituiscilo con definizioni manuali degli strumenti o con un wrapper che appiattisca il formato.
- **Più turni**: mantieni la cronologia della conversazione nell'app; passa i turni precedenti tramite `input` elementi.
- **Formattazione**: sostituisci il `response_format` di primo livello di Chat con `text.format` in Responses. Forma canonica: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **Elementi di contenuto**: sostituisci Chat `content[].type: "text"` con Responses `content[].type: "input_text"` per i turni utente e/di sistema.
- **Elementi di contenuto immagine**: sostituisci Chat `content[].type: "image_url"` con Responses `content[].type: "input_image"`. Il campo `image_url` cambia da un oggetto annidato `{"url": "..."}` a una stringa semplice. Consulta la guida rapida per gli esempi prima/e dopo.
- **Livello di reasoning**: **migra solo `reasoning` se è già presente nel codice originale**.
- **Gestione degli errori di filtro dei contenuti**: la struttura del corpo dell'errore è cambiata. Chat Completions usava `error.body["innererror"]["content_filter_result"]` (il singolare); l'API Responses usa `error.body["content_filters"][0]["content_filter_results"]` (il plurale, all'interno di un array). Il codice che accede a `innererror` genererà `KeyError`. Riscrivilo per usare il nuovo percorso.
- **Chiamate HTTP grezze**: se l'app chiama direttamente l'API REST di Azure OpenAI (tramite `requests`, `httpx`, ecc.) usando `/openai/deployments/{name}/chat/completions?api-version=...`, riscrivi in modo da usare `/openai/v1/responses`. Il corpo della richiesta cambia: `messages` → `input`, aggiungi `max_output_tokens` e `store: false`, rimuovi `api-version` il parametro di query. Il corpo della risposta cambia: `choices[0].message.content` → `output[0].content[0].text` (nota: `output_text` è una proprietà di praticità dell'SDK, non presente nel JSON REST grezzo).

---

## Passaggio 2: applica la migrazione

### Note sulla migrazione (Chat Completions → Responses)

- **Perché migrare**: Responses è l'API unificata per testo, strumenti e streaming; Chat Completions è legacy. Con GPT-5, Responses è obbligatoria per ottenere le migliori prestazioni.
- **HTTP**: L'endpoint Azure passa da `/openai/deployments/{name}/chat/completions` a `/openai/v1/responses`.
- **Campi**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` rimane invariato.
- **Formattazione**: `response_format` → `text.format` con un oggetto appropriato.
- **Elementi di contenuto**: Sostituisci Chat `content[].type: "text"` con Responses `content[].type: "input_text"` per i turni di sistema e/dell'utente.
- **Elementi di contenuto immagine**: Sostituisci Chat `content[].type: "image_url"` con Responses `content[].type: "input_image"`. Appiattisci il campo `image_url` da `{"image_url": {"url": "..."}}` a `{"image_url": "..."}` (una stringa semplice: un URL HTTPS oppure un `data:image/...;base64,...` URI di dati).

### Riferimento alla mappatura dei parametri

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (array di elementi) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (oggetto) |
| `temperature` | `temperature` (invariato) |
| `stop` | `stop` (invariato) |
| `frequency_penalty` | `frequency_penalty` (invariato) |
| `presence_penalty` | `presence_penalty` (invariato) |
| `tools` / chiamata di funzioni | `tools` (invariato) |
| `seed` | **Rimuovi** (non supportato) |
| `store` | `store` (impostato su `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (stringa semplice) |

Per esempi completi di codice prima/e dopo, consulta [cheat-sheet.md](./references/cheat-sheet.md).

Per la migrazione dell'infrastruttura di test (mock, snapshot e asserzioni), consulta [test-migration.md](./references/test-migration.md).

Per la risoluzione dei problemi, gli errori e le insidie, consulta [troubleshooting.md](./references/troubleshooting.md).

---

## Conservazione dei dati e stato

- Imposta `store: false` in tutte le richieste Responses.
- Non fare affidamento sugli ID dei messaggi precedenti o sul contesto memorizzato sul server; gestisci lo stato sul client e riduci al minimo i metadati.

---

## Criteri di accettazione

### Verifiche a livello di codice (devono essere tutte superate)

- [ ] Nessuna occorrenza di `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` nei file migrati.
- [ ] Nessuna occorrenza di `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — tutti i costruttori usano `OpenAI`/`AsyncOpenAI` con l'endpoint v1.
- [ ] Nessuna occorrenza di `rg "models\.github\.ai|models\.inference\.ai\.azure"` — i percorsi del codice GitHub Models sono stati rimossi.
- [ ] Nessuna occorrenza di `rg "OpenAIChatCompletionClient"` — il codice MAF 1.0.0+ usa `OpenAIChatClient` (che usa l'API Responses). Nelle versioni precedenti alla 1.0.0, aggiorna a `agent-framework-openai>=1.0.0`.
- [ ] Tutte le chiamate `ChatOpenAI(...)` includono `use_responses_api=True`.
- [ ] Nessuna occorrenza di `rg "choices\[0\]"` — l'accesso alle risposte usa `resp.output_text` oppure lo schema di output di Responses.
- [ ] Nessun `response_format` a livello superiore; tutti gli output strutturati usano `text={"format": {...}}`.
- [ ] `openai>=1.108.1` e `azure-identity` in `requirements.txt` oppure `pyproject.toml`; le dipendenze sono state reinstallate.
- [ ] `store=False` impostato a ogni `responses.create` chiamata.
- [ ] Nessun `api_version` nella creazione del client; `AZURE_OPENAI_API_VERSION` rimosso dai file env e dall'infrastruttura.

### Verifiche dell'infrastruttura di test (devono essere tutte superate)

- [ ] Nessuna occorrenza di `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] Nessuna occorrenza di `rg "_azure_ad_token_provider" tests/` — le asserzioni sono state aggiornate per verificare `isinstance(client, AsyncOpenAI)` oppure `base_url`.
- [ ] Nessuna occorrenza di `rg "prompt_filter_results|content_filter_results" tests/` — i mock dei filtri specifici di Azure sono stati rimossi.
- [ ] I fixture dei mock usano `kwargs.get("input")` non `kwargs.get("messages")`.
- [ ] Gli snapshot / I file golden sono stati aggiornati alla struttura di streaming di Responses (nessun `choices[0]`, `function_call`, `logprobs`, ecc.).
- [ ] `pytest` superato senza errori dopo tutti gli aggiornamenti dei test.

### Verifiche comportamentali (da verificare manualmente o tramite l'host di test)

- [ ] **Completamento di base**: non in streaming `responses.create` restituisce un `output_text`.
- [ ] **Parità dello streaming**: se il codice originale usava lo streaming, il codice migrato esegue lo streaming e produce `response.output_text.delta` eventi con delta non vuoti.
- [ ] **Output strutturato**: se si usa `text.format` con `json_schema`, `json.loads(resp.output_text)` l'operazione riesce e corrisponde allo schema.
- [ ] **Ciclo delle chiamate agli strumenti**: se si usano strumenti, il modello invia chiamate agli strumenti, l'app le esegue e la richiesta successiva restituisce un risultato finale `output_text` (nessun ciclo infinito).
- [ ] **Parità asincrona**: se è stato usato `AsyncAzureOpenAI` , un equivalente funziona con `AsyncOpenAI` un equivalente funziona con `await`.
- [ ] **Tasso di errori**: nessun nuovo errore 400 o/401/404 rispetto alla baseline precedente alla migrazione.

### Risultati finali

- Il riepilogo include i file modificati, il conteggio prima/e dopo dei punti in cui è usata l'API legacy e i passaggi successivi.
- Le modifiche sono solo modifiche nell'albero di lavoro (nessun commit).

---

## Requisiti di versione dell'SDK

| Pacchetto | Versione minima |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | Ultima (per l'autenticazione EntraID) |

---

## Riferimenti

- [Guida rapida — tutti gli snippet di codice](./references/cheat-sheet.md)
- [Migrazione dei test — mock, snapshot e asserzioni](./references/test-migration.md)
- [Risoluzione dei problemi — errori, tabella dei rischi e insidie](./references/troubleshooting.md)
- [detect_legacy.py — scanner automatizzato](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Azure OpenAI Starter Kit](https://aka.ms/openai/start)
- [Documentazione dell'API Azure OpenAI Responses](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Ciclo di vita delle versioni dell'API Azure OpenAI](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [Riferimento dell'API OpenAI Responses](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->