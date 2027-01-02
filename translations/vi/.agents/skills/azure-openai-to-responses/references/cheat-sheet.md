# Tờ ghi nhớ về Responses API (Python + Azure OpenAI)

> Tất cả đoạn mã dưới đây giả định rằng `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` và `client` đã được khởi tạo (xem phần thiết lập client).

## Yêu cầu cơ bản
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## Thiết lập client — EntraID (được khuyến nghị)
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

## Thiết lập client — khóa API
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## Thiết lập client bất đồng bộ — EntraID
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

## Thiết lập client bất đồng bộ — EntraID với tenant được chỉ định rõ ràng (đa tenant)

Khi tài nguyên Azure OpenAI nằm trong một **tenant khác** với tenant mặc định, hãy truyền `tenant_id` rõ ràng vào thông tin xác thực. Trường hợp này thường gặp trong các kịch bản phát triển/và kiểm thử, khi tenant chính của nhà phát triển khác với tenant của tài nguyên.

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

## Di chuyển client bất đồng bộ — trước/sau

Trước (không còn được dùng):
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

Sau:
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

## Di chuyển toàn bộ sang chế độ đồng bộ — trước/sau

Trước (cũ — Azure OpenAI Chat Completions):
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

Sau (Responses API — điểm cuối Azure OpenAI v1):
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

## Truyền phát (đồng bộ)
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

## Truyền phát (bất đồng bộ)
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

## Truyền phát ứng dụng web — cấu trúc từ backend đến frontend

Khi di chuyển một ứng dụng web truyền SSE/JSONL đến frontend, định dạng **tuần tự hóa của backend** sẽ thay đổi. Hãy thiết kế đầu ra mới của backend để giữ nguyên cách truy cập hiện có của frontend, nhờ đó frontend không cần thay đổi.

**Trước** — backend Chat Completions thường tuần tự hóa từng đoạn thành `choices[0]` dict:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
Frontend đọc: `response.delta.content` (đường dẫn lồng sâu trong đối tượng choice).

**Sau** — backend Responses API phát ra cấu trúc tối giản, giữ nguyên đường dẫn truy cập của frontend:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
Frontend vẫn đọc `response.delta.content` — **không cần thay đổi frontend**.

> **Điểm mấu chốt**: Cấu trúc truyền phát của Responses API (`event.type` + `event.delta`) về cơ bản khác với Chat Completions (`chunk.choices[0].delta.content`). Tuy nhiên, hợp đồng từ backend đến frontend là do bạn định nghĩa. Hãy định dạng đầu ra backend sao cho khớp với những gì frontend đang mong đợi.

## Trình tự sự kiện truyền phát

Khi `stream: true`API phát ra các sự kiện theo thứ tự sau:
1. `response.created` – khởi tạo đối tượng response
2. `response.in_progress` – bắt đầu tạo nội dung
3. `response.output_item.added` – tạo mục đầu ra
4. `response.content_part.added` – bắt đầu phần nội dung
5. `response.output_text.delta` – các đoạn văn bản (– có nhiều đoạn, mỗi đoạn có `delta: string`)
6. `response.output_text.done` – hoàn tất tạo văn bản
7. `response.content_part.done` – hoàn tất phần nội dung
8. `response.output_item.done` – hoàn tất mục đầu ra
9. `response.completed` – hoàn tất toàn bộ response

Đối với truyền phát văn bản cơ bản, chỉ cần xử lý `response.output_text.delta` (cho các đoạn văn bản) và `response.completed` (khi hoàn tất).

## Xử lý lỗi truyền phát trong ứng dụng web

Khi truyền phát trong ứng dụng web, hãy bọc vòng lặp lặp bất đồng bộ trong `try/except` và trả về lỗi dưới dạng JSON để frontend có thể hiển thị chúng một cách phù hợp (ví dụ: giới hạn tốc độ, lỗi tạm thời):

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

> **Vì sao điều này quan trọng**: Azure OpenAI trả về `429 Too Many Requests` khi bị giới hạn tốc độ. Nếu không có `try/except`, response truyền phát sẽ âm thầm dừng lại. Khi có nó, frontend nhận được `{"error": "Too Many Requests"}` và có thể hiển thị lời nhắc thử lại.

