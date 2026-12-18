# Snydeark til Responses API (Python + Azure OpenAI)

> Alle nedenstående kodestykker forudsætter `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` og `client` allerede er initialiseret (se klientopsætning).

## Grundlæggende forespørgsel
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## Klientopsætning — EntraID (anbefalet)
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

## Klientopsætning — API-nøgle
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## Opsætning af asynkron klient — EntraID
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

## Opsætning af asynkron klient — EntraID med eksplicit tenant (flere tenants)

Når Azure OpenAI-ressourcen er i en **anden tenant** end standardtenanten, skal du overføre `tenant_id` eksplicit til legitimationsoplysningerne. Det er almindeligt i udviklings-/og testsituationer, hvor udviklerens hjemmetenant er en anden end ressourcens tenant.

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

## Migrering af asynkron klient — før/efter

Før (forældet):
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

Efter:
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

## Fuld synkron migrering — før/efter

Før (ældre — Azure OpenAI Chat Completions):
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

Efter (Responses API — Azure OpenAI v1-endpoint):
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

## Streaming (synkron)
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

## Streaming (asynkron)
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

## Streaming af webapp — struktur fra backend til frontend

Når du migrerer en webapp, der streamer SSE/JSONL til en frontend, ændres **serialiseringsformatet for backend** Design det nye backend-output, så frontendens eksisterende adgangsmønstre bevares, og frontend ikke behøver ændres.

**Før** — Chat Completions-backend serialiserede typisk hvert chunks `choices[0]` dict:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
Frontendens adgang: `response.delta.content` (dyb sti ind i choice-objektet).

**Efter** — Responses API-backenden udsender en minimal struktur, der bevarer den samme adgangssti fra frontend:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
Frontend læser stadig `response.delta.content` — **ingen ændringer af frontend er nødvendige**.

> **Vigtig pointe**: Responses API's streamingstruktur (`event.type` + `event.delta`) er grundlæggende anderledes end Chat Completions (`chunk.choices[0].delta.content`). Men kontrakten mellem din backend og frontend bestemmer du selv. Tilpas backend-outputtet, så det matcher det, frontend allerede forventer.

## Rækkefølge for streaminghændelser

Når `stream: true`, udsender API'et hændelser i denne rækkefølge:
1. `response.created` – response-objekt initialiseret
2. `response.in_progress` – generering startet
3. `response.output_item.added` – outputelement oprettet
4. `response.content_part.added` – indholdsdelen startet
5. `response.output_text.delta` – tekststykker (flere, hvert med `delta: string`)
6. `response.output_text.done` – tekstgenerering afsluttet
7. `response.content_part.done` – indholdsdelen afsluttet
8. `response.output_item.done` – outputelement afsluttet
9. `response.completed` – hele response afsluttet

Til grundlæggende tekststreaming skal du kun håndtere `response.output_text.delta` (for tekststykker) og `response.completed` (for afslutning).

## Håndtering af streamingfejl i webapps

Når du streamer i en webapp, skal du indpakke den asynkrone iteration i `try/except` og udsende fejl som JSON, så frontend kan vise dem på en hensigtsmæssig måde (f.eks. hastighedsbegrænsninger og midlertidige fejl):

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

> **Derfor er det vigtigt**: Azure OpenAI returnerer `429 Too Many Requests` ved hastighedsbegrænsning. Uden `try/except`, afsluttes streamingresponsen lydløst. Med den modtager frontend `{"error": "Too Many Requests"}` og kan vise en anmodning om at prøve igen.

## Streaminghændelsestyper (Python SDK)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## Samtaleformat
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

## Håndtering af indholdsfilterfejl

Fejlens body-struktur blev ændret fra Chat Completions til Responses API.

