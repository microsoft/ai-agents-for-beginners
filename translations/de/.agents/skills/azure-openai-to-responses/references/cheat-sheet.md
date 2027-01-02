# Spickzettel zur Responses API (Python + Azure OpenAI)

> Bei allen folgenden Codeausschnitten wird vorausgesetzt, dass `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` und `client` bereits initialisiert ist (siehe Client-Einrichtung).

## Einfache Anfrage
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## Client-Einrichtung — EntraID (empfohlen)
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

## Client-Einrichtung — API-Schlüssel
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## Asynchrone Client-Einrichtung — EntraID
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

## Asynchrone Client-Einrichtung — EntraID mit explizitem Mandanten (mandantenübergreifend)

Wenn sich die Azure OpenAI-Ressource in einem **anderen Mandanten** als dem Standardmandanten befindet, übergeben Sie `tenant_id` explizit an die Anmeldeinformationen. Das kommt häufig in Entwicklungs- und/Testumgebungen vor, in denen sich der Heimatmandant des Entwicklers vom Ressourcenmandanten unterscheidet.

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

## Migration des asynchronen Clients — vorher/nachher

Vorher (veraltet):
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

Nachher:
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

## Vollständige synchrone Migration — vorher/nachher

Vorher (veraltet — Azure OpenAI Chat Completions):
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

Nachher (Responses API — Azure OpenAI-v1-Endpunkt):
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

## Streaming (synchron)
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

## Streaming (asynchron)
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

## Streaming in Web-Apps — Format zwischen Backend und Frontend

Bei der Migration einer Web-App, die SSE-/JSONL an ein Frontend streamt, ändert sich das **Serialisierungsformat des Backends** . Gestalten Sie die neue Backend-Ausgabe so, dass die vorhandenen Zugriffsmuster des Frontends erhalten bleiben und am Frontend keine Änderungen nötig sind.

**Vorher** — das Chat-Completions-Backend serialisierte normalerweise jedes Chunk- `choices[0]` dict:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
Frontend-Zugriff: `response.delta.content` (verschachtelter Pfad im Choice-Objekt).

**Nachher** — das Responses-API-Backend gibt ein minimales Format aus, das denselben Zugriffspfad des Frontends erhält:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
Das Frontend greift weiterhin auf `response.delta.content` — **keine Änderungen am Frontend erforderlich**.

> **Wichtige Erkenntnis**: Das Streaming-Format der Responses API (`event.type` + `event.delta`) unterscheidet sich grundlegend von Chat Completions (`chunk.choices[0].delta.content`). Der Vertrag zwischen Backend und Frontend wird jedoch von Ihnen festgelegt. Passen Sie die Ausgabe des Backends an die Erwartungen des Frontends an.

## Abfolge der Streaming-Ereignisse

Wenn `stream: true`, gibt die API Ereignisse in dieser Reihenfolge aus:
1. `response.created` – Antwortobjekt initialisiert
2. `response.in_progress` – Generierung gestartet
3. `response.output_item.added` – Ausgabeelement erstellt
4. `response.content_part.added` – Inhaltsteil gestartet
5. `response.output_text.delta` – Text-Chunks (mehrere, jedes enthält `delta: string`)
6. `response.output_text.done` – Textgenerierung abgeschlossen
7. `response.content_part.done` – Inhaltsteil abgeschlossen
8. `response.output_item.done` – Ausgabeelement abgeschlossen
9. `response.completed` – vollständige Antwort abgeschlossen

Für einfaches Text-Streaming müssen Sie nur `response.output_text.delta` (für Text-Chunks) und `response.completed` (für den Abschluss).

## Behandlung von Streaming-Fehlern in Web-Apps

Wenn Sie in einer Web-App streamen, verpacken Sie die asynchrone Iteration in `try/except` und geben Sie Fehler als JSON aus, damit das Frontend sie benutzerfreundlich anzeigen kann (z. B. Ratenbegrenzungen, vorübergehende Fehler):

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

> **Warum das wichtig ist**: Azure OpenAI gibt während der Ratenbegrenzung `429 Too Many Requests` zurück. Ohne `try/except`bricht die Streaming-Antwort unbemerkt ab. Damit empfängt das Frontend `{"error": "Too Many Requests"}` und kann eine Aufforderung zum erneuten Versuch anzeigen.

