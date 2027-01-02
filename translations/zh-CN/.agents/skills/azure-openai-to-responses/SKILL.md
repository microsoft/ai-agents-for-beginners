---
name: azure-openai-to-responses
license: MIT
---
# 将 Azure OpenAI Chat Completions Python 应用迁移到 Responses API

> **权威指南——请严格遵循**
>
> 此技能用于将使用 Azure OpenAI Chat Completions 的 Python 代码库
> 迁移到统一的 Responses API。请严格遵循这些说明。
> 不要自行推测参数映射或编造 API 形式。

---

## 触发条件

当用户希望执行以下操作时，启用此技能：
- 将 Python 应用从 Azure OpenAI Chat Completions 迁移到 Responses API
- 将 Python OpenAI SDK 用法升级为面向 Azure OpenAI 的最新 API 形式
- 为 GPT-5 或更新模型准备 Python 代码，这些模型在 Azure 上要求使用 Responses
- 从 `AzureOpenAI`/`AsyncAzureOpenAI` 切换到标准 `OpenAI`/`AsyncOpenAI` 使用 v1 终结点的客户端
- 修复与 `AzureOpenAI` 构造函数相关的弃用警告，或 `api_version`

---

## ⚠️ 模型兼容性——请先检查

> **迁移之前，请确认 Azure OpenAI 部署支持 Responses API.**

### 1. 对部署进行冒烟测试 (最快)

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

try:
    resp = client.responses.create(
        model=os.environ["AZURE_OPENAI_DEPLOYMENT"],
        input="ping",
        max_output_tokens=50,
        store=False,
    )
    print(f"✅ Deployment supports Responses API: {resp.output_text}")
except Exception as e:
    print(f"❌ Deployment does NOT support Responses API: {e}")
```

> <strong>注意</strong>: `max_output_tokens` 具有 **至少为 16 的** Azure OpenAI 值。低于 16 的值会返回 400 错误。冒烟测试建议使用 50 以上。

如果返回 404，则表示该部署的模型尚不支持 Responses——请查看下方参考资料，或重新部署受支持的模型。

### 2. 检查你所在区域的可用模型 (建议)

运行内置的模型兼容性工具，查看你所在区域中支持 Responses API 的模型：

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

此工具会实时查询 Azure ARM，并显示兼容性矩阵——哪些模型支持 Responses、结构化输出、工具等。使用 `--filter gpt-5.1,gpt-5.2` 以缩小结果范围，或使用 `--json` 进行脚本处理。

### 3. 完整模型支持参考

- <strong>实时查询</strong>: `python migrate.py models` (参见上文——针对特定区域，始终保持最新)
- <strong>浏览可用性</strong>: [模型摘要表和区域可用性](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- <strong>快速入门与指南</strong>: **https://aka.ms/openai/start**

### ⚠️ 较旧模型的限制

> <strong>警告</strong>: 较旧模型 (即早于 `gpt-4.1`) 的模型可能无法完整支持 Responses API 的所有功能。
>
> 较旧模型的已知限制：
> - **`reasoning` 参数**: 许多非推理模型不支持。只有在原始代码中已使用 `reasoning` 时，才迁移此参数。
> - **`seed` 参数**: Responses API 完全不支持——请从所有请求中移除。
> - **通过 `text.format`**: 较旧模型可能无法可靠地强制执行 `strict: true` JSON 架构。
> - <strong>工具编排</strong>: GPT-5+ 会在内部推理过程中编排工具调用。较旧模型仍可在 Responses 上运行，但缺少这种深度集成。
> - <strong>温度参数限制</strong>: 迁移到 `gpt-5`时，必须省略 temperature，或将其设为 `1`。较旧模型没有此限制。

### O 系列推理模型 (o1、o3-mini、o3、o4-mini)

O 系列模型有独特的参数限制。迁移面向 O 系列模型的应用时：

- **`temperature`**: 必须为 `1` (或省略)。O 系列模型不接受其他值。
- **`max_completion_tokens` → `max_output_tokens`**: 使用 Azure 专属 `max_completion_tokens` 的应用必须切换到 `max_output_tokens`。请设置较高的值 (4096+) ，因为推理令牌也计入限制。
- **`reasoning_effort`**: 如果应用使用 `reasoning_effort` (低/中/高)，请保留该设置——Responses API 对 O 系列模型支持此参数。
- <strong>流式传输行为</strong>: O 系列模型可能会缓冲输出，直到推理完成后才发出文本增量事件。流式传输仍然有效，但首次 `response.output_text.delta` 的到达时间可能比 GPT 模型更长。
- **`top_p`**: O 系列不支持——如果存在，请移除。
- <strong>工具使用</strong>: O 系列模型通过 Responses API 对工具的支持与 GPT 模型相同，但工具调用编排质量因模型而异。

**操作——主动提供模型建议**: 在扫描阶段，检查应用使用的模型 (部署名称、环境变量、配置)。如果模型早于 `gpt-4.1` (（不是 gpt-4.1+）)，请主动告知用户：
- 在当前模型上，迁移可支持基本文本、聊天、流式传输和工具功能。
- 较新的模型 (`gpt-5.1`, `gpt-5.2`) 提供更好的工具编排、结构化输出强制执行、推理和跨区域可用性。
- 用户可在方便时考虑升级其部署——这不会阻碍迁移。

不要因模型版本而阻止或拒绝迁移。此建议仅供参考。

### GitHub Models 不支持 Responses API

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) 不支持 Responses API.**

如果代码库中有 GitHub Models 代码路径 (请查找 `base_url` 指向 `models.github.ai` 或 `models.inference.ai.azure.com`), <strong>在迁移过程中将其完全移除</strong> 。Responses API 要求使用 Azure OpenAI、OpenAI 或兼容的本地终结点 (例如支持 Responses 的 Ollama).

扫描期间的操作：
- 标记所有需要移除的 GitHub Models 代码路径。

---

## 框架迁移

许多应用会在 OpenAI 之上使用更高层级的框架。迁移这些应用时，需要更改的是框架自身的 API，而不仅仅是底层 OpenAI 调用。

### Microsoft Agent Framework (MAF)

**请先检查 MAF 版本** ——迁移方式取决于你使用的是 MAF 1.0.0+，还是 1.0.0 之前的 beta/或 rc 版本。

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **已使用 Responses API** ——无需迁移。如果代码库使用旧版 `OpenAIChatCompletionClient` (（它使用 `chat.completions.create`)），请将其替换为 `OpenAIChatClient`.

| 迁移前 | 迁移后 |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

检查版本的方法： `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF 1.0.0 之前 (beta/rc 版本)

