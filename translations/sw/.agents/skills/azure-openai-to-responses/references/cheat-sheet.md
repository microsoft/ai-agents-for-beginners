# Karatasi ya Marejeo ya Responses API (Python + Azure OpenAI)

> Vipande vyote vya msimbo hapa chini vinadhania kuwa `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` na `client` tayari vimeanzishwa (angalia usanidi wa mteja).

## Ombi la msingi
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## Usanidi wa mteja — EntraID (unaopendekezwa)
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

## Usanidi wa mteja — ufunguo wa API
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## Usanidi wa mteja asinkroni — EntraID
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

## Usanidi wa mteja asinkroni — EntraID wenye mpangaji aliyebainishwa wazi (wa wapangaji wengi)

Wakati rasilimali ya Azure OpenAI iko katika **mpangaji tofauti** na ule wa chaguomsingi, pitisha `tenant_id` waziwazi kwenye kitambulisho. Hili ni jambo la kawaida katika mazingira ya uendelezaji/na majaribio ambapo mpangaji wa nyumbani wa msanidi hutofautiana na mpangaji wa rasilimali.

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

## Uhamishaji wa mteja asinkroni — kabla/baada

Kabla (iliyopitwa na wakati):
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

Baada:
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

## Uhamishaji kamili wa usawazishaji — kabla/baada

Kabla (urithi — Azure OpenAI Chat Completions):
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

Baada (Responses API — endpoint ya Azure OpenAI v1):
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

## Utiririshaji (sawazishaji)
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

## Utiririshaji (asinkroni)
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

## Utiririshaji wa programu ya wavuti — muundo wa nyuma-mbele

Unapohamisha programu ya wavuti inayotiririsha SSE/JSONL hadi sehemu ya mbele, **muundo wa usanifu wa sehemu ya nyuma** hubadilika. Buni matokeo mapya ya sehemu ya nyuma ili yahifadhi njia za ufikiaji zilizopo za sehemu ya mbele, ili sehemu ya mbele isihitaji mabadiliko.

**Kabla** — sehemu ya nyuma ya Chat Completions kwa kawaida iliweka kila kipande katika muundo wa `choices[0]` dict:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
Sehemu ya mbele ilisoma: `response.delta.content` (njia ya kina ndani ya kitu cha choice).

**Baada** — sehemu ya nyuma ya Responses API hutoa muundo mdogo unaohifadhi njia ileile ya ufikiaji ya sehemu ya mbele:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
Sehemu ya mbele bado husoma `response.delta.content` — **hakuna mabadiliko ya sehemu ya mbele yanayohitajika**.

> **Jambo kuu**: Muundo wa utiririshaji wa Responses API (`event.type` + `event.delta`) ni tofauti kimsingi na Chat Completions (`chunk.choices[0].delta.content`). Hata hivyo, mkataba wako kati ya sehemu ya nyuma na ya mbele ni wako kuubainisha. Tengeneza matokeo ya sehemu ya nyuma ili yalingane na matarajio ya sehemu ya mbele yaliyopo.

## Mfuatano wa matukio ya utiririshaji

Wakati `stream: true`, API hutoa matukio kwa mpangilio huu:
1. `response.created` – kitu cha response kimeanzishwa
2. `response.in_progress` – uzalishaji umeanza
3. `response.output_item.added` – kipengee cha matokeo kimeundwa
4. `response.content_part.added` – sehemu ya maudhui imeanza
5. `response.output_text.delta` – vipande vya maandishi (vingi, kila kimoja kina `delta: string`)
6. `response.output_text.done` – uzalishaji wa maandishi umekamilika
7. `response.content_part.done` – sehemu ya maudhui imekamilika
8. `response.output_item.done` – kipengee cha matokeo kimekamilika
9. `response.completed` – response nzima imekamilika

Kwa utiririshaji wa maandishi wa msingi, shughulikia tu `response.output_text.delta` (kwa vipande vya maandishi) na `response.completed` (kwa ukamilishaji).

## Kushughulikia hitilafu za utiririshaji katika programu za wavuti

Unapotiririsha katika programu ya wavuti, funga marudio asinkroni ndani ya `try/except` na utoe hitilafu kama JSON ili sehemu ya mbele iweze kuzionyesha kwa njia inayoeleweka (kwa mfano, vikomo vya kiwango na hitilafu za muda mfupi):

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

