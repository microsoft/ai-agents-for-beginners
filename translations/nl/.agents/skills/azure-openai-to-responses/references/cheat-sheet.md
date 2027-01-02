# Spiekbrief voor de Responses API (Python + Azure OpenAI)

> Alle onderstaande codefragmenten gaan ervan uit dat `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` en `client` al zijn geïnitialiseerd (zie de clientconfiguratie).

## Basisaanvraag
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## Clientconfiguratie — EntraID (aanbevolen)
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

## Clientconfiguratie — API-sleutel
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## Asynchrone clientconfiguratie — EntraID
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

## Asynchrone clientconfiguratie — EntraID met expliciete tenant (meerdere tenants)

Wanneer de Azure OpenAI-resource zich in een **andere tenant bevindt** dan de standaardtenant, geef dan `tenant_id` expliciet door aan de referentie. Dit komt vaak voor bij ontwikkel- en/testscenario's waarin de thuistenant van de ontwikkelaar verschilt van de resourcetenant.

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

## Migratie van async client — voor/na

Voor (verouderd):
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

Na:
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

## Volledige sync-migratie — voor/na

Voor (verouderd — Azure OpenAI Chat Completions):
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

Na (Responses API — Azure OpenAI v1-eindpunt):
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

## Streaming (sync)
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

## Streaming (async)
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

## Streaming van webapp — structuur van backend naar frontend

Bij het migreren van een webapp die SSE/JSONL naar een frontend streamt, verandert de **serialisatie-indeling van de backend** Ontwerp de nieuwe backenduitvoer zo dat de bestaande toegangspatronen van de frontend behouden blijven, zodat de frontend niet hoeft te worden aangepast.

**Voor** — de backend met Chat Completions serialiseerde doorgaans de `choices[0]` dict van elk fragment:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
Frontend leest: `response.delta.content` (diep pad in het choice-object).

**Na** — de backend met de Responses API geeft een minimale structuur uit die hetzelfde toegangspad voor de frontend behoudt:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
Frontend leest nog steeds `response.delta.content` — **geen wijzigingen aan de frontend nodig**.

> **Belangrijk inzicht**: De streamingstructuur van de Responses API (`event.type` + `event.delta`) verschilt fundamenteel van die van Chat Completions (`chunk.choices[0].delta.content`). Maar het contract tussen backend en frontend bepaal je zelf. Vorm de backenduitvoer zo dat deze overeenkomt met wat de frontend al verwacht.

## Volgorde van streaminggebeurtenissen

Wanneer `stream: true`, geeft de API gebeurtenissen in deze volgorde uit:
1. `response.created` – response-object geïnitialiseerd
2. `response.in_progress` – generatie gestart
3. `response.output_item.added` – uitvoeritem aangemaakt
4. `response.content_part.added` – inhoudsdeel gestart
5. `response.output_text.delta` – tekstfragmenten (meerdere, elk met `delta: string`)
6. `response.output_text.done` – tekstgeneratie voltooid
7. `response.content_part.done` – inhoudsdeel voltooid
8. `response.output_item.done` – uitvoeritem voltooid
9. `response.completed` – volledige response voltooid

Voor het streamen van gewone tekst hoef je alleen `response.output_text.delta` (voor tekstfragmenten) en `response.completed` (voor het voltooien af te handelen).

## Foutafhandeling bij streaming in webapps

Wikkel bij streaming in een webapp de asynchrone iteratie in `try/except` en geef fouten als JSON door, zodat de frontend ze netjes kan weergeven (bijvoorbeeld snelheidslimieten en tijdelijke storingen):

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

> **Waarom dit belangrijk is**: Azure OpenAI retourneert `429 Too Many Requests` bij snelheidsbeperking. Zonder de `try/except`stopt de streamingresponse stilzwijgend. Met deze functie ontvangt de frontend `{"error": "Too Many Requests"}` en kan die een prompt voor opnieuw proberen weergeven.

