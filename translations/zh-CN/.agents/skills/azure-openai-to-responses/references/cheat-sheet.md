# Responses API 速查表 (Python + Azure OpenAI)

> 以下所有代码片段均假定 `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` 和 `client` 已完成初始化 (请参阅客户端设置).

## 基本请求
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## 客户端设置 — EntraID (推荐)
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

## 客户端设置 — API 密钥
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## 异步客户端设置 — EntraID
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

## 异步客户端设置 — 显式指定租户的 EntraID (多租户)

当 Azure OpenAI 资源位于 <strong>不同的租户中</strong> 而非默认租户时，请将 `tenant_id` 显式传递给凭据。这在开发和/测试场景中很常见，因为开发者的主租户与资源租户不同。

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

## 异步客户端迁移 — 迁移前/迁移后

迁移前 (已弃用):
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

迁移后：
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

## 完整同步迁移 — 迁移前/迁移后

迁移前 (旧版 — Azure OpenAI Chat Completions):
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

迁移后 (Responses API — Azure OpenAI v1 终结点):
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

## 流式传输 (同步)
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

## 流式传输 (异步)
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

## Web 应用流式传输 — 后端到前端的数据结构

将流式传输 SSE/JSONL 到前端的 Web 应用迁移时， <strong>后端序列化格式</strong> 会发生变化。设计新的后端输出时，应保留前端现有的访问方式，这样前端就无需更改。

<strong>迁移前</strong> — Chat Completions 后端通常会将每个数据块序列化为 `choices[0]` 字典：
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
前端读取： `response.delta.content` (choice 对象中的深层路径).

<strong>迁移后</strong> — Responses API 后端会输出最精简的数据结构，同时保留相同的前端访问路径：
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
前端仍读取 `response.delta.content` — <strong>无需更改前端</strong>.

> <strong>关键要点</strong>: Responses API 的流式传输数据结构 (`event.type` + `event.delta`) 与 Chat Completions 有根本区别 (`chunk.choices[0].delta.content`)。但后端到前端的契约由你定义。调整后端输出结构，使其符合前端现有的预期。

## 流式传输事件顺序

在 `stream: true`时，API 会按以下顺序发出事件：
1. `response.created` – 初始化响应对象
2. `response.in_progress` – 开始生成
3. `response.output_item.added` – 创建输出项
4. `response.content_part.added` – 开始内容部分
5. `response.output_text.delta` – 文本块 (（多个，每个都有 `delta: string`)
6. `response.output_text.done` – 文本生成完成
7. `response.content_part.done` – 内容部分完成
8. `response.output_item.done` – 输出项完成
9. `response.completed` – 完整响应完成

对于基本文本流式传输，只需处理 `response.output_text.delta` (文本块事件) 以及 `response.completed` (完成事件).

## Web 应用中的流式传输错误处理

在 Web 应用中进行流式传输时，请将异步迭代包装在 `try/except` 中，并将错误作为 JSON 传递，以便前端妥善显示 (例如，速率限制、暂时性故障):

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

> <strong>这为何重要</strong>: Azure OpenAI 在速率限制时会返回 `429 Too Many Requests` 。如果没有 `try/except`，流式响应会悄然中断。有了它，前端就能收到 `{"error": "Too Many Requests"}` 并显示重试提示。

## 流式传输事件类型 (Python SDK)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## 对话格式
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

## 内容筛选器错误处理

错误正文结构从 Chat Completions 更改为 Responses API。

