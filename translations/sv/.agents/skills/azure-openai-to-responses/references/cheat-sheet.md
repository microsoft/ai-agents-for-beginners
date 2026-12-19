# Fusklapp för Responses API (Python + Azure OpenAI)

> Alla kodexempel nedan förutsätter att `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` och `client` redan har initierats (se klientinställningarna).

## Grundläggande förfrågan
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## Klientinställning — EntraID (rekommenderas)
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

## Klientinställning — API-nyckel
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## Asynkron klientinställning — EntraID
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

## Asynkron klientinställning — EntraID med uttrycklig tenant (flera tenants)

När Azure OpenAI-resursen finns i en **annan tenant** än standardtenanten anger du `tenant_id` uttryckligen för autentiseringsuppgiften. Detta är vanligt i utvecklings-/och testscenarier där utvecklarens hemtenant skiljer sig från resursens tenant.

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

## Migrering av asynkron klient — före/efter

Före (föråldrat):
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

## Fullständig synkron migrering — före/efter

Före (äldre — Azure OpenAI Chat Completions):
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

Efter (Responses API — Azure OpenAI v1-slutpunkt):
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

## Strömning (synkron)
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

## Strömning (asynkron)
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

## Strömning i webbappar — format från backend till frontend

När du migrerar en webbapp som strömmar SSE/JSONL till en frontend ändras **serialiseringsformatet i backend** Utforma det nya backend-utdataformatet så att frontendens befintliga åtkomstmönster bevaras och frontend inte behöver ändras.

**Före** — backend med Chat Completions serialiserade vanligtvis varje dels `choices[0]` dict:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
Frontend läser: `response.delta.content` (djup sökväg in i choice-objektet).

**Efter** — backend med Responses API skickar ett minimalt format som bevarar samma åtkomstsökväg för frontend:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
Frontend läser fortfarande `response.delta.content` — **inga ändringar behövs i frontend**.

> **Viktig insikt**: Strömningsformatet i Responses API (`event.type` + `event.delta`) skiljer sig i grunden från Chat Completions (`chunk.choices[0].delta.content`). Men kontraktet mellan backend och frontend är ditt att definiera. Utforma backend-utdata så att de motsvarar vad frontend redan förväntar sig.

## Sekvens för strömningshändelser

När `stream: true`skickar API:t händelser i den här ordningen:
1. `response.created` – svarobjekt initierat
2. `response.in_progress` – generering startad
3. `response.output_item.added` – utdataobjekt skapat
4. `response.content_part.added` – innehållsdel startad
5. `response.output_text.delta` – textbitar (flera, var och en har `delta: string`)
6. `response.output_text.done` – textgenerering avslutad
7. `response.content_part.done` – innehållsdel avslutad
8. `response.output_item.done` – utdataobjekt avslutat
9. `response.completed` – hela svaret klart

För grundläggande textströmning hanterar du bara `response.output_text.delta` (för textbitar) och `response.completed` (för avslut).

## Felhantering vid strömning i webbappar

Vid strömning i en webbapp omsluter du den asynkrona iterationen i `try/except` och skickar fel som JSON så att frontend kan visa dem på ett smidigt sätt (t.ex. hastighetsbegränsningar och tillfälliga fel):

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

> **Varför detta är viktigt**: Azure OpenAI returnerar `429 Too Many Requests` vid hastighetsbegränsning. Utan `try/except`dör strömningssvaret utan förvarning. Med det får frontend `{"error": "Too Many Requests"}` och kan visa en uppmaning om att försöka igen.

## Typer av strömningshändelser (Python SDK)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## Konversationsformat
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

## Felhantering för innehållsfilter

Feltextens struktur ändrades från Chat Completions till Responses API.

Före (Chat Completions):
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

