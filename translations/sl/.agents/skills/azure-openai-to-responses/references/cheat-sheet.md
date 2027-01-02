# Plonk listek za Responses API (Python + Azure OpenAI)

> Vsi spodnji izseki predpostavljajo `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` in `client` je že inicializiran (glejte nastavitev odjemalca).

## Osnovna zahteva
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## Nastavitev odjemalca — EntraID (priporočeno)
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

## Nastavitev odjemalca — ključ API-ja
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## Nastavitev asinhronega odjemalca — EntraID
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

## Nastavitev asinhronega odjemalca — EntraID z izrecno določenim najemnikom (z več najemniki)

Ko je vir Azure OpenAI v **drugem najemniku** kot privzetem, poverilnici posredujte `tenant_id` izrecno. To je pogosto v razvojnih/in testnih scenarijih, kjer se domači najemnik razvijalca razlikuje od najemnika vira.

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

## Selitev asinhronega odjemalca — prej/potem

Prej (opuščeno):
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

Potem:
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

## Celovita sinhrona selitev — prej/potem

Prej (zastarelo — Azure OpenAI Chat Completions):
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

Potem (Responses API — končna točka Azure OpenAI v1):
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

## Pretakanje (sinhrono)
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

## Pretakanje (asinhrono)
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

## Pretakanje v spletni aplikaciji — oblika od zaledja do čelnega dela

Pri selitvi spletne aplikacije, ki pretaka SSE/JSONL v čelni del, se **oblika serializacije zaledja** spremeni. Novo obliko izhoda zaledja zasnujte tako, da ohrani obstoječe načine dostopa čelnega dela, da spremembe na čelnem delu ne bodo potrebne.

**Prej** — zaledje Chat Completions je običajno serializiralo vsak kos kot `choices[0]` slovar:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
Čelni del bere: `response.delta.content` (globoko pot v objektu izbire).

**Potem** — zaledje Responses API oddaja minimalno obliko, ki ohranja isto pot dostopa čelnega dela:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
Čelni del še vedno bere `response.delta.content` — **spremembe čelnega dela niso potrebne**.

> **Ključna ugotovitev**: oblika pretakanja Responses API (`event.type` + `event.delta`) se bistveno razlikuje od Chat Completions (`chunk.choices[0].delta.content`). Toda pogodbo med zaledjem in čelnim delom določite sami. Obliko izhoda zaledja prilagodite temu, kar čelni del že pričakuje.

## Zaporedje dogodkov pri pretakanju

Ko `stream: true`, API oddaja dogodke v tem vrstnem redu:
1. `response.created` – inicializiran je objekt odziva
2. `response.in_progress` – generiranje se začne
3. `response.output_item.added` – ustvarjen je izhodni element
4. `response.content_part.added` – začne se del vsebine
5. `response.output_text.delta` – besedilni odseki (več; vsak ima `delta: string`)
6. `response.output_text.done` – generiranje besedila je končano
7. `response.content_part.done` – del vsebine je končan
8. `response.output_item.done` – izhodni element je končan
9. `response.completed` – celoten odziv je dokončan

Za osnovno pretakanje besedila obravnavajte samo `response.output_text.delta` (za besedilne odseke) in `response.completed` (za zaključek).

## Obravnava napak pri pretakanju v spletnih aplikacijah

Pri pretakanju v spletni aplikaciji asinhrono iteracijo ovijte v `try/except` in napake posredujte kot JSON, da jih lahko čelni del ustrezno prikaže (npr. omejitve hitrosti, začasne napake):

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

> **Zakaj je to pomembno**: Azure OpenAI vrne `429 Too Many Requests` pri omejevanju hitrosti. Brez `try/except`, se pretakanje odziva neopazno prekine. Z njim čelni del prejme `{"error": "Too Many Requests"}` in lahko prikaže poziv za ponovni poskus.