## Các loại sự kiện truyền phát (SDK Python)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## Định dạng hội thoại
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

## Xử lý lỗi bộ lọc nội dung

Cấu trúc phần thân lỗi đã thay đổi từ Chat Completions sang Responses API.

Trước (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Sau (Responses API):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

Các điểm khác biệt chính:
- `innererror` lớp bao bọc **đã bị loại bỏ** — thông tin chi tiết về bộ lọc nội dung hiện nằm ở cấp cao nhất của `error.body`.
- `content_filter_result` (dạng số ít) → `content_filters` (mảng dạng số nhiều) chứa `content_filter_results` (dạng số nhiều) bên trong mỗi mục.
- Mỗi mục trong `content_filters` bao gồm `blocked`, `source_type`, và `content_filter_results` cùng thông tin chi tiết theo từng danh mục (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

Cấu trúc đầy đủ phần thân lỗi bộ lọc nội dung của Responses API:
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

## Di chuyển HTTP thô (requests/httpx)

Nếu ứng dụng gọi trực tiếp REST API của Azure OpenAI thay vì dùng SDK:

Trước (Chat Completions):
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

Sau (Responses API):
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

> **Lưu ý**: `output_text` là thuộc tính tiện ích trong đối tượng `Response` của SDK Python. Phản hồi JSON REST thô không có trường cấp cao nhất `output_text` — văn bản nằm tại `output[0].content[0].text`.

## Hội thoại nhiều lượt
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

Nhiều lượt có kiểu nội dung (rõ ràng `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### Nhiều lượt thông qua `previous_response_id` (phương án thay thế)

Thay vì tự quản lý mảng hội thoại, bạn có thể nối tiếp các response
phía máy chủ bằng cách dùng `previous_response_id`. API lưu từng response và
tự động thêm các lượt trước đó vào đầu.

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

**Nên dùng cách nào:**

| Phương thức | Ưu điểm | Nhược điểm |
|---|---|---|
| `input` mảng (thủ công) | Toàn quyền kiểm soát lịch sử; có thể cắt bớt/hoặc tóm tắt; không cần lưu trữ phía máy chủ (`store=False`) | Nhiều mã hơn; bạn tự quản lý mảng |
| `previous_response_id` | Mã đơn giản hơn; tự động nối tiếp | Yêu cầu `store=True` (mặc định); hội thoại được lưu phía máy chủ; không thể chỉnh sửa lịch sử giữa các lượt |

> **Lưu ý khi di chuyển:** Hầu hết ứng dụng Chat Completions đã tự quản lý mảng message, vì vậy chuyển đổi sang mảng `input` là cách di chuyển 1:1 trực tiếp hơn. Hãy dùng `previous_response_id` cho mã mới hoặc khi bạn không cần thao tác với lịch sử hội thoại.

## Các mô hình suy luận dòng O (o1, o3-mini, o3, o4-mini)

Các mô hình dòng O có những ràng buộc tham số riêng khi di chuyển sang Responses API.

### Ánh xạ tham số cho dòng O

| Chat Completions (dòng O) | Responses API | Ghi chú |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | Đặt ở mức cao (4096+) — token suy luận được tính vào giới hạn |
| `reasoning_effort` | `reasoning.effort` | Giữ nguyên nếu có (thấp/trung bình/cao) |
| `temperature` | Xóa hoặc đặt thành `1` | Dòng O chỉ chấp nhận `1` |
| `top_p` | Xóa | Không được hỗ trợ trên dòng O |
| `seed` | Xóa | Không được hỗ trợ trong Responses API |

### Dòng O trước/sau

Trước (Chat Completions với dòng O):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

Sau (Responses API):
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

> **Lưu ý**: Các mô hình dòng O có thể đệm đầu ra trong lúc suy luận trước khi phát ra các delta văn bản. Truyền phát vẫn hoạt động, nhưng sự kiện `response.output_text.delta` đầu tiên có thể đến trễ hơn so với các mô hình GPT.

## Truy cập token suy luận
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

> **Quan trọng**: Hãy dùng `max_output_tokens=1000` (chứ không phải 50–200) để tính đến quá trình suy luận nội bộ của các mô hình suy luận. Mô hình sử dụng token suy luận nội bộ trước khi tạo đầu ra cuối cùng.

## Đầu ra có cấu trúc — JSON Schema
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

## Sử dụng công cụ

- Định nghĩa hàm trong `tools` theo **định dạng Responses API phẳng** — `name`, `description`, và `parameters` ở cấp cao nhất (không lồng bên dưới `function`).
- Khi mô hình yêu cầu gọi một công cụ, hãy thực thi công cụ đó trong ứng dụng của bạn rồi đưa kết quả công cụ vào yêu cầu tiếp theo dưới dạng một `function_call_output` mục bên trong `input`.
- Giữ schema ở mức tối giản; xác thực đầu vào trước khi thực thi.
- Khi dùng `strict: true`, tất cả thuộc tính phải được liệt kê trong `required` và `additionalProperties: false` là bắt buộc.

> **⚠️ `pydantic_function_tool()` không tương thích**: Trình trợ giúp `openai.pydantic_function_tool()` vẫn tạo định dạng lồng cũ của Chat Completions (`{"type": "function", "function": {"name": ...}}`). Không dùng nó với `responses.create()`. Hãy tự định nghĩa schema công cụ hoặc viết một lớp bọc để làm phẳng đầu ra.

### Định dạng định nghĩa công cụ

Responses API sử dụng định dạng công cụ **phẳng** — `name`, `description`, `parameters` là các khóa cấp cao nhất (không lồng bên dưới `function`).

**Trước (Chat Completions — lồng):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**Sau (Responses API — phẳng):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

Ví dụ đầy đủ:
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

Với `strict: true` (thực thi schema):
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

### Quy trình gọi công cụ khứ hồi (thực thi và trả về kết quả)

Khi mô hình yêu cầu gọi công cụ, hãy dùng `response.output` mục + `function_call_output` — **không dùng** mẫu của Chat Completions `role: assistant` + `role: tool` .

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

### Ví dụ few-shot về lời gọi công cụ

Khi cung cấp ví dụ few-shot về lời gọi công cụ trong `input`, hãy dùng `function_call` và `function_call_output` mục. ID phải bắt đầu bằng `fc_`.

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

## Đầu vào hình ảnh

Loại mục nội dung hình ảnh đổi từ `image_url` sang `input_image`, còn URL chuyển từ đối tượng lồng thành chuỗi phẳng.

### Đầu vào hình ảnh — trước (Chat Completions)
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

### Đầu vào hình ảnh — sau (Responses API, URL)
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

### Đầu vào hình ảnh — sau (Responses API, base64)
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

> **Các thay đổi chính**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (đối tượng lồng) → `"image_url": "..."` (chuỗi phẳng — URL HTTPS hoặc `data:image/...;base64,...` URI dữ liệu), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) di chuyển

**Trước tiên, hãy kiểm tra phiên bản MAF** — cách di chuyển tùy thuộc vào việc bạn đang dùng MAF 1.0.0+ hay bản beta trước 1.0.0/rc.

Để kiểm tra: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

Trong MAF 1.0.0+, `OpenAIChatClient` **đã sử dụng Responses API** — không cần di chuyển.

Nếu mã nguồn sử dụng `OpenAIChatCompletionClient` (cũ, vốn dùng `chat.completions.create`), hãy thay thế bằng `OpenAIChatClient`:

Trước:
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

Sau:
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

### MAF trước 1.0.0 (bản beta/các bản phát hành rc)

Trong MAF trước 1.0.0, `OpenAIChatClient` đã dùng Chat Completions. Hãy nâng cấp lên `agent-framework-openai>=1.0.0` mà `OpenAIChatClient` mặc định sử dụng Responses API.

> **Lưu ý**: Các `Agent`, `MCPStreamableHTTPTool`và API MAF khác vẫn không đổi — chỉ có phần nhập và khởi tạo lớp client thay đổi.

## LangChain (`langchain-openai`) di chuyển

Thêm `use_responses_api=True` vào `ChatOpenAI()`. Đồng thời cập nhật cách truy cập nội dung message từ `.content` sang `.text`.

Trước:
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

Sau:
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

> **Các thay đổi chính**: (1) `use_responses_api=True` trong hàm khởi tạo, (2) `.content` → `.text` trên các message response.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->