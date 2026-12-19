# Kratki vodič za Responses API (Python + Azure OpenAI)

> Svi isječci u nastavku pretpostavljaju `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` i `client` već je inicijaliziran (pogledajte postavljanje klijenta).

## Osnovni zahtjev
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## Postavljanje klijenta — EntraID (preporučeno)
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

## Postavljanje klijenta — API ključ
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## Asinkrono postavljanje klijenta — EntraID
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

## Asinkrono postavljanje klijenta — EntraID s izričitim tenantom (više-tenantski)

Kada se resurs Azure OpenAI nalazi u **drugom tenantu** od zadanog, proslijedite `tenant_id` izričito vjerodajnici. To je uobičajeno u razvojnim/i testnim scenarijima u kojima se početni tenant razvojnog inženjera razlikuje od tenanta resursa.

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

## Asinkrona migracija klijenta — prije/poslije

Prije (zastarjelo):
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

Poslije:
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

## Potpuna sinkrona migracija — prije/poslije

Prije (naslijeđeno — Azure OpenAI Chat Completions):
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

Poslije (Responses API — krajnja točka Azure OpenAI v1):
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

## Strujanje (sinkrono)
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

## Strujanje (asinkrono)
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

## Strujanje web-aplikacije — oblik od pozadine do sučelja

Pri migraciji web-aplikacije koja prosljeđuje SSE/JSONL sučelju, mijenja se **format serijalizacije pozadine** Osmislite novi izlaz pozadine tako da sačuva postojeće obrasce pristupa sučelja, kako ne bi bilo potrebno mijenjati sučelje.

**Prije** — pozadina Chat Completions obično je serijalizirala svaki dio toka kao `choices[0]` dict:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
Sučelje čita: `response.delta.content` (duboku putanju unutar objekta choice).

**Poslije** — pozadina Responses API-ja emitira minimalni oblik koji čuva isti put pristupa sučelja:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
Sučelje i dalje čita `response.delta.content` — **nisu potrebne promjene sučelja**.

> **Ključna napomena**: Oblik strujanja Responses API-ja (`event.type` + `event.delta`) bitno se razlikuje od oblika Chat Completions (`chunk.choices[0].delta.content`). No, ugovor između pozadine i sučelja definirate vi. Oblikujte izlaz pozadine tako da odgovara onome što sučelje već očekuje.

## Slijed događaja strujanja

Kada `stream: true`, API emitira događaje ovim redoslijedom:
1. `response.created` – objekt odgovora inicijaliziran
2. `response.in_progress` – generiranje započeto
3. `response.output_item.added` – stavka izlaza stvorena
4. `response.content_part.added` – dio sadržaja započet
5. `response.output_text.delta` – tekstualni dijelovi (više njih, svaki ima `delta: string`)
6. `response.output_text.done` – generiranje teksta dovršeno
7. `response.content_part.done` – dio sadržaja dovršen
8. `response.output_item.done` – stavka izlaza dovršena
9. `response.completed` – cijeli odgovor dovršen

Za osnovno strujanje teksta obrađujte samo `response.output_text.delta` (za tekstualne dijelove) i `response.completed` (za završetak).

## Obrada pogrešaka strujanja u web-aplikacijama

Pri strujanju u web-aplikaciji omotajte asinkronu iteraciju u `try/except` i emitijte pogreške kao JSON kako bi ih sučelje moglo prikladno prikazati (npr. ograničenja brzine, prolazni neuspjesi):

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

> **Zašto je to važno**: Azure OpenAI vraća `429 Too Many Requests` pri ograničavanju brzine. Bez `try/except`, odgovor strujanja neprimjetno se prekida. Uz to, sučelje prima `{"error": "Too Many Requests"}` i može prikazati upit za ponovni pokušaj.

## Vrste događaja strujanja (Python SDK)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## Format razgovora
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

## Obrada pogrešaka filtra sadržaja

Struktura tijela pogreške promijenila se prelaskom s Chat Completions na Responses API.

