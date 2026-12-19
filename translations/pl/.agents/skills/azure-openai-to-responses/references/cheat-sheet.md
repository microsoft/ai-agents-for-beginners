# Ściągawka API Responses (Python + Azure OpenAI)

> Wszystkie poniższe fragmenty kodu zakładają, że `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` i `client` są już zainicjowane (zob. konfiguracja klienta).

## Podstawowe żądanie
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## Konfiguracja klienta — EntraID (zalecana)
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

## Konfiguracja klienta — klucz API
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## Konfiguracja klienta asynchronicznego — EntraID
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

## Konfiguracja klienta asynchronicznego — EntraID z jawnym identyfikatorem dzierżawy (wielodostępna)

Gdy zasób Azure OpenAI znajduje się w **innej dzierżawie** niż domyślna, przekaż `tenant_id` jawnie do poświadczeń. Często zdarza się to w środowiskach programistycznych/i testowych, gdy dzierżawa macierzysta programisty różni się od dzierżawy zasobu.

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

## Migracja klienta asynchronicznego — przed/po

Przed (przestarzałe):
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

## Pełna migracja synchroniczna — przed/po

Przed (starsze — Azure OpenAI Chat Completions):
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

Po (Responses API — punkt końcowy Azure OpenAI v1):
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

## Przesyłanie strumieniowe (synchroniczne)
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

## Przesyłanie strumieniowe (asynchroniczne)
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

## Przesyłanie strumieniowe w aplikacji internetowej — format od zaplecza do interfejsu

Podczas migracji aplikacji internetowej, która przesyła strumieniowo SSE/JSONL do interfejsu, zmienia się **format serializacji zaplecza** Zaprojektuj nowy format wyjściowy zaplecza tak, aby zachować dotychczasowe sposoby dostępu używane przez interfejs, dzięki czemu nie będzie trzeba go zmieniać.

**Przed** — zaplecze Chat Completions zazwyczaj serializowało `choices[0]` słownik każdego fragmentu:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
Odczyt w interfejsie: `response.delta.content` (głęboka ścieżka w obiekcie wyboru).

**Po** — zaplecze Responses API emituje minimalny format, zachowując tę samą ścieżkę dostępu w interfejsie:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
Interfejs nadal odczytuje `response.delta.content` — **nie trzeba zmieniać interfejsu**.

> **Kluczowa informacja**: Format przesyłania strumieniowego w Responses API (`event.type` + `event.delta`) zasadniczo różni się od Chat Completions (`chunk.choices[0].delta.content`). Jednak kontrakt między zapleczem a interfejsem definiujesz samodzielnie. Dostosuj format wyjściowy zaplecza do tego, czego oczekuje już interfejs.

## Sekwencja zdarzeń strumieniowych

Gdy `stream: true`, API emituje zdarzenia w następującej kolejności:
1. `response.created` – inicjalizacja obiektu odpowiedzi
2. `response.in_progress` – rozpoczęcie generowania
3. `response.output_item.added` – utworzenie elementu wyjściowego
4. `response.content_part.added` – rozpoczęcie części zawartości
5. `response.output_text.delta` – fragmenty tekstu (wiele, każdy zawiera `delta: string`)
6. `response.output_text.done` – zakończenie generowania tekstu
7. `response.content_part.done` – zakończenie części zawartości
8. `response.output_item.done` – zakończenie elementu wyjściowego
9. `response.completed` – zakończenie całej odpowiedzi

W przypadku podstawowego przesyłania strumieniowego tekstu obsługuj tylko `response.output_text.delta` (dla fragmentów tekstu) oraz `response.completed` (dla zakończenia).

## Obsługa błędów przesyłania strumieniowego w aplikacjach internetowych

Podczas przesyłania strumieniowego w aplikacji internetowej opakuj iterację asynchroniczną w `try/except` i zwracaj błędy jako JSON, aby interfejs mógł je odpowiednio wyświetlić (np. limity szybkości, błędy przejściowe):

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

> **Dlaczego to ważne**: Azure OpenAI zwraca `429 Too Many Requests` podczas ograniczania szybkości. Bez `try/except`, odpowiedź strumieniowa po prostu przestaje napływać. Dzięki temu interfejs otrzymuje `{"error": "Too Many Requests"}` i może wyświetlić monit o ponowną próbę.

