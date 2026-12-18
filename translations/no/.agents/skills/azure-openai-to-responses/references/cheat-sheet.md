# Hurtigreferanse for Responses API (Python + Azure OpenAI)

> Alle kodeutdragene nedenfor forutsetter `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` og `client` allerede er initialisert (se klientoppsett).

## Grunnleggende forespørsel
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## Klientoppsett — EntraID (anbefalt)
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

## Klientoppsett — API-nøkkel
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## Oppsett av asynkron klient — EntraID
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

## Oppsett av asynkron klient — EntraID med eksplisitt tenant (flere tenanter)

Når Azure OpenAI-ressursen befinner seg i en **annen tenant** enn standardtenanten, sender du `tenant_id` eksplisitt til legitimasjonen. Dette er vanlig i utviklings-/og testscenarioer der utviklerens hjemmetenant er en annen enn ressursens tenant.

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

## Migrering av asynkron klient — før/etter

Før (foreldet):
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

Etter:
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

## Fullstendig synkron migrering — før/etter

Før (eldre — Azure OpenAI Chat Completions):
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

Etter (Responses API — Azure OpenAI v1-endepunkt):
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

## Strømming (synkron)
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

## Strømming (asynkron)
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

## Strømming i nettapper — format fra backend til frontend

Når du migrerer en nettapp som strømmer SSE/JSONL til en frontend, endres **serialiseringsformatet til backend** . Utform det nye backend-utdataformatet slik at det bevarer frontendens eksisterende tilgangsmønstre, slik at frontend ikke trenger noen endringer.

**Før** — Chat Completions-backend serialiserte vanligvis hvert delsvar som en `choices[0]` dict:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
Frontend leser: `response.delta.content` (dyp sti inn i choice-objektet).

**Etter** — Responses API-backend sender ut et minimalt format som bevarer den samme tilgangsstien i frontend:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
Frontend leser fortsatt `response.delta.content` — **ingen endringer i frontend nødvendig**.

> **Viktig poeng**: Strømmeformatet til Responses API (`event.type` + `event.delta`) er grunnleggende forskjellig fra Chat Completions (`chunk.choices[0].delta.content`). Men kontrakten mellom backend og frontend bestemmer du selv. Utform backend-utdataene slik at de samsvarer med det frontend allerede forventer.

## Rekkefølge på strømmingshendelser

Når `stream: true`sender API-et ut hendelser i denne rekkefølgen:
1. `response.created` – svarobjekt initialisert
2. `response.in_progress` – generering startet
3. `response.output_item.added` – utdataelement opprettet
4. `response.content_part.added` – innholdsdel startet
5. `response.output_text.delta` – tekstbiter (flere, hver har `delta: string`)
6. `response.output_text.done` – tekstgenerering fullført
7. `response.content_part.done` – innholdsdel fullført
8. `response.output_item.done` – utdataelement fullført
9. `response.completed` – hele svaret fullført

For enkel tekststrømming håndterer du bare `response.output_text.delta` (for tekstbiter) og `response.completed` (for fullføring).

## Håndtering av strømmefeil i nettapper

Når du strømmer i en nettapp, pakker du den asynkrone iterasjonen inn i `try/except` og sender ut feil som JSON, slik at frontend kan vise dem på en god måte (f.eks. hastighetsbegrensninger og forbigående feil):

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

> **Hvorfor dette er viktig**: Azure OpenAI returnerer `429 Too Many Requests` ved hastighetsbegrensning. Uten `try/except`dør strømmesvaret stille. Med det mottar frontend `{"error": "Too Many Requests"}` og kan vise en melding om å prøve på nytt.

## Typer strømmingshendelser (Python SDK)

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

## Håndtering av innholdsfilterfeil

Strukturen til feilteksten ble endret fra Chat Completions til Responses API.