## Typen streaminggebeurtenissen (Python SDK)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## Gespreksindeling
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

## Foutafhandeling voor inhoudsfilters

De structuur van de foutbody is veranderd van Chat Completions naar de Responses API.

Voor (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Na (Responses API):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Belangrijkste verschillen:
- `innererror` de wrapper is **verdwenen** — details over inhoudsfilters staan nu op het hoogste niveau van `error.body`.
- `content_filter_result` (enkelvoudige) → `content_filters` (meervoudige array) met `content_filter_results` (meervoudige) binnen elk item.
- Elk item in `content_filters` bevat `blocked`, `source_type`, en `content_filter_results` met details per categorie (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

Volledige structuur van de foutbody voor inhoudsfilters van de Responses API:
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

## Migratie van onbewerkte HTTP-aanroepen (requests/httpx)

Als de app Azure OpenAI REST rechtstreeks aanroept in plaats van de SDK te gebruiken:

Voor (Chat Completions):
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

Na (Responses API):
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

> **Opmerking**: `output_text` is een handige eigenschap van het `Response` object van de Python SDK. De onbewerkte REST-JSON-response heeft geen veld op het hoogste niveau `output_text` — de tekst staat in `output[0].content[0].text`.

## Gesprekken met meerdere beurten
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

Meerdere beurten met getypeerde inhoud (expliciet `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### Meerdere beurten via `previous_response_id` (alternatief)

In plaats van de gespreksarray zelf te beheren, kun je responses aan elkaar koppelen
aan de serverzijde met `previous_response_id`. De API slaat elke response op en
voegt eerdere beurten automatisch vooraf toe.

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

**Wanneer gebruik je welke aanpak?:**

| Aanpak | Voordelen | Nadelen |
|---|---|---|
| `input` array (handmatig) | Volledige controle over de geschiedenis; je kunt deze inkorten of/samenvatten; opslag aan de serverzijde is niet nodig (`store=False`) | Meer code; je beheert de array zelf |
| `previous_response_id` | Eenvoudigere code; automatische koppeling | Vereist `store=True` (standaard); gesprek wordt aan de serverzijde opgeslagen; geschiedenis kan niet tussen beurten worden aangepast |

> **Migratieopmerking:** De meeste apps met Chat Completions beheren hun eigen berichtenarray al, dus omzetten naar een `input` array is een directere 1-op-1-migratie. Gebruik `previous_response_id` voor nieuwe code of wanneer je de gespreksgeschiedenis niet hoeft aan te passen.

## Redeneringsmodellen uit de O-serie (o1, o3-mini, o3, o4-mini)

Modellen uit de O-serie hebben unieke parameterbeperkingen bij de migratie naar de Responses API.

### Parametertoewijzing voor de O-serie

| Chat Completions (O-serie) | Responses API | Opmerkingen |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | Stel hoog in (4096+) — redeneringstokens tellen mee voor de limiet |
| `reasoning_effort` | `reasoning.effort` | Ongewijzigd laten indien aanwezig (laag/gemiddeld/hoog) |
| `temperature` | Verwijderen of instellen op `1` | De O-serie accepteert alleen `1` |
| `top_p` | Verwijderen | Niet ondersteund voor de O-serie |
| `seed` | Verwijderen | Niet ondersteund in de Responses API |

### O-serie — voor/na

Voor (Chat Completions met de O-serie):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

Na (Responses API):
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

> **Opmerking**: Modellen uit de O-serie kunnen de uitvoer bufferen tijdens het redeneren voordat ze tekstdelta's uitsturen. Streaming werkt nog steeds, maar de eerste `response.output_text.delta` gebeurtenis kan later binnenkomen dan bij GPT-modellen.

## Redeneringstokens opvragen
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

> **Belangrijk**: Gebruik `max_output_tokens=1000` (niet 50–200) om rekening te houden met het interne redeneerproces van redeneringsmodellen. Het model gebruikt intern redeneringstokens voordat het de uiteindelijke uitvoer genereert.

## Gestructureerde uitvoer — JSON Schema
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

## Tools gebruiken

- Definieer functies in `tools` met de **platte indeling van de Responses API** — `name`, `description`, en `parameters` op het hoogste niveau (niet genest onder `function`).
- Wanneer het model vraagt een tool aan te roepen, voer je deze uit in je app en neem je het toolresultaat op in de volgende aanvraag als een `function_call_output` item binnen `input`.
- Houd schema's minimaal; valideer invoer voordat je deze uitvoert.
- Bij gebruik van `strict: true`moeten alle eigenschappen worden vermeld in `required` en `additionalProperties: false` is verplicht.

> **⚠️ `pydantic_function_tool()` is incompatibel**: De `openai.pydantic_function_tool()` helper genereert nog steeds de oude geneste indeling van Chat Completions (`{"type": "function", "function": {"name": ...}}`). Gebruik deze niet met `responses.create()`. Definieer toolschema's handmatig of schrijf een wrapper om de uitvoer af te vlakken.

### Indeling van tooldefinities

De Responses API gebruikt een **platte** toolindeling — `name`, `description`, `parameters` zijn sleutels op het hoogste niveau (niet genest onder `function`).

**Voor (Chat Completions — genest):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**Na (Responses API — plat):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

Volledig voorbeeld:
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

Met `strict: true` (schema-afdwinging):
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

### Roundtrip van toolaanroepen (resultaten uitvoeren en retourneren)

Wanneer het model een toolaanroep aanvraagt, gebruik je `response.output` items + `function_call_output` — **niet** het patroon van Chat Completions `role: assistant` + `role: tool` .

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

### Voorbeelden van toolaanroepen met few-shot

Gebruik bij het geven van few-shot-voorbeelden van toolaanroepen in `input`, `function_call` en `function_call_output` items. ID's moeten beginnen met `fc_`.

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

## Afbeeldingsinvoer

Het type van afbeeldingsinhouditems verandert van `image_url` naar `input_image`, en de URL verandert van een genest object in een platte tekenreeks.

### Afbeeldingsinvoer — voor (Chat Completions)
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

### Afbeeldingsinvoer — na (Responses API, URL)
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

### Afbeeldingsinvoer — na (Responses API, base64)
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

> **Belangrijkste wijzigingen**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (genest object) → `"image_url": "..."` (platte tekenreeks — een HTTPS-URL of `data:image/...;base64,...` data-URI), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) migratie

**Controleer eerst je MAF-versie** — de migratie hangt ervan af of je MAF 1.0.0+ of een bèta van vóór 1.0.0 gebruikt/rc.

Controleren: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

In MAF 1.0.0+ `OpenAIChatClient` **gebruikt al de Responses API** — migratie is niet nodig.

Als de codebase de verouderde `OpenAIChatCompletionClient` (gebruikt, die gebruikmaakt van `chat.completions.create`), vervang deze dan door `OpenAIChatClient`:

Voor:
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

Na:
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

### MAF van vóór 1.0.0 (bèta/rc-releases)

In MAF van vóór 1.0.0 `OpenAIChatClient` gebruikte Chat Completions. Upgrade naar `agent-framework-openai>=1.0.0` waar `OpenAIChatClient` standaard de Responses API gebruikt.

> **Opmerking**: De `Agent`, `MCPStreamableHTTPTool`, en andere MAF-API's blijven ongewijzigd — alleen de import en instantiecreatie van de clientklasse veranderen.

## LangChain (`langchain-openai`) migratie

Voeg `use_responses_api=True` toe aan `ChatOpenAI()`. Werk ook de toegang tot berichtinhoud bij van `.content` naar `.text`.

Voor:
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

Na:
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

> **Belangrijkste wijzigingen**: (1) `use_responses_api=True` in de constructor, (2) `.content` → `.text` op response-berichten.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->