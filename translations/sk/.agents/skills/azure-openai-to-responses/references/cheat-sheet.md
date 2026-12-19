# Ťahák k Responses API (Python + Azure OpenAI)

> Všetky úryvky nižšie predpokladajú `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` a `client` je už inicializované (pozrite nastavenie klienta).

## Základná požiadavka
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## Nastavenie klienta — EntraID (odporúčané)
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

## Nastavenie klienta — kľúč API
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## Nastavenie asynchrónneho klienta — EntraID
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

## Nastavenie asynchrónneho klienta — EntraID s explicitným tenantom (viacnájomnícke)

Keď sa prostriedok Azure OpenAI nachádza v **inom tenante** ako predvolený, odovzdajte `tenant_id` explicitne povereniu. Je to bežné vo vývojových/a testovacích scenároch, keď sa domovský tenant vývojára líši od tenanta prostriedku.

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

## Migrácia asynchrónneho klienta — predtým/potom

Predtým (zastarané):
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

Potom:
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

## Migrácia celej synchronnej verzie — predtým/potom

Predtým (zastarané — Azure OpenAI Chat Completions):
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

Potom (Responses API — koncový bod Azure OpenAI v1):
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

## Streamovanie (synchronné)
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

## Streamovanie (asynchrónne)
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

## Streamovanie webovej aplikácie — štruktúra od backendu po frontend

Pri migrácii webovej aplikácie, ktorá streamuje SSE/JSONL do frontendu, sa **formát serializácie backendu** zmení. Navrhnite nový výstup backendu tak, aby zachoval existujúce spôsoby prístupu frontendu a nebolo potrebné frontend meniť.

**Predtým** — backend Chat Completions zvyčajne serializoval každý blok ako `choices[0]` dict:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
Frontend čítal: `response.delta.content` (vnorenú cestu k objektu choice).

**Potom** — backend Responses API vytvára minimálnu štruktúru, ktorá zachováva rovnakú cestu prístupu frontendu:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
Frontend naďalej číta `response.delta.content` — **zmena frontendu nie je potrebná**.

> **Kľúčové poznatky**: Štruktúra streamovania v Responses API (`event.type` + `event.delta`) sa zásadne líši od Chat Completions (`chunk.choices[0].delta.content`). Zmluvu medzi backendom a frontendom však určujete vy. Upravte výstup backendu tak, aby zodpovedal tomu, čo frontend už očakáva.

## Postupnosť udalostí streamovania

Keď `stream: true`, API emituje udalosti v tomto poradí:
1. `response.created` – inicializovaný objekt odpovede
2. `response.in_progress` – spustené generovanie
3. `response.output_item.added` – vytvorená výstupná položka
4. `response.content_part.added` – spustená časť obsahu
5. `response.output_text.delta` – textové bloky (viacero, každý má `delta: string`)
6. `response.output_text.done` – dokončené generovanie textu
7. `response.content_part.done` – dokončená časť obsahu
8. `response.output_item.done` – dokončená výstupná položka
9. `response.completed` – dokončená celá odpoveď

Pri základnom streamovaní textu stačí spracovať iba `response.output_text.delta` (pre textové bloky) a `response.completed` (pre dokončenie).

## Spracovanie chýb streamovania vo webových aplikáciách

Pri streamovaní vo webovej aplikácii zabaľte asynchrónnu iteráciu do `try/except` a chyby odovzdávajte ako JSON, aby ich frontend mohol vhodne zobraziť (napr. obmedzenia rýchlosti, dočasné zlyhania):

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

> **Prečo je to dôležité**: Azure OpenAI vracia `429 Too Many Requests` pri obmedzení rýchlosti. Bez `try/except`, streamovaná odpoveď sa potichu ukončí. S ním frontend dostane `{"error": "Too Many Requests"}` a môže zobraziť výzvu na opakovanie.

## Typy udalostí streamovania (Python SDK)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## Formát konverzácie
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

