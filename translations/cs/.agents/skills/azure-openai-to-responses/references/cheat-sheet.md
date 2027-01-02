# Tahák k Responses API (Python + Azure OpenAI)

> Všechny níže uvedené ukázky předpokládají, že `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` a `client` jsou již inicializovány (viz nastavení klienta).

## Základní požadavek
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## Nastavení klienta — EntraID (doporučeno)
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

## Nastavení klienta — klíč API
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## Nastavení asynchronního klienta — EntraID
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

## Nastavení asynchronního klienta — EntraID s explicitním tenantem (pro více tenantů)

Když se prostředek Azure OpenAI nachází v **jiném tenantu** než výchozím, předejte `tenant_id` explicitně přihlašovacím údajům. To je běžné při vývoji/a testování, kdy se domovský tenant vývojáře liší od tenantu prostředku.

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

## Migrace asynchronního klienta — před/po

Před (zastaralé):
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

## Kompletní migrace synchronního klienta — před/po

Před (starší — Azure OpenAI Chat Completions):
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

Po (Responses API — koncový bod Azure OpenAI v1):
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

## Streamování (synchronní)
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

## Streamování (asynchronní)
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

## Streamování ve webové aplikaci — podoba komunikace mezi backendem a frontendem

Při migraci webové aplikace, která streamuje SSE/JSONL do frontendu, se mění **formát serializace backendu** Navrhněte nový výstup backendu tak, aby zachoval stávající způsoby přístupu frontendu a nebyly nutné žádné změny na straně frontendu.

**Před** — backend Chat Completions obvykle serializoval každý dílčí úsek jako `choices[0]` dict:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
Čtení na frontendu: `response.delta.content` (vnořená cesta k objektu choice).

**Po** — backend Responses API vytváří minimální podobu, která zachovává stejnou cestu přístupu na frontendu:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
Frontend stále čte `response.delta.content` — **nejsou potřeba žádné změny frontendu**.

> **Důležité zjištění**: Podoba streamování v Responses API (`event.type` + `event.delta`) se zásadně liší od Chat Completions (`chunk.choices[0].delta.content`). Smlouvu mezi backendem a frontendem ale určujete vy. Upravte výstup backendu tak, aby odpovídal tomu, co frontend již očekává.

## Posloupnost událostí při streamování

Když `stream: true`, API emituje události v tomto pořadí:
1. `response.created` – inicializace objektu response
2. `response.in_progress` – zahájení generování
3. `response.output_item.added` – vytvoření výstupní položky
4. `response.content_part.added` – zahájení části obsahu
5. `response.output_text.delta` – textové úseky (více; každý obsahuje `delta: string`)
6. `response.output_text.done` – dokončení generování textu
7. `response.content_part.done` – dokončení části obsahu
8. `response.output_item.done` – dokončení výstupní položky
9. `response.completed` – dokončení celé response

Pro základní streamování textu stačí zpracovávat pouze `response.output_text.delta` (textové úseky) a `response.completed` (dokončení).

## Zpracování chyb streamování ve webových aplikacích

Při streamování ve webové aplikaci obalte asynchronní iteraci do `try/except` a předávejte chyby jako JSON, aby je frontend mohl přehledně zobrazit (např. omezení rychlosti, přechodná selhání):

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

> **Proč je to důležité**: Azure OpenAI vrací `429 Too Many Requests` při omezení rychlosti. Bez `try/except`, streamovaná odpověď se tiše ukončí. Díky němu frontend obdrží `{"error": "Too Many Requests"}` a může zobrazit výzvu k opakování.

## Typy událostí streamování (Python SDK)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## Formát konverzace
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

## Zpracování chyb filtru obsahu

Struktura těla chyby se při přechodu z Chat Completions na Responses API změnila.

Před (Chat Completions):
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