Prije (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Poslije (Responses API):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Ključne razlike:
- `innererror` omotač je **uklonjen** — pojedinosti filtra sadržaja sada su na najvišoj razini od `error.body`.
- `content_filter_result` (jednina) → `content_filters` (množina, polje) koje sadrži `content_filter_results` (množinu) unutar svakog unosa.
- Svaki unos u `content_filters` sadrži `blocked`, `source_type`, i `content_filter_results` s pojedinostima po kategorijama (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

Potpuni oblik tijela pogreške filtra sadržaja Responses API-ja:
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

## Migracija sirovih HTTP zahtjeva (zahtjevi/httpx)

Ako aplikacija izravno poziva REST API Azure OpenAI-ja umjesto da koristi SDK:

Prije (Chat Completions):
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

Poslije (Responses API):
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

> **Napomena**: `output_text` svojstvo je za praktičnost u objektu `Response` Python SDK-a. Sirovi REST JSON odgovor nema polje najviše razine `output_text` — tekst se nalazi u `output[0].content[0].text`.

## Razgovor s više izmjena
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

Razgovor s više izmjena i tipiziranim sadržajem (izričit `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### Razgovor s više izmjena putem `previous_response_id` (alternativa)

Umjesto da sami upravljate poljem razgovora, možete ulančavati odgovore
na strani poslužitelja pomoću `previous_response_id`. API pohranjuje svaki odgovor i
automatski dodaje prethodne izmjene na početak.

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

**Kada što koristiti:**

| Pristup | Prednosti | Nedostaci |
|---|---|---|
| `input` polje (ručno) | Potpuna kontrola nad poviješću; može se skratiti/ili sažeti; nije potrebna pohrana na strani poslužitelja (`store=False`) | Više koda; sami upravljate poljem |
| `previous_response_id` | Jednostavniji kod; automatsko ulančavanje | Zahtijeva `store=True` (zadano); razgovor se pohranjuje na strani poslužitelja; povijest se ne može mijenjati između izmjena |

> **Napomena o migraciji:** Većina aplikacija Chat Completions već upravlja vlastitim poljem poruka, pa je pretvorba u `input` polje izravnija migracija u omjeru 1:1. Koristite `previous_response_id` za novi kod ili kada ne morate mijenjati povijest razgovora.

## Modeli za zaključivanje serije O (o1, o3-mini, o3, o4-mini)

Modeli serije O imaju jedinstvena ograničenja parametara pri migraciji na Responses API.

### Mapiranje parametara za modele serije O

| Chat Completions (serija O) | Responses API | Napomene |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | Postavite na visoku vrijednost (4096+) — tokeni za zaključivanje uračunavaju se u ograničenje |
| `reasoning_effort` | `reasoning.effort` | Ostavite kako jest ako postoji (nisko/srednje/visoko) |
| `temperature` | Uklonite ili postavite na `1` | Modeli serije O prihvaćaju samo `1` |
| `top_p` | Uklonite | Nije podržano u modelima serije O |
| `seed` | Uklonite | Nije podržano u Responses API-ju |

### Modeli serije O — prije/poslije

Prije (Chat Completions s modelima serije O):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

Poslije (Responses API):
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

> **Napomena**: Modeli serije O mogu međuspremati izlaz tijekom zaključivanja prije emitiranja tekstualnih delta. Strujanje i dalje funkcionira, no prvi `response.output_text.delta` događaj može stići sa znatno većim kašnjenjem nego kod modela GPT.

## Pristup tokenima za zaključivanje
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

> **Važno**: Koristite `max_output_tokens=1000` (a ne 50–200) kako biste uzeli u obzir interni postupak zaključivanja modela. Model interno koristi tokene za zaključivanje prije nego što generira konačni izlaz.

## Strukturirani izlaz — JSON Schema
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

## Upotreba alata

- Definirajte funkcije u `tools` uz **ravni format Responses API-ja** — `name`, `description`, i `parameters` na najvišoj razini (a ne ugniježđeno unutar `function`).
- Kada model zatraži poziv alata, izvršite ga u svojoj aplikaciji i uključite rezultat alata u sljedeći zahtjev kao `function_call_output` stavku unutar `input`.
- Sheme neka budu minimalne; prije izvršavanja provjerite ulazne podatke.
- Pri upotrebi `strict: true`, sva svojstva moraju biti navedena u `required` i `additionalProperties: false` je obavezno.

> **⚠️ `pydantic_function_tool()` nije kompatibilno**: Pomoćna funkcija `openai.pydantic_function_tool()` i dalje generira stari ugniježđeni format Chat Completions (`{"type": "function", "function": {"name": ...}}`). Nemojte je koristiti s `responses.create()`. Ručno definirajte sheme alata ili napišite omotač za izravnavanje izlaza.

### Format definicije alata

Responses API upotrebljava **ravni** format alata — `name`, `description`, `parameters` ključevi su na najvišoj razini (a ne ugniježđeni unutar `function`).

**Prije (Chat Completions — ugniježđeno):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**Poslije (Responses API — ravno):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

Potpuni primjer:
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

Uz `strict: true` (nametanje sheme):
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

### Ciklus poziva alata (izvršavanje i vraćanje rezultata)

Kada model zatraži poziv alata, koristite `response.output` stavke + `function_call_output` — **a ne** obrazac Chat Completions `role: assistant` + `role: tool` .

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

### Primjeri poziva alata s nekoliko primjera

Pri navođenju primjera poziva alata s nekoliko primjera u `input`, upotrijebite `function_call` i `function_call_output` stavke. ID-jevi moraju počinjati s `fc_`.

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

## Unos slike

Vrsta stavki sa slikovnim sadržajem mijenja se iz `image_url` u `input_image`, a URL se mijenja iz ugniježđenog objekta u ravan niz.

### Unos slike — prije (Chat Completions)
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

### Unos slike — poslije (Responses API, URL)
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

### Unos slike — poslije (Responses API, base64)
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

> **Ključne promjene**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (ugniježđeni objekt) → `"image_url": "..."` (ravni niz — HTTPS URL ili `data:image/...;base64,...` URI podataka), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) migracija

**Najprije provjerite verziju MAF-a** — migracija ovisi o tome koristite li MAF 1.0.0+ ili beta-verziju prije 1.0.0/rc.

Za provjeru: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

U MAF-u 1.0.0+, `OpenAIChatClient` **već koristi Responses API** — migracija nije potrebna.

Ako se u bazi koda koristi naslijeđeni `OpenAIChatCompletionClient` (koji koristi `chat.completions.create`), zamijenite ga s `OpenAIChatClient`:

Prije:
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

Poslije:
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

### MAF prije 1.0.0 (beta/rc izdanja)

U MAF-u prije 1.0.0, `OpenAIChatClient` koristio se Chat Completions. Nadogradite na `agent-framework-openai>=1.0.0` gdje `OpenAIChatClient` prema zadanim postavkama koristi Responses API.

> **Napomena**: Ostaju nepromijenjeni `Agent`, `MCPStreamableHTTPTool`, kao i drugi API-ji MAF-a — mijenjaju se samo uvoz i instanciranje klase klijenta.

## LangChain (`langchain-openai`) migracija

Dodajte `use_responses_api=True` u `ChatOpenAI()`. Ažurirajte i pristup sadržaju poruke s `.content` na `.text`.

Prije:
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

Poslije:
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

> **Ključne promjene**: (1) `use_responses_api=True` u konstruktoru, (2) `.content` → `.text` na porukama odgovora.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->