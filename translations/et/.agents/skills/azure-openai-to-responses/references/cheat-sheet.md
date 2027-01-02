# Responses API spikker (Python + Azure OpenAI)

> Kõik allolevad koodinäited eeldavad, et `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` ja `client` on juba lähtestatud (vt kliendi seadistamist).

## Põhipäring
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## Kliendi seadistamine — EntraID (soovitatav)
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

## Kliendi seadistamine — API-võti
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## Asünkroonse kliendi seadistamine — EntraID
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

## Asünkroonse kliendi seadistamine — selgesõnalise tenant'iga EntraID (mitme tenant'iga)

Kui Azure OpenAI ressurss asub **teises tenant'is** kui vaikimisi tenant, edastage `tenant_id` mandaadile selgesõnaliselt. See on arenduses tavaline/testjuhtumites, kus arendaja kodurentnik erineb ressursi rentnikust.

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

## Asünkroonse kliendi migreerimine — enne/pärast

Enne (aegunud):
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

Pärast:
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

## Täielik sünkroonse kliendi migreerimine — enne/pärast

Enne (pärandvariant — Azure OpenAI Chat Completions):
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

Pärast (Responses API — Azure OpenAI v1 lõpp-punkt):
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

## Voogedastus (sünkroonne)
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

## Voogedastus (asünkroonne)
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

## Veebirakenduse voogedastus — taustaprogrammist kasutajaliidesesse edastatav vorming

SSE-voogedastusega veebirakenduse migreerimisel/JSONL-i kasutavasse kasutajaliidesesse muutub **taustaprogrammi serialiseerimisvorming** Kujunda uus taustaprogrammi väljund nii, et kasutajaliidese olemasolevad juurdepääsumustrid säiliksid ega vajaks muudatusi.

**Enne** — Chat Completionsi taustaprogramm serialiseeris tavaliselt iga tüki `choices[0]` dict-vormingus:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
Kasutajaliides luges: `response.delta.content` (valikuobjekti sügavalt pesastatud teed).

**Pärast** — Responses API taustaprogramm väljastab minimaalse kuju, mis säilitab sama juurdepääsutee kasutajaliideses:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
Kasutajaliides loeb endiselt `response.delta.content` — **kasutajaliidest pole vaja muuta**.

> **Põhijäreldus**: Responses API voogedastusvorming (`event.type` + `event.delta`) erineb põhimõtteliselt Chat Completionsi omast (`chunk.choices[0].delta.content`). Kuid taustaprogrammi ja kasutajaliidese vaheline leping on sinu määrata. Kujunda taustaprogrammi väljund vastama sellele, mida kasutajaliides juba ootab.

## Voogedastuse sündmuste jada

Kui `stream: true`, väljastab API sündmused järgmises järjekorras:
1. `response.created` – vastuseobjekti lähtestamine
2. `response.in_progress` – genereerimise alustamine
3. `response.output_item.added` – väljundüksuse loomine
4. `response.content_part.added` – sisuosa alustamine
5. `response.output_text.delta` – tekstijupid (mitu tükki, igaühel on `delta: string`)
6. `response.output_text.done` – teksti genereerimise lõpetamine
7. `response.content_part.done` – sisuosa lõpetamine
8. `response.output_item.done` – väljundüksuse lõpetamine
9. `response.completed` – kogu vastuse lõpetamine

Lihtsa tekstivoo korral käsitle ainult `response.output_text.delta` (tekstijuppide jaoks) ja `response.completed` (lõpetamise jaoks).

## Voogedastuse tõrgete käsitlemine veebirakendustes

Veebirakenduses voogedastamisel ümbritse asünkroonne iteratsioon käsuga `try/except` ja väljasta vead JSON-ina, et kasutajaliides saaks neid viisakalt kuvada (nt kiirusepiirangud, ajutised tõrked):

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

> **Miks see oluline on**: Azure OpenAI tagastab `429 Too Many Requests` kiirusepiirangu korral. Ilma `try/except`-ta katkeb voogedastusvastus vaikselt. Selle olemasolul saab kasutajaliides `{"error": "Too Many Requests"}` ja saab kuvada korduskatse viiba.