## Vrste dogodkov pretakanja (SDK Python)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## Oblika pogovora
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

## Obravnava napak vsebinskega filtra

Struktura telesa napake se je spremenila pri prehodu s Chat Completions na Responses API.

Prej (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Potem (Responses API):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Ključne razlike:
- `innererror` ovojni objekt je **odstranjen** — podrobnosti vsebinskega filtra so zdaj na najvišji ravni v `error.body`.
- `content_filter_result` (ednina) → `content_filters` (množinsko polje) ki vsebuje `content_filter_results` (množinsko) znotraj vsakega vnosa.
- Vsak vnos v `content_filters` vsebuje `blocked`, `source_type`, in `content_filter_results` podrobnosti za posamezno kategorijo (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

Celotna oblika telesa napake vsebinskega filtra Responses API:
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

## Selitev neposrednih zahtev HTTP (requests/httpx)

Če aplikacija kliče REST API Azure OpenAI neposredno namesto uporabe SDK-ja:

Prej (Chat Completions):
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

Potem (Responses API):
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

> **Opomba**: `output_text` je priročna lastnost objekta `Response` v SDK-ju Python. Odgovor REST v obliki surovega JSON-a nima polja na najvišji ravni `output_text` — besedilo je v `output[0].content[0].text`.

## Večizmenski pogovor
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

Večizmenski pogovor z določeno vrsto vsebine (izrecno `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### Večizmenski pogovor prek `previous_response_id` (alternativa)

Namesto da sami upravljate polje pogovora, lahko odzive povežete
na strani strežnika z uporabo `previous_response_id`. API shrani vsak odziv in
samodejno doda prejšnje izmenjave na začetek.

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

**Katero možnost uporabiti:**

| Pristop | Prednosti | Slabosti |
|---|---|---|
| `input` polje (ročno) | Popoln nadzor nad zgodovino; mogoče jo je skrajšati/ali povzeti; shranjevanje na strani strežnika ni potrebno (`store=False`) | Več kode; polje upravljate sami |
| `previous_response_id` | Preprostejša koda; samodejno povezovanje | Zahteva `store=True` (privzeto); pogovor je shranjen na strani strežnika; zgodovine med izmenjavami ni mogoče spreminjati |

> **Opomba o selitvi:** Večina aplikacij Chat Completions že upravlja svoje polje sporočil, zato je pretvorba v `input` polje bolj neposredna selitev 1 : 1. Uporabite `previous_response_id` za novo kodo ali kadar vam ni treba spreminjati zgodovine pogovora.

## Modeli za sklepanje serije O (o1, o3-mini, o3, o4-mini)

Modeli serije O imajo pri selitvi na Responses API posebne omejitve parametrov.

### Preslikava parametrov za serijo O

| Chat Completions (serija O) | Responses API | Opombe |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | Nastavite visoko vrednost (4096+) — žetoni za sklepanje se štejejo v omejitev |
| `reasoning_effort` | `reasoning.effort` | Če je prisoten, ohranite nespremenjenega (nizka/srednja/visoka) |
| `temperature` | Odstranite ali nastavite na `1` | Serija O sprejema samo `1` |
| `top_p` | Odstranite | Ni podprto v seriji O |
| `seed` | Odstranite | V Responses API ni podprto |

### Serija O prej/potem

Prej (Chat Completions z modeli serije O):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

Potem (Responses API):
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

> **Opomba**: Modeli serije O lahko med sklepanjem medpomnijo izhod, preden oddajo besedilne delte. Pretakanje še vedno deluje, vendar lahko prvi `response.output_text.delta` dogodek prispe z večjo zakasnitvijo kot pri modelih GPT.

## Dostop do žetonov za sklepanje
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

> **Pomembno**: Uporabite `max_output_tokens=1000` (ne 50–200) da upoštevate notranji proces sklepanja modelov za sklepanje. Model pred ustvarjanjem končnega izhoda interno uporablja žetone za sklepanje.

## Strukturiran izhod — JSON Schema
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

## Uporaba orodij

- Določite funkcije v `tools` z uporabo **ravne oblike Responses API** — `name`, `description`, in `parameters` na najvišji ravni (ne ugnezdene pod `function`).
- Ko model zahteva klic orodja, ga izvedite v svoji aplikaciji in rezultat orodja vključite v naslednjo zahtevo kot `function_call_output` element znotraj `input`.
- Sheme naj bodo čim preprostejše; pred izvedbo preverite veljavnost vhodnih podatkov.
- Pri uporabi `strict: true`morajo biti vse lastnosti navedene v `required` in `additionalProperties: false` je obvezen.

> **⚠️ `pydantic_function_tool()` ni združljiv**: Pomožni program `openai.pydantic_function_tool()` še vedno ustvari staro ugnezdeno obliko Chat Completions (`{"type": "function", "function": {"name": ...}}`). Ne uporabljajte ga z `responses.create()`. Sheme orodij določite ročno ali napišite ovijalnik, ki izhod pretvori v ravno obliko.

### Oblika definicije orodja

Responses API uporablja **ravno** obliko orodja — `name`, `description`, `parameters` so ključi na najvišji ravni (niso ugnezdeni pod `function`).

**Prej (Chat Completions — ugnezdeno):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**Potem (Responses API — ravno):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

Celoten primer:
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

Z uporabo `strict: true` (uveljavljanja sheme):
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

### Celoten krog klica orodja (izvedite in vrnite rezultate)

Ko model zahteva klic orodja, uporabite `response.output` elemente + `function_call_output` — **ne pa** vzorec Chat Completions `role: assistant` + `role: tool` .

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

### Primeri klicev orodij z nekaj primeri

Pri podajanju primerov klicev orodij z nekaj primeri v `input`uporabite `function_call` in `function_call_output` elemente. ID-ji se morajo začeti z `fc_`.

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

## Vnos slik

Elementi slikovne vsebine spremenijo vrsto iz `image_url` v `input_image`, URL pa se spremeni iz ugnezdenega objekta v raven niz.

### Vnos slike — prej (Chat Completions)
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

### Vnos slike — potem (Responses API, URL)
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

### Vnos slike — potem (Responses API, base64)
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

> **Ključne spremembe**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (ugnezdeni objekt) → `"image_url": "..."` (raven niz — bodisi HTTPS URL bodisi `data:image/...;base64,...` podatkovni URI), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) selitev

**Najprej preverite različico MAF** — selitev je odvisna od tega, ali uporabljate MAF 1.0.0+ ali beta različico pred 1.0.0/rc.

Preverite tako: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

V MAF 1.0.0+ `OpenAIChatClient` **že uporablja Responses API** — selitev ni potrebna.

Če kodna zbirka uporablja zastareli `OpenAIChatCompletionClient` (ki uporablja `chat.completions.create`), ga zamenjajte z `OpenAIChatClient`:

Prej:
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

Potem:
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

### MAF pred 1.0.0 (beta/izdaje rc)

V različicah MAF pred 1.0.0 `OpenAIChatClient` je uporabljal Chat Completions. Nadgradite na `agent-framework-openai>=1.0.0` kjer `OpenAIChatClient` privzeto uporablja Responses API.

> **Opomba**: Razredi `Agent`, `MCPStreamableHTTPTool`in drugi API-ji MAF ostanejo nespremenjeni — spremeni se samo uvoz in instanciranje razreda odjemalca.

## LangChain (`langchain-openai`) selitev

Dodajte `use_responses_api=True` v `ChatOpenAI()`. Prav tako posodobite dostop do vsebine sporočila iz `.content` v `.text`.

Prej:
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

Potem:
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

> **Ključne spremembe**: (1) `use_responses_api=True` v konstruktorju, (2) `.content` → `.text` v sporočilih odziva.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->