## Typy zdarzeń strumieniowych (SDK Pythona)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## Format konwersacji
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

## Obsługa błędów filtra zawartości

Struktura treści błędu zmieniła się między Chat Completions a Responses API.

Przed (Chat Completions):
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

Kluczowe różnice:
- `innererror` opakowanie zostało **usunięte** — szczegóły filtra zawartości znajdują się teraz na najwyższym poziomie `error.body`.
- `content_filter_result` (pojedynczy) → `content_filters` (tablica w liczbie mnogiej) zawierająca `content_filter_results` (w liczbie mnogiej) w każdym elemencie.
- Każdy element w `content_filters` zawiera `blocked`, `source_type`oraz `content_filter_results` szczegóły dotyczące poszczególnych kategorii (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

Pełna struktura treści błędu filtra zawartości w Responses API:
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

## Migracja bezpośrednich żądań HTTP (requests/httpx)

Jeśli aplikacja wywołuje bezpośrednio interfejs REST Azure OpenAI zamiast korzystać z SDK:

Przed (Chat Completions):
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

> **Uwaga**: `output_text` to wygodna właściwość obiektu `Response` w SDK Pythona. Surowa odpowiedź REST w formacie JSON nie zawiera pola najwyższego poziomu `output_text` — tekst znajduje się w `output[0].content[0].text`.

## Konwersacja wieloturowa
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

Wieloturowa konwersacja z typami zawartości (jawna `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### Konwersacja wieloturowa za pomocą `previous_response_id` (alternatywa)

Zamiast samodzielnie zarządzać tablicą konwersacji, możesz łączyć odpowiedzi w łańcuch
po stronie serwera za pomocą `previous_response_id`. API przechowuje każdą odpowiedź i
automatycznie dołącza poprzednie tury na początku.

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

**Kiedy używać którego rozwiązania:**

| Podejście | Zalety | Wady |
|---|---|---|
| `input` tablica (ręcznie) | Pełna kontrola nad historią; można ją skracać/lub streszczać; nie jest potrzebne przechowywanie po stronie serwera (`store=False`) | Więcej kodu; zarządzasz tablicą samodzielnie |
| `previous_response_id` | Prostszy kod; automatyczne łączenie | Wymaga `store=True` (domyślnej); konwersacja jest przechowywana po stronie serwera; nie można modyfikować historii między turami |

> **Uwaga dotycząca migracji:** Większość aplikacji korzystających z Chat Completions zarządza już własną tablicą wiadomości, dlatego przejście na tablicę `input` jest bardziej bezpośrednią migracją 1:1. Używaj `previous_response_id` w nowym kodzie lub gdy nie musisz modyfikować historii konwersacji.

## Modele rozumujące z serii O (o1, o3-mini, o3, o4-mini)

Modele z serii O mają wyjątkowe ograniczenia parametrów podczas migracji do Responses API.

### Mapowanie parametrów dla modeli z serii O

| Chat Completions (seria O) | Responses API | Uwagi |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | Ustaw wysoką wartość (4096+) — tokeny rozumowania są wliczane do limitu |
| `reasoning_effort` | `reasoning.effort` | Pozostaw bez zmian, jeśli występuje (niski/średni/wysoki) |
| `temperature` | Usuń lub ustaw na `1` | Modele z serii O akceptują tylko `1` |
| `top_p` | Usuń | Nieobsługiwane w modelach z serii O |
| `seed` | Usuń | Nieobsługiwane w Responses API |

### Modele z serii O — przed/po

Przed (Chat Completions z modelami z serii O):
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

> **Uwaga**: Modele z serii O mogą buforować dane wyjściowe podczas rozumowania, zanim zaczną emitować fragmenty tekstu. Przesyłanie strumieniowe nadal działa, ale pierwsze `response.output_text.delta` zdarzenie może pojawić się ze znacznie większym opóźnieniem niż w przypadku modeli GPT.

## Uzyskiwanie dostępu do tokenów rozumowania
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

> **Ważne**: Użyj `max_output_tokens=1000` (nie 50–200) aby uwzględnić wewnętrzny proces rozumowania modeli rozumujących. Model używa wewnętrznie tokenów rozumowania przed wygenerowaniem odpowiedzi końcowej.

## Ustrukturyzowane dane wyjściowe — JSON Schema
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

## Korzystanie z narzędzi

- Definiuj funkcje w `tools` w **płaskim formacie Responses API** — `name`, `description`, a `parameters` na najwyższym poziomie (nie zagnieżdżone pod `function`).
- Gdy model poprosi o wywołanie narzędzia, wykonaj je w aplikacji i dołącz wynik narzędzia do następnego żądania jako `function_call_output` element w obrębie `input`.
- Zachowaj minimalne schematy; przed wykonaniem sprawdzaj poprawność danych wejściowych.
- W przypadku używania `strict: true`, wszystkie właściwości muszą być wymienione w `required` i `additionalProperties: false` jest wymagane.

> **⚠️ `pydantic_function_tool()` jest niezgodne**: Funkcja pomocnicza `openai.pydantic_function_tool()` nadal generuje stary, zagnieżdżony format Chat Completions (`{"type": "function", "function": {"name": ...}}`). Nie używaj jej z `responses.create()`. Zdefiniuj schematy narzędzi ręcznie lub napisz funkcję opakowującą, która spłaszczy dane wyjściowe.

### Format definicji narzędzia

Responses API używa **płaskiego** formatu narzędzi — `name`, `description`, `parameters` to klucze najwyższego poziomu (niezagnieżdżone pod `function`).

**Przed (Chat Completions — zagnieżdżony):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**Po (Responses API — płaski):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

Pełny przykład:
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

Przy użyciu `strict: true` (wymuszania schematu):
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

### Pełny cykl wywołania narzędzia (wykonanie i zwrócenie wyników)

Gdy model zażąda wywołania narzędzia, użyj `response.output` elementów + `function_call_output` — **a nie** schematu Chat Completions `role: assistant` + `role: tool` .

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

### Przykłady wywołań narzędzi w trybie few-shot

Podając przykłady wywołań narzędzi w trybie few-shot w `input`, użyj `function_call` oraz `function_call_output` elementów. Identyfikatory muszą zaczynać się od `fc_`.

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

## Dane wejściowe obrazu

Typ elementów zawartości obrazu zmienia się z `image_url` na `input_image`, a adres URL zmienia się z obiektu zagnieżdżonego na płaski ciąg znaków.

### Dane wejściowe obrazu — przed (Chat Completions)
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

### Dane wejściowe obrazu — po (Responses API, adres URL)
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

### Dane wejściowe obrazu — po (Responses API, base64)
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

> **Kluczowe zmiany**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (zagnieżdżony obiekt) → `"image_url": "..."` (płaski ciąg znaków — adres HTTPS lub `data:image/...;base64,...` URI danych), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) migracja

**Najpierw sprawdź wersję MAF** — migracja zależy od tego, czy używasz MAF 1.0.0+ czy wersji beta sprzed 1.0.0/lub rc.

Aby sprawdzić: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

W MAF 1.0.0+ `OpenAIChatClient` **już używa Responses API** — migracja nie jest potrzebna.

Jeśli w bazie kodu używasz starszego `OpenAIChatCompletionClient` (który korzysta z `chat.completions.create`), zastąp go przez `OpenAIChatClient`:

Przed:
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

### MAF sprzed 1.0.0 (wersje beta/i rc)

W MAF sprzed wersji 1.0.0 `OpenAIChatClient` korzystało z Chat Completions. Uaktualnij do `agent-framework-openai>=1.0.0` gdzie `OpenAIChatClient` domyślnie korzysta z Responses API.

> **Uwaga**: Wszystkie `Agent`, `MCPStreamableHTTPTool`, a także inne interfejsy API MAF pozostają bez zmian — zmienia się tylko import i tworzenie instancji klasy klienta.

## LangChain (`langchain-openai`) migracja

Dodaj `use_responses_api=True` do `ChatOpenAI()`. Zaktualizuj również sposób dostępu do zawartości wiadomości z `.content` na `.text`.

Przed:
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

> **Kluczowe zmiany**: (1) `use_responses_api=True` w konstruktorze, (2) `.content` → `.text` w wiadomościach odpowiedzi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->