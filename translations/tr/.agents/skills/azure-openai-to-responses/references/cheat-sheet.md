# Responses API Başvuru Rehberi (Python + Azure OpenAI)

> Aşağıdaki tüm kod parçacıkları şunların `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` ve `client` önceden başlatıldığını varsayar (istemci kurulumuna bakın).

## Temel istek
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## İstemci kurulumu — EntraID (önerilen)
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

## İstemci kurulumu — API anahtarı
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## Eşzamansız istemci kurulumu — EntraID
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

## Açık tenant ile eşzamansız istemci kurulumu — EntraID (çok kiracılı)

Azure OpenAI kaynağı varsayılandan **farklı bir kiracıdaysa** kimlik bilgisine açıkça iletin. Bu, geliştiricinin ana kiracısının kaynak kiracısından farklı olduğu geliştirme `tenant_id` senaryolarında yaygındır. Kimlik bilgisine açıkça iletin. Bu, geliştiricinin ana kiracısının kaynak kiracısından farklı olduğu geliştirme/test senaryolarında yaygındır.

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

## Eşzamansız istemci geçişi — önce/sonra

Önce (kullanımdan kaldırılmış):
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

Sonra:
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

## Tam eşzamanlı geçiş — önce/sonra

Önce (eski — Azure OpenAI Chat Completions):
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

Sonra (Responses API — Azure OpenAI v1 uç noktası):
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

## Akış (eşzamanlı)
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

## Akış (eşzamansız)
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

## Web uygulamasında akış — arka uçtan ön uca veri biçimi

Bir web uygulamasını ön uca SSE/JSONL akışı sağlayacak şekilde geçirirken, **arka uç serileştirme biçimi** değişir. Ön ucun değişiklik gerektirmemesi için yeni arka uç çıktısını, ön ucun mevcut erişim kalıplarını koruyacak şekilde tasarlayın.

**Önce** — Chat Completions arka ucu genellikle her parçanın `choices[0]` sözlüğünü serileştirirdi:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
Ön uç okuması: `response.delta.content` (seçim nesnesindeki derin yol).

**Sonra** — Responses API arka ucu, aynı ön uç erişim yolunu koruyan minimal bir biçim üretir:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
Ön uç hâlâ şunu okur `response.delta.content` — **ön uçta değişiklik gerekmez**.

> **Temel bilgi**: Responses API akış biçimi (`event.type` + `event.delta`) temelden farklıdır; Chat Completions biçimiyle aynı değildir (`chunk.choices[0].delta.content`). Ancak arka uçtan ön uca sözleşmeyi siz belirlersiniz. Arka uç çıktısını, ön ucun zaten beklediği biçime göre düzenleyin.

## Akış olaylarının sırası

şu olduğunda `stream: true`, API olayları şu sırayla üretir:
1. `response.created` – yanıt nesnesi başlatıldı
2. `response.in_progress` – üretim başladı
3. `response.output_item.added` – çıktı öğesi oluşturuldu
4. `response.content_part.added` – içerik bölümü başladı
5. `response.output_text.delta` – metin parçaları (birden çok; her birinde `delta: string`)
6. `response.output_text.done` – metin üretimi tamamlandı
7. `response.content_part.done` – içerik bölümü tamamlandı
8. `response.output_item.done` – çıktı öğesi tamamlandı
9. `response.completed` – yanıtın tamamı tamamlandı

Temel metin akışı için yalnızca şunları işleyin: `response.output_text.delta` (metin parçaları için) ve `response.completed` (tamamlanma için).

## Web uygulamalarında akış hatalarının işlenmesi

Bir web uygulamasında akış sağlarken eşzamansız yinelemeyi şununla sarın: `try/except` ve hataları JSON olarak iletin; böylece ön uç bunları düzgün biçimde gösterebilir (ör. hız sınırı aşımları, geçici hatalar):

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

> **Bunun önemi**: Azure OpenAI, hız sınırlaması sırasında `429 Too Many Requests` döndürür. Şu olmadan `try/except`, akış yanıtı sessizce sonlanır. Bununla ön uç `{"error": "Too Many Requests"}` alır ve yeniden deneme istemi gösterebilir.

## Akış olay türleri (Python SDK'sı)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## Konuşma biçimi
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