Før (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Etter (Responses API):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Viktige forskjeller:
- `innererror` wrapperen er **borte** — innholdsfilterdetaljene ligger nå på øverste nivå i `error.body`.
- `content_filter_result` (entallsform) → `content_filters` (flertallsarray) som inneholder `content_filter_results` (flertall) i hver oppføring.
- Hver oppføring i `content_filters` inneholder `blocked`, `source_type`, og `content_filter_results` med detaljer per kategori (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

Fullstendig format på feilteksten for innholdsfilteret i Responses API:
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

## Migrering av rå HTTP (requests/httpx)

Hvis appen kaller Azure OpenAI REST direkte i stedet for å bruke SDK-et:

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

Etter (Responses API):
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

> **Merk**: `output_text` er en bekvemmelighetsegenskap på Python SDK-ets `Response` objekt. Det rå REST JSON-svaret har ikke et felt på øverste nivå kalt `output_text` — teksten ligger i `output[0].content[0].text`.

## Samtale med flere turer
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

Flertursamtale med typede innholdselementer (eksplisitt `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### Flertursamtale via `previous_response_id` (alternativ)

I stedet for å administrere samtalearrayet selv kan du lenke sammen svar
på serversiden ved hjelp av `previous_response_id`. API-et lagrer hvert svar og
legger automatisk til tidligere turer foran.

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

**Når bør du bruke hva:**

| Tilnærming | Fordeler | Ulemper |
|---|---|---|
| `input` array (manuell) | Full kontroll over historikken; kan trimme/oppsummere; ingen lagring på serversiden nødvendig (`store=False`) | Mer kode; du administrerer arrayet |
| `previous_response_id` | Enklere kode; automatisk sammenkjeding | Krever `store=True` (standard); samtalen lagres på serversiden; historikken kan ikke endres mellom turene |

> **Merknad om migrering:** De fleste Chat Completions-apper administrerer allerede sitt eget meldingsarray, så konvertering til et `input` array gir en mer direkte 1:1-migrering. Bruk `previous_response_id` for ny kode eller når du ikke trenger å endre samtalehistorikken.

## O-seriens resonneringsmodeller (o1, o3-mini, o3, o4-mini)

O-seriens modeller har unike parameterbegrensninger ved migrering til Responses API.

### Parameteroversettelse for O-serien

| Chat Completions (O-serien) | Responses API | Merknader |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | Sett til en høy verdi (4096+) — resonneringstokener teller med i grensen |
| `reasoning_effort` | `reasoning.effort` | Behold som den er hvis den finnes (lav/middels/høy) |
| `temperature` | Fjern eller sett til `1` | O-serien godtar bare `1` |
| `top_p` | Fjern | Støttes ikke for O-serien |
| `seed` | Fjern | Støttes ikke i Responses API |

### O-serien før/etter

Før (Chat Completions med O-serien):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

Etter (Responses API):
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

> **Merk**: O-seriens modeller kan bufre utdata mens de resonnerer, før de sender ut tekstdeltaer. Strømming fungerer fortsatt, men den første `response.output_text.delta` hendelsen kan komme etter en lengre forsinkelse enn med GPT-modeller.

## Tilgang til resonneringstokener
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

> **Viktig**: Bruk `max_output_tokens=1000` (ikke 50–200) for å ta høyde for resonneringsmodellenes interne resonneringsprosess. Modellen bruker resonneringstokener internt før den genererer det endelige utdataet.

## Strukturert utdata — JSON Schema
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

## Bruk av verktøy

- Definer funksjoner i `tools` med det **flate Responses API-formatet** — `name`, `description`, og `parameters` på øverste nivå (ikke nestet under `function`).
- Når modellen ber om å kalle et verktøy, kjører du det i appen og inkluderer verktøyresultatet i neste forespørsel som et `function_call_output` element i `input`.
- Hold skjemaene minimale; valider inndata før kjøring.
- Når du bruker `strict: true`, må alle egenskaper være oppført i `required` og `additionalProperties: false` er obligatorisk.

> **⚠️ `pydantic_function_tool()` er inkompatibel**: Hjelperen `openai.pydantic_function_tool()` genererer fortsatt det gamle nestede Chat Completions-formatet (`{"type": "function", "function": {"name": ...}}`). Ikke bruk den sammen med `responses.create()`. Definer verktøyskjemaer manuelt, eller skriv en wrapper som flater ut utdataene.

### Format for verktøydefinisjon

Responses API bruker et **flatt** verktøyformat — `name`, `description`, `parameters` er nøkler på øverste nivå (ikke nestet under `function`).

**Før (Chat Completions — nestet):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**Etter (Responses API — flatt):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

Fullstendig eksempel:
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

Med `strict: true` (skjemahåndheving):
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

### Tur-retur for verktøykall (kjør og returner resultater)

Når modellen ber om et verktøykall, bruker du `response.output` elementer + `function_call_output` — **ikke** Chat Completions- `role: assistant` + `role: tool` mønsteret.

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

### Eksempler på verktøykall med få eksempler

Når du oppgir eksempler på verktøykall med få eksempler i `input`bruker du `function_call` og `function_call_output` elementer. ID-er må begynne med `fc_`.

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

## Bildeinndata

Type innholdselementer for bilder endres fra `image_url` til `input_image`, og URL-en endres fra et nestet objekt til en flat streng.

### Bildeinndata — før (Chat Completions)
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

### Bildeinndata — etter (Responses API, URL)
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

### Bildeinndata — etter (Responses API, base64)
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

> **Viktige endringer**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (nestet objekt) → `"image_url": "..."` (flat streng — enten HTTPS-URL eller `data:image/...;base64,...` data-URI), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) migrering

**Kontroller MAF-versjonen først** — migreringen avhenger av om du bruker MAF 1.0.0+ eller en beta før 1.0.0/rc.

Slik kontrollerer du: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

I MAF 1.0.0+ `OpenAIChatClient` **bruker allerede Responses API** — ingen migrering nødvendig.

Hvis kodebasen bruker den eldre `OpenAIChatCompletionClient` (som bruker `chat.completions.create`), bytter du den ut med `OpenAIChatClient`:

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

Etter:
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

### MAF før 1.0.0 (beta-/rc-utgivelser)

I MAF før 1.0.0 `OpenAIChatClient` brukte Chat Completions. Oppgrader til `agent-framework-openai>=1.0.0` der `OpenAIChatClient` bruker Responses API som standard.

> **Merk**: De `Agent`, `MCPStreamableHTTPTool`og andre MAF-API-er forblir uendret — bare importen og instansieringen av klientklassen endres.

## LangChain (`langchain-openai`) migrering

Legg til `use_responses_api=True` i `ChatOpenAI()`. Oppdater også tilgangen til meldingsinnhold fra `.content` til `.text`.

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

Etter:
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

> **Viktige endringer**: (1) `use_responses_api=True` i konstruktøren, (2) `.content` → `.text` på svarmeldinger.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->