# Panduan Ringkas Responses API (Python + Azure OpenAI)

> Semua cuplikan di bawah mengasumsikan `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` dan `client` sudah diinisialisasi (lihat penyiapan klien).

## Permintaan dasar
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## Penyiapan klien — EntraID (direkomendasikan)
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

## Penyiapan klien — kunci API
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## Penyiapan klien asinkron — EntraID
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

## Penyiapan klien asinkron — EntraID dengan tenant eksplisit (multi-tenant)

Ketika sumber daya Azure OpenAI berada di **tenant yang berbeda** daripada tenant default, teruskan `tenant_id` secara eksplisit ke kredensial. Hal ini umum terjadi dalam skenario pengembangan/dan pengujian ketika tenant asal pengembang berbeda dari tenant sumber daya.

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

## Migrasi klien asinkron — sebelumnya/sesudahnya

Sebelumnya (usang):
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

Sesudahnya:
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

## Migrasi sinkron penuh — sebelumnya/sesudahnya

Sebelumnya (lama — Azure OpenAI Chat Completions):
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

Sesudahnya (Responses API — endpoint Azure OpenAI v1):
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

## Streaming (sinkron)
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

## Streaming (asinkron)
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

## Streaming aplikasi web — bentuk backend-ke-frontend

Saat memigrasikan aplikasi web yang mengalirkan SSE/JSONL ke frontend, format serialisasi **backend** berubah. Rancang keluaran backend baru agar mempertahankan pola akses frontend yang sudah ada, sehingga frontend tidak perlu diubah.

**Sebelumnya** — backend Chat Completions biasanya menserialisasi `choices[0]` dict setiap potongan:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
Frontend membaca: `response.delta.content` (jalur bertingkat ke dalam objek choice).

**Sesudahnya** — backend Responses API menghasilkan bentuk minimal yang mempertahankan jalur akses frontend yang sama:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
Frontend tetap membaca `response.delta.content` — **frontend tidak perlu diubah**.

> **Wawasan utama**: Bentuk streaming Responses API (`event.type` + `event.delta`) secara mendasar berbeda dari Chat Completions (`chunk.choices[0].delta.content`). Namun, kontrak backend-ke-frontend sepenuhnya Anda tentukan. Sesuaikan bentuk keluaran backend dengan yang sudah diharapkan frontend.

## Urutan peristiwa streaming

Ketika `stream: true`, API mengeluarkan peristiwa dengan urutan berikut:
1. `response.created` – objek respons diinisialisasi
2. `response.in_progress` – pembuatan dimulai
3. `response.output_item.added` – item keluaran dibuat
4. `response.content_part.added` – bagian konten dimulai
5. `response.output_text.delta` – potongan teks (– beberapa, masing-masing memiliki `delta: string`)
6. `response.output_text.done` – pembuatan teks selesai
7. `response.content_part.done` – bagian konten selesai
8. `response.output_item.done` – item keluaran selesai
9. `response.completed` – seluruh respons selesai

Untuk streaming teks dasar, tangani hanya `response.output_text.delta` (untuk potongan teks) dan `response.completed` (untuk penyelesaian).

## Penanganan kesalahan streaming di aplikasi web

Saat melakukan streaming di aplikasi web, bungkus iterasi asinkron dengan `try/except` dan hasilkan kesalahan sebagai JSON agar frontend dapat menampilkannya dengan baik (misalnya, batas laju, kegagalan sementara):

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

> **Mengapa ini penting**: Azure OpenAI mengembalikan `429 Too Many Requests` saat pembatasan laju. Tanpa `try/except`, respons streaming terhenti tanpa pemberitahuan. Dengan ini, frontend menerima `{"error": "Too Many Requests"}` dan dapat menampilkan permintaan untuk mencoba lagi.

## Jenis peristiwa streaming (Python SDK)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## Format percakapan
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

## Penanganan kesalahan filter konten

Struktur isi kesalahan berubah dari Chat Completions ke Responses API.

