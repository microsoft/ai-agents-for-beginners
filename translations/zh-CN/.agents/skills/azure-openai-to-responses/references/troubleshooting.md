# 故障排除、风险表与注意事项

## 400 错误故障排除

| 错误 | 修复方法 |
|-------|-----|
| `missing_required_parameter: tools[0].name` | 工具定义使用了旧版 Chat Completions 嵌套格式 | 将 `{"type": "function", "function": {"name": ...}}` 改为 `{"type": "function", "name": ..., "parameters": ...}` — name、description 和 parameters 放在顶层 |
| `unknown_parameter: input[N].tool_calls` | 多轮工具结果使用了旧版 Chat Completions 格式 | 将 `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` 替换为 `response.output` items 加上 `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` 缺少 tool `required` 数组 | 当 `strict: true`时，所有属性都必须列在 `required` 中，并且 `additionalProperties: false` 必须设置 |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` 缺少 tool `additionalProperties: false` | 将 `"additionalProperties": false` 添加到 parameters 对象中 |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | 少样本 function_call ID 前缀错误 | 函数调用 ID 必须以 `fc_` (例如 `fc_example1`)开头，而不是 `call_` |
| `missing_required_parameter: text.format.name` | 将 `"name"` 键添加到格式字典中 (例如 `"name": "Output"`) |
| `invalid_type: text.format` | 确保 `text.format` 是包含 `type`, `name`, `strict`, `schema` 键的字典，而不是字符串 |
| `invalid input content type` | 使用 `input_text`/`output_text` 内容类型，而不是 Chat `text` |
| `invalid input content type` (图像) | 图像内容仍使用 `"type": "image_url"` | 改为 `"type": "input_image"` |
| `Expected object, got string` 在 `image_url` | `image_url` 仍是嵌套对象 `{"url": "..."}` | 扁平化为普通字符串： `"image_url": "https://..."` 或 `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` 对于 `max_output_tokens` | 最小值为 **16** Azure OpenAI 上的最小值。测试时使用 50 以上，生产环境使用 1000 以上。 |
| `429 Too Many Requests` 在流式传输期间 | 受到速率限制。将流式传输包装在 `try/except`中，将错误 JSON 发送给前端，并实现退避/重试。 |
| `KeyError: 'innererror'` 内容过滤器错误时的 | Responses API 中的内容过滤器错误正文结构已更改 | Chat Completions 使用 `error.body["innererror"]["content_filter_result"]`；Responses API 使用 `error.body["content_filters"][0]["content_filter_results"]` (复数形式，且位于数组中)。重写所有 `innererror` 访问。 |

---

## 迁移风险表

| 症状 | 可能的错误 | 修复方法 |
|---------|---------------|-----|
| 空 `output_text` / 截断的响应 | `max_output_tokens` 对推理模型来说太低 | 设置为 `max_output_tokens=1000` 或更高——推理 token 也计入限制 |
| `400 invalid_type: text.format` | 传入了 `response_format` 字符串，而不是 `text.format` 字典 | 使用 `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` 在 `/openai/v1/responses` | 错误的 `base_url` — 缺少 `/openai/v1/` 后缀 | 确保 `base_url=f"{endpoint}/openai/v1/"` (以斜杠结尾) |
| `401 Unauthorized` 切换到 `OpenAI()` | `api_key` 未设置，或未正确传递 token provider | 对于 EntraID： `api_key=token_provider` (可调用对象)。对于 API key： `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| 模型返回 `deployment not found` | `model` 参数与 Azure 部署名称不匹配 | 使用 `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — 这是部署名称，而不是模型名称 |
| `json.loads(resp.output_text)` 引发 `JSONDecodeError` | 未强制执行架构，或模型不支持严格 JSON | 确保 `"strict": True` 在架构中，并确认模型支持结构化输出 |
| 流式传输没有产生 `delta` 事件 | 检查了错误的事件类型 | 筛选 `event.type == "response.output_text.delta"`，而不是 Chat 的 `chat.completion.chunk` |
| `400` 迁移后输入图像时发生错误 | 图像内容类型未更新 | 更改 `"type": "image_url"` → `"type": "input_image"` 并扁平化 `"image_url": {"url": "..."}` → `"image_url": "..."` (为普通字符串) |
| 工具调用无限循环 | 后续请求中缺少工具结果 `input` | 执行工具后，在 `{"type": "function_call_output", "call_id": ..., "output": ...}` 中追加一个 `input` 项目，并在下一个请求中发送 |
| `temperature` 使用 GPT-5 或 o-series 时出错 | 显式 `temperature` 值不是 1 | 移除 `temperature` 或将其设为 `1` （适用于 GPT-5 和 o-series 模型） (o1、o3-mini、o3、o4-mini) |
| `top_p` 使用 o-series 时出错 | `top_p` 不受支持 | 面向 o-series 模型时移除 `top_p` 时 |
| `max_completion_tokens` 无法识别 | 使用了 Azure 专属参数 | 将 `max_completion_tokens` 替换为 `max_output_tokens`。o-series 请设为 4096 以上 (推理 token 也计入限制). |
| 空/o-series 的输出被截断 | `max_output_tokens` 太低 | O-series 会在内部使用推理 token。将其设为 `max_output_tokens=4096` 或更高——不要设为 500–1000。 |
| `400 integer_below_min_value` 对于 `max_output_tokens` | 值低于 16 | Azure OpenAI 强制要求 `max_output_tokens >= 16`。冒烟测试使用 50 以上，生产环境使用 1000 以上。 |
| `429 Too Many Requests` 流式传输中途 | 受到 Azure OpenAI 的速率限制 | 流会在没有错误处理的情况下静默中断。始终将 `async for event in await coroutine:` 包装在 `try/except` 中，并将 `{"error": str(e)}` 发送给前端。 |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | 租户错误或未登录 | 显式传递 `tenant_id=os.getenv("AZURE_TENANT_ID")` 。在本地运行 `azd auth login --tenant <tenant-id>` 。 |
| `404 Not Found` 使用 GitHub Models 时 (`models.github.ai`) | GitHub Models 不支持 Responses API | 完全移除 GitHub Models 代码路径。使用 Azure OpenAI、OpenAI 或兼容的本地端点 (例如，支持 Responses 的 Ollama). |
| MAF `OpenAIChatCompletionClient` 仍在使用 Chat Completions | 在 1.0.0+ 中使用旧版 MAF 客户端 | 在 MAF 1.0.0+ 中， `OpenAIChatClient` 默认使用 Responses API。将 `OpenAIChatCompletionClient` 替换为 `OpenAIChatClient`。对于 1.0.0 之前的版本，请升级到 `agent-framework-openai>=1.0.0`. |
| LangChain agent 返回空结果或在工具调用时失败 | `ChatOpenAI` 未使用 Responses API | 添加 `use_responses_api=True` 到 `ChatOpenAI(...)`中。另外，将 `.content` → `.text` 改为用于响应消息。 |
| `KeyError: 'innererror'` 在内容过滤器错误处理程序中 | 错误正文结构已在 Responses API 中更改 | 重写 `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`。 `innererror` 包装器已移除；内容过滤器详情现在位于顶层 `content_filters` 数组中，其中包含 `content_filter_results` (复数形式的) ，每个条目内各有一项。 |
| 原始 HTTP 调用 `/openai/deployments/.../chat/completions` 返回 404 | 旧版 Chat Completions REST 端点 | 将 URL 重写为 `/openai/v1/responses`。更改请求正文： `messages` → `input`，添加 `max_output_tokens` + `store: false`，移除 `api-version` 查询参数。更改响应解析： `choices[0].message.content` → `output[0].content[0].text` (注意： `output_text` 是 SDK 提供的便捷属性，不在原始 REST JSON 中). |

---

## 注意事项

1. 如果之前使用 Chat Completions 管理对话状态，请使用 Responses 显式管理自己的状态。
2. 优先使用 `max_output_tokens` 而不是旧版 `max_tokens`.
3. 迁移到 `gpt-5`时，请确保 `temperature` 未指定，或设置为 `1`.
4. 将 Chat `content[].type: "text"` 替换为 Responses `content[].type: "input_text"` 用于 user/和 system 输入。
5. 对于 `text.format`请提供正确的字典 (例如 `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`)，而不是普通字符串。
6. Responses 中不支持 `seed` 参数；请从请求中移除。
7. <strong>推理</strong>: 仅在原始代码已使用 `reasoning` 时才包含它。不要将 `reasoning` 添加到原本没有此参数的 API 调用中——许多非推理模型不支持此参数。
8. **`max_output_tokens` 大小设置**: 对于推理模型 (GPT-5-mini、GPT-5、o-series)请使用 `max_output_tokens=4096` 或更高——不要使用 50–1000。模型会在生成可见输出之前于内部使用推理 token；限制过低会导致响应被截断或为空。
9. **O-series `max_completion_tokens`**: 如果原始代码使用了 `max_completion_tokens` (针对 o-series 的 Azure 专属参数)请替换为 `max_output_tokens`。Responses API 不接受 `max_completion_tokens`.
10. **O-series `reasoning_effort`**: 如果原始代码使用 `reasoning_effort` (low/medium/high)请在 Responses API 调用中将其迁移为 `reasoning={"effort": "<value>"}` 。
11. **O-series 流式传输延迟**: O-series 模型会在生成输出前进行内部推理。使用流式传输时，预期第一个 `response.output_text.delta` 事件会有较长延迟。这是正常现象——模型正在推理，并非挂起。
9. **`_azure_ad_token_provider` 已移除**: `AsyncOpenAI` / `OpenAI` 没有 `_azure_ad_token_provider` 属性。访问此属性的测试或代码将因此失败 `AttributeError`。token provider 作为 `api_key` 传入，无法在客户端对象上检查。
10. **快照 / 黄金文件**: 如果测试套件使用快照测试， <strong>所有</strong> 包含 Chat Completions 流式传输结构的快照文件 (`choices[0]`, `content_filter_results`, `function_call`等) 都必须更新为新的 Responses 结构。这很容易被忽略，并导致快照断言失败。
11. **Mock monkeypatch 路径**: monkeypatch 目标从 `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (或 `Responses.create` （用于同步调用）)更改。使用旧路径会静默失效——mock 不会拦截请求，测试会调用真实 API 或失败。
12. **`input` 不是 `messages`**: Mock 函数必须读取 `kwargs.get("input")` 而不是 `kwargs.get("messages")`。Responses API 使用 `input` 作为对话历史。
13. <strong>环境变量命名</strong>: Azure Identity SDK 使用 `AZURE_CLIENT_ID` (而不是 `AZURE_OPENAI_CLIENT_ID`) 用于 `ManagedIdentityCredential(client_id=...)`。请在测试、 `.env` 文件、应用设置和 Bicep/基础设施中重命名。
14. **`max_output_tokens` 最小值为 16**: Azure OpenAI 会以 `400 integer_below_min_value`拒绝低于 16 的值。请使用 `50` 进行冒烟测试， `1000`以上用于生产环境。旧版 `max_tokens` 没有这样的最小值。
15. **`tenant_id` 用于 `AzureDeveloperCliCredential`**: 当 Azure OpenAI 资源位于其他租户时，你 <strong>必须</strong> 显式传递 `tenant_id` —— `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`。否则，凭据会悄悄使用错误的租户并返回 `401`.
16. <strong>速率限制在流式传输中的表现不同</strong>: 使用 Chat Completions 时，429 通常会阻止流启动。使用 Responses API 流式传输时，429 可能会在 <strong>流式传输中途</strong> 发生——异步迭代器会抛出异常。始终将流式传输循环包装在 `try/except` 中，并发送一行错误 JSON，以便前端妥善处理。
17. **Web 应用必须处理流式传输错误**: 这种模式 `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` 至关重要。缺少它时，SSE/JSONL 流会在任何服务器端错误发生时静默中断，导致前端一直等待。
18. <strong>工具定义必须使用扁平格式</strong>: Responses API 需要 `{"type": "function", "name": ..., "parameters": ...}` ，而不是 Chat Completions 的嵌套 `{"type": "function", "function": {"name": ..., "parameters": ...}}`。这是函数调用代码迁移时最常见的错误。
19. **`pydantic_function_tool()` 不兼容**: 这个 `openai.pydantic_function_tool()` 辅助函数仍会生成旧的嵌套格式。不要将它用于 `responses.create()`。请手动定义工具架构，或将输出扁平化。
20. **工具结果使用 `function_call_output`，而不是 `role: tool`**: 执行工具后，追加 `{"type": "function_call_output", "call_id": ..., "output": ...}` ——而不是 `{"role": "tool", "tool_call_id": ..., "content": ...}`对于助手的工具请求，使用 `messages.extend(response.output)` ——而不是手动的 `{"role": "assistant", "tool_calls": [...]}` 字典。
21. **`strict: true` 需要 `required` + `additionalProperties: false`**: 使用 `strict: true` 时，每个属性都必须列在 `required` 数组中，并且 `additionalProperties` 必须为 `false`。缺少其中任一项都会导致 400 错误。
22. **函数调用 ID 有特定前缀**: 提供少样本示例 `function_call` 中的项目 `input`则 `id` 字段必须以 `fc_` 而 `call_id` 字段必须以 `call_` (例如， `"id": "fc_example1", "call_id": "call_example1"`)。使用旧版 Chat Completions `call_` 前缀用于 `id` 会被拒绝。
23. **GitHub Models 不支持 Responses API**: 如果应用中存在 GitHub Models 代码路径 (`base_url` 指向 `models.github.ai` 或 `models.inference.ai.azure.com`)），请将其彻底移除。没有迁移路径——请切换到 Azure OpenAI、OpenAI 或兼容的本地端点。
24. <strong>内容筛选器错误正文结构已更改</strong>: Chat Completions 错误使用 `error.body["innererror"]["content_filter_result"]` (单数形式)。Responses API 错误则使用 `error.body["content_filters"][0]["content_filter_results"]` (复数形式，并置于数组中)。该 `innererror` 键已不存在。直接访问 `innererror` 将在运行时引发 `KeyError` ——迁移时很容易忽略这一点，因为只有实际触发内容筛选器时才会显现。迁移期间务必搜索 `innererror` 。
25. **原始 HTTP 调用需要重写 URL 和请求正文**: 直接调用 Azure OpenAI REST 的应用 (通过 `requests`, `httpx`, `aiohttp`) 使用 `/openai/deployments/{name}/chat/completions?api-version=...` 必须切换到 `/openai/v1/responses`请求正文使用 `input` 而不是 `messages`需要 `max_output_tokens` 和 `store`以及 `api-version` 查询参数已移除。响应正文文本位于 `output[0].content[0].text` — <strong>而非</strong> `output_text`，这是 SDK 提供的便利属性，在原始 REST JSON 中不存在。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->