## Voogedastuse sündmuste tüübid (Pythoni SDK)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## Vestluse vorming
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

## Sisufiltri tõrgete käsitlemine

Veateksti struktuur muutus Chat Completionsilt Responses API-le üleminekul.

Enne (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Pärast (Responses API):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Peamised erinevused:
- `innererror` ümbris on **eemaldatud** — sisufiltri üksikasjad asuvad nüüd `error.body`.
- `content_filter_result` (ainsuses) → `content_filters` (mitmuses massiivi kujul) mis sisaldab `content_filter_results` (mitmust) iga kirje sees.
- Iga kirje `content_filters` sisaldab `blocked`, `source_type`ja `content_filter_results` kategooriapõhiseid üksikasju (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

Responses API täielik sisufiltri veateksti kuju:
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

## Toore HTTP-päringu migreerimine (requests/httpx)

Kui rakendus kutsub Azure OpenAI REST-teenust otse, mitte SDK kaudu:

Enne (Chat Completions):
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

Pärast (Responses API):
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

> **Märkus**: `output_text` on Pythoni SDK `Response` objekti mugavusomadus. Toores REST-i JSON-vastus ei sisalda tipptasemel välja `output_text` — tekst asub väljal `output[0].content[0].text`.

## Mitme vooruga vestlus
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

Mitme vooruga vestlus, kus sisu on tüübistatud (selgesõnaline `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### Mitme vooruga vestlus, kasutades `previous_response_id` (alternatiiv)

Vestlusmassiivi ise haldamise asemel saad vastuseid aheldada
serveri poolel, kasutades `previous_response_id`. API salvestab iga vastuse ja
lisab eelmised voorud automaatselt ette.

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

**Millist varianti kasutada:**

| Lähenemine | Eelised | Puudused |
|---|---|---|
| `input` massiiv (käsitsi) | Täielik kontroll ajaloo üle; seda saab kärpida/või kokku võtta; serveripoolset salvestust pole vaja (`store=False`) | Rohkem koodi; haldad massiivi ise |
| `previous_response_id` | Lihtsam kood; automaatne aheldamine | Nõuab `store=True` (vaikimisi); vestlus salvestatakse serveris; voorudevahelist ajalugu muuta ei saa |

> **Märkus migreerimise kohta:** Enamik Chat Completionsi rakendusi haldab juba ise sõnumimassiivi, seega on teisendamine `input` massiiviks otsesem üks-ühele migreerimine. Kasuta `previous_response_id` uue koodi korral või siis, kui vestlusajaloo muutmine pole vajalik.

## O-seeria arutlusmudelid (o1, o3-mini, o3, o4-mini)

O-seeria mudelitel on Responses API-le üleminekul parameetritele ainulaadsed piirangud.

### O-seeria parameetrite vastendus

| Chat Completions (O-seeria) | Responses API | Märkused |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | Määra väärtuseks suur (4096+) — arutlustokenid lähevad piirangu arvestusse |
| `reasoning_effort` | `reasoning.effort` | Jäta olemasolul muutmata (madal/keskmine/kõrge) |
| `temperature` | Eemalda või määra väärtuseks `1` | O-seeria aktsepteerib ainult `1` |
| `top_p` | Eemalda | O-seerias ei toetata |
| `seed` | Eemalda | Responses API-s ei toetata |

### O-seeria enne/pärast

Enne (Chat Completions O-seeria mudeliga):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

Pärast (Responses API):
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

> **Märkus**: O-seeria mudelid võivad arutlemise ajal väljundi puhverdada, enne kui tekstidelta-sündmused väljastatakse. Voogedastus töötab endiselt, kuid esimene `response.output_text.delta` sündmus võib saabuda GPT-mudelitega võrreldes suurema viivitusega.

## Arutlustokenitele juurdepääs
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

> **Oluline**: Kasuta `max_output_tokens=1000` (mitte 50–200) et arvestada arutlusmudelite sisemise arutlusprotsessiga. Mudel kasutab enne lõpliku väljundi loomist sisemiselt arutlustokeneid.

## Struktureeritud väljund — JSON Schema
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

## Tööriistade kasutamine

- Määra funktsioonid `tools` koos **lameda Responses API vorminguga** — `name`, `description`, ja `parameters` tipptasemel (mitte pesastatuna alla `function`).
- Kui mudel palub tööriista kutsuda, käivita see rakenduses ja lisa tööriista tulemus järgmisesse päringusse kui `function_call_output` üksus jaotises `input`.
- Hoia skeemid minimaalsena; valideeri sisendid enne käivitamist.
- Kui kasutad `strict: true`, tuleb kõik omadused loetleda jaotises `required` ja `additionalProperties: false` on kohustuslik.

> **⚠️ `pydantic_function_tool()` ei ühildu**: Pythoni `openai.pydantic_function_tool()` abifunktsioon loob endiselt vana Chat Completionsi pesastatud vormingu (`{"type": "function", "function": {"name": ...}}`). Ära kasuta seda koos `responses.create()`-ga. Määra tööriistaskeemid käsitsi või kirjuta väljundi tasandamiseks ümbris.

### Tööriista määratluse vorming

Responses API kasutab **lamedat** tööriistavormingut — `name`, `description`, `parameters` on tipptasemel võtmed (mitte pesastatuna alla `function`).

**Enne (Chat Completions — pesastatud):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**Pärast (Responses API — lame):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

Täielik näide:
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

Kasutades `strict: true` (skeemi jõustamist):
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

### Tööriistakutse edasi-tagasi tsükkel (käivita ja tagasta tulemused)

Kui mudel taotleb tööriistakutset, kasuta `response.output` üksusi koos `function_call_output` — **mitte** Chat Completionsi `role: assistant` + `role: tool` mustriga.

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

### Few-shot-tööriistakutse näited

Kui esitad tööriistakutsete few-shot-näiteid `input`, kasuta `function_call` ja `function_call_output` üksusi. ID-d peavad algama väärtusega `fc_`.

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

## Pildi sisend

Pildi sisuüksuste tüüp muutub väärtuselt `image_url` väärtusele `input_image`, ja URL muutub pesastatud objektist lihttekstiliseks stringiks.

### Pildi sisend — enne (Chat Completions)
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

### Pildi sisend — pärast (Responses API, URL)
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

### Pildi sisend — pärast (Responses API, base64)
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

> **Peamised muudatused**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (pesastatud objekt) → `"image_url": "..."` (lihttekstiline string — kas HTTPS-i URL või `data:image/...;base64,...` andme-URI), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) migraator

**Kontrolli esmalt oma MAF-i versiooni** — migreerimine sõltub sellest, kas kasutad MAF-i versiooni 1.0.0 või uuemat või 1.0.0-eelset beetaversiooni/rc-versiooni.

Kontrollimiseks: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0 või uuem (agent-framework-openai >= 1.0.0)

MAF-i versioonis 1.0.0 või uuemas `OpenAIChatClient` **kasutab juba Responses API-t** — migreerimine pole vajalik.

Kui koodibaasis kasutatakse pärandvarianti `OpenAIChatCompletionClient` (mis kasutab `chat.completions.create`), asenda see versiooniga `OpenAIChatClient`:

Enne:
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

Pärast:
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

### MAF enne versiooni 1.0.0 (beeta-/rc-väljalasked)

MAF-i versioonides enne 1.0.0 `OpenAIChatClient` kasutati Chat Completionsi. Uuenda versioonile `agent-framework-openai>=1.0.0` kus `OpenAIChatClient` kasutab vaikimisi Responses API-t.

> **Märkus**: ja `Agent`, `MCPStreamableHTTPTool`ning muud MAF-i API-d jäävad muutmata — muutuvad ainult kliendiklassi importimine ja eksemplari loomine.

## LangChain (`langchain-openai`) migraator

Lisa `use_responses_api=True` -le `ChatOpenAI()`. Muuda ka sõnumi sisu lugemine kujult `.content` kujule `.text`.

Enne:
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

Pärast:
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

> **Peamised muudatused**: (1) `use_responses_api=True` konstruktori argumendina, (2) `.content` → `.text` vastuse sõnumites.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->