Før (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Efter (Responses API):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Vigtige forskelle:
- `innererror` indpakningen er **fjernet** — oplysninger om indholdsfilteret findes nu på øverste niveau i `error.body`.
- `content_filter_result` (ental) → `content_filters` (flertalsarray) der indeholder `content_filter_results` (flertal) i hvert element.
- Hvert element i `content_filters` indeholder `blocked`, `source_type`, og `content_filter_results` med oplysninger for hver kategori (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

Fuld struktur for indholdsfilterets fejl-body i Responses API:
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

## Migrering af rå HTTP (requests/httpx)

Hvis appen kalder Azure OpenAI REST direkte i stedet for at bruge SDK'et:

Før (Chat Completions):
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

Efter (Responses API):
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

> **Bemærk**: `output_text` er en bekvemmelighedsegenskab på Python SDK'ets `Response` objekt. Det rå REST-JSON-svar har ikke et felt på øverste niveau med navnet `output_text` felt — teksten findes i `output[0].content[0].text`.

## Samtale med flere ture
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

Samtale med flere ture med typede indholdselementer (eksplicit `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### Samtale med flere ture via `previous_response_id` (alternativ)

I stedet for selv at administrere samtalearrayet kan du kæde svar sammen
på serversiden ved hjælp af `previous_response_id`. API'et gemmer hvert svar og
føjer automatisk tidligere ture til først.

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

**Hvornår skal man bruge hvad?:**

| Fremgangsmåde | Fordele | Ulemper |
|---|---|---|
| `input` array (manuel) | Fuld kontrol over historikken; kan beskære/opsummere; ingen lagring på serversiden er nødvendig (`store=False`) | Mere kode; du administrerer arrayet |
| `previous_response_id` | Enklere kode; automatisk kædning | Kræver `store=True` (standardindstilling); samtalen gemmes på serversiden; historikken kan ikke ændres mellem ture |

> **Bemærkning om migrering:** De fleste Chat Completions-apps administrerer allerede deres eget meddelelsesarray, så det er en mere direkte 1:1-migrering at konvertere til et `input` array. Brug `previous_response_id` til ny kode, eller når du ikke behøver at manipulere samtalehistorikken.

## O-seriens ræsonneringsmodeller (o1, o3-mini, o3, o4-mini)

O-seriens modeller har særlige parameterbegrænsninger ved migrering til Responses API.

### Parameteroversigt for o-serien

| Chat Completions (o-serien) | Responses API | Bemærkninger |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | Angiv en høj værdi (4096+) — ræsonneringstokens tæller med i grænsen |
| `reasoning_effort` | `reasoning.effort` | Behold værdien som den er, hvis den er angivet (lav/middel/høj) |
| `temperature` | Fjern, eller angiv `1` | O-serien accepterer kun `1` |
| `top_p` | Fjern | Understøttes ikke af o-serien |
| `seed` | Fjern | Understøttes ikke i Responses API |

### O-serien før/efter

Før (Chat Completions med o-serien):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

Efter (Responses API):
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

> **Bemærk**: O-seriens modeller kan bufferlagre output under ræsonnering, før de udsender tekstdeltaer. Streaming fungerer stadig, men den første `response.output_text.delta` hændelse kan komme efter en længere forsinkelse end med GPT-modeller.

## Adgang til ræsonneringstokens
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

> **Vigtigt**: Brug `max_output_tokens=1000` (ikke 50–200) for at tage højde for ræsonneringsmodellernes interne ræsonneringsproces. Modellen bruger ræsonneringstokens internt, før den genererer det endelige output.

## Struktureret output — JSON Schema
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

## Brug af værktøjer

- Definér funktioner i `tools` med det **flade Responses API-format** — `name`, `description`, og `parameters` på øverste niveau (ikke indlejret under `function`).
- Når modellen beder om at kalde et værktøj, skal du udføre det i din app og inkludere værktøjsresultatet i den næste forespørgsel som et `function_call_output` element i `input`.
- Hold skemaerne enkle; validér input, før de udføres.
- Når du bruger `strict: true`, skal alle egenskaber være angivet i `required` og `additionalProperties: false` er obligatorisk.

> **⚠️ `pydantic_function_tool()` er inkompatibel**: Hjælpefunktionen `openai.pydantic_function_tool()` genererer stadig det gamle indlejrede Chat Completions-format (`{"type": "function", "function": {"name": ...}}`). Brug den ikke sammen med `responses.create()`. Definér værktøjsskemaer manuelt, eller skriv en wrapper, der flader outputtet ud.

### Format for værktøjsdefinition

Responses API bruger et **fladt** værktøjsformat — `name`, `description`, `parameters` er nøgler på øverste niveau (ikke indlejret under `function`).

**Før (Chat Completions — indlejret):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**Efter (Responses API — fladt):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

Fuldt eksempel:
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

Med `strict: true` (håndhævelse af skema):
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

### Rundtur for værktøjskald (udfør og returnér resultater)

Når modellen anmoder om et værktøjskald, skal du bruge `response.output` elementer + `function_call_output` — **ikke** Chat Completions- `role: assistant` + `role: tool` mønsteret.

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

### Eksempler på værktøjskald med få skud

Når du angiver eksempler på værktøjskald med få skud i `input`, skal du bruge `function_call` og `function_call_output` elementer. ID'er skal begynde med `fc_`.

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

## Billedinput

Billedindholdselementer skifter type fra `image_url` til `input_image`, og URL'en ændres fra et indlejret objekt til en flad streng.

### Billedinput — før (Chat Completions)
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

### Billedinput — efter (Responses API, URL)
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

### Billedinput — efter (Responses API, base64)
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

> **Vigtige ændringer**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (indlejret objekt) → `"image_url": "..."` (flad streng — enten HTTPS-URL eller `data:image/...;base64,...` data-URI), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) migrering

**Kontrollér først din MAF-version** — migreringen afhænger af, om du bruger MAF 1.0.0+ eller en beta før 1.0.0/rc.

Sådan kontrollerer du: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

I MAF 1.0.0+ `OpenAIChatClient` **bruger allerede Responses API** — migrering er ikke nødvendig.

Hvis kodebasen bruger den ældre `OpenAIChatCompletionClient` (som bruger `chat.completions.create`), skal du erstatte den med `OpenAIChatClient`:

Før:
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

Efter:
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

### MAF før 1.0.0 (beta/rc-udgivelser)

I MAF-versioner før 1.0.0 `OpenAIChatClient` brugte Chat Completions. Opgrader til `agent-framework-openai>=1.0.0` hvor `OpenAIChatClient` bruger Responses API som standard.

> **Bemærk**: De `Agent`, `MCPStreamableHTTPTool`, og andre MAF-API'er forbliver uændrede — kun klientklassens import og instansiering ændres.

## LangChain (`langchain-openai`) migrering

Tilføj `use_responses_api=True` til `ChatOpenAI()`. Opdatér også adgangen til meddelelsesindhold fra `.content` til `.text`.

Før:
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

Efter:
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

> **Vigtige ændringer**: (1) `use_responses_api=True` i konstruktøren, (2) `.content` → `.text` på response-meddelelser.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->