在 MAF 1.0.0 之前的版本中， `OpenAIChatClient` 使用 Chat Completions。请升级到 `agent-framework-openai>=1.0.0` ，其中 `OpenAIChatClient` 默认使用 Responses API。

无需其他更改—— `Agent` 和工具 API 保持不变。

### LangChain (`langchain-openai`)

添加 `use_responses_api=True` 到 `ChatOpenAI()`。同时将响应访问方式从 `.content` 改为 `.text`.

| 迁移前 | 迁移后 |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

完整的迁移前后代码示例，请参阅/。 [cheat-sheet.md](./references/cheat-sheet.md).

---

## 前端迁移指南

> **Responses API 属于服务器端事项.** 迁移 Python 后端；除非后端只是简单透传，否则前端的 HTTP 契约应保持不变——如果确实只是简单透传，可考虑采用 Responses 请求格式以消除转换层。如果前端使用客户端密钥直接调用 OpenAI，请先将这些调用移至后端。

### `@microsoft/ai-chat-protocol` 弃用

此 `@microsoft/ai-chat-protocol` npm 包已弃用，应替换为 [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream)。如果在前端遇到它：

1. 替换 CDN script 标签：
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. 移除 `AIChatProtocolClient` 实例化 (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. 将 `client.getStreamedCompletion(messages)` 替换为直接 `fetch()` 调用后端流式传输终结点。
4. 将 `for await (const response of result)` 替换为 `for await (const chunk of readNDJSONStream(response.body))`.
5. 将属性访问方式从 `response.delta.content` / `response.error` 改为 `chunk.delta.content` / `chunk.error`.

---

## 目标

- 枚举所有针对 Azure OpenAI 使用 Chat Completions 或旧版 Completions 的 Python 调用点。
- 提出 Python 代码库的迁移计划和执行顺序。
- 进行安全、最小化的修改，以切换到 Responses API。
- 更新调用方以使用 Responses 输出架构；不添加向后兼容包装器。
- 运行测试/和 lint；修复迁移导致的简单问题。
- 准备小规模、易于审查的变更集，并提供包含差异的最终摘要 (不要提交).

---

## 护栏

- 仅修改 git 工作区内的文件。切勿在工作区外写入。
- 不要保留向后兼容垫片；将代码迁移到新的 API 形式。
- 不要留下墓碑式的/过渡注释或备份文件。
- 如果之前使用了流式语义，则予以保留；否则使用非流式方式。
- 如果处于审批模式，运行命令或进行网络调用前请先征得批准。
- 不要运行 `git add`/`git commit`/`git push`；仅生成工作树编辑。

---

## 步骤 0：Azure OpenAI 客户端迁移 (前提条件)

如果代码库使用 `AzureOpenAI` 或 `AsyncAzureOpenAI` 构造函数，请先迁移到标准 `OpenAI` / `AsyncOpenAI` 构造函数。Azure 专属构造函数已弃用，弃用时间为 `openai>=1.108.1`.

### 为什么使用 v1 API 路径？

新的 `/openai/v1` 终结点使用标准 `OpenAI()` 客户端，而不是 `AzureOpenAI()`，无需提供 `api_version` 参数，并且在 OpenAI 和 Azure OpenAI 上的工作方式完全相同。同一客户端代码可面向未来——无需管理版本。

### 主要更改

| 迁移前 | 迁移后 |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | 完全移除 |

### 清理检查清单

- 移除 `api_version` 客户端构造中的参数。
- 移除 `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` 环境变量：从 `.env`、应用设置和 Bicep/基础架构文件中移除。
- 重命名 `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` 在 `.env`、应用设置、Bicep/基础架构和测试夹具中进行重命名 (（遵循 Azure Identity SDK 标准约定）).
- 确保 `openai>=1.108.1` 在 `requirements.txt` 或 `pyproject.toml`.

### 环境变量迁移

| 旧环境变量 | 操作 | 备注 |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | <strong>移除</strong> | 使用 v1 终结点时 `api_version` 不需要 |
| `AZURE_OPENAI_API_VERSION` | <strong>移除</strong> | 同上 |
| `AZURE_OPENAI_CLIENT_ID` | <strong>重命名</strong> → `AZURE_CLIENT_ID` | Azure Identity SDK 对 `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | <strong>的标准约定</strong> | 保留 `base_url` 构造仍然需要 |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | <strong>保留</strong> | 用作 `model` 参数，传入 `responses.create` |
| `AZURE_OPENAI_API_KEY` | <strong>保留</strong> | 用作 `api_key` 基于密钥的身份验证 |

客户端设置代码示例 (同步、异步、EntraID、API 密钥、多租户)请参阅 [cheat-sheet.md](./references/cheat-sheet.md).

---

## 步骤 1：检测旧版调用点

运行 [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) 脚本，查找所有需要迁移的调用点：

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

也可以手动运行以下搜索——每个匹配项都是迁移目标：

```bash
# Legacy API calls (must rewrite)
rg "chat\.completions\.create"
rg "ChatCompletion\.create"
rg "Completion\.create"

# Deprecated Azure client constructors (must replace)
rg "AzureOpenAI\("
rg "AsyncAzureOpenAI\("

# Response shape access patterns (must update)
rg "choices\[0\]\.message\.content"
rg "choices\[0\]\.delta\.content"
rg "choices\[0\]\.message\.function_call"
rg "choices\[0\]\.message\.tool_calls"

# Tool definitions in old nested format (must flatten)
rg '"function":\s*{\s*"name"'
rg "pydantic_function_tool"

# Tool results in old format (must convert to function_call_output)
rg '"role":\s*"tool"'
rg '"tool_call_id"'

# Deprecated parameters (must remove or rename)
rg "response_format"
rg "max_tokens\b"        # rename to max_output_tokens
rg "['\"]seed['\"]"      # remove entirely

# Deprecated env vars (clean up)
rg "AZURE_OPENAI_API_VERSION|AZURE_OPENAI_VERSION"
rg "AZURE_OPENAI_CLIENT_ID"  # should be AZURE_CLIENT_ID

# GitHub Models endpoints (must remove — Responses API not supported)
rg "models\.github\.ai|models\.inference\.ai\.azure"

# Framework-level legacy patterns (must update)
rg "OpenAIChatCompletionClient"  # MAF 1.0.0+: replace with OpenAIChatClient
rg "ChatOpenAI\(" | grep -v "use_responses_api"  # LangChain: needs use_responses_api=True

# Test infrastructure (must update)
rg "ChatCompletionChunk|AsyncCompletions\.create" tests/
rg "_azure_ad_token_provider" tests/
rg "prompt_filter_results|content_filter_results" tests/
rg "choices\[0\]" tests/

# Content filter error body access (must update — structure changed)
rg 'innererror.*content_filter_result|error\.body\["innererror"\]'
rg "content_filter_result\[" # old singular form — now content_filter_results (plural) inside content_filters array

# Raw HTTP calls to Chat Completions endpoint (must update URL)
rg "/openai/deployments/.*/chat/completions"
rg "api-version="
```

### 启发式规则 (检测并重写)

- **Chat Completions 客户端**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Azure 客户端构造函数**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- <strong>工具</strong>: 将函数调用工具定义从嵌套格式转换 (`{"type": "function", "function": {"name": ...}}`) 为扁平的 Responses 格式 (`{"type": "function", "name": ...}`)；使用 `tool_choice`；将工具结果作为 `{"type": "function_call_output", "call_id": ..., "output": ...}` 项返回 (而不是 `{"role": "tool", ...}`).
- <strong>工具往返调用</strong>: 当模型返回函数调用时，追加 `response.output` 条目到对话中 (而不是手动 `{"role": "assistant", "tool_calls": [...]}` 字典)，然后为每个结果追加 `function_call_output` 条目。
- <strong>少样本工具示例</strong>: 如果对话包含硬编码的工具调用示例，请将其转换为 `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` 条目。ID 必须以 `fc_`.
- **`pydantic_function_tool()`**: 此辅助函数仍会生成旧的嵌套格式，且 <strong>不兼容</strong> 与 `responses.create()`。请替换为手动工具定义或扁平化包装器。
- <strong>多轮对话</strong>: 在应用中维护对话历史；通过 `input` 条目传入之前的轮次。
- <strong>格式</strong>: 将 Chat 顶层的 `response_format` 替换为 `text.format` 在 Responses 中的对应项。规范形式： `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- <strong>内容条目</strong>: 将 Chat `content[].type: "text"` 替换为 Responses `content[].type: "input_text"` 用于用户/和 system 轮次。
- <strong>图像内容条目</strong>: 将 Chat `content[].type: "image_url"` 替换为 Responses `content[].type: "input_image"`。 `image_url` 字段从嵌套对象 `{"url": "..."}` 变为扁平字符串。请参阅速查表中的迁移前后示例。/迁移后的示例。
- <strong>推理力度</strong>: **仅在 `reasoning` 原始代码中已存在时才迁移**.
- <strong>内容过滤器错误处理</strong>: 错误正文结构已更改。Chat Completions 使用 `error.body["innererror"]["content_filter_result"]` (单数形式)；Responses API 使用 `error.body["content_filters"][0]["content_filter_results"]` (复数形式，且位于数组中)。访问 `innererror` 的代码将引发 `KeyError`。请改写为使用新的路径。
- **原始 HTTP 调用**: 如果应用直接调用 Azure OpenAI REST API (通过 `requests`, `httpx`等方式) 使用 `/openai/deployments/{name}/chat/completions?api-version=...`，请改写为 `/openai/v1/responses`。请求正文也会更改： `messages` → `input`，添加 `max_output_tokens` 和 `store: false`，移除 `api-version` 查询参数。响应正文也会更改： `choices[0].message.content` → `output[0].content[0].text` (注意： `output_text` 是 SDK 提供的便捷属性，在原始 REST JSON 中不存在).

---

## 步骤 2：应用迁移

### 迁移说明 (Chat Completions → Responses)

- <strong>迁移原因</strong>: Responses 是用于文本、工具和流式传输的统一 API；Chat Completions 已过时。使用 GPT-5 时，必须使用 Responses 才能获得最佳性能。
- **HTTP**: Azure 端点从 `/openai/deployments/{name}/chat/completions` 切换为 `/openai/v1/responses`.
- <strong>字段</strong>: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` 保持不变。
- <strong>格式</strong>: `response_format` → `text.format` 为正确的对象。
- <strong>内容条目</strong>: 将 Chat `content[].type: "text"` 替换为 Responses `content[].type: "input_text"` 用于 system/和 user 轮次。
- <strong>图像内容条目</strong>: 将 Chat `content[].type: "image_url"` 替换为 Responses `content[].type: "input_image"`。将 `image_url` 字段从 `{"image_url": {"url": "..."}}` 扁平化为 `{"image_url": "..."}` (纯字符串——可以是 HTTPS URL，也可以是 `data:image/...;base64,...` data URI).

### 参数映射参考

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (条目数组) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (对象) |
| `temperature` | `temperature` (保持不变) |
| `stop` | `stop` (保持不变) |
| `frequency_penalty` | `frequency_penalty` (保持不变) |
| `presence_penalty` | `presence_penalty` (保持不变) |
| `tools` / 函数调用 | `tools` (保持不变) |
| `seed` | <strong>移除</strong> (不受支持) |
| `store` | `store` (设置为 `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (扁平字符串) |

如需查看完整的迁移前/后代码示例，请参阅 [cheat-sheet.md](./references/cheat-sheet.md).

如需了解测试基础设施迁移 (模拟对象、快照、断言)，请参阅 [test-migration.md](./references/test-migration.md).

如需排查错误和注意事项，请参阅 [troubleshooting.md](./references/troubleshooting.md).

---

## 数据保留与状态

- 在所有 Responses 请求上设置 `store: false` 。
- 不要依赖之前的消息 ID 或服务器存储的上下文；状态应由客户端管理，并尽量减少元数据。

---

## 验收标准

### 代码级门槛 (必须全部通过)

- [ ] 匹配项为零： `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` （适用于已迁移的文件）。
- [ ] 匹配项为零： `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` ——所有构造函数均使用 `OpenAI`/`AsyncOpenAI` 和 v1 端点。
- [ ] 匹配项为零： `rg "models\.github\.ai|models\.inference\.ai\.azure"` ——已移除 GitHub Models 代码路径。
- [ ] 匹配项为零： `rg "OpenAIChatCompletionClient"` ——MAF 1.0.0+ 代码使用 `OpenAIChatClient` (，该接口使用 Responses API)。对于 1.0.0 之前的版本，请升级到 `agent-framework-openai>=1.0.0`.
- [ ] 所有 `ChatOpenAI(...)` 调用均包含 `use_responses_api=True`.
- [ ] 匹配项为零： `rg "choices\[0\]"` ——所有响应访问均使用 `resp.output_text` 或 Responses 输出架构。
- [ ] 顶层不得包含 `response_format` ；所有结构化输出均使用 `text={"format": {...}}`.
- [ ] `openai>=1.108.1` 和 `azure-identity` ，并位于 `requirements.txt` 或 `pyproject.toml`中；重新安装依赖项。
- [ ] `store=False` 在每次 `responses.create` 调用时设置。
- [ ] 客户端构造中不得包含 `api_version` ；从环境文件和基础设施中移除。 `AZURE_OPENAI_API_VERSION` 已移除。

### 测试基础设施门槛 (必须全部通过)

- [ ] 匹配项为零： `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] 匹配项为零： `rg "_azure_ad_token_provider" tests/` ——断言已更新为检查 `isinstance(client, AsyncOpenAI)` 或 `base_url`.
- [ ] 匹配项为零： `rg "prompt_filter_results|content_filter_results" tests/` ——已移除 Azure 专用过滤器模拟对象。
- [ ] 模拟数据装置使用 `kwargs.get("input")` 而不是 `kwargs.get("messages")`.
- [ ] 快照 / 黄金文件已更新为 Responses 流式传输格式 (没有 `choices[0]`, `function_call`, `logprobs`等情况。).
- [ ] `pytest` 所有测试更新完成后，运行结果通过且失败数为零。

### 行为门槛 (通过手动方式或测试工具验证)

- [ ] <strong>基本补全</strong>: 非流式 `responses.create` 返回非空的 `output_text`.
- [ ] <strong>流式一致性</strong>: 如果原始代码使用了流式传输，迁移后的代码也应以流式方式传输，并产生 `response.output_text.delta` 具有非空增量的事件。
- [ ] <strong>结构化输出</strong>: 如果使用 `text.format` 配合 `json_schema`, `json.loads(resp.output_text)` ，则应成功并符合架构。
- [ ] <strong>工具调用循环</strong>: 如果使用工具，模型会发出工具调用，应用会执行这些调用，后续请求会返回最终 `output_text` (不得出现无限循环).
- [ ] <strong>异步一致性</strong>: 如果使用了 `AsyncAzureOpenAI` ，则 `AsyncOpenAI` 与其等效的功能应能通过 `await`.
- [ ] <strong>错误率</strong>: 与迁移前基线相比，不得新增 400 或/401/404 错误。

### 交付内容

- 摘要应列出已编辑的文件、迁移前后的旧调用点数量/以及后续步骤。
- 更改仅限于工作树中的编辑 (不得提交).

---

## SDK 版本要求

| 包 | 最低版本 |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | 最新版本 (用于 EntraID 身份验证) |

---

## 参考资料

- [速查表 — 所有代码片段](./references/cheat-sheet.md)
- [测试迁移 — 模拟对象、快照、断言](./references/test-migration.md)
- [故障排除 — 错误、风险表、注意事项](./references/troubleshooting.md)
- [detect_legacy.py — 自动扫描器](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Azure OpenAI 入门套件](https://aka.ms/openai/start)
- [Azure OpenAI Responses API 文档](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Azure OpenAI API 版本生命周期](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [OpenAI Responses API 参考](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->