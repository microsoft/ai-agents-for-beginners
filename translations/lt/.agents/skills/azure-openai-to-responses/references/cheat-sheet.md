# Responses API trumpasis vadovas (Python + Azure OpenAI)

> Visuose toliau pateiktuose fragmentuose daroma prielaida, kad `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` ir `client` jau inicializuoti (žr. kliento konfigūraciją).

## Pagrindinė užklausa
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## Kliento konfigūracija — EntraID (rekomenduojama)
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

## Kliento konfigūracija — API raktas
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## Async kliento konfigūracija — EntraID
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

## Async kliento konfigūracija — EntraID su aiškiai nurodytu tenant (kelių tenantų)

Kai Azure OpenAI išteklius yra **kitame tenant** nei numatytasis, perduokite `tenant_id` aiškiai kredencialui. Tai dažnai pasitaiko kūrimo ir/testavimo scenarijuose, kai kūrėjo pagrindinis tenant skiriasi nuo ištekliaus tenant.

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

## Async kliento perkėlimas — anksčiau/vėliau

Prieš (nebenaudojama):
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

Po:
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

## Visas sinchroninis perkėlimas — anksčiau/vėliau

Prieš (pasenęs — Azure OpenAI Chat Completions):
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

Po (Responses API — Azure OpenAI v1 galinis taškas):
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

## Srautinis perdavimas (sinchroninis)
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

## Srautinis perdavimas (asinchroninis)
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

## Žiniatinklio programos srautinis perdavimas — backend ir frontend duomenų forma

Perkeliant žiniatinklio programą, kuri perduoda SSE/JSONL sąsajai, keičiasi **backend serializavimo formatas** Sukurkite naują backend išvestį taip, kad būtų išsaugoti esami frontend prieigos būdai ir frontend nereikėtų keisti.

**Prieš** — Chat Completions backend paprastai serializuodavo kiekvieno fragmento `choices[0]` dict:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
Frontend nuskaitydavo: `response.delta.content` (gilų kelią į choice objektą).

**Po** — Responses API backend pateikia minimalią formą, išsaugančią tą patį frontend prieigos kelią:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
Frontend ir toliau skaito `response.delta.content` — **frontend keisti nereikia**.

> **Pagrindinė įžvalga**: Responses API srautinio perdavimo forma (`event.type` + `event.delta`) iš esmės skiriasi nuo Chat Completions (`chunk.choices[0].delta.content`). Tačiau backend ir frontend sąsajos sutartį apibrėžiate jūs. Suformuokite backend išvestį taip, kad ji atitiktų tai, ko frontend jau tikisi.

## Srautinio perdavimo įvykių seka

Kai naudojama `stream: true`, API pateikia įvykius tokia tvarka:
1. `response.created` – inicializuojamas atsakymo objektas
2. `response.in_progress` – pradedamas generavimas
3. `response.output_item.added` – sukuriamas išvesties elementas
4. `response.content_part.added` – pradedama turinio dalis
5. `response.output_text.delta` – teksto fragmentai (keli, kiekvienas turi `delta: string`)
6. `response.output_text.done` – baigiamas teksto generavimas
7. `response.content_part.done` – užbaigiama turinio dalis
8. `response.output_item.done` – užbaigiamas išvesties elementas
9. `response.completed` – užbaigiamas visas atsakymas

Paprastam teksto srautiniam perdavimui apdorokite tik `response.output_text.delta` (teksto fragmentams skirtą) ir `response.completed` (užbaigimo).

## Srautinių klaidų apdorojimas žiniatinklio programose

Perduodami duomenis srautu žiniatinklio programoje, apgaubkite asinchroninę iteraciją į `try/except` ir pateikite klaidas kaip JSON, kad frontend galėtų jas tinkamai parodyti (pvz., greičio apribojimus, laikinas klaidas):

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

> **Kodėl tai svarbu**: Azure OpenAI grąžina `429 Too Many Requests` esant greičio apribojimui. Jei nėra `try/except`, srautinis atsakymas tiesiog nutrūksta. Kai jis yra, frontend gauna `{"error": "Too Many Requests"}` ir gali parodyti pakartotinio bandymo raginimą.