Sebelumnya (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Sesudahnya (Responses API):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Perbedaan utama:
- `innererror` pembungkusnya **dihilangkan** — detail filter konten kini berada di tingkat teratas `error.body`.
- `content_filter_result` (tunggal) → `content_filters` (larik jamak) yang berisi `content_filter_results` (bentuk jamak) di dalam setiap entri.
- Setiap entri dalam `content_filters` mencakup `blocked`, `source_type`dan `content_filter_results` dengan detail per kategori (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

Bentuk lengkap isi kesalahan filter konten Responses API:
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

## Migrasi HTTP mentah (requests/httpx)

Jika aplikasi memanggil REST Azure OpenAI secara langsung alih-alih menggunakan SDK:

Sebelumnya (Chat Completions):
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

Sesudahnya (Responses API):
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

> **Catatan**: `output_text` adalah properti kemudahan pada objek `Response` SDK Python. Respons JSON REST mentah tidak memiliki bidang `output_text` tingkat teratas — teks berada di `output[0].content[0].text`.

## Percakapan multi-giliran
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

Multi-giliran dengan tipe konten (eksplisit `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### Multi-giliran melalui `previous_response_id` (alternatif)

Alih-alih mengelola larik percakapan sendiri, Anda dapat merangkai respons
di sisi server menggunakan `previous_response_id`. API menyimpan setiap respons dan
secara otomatis menambahkan giliran sebelumnya di awal.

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

**Kapan menggunakan yang mana:**

| Pendekatan | Kelebihan | Kekurangan |
|---|---|---|
| `input` larik (manual) | Kontrol penuh atas riwayat; dapat memangkas/atau merangkum; tidak memerlukan penyimpanan sisi server (`store=False`) | Lebih banyak kode; Anda mengelola lariknya |
| `previous_response_id` | Kode lebih sederhana; perangkaian otomatis | Memerlukan `store=True` (default); percakapan disimpan di sisi server; riwayat tidak dapat diubah di antara giliran |

> **Catatan migrasi:** Sebagian besar aplikasi Chat Completions sudah mengelola larik pesan sendiri, jadi mengonversinya ke `input` larik merupakan migrasi 1:1 yang lebih langsung. Gunakan `previous_response_id` untuk kode baru atau jika Anda tidak perlu memanipulasi riwayat percakapan.

## Model penalaran seri O (o1, o3-mini, o3, o4-mini)

Model seri O memiliki batasan parameter khusus saat dimigrasikan ke Responses API.

### Pemetaan parameter untuk seri O

| Chat Completions (seri O) | Responses API | Catatan |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | Atur ke tinggi (4096+) — token penalaran dihitung dalam batas |
| `reasoning_effort` | `reasoning.effort` | Pertahankan apa adanya jika ada (rendah/sedang/tinggi) |
| `temperature` | Hapus atau atur ke `1` | Seri O hanya menerima `1` |
| `top_p` | Hapus | Tidak didukung pada seri O |
| `seed` | Hapus | Tidak didukung di Responses API |

### Seri O sebelumnya/sesudahnya

Sebelumnya (Chat Completions dengan seri O):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

Sesudahnya (Responses API):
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

> **Catatan**: Model seri O mungkin menahan keluaran selama penalaran sebelum mengeluarkan delta teks. Streaming tetap berfungsi, tetapi peristiwa pertama `response.output_text.delta` mungkin tiba dengan jeda lebih lama daripada pada model GPT.

## Mengakses token penalaran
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

> **Penting**: Gunakan `max_output_tokens=1000` (bukan 50–200) untuk memperhitungkan proses penalaran internal model penalaran. Model menggunakan token penalaran secara internal sebelum menghasilkan keluaran akhir.

## Keluaran terstruktur — JSON Schema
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

- Tentukan fungsi di `tools` dengan format **Responses API datar** — `name`, `description`, dan `parameters` di tingkat teratas (bukan bersarang di bawah `function`).
- Ketika model meminta untuk memanggil alat, jalankan alat tersebut di aplikasi Anda dan sertakan hasil alat dalam permintaan berikutnya sebagai item `function_call_output` di dalam `input`.
- Buat skema seminimal mungkin; validasi input sebelum eksekusi.
- Saat menggunakan `strict: true`, semua properti harus dicantumkan di `required` dan `additionalProperties: false` wajib ada.

> **⚠️ `pydantic_function_tool()` tidak kompatibel**: Helper `openai.pydantic_function_tool()` tetap menghasilkan format bertingkat lama dari Chat Completions (`{"type": "function", "function": {"name": ...}}`). Jangan gunakan dengan `responses.create()`. Tentukan skema alat secara manual atau tulis pembungkus untuk meratakan keluarannya.

### Format definisi alat

Responses API menggunakan format alat **datar** — `name`, `description`, `parameters` adalah kunci tingkat teratas (bukan bersarang di bawah `function`).

**Sebelumnya (Chat Completions — bertingkat):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**Sesudahnya (Responses API — datar):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

Contoh lengkap:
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

Dengan `strict: true` (penerapan skema):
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

### Siklus bolak-balik pemanggilan alat (jalankan dan kembalikan hasil)

Ketika model meminta pemanggilan alat, gunakan `response.output` item + `function_call_output` — **bukan** pola Chat Completions `role: assistant` + `role: tool` .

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

### Contoh pemanggilan alat few-shot

Saat memberikan contoh few-shot pemanggilan alat di `input`, gunakan `function_call` dan `function_call_output` item. ID harus dimulai dengan `fc_`.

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

## Input gambar

Tipe item konten gambar berubah dari `image_url` menjadi `input_image`, dan URL berubah dari objek bertingkat menjadi string datar.

### Input gambar — sebelumnya (Chat Completions)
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

### Input gambar — sesudahnya (Responses API, URL)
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

### Input gambar — sesudahnya (Responses API, base64)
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

> **Perubahan utama**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (objek bertingkat) → `"image_url": "..."` (string datar — URL HTTPS atau `data:image/...;base64,...` URI data), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) migrasi

**Periksa versi MAF Anda terlebih dahulu** — migrasi bergantung pada apakah Anda menggunakan MAF 1.0.0+ atau beta sebelum 1.0.0/rc.

Untuk memeriksa: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

Di MAF 1.0.0+, `OpenAIChatClient` **sudah menggunakan Responses API** — tidak perlu migrasi.

Jika basis kode menggunakan `OpenAIChatCompletionClient` (lama yang menggunakan `chat.completions.create`), ganti dengan `OpenAIChatClient`:

Sebelumnya:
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

Sesudahnya:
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

### MAF sebelum 1.0.0 (rilis beta/rc)

Di MAF sebelum 1.0.0, `OpenAIChatClient` menggunakan Chat Completions. Tingkatkan ke `agent-framework-openai>=1.0.0` yang `OpenAIChatClient` menggunakan Responses API secara default.

> **Catatan**: Kelas `Agent`, `MCPStreamableHTTPTool`dan API MAF lainnya tidak berubah — hanya impor dan instansiasi kelas klien yang berubah.

## LangChain (`langchain-openai`) migrasi

Tambahkan `use_responses_api=True` ke `ChatOpenAI()`. Perbarui juga akses konten pesan dari `.content` menjadi `.text`.

Sebelumnya:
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

Sesudahnya:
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

> **Perubahan utama**: (1) `use_responses_api=True` di konstruktor, (2) `.content` → `.text` pada pesan respons.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->