## İçerik filtresi hatalarının işlenmesi

Hata gövdesinin yapısı, Chat Completions'tan Responses API'ye geçerken değişti.

Önce (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Sonra (Responses API):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Temel farklar:
- `innererror` sarmalayıcı **kaldırıldı** — içerik filtresi ayrıntıları artık en üst düzeyde `error.body`.
- `content_filter_result` (tekil) → `content_filters` (çoğul dizi) içeren `content_filter_results` (çoğul) her girdinin içinde.
- Her girdi `content_filters` şunları içerir `blocked`, `source_type`ve `content_filter_results` kategori başına ayrıntılarla birlikte (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

Responses API içerik filtresi hata gövdesinin tam biçimi:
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

## Ham HTTP geçişi (requests/httpx)

Uygulama SDK'yı kullanmak yerine Azure OpenAI REST API'sini doğrudan çağırıyorsa:

Önce (Chat Completions):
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

Sonra (Responses API):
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

> **Not**: `output_text` Python SDK'sının `Response` nesnesindeki bir kolaylık özelliğidir. Ham REST JSON yanıtında üst düzey bir `output_text` alanı yoktur — metin şu konumdadır: `output[0].content[0].text`.

## Birden çok turlu konuşma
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

İçerik türü belirtilen, birden çok turlu konuşma (açık `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### kullanarak birden çok turlu konuşma `previous_response_id` (alternatif)

Konuşma dizisini kendiniz yönetmek yerine yanıtları zincirleyebilirsiniz
sunucu tarafında `previous_response_id`. API her yanıtı saklar ve
önceki turları otomatik olarak başa ekler.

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

**Hangisi ne zaman kullanılmalı:**

| Yaklaşım | Artılar | Eksiler |
|---|---|---|
| `input` dizi (elle) | Geçmiş üzerinde tam denetim; geçmişi kısaltabilir/özetleyebilirsiniz; sunucu tarafında depolama gerekmez (`store=False`) | Daha fazla kod; diziyi siz yönetirsiniz |
| `previous_response_id` | Daha basit kod; otomatik zincirleme | Gerektirir `store=True` (varsayılan); konuşma sunucu tarafında saklanır; turlar arasında geçmiş değiştirilemez |

> **Geçiş notu:** Chat Completions kullanan uygulamaların çoğu kendi ileti dizisini zaten yönetir; bu nedenle `input` dizisine dönüştürmek, bire bir geçiş için daha doğrudan bir seçenektir. Yeni kod yazarken veya konuşma geçmişini düzenlemeniz gerekmiyorsa `previous_response_id` kullanın.

## O serisi akıl yürütme modelleri (o1, o3-mini, o3, o4-mini)

O serisi modellerde, Responses API'ye geçiş sırasında dikkate alınması gereken benzersiz parametre kısıtlamaları vardır.

### O serisi için parametre eşlemesi

| Chat Completions (O serisi) | Responses API | Notlar |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | yüksek olarak ayarlayın (4096+) — akıl yürütme belirteçleri sınıra dahildir |
| `reasoning_effort` | `reasoning.effort` | Varsa olduğu gibi bırakın (low/medium/high) |
| `temperature` | Kaldırın veya şuna ayarlayın `1` | O serisi yalnızca şunu kabul eder `1` |
| `top_p` | Kaldırın | O serisinde desteklenmiyor |
| `seed` | Kaldırın | Responses API'de desteklenmiyor |

### O serisi — önce/sonra

Önce (O serisiyle Chat Completions):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

Sonra (Responses API):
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

> **Not**: O serisi modeller, metin deltalarını göndermeden önce akıl yürütme sırasında çıktıyı arabelleğe alabilir. Akış yine çalışır, ancak ilk `response.output_text.delta` olay GPT modellerine kıyasla daha uzun bir gecikmeyle gelebilir.

## Akıl yürütme belirteçlerine erişme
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

> **Önemli**: şunu kullanın `max_output_tokens=1000` (50–200 değil) akıl yürütme modellerinin dahili akıl yürütme sürecini hesaba katmak için. Model, nihai çıktıyı oluşturmadan önce dahili olarak akıl yürütme belirteçlerini kullanır.

## Yapılandırılmış çıktı — JSON Schema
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

## Araç kullanımı

- İşlevleri şurada tanımlayın: `tools` ve **düz Responses API biçimini** — `name`, `description`, ayrıca `parameters` en üst düzeyde (şunun içine yerleştirmeyin: `function`).
- Model bir aracı çağırmak istediğinde, uygulamanızda aracı çalıştırın ve araç sonucunu sonraki isteğe bir `function_call_output` öğesi olarak ekleyin `input`.
- Şemaları minimal tutun; yürütmeden önce girdileri doğrulayın.
- kullanırken `strict: true`, tüm özellikler şurada listelenmelidir: `required` ve `additionalProperties: false` zorunludur.

> **⚠️ `pydantic_function_tool()` uyumsuzdur**: yardımcı işlev `openai.pydantic_function_tool()` hâlâ eski, iç içe Chat Completions biçimini oluşturur (`{"type": "function", "function": {"name": ...}}`). Bunu `responses.create()`ile kullanmayın. Araç şemalarını elle tanımlayın veya çıktıyı düzleştirmek için bir sarmalayıcı yazın.

### Araç tanımı biçimi

Responses API bir **düz** araç biçimi kullanır — `name`, `description`, `parameters` üst düzey anahtarlardır (şunun içine yerleştirilmez: `function`).

**Önce (Chat Completions — iç içe):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**Sonra (Responses API — düz):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

Tam örnek:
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

Şununla `strict: true` (şema zorlaması):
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

### Araç çağrısı gidiş-dönüşü — sonuçları yürütme ve döndürme (sonuçları yürütme ve döndürme)

Model bir araç çağrısı istediğinde şunları kullanın: `response.output` öğeleri + `function_call_output` — **şunu değil:** Chat Completions `role: assistant` + `role: tool` kalıbını.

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

### Az örnekli araç çağrısı örnekleri

Araç çağrılarının az örnekli örneklerini sağlarken `input`, şunları kullanın: `function_call` ve `function_call_output` öğeleri. Kimlikler şu değerle başlamalıdır: `fc_`.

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

## Görüntü girdisi

Görüntü içerik öğelerinin türü şundan `image_url` şuna `input_image`değişir ve URL, iç içe bir nesneden düz bir dizeye dönüşür.

### Görüntü girdisi — önce (Chat Completions)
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

### Görüntü girdisi — sonra (Responses API, URL)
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

### Görüntü girdisi — sonra (Responses API, base64)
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

> **Temel değişiklikler**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (iç içe nesne) → `"image_url": "..."` (düz dize — HTTPS URL'si veya `data:image/...;base64,...` data URI), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) geçişi

**Önce MAF sürümünüzü kontrol edin** — geçiş, MAF 1.0.0+ sürümünü mü yoksa 1.0.0 öncesi beta sürümünü mü kullandığınıza bağlıdır/rc.

Kontrol etmek için: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

MAF 1.0.0+ sürümünde, `OpenAIChatClient` **zaten Responses API'yi kullanır** — geçiş gerekmez.

Kod tabanında eski `OpenAIChatCompletionClient` (kullanılıyorsa; bu `chat.completions.create`)kullanır, onu şununla değiştirin: `OpenAIChatClient`:

Önce:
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

Sonra:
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

### MAF 1.0.0 öncesi (beta/rc sürümleri)

MAF'ın 1.0.0 öncesi sürümlerinde, `OpenAIChatClient` Chat Completions kullanır. Şuna yükseltin: `agent-framework-openai>=1.0.0` burada `OpenAIChatClient` varsayılan olarak Responses API'yi kullanır.

> **Not**: Şu `Agent`, `MCPStreamableHTTPTool`ve diğer MAF API'leri değişmeden kalır — yalnızca istemci sınıfının içe aktarımı ve örneği oluşturma şekli değişir.

## LangChain (`langchain-openai`) geçişi

Şunu ekleyin: `use_responses_api=True` şuraya `ChatOpenAI()`. Ayrıca ileti içeriğine erişimi şundan `.content` şuna güncelleyin: `.text`.

Önce:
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

Sonra:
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

> **Temel değişiklikler**: (1) `use_responses_api=True` kurucuda, (2) `.content` → `.text` yanıt iletilerinde.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->