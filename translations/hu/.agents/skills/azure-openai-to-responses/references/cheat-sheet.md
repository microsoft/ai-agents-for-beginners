# Responses API gyorstalpaló (Python + Azure OpenAI)

> Az alábbi kódrészletek mind abból indulnak ki, hogy `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` és `client` már inicializálva van (lásd az ügyfél beállítását).

## Alapkérés
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## Ügyfél beállítása — EntraID (ajánlott)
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

## Ügyfél beállítása — API-kulcs
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## Aszinkron ügyfél beállítása — EntraID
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

## Aszinkron ügyfél beállítása — explicit bérlővel (több-bérlős)

Ha az Azure OpenAI-erőforrás **eltérő bérlőben** van, mint az alapértelmezett, add át `tenant_id` explicit módon a hitelesítő adatnak. Ez gyakori fejlesztési/és tesztelési esetekben, amikor a fejlesztő saját kezdő bérlője eltér az erőforrás bérlőjétől.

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

## Aszinkron ügyfél migrálása — előtte/utána

Előtte (elavult):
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

Utána:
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

## Teljes szinkron migrálás — előtte/utána

Előtte (régi — Azure OpenAI Chat Completions):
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

Utána (Responses API — Azure OpenAI v1 végpont):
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

## Adatfolyam (szinkron)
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

## Adatfolyam (aszinkron)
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

## Webalkalmazás adatfolyam-kezelése — backendtől a frontendig

Ha olyan webalkalmazást migrálsz, amely SSE/JSONL-adatfolyamot küld a frontendnek, a **backend szerializálási formátuma** megváltozik. Az új backend kimenetét úgy tervezd meg, hogy megőrizze a frontend meglévő hozzáférési mintáit, így a frontendhez nem kell hozzányúlni.

**Előtte** — a Chat Completions backendje jellemzően az egyes részek `choices[0]` dict-jét szerializálta:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
Frontend olvasása: `response.delta.content` (mély elérési út a choice objektumon belül).

**Utána** — a Responses API backendje minimális alakot ad ki, amely megőrzi ugyanazt a frontend-elérési utat:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
A frontend továbbra is ezt olvassa: `response.delta.content` — **nincs szükség frontendmódosításra**.

> **Lényeg**: A Responses API adatfolyamának alakja (`event.type` + `event.delta`) alapvetően különbözik a Chat Completionsétől (`chunk.choices[0].delta.content`). A backend és a frontend közötti szerződést azonban te határozod meg. A backend kimenetét igazítsd ahhoz, amit a frontend már elvár.

## Adatfolyam-események sorrendje

Amikor `stream: true`, az API az alábbi sorrendben bocsát ki eseményeket:
1. `response.created` – válaszobjektum inicializálva
2. `response.in_progress` – generálás elindult
3. `response.output_item.added` – kimeneti elem létrejött
4. `response.content_part.added` – tartalomrész elkezdődött
5. `response.output_text.delta` – szövegrészletek (több is lehet, mindegyik rendelkezik ezzel: `delta: string`)
6. `response.output_text.done` – szöveggenerálás befejeződött
7. `response.content_part.done` – tartalomrész befejeződött
8. `response.output_item.done` – kimeneti elem befejeződött
9. `response.completed` – teljes válasz elkészült

Alapvető szövegstreameléshez csak ezt kell kezelni: `response.output_text.delta` (a szövegrészletekhez) és ezt `response.completed` (a befejezéshez).

## Adatfolyam-hibák kezelése webalkalmazásokban

Ha egy webalkalmazásban adatfolyamot dolgozol fel, csomagold az aszinkron iterációt ebbe: `try/except` és a hibákat JSON-ként add vissza, hogy a frontend megfelelően megjeleníthesse őket (például sebességkorlátozások, átmeneti hibák):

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

> **Miért fontos ez**: Az Azure OpenAI ezt adja vissza: `429 Too Many Requests` sebességkorlátozás esetén. A(z) `try/except`nélkül az adatfolyam-válasz észrevétlenül megszakad. Ezzel a frontend megkapja a(z) `{"error": "Too Many Requests"}` elemet, és újrapróbálkozási lehetőséget jeleníthet meg.