## Streaming-Ereignistypen (Python-SDK)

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

## Behandlung von Inhaltsfilterfehlern

Die Struktur des Fehlertexts hat sich bei der Umstellung von Chat Completions auf die Responses API geändert.

Vorher (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Nachher (Responses API):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Wichtige Unterschiede:
- `innererror` Der Wrapper **entfällt** — Details zum Inhaltsfilter stehen jetzt auf der obersten Ebene von `error.body`.
- `content_filter_result` (Singular) → `content_filters` (pluralen Array) mit `content_filter_results` (Pluralformen) innerhalb jedes Eintrags.
- Jeder Eintrag in `content_filters` enthält `blocked`, `source_type`, und `content_filter_results` Angaben zu den einzelnen Kategorien (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

Vollständige Struktur des Fehlertexts des Responses-API-Inhaltsfilters:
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

## Migration der rohen HTTP-Aufrufe (requests/httpx)

Wenn die Anwendung Azure OpenAI REST direkt statt über das SDK aufruft:

Vorher (Chat Completions):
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

Nachher (Responses API):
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

> **Hinweis**: `output_text` ist eine Komforteigenschaft des Python-SDK-Objekts `Response` . Die rohe REST-JSON-Antwort enthält kein Feld der obersten Ebene `output_text` — der Text befindet sich unter `output[0].content[0].text`.

## Mehrere Gesprächsrunden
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

Gespräch mit typisierten Inhalten über mehrere Runden (explizit `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### Gespräch über mehrere Runden mit `previous_response_id` (Alternative)

Anstatt das Konversationsarray selbst zu verwalten, können Sie Antworten serverseitig verketten
mit `previous_response_id`. Die API speichert jede Antwort und
fügt vorherige Gesprächsrunden automatisch voran.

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

**Welche Variante wann verwenden:**

| Vorgehensweise | Vorteile | Nachteile |
|---|---|---|
| `input` Array (manuell) | Volle Kontrolle über den Verlauf; kann gekürzt oder/zusammengefasst werden; keine serverseitige Speicherung erforderlich (`store=False`) | Mehr Code; Sie verwalten das Array |
| `previous_response_id` | Einfacherer Code; automatische Verkettung | Erfordert `store=True` (Standard); Konversation wird serverseitig gespeichert; Verlauf kann zwischen Gesprächsrunden nicht geändert werden |

> **Migrationshinweis:** Die meisten Chat-Completions-Anwendungen verwalten bereits ihr eigenes Nachrichtenarray. Daher ist die Umstellung auf ein `input` Array eine direktere 1:1-Migration. Verwenden Sie `previous_response_id` für neuen Code oder wenn Sie den Gesprächsverlauf nicht bearbeiten müssen.

## Reasoning-Modelle der O-Serie (o1, o3-mini, o3, o4-mini)

Bei der Migration zur Responses API gelten für Modelle der O-Serie besondere Parametereinschränkungen.

### Parameterzuordnung für Modelle der O-Serie

| Chat Completions (O-Serie) | Responses API | Hinweise |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | Auf hoch setzen (4096+) — Reasoning-Tokens werden auf das Limit angerechnet |
| `reasoning_effort` | `reasoning.effort` | Wenn vorhanden, unverändert lassen (niedrig/mittel/hoch) |
| `temperature` | Entfernen oder auf `1` | setzen; für die O-Serie wird nur `1` |
| `top_p` | Entfernen | Wird von der O-Serie nicht unterstützt |
| `seed` | Entfernen | Wird in der Responses API nicht unterstützt |

### O-Serie vorher/nachher

Vorher (Chat Completions mit Modellen der O-Serie):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

Nachher (Responses API):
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

> **Hinweis**: Modelle der O-Serie puffern möglicherweise die Ausgabe während des Reasoning, bevor sie Text-Deltas ausgeben. Streaming funktioniert weiterhin, aber das erste `response.output_text.delta` Ereignis kann deutlich später eintreffen als bei GPT-Modellen.

## Auf Reasoning-Tokens zugreifen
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

> **Wichtig**: Verwenden Sie `max_output_tokens=1000` (nicht 50–200) um den internen Reasoning-Prozess der Reasoning-Modelle zu berücksichtigen. Das Modell verwendet intern Reasoning-Tokens, bevor es die endgültige Ausgabe generiert.

## Strukturierte Ausgabe — JSON Schema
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

## Toolverwendung

- Definieren Sie Funktionen in `tools` im **flachen Format der Responses API** — `name`, `description`und `parameters` auf der obersten Ebene (nicht verschachtelt unter `function`).
- Wenn das Modell einen Tool-Aufruf anfordert, führen Sie ihn in Ihrer Anwendung aus und fügen Sie das Tool-Ergebnis der nächsten Anfrage als `function_call_output` Element in `input`.
- Halten Sie Schemas minimal und überprüfen Sie Eingaben vor der Ausführung.
- Bei Verwendung von `strict: true`müssen alle Eigenschaften in `required` aufgeführt sein, und `additionalProperties: false` ist erforderlich.

> **⚠️ `pydantic_function_tool()` ist nicht kompatibel**: Der `openai.pydantic_function_tool()` Helper erzeugt weiterhin das alte verschachtelte Chat-Completions-Format (`{"type": "function", "function": {"name": ...}}`). Verwenden Sie ihn nicht mit `responses.create()`. Definieren Sie Tool-Schemas manuell oder schreiben Sie einen Wrapper, der die Ausgabe abflacht.

### Format der Tool-Definition

Die Responses API verwendet ein **flaches** Tool-Format — `name`, `description`, `parameters` sind Schlüssel auf oberster Ebene (nicht verschachtelt unter `function`).

**Vorher (Chat Completions — verschachtelt):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**Nachher (Responses API — flach):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

Vollständiges Beispiel:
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

Mit `strict: true` (Schemaerzwungung):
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

### Tool-Aufruf-Rundlauf (Ergebnisse ausführen und zurückgeben)

Wenn das Modell einen Tool-Aufruf anfordert, verwenden Sie `response.output` Elemente + `function_call_output` — **nicht** das Chat-Completions- `role: assistant` + `role: tool` Muster.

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

### Few-Shot-Beispiele für Tool-Aufrufe

Wenn Sie Few-Shot-Beispiele für Tool-Aufrufe in `input`bereitstellen, verwenden Sie `function_call` und `function_call_output` Elemente. IDs müssen beginnen mit `fc_`.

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

## Bildeingabe

Der Typ von Bildinhalten ändert sich von `image_url` zu `input_image`, und die URL ändert sich von einem verschachtelten Objekt zu einer einfachen Zeichenfolge.

### Bildeingabe — vorher (Chat Completions)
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

### Bildeingabe — nachher (Responses API, URL)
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

### Bildeingabe — nachher (Responses API, Base64)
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

> **Wichtige Änderungen**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (verschachteltes Objekt) → `"image_url": "..."` (einfache Zeichenfolge — entweder HTTPS-URL oder `data:image/...;base64,...` Data-URI), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) Migration

**Prüfen Sie zuerst Ihre MAF-Version** — die Migration hängt davon ab, ob Sie MAF 1.0.0+ oder eine Beta vor Version 1.0.0 verwenden/RC-Version.

So prüfen Sie die Version: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

In MAF 1.0.0+ `OpenAIChatClient` **wird bereits die Responses API verwendet** — keine Migration erforderlich.

Wenn die Codebasis das veraltete `OpenAIChatCompletionClient` (verwendet, das `chat.completions.create`)nutzt, ersetzen Sie es durch `OpenAIChatClient`:

Vorher:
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

Nachher:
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

### MAF vor Version 1.0.0 (Beta-/RC-Versionen)

In MAF-Versionen vor 1.0.0 `OpenAIChatClient` wurde Chat Completions verwendet. Führen Sie ein Upgrade auf `agent-framework-openai>=1.0.0` durch, wo `OpenAIChatClient` standardmäßig die Responses API verwendet.

> **Hinweis**: Die `Agent`, `MCPStreamableHTTPTool`und andere MAF-APIs bleiben unverändert — nur der Import und die Instanziierung der Client-Klasse ändern sich.

## LangChain (`langchain-openai`) Migration

Fügen Sie `use_responses_api=True` zu `ChatOpenAI()`hinzu. Aktualisieren Sie außerdem den Zugriff auf Nachrichteninhalte von `.content` zu `.text`.

Vorher:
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

Nachher:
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

> **Wichtige Änderungen**: (1) `use_responses_api=True` im Konstruktor, (2) `.content` → `.text` bei Antwortnachrichten.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->