## Srautinio perdavimo įvykių tipai (Python SDK)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## Pokalbio formatas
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

## Turinio filtro klaidų apdorojimas

Klaidos turinio struktūra pasikeitė pereinant nuo Chat Completions prie Responses API.

Prieš (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Po (Responses API):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Pagrindiniai skirtumai:
- `innererror` apgaubiantis objektas **pašalintas** — turinio filtro informacija dabar yra aukščiausiame lygyje: `error.body`.
- `content_filter_result` (vienaskaita) → `content_filters` (daugiskaitos masyvas) su `content_filter_results` (daugiskaita) kiekviename įraše.
- Kiekviename `content_filters` yra `blocked`, `source_type`, ir `content_filter_results` su kiekvienos kategorijos informacija (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

Visas Responses API turinio filtro klaidos turinio formatas:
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

## Neapdorotų HTTP užklausų perkėlimas (requests/httpx)

Jei programa tiesiogiai kreipiasi į Azure OpenAI REST API, o ne naudoja SDK:

Prieš (Chat Completions):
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

Po (Responses API):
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

> **Pastaba**: `output_text` yra patogi Python SDK objekto `Response` savybė. Neapdorotame REST JSON atsakyme nėra aukščiausio lygio `output_text` lauko — tekstas pateikiamas ties `output[0].content[0].text`.

## Kelių ėjimų pokalbis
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

Kelių ėjimų pokalbis su tipizuotu turiniu (aiškiai nurodytas `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### Kelių ėjimų pokalbis naudojant `previous_response_id` (alternatyva)

Užuot patys tvarkę pokalbio masyvą, galite susieti atsakymus
serverio pusėje, naudodami `previous_response_id`. API išsaugo kiekvieną atsakymą ir
automatiškai įtraukia ankstesnius ėjimus.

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

**Kada kurį naudoti:**

| Būdas | Privalumai | Trūkumai |
|---|---|---|
| `input` masyvas (rankinis) | Visiška istorijos kontrolė; galima ją sutrumpinti/arba apibendrinti; nereikia saugyklos serverio pusėje (`store=False`) | Daugiau kodo; masyvą tvarkote patys |
| `previous_response_id` | Paprastesnis kodas; automatinis susiejimas | Reikia `store=True` (numatytojo); pokalbis saugomas serverio pusėje; tarp ėjimų negalima keisti istorijos |

> **Pastaba dėl perkėlimo:** Dauguma Chat Completions programų jau tvarko savo pranešimų masyvą, todėl perkėlimas į `input` masyvą yra tiesesnis perkėlimas santykiu 1:1. Naudokite `previous_response_id` naujame kode arba kai nereikia keisti pokalbio istorijos.

## O serijos samprotavimo modeliai (o1, o3-mini, o3, o4-mini)

Perkeliant O serijos modelius į Responses API, taikomi unikalūs parametrų apribojimai.

### O serijos parametrų atitikmenys

| Chat Completions (O serija) | Responses API | Pastabos |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | Nustatykite didelę reikšmę (4096+) — samprotavimo žetonai įskaičiuojami į limitą |
| `reasoning_effort` | `reasoning.effort` | Jei yra, palikite kaip yra (žemas/vidutinis/aukštas) |
| `temperature` | Pašalinkite arba nustatykite į `1` | O serija priima tik `1` |
| `top_p` | Pašalinti | O serijoje nepalaikoma |
| `seed` | Pašalinti | Responses API nepalaikoma |

### O serija anksčiau/vėliau

Prieš (Chat Completions su O serijos modeliais):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

Po (Responses API):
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

> **Pastaba**: O serijos modeliai gali kaupti išvestį samprotavimo metu ir tik vėliau pateikti teksto delta. Srautinis perdavimas veikia, tačiau pirmasis `response.output_text.delta` įvykis gali pasirodyti gerokai vėliau nei naudojant GPT modelius.

## Prieiga prie samprotavimo žetonų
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

> **Svarbu**: Naudokite `max_output_tokens=1000` (ne 50–200) kad būtų atsižvelgta į vidinį samprotavimo procesą, kurį vykdo samprotavimo modeliai. Prieš generuodamas galutinę išvestį, modelis viduje naudoja samprotavimo žetonus.

## Struktūrizuota išvestis — JSON Schema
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

## Įrankių naudojimas

- Apibrėžkite funkcijas `tools` naudodami **plokščią Responses API formatą** — `name`, `description`, o `parameters` aukščiausiame lygyje (o ne įdėtą į `function`).
- Kai modelis paprašo iškviesti įrankį, įvykdykite jį savo programoje ir įtraukite įrankio rezultatą į kitą užklausą kaip `function_call_output` elementą, esantį `input`.
- Schema turi būti minimali; prieš vykdydami patikrinkite įvestis.
- Naudojant `strict: true`, visos savybės turi būti išvardytos `required` ir `additionalProperties: false` yra privalomas.

> **⚠️ `pydantic_function_tool()` nesuderinama**: Funkcija `openai.pydantic_function_tool()` vis dar generuoja seną įdėtą Chat Completions formatą (`{"type": "function", "function": {"name": ...}}`). Nenaudokite jos su `responses.create()`. Įrankių schemas apibrėžkite rankiniu būdu arba parašykite apvalkalą, kuris išvestį paverčia plokščia forma.

### Įrankio apibrėžimo formatas

Responses API naudoja **plokščią** įrankio formatą — `name`, `description`, `parameters` yra aukščiausio lygio raktai (o ne įdėti į `function`).

**Prieš (Chat Completions — įdėtas formatas):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**Po (Responses API — plokščias formatas):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

Visas pavyzdys:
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

Naudojant `strict: true` (schemos vykdymo užtikrinimą):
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

### Įrankio iškvietimo ciklas (vykdyti ir grąžinti rezultatus)

Kai modelis paprašo iškviesti įrankį, naudokite `response.output` elementus + `function_call_output` — **o ne** Chat Completions `role: assistant` + `role: tool` šabloną.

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

### Įrankio iškvietimo pavyzdžiai su keliais pavyzdžiais

Pateikdami įrankio iškvietimų pavyzdžius su keliais pavyzdžiais `input`, naudokite `function_call` ir `function_call_output` elementus. ID turi prasidėti `fc_`.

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

## Vaizdo įvestis

Vaizdo turinio elementų tipas keičiamas iš `image_url` į `input_image`, o URL pakeičiamas iš įdėto objekto į plokščią eilutę.

### Vaizdo įvestis — anksčiau (Chat Completions)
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

### Vaizdo įvestis — vėliau (Responses API, URL)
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

### Vaizdo įvestis — vėliau (Responses API, base64)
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

> **Pagrindiniai pakeitimai**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (įdėtas objektas) → `"image_url": "..."` (plokščia eilutė — HTTPS URL arba `data:image/...;base64,...` data URI), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) perkėlimas

**Pirmiausia patikrinkite MAF versiją** — perkėlimo eiga priklauso nuo to, ar naudojate MAF 1.0.0+ versiją, ar ankstesnę nei 1.0.0 beta versiją/rc.

Patikrinkite taip: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

MAF 1.0.0+ versijoje `OpenAIChatClient` **jau naudoja Responses API** — perkelti nereikia.

Jei kode naudojamas senasis `OpenAIChatCompletionClient` (kuris naudoja `chat.completions.create`), pakeiskite jį į `OpenAIChatClient`:

Prieš:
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

Po:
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

### MAF versijos iki 1.0.0 (beta/rc leidimai)

MAF versijose iki 1.0.0 `OpenAIChatClient` naudojo Chat Completions. Atnaujinkite į `agent-framework-openai>=1.0.0` kur `OpenAIChatClient` pagal numatytuosius nustatymus naudoja Responses API.

> **Pastaba**: Objektas `Agent`, `MCPStreamableHTTPTool`, taip pat kitos MAF API lieka nepakitusios — keičiasi tik kliento klasės importas ir sukūrimas.

## LangChain (`langchain-openai`) perkėlimas

Pridėkite `use_responses_api=True` prie `ChatOpenAI()`. Taip pat atnaujinkite pranešimo turinio prieigą iš `.content` į `.text`.

Prieš:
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

Po:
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

> **Pagrindiniai pakeitimai**: (1) `use_responses_api=True` konstruktoriuje, (2) `.content` → `.text` atsakymo pranešimuose.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->