## Spracovanie chýb filtra obsahu

Štruktúra tela chyby sa pri prechode z Chat Completions na Responses API zmenila.

Predtým (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Potom (Responses API):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Kľúčové rozdiely:
- `innererror` obalový objekt **je odstránený** — podrobnosti filtra obsahu sú teraz na najvyššej úrovni objektu `error.body`.
- `content_filter_result` (jednotné číslo) → `content_filters` (pole v množnom čísle) obsahujúce `content_filter_results` (množné číslo) v každej položke.
- Každá položka v `content_filters` obsahuje `blocked`, `source_type`a `content_filter_results` s podrobnosťami pre jednotlivé kategórie (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

Úplná štruktúra tela chyby filtra obsahu v Responses API:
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

## Migrácia priamych HTTP volaní (requests/httpx)

Ak aplikácia volá REST rozhranie Azure OpenAI priamo namiesto použitia SDK:

Predtým (Chat Completions):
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

Potom (Responses API):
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

> **Poznámka**: `output_text` je pomocná vlastnosť objektu `Response` knižnice Python SDK. Surová odpoveď JSON REST nemá pole najvyššej úrovne `output_text` — text sa nachádza v `output[0].content[0].text`.

## Viacotáčková konverzácia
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

Viacotáčková konverzácia s typmi obsahu (explicitná `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### Viacotáčková konverzácia cez `previous_response_id` (alternatívna)

Namiesto vlastnej správy poľa konverzácie môžete reťaziť odpovede
na strane servera pomocou `previous_response_id`. Rozhranie API ukladá každú odpoveď a
automaticky pridáva predchádzajúce ťahy na začiatok.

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

**Kedy použiť ktorú možnosť:**

| Prístup | Výhody | Nevýhody |
|---|---|---|
| `input` pole (manuálne) | Úplná kontrola nad históriou; možno ju skrátiť/alebo zhrnúť; nie je potrebné úložisko na strane servera (`store=False`) | Viac kódu; pole spravujete sami |
| `previous_response_id` | Jednoduchší kód; automatické reťazenie | Vyžaduje `store=True` (predvolené); konverzácia sa ukladá na strane servera; históriu nemožno medzi ťahmi upravovať |

> **Poznámka k migrácii:** Väčšina aplikácií Chat Completions už spravuje vlastné pole správ, takže prevod na pole `input` je priamejšou migráciou 1:1. Použite `previous_response_id` pre nový kód alebo ak nepotrebujete upravovať históriu konverzácie.

## Modely uvažovania série O (o1, o3-mini, o3, o4-mini)

Modely série O majú pri migrácii na Responses API jedinečné obmedzenia parametrov.

### Mapovanie parametrov pre sériu O

| Chat Completions (séria O) | Responses API | Poznámky |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | Nastavte vysokú hodnotu (4096+) — tokeny uvažovania sa započítavajú do limitu |
| `reasoning_effort` | `reasoning.effort` | Ak je parameter prítomný, ponechajte ho (nízka/stredná/vysoká) |
| `temperature` | Odstráňte alebo nastavte na `1` | Séria O akceptuje iba `1` |
| `top_p` | Odstráňte | V sérii O sa nepodporuje |
| `seed` | Odstráňte | V Responses API sa nepodporuje |

### Séria O pred migráciou/po migrácii

Predtým (Chat Completions so sériou O):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

Potom (Responses API):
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

> **Poznámka**: Modely série O môžu počas uvažovania ukladať výstup do vyrovnávacej pamäte a emitovať textové delty až neskôr. Streamovanie stále funguje, ale prvá `response.output_text.delta` udalosť môže prísť s dlhším oneskorením než pri modeloch GPT.

## Prístup k tokenom uvažovania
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

> **Dôležité**: Použite `max_output_tokens=1000` (nie 50–200) aby sa zohľadnil vnútorný proces uvažovania modelov. Model pred vytvorením konečného výstupu interne používa tokeny uvažovania.

## Štruktúrovaný výstup — JSON Schema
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

## Používanie nástrojov

- Definujte funkcie v `tools` vo **plochom formáte Responses API** — `name`, `description`, a `parameters` na najvyššej úrovni (nie vnorené pod `function`).
- Keď model požiada o zavolanie nástroja, vykonajte ho v aplikácii a výsledok nástroja zahrňte do nasledujúcej požiadavky ako položku `function_call_output` v rámci `input`.
- Schémy udržujte čo najjednoduchšie; pred vykonaním overte vstupy.
- Pri použití `strict: true`, všetky vlastnosti musia byť uvedené v `required` a `additionalProperties: false` je povinné.

> **⚠️ `pydantic_function_tool()` nie je kompatibilné**: Pomocná funkcia `openai.pydantic_function_tool()` stále vytvára starý vnorený formát Chat Completions (`{"type": "function", "function": {"name": ...}}`). Nepoužívajte ju s `responses.create()`. Schémy nástrojov definujte manuálne alebo napíšte obalovú funkciu, ktorá výstup prevedie do plochého formátu.

### Formát definície nástroja

Responses API používa **plochý** formát nástrojov — `name`, `description`, `parameters` sú kľúče najvyššej úrovne (nie vnorené pod `function`).

**Predtým (Chat Completions — vnorené):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**Potom (Responses API — ploché):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

Úplný príklad:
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

Pri použití `strict: true` (vynucovania schémy):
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

### Spiatočný cyklus volania nástroja (vykonať a vrátiť výsledky)

Keď model požiada o zavolanie nástroja, použite `response.output` položky + `function_call_output` — **nie** postup podľa Chat Completions `role: assistant` + `role: tool` .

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

### Príklady volania nástrojov few-shot

Pri uvádzaní few-shot príkladov volaní nástrojov v `input`použite `function_call` a `function_call_output` položky. ID sa musia začínať na `fc_`.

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

## Vstupný obrázok

Typ položiek s obsahom obrázka sa mení z `image_url` na `input_image`, pričom URL sa mení z vnoreného objektu na plochý reťazec.

### Vstupný obrázok — predtým (Chat Completions)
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

### Vstupný obrázok — potom (Responses API, URL)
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

### Vstupný obrázok — potom (Responses API, base64)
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

> **Kľúčové zmeny**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (vnorený objekt) → `"image_url": "..."` (plochý reťazec — buď HTTPS URL, alebo `data:image/...;base64,...` dátové URI), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) migrácia

**Najprv skontrolujte verziu MAF** — migrácia závisí od toho, či používate MAF 1.0.0+ alebo beta verziu pred 1.0.0/rc.

Kontrola: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

V MAF 1.0.0+, `OpenAIChatClient` **už používa Responses API** — migrácia nie je potrebná.

Ak kódová základňa používa zastaraný `OpenAIChatCompletionClient` (ktorý používa `chat.completions.create`), nahraďte ho za `OpenAIChatClient`:

Predtým:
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

Potom:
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

### MAF pred verziou 1.0.0 (beta/rc vydania)

V MAF pred verziou 1.0.0, `OpenAIChatClient` používalo Chat Completions. Aktualizujte na `agent-framework-openai>=1.0.0` kde `OpenAIChatClient` sa predvolene používa Responses API.

> **Poznámka**: Rozhranie API `Agent`, `MCPStreamableHTTPTool`a ostatné rozhrania API MAF zostávajú nezmenené — mení sa iba import a vytvorenie inštancie triedy klienta.

## LangChain (`langchain-openai`) migrácia

Pridajte `use_responses_api=True` do `ChatOpenAI()`. Aktualizujte aj prístup k obsahu správ z `.content` na `.text`.

Predtým:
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

Potom:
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

> **Kľúčové zmeny**: (1) `use_responses_api=True` v konštruktore, (2) `.content` → `.text` v správach odpovede.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->