> **Kwa nini hili ni muhimu**: Azure OpenAI hurejesha `429 Too Many Requests` wakati wa kuweka kikomo cha kiwango. Bila `try/except`, response ya utiririshaji hukatika kimyakimya. Ikiwepo, sehemu ya mbele hupokea `{"error": "Too Many Requests"}` na inaweza kuonyesha ombi la kujaribu tena.

## Aina za matukio ya utiririshaji (SDK ya Python)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## Muundo wa mazungumzo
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

## Kushughulikia hitilafu za kichujio cha maudhui

Muundo wa sehemu ya hitilafu ulibadilika kutoka Chat Completions hadi Responses API.

Kabla (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Baada (Responses API):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Tofauti kuu:
- `innererror` kifungashio **kimeondolewa** — maelezo ya kichujio cha maudhui sasa yako kwenye kiwango cha juu cha `error.body`.
- `content_filter_result` (umoja) → `content_filters` (orodha ya wingi) iliyo na `content_filter_results` (wingi) ndani ya kila ingizo.
- Kila ingizo katika `content_filters` lina `blocked`, `source_type`, na `content_filter_results` pamoja na maelezo ya kila kategoria (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

Muundo kamili wa sehemu ya hitilafu ya kichujio cha maudhui cha Responses API:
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

## Uhamishaji wa HTTP ghafi (requests/httpx)

Ikiwa programu inapiga REST ya Azure OpenAI moja kwa moja badala ya kutumia SDK:

Kabla (Chat Completions):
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

Baada (Responses API):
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

> **Kumbuka**: `output_text` ni sifa ya kurahisisha inayopatikana kwenye kitu cha `Response` cha SDK ya Python. Jibu ghafi la REST JSON halina sehemu ya kiwango cha juu ya `output_text` — maandishi yako kwenye `output[0].content[0].text`.

## Mazungumzo ya zamu nyingi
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

Mazungumzo ya zamu nyingi yenye aina ya maudhui (wazi `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### Mazungumzo ya zamu nyingi kupitia `previous_response_id` (mbadala)

Badala ya kusimamia mwenyewe safu ya mazungumzo, unaweza kuunganisha majibu
upande wa seva kwa kutumia `previous_response_id`. API huhifadhi kila jibu na
huongeza zamu zilizotangulia kiotomatiki mwanzoni.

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

**Ni ipi itumike lini:**

| Mbinu | Faida | Hasara |
|---|---|---|
| `input` safu (ya mwongozo) | Udhibiti kamili wa historia; unaweza kuipunguza/au kuifupisha; hakuna haja ya hifadhi upande wa seva (`store=False`) | Msimbo zaidi; unasimamia safu mwenyewe |
| `previous_response_id` | Msimbo rahisi zaidi; uunganishaji wa kiotomatiki | Inahitaji `store=True` (chaguomsingi); mazungumzo huhifadhiwa upande wa seva; historia haiwezi kurekebishwa kati ya zamu |

> **Dokezo la uhamishaji:** Programu nyingi za Chat Completions tayari husimamia safu yao ya ujumbe, kwa hiyo kubadilisha hadi `input` safu ni uhamishaji wa moja kwa moja zaidi wa 1:1. Tumia `previous_response_id` kwa msimbo mpya au unapohitaji kutobadilisha historia ya mazungumzo.

## Miundo ya hoja ya mfululizo wa O (o1, o3-mini, o3, o4-mini)

Miundo ya mfululizo wa O ina vikwazo vya kipekee vya vigezo inapohamishiwa kwenye Responses API.

### Ulinganifu wa vigezo vya mfululizo wa O

| Chat Completions (mfululizo wa O) | Responses API | Maelezo |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | Weka thamani ya juu (4096+) — tokeni za hoja huhesabiwa katika kikomo |
| `reasoning_effort` | `reasoning.effort` | Iache kama ilivyo ikiwa ipo (chini/wastani/juu) |
| `temperature` | Ondoa au weka kuwa `1` | Mfululizo wa O hukubali tu `1` |
| `top_p` | Ondoa | Haitumiki kwenye mfululizo wa O |
| `seed` | Ondoa | Haitumiki katika Responses API |

### Mfululizo wa O — kabla/baada

Kabla (Chat Completions yenye mfululizo wa O):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

Baada (Responses API):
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

> **Kumbuka**: Miundo ya mfululizo wa O inaweza kuhifadhi matokeo kwa muda inapofanya hoja kabla ya kutoa tofauti za maandishi. Utiririshaji bado hufanya kazi, lakini tukio la kwanza la `response.output_text.delta` huenda likawasili kwa kuchelewa zaidi kuliko kwa miundo ya GPT.

## Kufikia tokeni za hoja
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

> **Muhimu**: Tumia `max_output_tokens=1000` (si 50–200) ili kuzingatia mchakato wa ndani wa hoja wa miundo ya hoja. Muundo hutumia tokeni za hoja ndani kabla ya kutoa matokeo ya mwisho.

## Matokeo yenye muundo — JSON Schema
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

## Matumizi ya zana

- Bainisha vitendaji katika `tools` kwa kutumia muundo **tambazwa wa Responses API** — `name`, `description`, na `parameters` katika kiwango cha juu (bila kuviweka chini ya `function`).
- Muundo unapoomba kuita zana, litekeleze katika programu yako na ujumuishe matokeo ya zana katika ombi linalofuata kama kipengee cha `function_call_output` ndani ya `input`.
- Weka schema kuwa ndogo; thibitisha ingizo kabla ya kulitekeleza.
- Unapotumia `strict: true`, sifa zote lazima ziorodheshwe katika `required` na `additionalProperties: false` ni la lazima.

> **⚠️ `pydantic_function_tool()` halioani**: Kisadiaji cha `openai.pydantic_function_tool()` bado huzalisha muundo wa zamani uliopachikwa wa Chat Completions (`{"type": "function", "function": {"name": ...}}`). Usikitumie pamoja na `responses.create()`. Bainisha schema za zana mwenyewe au andika kifungashio cha kusawazisha matokeo.

### Muundo wa ufafanuzi wa zana

Responses API hutumia muundo wa zana **uliotandazwa** — `name`, `description`, `parameters` ndizo funguo za kiwango cha juu (bila kupachikwa chini ya `function`).

**Kabla (Chat Completions — iliyopachikwa):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**Baada (Responses API — iliyotandazwa):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

Mfano kamili:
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

Kwa kutumia `strict: true` (utekelezaji wa schema):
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

### Mzunguko wa kwenda na kurudi wa mwito wa zana (tekeleza na urejeshe matokeo)

Muundo unapoomba mwito wa zana, tumia `response.output` vipengee vya `function_call_output` — **badala ya** muundo wa Chat Completions `role: assistant` + `role: tool` .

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

### Mifano ya mwito wa zana ya few-shot

Unapotoa mifano ya few-shot ya miito ya zana katika `input`, tumia `function_call` na `function_call_output` vipengee. Vitambulisho lazima vianze na `fc_`.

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

## Ingizo la picha

Aina ya vipengee vya maudhui ya picha hubadilika kutoka `image_url` hadi `input_image`, na URL hubadilika kutoka kitu kilichopachikwa hadi mfuatano tambarare.

### Ingizo la picha — kabla (Chat Completions)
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

### Ingizo la picha — baada (Responses API, URL)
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

### Ingizo la picha — baada (Responses API, base64)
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

> **Mabadiliko muhimu**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (kitu kilichopachikwa) → `"image_url": "..."` (mfuatano tambarare — URL ya HTTPS au `data:image/...;base64,...` URI ya data), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) uhamishaji

**Kwanza angalia toleo lako la MAF** — uhamishaji hutegemea kama unatumia MAF 1.0.0+ au toleo la awali la beta ya 1.0.0/au rc.

Ili kuangalia: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

Katika MAF 1.0.0+, `OpenAIChatClient` **tayari hutumia Responses API** — hakuna uhamishaji unaohitajika.

Ikiwa msimbo unatumia ya urithi `OpenAIChatCompletionClient` (inayotumia `chat.completions.create`), ibadilishe na `OpenAIChatClient`:

Kabla:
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

Baada:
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

### MAF ya kabla ya 1.0.0 (matoleo ya beta/na rc)

Katika MAF ya kabla ya 1.0.0, `OpenAIChatClient` ilitumia Chat Completions. Boresha hadi `agent-framework-openai>=1.0.0` ambapo `OpenAIChatClient` hutumia Responses API kwa chaguomsingi.

> **Kumbuka**: The `Agent`, `MCPStreamableHTTPTool`, pamoja na API nyingine za MAF, hazibadiliki — ni uingizaji na uanzishaji wa darasa la mteja pekee unaobadilika.

## LangChain (`langchain-openai`) uhamishaji

Ongeza `use_responses_api=True` kwenye `ChatOpenAI()`. Pia sasisha ufikiaji wa maudhui ya ujumbe kutoka `.content` hadi `.text`.

Kabla:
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

Baada:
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

> **Mabadiliko muhimu**: (1) `use_responses_api=True` katika kijenzi, (2) `.content` → `.text` kwenye ujumbe wa response.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->