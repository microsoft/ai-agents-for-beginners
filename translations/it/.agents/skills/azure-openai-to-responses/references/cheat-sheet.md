# Guida rapida all'API Responses (Python + Azure OpenAI)

> Tutti gli snippet qui sotto presuppongono `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` e `client` siano già inizializzati (vedi configurazione del client).

## Richiesta di base
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## Configurazione del client — EntraID (consigliata)
```python
import os
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from openai import OpenAI

token_provider = get_bearer_token_provider(
    DefaultAzureCredential(),
    "https://cognitiveservices.azure.com/.default"
)

client = OpenAI(
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
    api_key=token_provider,
)
```

## Configurazione del client — chiave API
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## Configurazione del client asincrono — EntraID
```python
import os
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from openai import AsyncOpenAI

token_provider = get_bearer_token_provider(
    DefaultAzureCredential(),
    "https://cognitiveservices.azure.com/.default"
)

client = AsyncOpenAI(
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
    api_key=token_provider,
)
```

## Configurazione del client asincrono — EntraID con tenant esplicito (multi-tenant)

Quando la risorsa Azure OpenAI si trova in un **tenant diverso** da quello predefinito, passa `tenant_id` esplicitamente alla credenziale. È comune negli scenari di sviluppo/e test in cui il tenant principale dello sviluppatore è diverso dal tenant della risorsa.

```python
import os
from azure.identity.aio import (
    AzureDeveloperCliCredential,
    ChainedTokenCredential,
    ManagedIdentityCredential,
    get_bearer_token_provider,
)
from openai import AsyncOpenAI

# ManagedIdentityCredential for production (Azure Container Apps, App Service, etc.)
managed_identity_cred = ManagedIdentityCredential(
    client_id=os.getenv("AZURE_CLIENT_ID")  # user-assigned managed identity
)
# AzureDeveloperCliCredential for local dev — explicit tenant_id is critical
azd_cred = AzureDeveloperCliCredential(
    tenant_id=os.getenv("AZURE_TENANT_ID"),
    process_timeout=60,
)
# Chain: try managed identity first, fall back to azd CLI
azure_credential = ChainedTokenCredential(managed_identity_cred, azd_cred)

token_provider = get_bearer_token_provider(
    azure_credential, "https://cognitiveservices.azure.com/.default"
)

client = AsyncOpenAI(
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
    api_key=token_provider,
)
```

## Migrazione del client asincrono — prima/dopo

Prima (obsoleto):
```python
from openai import AsyncAzureOpenAI

client = AsyncAzureOpenAI(
    api_version=os.environ["AZURE_OPENAI_API_VERSION"],
    azure_endpoint=os.environ["AZURE_OPENAI_ENDPOINT"],
    azure_ad_token_provider=token_provider,
)

resp = await client.chat.completions.create(
    model="gpt-4.1",
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=500,
)
print(resp.choices[0].message.content)
```

Dopo:
```python
from openai import AsyncOpenAI

deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]

client = AsyncOpenAI(
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
    api_key=token_provider,
)

resp = await client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## Migrazione completa sincrona — prima/dopo

Prima (legacy — Azure OpenAI Chat Completions):
```python
from openai import AzureOpenAI
import os

client = AzureOpenAI(
    api_version=os.environ["AZURE_OPENAI_API_VERSION"],
    azure_endpoint=os.environ["AZURE_OPENAI_ENDPOINT"],
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
)

resp = client.chat.completions.create(
    model="gpt-4.1",
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=500,
)
print(resp.choices[0].message.content)
```

Dopo (Responses API — endpoint Azure OpenAI v1):
```python
from openai import OpenAI
import os

deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## Streaming (sincrono)
```python
stream = client.responses.create(
    model=deployment,
    input="Explain streaming in simple terms",
    max_output_tokens=1000,
    stream=True,
)
for event in stream:
    if event.type == "response.output_text.delta":
        print(event.delta, end="", flush=True)
    elif event.type == "response.completed":
        print()  # newline at end
```

