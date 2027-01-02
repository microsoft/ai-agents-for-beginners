# Fișă de referință pentru Responses API (Python + Azure OpenAI)

> Toate fragmentele de mai jos presupun că `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` și `client` sunt deja inițializate (consultați configurarea clientului).

## Solicitare de bază
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## Configurarea clientului — EntraID (recomandată)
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

## Configurarea clientului — cheie API
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## Configurarea clientului asincron — EntraID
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

## Configurarea clientului asincron — EntraID cu tenant explicit (multi-tenant)

Când resursa Azure OpenAI se află într-un **tenant diferit** față de cel implicit, transmiteți `tenant_id` explicit către acreditare. Acest lucru este obișnuit în scenariile de dezvoltare și/testare în care tenantul principal al dezvoltatorului diferă de tenantul resursei.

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

## Migrarea clientului asincron — înainte/după

Înainte (învechit):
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

După:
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

## Migrarea completă sincronă — înainte/după

Înainte (vechi — Azure OpenAI Chat Completions):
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

După (Responses API — endpoint Azure OpenAI v1):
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

## Transmitere în flux (sincronă)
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

## Transmitere în flux (asincronă)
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

## Transmiterea în flux în aplicațiile web — forma backend-ului către frontend

La migrarea unei aplicații web care transmite prin SSE/JSONL către un frontend, se schimbă **formatul de serializare al backend-ului** . Proiectați noul format de ieșire al backend-ului astfel încât să păstreze tiparele de acces existente ale frontend-ului, pentru a nu fi nevoie să-l modificați.

**Înainte** — backend-ul Chat Completions serializa de obicei fiecare fragment în `choices[0]` dict:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
Frontend-ul citea: `response.delta.content` (calea imbricată până la obiectul choice).

**După** — backend-ul Responses API emite o structură minimală care păstrează aceeași cale de acces pentru frontend:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
Frontend-ul citește în continuare `response.delta.content` — **nu sunt necesare modificări ale frontend-ului**.

> **Ideea-cheie**: Forma fluxului Responses API (`event.type` + `event.delta`) este fundamental diferită de cea a Chat Completions (`chunk.choices[0].delta.content`). Totuși, contractul dintre backend și frontend vă aparține. Configurați ieșirea backend-ului astfel încât să corespundă formatului așteptat deja de frontend.

## Secvența evenimentelor fluxului

Când `stream: true`, API-ul emite evenimentele în această ordine:
1. `response.created` – obiectul răspunsului este inițializat
2. `response.in_progress` – generarea începe
3. `response.output_item.added` – elementul de ieșire este creat
4. `response.content_part.added` – partea de conținut începe
5. `response.output_text.delta` – fragmentele de text (mai multe, fiecare are `delta: string`)
6. `response.output_text.done` – generarea textului s-a încheiat
7. `response.content_part.done` – partea de conținut s-a încheiat
8. `response.output_item.done` – elementul de ieșire s-a încheiat
9. `response.completed` – răspunsul complet este gata

Pentru transmiterea în flux a textului de bază, tratați doar `response.output_text.delta` (pentru fragmentele de text) și `response.completed` (pentru finalizare).

## Tratarea erorilor de transmitere în flux în aplicațiile web

La transmiterea în flux într-o aplicație web, încadrați iterația asincronă în `try/except` și emiteți erorile ca JSON, astfel încât frontend-ul să le poată afișa cu ușurință (de exemplu, limite de rată, erori temporare):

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

> **De ce contează**: Azure OpenAI returnează `429 Too Many Requests` la limitarea ratei. Fără `try/except`, răspunsul transmis în flux se întrerupe fără niciun avertisment. Cu acesta, frontend-ul primește `{"error": "Too Many Requests"}` și poate afișa o solicitare de reîncercare.

## Tipuri de evenimente ale fluxului (SDK-ul Python)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## Formatul conversației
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

## Tratarea erorilor de filtrare a conținutului

Structura corpului erorii s-a schimbat de la Chat Completions la Responses API.