## Adatfolyam-eseménytípusok (Python SDK)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## Beszélgetés formátuma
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

## Tartalomszűrő-hibák kezelése

A hibatörzs szerkezete megváltozott a Chat Completionsről a Responses API-ra való áttéréskor.

Előtte (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Utána (Responses API):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Fő különbségek:
- `innererror` A wrapper **megszűnt** — a tartalomszűrő részletei most a(z) `error.body`.
- `content_filter_result` (egyes) → `content_filters` (tömbben vannak) értékeket tartalmazó `content_filter_results` (többes) minden egyes elemében.
- A(z) `content_filters` minden bejegyzése tartalmazza a(z) `blocked`, `source_type`és `content_filter_results` kategóriánkénti részleteket tartalmaz (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

A Responses API tartalomszűrő-hibájának teljes törzsalakja:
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

## Nyers HTTP-migrálás (requests/httpx)

Ha az alkalmazás az SDK helyett közvetlenül hívja az Azure OpenAI REST API-t:

Előtte (Chat Completions):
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

Utána (Responses API):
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

> **Megjegyzés**: `output_text` a Python SDK `Response` objektumának kényelmi tulajdonsága. A nyers REST JSON-válasz legfelső szintjén nincs `output_text` mező — a szöveg itt található: `output[0].content[0].text`.

## Többfordulós beszélgetés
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

Tartalomtípusos többfordulós (explicit `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### Többfordulós a(z) `previous_response_id` (alternatíva)

Ahelyett, hogy magad kezelnéd a beszélgetéstömböt, a válaszokat láncolhatod
szerveroldalon, a(z) `previous_response_id`használatával. Az API minden választ tárol, és
automatikusan hozzáfűzi a korábbi fordulókat.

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

**Melyiket mikor használjuk:**

| Megközelítés | Előnyök | Hátrányok |
|---|---|---|
| `input` tömb (kézi) | Teljes irányítás az előzmények felett; csonkolható/összefoglalható; nincs szükség szerveroldali tárolásra (`store=False`) | Több kód; neked kell kezelned a tömböt |
| `previous_response_id` | Egyszerűbb kód; automatikus láncolás | Szükséges `store=True` (alapértelmezett); a beszélgetés szerveroldalon tárolódik; a fordulók között nem módosítható az előzmény |

> **Migrációs megjegyzés:** A legtöbb Chat Completions-alkalmazás már saját üzenettömböt kezel, ezért a(z) `input` tömbre való átalakítás közvetlenebb, 1:1 arányú migráció. Új kódhoz vagy akkor használd a(z) `previous_response_id` megoldást, ha nincs szükséged a beszélgetési előzmények módosítására.

## O-sorozatú következtető modellek (o1, o3-mini, o3, o4-mini)

Az O-sorozatú modellek paramétereihez egyedi korlátozások tartoznak a Responses API-ra való migráláskor.

### Paraméterek megfeleltetése az O-sorozatnál

| Chat Completions (O-sorozat) | Responses API | Megjegyzések |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | Állítsd magasra (4096+) — a következtetési tokenek beleszámítanak a korlátba |
| `reasoning_effort` | `reasoning.effort` | Ha szerepel, hagyd változatlanul (alacsony/közepes/magas) |
| `temperature` | Távolítsd el, vagy állítsd erre: `1` | Az O-sorozat csak ezt fogadja el: `1` |
| `top_p` | Távolítsd el | Az O-sorozat nem támogatja |
| `seed` | Távolítsd el | A Responses API nem támogatja |

### O-sorozat előtte/utána

Előtte (Chat Completions O-sorozatú modellekkel):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

Utána (Responses API):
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

> **Megjegyzés**: Az O-sorozatú modellek a következtetés közben pufferelhetik a kimenetet, mielőtt szövegdelta-részleteket bocsátanának ki. Az adatfolyam működik, de az első `response.output_text.delta` esemény a GPT-modellekhez képest hosszabb késéssel érkezhet.

## Következtetési tokenek elérése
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

> **Fontos**: Használj `max_output_tokens=1000` (ne 50–200-at) a következtető modellek belső következtetési folyamatának figyelembevételéhez. A modell a végső kimenet létrehozása előtt belsőleg következtetési tokeneket használ.

## Strukturált kimenet — JSON Schema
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

## Eszközhasználat

- Függvények definiálása itt: `tools` a(z) **lapos Responses API-formátummal** — `name`, `description`és `parameters` legfelső szinten (nem a(z) alá beágyazva `function`).
- Amikor a modell eszköz meghívását kéri, hajtsd végre az alkalmazásodban, és a következő kérésben add meg az eszköz eredményét `function_call_output` elemként a(z) `input`.
- A sémák legyenek minimálisak; a bemeneteket végrehajtás előtt ellenőrizd.
- A(z) `strict: true`használatakor minden tulajdonságot fel kell sorolni a(z) `required` és `additionalProperties: false` kötelező.

> **⚠️ `pydantic_function_tool()` nem kompatibilis**: A(z) `openai.pydantic_function_tool()` helper továbbra is a régi, beágyazott Chat Completions-formátumot állítja elő (`{"type": "function", "function": {"name": ...}}`). Ne használd a(z) `responses.create()`-val. Definiáld kézzel az eszközsémákat, vagy írj wrappert a kimenet kilapításához.

### Eszközdefiníció formátuma

A Responses API **lapos** eszközformátumot használ — `name`, `description`, `parameters` legfelső szintű kulcsok (nem a(z) alá beágyazva `function`).

**Előtte (Chat Completions — beágyazott):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**Utána (Responses API — lapos):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

Teljes példa:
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

A(z) `strict: true` (sémakényszerítés mellett):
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

### Eszközhívás oda-vissza (végrehajtás és eredmény visszaadása)

Amikor a modell eszközhívást kér, használd a(z) `response.output` elemeket és a(z) `function_call_output` — **helyett** a Chat Completions `role: assistant` + `role: tool` mintát.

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

### Few-shot eszközhívási példák

Amikor few-shot eszközhívási példákat adsz meg a(z) `input`használatával, alkalmazd a(z) `function_call` és a(z) `function_call_output` elemeket. Az azonosítóknak ezzel kell kezdődniük: `fc_`.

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

## Képbemenet

A képtartalmi elemek típusa erről változik: `image_url` erre: `input_image`, az URL pedig beágyazott objektum helyett egyszerű karakterlánc lesz.

### Képbemenet — előtte (Chat Completions)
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

### Képbemenet — utána (Responses API, URL)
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

### Képbemenet — utána (Responses API, base64)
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

> **Főbb változások**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (beágyazott objektum) → `"image_url": "..."` (egyszerű karakterlánc — HTTPS URL vagy `data:image/...;base64,...` data URI), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) migráció

**Először ellenőrizd a MAF verzióját** — a migráció attól függ, hogy MAF 1.0.0+ vagy 1.0.0 előtti béta verziót használsz-e/rc.

Ellenőrzés: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

A MAF 1.0.0+-ban a(z) `OpenAIChatClient` **már a Responses API-t használja** — nincs szükség migrációra.

Ha a kódbázis a régi `OpenAIChatCompletionClient` (megoldást használja, amely a(z) `chat.completions.create`)-t használja, cseréld le erre: `OpenAIChatClient`:

Előtte:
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

Utána:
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

### MAF 1.0.0 előtti (béta/rc-kiadások)

Az 1.0.0 előtti MAF-ban a(z) `OpenAIChatClient` a Chat Completions-t használta. Frissíts erre: `agent-framework-openai>=1.0.0` , amely `OpenAIChatClient` alapértelmezés szerint a Responses API-t használja.

> **Megjegyzés**: A(z) `Agent`, `MCPStreamableHTTPTool`és a MAF többi API-ja változatlan marad — csak az ügyfélosztály importja és példányosítása változik.

## LangChain (`langchain-openai`) migráció

Add hozzá a(z) `use_responses_api=True` -t a(z) `ChatOpenAI()`-hoz. Frissítsd az üzenettartalom elérését is erről: `.content` erre: `.text`.

Előtte:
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

Utána:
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

> **Főbb változások**: (1) `use_responses_api=True` a konstruktorban, (2) `.content` → `.text` a válaszüzeneteken.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->