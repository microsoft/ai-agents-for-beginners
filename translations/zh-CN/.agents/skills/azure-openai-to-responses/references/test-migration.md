# 测试基础设施迁移

将代码库从 Chat Completions 迁移到 Responses API 时， <strong>测试会以可预见的方式失败</strong>. 本参考指南介绍需要修复的内容。

---

## 模拟流式响应 (Python pytest)

### 核心模拟类

```python
class MockResponseEvent:
    """Simulates a Responses API streaming event."""
    def __init__(self, event_type: str, delta: str | None = None):
        self.type = event_type
        self.delta = delta

class AsyncResponseIterator:
    """Async iterator that yields Responses API streaming events from a string answer."""
    def __init__(self, answer: str):
        self.event_index = 0
        self.events = []
        for i, word in enumerate(answer.split(" ")):
            # Preserve whitespace: prepend space to all words except the first
            if i > 0:
                word = " " + word
            self.events.append(MockResponseEvent("response.output_text.delta", delta=word))
        self.events.append(MockResponseEvent("response.completed"))

    def __aiter__(self):
        return self

    async def __anext__(self):
        if self.event_index < len(self.events):
            event = self.events[self.event_index]
            self.event_index += 1
            return event
        raise StopAsyncIteration
```

### 根据消息内容路由模拟响应

真实应用会根据提示提供不同的答案。根据 `input` (而非 `messages`):

```python
async def mock_acreate(*args, **kwargs):
    # Responses API uses 'input' not 'messages'
    last_message = kwargs.get("input", [])[-1]["content"]
    if last_message == "What is the capital of France?":
        return AsyncResponseIterator("The capital of France is Paris.")
    elif last_message == "What is the capital of Germany?":
        return AsyncResponseIterator("The capital of Germany is Berlin.")
    else:
        raise ValueError(f"Unexpected message: {last_message}")
```

### 猴补丁路径

| 客户端类型 | 猴补丁路径 |
|-------------|------------------|
| `AsyncOpenAI` | `openai.resources.responses.AsyncResponses.create` |
| `OpenAI` (同步) | `openai.resources.responses.Responses.create` |

> <strong>之前</strong> (Chat Completions): `openai.resources.chat.AsyncCompletions.create`
> <strong>之后</strong> (Responses): `openai.resources.responses.AsyncResponses.create`

### 完整的 fixture 示例

```python
@pytest.fixture
def mock_openai_responses(monkeypatch):
    # ... MockResponseEvent and AsyncResponseIterator classes here ...

    async def mock_acreate(*args, **kwargs):
        last_message = kwargs.get("input", [])[-1]["content"]
        if last_message == "What is the capital of France?":
            return AsyncResponseIterator("The capital of France is Paris.")
        else:
            raise ValueError(f"Unexpected message: {last_message}")

    monkeypatch.setattr("openai.resources.responses.AsyncResponses.create", mock_acreate)
```

---

## 1. 更新模拟 fixture

将 `ChatCompletionChunk`式模拟替换为上面的 `MockResponseEvent` / `AsyncResponseIterator` 模式。主要变化：

| 之前 (Chat Completions 模拟) | 之后 (Responses 模拟) |
|-------------------------------|------------------------|
| `openai.types.chat.ChatCompletionChunk(...)` | `MockResponseEvent(event_type, delta)` |
| `choices[0].delta.content` | `event.delta` |
| `finish_reason="stop"` 在分块中 | `event.type == "response.completed"` |
| Azure 专用 `prompt_filter_results` 分块 | 完全移除 |
| Azure 专用 `content_filter_results` 每个选项 | 完全移除 |
| `kwargs.get("messages")` 在模拟中 | `kwargs.get("input")` 在模拟中 |

---

## 2. 更新快照 / 黄金文件

如果测试套件使用快照测试 (例如 `pytest-snapshot`、syrupy 或手动编写的 JSONL 快照)，则预期输出的结构会发生变化：

<strong>之前</strong> (Chat Completions 流式 JSONL):
```jsonl
{"delta": {"content": null, "function_call": null, "refusal": null, "role": "assistant", "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {}}
{"delta": {"content": "The", "function_call": null, "refusal": null, "role": null, "tool_calls": null}, "finish_reason": null, "index": 0, "logprobs": null, "content_filter_results": {"hate": {"filtered": false, "severity": "safe"}, ...}}
{"delta": {"content": null, ...}, "finish_reason": "stop", "index": 0, "logprobs": null, "content_filter_results": {}}
```

<strong>之后</strong> (Responses API 流式 JSONL):
```jsonl
{"delta": {"content": "The"}}
{"delta": {"content": " capital"}}
{"delta": {"content": null}, "finish_reason": "stop"}
```

新结构简单得多——没有 `function_call`, `refusal`, `role`, `tool_calls`, `index`, `logprobs`或 `content_filter_results` 字段。更新或重新生成所有快照文件。

> <strong>提示</strong>: 迁移后运行测试，并使用 `--snapshot-update` (pytest-snapshot) 或 `--update-snapshots` (syrupy) 自动重新生成快照。

---

## 3. 更新测试断言

常见的断言失效情况：

| 旧断言 | 问题 | 新断言 |
|--------------|---------|---------------|
| `client._azure_ad_token_provider is not None` | `AsyncOpenAI` 没有 `_azure_ad_token_provider` 属性 | `isinstance(client, AsyncOpenAI)` 以及 `"/openai/v1/" in str(client.base_url)` |
| `client.api_version == "2024-..."` | 没有 `api_version` 在 `OpenAI`/`AsyncOpenAI` | 完全移除 |
| `isinstance(client, AsyncAzureOpenAI)` | 客户端类型已更改 | `isinstance(client, AsyncOpenAI)` |

---

## 4. 更新测试 fixture 中的环境变量

测试通常通过 `monkeypatch.setenv`设置环境变量。请更新以下内容：

| 旧环境变量 | 新环境变量 | 备注 |
|-------------|-------------|-------|
| `AZURE_OPENAI_CLIENT_ID` | `AZURE_CLIENT_ID` | Azure Identity SDK 的标准约定 |
| `AZURE_OPENAI_VERSION` | 移除 | 不需要 `api_version` 即可 |
| `AZURE_OPENAI_API_VERSION` | 移除 | 不需要 `api_version` 即可 |
| `AZURE_OPENAI_ENDPOINT` | `AZURE_OPENAI_ENDPOINT` | 保留 (仍是必需项，用于 `base_url`) |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | `AZURE_OPENAI_CHAT_DEPLOYMENT` | 保留 (的部署名称 `model` 参数) |

---

## 5. 搜索需要迁移的测试代码

```bash
# Test-specific legacy patterns
rg "ChatCompletionChunk" tests/
rg "AsyncCompletions\.create" tests/
rg "chat\.completions" tests/
rg "_azure_ad_token_provider" tests/
rg "prompt_filter_results" tests/
rg "content_filter_results" tests/
rg "AZURE_OPENAI_VERSION|AZURE_OPENAI_API_VERSION" tests/
rg "AZURE_OPENAI_CLIENT_ID" tests/
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->