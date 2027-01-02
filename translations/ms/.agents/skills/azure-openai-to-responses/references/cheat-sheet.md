# Helaian Ringkas Responses API (Python + Azure OpenAI)

> Semua coretan di bawah mengandaikan `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` dan `client` telah pun dimulakan (lihat persediaan klien).

## Permintaan asas
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## Persediaan klien — EntraID (disyorkan)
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

## Persediaan klien — kunci API
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## Persediaan klien tak segerak — EntraID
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

## Persediaan klien tak segerak — EntraID dengan penyewa yang dinyatakan secara eksplisit (berbilang penyewa)

Apabila sumber Azure OpenAI berada dalam **penyewa yang berbeza** daripada yang lalai, hantarkan `tenant_id` secara eksplisit kepada kelayakan. Ini biasa dalam senario pembangunan/dan ujian apabila penyewa utama pembangun berbeza daripada penyewa sumber.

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

## Pemindahan klien tak segerak — sebelum/selepas

Sebelum (tidak digunakan lagi):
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

Selepas:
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

## Pemindahan penuh segerak — sebelum/selepas

Sebelum (legasi — Azure OpenAI Chat Completions):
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

Selepas (Responses API — titik akhir Azure OpenAI v1):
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

## Penstriman (segerak)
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

## Penstriman (tak segerak)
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

## Penstriman aplikasi web — bentuk bahagian belakang ke bahagian hadapan

Apabila memindahkan aplikasi web yang menstrim SSE/JSONL ke bahagian hadapan, format pensirian **bahagian belakang** akan berubah. Reka output bahagian belakang yang baharu agar mengekalkan cara akses sedia ada bahagian hadapan supaya bahagian hadapan tidak memerlukan perubahan.

**Sebelum** — bahagian belakang Chat Completions biasanya mensirikan `choices[0]` setiap cebisan sebagai dict:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
Bacaan bahagian hadapan: `response.delta.content` (laluan mendalam ke dalam objek choice).

**Selepas** — bahagian belakang Responses API mengeluarkan bentuk minimum yang mengekalkan laluan akses bahagian hadapan yang sama:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
Bahagian hadapan masih membaca `response.delta.content` — **tiada perubahan bahagian hadapan diperlukan**.

> **Perkara utama**: Bentuk penstriman Responses API (`event.type` + `event.delta`) pada asasnya berbeza daripada Chat Completions (`chunk.choices[0].delta.content`). Namun, kontrak bahagian belakang ke bahagian hadapan ditentukan oleh anda. Bentukkan output bahagian belakang agar sepadan dengan jangkaan sedia ada bahagian hadapan.

## Urutan peristiwa penstriman

Apabila `stream: true`, API mengeluarkan peristiwa mengikut urutan ini:
1. `response.created` – objek respons dimulakan
2. `response.in_progress` – penjanaan bermula
3. `response.output_item.added` – item output dicipta
4. `response.content_part.added` – bahagian kandungan bermula
5. `response.output_text.delta` – cebisan teks (– berbilang, setiap satunya mempunyai `delta: string`)
6. `response.output_text.done` – penjanaan teks selesai
7. `response.content_part.done` – bahagian kandungan selesai
8. `response.output_item.done` – item output selesai
9. `response.completed` – respons penuh selesai

Untuk penstriman teks asas, kendalikan hanya `response.output_text.delta` (untuk cebisan teks) dan `response.completed` (untuk penamat).

## Pengendalian ralat penstriman dalam aplikasi web

Apabila menstrim dalam aplikasi web, bungkus lelaran tak segerak dalam `try/except` dan keluarkan ralat sebagai JSON supaya bahagian hadapan boleh memaparkannya dengan baik (contohnya, had kadar, kegagalan sementara):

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

> **Sebab perkara ini penting**: Azure OpenAI memulangkan `429 Too Many Requests` semasa had kadar. Tanpa `try/except`, respons penstriman terhenti secara senyap. Dengan ini, bahagian hadapan menerima `{"error": "Too Many Requests"}` dan boleh memaparkan gesaan untuk mencuba semula.