Hlavní rozdíly:
- `innererror` obalová struktura **je pryč** — podrobnosti o filtru obsahu jsou nyní na nejvyšší úrovni `error.body`.
- `content_filter_result` (jednotné číslo) → `content_filters` (pole v množném čísle) obsahující `content_filter_results` (množné číslo) uvnitř každé položky.
- Každá položka v `content_filters` obsahuje `blocked`, `source_type`, a `content_filter_results` podrobnosti pro jednotlivé kategorie (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

Úplná podoba těla chyby filtru obsahu v Responses API:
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

## Migrace přímých HTTP požadavků (requests/httpx)

Pokud aplikace volá přímo REST rozhraní Azure OpenAI místo použití SDK:

Před (Chat Completions):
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

> **Poznámka**: `output_text` je pomocná vlastnost objektu `Response` Python SDK. Syrová odpověď REST ve formátu JSON nemá pole nejvyšší úrovně `output_text` — text se nachází v `output[0].content[0].text`.

## Vícekolová konverzace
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

Vícekolová konverzace s typovaným obsahem (explicitní `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### Vícekolová konverzace pomocí `previous_response_id` (alternativa)

Místo toho, abyste sami spravovali pole konverzace, můžete řetězit odpovědi
na straně serveru pomocí `previous_response_id`. API ukládá každou odpověď a
automaticky přidává předchozí kola.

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

**Kdy kterou možnost použít:**

| Přístup | Výhody | Nevýhody |
|---|---|---|
| `input` pole (ruční) | Plná kontrola nad historií; lze ji zkrátit/nebo shrnout; není potřeba úložiště na straně serveru (`store=False`) | Více kódu; pole spravujete sami |
| `previous_response_id` | Jednodušší kód; automatické řetězení | Vyžaduje `store=True` (výchozí); konverzace se ukládá na straně serveru; historii nelze mezi jednotlivými koly upravovat |

> **Poznámka k migraci:** Většina aplikací Chat Completions již spravuje vlastní pole zpráv, takže převod na `input` pole představuje přímější migraci 1:1. Použijte `previous_response_id` pro nový kód nebo pokud nepotřebujete upravovat historii konverzace.

## Modely uvažování řady O (o1, o3-mini, o3, o4-mini)

Modely řady O mají při migraci na Responses API specifická omezení parametrů.

### Mapování parametrů pro řadu O

| Chat Completions (řada O) | Responses API | Poznámky |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | Nastavte vysokou hodnotu (4096+) — tokeny uvažování se započítávají do limitu |
| `reasoning_effort` | `reasoning.effort` | Pokud je přítomen, ponechte beze změny (nízká/střední/vysoká) |
| `temperature` | Odeberte nebo nastavte na `1` | Modely řady O přijímají pouze `1` |
| `top_p` | Odebrat | Modely řady O nepodporují |
| `seed` | Odebrat | V Responses API není podporováno |

### Řada O — před/po

Před (Chat Completions s modely řady O):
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

> **Poznámka**: Modely řady O mohou během uvažování ukládat výstup do vyrovnávací paměti a textové úseky emitovat až poté. Streamování stále funguje, ale první `response.output_text.delta` událost může dorazit s delším zpožděním než u modelů GPT.

## Přístup k tokenům uvažování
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

> **Důležité**: Použijte `max_output_tokens=1000` (ne 50–200) abyste zohlednili interní proces uvažování modelů. Model před vygenerováním konečného výstupu interně používá tokeny uvažování.

## Strukturovaný výstup — JSON Schema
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

## Použití nástrojů

- Definujte funkce v `tools` ve **zploštělém formátu Responses API** — `name`, `description`a `parameters` na nejvyšší úrovni (nikoli vnořené pod `function`).
- Když model požádá o zavolání nástroje, spusťte jej ve své aplikaci a výsledek nástroje přidejte do dalšího požadavku jako položku `function_call_output` uvnitř `input`.
- Udržujte schémata co nejjednodušší; před spuštěním ověřujte vstupy.
- Při použití `strict: true`, všechny vlastnosti musí být uvedeny v `required` a `additionalProperties: false` je povinné.

> **⚠️ `pydantic_function_tool()` není kompatibilní**: Pomocná funkce `openai.pydantic_function_tool()` stále vytváří starý vnořený formát Chat Completions (`{"type": "function", "function": {"name": ...}}`). Nepoužívejte ji s `responses.create()`. Schémata nástrojů definujte ručně nebo napište obalovou funkci, která výstup zploští.

### Formát definice nástroje

Responses API používá **zploštělý** formát nástrojů — `name`, `description`, `parameters` jsou klíče nejvyšší úrovně (nikoli vnořené pod `function`).

**Před (Chat Completions — vnořené):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**Po (Responses API — zploštělé):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

Úplný příklad:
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

Při použití `strict: true` (vynucení schématu):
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

### Obousměrná výměna při volání nástroje (spuštění a vrácení výsledků)

Když model požádá o zavolání nástroje, použijte `response.output` položky + `function_call_output` — **nikoli** vzor Chat Completions `role: assistant` + `role: tool` .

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

### Příklady volání nástrojů metodou few-shot

Při uvádění příkladů volání nástrojů metodou few-shot v `input`použijte `function_call` a `function_call_output` položky. ID musí začínat na `fc_`.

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

## Obrazový vstup

Typ položek s obrazovým obsahem se mění z `image_url` na `input_image`, a adresa URL se mění z vnořeného objektu na plochý řetězec.

### Obrazový vstup — před (Chat Completions)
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

### Obrazový vstup — po (Responses API, URL)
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

### Obrazový vstup — po (Responses API, base64)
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

> **Hlavní změny**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (vnořený objekt) → `"image_url": "..."` (plochý řetězec — buď HTTPS URL, nebo `data:image/...;base64,...` datová URI), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) migrace

**Nejprve zkontrolujte verzi MAF** — postup migrace závisí na tom, zda používáte MAF 1.0.0+ nebo beta verzi před 1.0.0/rc.

Kontrola: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

V MAF 1.0.0+ `OpenAIChatClient` **již používá Responses API** — migrace není potřeba.

Pokud kódová základna používá starší `OpenAIChatCompletionClient` (které používá `chat.completions.create`), nahraďte jej za `OpenAIChatClient`:

Před:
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

### MAF před verzí 1.0.0 (beta/vydání rc)

V MAF před verzí 1.0.0 `OpenAIChatClient` používalo Chat Completions. Upgradujte na `agent-framework-openai>=1.0.0` kde `OpenAIChatClient` ve výchozím nastavení používá Responses API.

> **Poznámka**: Rozhraní `Agent`, `MCPStreamableHTTPTool`a další rozhraní MAF zůstávají beze změny — mění se pouze import a vytvoření instance třídy klienta.

## LangChain (`langchain-openai`) migrace

Přidejte `use_responses_api=True` do `ChatOpenAI()`. Změňte také přístup k obsahu zpráv z `.content` na `.text`.

Před:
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

> **Hlavní změny**: (1) `use_responses_api=True` v konstruktoru, (2) `.content` → `.text` u zpráv odpovědi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->