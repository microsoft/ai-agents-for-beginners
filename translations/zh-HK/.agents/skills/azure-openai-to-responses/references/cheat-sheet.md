# Responses API 速查表 (Python + Azure OpenAI)

> 以下所有程式碼片段均假設 `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` 及 `client` 已完成初始化 (請參閱用戶端設定).

## 基本請求
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## 用戶端設定 — EntraID (建議)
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

## 用戶端設定 — API 金鑰
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## 非同步用戶端設定 — EntraID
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

## 非同步用戶端設定 — EntraID（明確指定租用戶） (多租用戶)

當 Azure OpenAI 資源位於 <strong>不同的租用戶</strong> 中時，請明確傳入 `tenant_id` 給認證。這在開發和/測試情境中很常見，因為開發人員的主租用戶與資源租用戶不同。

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

## 非同步用戶端遷移 — 之前/之後

之前 (已棄用):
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

之後：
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

## 完整同步遷移 — 之前/之後

之前 (舊版 — Azure OpenAI Chat Completions):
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

之後 (Responses API — Azure OpenAI v1 端點):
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

## 串流 (同步)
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

## 串流 (非同步)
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

## 網頁應用程式串流 — 後端至前端的資料格式

將串流 SSE/JSONL 傳送至前端的網頁應用程式遷移時， <strong>後端序列化格式</strong> 會有所改變。設計新的後端輸出時，應保留前端現有的存取方式，這樣前端就毋須修改。

<strong>之前</strong> — Chat Completions 後端通常會將每個區塊的 `choices[0]` 序列化為 dict：
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
前端讀取： `response.delta.content` (深入存取 choice 物件中的路徑).

<strong>之後</strong> — Responses API 後端會輸出精簡格式，同時保留相同的前端存取路徑：
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
前端仍會讀取 `response.delta.content` — <strong>毋須修改前端</strong>.

> <strong>重要提示</strong>: Responses API 的串流格式 (`event.type` + `event.delta`) 與 Chat Completions 有根本上的不同 (`chunk.choices[0].delta.content`)。不過，後端至前端的合約由你自行定義。請調整後端輸出格式，以符合前端現有的預期。

## 串流事件順序

當 `stream: true`時，API 會依次發出以下事件：
1. `response.created` – 回應物件已初始化
2. `response.in_progress` – 生成已開始
3. `response.output_item.added` – 輸出項目已建立
4. `response.content_part.added` – 內容部分已開始
5. `response.output_text.delta` – 文字區塊 (– 可有多個，每個都有 `delta: string`)
6. `response.output_text.done` – 文字生成已完成
7. `response.content_part.done` – 內容部分已完成
8. `response.output_item.done` – 輸出項目已完成
9. `response.completed` – 整個回應已完成

如要進行基本文字串流，只需處理 `response.output_text.delta` (文字區塊事件) 以及 `response.completed` (完成事件).

## 網頁應用程式中的串流錯誤處理

在網頁應用程式中進行串流時，請將非同步迭代包在 `try/except` 中，並以 JSON 格式傳回錯誤，讓前端可以妥善顯示錯誤 (例如速率限制、暫時性故障):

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

> <strong>為何這很重要</strong>: Azure OpenAI 在速率限制期間會傳回 `429 Too Many Requests` 。如果沒有 `try/except`，串流回應便會無聲無息地中斷。有了它，前端就會收到 `{"error": "Too Many Requests"}` 並可顯示重試提示。

## 串流事件類型 (Python SDK)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## 對話格式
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

## 內容篩選器錯誤處理

錯誤主體結構由 Chat Completions 改為 Responses API。