## Jenis peristiwa penstriman (SDK Python)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## Format perbualan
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

## Pengendalian ralat penapis kandungan

Struktur isi ralat berubah daripada Chat Completions kepada Responses API.

Sebelum (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Selepas (Responses API):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Perbezaan utama:
- `innererror` pembungkus **sudah tiada** — butiran penapis kandungan kini berada pada aras teratas bagi `error.body`.
- `content_filter_result` (tunggal) → `content_filters` (tatasusunan jamak) yang mengandungi `content_filter_results` (jamak) dalam setiap entri.
- Setiap entri dalam `content_filters` mengandungi `blocked`, `source_type`, dan `content_filter_results` dengan butiran bagi setiap kategori (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

Bentuk penuh isi ralat penapis kandungan Responses API:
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

## Pemindahan HTTP mentah (requests/httpx)

Jika aplikasi memanggil REST Azure OpenAI secara langsung dan bukannya menggunakan SDK:

Sebelum (Chat Completions):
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

Selepas (Responses API):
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

> **Nota**: `output_text` ialah sifat kemudahan pada objek `Response` SDK Python. Respons JSON REST mentah tidak mempunyai medan `output_text` aras teratas — teks berada di `output[0].content[0].text`.

## Perbualan berbilang giliran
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

Perbualan berbilang giliran berjenis kandungan (eksplisit `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### Berbilang giliran melalui `previous_response_id` (alternatif)

Daripada mengurus sendiri tatasusunan perbualan, anda boleh merantaikan respons
pada bahagian pelayan menggunakan `previous_response_id`. API menyimpan setiap respons dan
menambahkan giliran terdahulu secara automatik di hadapan.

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

**Bila hendak menggunakan yang mana:**

| Pendekatan | Kelebihan | Kekurangan |
|---|---|---|
| `input` tatasusunan (manual) | Kawalan penuh terhadap sejarah; boleh memangkas atau/meringkaskan; tidak memerlukan storan pada bahagian pelayan (`store=False`) | Lebih banyak kod; anda mengurus tatasusunan |
| `previous_response_id` | Kod lebih ringkas; perantaian automatik | Memerlukan `store=True` (lalai); perbualan disimpan pada bahagian pelayan; sejarah tidak boleh diubah antara giliran |

> **Nota pemindahan:** Kebanyakan aplikasi Chat Completions sudah mengurus tatasusunan mesej sendiri, jadi menukarkannya kepada tatasusunan `input` ialah pemindahan 1:1 yang lebih langsung. Gunakan `previous_response_id` untuk kod baharu atau apabila anda tidak perlu memanipulasi sejarah perbualan.

## Model penaakulan siri O (o1, o3-mini, o3, o4-mini)

Model siri O mempunyai kekangan parameter unik semasa berpindah ke Responses API.

### Pemetaan parameter untuk siri O

| Chat Completions (siri O) | Responses API | Nota |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | Tetapkan nilai tinggi (4096+) — token penaakulan dikira dalam had |
| `reasoning_effort` | `reasoning.effort` | Kekalkan seperti sedia ada jika ada (rendah/sederhana/tinggi) |
| `temperature` | Buang atau tetapkan kepada `1` | Siri O hanya menerima `1` |
| `top_p` | Buang | Tidak disokong pada siri O |
| `seed` | Buang | Tidak disokong dalam Responses API |

### Siri O sebelum/selepas

Sebelum (Chat Completions dengan siri O):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

Selepas (Responses API):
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

> **Nota**: Model siri O mungkin menimbal output semasa penaakulan sebelum mengeluarkan delta teks. Penstriman masih berfungsi tetapi peristiwa pertama `response.output_text.delta` mungkin tiba dengan kelewatan lebih lama berbanding model GPT.

## Mengakses token penaakulan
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

> **Penting**: Gunakan `max_output_tokens=1000` (bukan 50–200) untuk mengambil kira proses penaakulan dalaman model penaakulan. Model menggunakan token penaakulan secara dalaman sebelum menjana output akhir.

## Output berstruktur — JSON Schema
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

## Penggunaan alat

- Takrifkan fungsi dalam `tools` dengan format **rata Responses API** — `name`, `description`, dan `parameters` pada aras teratas (bukan bersarang di bawah `function`).
- Apabila model meminta untuk memanggil alat, laksanakannya dalam aplikasi anda dan sertakan hasil alat dalam permintaan seterusnya sebagai item `function_call_output` dalam `input`.
- Pastikan skema minimum; sahkan input sebelum pelaksanaan.
- Apabila menggunakan `strict: true`, semua sifat mesti disenaraikan dalam `required` dan `additionalProperties: false` adalah wajib.

> **⚠️ `pydantic_function_tool()` tidak serasi**: Pembantu `openai.pydantic_function_tool()` masih menjana format bersarang Chat Completions yang lama (`{"type": "function", "function": {"name": ...}}`). Jangan gunakannya dengan `responses.create()`. Takrifkan skema alat secara manual atau tulis pembungkus untuk meratakan output.

### Format takrifan alat

Responses API menggunakan format alat yang **rata** — `name`, `description`, `parameters` ialah kunci aras teratas (bukan bersarang di bawah `function`).

**Sebelum (Chat Completions — bersarang):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**Selepas (Responses API — rata):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

Contoh penuh:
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

Dengan `strict: true` (penguatkuasaan skema):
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

### Perjalanan ulang-alik panggilan alat (laksanakan dan pulangkan hasil)

Apabila model meminta panggilan alat, gunakan `response.output` item + `function_call_output` — **bukan** corak Chat Completions `role: assistant` + `role: tool` .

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

### Contoh panggilan alat few-shot

Apabila memberikan contoh few-shot bagi panggilan alat dalam `input`, gunakan `function_call` dan `function_call_output` item. ID mesti bermula dengan `fc_`.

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

## Input imej

Jenis item kandungan imej berubah daripada `image_url` kepada `input_image`, dan URL berubah daripada objek bersarang kepada rentetan rata.

### Input imej — sebelum (Chat Completions)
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

### Input imej — selepas (Responses API, URL)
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

### Input imej — selepas (Responses API, base64)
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

> **Perubahan utama**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (objek bersarang) → `"image_url": "..."` (rentetan rata — sama ada URL HTTPS atau `data:image/...;base64,...` URI data), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) pemindahan

**Semak versi MAF anda dahulu** — pemindahan bergantung pada sama ada anda menggunakan MAF 1.0.0+ atau beta sebelum 1.0.0/atau rc.

Untuk menyemak: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

Dalam MAF 1.0.0+, `OpenAIChatClient` **sudah menggunakan Responses API** — tiada pemindahan diperlukan.

Jika pangkalan kod menggunakan legasi `OpenAIChatCompletionClient` (yang menggunakan `chat.completions.create`), gantikannya dengan `OpenAIChatClient`:

Sebelum:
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

Selepas:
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

### MAF sebelum 1.0.0 (beta/keluaran rc)

Dalam MAF sebelum 1.0.0, `OpenAIChatClient` menggunakan Chat Completions. Naik taraf kepada `agent-framework-openai>=1.0.0` yang `OpenAIChatClient` menggunakan Responses API secara lalai.

> **Nota**: Kelas `Agent`, `MCPStreamableHTTPTool`dan API MAF yang lain kekal tidak berubah — hanya import dan pemulaan kelas klien yang berubah.

## LangChain (`langchain-openai`) pemindahan

Tambah `use_responses_api=True` kepada `ChatOpenAI()`. Kemas kini juga akses kandungan mesej daripada `.content` kepada `.text`.

Sebelum:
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

Selepas:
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

> **Perubahan utama**: (1) `use_responses_api=True` dalam pembina, (2) `.content` → `.text` pada mesej respons.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->