Înainte (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

După (Responses API):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Diferențe-cheie:
- `innererror` învelișul **a dispărut** — detaliile filtrării conținutului se află acum la nivelul superior al `error.body`.
- `content_filter_result` (singular) → `content_filters` (matrice plurală) care conține `content_filter_results` (plural) în fiecare intrare.
- Fiecare intrare din `content_filters` include `blocked`, `source_type`, și `content_filter_results` cu detalii pe fiecare categorie (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

Forma completă a corpului erorii de filtrare a conținutului Responses API:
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

## Migrarea HTTP brută (requests/httpx)

Dacă aplicația apelează direct API-ul REST Azure OpenAI în loc să folosească SDK-ul:

Înainte (Chat Completions):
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

După (Responses API):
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

> **Notă**: `output_text` este o proprietate utilitară a obiectului `Response` din SDK-ul Python. Răspunsul JSON REST brut nu are un câmp `output_text` la nivel superior — textul se află în `output[0].content[0].text`.

## Conversație cu mai multe runde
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

Conversație cu mai multe runde și conținut tipizat (explicită `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### Conversație cu mai multe runde prin `previous_response_id` (alternativă)

În loc să gestionați singuri matricea conversației, puteți lega răspunsurile
pe server folosind `previous_response_id`. API-ul stochează fiecare răspuns și
adaugă automat rundele anterioare la început.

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

**Când să folosiți fiecare variantă:**

| Abordare | Avantaje | Dezavantaje |
|---|---|---|
| `input` matrice (manuală) | Control complet asupra istoricului; îl puteți scurta/sau rezuma; nu este necesară stocarea pe server (`store=False`) | Mai mult cod; gestionați dumneavoastră matricea |
| `previous_response_id` | Cod mai simplu; legare automată | Necesită `store=True` (implicită); conversația este stocată pe server; istoricul nu poate fi modificat între runde |

> **Notă privind migrarea:** Majoritatea aplicațiilor Chat Completions își gestionează deja propria matrice de mesaje, așadar conversia la o matrice `input` este o migrare directă, de tip 1:1. Folosiți `previous_response_id` pentru cod nou sau când nu trebuie să modificați istoricul conversației.

## Modele de raționament din seria O (o1, o3-mini, o3, o4-mini)

Modelele din seria O au constrângeri unice privind parametrii la migrarea la Responses API.

### Maparea parametrilor pentru seria O

| Chat Completions (seria O) | Responses API | Note |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | Setați la o valoare mare (4096+) — tokenurile de raționament se includ în limită |
| `reasoning_effort` | `reasoning.effort` | Păstrați valoarea neschimbată, dacă este prezentă (scăzut/mediu/ridicat) |
| `temperature` | Eliminați sau setați la `1` | Seria O acceptă doar `1` |
| `top_p` | Eliminați | Nu este acceptat pentru seria O |
| `seed` | Eliminați | Nu este acceptat în Responses API |

### Seria O — înainte/după

Înainte (Chat Completions cu seria O):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

După (Responses API):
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

> **Notă**: Modelele din seria O pot memora rezultatul în buffer în timpul raționamentului, înainte de a emite fragmentele de text. Transmiterea în flux funcționează în continuare, dar primul `response.output_text.delta` eveniment poate sosi cu o întârziere mai mare decât în cazul modelelor GPT.

## Accesarea tokenurilor de raționament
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

> **Important**: Folosiți `max_output_tokens=1000` (nu 50–200) pentru a ține cont de procesul intern de raționament al modelelor de raționament. Modelul utilizează intern tokenuri de raționament înainte de a genera rezultatul final.

## Rezultat structurat — JSON Schema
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

## Utilizarea instrumentelor

- Definiți funcțiile în `tools` folosind formatul **plat al Responses API** — `name`, `description`, și `parameters` la nivelul superior (nu imbricat în `function`).
- Când modelul solicită apelarea unui instrument, executați-l în aplicația dumneavoastră și includeți rezultatul instrumentului în următoarea solicitare ca element `function_call_output` în cadrul `input`.
- Păstrați schemele minimale; validați intrările înainte de execuție.
- Când folosiți `strict: true`, toate proprietățile trebuie enumerate în `required` iar `additionalProperties: false` este obligatoriu.

> **⚠️ `pydantic_function_tool()` este incompatibil**: Instrumentul `openai.pydantic_function_tool()` helper generează în continuare vechiul format imbricat Chat Completions (`{"type": "function", "function": {"name": ...}}`). Nu îl folosiți cu `responses.create()`. Definiți manual schemele instrumentelor sau scrieți un wrapper care aplatizează rezultatul.

### Formatul definiției instrumentului

Responses API folosește un format de instrumente **plat** — cheile `name`, `description`, `parameters` sunt la nivelul superior (nu imbricate în `function`).

**Înainte (Chat Completions — imbricat):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**După (Responses API — plat):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

Exemplu complet:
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

Cu `strict: true` (aplicarea schemei):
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

### Ciclu complet al apelului unui instrument (executarea și returnarea rezultatelor)

Când modelul solicită apelarea unui instrument, folosiți `response.output` elemente + `function_call_output` — **nu** tiparul Chat Completions `role: assistant` + `role: tool` .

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

### Exemple de apeluri de instrumente few-shot

Când furnizați exemple few-shot de apeluri de instrumente în `input`, folosiți `function_call` și `function_call_output` elemente. ID-urile trebuie să înceapă cu `fc_`.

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

## Intrare de imagine

Elementele de conținut imagine își schimbă tipul din `image_url` în `input_image`, iar adresa URL se schimbă dintr-un obiect imbricat într-un șir simplu.

### Intrare de imagine — înainte (Chat Completions)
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

### Intrare de imagine — după (Responses API, URL)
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

### Intrare de imagine — după (Responses API, base64)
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

> **Modificări-cheie**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (obiect imbricat) → `"image_url": "..."` (șir simplu — fie URL HTTPS, fie `data:image/...;base64,...` URI de date), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) migrare

**Verificați mai întâi versiunea MAF** — migrarea depinde de utilizarea versiunii MAF 1.0.0+ sau a unei versiuni beta anterioare versiunii 1.0.0/rc.

Pentru a verifica: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

În MAF 1.0.0+, `OpenAIChatClient` **utilizează deja Responses API** — nu este necesară nicio migrare.

Dacă baza de cod folosește vechiul `OpenAIChatCompletionClient` (care folosește `chat.completions.create`), înlocuiți-l cu `OpenAIChatClient`:

Înainte:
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

După:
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

### MAF anterior versiunii 1.0.0 (beta/versiuni rc)

În versiunile MAF anterioare versiunii 1.0.0, `OpenAIChatClient` folosea Chat Completions. Actualizați la `agent-framework-openai>=1.0.0` unde `OpenAIChatClient` folosește Responses API în mod implicit.

> **Notă**: Clasa `Agent`, `MCPStreamableHTTPTool`, precum și celelalte API-uri MAF, rămân neschimbate — se modifică doar importul și instanțierea clasei clientului.

## LangChain (`langchain-openai`) migrare

Adăugați `use_responses_api=True` la `ChatOpenAI()`. Actualizați și accesarea conținutului mesajelor din `.content` la `.text`.

Înainte:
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

După:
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

> **Modificări-cheie**: (1) `use_responses_api=True` în constructor, (2) `.content` → `.text` în mesajele de răspuns.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->