## Streaming (asincrono)
```python
stream = await client.responses.create(
    model=deployment,
    input="Explain streaming in simple terms",
    max_output_tokens=1000,
    stream=True,
)
async for event in stream:
    if event.type == "response.output_text.delta":
        print(event.delta, end="", flush=True)
    elif event.type == "response.completed":
        print()
```

## Streaming dell'app web — struttura dal backend al frontend

Quando si migra un'app web che trasmette in streaming SSE/JSONL al frontend, il **formato di serializzazione del backend** cambia. Progetta il nuovo output del backend in modo da preservare le modalità di accesso esistenti del frontend, così non sarà necessario modificarlo.

**Prima** — il backend di Chat Completions serializzava tipicamente ogni chunk nel `choices[0]` dict:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
Il frontend legge: `response.delta.content` (percorso profondo nell'oggetto choice).

**Dopo** — il backend di Responses API emette una struttura minima che preserva lo stesso percorso di accesso del frontend:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
Il frontend continua a leggere `response.delta.content` — **non è necessario modificare il frontend**.

> **Concetto chiave**: La struttura dello streaming di Responses API (`event.type` + `event.delta`) è fondamentalmente diversa da quella di Chat Completions (`chunk.choices[0].delta.content`). Ma il contratto tra backend e frontend è una tua scelta. Modella l'output del backend in modo che corrisponda a ciò che il frontend si aspetta già.

## Sequenza degli eventi di streaming

Quando `stream: true`, l'API emette gli eventi in questo ordine:
1. `response.created` – oggetto response inizializzato
2. `response.in_progress` – generazione avviata
3. `response.output_item.added` – elemento di output creato
4. `response.content_part.added` – parte del contenuto avviata
5. `response.output_text.delta` – chunk di testo (multipli, ciascuno ha `delta: string`)
6. `response.output_text.done` – generazione del testo completata
7. `response.content_part.done` – parte del contenuto completata
8. `response.output_item.done` – elemento di output completato
9. `response.completed` – response completa

Per lo streaming di testo di base, gestisci solo `response.output_text.delta` (per i chunk di testo) e `response.completed` (per il completamento).

## Gestione degli errori di streaming nelle app web

Quando trasmetti in streaming in un'app web, racchiudi l'iterazione asincrona in `try/except` e restituisci gli errori come JSON, in modo che il frontend possa visualizzarli correttamente (ad es., limiti di frequenza, errori transitori):

```python
@stream_with_context
async def response_stream():
    chat_coroutine = client.responses.create(
        model=deployment,
        input=all_messages,
        max_output_tokens=1000,
        stream=True,
        store=False,
    )
    try:
        async for event in await chat_coroutine:
            if event.type == "response.output_text.delta":
                yield json.dumps({"delta": {"content": event.delta}}) + "\n"
            elif event.type == "response.completed":
                yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
    except Exception as e:
        current_app.logger.error(e)
        yield json.dumps({"error": str(e)}) + "\n"
```

> **Perché è importante**: Azure OpenAI restituisce `429 Too Many Requests` durante la limitazione della frequenza. Senza `try/except`, la risposta in streaming si interrompe senza avvisi. Con questa opzione, il frontend riceve `{"error": "Too Many Requests"}` e può mostrare una richiesta di riprovare.

## Tipi di evento di streaming (SDK Python)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## Formato della conversazione
```python
# The Responses API supports conversation format via input array
response = client.responses.create(
    model=deployment,
    input=[
        {"role": "system", "content": "You are an Azure cloud architect."},
        {"role": "user", "content": "Design a scalable web application architecture."},
    ],
    max_output_tokens=1000,
)
print(response.output_text)
```

## Gestione degli errori del filtro dei contenuti

La struttura del corpo dell'errore è cambiata da Chat Completions a Responses API.

Prima (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Dopo (Responses API):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Differenze principali:
- `innererror` il wrapper è **scomparso** — i dettagli del filtro dei contenuti si trovano ora al livello superiore di `error.body`.
- `content_filter_result` (singolo) → `content_filters` (array plurale) contenente `content_filter_results` (plurale) all'interno di ciascuna voce.
- Ogni voce in `content_filters` include `blocked`, `source_type`, e `content_filter_results` con i dettagli per categoria (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

Struttura completa del corpo dell'errore del filtro dei contenuti di Responses API:
```json
{
  "message": "The response was filtered...",
  "type": "invalid_request_error",
  "param": "prompt",
  "code": "content_filter",
  "content_filters": [
    {
      "blocked": true,
      "source_type": "prompt",
      "content_filter_results": {
        "jailbreak": { "detected": true, "filtered": true },
        "hate": { "filtered": false, "severity": "safe" },
        "sexual": { "filtered": false, "severity": "safe" },
        "violence": { "filtered": false, "severity": "safe" },
        "self_harm": { "filtered": false, "severity": "safe" }
      }
    }
  ]
}
```

## Migrazione HTTP raw (requests/httpx)

Se l'app chiama direttamente l'API REST di Azure OpenAI invece di usare l'SDK:

Prima (Chat Completions):
```python
endpoint = f"{azure_endpoint}/openai/deployments/{deployment}/chat/completions?api-version=2024-03-01-preview"
data = {
    "messages": [{"role": "user", "content": query}],
    "model": model_name,
    "temperature": 0,
}
response = requests.post(endpoint, headers=headers, json=data)
message = response.json()["choices"][0]["message"]["content"]
```

Dopo (Responses API):
```python
endpoint = f"{azure_endpoint}/openai/v1/responses"
data = {
    "model": deployment,
    "input": [{"role": "user", "content": query}],
    "temperature": 0,
    "max_output_tokens": 1000,
    "store": False,
}
response = requests.post(endpoint, headers=headers, json=data)
output_text = response.json()["output"][0]["content"][0]["text"]
```

> **Nota**: `output_text` è una proprietà di praticità dell'oggetto `Response` dell'SDK Python. La risposta JSON REST raw non ha un campo `output_text` di primo livello — il testo si trova in `output[0].content[0].text`.

## Conversazione su più turni
```python
# Build a conversation with Responses API
messages = [
    {"role": "system", "content": "You are a helpful coding assistant."},
    {"role": "user", "content": "Write a Python function to calculate factorial"},
]

response = client.responses.create(
    model=deployment,
    input=messages,
    max_output_tokens=400,
)

# Add assistant's response to conversation
messages.append({"role": "assistant", "content": response.output_text})

# Continue the conversation
messages.append({"role": "user", "content": "Now optimize it with memoization"})

response2 = client.responses.create(
    model=deployment,
    input=messages,
    max_output_tokens=400,
)
print(response2.output_text)
```

Conversazione su più turni con contenuti tipizzati (esplicito `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### Conversazione su più turni tramite `previous_response_id` (alternativa)

Invece di gestire manualmente l'array della conversazione, puoi concatenare le risposte
lato server usando `previous_response_id`. L'API memorizza ogni risposta e
antepone automaticamente i turni precedenti.

```python
# First turn
response = client.responses.create(
    model=deployment,
    input=[{"role": "user", "content": "Write a Python function to calculate factorial"}],
)
print(response.output_text)

# Subsequent turns — just pass the new user message + previous response ID
response2 = client.responses.create(
    model=deployment,
    input=[{"role": "user", "content": "Now optimize it with memoization"}],
    previous_response_id=response.id,
)
print(response2.output_text)
```

**Quando usare ciascuna opzione:**

| Approccio | Vantaggi | Svantaggi |
|---|---|---|
| `input` array (manuale) | Controllo completo della cronologia; puoi ridurla o/riassumerla; non è necessario l'archiviazione lato server (`store=False`) | Più codice; gestisci tu l'array |
| `previous_response_id` | Codice più semplice; concatenazione automatica | Richiede `store=True` (predefinito); la conversazione è memorizzata lato server; non puoi modificare la cronologia tra un turno e l'altro |

> **Nota sulla migrazione:** La maggior parte delle app Chat Completions gestisce già il proprio array di messaggi, quindi la conversione all'array `input` è una migrazione 1:1 più diretta. Usa `previous_response_id` per il nuovo codice o quando non devi manipolare la cronologia della conversazione.

## Modelli di ragionamento della serie O (o1, o3-mini, o3, o4-mini)

I modelli della serie O hanno vincoli unici sui parametri quando si migra a Responses API.

### Mappatura dei parametri per la serie O

| Chat Completions (serie O) | Responses API | Note |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | Imposta un valore alto (4096+) — i token di ragionamento rientrano nel limite |
| `reasoning_effort` | `reasoning.effort` | Mantieni il valore invariato, se presente (basso/medio/alto) |
| `temperature` | Rimuovi o imposta su `1` | La serie O accetta solo `1` |
| `top_p` | Rimuovi | Non supportato nella serie O |
| `seed` | Rimuovi | Non supportato in Responses API |

### Serie O prima/dopo

Prima (Chat Completions con la serie O):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

Dopo (Responses API):
```python
resp = client.responses.create(
    model=deployment,
    input="Solve this step by step: 2x + 5 = 13",
    max_output_tokens=4096,
    reasoning={"effort": "medium"},
    store=False,
)
print(resp.output_text)
```

> **Nota**: I modelli della serie O potrebbero accumulare l'output durante il ragionamento prima di emettere delta di testo. Lo streaming continua a funzionare, ma il primo `response.output_text.delta` evento potrebbe arrivare con un ritardo maggiore rispetto ai modelli GPT.

## Accesso ai token di ragionamento
```python
# Reasoning models use internal reasoning — you can see how many reasoning tokens were used
response = client.responses.create(
    model=deployment,
    input="Explain quantum computing in simple terms",
    max_output_tokens=1000,
)
print(response.output_text)
print(f"Status: {response.status}")
print(f"Reasoning tokens: {response.usage.output_tokens_details.reasoning_tokens}")
print(f"Output tokens: {response.usage.output_tokens}")
```

> **Importante**: Usa `max_output_tokens=1000` (non 50–200) per tenere conto del processo di ragionamento interno dei modelli di ragionamento. Il modello usa internamente token di ragionamento prima di generare l'output finale.

## Output strutturato — JSON Schema
```python
resp = client.responses.create(
    model=deployment,
    input="What is the capital of France?",
    max_output_tokens=500,
    text={
        "format": {
            "type": "json_schema",
            "name": "Output",
            "strict": True,
            "schema": {
                "type": "object",
                "properties": {"answer": {"type": "string"}},
                "required": ["answer"],
                "additionalProperties": False,
            },
        }
    },
    store=False,
)
import json
data = json.loads(resp.output_text)
print(data["answer"])
```

## Uso degli strumenti

- Definisci le funzioni in `tools` con il **formato piatto di Responses API** — `name`, `description`, e `parameters` al livello superiore (non annidate sotto `function`).
- Quando il modello chiede di chiamare uno strumento, eseguilo nella tua app e includi il risultato dello strumento nella richiesta successiva come `function_call_output` elemento all'interno di `input`.
- Mantieni gli schemi essenziali; convalida gli input prima dell'esecuzione.
- Quando usi `strict: true`, tutte le proprietà devono essere elencate in `required` e `additionalProperties: false` è obbligatorio.

> **⚠️ `pydantic_function_tool()` è incompatibile**: L'helper `openai.pydantic_function_tool()` genera ancora il vecchio formato annidato di Chat Completions (`{"type": "function", "function": {"name": ...}}`). Non usarlo con `responses.create()`. Definisci manualmente gli schemi degli strumenti o scrivi un wrapper per appiattire l'output.

### Formato della definizione degli strumenti

Responses API usa un formato degli strumenti **piatto** — `name`, `description`, `parameters` sono chiavi di primo livello (non annidate sotto `function`).

**Prima (Chat Completions — annidato):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**Dopo (Responses API — piatto):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

Esempio completo:
```python
tools = [
    {
        "type": "function",
        "name": "lookup_weather",
        "description": "Lookup the weather for a given city name.",
        "parameters": {
            "type": "object",
            "properties": {
                "city_name": {"type": "string", "description": "The city name"},
            },
            "required": ["city_name"],
            "additionalProperties": False,
        },
    }
]

response = client.responses.create(
    model=deployment,
    input=[
        {"role": "system", "content": "You are a weather chatbot."},
        {"role": "user", "content": "What's the weather in Berkeley?"},
    ],
    tools=tools,
    tool_choice="auto",
    store=False,
)
```

Con `strict: true` (applicazione dello schema):
```python
tools = [
    {
        "type": "function",
        "name": "lookup_weather",
        "description": "Lookup the weather for a given city name.",
        "strict": True,
        "parameters": {
            "type": "object",
            "properties": {
                "city_name": {"type": "string", "description": "The city name"},
            },
            "required": ["city_name"],       # All properties MUST be listed
            "additionalProperties": False,   # Required for strict mode
        },
    }
]
```

### Ciclo completo della chiamata allo strumento (eseguire e restituire i risultati)

Quando il modello richiede una chiamata a uno strumento, usa `response.output` elementi + `function_call_output` — **non** lo schema di Chat Completions `role: assistant` + `role: tool` .

```python
import json

messages = [
    {"role": "system", "content": "You are a weather chatbot."},
    {"role": "user", "content": "Is it sunny in Berkeley?"},
]

response = client.responses.create(
    model=deployment, input=messages, tools=tools, store=False,
)

tool_calls = [item for item in response.output if item.type == "function_call"]
if tool_calls:
    # Add the model's function_call items to conversation
    messages.extend(response.output)

    # Execute each tool and add results
    for tc in tool_calls:
        result = execute_tool(tc.name, json.loads(tc.arguments))
        messages.append({
            "type": "function_call_output",
            "call_id": tc.call_id,
            "output": json.dumps(result),
        })

    # Get final response with tool results
    response = client.responses.create(
        model=deployment, input=messages, tools=tools, store=False,
    )
    print(response.output_text)
```

### Esempi few-shot di chiamate agli strumenti

Quando fornisci esempi few-shot di chiamate agli strumenti in `input`, usa `function_call` e `function_call_output` elementi. Gli ID devono iniziare con `fc_`.

```python
messages = [
    {"role": "system", "content": "You are a product search assistant."},
    {"role": "user", "content": "Find climbing gear for outdoors"},
    {
        "type": "function_call",
        "id": "fc_example1",
        "call_id": "call_example1",
        "name": "search_database",
        "arguments": '{"search_query": "climbing gear outdoor"}',
    },
    {
        "type": "function_call_output",
        "call_id": "call_example1",
        "output": "Results: ...",
    },
    {"role": "user", "content": "Now find shoes under $50"},
]
```

```python
# Built-in web search example
resp = client.responses.create(
    model=deployment,
    tools=[{"type": "web_search_preview"}],
    input="What was a positive news story from today?",
    store=False,
)
print(resp.output_text)
```

## Input di immagini

Il tipo degli elementi di contenuto immagine cambia da `image_url` a `input_image`, e l'URL passa da un oggetto annidato a una stringa piatta.

### Input di immagini — prima (Chat Completions)
```python
resp = client.chat.completions.create(
    model=deployment,
    messages=[
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "What's in this image?"},
                {
                    "type": "image_url",
                    "image_url": {"url": "https://example.com/image.jpg"},
                },
            ],
        }
    ],
    max_tokens=500,
)
print(resp.choices[0].message.content)
```

### Input di immagini — dopo (Responses API, URL)
```python
resp = client.responses.create(
    model=deployment,
    input=[
        {
            "role": "user",
            "content": [
                {"type": "input_text", "text": "What's in this image?"},
                {
                    "type": "input_image",
                    "image_url": "https://example.com/image.jpg",
                },
            ],
        }
    ],
    max_output_tokens=500,
    store=False,
)
print(resp.output_text)
```

### Input di immagini — dopo (Responses API, base64)
```python
import base64

def encode_image(image_path):
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode("utf-8")

base64_image = encode_image("path_to_your_image.jpg")

resp = client.responses.create(
    model=deployment,
    input=[
        {
            "role": "user",
            "content": [
                {"type": "input_text", "text": "What's in this image?"},
                {
                    "type": "input_image",
                    "image_url": f"data:image/jpeg;base64,{base64_image}",
                },
            ],
        }
    ],
    max_output_tokens=500,
    store=False,
)
print(resp.output_text)
```

> **Modifiche principali**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (oggetto annidato) → `"image_url": "..."` (stringa piatta — URL HTTPS oppure `data:image/...;base64,...` URI di dati), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) migrazione

**Verifica prima la versione di MAF** — la migrazione dipende dal fatto che tu stia usando MAF 1.0.0+ o una versione beta precedente alla 1.0.0/rc.

Per verificare: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

In MAF 1.0.0+, `OpenAIChatClient` **usa già Responses API** — non è necessaria alcuna migrazione.

Se il codice usa il componente legacy `OpenAIChatCompletionClient` (che usa `chat.completions.create`), sostituiscilo con `OpenAIChatClient`:

Prima:
```python
from agent_framework.openai import OpenAIChatCompletionClient
from azure.identity.aio import DefaultAzureCredential, get_bearer_token_provider

async_credential = DefaultAzureCredential()
token_provider = get_bearer_token_provider(async_credential, "https://cognitiveservices.azure.com/.default")

client = OpenAIChatCompletionClient(
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT']}/openai/v1/",
    api_key=token_provider,
    model=os.environ["AZURE_OPENAI_CHAT_DEPLOYMENT"],
)
```

Dopo:
```python
from agent_framework.openai import OpenAIChatClient
from azure.identity.aio import DefaultAzureCredential, get_bearer_token_provider

async_credential = DefaultAzureCredential()
token_provider = get_bearer_token_provider(async_credential, "https://cognitiveservices.azure.com/.default")

client = OpenAIChatClient(
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT']}/openai/v1/",
    api_key=token_provider,
    model=os.environ["AZURE_OPENAI_CHAT_DEPLOYMENT"],
)
```

### MAF precedente alla 1.0.0 (beta/versioni rc)

Nelle versioni MAF precedenti alla 1.0.0, `OpenAIChatClient` usava Chat Completions. Esegui l'upgrade a `agent-framework-openai>=1.0.0` dove `OpenAIChatClient` usa Responses API per impostazione predefinita.

> **Nota**: Il `Agent`, `MCPStreamableHTTPTool`, e le altre API MAF rimangono invariate — cambia solo l'importazione e l'istanza della classe client.

## LangChain (`langchain-openai`) migrazione

Aggiungi `use_responses_api=True` a `ChatOpenAI()`. Aggiorna anche l'accesso ai contenuti dei messaggi da `.content` a `.text`.

Prima:
```python
import azure.identity
from langchain_openai import ChatOpenAI
from pydantic import SecretStr

token_provider = azure.identity.get_bearer_token_provider(
    azure.identity.DefaultAzureCredential(),
    "https://cognitiveservices.azure.com/.default",
)
model = ChatOpenAI(
    model=os.environ.get("AZURE_OPENAI_CHAT_DEPLOYMENT"),
    base_url=os.environ["AZURE_OPENAI_ENDPOINT"] + "/openai/v1/",
    api_key=token_provider,
)

# ... agent invocation ...
result = await agent.ainvoke({"messages": [HumanMessage(content=query)]})
print(result['messages'][-1].content)
```

Dopo:
```python
import azure.identity
from langchain_openai import ChatOpenAI
from pydantic import SecretStr

token_provider = azure.identity.get_bearer_token_provider(
    azure.identity.DefaultAzureCredential(),
    "https://cognitiveservices.azure.com/.default",
)
model = ChatOpenAI(
    model=os.environ.get("AZURE_OPENAI_CHAT_DEPLOYMENT"),
    base_url=os.environ["AZURE_OPENAI_ENDPOINT"] + "/openai/v1/",
    api_key=token_provider,
    use_responses_api=True,
)

# ... agent invocation ...
result = await agent.ainvoke({"messages": [HumanMessage(content=query)]})
print(result['messages'][-1].text)
```

> **Modifiche principali**: (1) `use_responses_api=True` nel costruttore, (2) `.content` → `.text` nei messaggi della risposta.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->