之前 (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

之後 (Responses API):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

主要差異：
- `innererror` 包裝層已 <strong>移除</strong> — 內容篩選器詳細資料現在位於 `error.body`.
- `content_filter_result` (單一項目) → `content_filters` (多項陣列) 內，而該陣列 `content_filter_results` (包含多個項目) ，每個項目內都有相關資料。
- 中的每個項目 `content_filters` 均包含 `blocked`, `source_type`以及 `content_filter_results` 各類別的詳細資料 (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

完整的 Responses API 內容篩選器錯誤主體格式：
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

## 原始 HTTP 遷移 (requests/httpx)

如果應用程式直接呼叫 Azure OpenAI REST API，而非使用 SDK：

之前 (Chat Completions):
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

之後 (Responses API):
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

> <strong>注意</strong>: `output_text` 是 Python SDK 的 `Response` 物件上的便利屬性。原始 REST JSON 回應沒有頂層的 `output_text` 欄位 — 文字位於 `output[0].content[0].text`.

## 多輪對話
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

採用內容類型的多輪對話 (明確 `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### 透過 `previous_response_id` (的替代方法)

除了自行管理對話陣列外，你亦可以在伺服器端串連回應
使用 `previous_response_id`。API 會儲存每個回應，並
自動在前面加上先前的對話輪次。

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

**如何選擇:**

| 方式 | 優點 | 缺點 |
|---|---|---|
| `input` 陣列 (手動) | 完全控制對話記錄；可以修剪/或摘要；毋須伺服器端儲存 (`store=False`) | 程式碼較多；需要自行管理陣列 |
| `previous_response_id` | 程式碼較簡潔；自動串連 | 需要 `store=True` (預設值)；對話會儲存在伺服器端；無法在不同對話輪次之間修改記錄 |

> **遷移注意事項:** 大部分 Chat Completions 應用程式已自行管理訊息陣列，因此改用 `input` 陣列遷移較直接，可一對一轉換。新程式碼或毋須操作對話記錄時，請使用 `previous_response_id` 。

## O 系列推理模型 (o1、o3-mini、o3、o4-mini)

將 O 系列模型遷移至 Responses API 時，參數有獨特的限制。

### O 系列的參數對應

| Chat Completions (O 系列) | Responses API | 備註 |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | 將 (4096+) 設為較高值 — 推理 token 會計入限制 |
| `reasoning_effort` | `reasoning.effort` | 如有設定，請保留原值 (低/中/高) |
| `temperature` | 移除或設為 `1` | O 系列只接受 `1` |
| `top_p` | 移除 | O 系列不支援 |
| `seed` | 移除 | Responses API 不支援 |

### O 系列遷移前/之後

之前 (使用 O 系列的 Chat Completions):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

之後 (Responses API):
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

> <strong>注意</strong>: O 系列模型可能會在推理期間緩衝輸出，之後才發出文字增量。串流仍然有效，但第一個 `response.output_text.delta` 事件可能會比 GPT 模型延遲更久才抵達。

## 存取推理 token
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

> <strong>重要</strong>: 請使用 `max_output_tokens=1000` (而非 50–200) 以計入推理模型的內部推理程序。模型會先在內部使用推理 token，然後才生成最終輸出。

## 結構化輸出 — JSON Schema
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

## 工具使用

- 在 `tools` 中定義函式，並採用 **Responses API 的扁平格式** — `name`, `description`，而且將 `parameters` 放在頂層 (而非巢狀於 `function`).
- 模型要求呼叫工具時，請在應用程式中執行工具，並在下一個請求中以 `function_call_output` 項目形式加入工具結果 `input`.
- 請盡量精簡結構描述；執行前先驗證輸入。
- 使用 `strict: true`時，所有屬性都必須列於 `required` 中，而 `additionalProperties: false` 則為必填。

> **⚠️ `pydantic_function_tool()` 不相容**: 這個 `openai.pydantic_function_tool()` 輔助程式仍會產生舊版 Chat Completions 的巢狀格式 (`{"type": "function", "function": {"name": ...}}`)。請勿將它用於 `responses.create()`。請手動定義工具結構描述，或編寫包裝程式將輸出攤平。

### 工具定義格式

Responses API 使用 <strong>扁平的</strong> 工具格式 — `name`, `description`, `parameters` 是頂層鍵 (而非巢狀於 `function`).

**之前 (Chat Completions — 巢狀格式):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**之後 (Responses API — 扁平格式):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

完整範例：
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

使用 `strict: true` (結構描述強制執行):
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

### 工具呼叫往返流程 (執行並傳回結果)

模型要求呼叫工具時，請使用 `response.output` 項目加上 `function_call_output` — <strong>而非</strong> Chat Completions 的 `role: assistant` + `role: tool` 模式。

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

### 少樣本工具呼叫範例

在 `input`中提供工具呼叫的少樣本範例時，請使用 `function_call` 及 `function_call_output` 項目。ID 必須以 `fc_`.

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

## 圖像輸入

圖像內容項目的類型會由 `image_url` 改為 `input_image`，而 URL 亦會由巢狀物件改為扁平字串。

### 圖像輸入 — 之前 (Chat Completions)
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

### 圖像輸入 — 之後 (Responses API，URL)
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

### 圖像輸入 — 之後 (Responses API，base64)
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

> <strong>主要變更</strong>: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (巢狀物件) → `"image_url": "..."` (扁平字串 — HTTPS URL 或 `data:image/...;base64,...` data URI), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) 遷移

**請先確認 MAF 版本** — 遷移方式取決於你使用的是 MAF 1.0.0+，還是 1.0.0 之前的 beta 版本/或 rc 版本。

檢查方法： `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

在 MAF 1.0.0+ 中， `OpenAIChatClient` **已使用 Responses API** — 毋須遷移。

如果程式碼庫使用舊版的 `OpenAIChatCompletionClient` (（其使用 `chat.completions.create`)），請將它替換為 `OpenAIChatClient`:

之前：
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

之後：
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

### MAF 1.0.0 之前 (beta/及 rc 版本)

在 1.0.0 之前的 MAF 版本中， `OpenAIChatClient` 使用 Chat Completions。請升級至 `agent-framework-openai>=1.0.0` ，其中 `OpenAIChatClient` 預設使用 Responses API。

> <strong>注意</strong>: 這項 `Agent`, `MCPStreamableHTTPTool`及其他 MAF API 均維持不變 — 只有用戶端類別的匯入和實例化方式有所改變。

## LangChain (`langchain-openai`) 遷移

將 `use_responses_api=True` 加入至 `ChatOpenAI()`。另外，亦要將訊息內容的存取方式由 `.content` 改為 `.text`.

之前：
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

之後：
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

> <strong>主要變更</strong>: (1) `use_responses_api=True` 在建構函式中， (2) `.content` → `.text` 在回應訊息上。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->