迁移前 (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

迁移后 (Responses API):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

主要区别：
- `innererror` 包装层 <strong>已移除</strong> — 内容筛选器详细信息现在位于 `error.body`.
- `content_filter_result` (单数对象) → `content_filters` (复数数组) 其中包含 `content_filter_results` (复数对象) （位于每个条目中）。
- 中的每个条目 `content_filters` 都包含 `blocked`, `source_type`以及 `content_filter_results` 各类别的详细信息 (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

完整的 Responses API 内容筛选器错误正文结构：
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

## 原始 HTTP 迁移 (requests/httpx)

如果应用直接调用 Azure OpenAI REST API，而不使用 SDK：

迁移前 (Chat Completions):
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

迁移后 (Responses API):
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

> <strong>注意</strong>: `output_text` 是 Python SDK 的 `Response` 对象上的便捷属性。原始 REST JSON 响应没有顶层 `output_text` 字段 — 文本位于 `output[0].content[0].text`.

## 多轮对话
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

内容类型多轮对话 (显式 `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### 通过以下方式进行多轮对话： `previous_response_id` (替代方案)

无需自行管理对话数组，你可以在服务器端串联响应
使用 `previous_response_id`。API 会存储每个响应，并
自动添加此前的对话轮次。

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

**如何选择:**

| 方案 | 优点 | 缺点 |
|---|---|---|
| `input` 数组 (手动) | 完全控制历史记录；可以裁剪/或总结；无需服务器端存储 (`store=False`) | 代码更多；需要自行管理数组 |
| `previous_response_id` | 代码更简单；自动串联 | 需要 `store=True` (默认)；对话存储在服务器端；无法在不同轮次之间修改历史记录 |

> **迁移说明:** 大多数 Chat Completions 应用已自行管理消息数组，因此转换为 `input` 数组是更直接的一对一迁移。新代码或不需要操作对话历史记录时，请使用 `previous_response_id` 。

## O 系列推理模型 (o1、o3-mini、o3、o4-mini)

迁移到 Responses API 时，O 系列模型有独特的参数限制。

### O 系列参数映射

| Chat Completions (O 系列) | Responses API | 说明 |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | 设置较高的 (4096+) — 推理令牌计入限制 |
| `reasoning_effort` | `reasoning.effort` | 如果存在则保持不变 (低/中/高) |
| `temperature` | 移除或设置为 `1` | O 系列仅接受 `1` |
| `top_p` | 移除 | O 系列不支持 |
| `seed` | 移除 | Responses API 不支持 |

### O 系列迁移前/迁移后

迁移前 (使用 O 系列的 Chat Completions):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

迁移后 (Responses API):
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

> <strong>注意</strong>: O 系列模型可能会在推理期间缓冲输出，然后才发出文本增量。流式传输仍可正常工作，但第一个 `response.output_text.delta` 事件可能会比 GPT 模型的延迟更长。

## 访问推理令牌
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

> <strong>重要</strong>: 请使用 `max_output_tokens=1000` (而不是 50–200) 以将模型的内部推理过程考虑在内。模型会先在内部使用推理令牌，然后生成最终输出。

## 结构化输出 — JSON Schema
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

## 工具调用

- 在 `tools` 中定义函数，并使用 **扁平的 Responses API 格式** — `name`, `description`，并将 `parameters` 放在顶层 (而非嵌套在 `function`).
- 模型要求调用工具时，请在应用中执行该工具，并在下一次请求中将工具结果作为 `function_call_output` 项包含在 `input`.
- 中。保持架构精简；执行前验证输入。
- 使用 `strict: true`时，所有属性都必须列在 `required` 中，并且 `additionalProperties: false` 是必需的。

> **⚠️ `pydantic_function_tool()` 不兼容**: 该 `openai.pydantic_function_tool()` 辅助程序仍会生成旧版 Chat Completions 嵌套格式 (`{"type": "function", "function": {"name": ...}}`)。不要将其用于 `responses.create()`。请手动定义工具架构，或编写包装程序来扁平化输出。

### 工具定义格式

Responses API 使用 <strong>扁平的</strong> 工具格式 — `name`, `description`, `parameters` 是顶层键 (而非嵌套在 `function`).

**迁移前 (Chat Completions — 嵌套格式):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**迁移后 (Responses API — 扁平格式):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

完整示例：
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

使用 `strict: true` (架构强制):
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

### 工具调用往返 (执行并返回结果)

模型请求调用工具时，请使用 `response.output` 项 + `function_call_output` — <strong>而不是</strong> Chat Completions 的 `role: assistant` + `role: tool` 模式。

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

### 少样本工具调用示例

在 `input`中提供工具调用的少样本示例时，请使用 `function_call` 和 `function_call_output` 项。ID 必须以 `fc_`.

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

## 开头。

图像内容项的类型从 `image_url` 更改为 `input_image`，URL 也从嵌套对象改为扁平字符串。

### 图像输入 — 迁移前 (Chat Completions)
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

### 图像输入 — 迁移后 (Responses API，URL)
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

### 图像输入 — 迁移后 (Responses API，base64)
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

> <strong>主要变化</strong>: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (嵌套对象) → `"image_url": "..."` (扁平字符串 — HTTPS URL 或 `data:image/...;base64,...` 数据 URI), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) 迁移

**请先检查 MAF 版本** — 迁移方式取决于你使用的是 MAF 1.0.0+ 还是 1.0.0 之前的 beta 版/或 rc 版。

检查方法： `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

在 MAF 1.0.0+ 中， `OpenAIChatClient` **已使用 Responses API** — 无需迁移。

如果代码库使用旧版 `OpenAIChatCompletionClient` (（其使用 `chat.completions.create`)），请将其替换为 `OpenAIChatClient`:

迁移前：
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

迁移后：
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

### MAF 1.0.0 之前的版本 (beta/或 rc 版本)

在 1.0.0 之前的 MAF 版本中， `OpenAIChatClient` 使用 Chat Completions。请升级到 `agent-framework-openai>=1.0.0` ，该版本的 `OpenAIChatClient` 默认使用 Responses API。

> <strong>注意</strong>: 其余 `Agent`, `MCPStreamableHTTPTool`以及其他 MAF API 均保持不变 — 仅客户端类的导入和实例化方式有所更改。

## LangChain (`langchain-openai`) 迁移

添加 `use_responses_api=True` 到 `ChatOpenAI()`。此外，还需将消息内容的访问方式从 `.content` 更新为 `.text`.

迁移前：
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

迁移后：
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

> <strong>主要变化</strong>: (1) `use_responses_api=True` 在构造函数中， (2) `.content` → `.text` 在响应消息上。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->