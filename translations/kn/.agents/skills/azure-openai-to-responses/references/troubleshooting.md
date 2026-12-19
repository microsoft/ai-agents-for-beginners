# ದೋಷನಿವಾರಣೆ, ಅಪಾಯ ಕೋಷ್ಟಕ ಮತ್ತು ಎಚ್ಚರಿಕೆಗಳು

## 400 ದೋಷಗಳ ದೋಷನಿವಾರಣೆ

| ದೋಷ | ಪರಿಹಾರ |
|-------|-----|
| `missing_required_parameter: tools[0].name` | ಟೂಲ್ ವ್ಯಾಖ್ಯಾನವು ಹಳೆಯ Chat Completions ನೆಸ್ಟೆಡ್ ಸ್ವರೂಪವನ್ನು ಬಳಸುತ್ತದೆ | ಇದರಿಂದ ಸಮತಟ್ಟಾದ ಸ್ವರೂಪಕ್ಕೆ ಬದಲಾಯಿಸಿ `{"type": "function", "function": {"name": ...}}` ಇದಕ್ಕೆ `{"type": "function", "name": ..., "parameters": ...}` — name, description, parameters ಮೇಲ್ಮಟ್ಟದಲ್ಲಿರುತ್ತವೆ |
| `unknown_parameter: input[N].tool_calls` | ಬಹು-ತಿರುವಿನ ಟೂಲ್ ಫಲಿತಾಂಶಗಳು ಹಳೆಯ Chat Completions ಸ್ವರೂಪವನ್ನು ಬಳಸುತ್ತವೆ | ಇದನ್ನು ಬದಲಾಯಿಸಿ `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` ಇದರಿಂದ `response.output` items ಜೊತೆಗೆ `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` tool ಇಲ್ಲ `required` array | ಯಾವಾಗ `strict: true`, ಎಲ್ಲ properties ಗಳನ್ನೂ ಇಲ್ಲಿ ಪಟ್ಟಿ ಮಾಡಬೇಕು `required` ಮತ್ತು `additionalProperties: false` ಅನ್ನು ಹೊಂದಿಸಬೇಕು |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` tool ಇಲ್ಲ `additionalProperties: false` | ಇದನ್ನು ಸೇರಿಸಿ `"additionalProperties": false` parameters ಆಬ್ಜೆಕ್ಟ್‌ಗೆ |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | Few-shot function_call ID ಯ prefix ತಪ್ಪಾಗಿದೆ | Function call ID ಗಳು ಇದರಿಂದ ಆರಂಭವಾಗಬೇಕು `fc_` (ಉದಾ., `fc_example1`), ಇದರಿಂದಲ್ಲ `call_` |
| `missing_required_parameter: text.format.name` | ಇದನ್ನು ಸೇರಿಸಿ `"name"` format dict ಗೆ ಕೀಲಿ (ಉದಾ., `"name": "Output"`) |
| `invalid_type: text.format` | ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ: `text.format` ಇದು dict ಆಗಿರಬೇಕು; ಇದರಲ್ಲಿ `type`, `name`, `strict`, `schema` ಕೀಲಿಗಳಿರಬೇಕು — string ಅಲ್ಲ |
| `invalid input content type` | ಇದನ್ನು ಬಳಸಿ `input_text`/`output_text` Chat ಬದಲಿಗೆ content types `text` |
| `invalid input content type` (image) | Image ವಿಷಯವು ಇನ್ನೂ ಇದನ್ನು ಬಳಸುತ್ತದೆ `"type": "image_url"` | ಇದಕ್ಕೆ ಬದಲಾಯಿಸಿ `"type": "input_image"` |
| `Expected object, got string` ನಲ್ಲಿ `image_url` | `image_url` ಇನ್ನೂ ನೆಸ್ಟೆಡ್ ಆಬ್ಜೆಕ್ಟ್ ಆಗಿದೆ `{"url": "..."}` | ಸರಳ string ಆಗಿ ಸಮತಟ್ಟುಗೊಳಿಸಿ: `"image_url": "https://..."` ಅಥವಾ `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` ಗೆ `max_output_tokens` | ಕನಿಷ್ಠ ಮೌಲ್ಯ **16** Azure OpenAI ನಲ್ಲಿ. ಪರೀಕ್ಷೆಗಳಿಗೆ 50+, ಉತ್ಪಾದನೆಗೆ 1000+ ಬಳಸಿ. |
| `429 Too Many Requests` streaming ಸಮಯದಲ್ಲಿ | ದರ ಮಿತಿಗೊಳಿಸಲಾಗಿದೆ. Streaming ಅನ್ನು ಇದರಲ್ಲಿ ಸುತ್ತಿ `try/except`, frontend ಗೆ ದೋಷ JSON ಕಳುಹಿಸಿ, backoff ಅಳವಡಿಸಿ/ಮರುಪ್ರಯತ್ನ. |
| `KeyError: 'innererror'` content filter ದೋಷದ ಸಂದರ್ಭದಲ್ಲಿ | Responses API ಯಲ್ಲಿ content filter ದೋಷದ body ರಚನೆ ಬದಲಾಗಿದೆ | Chat Completions ಇದನ್ನು ಬಳಸಿದೆ `error.body["innererror"]["content_filter_result"]`; Responses API ಇದನ್ನು ಬಳಸುತ್ತದೆ `error.body["content_filters"][0]["content_filter_results"]` (ಬಹುವಚನ ರೂಪದಲ್ಲಿ, array ಒಳಗೆ). ಎಲ್ಲವನ್ನೂ ಮರುಬರೆಯಿರಿ `innererror` ಪ್ರವೇಶ. |

---

## ವಲಸೆಯ ಅಪಾಯ ಕೋಷ್ಟಕ

| ಲಕ್ಷಣ | ಸಂಭಾವ್ಯ ತಪ್ಪು | ಪರಿಹಾರ |
|---------|---------------|-----|
| ಖಾಲಿ `output_text` / ಕತ್ತರಿಸಿದ ಪ್ರತಿಕ್ರಿಯೆ | `max_output_tokens` reasoning ಮಾದರಿಗಳಿಗೆ ತುಂಬಾ ಕಡಿಮೆ | ಇದನ್ನು ಹೊಂದಿಸಿ `max_output_tokens=1000` ಅಥವಾ ಹೆಚ್ಚು — reasoning tokens ಮಿತಿಗೆ ಎಣಿಕೆಯಾಗುತ್ತವೆ |
| `400 invalid_type: text.format` | ಕಳುಹಿಸಲಾಗಿದೆ `response_format` string ಆಗಿ; `text.format` dict ಬದಲಿಗೆ | ಬಳಸಿ `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` ನಲ್ಲಿ `/openai/v1/responses` | ತಪ್ಪಾದ `base_url` — suffix ಕಾಣೆಯಾಗಿದೆ `/openai/v1/` ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ | ಇದನ್ನು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ `base_url=f"{endpoint}/openai/v1/"` (ಕೊನೆಯಲ್ಲಿ slash ಇರಲಿ) |
| `401 Unauthorized` ಇದಕ್ಕೆ ಬದಲಾಯಿಸಿದ ನಂತರ `OpenAI()` | `api_key` ಹೊಂದಿಸಿಲ್ಲ ಅಥವಾ token provider ಅನ್ನು ಸರಿಯಾಗಿ ಕಳುಹಿಸಿಲ್ಲ | EntraID ಗಾಗಿ: `api_key=token_provider` (ಕರೆ ಮಾಡಬಹುದಾದದು). API ಕೀಗಾಗಿ: `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| ಮಾದರಿಯು ಹಿಂತಿರುಗಿಸುತ್ತದೆ `deployment not found` | `model` param ನಿಮ್ಮ Azure deployment ಹೆಸರಿಗೆ ಹೊಂದಿಕೆಯಾಗುವುದಿಲ್ಲ | ಬಳಸಿ `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — ಇದು deployment ಹೆಸರು, model ಹೆಸರು ಅಲ್ಲ |
| `json.loads(resp.output_text)` ದೋಷ ಉಂಟುಮಾಡುತ್ತದೆ `JSONDecodeError` | Schema ಜಾರಿಗೊಳಿಸಲಾಗಿಲ್ಲ ಅಥವಾ ಮಾದರಿಯು strict JSON ಅನ್ನು ಬೆಂಬಲಿಸುವುದಿಲ್ಲ | ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ `"strict": True` schema ನಲ್ಲಿ ಇದೆ ಎಂದು, ಮತ್ತು ಮಾದರಿಯು structured output ಬೆಂಬಲಿಸುತ್ತದೆ ಎಂದು ಪರಿಶೀಲಿಸಿ |
| Streaming ಯಾವುದೇ `delta` events ನೀಡುವುದಿಲ್ಲ | ತಪ್ಪಾದ event ಪ್ರಕಾರವನ್ನು ಪರಿಶೀಲಿಸಲಾಗುತ್ತಿದೆ | ಇದನ್ನು ಆಧರಿಸಿ ಫಿಲ್ಟರ್ ಮಾಡಿ `event.type == "response.output_text.delta"`, Chat ನ ಇದನ್ನು ಅಲ್ಲ `chat.completion.chunk` |
| `400` ವಲಸೆಯ ನಂತರ image input ನಲ್ಲಿ ದೋಷ | Image content type ಅನ್ನು ನವೀಕರಿಸಿಲ್ಲ | ಬದಲಾಯಿಸಿ `"type": "image_url"` → `"type": "input_image"` ಮತ್ತು ಸಮತಟ್ಟುಗೊಳಿಸಿ `"image_url": {"url": "..."}` → `"image_url": "..."` (ಸರಳ string) |
| Tool calls ಅನಂತವಾಗಿ ಲೂಪ್ ಆಗುತ್ತವೆ | ಮುಂದಿನ ವಿನಂತಿಯಲ್ಲಿ tool ಫಲಿತಾಂಶ ಕಾಣೆಯಾಗಿದೆ `input` | ಒಂದು tool ಕಾರ್ಯಗತಗೊಳಿಸಿದ ನಂತರ, ಇದನ್ನು ಸೇರಿಸಿ `{"type": "function_call_output", "call_id": ..., "output": ...}` ವಸ್ತುವನ್ನು `input` ಮುಂದಿನ ವಿನಂತಿಯಲ್ಲಿ |
| `temperature` GPT-5 ಅಥವಾ o-series ನಲ್ಲಿ ದೋಷ | ಸ್ಪಷ್ಟವಾದ `temperature` 1 ಹೊರತುಪಡಿಸಿದ ಮೌಲ್ಯ | ತೆಗೆದುಹಾಕಿ `temperature` ಅಥವಾ ಇದಕ್ಕೆ ಹೊಂದಿಸಿ `1` GPT-5 ಮತ್ತು o-series ಮಾದರಿಗಳಿಗೆ (o1, o3-mini, o3, o4-mini) |
| `top_p` o-series ನಲ್ಲಿ ದೋಷ | `top_p` ಬೆಂಬಲಿತವಲ್ಲ | ತೆಗೆದುಹಾಕಿ `top_p` o-series ಮಾದರಿಗಳನ್ನು ಗುರಿಯಾಗಿಸಿದಾಗ |
| `max_completion_tokens` ಗುರುತಿಸಲಾಗಿಲ್ಲ | Azure-ನಿರ್ದಿಷ್ಟ parameter ಬಳಸಲಾಗುತ್ತಿದೆ | ಬದಲಾಯಿಸಿ `max_completion_tokens` ಇದರಿಂದ `max_output_tokens`. o-series ಗಾಗಿ 4096+ ಗೆ ಹೊಂದಿಸಿ (reasoning tokens ಮಿತಿಗೆ ಎಣಿಕೆಯಾಗುತ್ತವೆ). |
| ಖಾಲಿ/o-series ನಿಂದ ಕತ್ತರಿಸಿದ output | `max_output_tokens` ತುಂಬಾ ಕಡಿಮೆ | O-series ಆಂತರಿಕವಾಗಿ reasoning tokens ಬಳಸುತ್ತದೆ. ಇದನ್ನು ಹೊಂದಿಸಿ `max_output_tokens=4096` ಅಥವಾ ಹೆಚ್ಚು — 500–1000 ಅಲ್ಲ. |
| `400 integer_below_min_value` ಗೆ `max_output_tokens` | 16 ಕ್ಕಿಂತ ಕಡಿಮೆ ಮೌಲ್ಯ | Azure OpenAI ಇದನ್ನು ಜಾರಿಗೊಳಿಸುತ್ತದೆ `max_output_tokens >= 16`. smoke ಪರೀಕ್ಷೆಗಳಿಗೆ 50+, ಉತ್ಪಾದನೆಗೆ 1000+ ಬಳಸಿ. |
| `429 Too Many Requests` stream ಮಧ್ಯದಲ್ಲಿ | Azure OpenAI ದರ ಮಿತಿಗೊಳಿಸಿದೆ | ದೋಷ ನಿರ್ವಹಣೆ ಇಲ್ಲದೆ stream ಮೌನವಾಗಿ ನಿಲ್ಲುತ್ತದೆ. ಯಾವಾಗಲೂ ಇದನ್ನು ಸುತ್ತಿ `async for event in await coroutine:` ಇದರಲ್ಲಿ `try/except` ಮತ್ತು ಕಳುಹಿಸಿ `{"error": str(e)}` frontend ಗೆ. |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | ತಪ್ಪಾದ tenant ಅಥವಾ ಲಾಗಿನ್ ಆಗಿಲ್ಲ | ಕಳುಹಿಸಿ `tenant_id=os.getenv("AZURE_TENANT_ID")` ಸ್ಪಷ್ಟವಾಗಿ. ಸ್ಥಳೀಯವಾಗಿ `azd auth login --tenant <tenant-id>` ಚಲಾಯಿಸಿ. |
| `404 Not Found` GitHub Models ಬಳಸುವಾಗ (`models.github.ai`) | GitHub Models Responses API ಅನ್ನು ಬೆಂಬಲಿಸುವುದಿಲ್ಲ | GitHub Models ಗಾಗಿ ಇರುವ code path ಅನ್ನು ಸಂಪೂರ್ಣವಾಗಿ ತೆಗೆದುಹಾಕಿ. Azure OpenAI, OpenAI ಅಥವಾ ಹೊಂದಾಣಿಕೆಯ ಸ್ಥಳೀಯ endpoint ಬಳಸಿ (ಉದಾ., Responses ಬೆಂಬಲವಿರುವ Ollama). |
| MAF `OpenAIChatCompletionClient` ಇನ್ನೂ Chat Completions ಬಳಸುತ್ತಿದೆ | 1.0.0+ ನಲ್ಲಿ ಹಳೆಯ MAF client ಬಳಸಲಾಗುತ್ತಿದೆ | MAF 1.0.0+ ನಲ್ಲಿ, `OpenAIChatClient` ಪೂರ್ವನಿಯೋಜಿತವಾಗಿ Responses API ಬಳಸುತ್ತದೆ. ಇದನ್ನು ಬದಲಾಯಿಸಿ `OpenAIChatCompletionClient` ಇದರಿಂದ `OpenAIChatClient`. 1.0.0 ಕ್ಕಿಂತ ಹಿಂದಿನ ಆವೃತ್ತಿಗೆ, ಅಪ್‌ಗ್ರೇಡ್ ಮಾಡಿ `agent-framework-openai>=1.0.0`. |
| LangChain agent ಖಾಲಿ ಫಲಿತಾಂಶ ನೀಡುತ್ತದೆ ಅಥವಾ tool calls ಜೊತೆ ವಿಫಲವಾಗುತ್ತದೆ | `ChatOpenAI` Responses API ಬಳಸುತ್ತಿಲ್ಲ | ಸೇರಿಸಿ `use_responses_api=True` ಗೆ `ChatOpenAI(...)`. ಇದನ್ನೂ ಬದಲಾಯಿಸಿ `.content` → `.text` response ಸಂದೇಶಗಳಲ್ಲಿ. |
| `KeyError: 'innererror'` content filter ದೋಷ ನಿರ್ವಹಕದಲ್ಲಿ | Responses API ಯಲ್ಲಿ ದೋಷದ body ರಚನೆ ಬದಲಾಗಿದೆ | ಮರುಬರೆಯಿರಿ `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`. `innererror` wrapper ತೆಗೆದುಹಾಕಲಾಗಿದೆ; content filter ವಿವರಗಳು ಈಗ ಮೇಲ್ಮಟ್ಟದ `content_filters` array ಯಲ್ಲಿ `content_filter_results` (ಬಹುವಚನ ರೂಪದಲ್ಲಿ) ಪ್ರತಿ ನಮೂದಿನೊಳಗೆ. |
| ಗೆ ನೇರ HTTP ಕರೆ `/openai/deployments/.../chat/completions` 404 ಹಿಂತಿರುಗಿಸುತ್ತದೆ | ಹಳೆಯ Chat Completions REST endpoint | URL ಅನ್ನು ಇದಕ್ಕೆ ಮರುಬರೆಯಿರಿ `/openai/v1/responses`. ವಿನಂತಿಯ body ಬದಲಾಯಿಸಿ: `messages` → `input`, ಸೇರಿಸಿ `max_output_tokens` + `store: false`, ತೆಗೆದುಹಾಕಿ `api-version` query param. ಪ್ರತಿಕ್ರಿಯೆ parsing ಬದಲಾಯಿಸಿ: `choices[0].message.content` → `output[0].content[0].text` (ಗಮನಿಸಿ: `output_text` SDK ಯ ಅನುಕೂಲಕರ property ಆಗಿದೆ; raw REST JSON ನಲ್ಲಿ ಇರುವುದಿಲ್ಲ). |

---

## ಎಚ್ಚರಿಕೆಗಳು

1. ಸಂಭಾಷಣೆಯ ಸ್ಥಿತಿಗಾಗಿ ನೀವು ಹಿಂದೆ Chat Completions ಬಳಸಿದ್ದರೆ, Responses ಮೂಲಕ ನಿಮ್ಮದೇ ಸ್ಥಿತಿಯನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ನಿರ್ವಹಿಸಿ.
2. ಇದಕ್ಕೆ ಆದ್ಯತೆ ನೀಡಿ `max_output_tokens` ಹಳೆಯದಕ್ಕಿಂತ `max_tokens`.
3. ಇದಕ್ಕೆ ವಲಸೆ ಮಾಡುವಾಗ `gpt-5`, ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ `temperature` ನಿರ್ದಿಷ್ಟಪಡಿಸಿಲ್ಲ ಅಥವಾ ಇದಕ್ಕೆ ಹೊಂದಿಸಲಾಗಿದೆ `1`.
4. Chat ಅನ್ನು ಬದಲಾಯಿಸಿ `content[].type: "text"` Responses ನೊಂದಿಗೆ `content[].type: "input_text"` ಬಳಕೆದಾರರ//system input ಗಳಿಗೆ.
5. ಗಾಗಿ `text.format`, ಸರಿಯಾದ dict ಒದಗಿಸಿ (ಉದಾ., `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`), ಸರಳ string ಅಲ್ಲ.
6. ಈ `seed` parameter ಅನ್ನು Responses ನಲ್ಲಿ ಬೆಂಬಲಿಸುವುದಿಲ್ಲ; ವಿನಂತಿಗಳಿಂದ ಅದನ್ನು ತೆಗೆದುಹಾಕಿ.
7. **Reasoning**: ಇದನ್ನು ಮಾತ್ರ ಸೇರಿಸಿ `reasoning` ಮೂಲ ಕೋಡ್ ಈಗಾಗಲೇ ಇದನ್ನು ಬಳಸಿದ್ದರೆ. ಇದನ್ನು ಸೇರಿಸಬೇಡಿ `reasoning` ಇಲ್ಲದ API ಕರೆಗಳಿಗೆ — reasoning ಅಲ್ಲದ ಹಲವು ಮಾದರಿಗಳು ಈ parameter ಅನ್ನು ಬೆಂಬಲಿಸುವುದಿಲ್ಲ.
8. **`max_output_tokens` ಗಾತ್ರ ಹೊಂದಿಸುವಿಕೆ**: reasoning ಮಾದರಿಗಳಿಗೆ (GPT-5-mini, GPT-5, o-series), ಇದನ್ನು ಬಳಸಿ `max_output_tokens=4096` ಅಥವಾ ಹೆಚ್ಚು — 50–1000 ಅಲ್ಲ. ಕಾಣುವ output ಸೃಷ್ಟಿಸುವ ಮೊದಲು ಮಾದರಿಯು ಆಂತರಿಕವಾಗಿ reasoning tokens ಬಳಸುತ್ತದೆ; ತುಂಬಾ ಕಡಿಮೆ ಮಿತಿಗಳು ಕತ್ತರಿಸಿದ ಅಥವಾ ಖಾಲಿ ಪ್ರತಿಕ್ರಿಯೆಗಳಿಗೆ ಕಾರಣವಾಗುತ್ತವೆ.
9. **O-series `max_completion_tokens`**: ಮೂಲ ಕೋಡ್ ಬಳಸಿದ್ದರೆ `max_completion_tokens` (o-series ಗಾಗಿ Azure-ನಿರ್ದಿಷ್ಟವಾದುದನ್ನು), ಇದರಿಂದ ಬದಲಾಯಿಸಿ `max_output_tokens`. Responses API ಇದನ್ನು ಸ್ವೀಕರಿಸುವುದಿಲ್ಲ `max_completion_tokens`.
10. **O-series `reasoning_effort`**: ಮೂಲ ಕೋಡ್ ಬಳಸಿದರೆ `reasoning_effort` (low/medium/high), ಅದನ್ನು Responses API ಕರೆಯಲ್ಲಿ ಇದಕ್ಕೆ ಬದಲಾಯಿಸಿ `reasoning={"effort": "<value>"}` .
11. **O-series streaming ವಿಳಂಬ**: Output ಸೃಷ್ಟಿಸುವ ಮೊದಲು O-series ಮಾದರಿಗಳು ಆಂತರಿಕ reasoning ಮಾಡುತ್ತವೆ. Streaming ಮಾಡುವಾಗ, ಮೊದಲ `response.output_text.delta` event ಬರುವ ಮೊದಲು ಹೆಚ್ಚಿನ ವಿಳಂಬ ನಿರೀಕ್ಷಿಸಿ. ಇದು ಸಹಜ — ಮಾದರಿ reasoning ಮಾಡುತ್ತಿದೆ, ಸ್ಥಗಿತಗೊಂಡಿಲ್ಲ.
9. **`_azure_ad_token_provider` ತೆಗೆದುಹಾಕಲಾಗಿದೆ**: `AsyncOpenAI` / `OpenAI` ಇದನ್ನು ಹೊಂದಿಲ್ಲ `_azure_ad_token_provider` attribute. ಈ attribute ಅನ್ನು ಪ್ರವೇಶಿಸುವ ಪರೀಕ್ಷೆಗಳು ಅಥವಾ ಕೋಡ್ ವಿಫಲವಾಗುತ್ತವೆ `AttributeError`. Token provider ಅನ್ನು ಹೀಗೆ ಕಳುಹಿಸಲಾಗುತ್ತದೆ `api_key` ಮತ್ತು client object ನಲ್ಲಿ ಪರಿಶೀಲಿಸಲಾಗುವುದಿಲ್ಲ.
10. **Snapshot / golden files**: ಪರೀಕ್ಷಾ ಸೂಟ್ snapshot testing ಬಳಸಿದರೆ, **ಎಲ್ಲಾ** Chat Completions streaming ರಚನೆಗಳನ್ನು ಹೊಂದಿರುವ snapshot ಫೈಲ್‌ಗಳು (`choices[0]`, `content_filter_results`, `function_call`, ಇತ್ಯಾದಿ.) ಹೊಸ Responses ರಚನೆಗೆ ನವೀಕರಿಸಬೇಕು. ಇದನ್ನು ಸುಲಭವಾಗಿ ಗಮನಿಸದೆ ಬಿಡಬಹುದು ಮತ್ತು snapshot assertion ವಿಫಲತೆಗಳಿಗೆ ಕಾರಣವಾಗುತ್ತದೆ.
11. **Mock monkeypatch ಮಾರ್ಗ**: monkeypatch ಗುರಿಯು ಇದರಿಂದ ಬದಲಾಗುತ್ತದೆ `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (ಅಥವಾ `Responses.create` sync ಗಾಗಿ). ಹಳೆಯ ಮಾರ್ಗ ಬಳಸಿದರೆ ಮೌನವಾಗಿ ಏನೂ ಆಗುವುದಿಲ್ಲ — mock ತಡೆಹಿಡಿಯುವುದಿಲ್ಲ, ಮತ್ತು ಪರೀಕ್ಷೆಗಳು ನಿಜವಾದ API ಅನ್ನು ಸಂಪರ್ಕಿಸುತ್ತವೆ ಅಥವಾ ವಿಫಲವಾಗುತ್ತವೆ.
12. **`input` ಅಲ್ಲ `messages`**: Mock ಕಾರ್ಯಗಳು ಇದನ್ನು ಓದಬೇಕು `kwargs.get("input")` ಅಲ್ಲ `kwargs.get("messages")`. Responses API ಇದನ್ನು ಬಳಸುತ್ತದೆ `input` ಸಂಭಾಷಣೆಯ ಇತಿಹಾಸಕ್ಕಾಗಿ.
13. **Env var ಹೆಸರಿಡುವಿಕೆ**: Azure Identity SDK ಇದನ್ನು ಬಳಸುತ್ತದೆ `AZURE_CLIENT_ID` (ಅಲ್ಲ `AZURE_OPENAI_CLIENT_ID`) ಗಾಗಿ `ManagedIdentityCredential(client_id=...)`. ಪರೀಕ್ಷೆಗಳು, `.env` ಫೈಲ್‌ಗಳು, app settings ಮತ್ತು Bicep/infra ಗಳಲ್ಲಿ ಹೆಸರು ಬದಲಾಯಿಸಿ.
14. **`max_output_tokens` ಕನಿಷ್ಠ ಮೌಲ್ಯ 16**: Azure OpenAI 16 ಕ್ಕಿಂತ ಕಡಿಮೆ ಮೌಲ್ಯಗಳನ್ನು ಇದರಿಂದ ತಿರಸ್ಕರಿಸುತ್ತದೆ `400 integer_below_min_value`. ಬಳಸಿ `50` smoke ಪರೀಕ್ಷೆಗಳಿಗೆ, `1000`+ ಉತ್ಪಾದನೆಗೆ. ಹಳೆಯ `max_tokens` ಇಂತಹ ಕನಿಷ್ಠ ಮಿತಿಯನ್ನು ಹೊಂದಿರಲಿಲ್ಲ.
15. **`tenant_id` ಗೆ `AzureDeveloperCliCredential`**: Azure OpenAI ಸಂಪನ್ಮೂಲವು ಬೇರೆ tenant ನಲ್ಲಿದ್ದಾಗ, ನೀವು **ಕಡ್ಡಾಯವಾಗಿ** ಕಳುಹಿಸಬೇಕು `tenant_id` ಸ್ಪಷ್ಟವಾಗಿ — `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`. ಅದಿಲ್ಲದೆ, credential ಮೌನವಾಗಿ ತಪ್ಪಾದ tenant ಅನ್ನು ಬಳಸುತ್ತದೆ ಮತ್ತು ಇದನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ `401`.
16. **Streaming ನಲ್ಲಿ ದರ ಮಿತಿಗಳು ವಿಭಿನ್ನವಾಗಿ ಕಾಣಿಸಿಕೊಳ್ಳುತ್ತವೆ**: Chat Completions ನಲ್ಲಿ, 429 ಸಾಮಾನ್ಯವಾಗಿ stream ಆರಂಭವಾಗುವುದನ್ನೇ ತಡೆಯುತ್ತಿತ್ತು. Responses API streaming ನಲ್ಲಿ, 429 ದೋಷವು **stream ಮಧ್ಯದಲ್ಲಿ** ಸಂಭವಿಸಬಹುದು — async iterator exception ಎಸೆಯುತ್ತದೆ. Streaming loop ಅನ್ನು ಯಾವಾಗಲೂ ಇದರಲ್ಲಿ ಸುತ್ತಿ `try/except` ಮತ್ತು frontend ಅದನ್ನು ಸರಾಗವಾಗಿ ನಿರ್ವಹಿಸಲು ದೋಷ JSON ಸಾಲನ್ನು ಕಳುಹಿಸಿ.
17. **ವೆಬ್ ಅಪ್ಲಿಕೇಶನ್‌ಗಳಿಗೆ Streaming ದೋಷ ನಿರ್ವಹಣೆ ಕಡ್ಡಾಯ**: ಈ ವಿನ್ಯಾಸ `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` ಅತ್ಯಂತ ಮುಖ್ಯ. ಇದಿಲ್ಲದೆ, SSE/JSONL stream ಯಾವುದೇ server-side ದೋಷದ ಸಂದರ್ಭದಲ್ಲಿ ಮೌನವಾಗಿ ನಿಲ್ಲುತ್ತದೆ ಮತ್ತು frontend ಪ್ರತಿಕ್ರಿಯಿಸದೆ ಉಳಿಯುತ್ತದೆ.
18. **Tool ವ್ಯಾಖ್ಯಾನಗಳು ಸಮತಟ್ಟಾದ ಸ್ವರೂಪದಲ್ಲಿರಬೇಕು**: Responses API ಇದನ್ನು ನಿರೀಕ್ಷಿಸುತ್ತದೆ `{"type": "function", "name": ..., "parameters": ...}` — Chat Completions ನ ನೆಸ್ಟೆಡ್ ಸ್ವರೂಪವಲ್ಲ `{"type": "function", "function": {"name": ..., "parameters": ...}}`. Function-calling ಕೋಡ್ ವಲಸೆಯಲ್ಲಿ ಇದು ಅತ್ಯಂತ ಸಾಮಾನ್ಯ ದೋಷ.
19. **`pydantic_function_tool()` ಹೊಂದಾಣಿಕೆಯಾಗುವುದಿಲ್ಲ**: ಈ `openai.pydantic_function_tool()` helper ಇನ್ನೂ ಹಳೆಯ ನೆಸ್ಟೆಡ್ ಸ್ವರೂಪವನ್ನು ಸೃಷ್ಟಿಸುತ್ತದೆ. ಇದನ್ನು ಬಳಸಬೇಡಿ `responses.create()`. Tool schema ಗಳನ್ನು ಕೈಯಾರೆ ವ್ಯಾಖ್ಯಾನಿಸಿ ಅಥವಾ output ಅನ್ನು ಸಮತಟ್ಟುಗೊಳಿಸಿ.
20. **ಟೂಲ್ ಫಲಿತಾಂಶಗಳು ಬಳಸುವ `function_call_output`, ಅಲ್ಲ `role: tool`**: ಟೂಲ್ ಅನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸಿದ ನಂತರ, ಸೇರಿಸಿ `{"type": "function_call_output", "call_id": ..., "output": ...}` — ಅಲ್ಲ `{"role": "tool", "tool_call_id": ..., "content": ...}`ಸಹಾಯಕನ ಟೂಲ್ ವಿನಂತಿಗಾಗಿ, ಬಳಸಿ `messages.extend(response.output)` — ಕೈಯಾರೆ ರಚಿಸಿದ `{"role": "assistant", "tool_calls": [...]}` ಡಿಕ್ಷನರಿ.
21. **`strict: true` ಅಗತ್ಯವಿದೆ `required` + `additionalProperties: false`**: ಟೂಲ್‌ನಲ್ಲಿ ಬಳಸುವಾಗ `strict: true` ಪ್ರತಿಯೊಂದು ಗುಣಲಕ್ಷಣವನ್ನೂ `required` ಅರೇಯಲ್ಲಿ ಪಟ್ಟಿ ಮಾಡಬೇಕು ಮತ್ತು `additionalProperties` ಇರಬೇಕು `false`. ಇವುಗಳಲ್ಲಿ ಯಾವುದಾದರೂ ಇಲ್ಲದಿದ್ದರೆ 400 ದೋಷ ಉಂಟಾಗುತ್ತದೆ.
22. **ಫಂಕ್ಷನ್ ಕರೆ IDಗಳಿಗೆ ನಿರ್ದಿಷ್ಟ ಪೂರ್ವಪ್ರತ್ಯಯಗಳಿವೆ**: ಕೆಲವು ಉದಾಹರಣೆಗಳನ್ನು ಒದಗಿಸುವಾಗ `function_call` ನಲ್ಲಿನ ಐಟಂಗಳನ್ನು `input`ರ `id` ಫೀಲ್ಡ್‌ನ ಆರಂಭದಲ್ಲಿ `fc_` ಮತ್ತು `call_id` ಫೀಲ್ಡ್‌ನ ಆರಂಭದಲ್ಲಿ `call_` (ಉದಾ., `"id": "fc_example1", "call_id": "call_example1"`). ಹಳೆಯ Chat Completions `call_` ಗಾಗಿ ಇರುವ ಪೂರ್ವಪ್ರತ್ಯಯವನ್ನು ಬಳಸಿದರೆ `id` ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ.
23. **GitHub Models, Responses API ಅನ್ನು ಬೆಂಬಲಿಸುವುದಿಲ್ಲ**: ಅಪ್ಲಿಕೇಶನ್‌ನಲ್ಲಿ GitHub Models ಗಾಗಿ ಕೋಡ್ ಮಾರ್ಗವಿದ್ದು ಅದು (`base_url` ಗೆ ಸೂಚಿಸುತ್ತಿದ್ದರೆ `models.github.ai` ಅಥವಾ `models.inference.ai.azure.com`)ಅದನ್ನು ಸಂಪೂರ್ಣವಾಗಿ ತೆಗೆದುಹಾಕಿ. ವಲಸೆ ಹೋಗಲು ಯಾವುದೇ ಮಾರ್ಗವಿಲ್ಲ — Azure OpenAI, OpenAI ಅಥವಾ ಹೊಂದಾಣಿಕೆಯ ಸ್ಥಳೀಯ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗೆ ಬದಲಿಸಿ.
24. **ವಿಷಯ ಫಿಲ್ಟರ್ ದೋಷದ ಪ್ರತಿಕ್ರಿಯೆಯ ರಚನೆ ಬದಲಾಗಿದೆ**: Chat Completions ದೋಷಗಳಲ್ಲಿ `error.body["innererror"]["content_filter_result"]` (ಏಕವಚನ)ಬಳಸುತ್ತವೆ `error.body["content_filters"][0]["content_filter_results"]` (ಬಹುವಚನವನ್ನು, ಅರೇಯೊಳಗೆ). `innererror` ಕೀ ಇನ್ನು ಅಸ್ತಿತ್ವದಲ್ಲಿಲ್ಲ. ಇದನ್ನು ನೇರವಾಗಿ ಪ್ರವೇಶಿಸುವ ಕೋಡ್ `innererror` ಅನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸುವಾಗ ಉಂಟುಮಾಡುತ್ತದೆ `KeyError` ರನ್‌ಟೈಮ್‌ನಲ್ಲಿ — ವಿಷಯ ಫಿಲ್ಟರ್ ನಿಜವಾಗಿಯೂ ಸಕ್ರಿಯವಾದಾಗ ಮಾತ್ರ ಇದು ಕಾಣಿಸಿಕೊಳ್ಳುವುದರಿಂದ, ವಲಸೆಯ ಸಮಯದಲ್ಲಿ ಇದನ್ನು ಗಮನಿಸದೆ ಹೋಗುವುದು ಸುಲಭ. ವಲಸೆಯ ಸಮಯದಲ್ಲಿ ಯಾವಾಗಲೂ ಹುಡುಕಿ `innererror` .
25. **ಕಚ್ಚಾ HTTP ಕರೆಗಳ URL ಮತ್ತು ಬಾಡಿಯನ್ನು ಮರುಬರೆಯಬೇಕು**: Azure OpenAI REST ಅನ್ನು ನೇರವಾಗಿ ಕರೆ ಮಾಡುವ ಅಪ್ಲಿಕೇಶನ್‌ಗಳು (ಮೂಲಕ `requests`, `httpx`, `aiohttp`) ಬಳಸಿಕೊಂಡು `/openai/deployments/{name}/chat/completions?api-version=...` ಗೆ ಬದಲಾಯಿಸಬೇಕು `/openai/v1/responses`. ವಿನಂತಿಯ ಬಾಡಿ ಇದನ್ನು ಬಳಸುತ್ತದೆ `input` ಬದಲಿಗೆ `messages`ಅಗತ್ಯವಿದೆ `max_output_tokens` ಮತ್ತು `store`, ಹಾಗೂ `api-version` ಕ್ವೆರಿ ಪ್ಯಾರಾಮೀಟರ್ ಕೈಬಿಡಲಾಗಿದೆ. ಪ್ರತಿಕ್ರಿಯೆಯ ಬಾಡಿಯ ಪಠ್ಯವು ಇಲ್ಲಿದೆ `output[0].content[0].text` — **ಅಲ್ಲ** `output_text`, ಇದು SDKಯ ಅನುಕೂಲಕ್ಕಾಗಿ ಇರುವ ಗುಣಲಕ್ಷಣವಾಗಿದ್ದು, ಕಚ್ಚಾ REST JSONನಲ್ಲಿ ಇರುವುದಿಲ್ಲ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->