Viktiga skillnader:
- `innererror` omslutningen är **borta** — information om innehållsfilter finns nu på toppnivån i `error.body`.
- `content_filter_result` (singulär) → `content_filters` (plural array) som innehåller `content_filter_results` (plural) i varje post.
- Varje post i `content_filters` innehåller `blocked`, `source_type`och `content_filter_results` med detaljer per kategori (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

Fullständig struktur för feltexten från Responses API:s innehållsfilter:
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

Om appen anropar Azure OpenAI REST direkt i stället för att använda SDK:t:

Före (Chat Completions):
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

> **Obs**: `output_text` är en bekvämlighetsegenskap i Python-SDK:ts `Response` objekt. Det råa REST JSON-svaret har inget fält på toppnivån `output_text` — texten finns i `output[0].content[0].text`.

## Konversation med flera turer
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

Konversation med flera turer och typat innehåll (uttrycklig `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### Konversation med flera turer via `previous_response_id` (alternativ)

I stället för att hantera konversationsarrayen själv kan du kedja svar
på serversidan med `previous_response_id`. API:t lagrar varje svar och
lägger automatiskt till tidigare turer först.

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

**När ska man använda vilket alternativ:**

| Tillvägagångssätt | Fördelar | Nackdelar |
|---|---|---|
| `input` array (manuell) | Full kontroll över historiken; går att korta ned/och sammanfatta; ingen lagring på serversidan behövs (`store=False`) | Mer kod; du hanterar arrayen |
| `previous_response_id` | Enklare kod; automatisk kedjning | Kräver `store=True` (standard); konversationen lagras på serversidan; historiken kan inte ändras mellan turer |

> **Migreringsanmärkning:** De flesta appar med Chat Completions hanterar redan sin egen meddelandearray, så en konvertering till `input` array är en mer direkt migrering i förhållandet 1:1. Använd `previous_response_id` för ny kod eller när du inte behöver ändra konversationshistoriken.

## O-seriens resonemangsmodeller (o1, o3-mini, o3, o4-mini)

Modeller i O-serien har unika parameterbegränsningar vid migrering till Responses API.

### Parametermappning för O-serien

| Chat Completions (O-serien) | Responses API | Kommentarer |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | Ange ett högt värde för (4096+) — resonemangstoken räknas in i gränsen |
| `reasoning_effort` | `reasoning.effort` | Behåll som det är om det finns (low/medium/high) |
| `temperature` | Ta bort eller ange `1` | O-serien accepterar endast `1` |
| `top_p` | Ta bort | Stöds inte i O-serien |
| `seed` | Ta bort | Stöds inte i Responses API |

### O-serien före/efter

Före (Chat Completions med O-serien):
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

> **Obs**: Modeller i O-serien kan buffra utdata medan de resonerar innan de skickar textdelta. Strömning fungerar fortfarande, men den första `response.output_text.delta` händelsen kan komma efter en längre fördröjning än med GPT-modeller.

## Åtkomst till resonemangstoken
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

> **Viktigt**: Använd `max_output_tokens=1000` (inte 50–200) för att ta hänsyn till resonemangsmodellernas interna resonemangsprocess. Modellen använder resonemangstoken internt innan den genererar det slutliga resultatet.

## Strukturerad utdata — JSON Schema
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

## Användning av verktyg

- Definiera funktioner i `tools` med det **platta formatet för Responses API** — `name`, `description`och `parameters` på toppnivån (inte nästlade under `function`).
- När modellen ber om att anropa ett verktyg kör du det i appen och inkluderar verktygsresultatet i nästa förfrågan som ett `function_call_output` objekt inom `input`.
- Håll scheman minimala; validera indata innan körning.
- När du använder `strict: true`måste alla egenskaper anges i `required` och `additionalProperties: false` är obligatoriskt.

> **⚠️ `pydantic_function_tool()` är inkompatibelt**: Hjälpfunktionen `openai.pydantic_function_tool()` genererar fortfarande det gamla nästlade formatet för Chat Completions (`{"type": "function", "function": {"name": ...}}`). Använd den inte med `responses.create()`. Definiera verktygsscheman manuellt eller skriv en omslagsfunktion som plattar ut utdataformatet.

### Format för verktygsdefinition

Responses API använder ett **platt** verktygsformat — `name`, `description`, `parameters` är nycklar på toppnivån (inte nästlade under `function`).

**Före (Chat Completions — nästlat):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**Efter (Responses API — platt):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

Fullständigt exempel:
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

Med `strict: true` (schemavalidering):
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

### Tur och retur för verktygsanrop (kör och returnera resultat)

När modellen begär ett verktygsanrop använder du `response.output` objekt + `function_call_output` — **inte** mönstret från Chat Completions `role: assistant` + `role: tool` .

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

### Exempel på verktygsanrop med few-shot

När du anger few-shot-exempel på verktygsanrop i `input`använder du `function_call` och `function_call_output` objekt. ID:n måste börja med `fc_`.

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

## Bildinmatning

Bildinnehållsobjekt ändrar typ från `image_url` till `input_image`, och URL:en ändras från ett nästlat objekt till en platt sträng.

### Bildinmatning — före (Chat Completions)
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

### Bildinmatning — efter (Responses API, URL)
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

### Bildinmatning — efter (Responses API, base64)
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

> **Viktiga ändringar**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (nästlat objekt) → `"image_url": "..."` (platt sträng — antingen HTTPS-URL eller `data:image/...;base64,...` data-URI), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) migrering

**Kontrollera först din MAF-version** — migreringen beror på om du använder MAF 1.0.0+ eller en beta före 1.0.0/rc-version.

Så här kontrollerar du: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

I MAF 1.0.0+ `OpenAIChatClient` **använder redan Responses API** — ingen migrering behövs.

Om kodbasen använder den äldre `OpenAIChatCompletionClient` (som använder `chat.completions.create`)ersätter du den med `OpenAIChatClient`:

Före:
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

### MAF före 1.0.0 (beta/rc-versioner)

I MAF-versioner före 1.0.0 `OpenAIChatClient` användes Chat Completions. Uppgradera till `agent-framework-openai>=1.0.0` där `OpenAIChatClient` använder Responses API som standard.

> **Obs**: MAF:s `Agent`, `MCPStreamableHTTPTool`och andra MAF-API:er förblir oförändrade — endast importen och instansieringen av klientklassen ändras.

## LangChain (`langchain-openai`) migrering

Lägg till `use_responses_api=True` i `ChatOpenAI()`. Uppdatera också åtkomsten till meddelandeinnehållet från `.content` till `.text`.

Före:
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

> **Viktiga ändringar**: (1) `use_responses_api=True` i konstruktorn, (2) `.content` → `.text` på svarsmeddelanden.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->