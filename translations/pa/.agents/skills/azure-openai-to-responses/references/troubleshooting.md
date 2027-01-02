# ਸਮੱਸਿਆ-ਨਿਪਟਾਰਾ, ਜੋਖਮ ਸਾਰਣੀ ਅਤੇ ਧਿਆਨਯੋਗ ਗੱਲਾਂ

## 400 ਗਲਤੀਆਂ ਦਾ ਸਮੱਸਿਆ-ਨਿਪਟਾਰਾ

| ਗਲਤੀ | ਹੱਲ |
|-------|-----|
| `missing_required_parameter: tools[0].name` | ਟੂਲ ਪਰਿਭਾਸ਼ਾ ਵਿੱਚ Chat Completions ਦਾ ਪੁਰਾਣਾ nested ਫਾਰਮੈਟ ਵਰਤਿਆ ਗਿਆ ਹੈ | ਇਸ ਤੋਂ ਫਲੈਟ ਕਰੋ `{"type": "function", "function": {"name": ...}}` ਤੱਕ `{"type": "function", "name": ..., "parameters": ...}` — ਨਾਮ, ਵੇਰਵਾ ਅਤੇ ਪੈਰਾਮੀਟਰ ਉੱਪਰੀ ਪੱਧਰ 'ਤੇ ਰੱਖੋ |
| `unknown_parameter: input[N].tool_calls` | ਕਈ-ਵਾਰੀ ਟੂਲ ਨਤੀਜਿਆਂ ਵਿੱਚ Chat Completions ਦਾ ਪੁਰਾਣਾ ਫਾਰਮੈਟ ਵਰਤਿਆ ਗਿਆ ਹੈ | ਬਦਲੋ `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` ਨਾਲ `response.output` ਆਈਟਮਾਂ + `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` ਟੂਲ ਗੁੰਮ ਹੈ `required` ਐਰੇ | ਜਦੋਂ `strict: true`, ਤਾਂ ਸਾਰੀਆਂ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਨੂੰ `required` ਵਿੱਚ ਸੂਚੀਬੱਧ ਕਰਨਾ ਲਾਜ਼ਮੀ ਹੈ ਅਤੇ `additionalProperties: false` ਨੂੰ ਸੈੱਟ ਕਰਨਾ ਲਾਜ਼ਮੀ ਹੈ |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` ਟੂਲ ਗੁੰਮ ਹੈ `additionalProperties: false` | ਜੋੜੋ `"additionalProperties": false` ਪੈਰਾਮੀਟਰ ਆਬਜੈਕਟ ਵਿੱਚ |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | ਕੁਝ-ਉਦਾਹਰਨਾਂ ਵਾਲੀ function_call ID ਦਾ ਪ੍ਰੀਫਿਕਸ ਗਲਤ ਹੈ | ਫੰਕਸ਼ਨ ਕਾਲ ID ਦੀ ਸ਼ੁਰੂਆਤ ਇਸ ਨਾਲ ਹੋਣੀ ਲਾਜ਼ਮੀ ਹੈ `fc_` (ਜਿਵੇਂ, `fc_example1`), ਨਾ ਕਿ `call_` |
| `missing_required_parameter: text.format.name` | ਜੋੜੋ `"name"` ਫਾਰਮੈਟ ਡਿਕਸ਼ਨਰੀ ਵਿੱਚ ਕੁੰਜੀ (ਜਿਵੇਂ, `"name": "Output"`) |
| `invalid_type: text.format` | ਯਕੀਨੀ ਬਣਾਓ ਕਿ `text.format` ਇੱਕ ਡਿਕਸ਼ਨਰੀ ਹੈ ਜਿਸ ਵਿੱਚ `type`, `name`, `strict`, `schema` ਕੁੰਜੀਆਂ ਹਨ — ਸਤਰ ਨਹੀਂ |
| `invalid input content type` | ਵਰਤੋ `input_text`/`output_text` Chat ਦੀ ਬਜਾਏ ਸਮੱਗਰੀ ਦੀਆਂ ਕਿਸਮਾਂ `text` |
| `invalid input content type` (ਚਿੱਤਰ) | ਚਿੱਤਰ ਸਮੱਗਰੀ ਅਜੇ ਵੀ ਇਹ ਵਰਤਦੀ ਹੈ `"type": "image_url"` | ਇਸ ਵਿੱਚ ਬਦਲੋ `"type": "input_image"` |
| `Expected object, got string` 'ਤੇ `image_url` | `image_url` ਅਜੇ ਵੀ ਇੱਕ nested ਆਬਜੈਕਟ ਹੈ `{"url": "..."}` | ਇੱਕ ਸਧਾਰਨ ਸਤਰ ਵਿੱਚ ਬਦਲੋ: `"image_url": "https://..."` ਜਾਂ `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` ਲਈ `max_output_tokens` | ਘੱਟੋ-ਘੱਟ ਮੁੱਲ ਹੈ **16** Azure OpenAI 'ਤੇ। ਜਾਂਚਾਂ ਲਈ 50+ ਅਤੇ ਉਤਪਾਦਨ ਲਈ 1000+ ਵਰਤੋ। |
| `429 Too Many Requests` ਸਟ੍ਰੀਮਿੰਗ ਦੌਰਾਨ | ਰੇਟ ਸੀਮਾ ਲੱਗ ਗਈ। ਸਟ੍ਰੀਮਿੰਗ ਨੂੰ ਇਸ ਵਿੱਚ ਲਪੇਟੋ `try/except`, ਫਰੰਟਐਂਡ ਨੂੰ ਗਲਤੀ JSON ਦਿਓ ਅਤੇ ਬੈਕਆਫ ਲਾਗੂ ਕਰੋ/ਦੁਬਾਰਾ ਕੋਸ਼ਿਸ਼। |
| `KeyError: 'innererror'` ਸਮੱਗਰੀ ਫਿਲਟਰ ਗਲਤੀ 'ਤੇ | Responses API ਵਿੱਚ ਸਮੱਗਰੀ ਫਿਲਟਰ ਗਲਤੀ ਦੇ ਬਾਡੀ ਦਾ ਢਾਂਚਾ ਬਦਲ ਗਿਆ ਹੈ | Chat Completions ਵਰਤਦਾ ਸੀ `error.body["innererror"]["content_filter_result"]`; Responses API ਵਰਤਦਾ ਹੈ `error.body["content_filters"][0]["content_filter_results"]` (ਬਹੁਵਚਨ ਰੂਪ, ਇੱਕ ਐਰੇ ਦੇ ਅੰਦਰ). ਸਾਰੇ `innererror` ਪਹੁੰਚਾਂ ਨੂੰ ਮੁੜ ਲਿਖੋ। |

---

## ਮਾਈਗ੍ਰੇਸ਼ਨ ਜੋਖਮ ਸਾਰਣੀ

| ਲੱਛਣ | ਸੰਭਾਵੀ ਗਲਤੀ | ਹੱਲ |
|---------|---------------|-----|
| ਖਾਲੀ `output_text` / ਕੱਟਿਆ ਹੋਇਆ ਜਵਾਬ | `max_output_tokens` ਤਰਕ ਕਰਨ ਵਾਲੇ ਮਾਡਲਾਂ ਲਈ ਬਹੁਤ ਘੱਟ | ਸੈੱਟ ਕਰੋ `max_output_tokens=1000` ਜਾਂ ਇਸ ਤੋਂ ਵੱਧ — ਤਰਕ ਟੋਕਨ ਵੀ ਸੀਮਾ ਵਿੱਚ ਗਿਣੇ ਜਾਂਦੇ ਹਨ |
| `400 invalid_type: text.format` | ਪਾਸ ਕੀਤਾ `response_format` ਸਤਰ, ਇਸ ਦੀ ਬਜਾਏ `text.format` ਡਿਕਸ਼ਨਰੀ | ਵਰਤੋ `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` 'ਤੇ `/openai/v1/responses` | ਗਲਤ `base_url` — ਗੁੰਮ `/openai/v1/` ਪਿਛੇਤਰ | ਯਕੀਨੀ ਬਣਾਓ `base_url=f"{endpoint}/openai/v1/"` (ਅੰਤ ਵਿੱਚ ਸਲੈਸ਼ ਸਮੇਤ) |
| `401 Unauthorized` 'ਤੇ ਜਾਣ ਤੋਂ ਬਾਅਦ `OpenAI()` | `api_key` ਸੈੱਟ ਨਹੀਂ ਹੈ ਜਾਂ ਟੋਕਨ ਪ੍ਰਦਾਤਾ ਸਹੀ ਤਰ੍ਹਾਂ ਪਾਸ ਨਹੀਂ ਕੀਤਾ ਗਿਆ | EntraID ਲਈ: `api_key=token_provider` (ਕਾਲ ਕਰਨ ਯੋਗ). API ਕੁੰਜੀ ਲਈ: `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| ਮਾਡਲ ਵਾਪਸ ਕਰਦਾ ਹੈ `deployment not found` | `model` ਪੈਰਾਮੀਟਰ ਤੁਹਾਡੇ Azure ਡਿਪਲਾਇਮੈਂਟ ਦੇ ਨਾਮ ਨਾਲ ਮੇਲ ਨਹੀਂ ਖਾਂਦਾ | ਵਰਤੋ `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — ਇਹ ਡਿਪਲਾਇਮੈਂਟ ਦਾ ਨਾਮ ਹੈ, ਮਾਡਲ ਦਾ ਨਹੀਂ |
| `json.loads(resp.output_text)` ਗਲਤੀ ਦਿੰਦਾ ਹੈ `JSONDecodeError` | ਸਕੀਮਾ ਲਾਗੂ ਨਹੀਂ ਹੋਈ ਜਾਂ ਮਾਡਲ strict JSON ਦਾ ਸਮਰਥਨ ਨਹੀਂ ਕਰਦਾ | ਯਕੀਨੀ ਬਣਾਓ `"strict": True` ਸਕੀਮਾ ਵਿੱਚ, ਅਤੇ ਜਾਂਚੋ ਕਿ ਮਾਡਲ structured output ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੈ |
| ਸਟ੍ਰੀਮਿੰਗ ਵਿੱਚ ਕੋਈ `delta` ਇਵੈਂਟ ਨਹੀਂ ਮਿਲਦੇ | ਗਲਤ ਇਵੈਂਟ ਕਿਸਮ ਦੀ ਜਾਂਚ ਕਰਨਾ | ਇਸ 'ਤੇ ਫਿਲਟਰ ਕਰੋ `event.type == "response.output_text.delta"`, Chat ਦੇ `chat.completion.chunk` |
| `400` ਚਿੱਤਰ ਇਨਪੁੱਟ 'ਤੇ ਮਾਈਗ੍ਰੇਸ਼ਨ ਤੋਂ ਬਾਅਦ ਗਲਤੀ | ਚਿੱਤਰ ਸਮੱਗਰੀ ਦੀ ਕਿਸਮ ਅੱਪਡੇਟ ਨਹੀਂ ਕੀਤੀ ਗਈ | ਬਦਲੋ `"type": "image_url"` → `"type": "input_image"` ਅਤੇ ਫਲੈਟ ਕਰੋ `"image_url": {"url": "..."}` → `"image_url": "..."` (ਸਧਾਰਨ ਸਤਰ) |
| ਟੂਲ ਕਾਲਾਂ ਬੇਅੰਤ ਲੂਪ ਕਰਦੀਆਂ ਹਨ | ਅਗਲੀ ਬੇਨਤੀ ਵਿੱਚ ਟੂਲ ਦਾ ਨਤੀਜਾ ਗੁੰਮ ਹੈ `input` | ਟੂਲ ਚਲਾਉਣ ਤੋਂ ਬਾਅਦ, ਇੱਕ `{"type": "function_call_output", "call_id": ..., "output": ...}` ਆਈਟਮ ਨੂੰ `input` ਅਗਲੀ ਬੇਨਤੀ ਵਿੱਚ ਜੋੜੋ |
| `temperature` GPT-5 ਜਾਂ o-series ਨਾਲ ਗਲਤੀ | ਸਪਸ਼ਟ `temperature` ਮੁੱਲ 1 ਤੋਂ ਇਲਾਵਾ | ਹਟਾਓ `temperature` ਜਾਂ ਇਸ 'ਤੇ ਸੈੱਟ ਕਰੋ `1` GPT-5 ਅਤੇ o-series ਮਾਡਲਾਂ ਲਈ (o1, o3-mini, o3, o4-mini) |
| `top_p` o-series ਨਾਲ ਗਲਤੀ | `top_p` ਸਮਰਥਿਤ ਨਹੀਂ | ਹਟਾਓ `top_p` o-series ਮਾਡਲਾਂ ਨੂੰ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦੇ ਸਮੇਂ |
| `max_completion_tokens` ਪਛਾਣਿਆ ਨਹੀਂ ਗਿਆ | Azure-ਵਿਸ਼ੇਸ਼ ਪੈਰਾਮੀਟਰ ਵਰਤਣਾ | ਬਦਲੋ `max_completion_tokens` ਨਾਲ `max_output_tokens`. o-series ਲਈ 4096+ ਸੈੱਟ ਕਰੋ (ਤਰਕ ਟੋਕਨ ਵੀ ਸੀਮਾ ਵਿੱਚ ਗਿਣੇ ਜਾਂਦੇ ਹਨ). |
| ਖਾਲੀ/o-series ਤੋਂ ਕੱਟਿਆ ਹੋਇਆ ਆਉਟਪੁੱਟ | `max_output_tokens` ਬਹੁਤ ਘੱਟ | O-series ਅੰਦਰੂਨੀ ਤੌਰ 'ਤੇ ਤਰਕ ਟੋਕਨ ਵਰਤਦਾ ਹੈ। ਸੈੱਟ ਕਰੋ `max_output_tokens=4096` ਜਾਂ ਇਸ ਤੋਂ ਵੱਧ — 500–1000 ਨਹੀਂ। |
| `400 integer_below_min_value` ਲਈ `max_output_tokens` | 16 ਤੋਂ ਘੱਟ ਮੁੱਲ | Azure OpenAI ਲਾਗੂ ਕਰਦਾ ਹੈ `max_output_tokens >= 16`. ਸਮੋਕ ਟੈਸਟਾਂ ਲਈ 50+ ਅਤੇ ਉਤਪਾਦਨ ਲਈ 1000+ ਵਰਤੋ। |
| `429 Too Many Requests` ਸਟ੍ਰੀਮ ਦੇ ਵਿਚਕਾਰ | Azure OpenAI ਵੱਲੋਂ ਰੇਟ ਸੀਮਾ ਲੱਗੀ | ਗਲਤੀ ਸੰਭਾਲਣ ਤੋਂ ਬਿਨਾਂ ਸਟ੍ਰੀਮ ਚੁੱਪਚਾਪ ਟੁੱਟ ਜਾਂਦੀ ਹੈ। ਹਮੇਸ਼ਾ `async for event in await coroutine:` ਨੂੰ `try/except` ਵਿੱਚ ਲਪੇਟੋ ਅਤੇ `{"error": str(e)}` ਫਰੰਟਐਂਡ ਨੂੰ ਦਿਓ। |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | ਗਲਤ ਟੈਨੈਂਟ ਜਾਂ ਲੌਗ ਇਨ ਨਹੀਂ ਕੀਤਾ | ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ `tenant_id=os.getenv("AZURE_TENANT_ID")` ਪਾਸ ਕਰੋ। ਚਲਾਓ `azd auth login --tenant <tenant-id>` ਸਥਾਨਕ ਤੌਰ 'ਤੇ। |
| `404 Not Found` GitHub Models ਦੀ ਵਰਤੋਂ ਕਰਨਾ (`models.github.ai`) | GitHub Models, Responses API ਦਾ ਸਮਰਥਨ ਨਹੀਂ ਕਰਦਾ | GitHub Models ਵਾਲਾ ਕੋਡ ਮਾਰਗ ਪੂਰੀ ਤਰ੍ਹਾਂ ਹਟਾਓ। Azure OpenAI, OpenAI ਜਾਂ ਇਸ ਦੇ ਅਨੁਕੂਲ ਸਥਾਨਕ ਐਂਡਪੌਇੰਟ ਵਰਤੋ (ਜਿਵੇਂ, Responses ਦਾ ਸਮਰਥਨ ਕਰਨ ਵਾਲਾ Ollama). |
| MAF `OpenAIChatCompletionClient` ਅਜੇ ਵੀ Chat Completions ਵਰਤ ਰਿਹਾ ਹੈ | 1.0.0+ ਵਿੱਚ ਪੁਰਾਣਾ MAF ਕਲਾਇੰਟ ਵਰਤ ਰਿਹਾ ਹੈ | MAF 1.0.0+ ਵਿੱਚ, `OpenAIChatClient` ਮੂਲ ਰੂਪ ਵਿੱਚ Responses API ਵਰਤਦਾ ਹੈ। ਬਦਲੋ `OpenAIChatCompletionClient` ਨਾਲ `OpenAIChatClient`। 1.0.0 ਤੋਂ ਪਹਿਲਾਂ ਵਾਲੇ ਸੰਸਕਰਣ ਲਈ, ਅੱਪਗ੍ਰੇਡ ਕਰੋ `agent-framework-openai>=1.0.0`. |
| LangChain ਏਜੰਟ ਖਾਲੀ ਨਤੀਜਾ ਦਿੰਦਾ ਹੈ ਜਾਂ ਟੂਲ ਕਾਲਾਂ ਨਾਲ ਅਸਫਲ ਹੁੰਦਾ ਹੈ | `ChatOpenAI` Responses API ਨਹੀਂ ਵਰਤ ਰਿਹਾ | ਜੋੜੋ `use_responses_api=True` ਨੂੰ `ChatOpenAI(...)`. ਨਾਲ ਹੀ ਬਦਲੋ `.content` → `.text` ਜਵਾਬ ਸੁਨੇਹਿਆਂ 'ਤੇ। |
| `KeyError: 'innererror'` ਸਮੱਗਰੀ ਫਿਲਟਰ ਗਲਤੀ ਹੈਂਡਲਰ ਵਿੱਚ | Responses API ਵਿੱਚ ਗਲਤੀ ਬਾਡੀ ਦਾ ਢਾਂਚਾ ਬਦਲ ਗਿਆ ਹੈ | ਮੁੜ ਲਿਖੋ `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`. `innererror` ਰੈਪਰ ਹਟਾ ਦਿੱਤਾ ਗਿਆ ਹੈ; ਸਮੱਗਰੀ ਫਿਲਟਰ ਦੇ ਵੇਰਵੇ ਹੁਣ ਸਿਖਰਲੇ ਪੱਧਰ ਦੇ `content_filters` ਐਰੇ ਵਿੱਚ `content_filter_results` (ਬਹੁਵਚਨ ਰੂਪ) ਹਰੇਕ ਐਂਟਰੀ ਦੇ ਅੰਦਰ |
| ਨੂੰ ਸਿੱਧੀ HTTP ਕਾਲ `/openai/deployments/.../chat/completions` 404 ਵਾਪਸ ਕਰਦੀ ਹੈ | Chat Completions ਦਾ ਪੁਰਾਣਾ REST ਐਂਡਪੌਇੰਟ | URL ਨੂੰ ਇਸ ਵਿੱਚ ਮੁੜ ਲਿਖੋ `/openai/v1/responses`. ਬੇਨਤੀ ਦਾ ਬਾਡੀ ਬਦਲੋ: `messages` → `input`, ਜੋੜੋ `max_output_tokens` + `store: false`, ਹਟਾਓ `api-version` ਕੁਐਰੀ ਪੈਰਾਮੀਟਰ। ਜਵਾਬ ਦੀ ਪਾਰਸਿੰਗ ਬਦਲੋ: `choices[0].message.content` → `output[0].content[0].text` (ਨੋਟ: `output_text` ਇੱਕ SDK ਸਹੂਲਤ ਵਾਲੀ ਵਿਸ਼ੇਸ਼ਤਾ ਹੈ, ਕੱਚੇ REST JSON ਵਿੱਚ ਨਹੀਂ). |

---

## ਧਿਆਨਯੋਗ ਗੱਲਾਂ

1. ਜੇ ਤੁਸੀਂ ਪਹਿਲਾਂ ਗੱਲਬਾਤ ਦੀ ਸਥਿਤੀ ਲਈ Chat Completions ਵਰਤਿਆ ਸੀ, ਤਾਂ Responses ਨਾਲ ਆਪਣੀ ਸਥਿਤੀ ਖੁਦ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਸੰਭਾਲੋ।
2. ਪੁਰਾਣੇ `max_output_tokens` ਦੀ ਬਜਾਏ ਇਸ ਨੂੰ ਤਰਜੀਹ ਦਿਓ `max_tokens`.
3. ਵਿੱਚ ਮਾਈਗ੍ਰੇਟ ਕਰਦੇ ਸਮੇਂ `gpt-5`, ਯਕੀਨੀ ਬਣਾਓ ਕਿ `temperature` ਨਿਰਧਾਰਤ ਨਾ ਹੋਵੇ ਜਾਂ ਇਸ 'ਤੇ ਸੈੱਟ ਹੋਵੇ `1`.
4. Chat ਨੂੰ ਬਦਲੋ `content[].type: "text"` Responses ਨਾਲ `content[].type: "input_text"` ਵਰਤੋਂਕਾਰ ਦੇ//ਸਿਸਟਮ ਇਨਪੁੱਟਾਂ ਲਈ।
5. ਲਈ `text.format`, ਇੱਕ ਢੁੱਕਵੀਂ ਡਿਕਸ਼ਨਰੀ ਦਿਓ (ਜਿਵੇਂ, `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`), ਸਧਾਰਨ ਸਤਰ ਨਹੀਂ।
6. ਪੈਰਾਮੀਟਰ `seed` Responses ਵਿੱਚ ਸਮਰਥਿਤ ਨਹੀਂ ਹੈ; ਇਸ ਨੂੰ ਬੇਨਤੀਆਂ ਤੋਂ ਹਟਾਓ।
7. **ਤਰਕ**: ਸਿਰਫ਼ `reasoning` ਸ਼ਾਮਲ ਕਰੋ, ਜੇ ਮੂਲ ਕੋਡ ਵਿੱਚ ਇਹ ਪਹਿਲਾਂ ਹੀ ਵਰਤਿਆ ਗਿਆ ਹੋਵੇ। `reasoning` ਉਹਨਾਂ API ਕਾਲਾਂ ਵਿੱਚ ਨਾ ਜੋੜੋ ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਇਹ ਨਹੀਂ ਸੀ — ਕਈ ਗੈਰ-ਤਰਕ ਮਾਡਲ ਇਸ ਪੈਰਾਮੀਟਰ ਦਾ ਸਮਰਥਨ ਨਹੀਂ ਕਰਦੇ।
8. **`max_output_tokens` ਆਕਾਰ ਨਿਰਧਾਰਤ ਕਰਨਾ**: ਤਰਕ ਕਰਨ ਵਾਲੇ ਮਾਡਲਾਂ ਲਈ (GPT-5-mini, GPT-5, o-series), ਵਰਤੋ `max_output_tokens=4096` ਜਾਂ ਇਸ ਤੋਂ ਵੱਧ — 50–1000 ਨਹੀਂ। ਮਾਡਲ ਦਿਖਣਯੋਗ ਆਉਟਪੁੱਟ ਬਣਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਅੰਦਰੂਨੀ ਤੌਰ 'ਤੇ ਤਰਕ ਟੋਕਨ ਵਰਤਦਾ ਹੈ; ਬਹੁਤ ਘੱਟ ਸੀਮਾਵਾਂ ਕਾਰਨ ਜਵਾਬ ਕੱਟ ਜਾਂ ਖਾਲੀ ਹੋ ਜਾਂਦੇ ਹਨ।
9. **O-series `max_completion_tokens`**: ਜੇ ਮੂਲ ਕੋਡ ਵਿੱਚ ਵਰਤਿਆ ਗਿਆ ਸੀ `max_completion_tokens` (o-series ਲਈ Azure-ਵਿਸ਼ੇਸ਼), ਇਸ ਦੀ ਥਾਂ ਵਰਤੋ `max_output_tokens`. Responses API ਇਸ ਨੂੰ ਸਵੀਕਾਰ ਨਹੀਂ ਕਰਦਾ `max_completion_tokens`.
10. **O-series `reasoning_effort`**: ਜੇ ਮੂਲ ਕੋਡ ਵਰਤਦਾ ਹੈ `reasoning_effort` (ਘੱਟ/ਮੱਧਮ/ਉੱਚ), ਤਾਂ ਇਸ ਨੂੰ Responses API ਕਾਲ ਵਿੱਚ ਮਾਈਗ੍ਰੇਟ ਕਰੋ। `reasoning={"effort": "<value>"}` Responses API ਕਾਲ ਵਿੱਚ।
11. **O-series ਸਟ੍ਰੀਮਿੰਗ ਵਿੱਚ ਦੇਰੀ**: O-series ਮਾਡਲ ਆਉਟਪੁੱਟ ਬਣਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਅੰਦਰੂਨੀ ਤਰਕ ਕਰਦੇ ਹਨ। ਸਟ੍ਰੀਮਿੰਗ ਦੌਰਾਨ, ਪਹਿਲੇ `response.output_text.delta` ਇਵੈਂਟ ਤੋਂ ਪਹਿਲਾਂ ਵਧੇਰੇ ਦੇਰੀ ਦੀ ਉਮੀਦ ਰੱਖੋ। ਇਹ ਆਮ ਗੱਲ ਹੈ — ਮਾਡਲ ਤਰਕ ਕਰ ਰਿਹਾ ਹੈ, ਅਟਕਿਆ ਨਹੀਂ ਹੈ।
9. **`_azure_ad_token_provider` ਹਟਾ ਦਿੱਤਾ ਗਿਆ ਹੈ**: `AsyncOpenAI` / `OpenAI` ਕੋਈ `_azure_ad_token_provider` ਵਿਸ਼ੇਸ਼ਤਾ ਨਹੀਂ ਹੈ। ਇਸ ਵਿਸ਼ੇਸ਼ਤਾ ਤੱਕ ਪਹੁੰਚਣ ਵਾਲੇ ਟੈਸਟ ਜਾਂ ਕੋਡ ਅਸਫਲ ਹੋਣਗੇ `AttributeError`. ਟੋਕਨ ਪ੍ਰਦਾਤਾ ਇਸ ਤਰ੍ਹਾਂ ਪਾਸ ਕੀਤਾ ਜਾਂਦਾ ਹੈ `api_key` ਅਤੇ ਕਲਾਇੰਟ ਆਬਜੈਕਟ 'ਤੇ ਇਸ ਦੀ ਜਾਂਚ ਨਹੀਂ ਕੀਤੀ ਜਾ ਸਕਦੀ।
10. **ਸਨੈਪਸ਼ਾਟ / ਗੋਲਡਨ ਫ਼ਾਈਲਾਂ**: ਜੇ ਟੈਸਟ ਸੂਟ ਸਨੈਪਸ਼ਾਟ ਟੈਸਟਿੰਗ ਵਰਤਦਾ ਹੈ, ਤਾਂ **ਸਾਰੀਆਂ** Chat Completions ਦੇ ਸਟ੍ਰੀਮਿੰਗ ਰੂਪਾਂ ਵਾਲੀਆਂ ਸਨੈਪਸ਼ਾਟ ਫ਼ਾਈਲਾਂ (`choices[0]`, `content_filter_results`, `function_call`ਆਦਿ) ਨੂੰ ਨਵੇਂ Responses ਰੂਪ ਵਿੱਚ ਅੱਪਡੇਟ ਕਰਨਾ ਲਾਜ਼ਮੀ ਹੈ। ਇਹ ਗੱਲ ਆਸਾਨੀ ਨਾਲ ਭੁੱਲੀ ਜਾ ਸਕਦੀ ਹੈ ਅਤੇ ਇਸ ਨਾਲ ਸਨੈਪਸ਼ਾਟ ਅਸਰਸ਼ਨ ਅਸਫਲ ਹੁੰਦੇ ਹਨ।
11. **ਮੌਕ ਮੰਕੀਪੈਚ ਮਾਰਗ**: ਮੰਕੀਪੈਚ ਦਾ ਟਾਰਗੇਟ ਇੱਥੋਂ ਬਦਲਦਾ ਹੈ `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (ਜਾਂ `Responses.create` ਸਿੰਕ ਲਈ)। ਪੁਰਾਣਾ ਮਾਰਗ ਵਰਤਣ ਨਾਲ ਚੁੱਪਚਾਪ ਕੋਈ ਅਸਰ ਨਹੀਂ ਹੁੰਦਾ — ਮੌਕ ਇੰਟਰਸੈਪਟ ਨਹੀਂ ਕਰੇਗਾ ਅਤੇ ਟੈਸਟ ਅਸਲ API ਨੂੰ ਕਾਲ ਕਰਨਗੇ ਜਾਂ ਅਸਫਲ ਹੋਣਗੇ।
12. **`input` ਨਹੀਂ `messages`**: ਮੌਕ ਫੰਕਸ਼ਨਾਂ ਨੂੰ ਪੜ੍ਹਨਾ ਚਾਹੀਦਾ ਹੈ `kwargs.get("input")` ਨਹੀਂ `kwargs.get("messages")`. Responses API ਵਰਤਦਾ ਹੈ `input` ਗੱਲਬਾਤ ਦੇ ਇਤਿਹਾਸ ਲਈ।
13. **ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਦੇ ਨਾਮ**: Azure Identity SDK ਵਰਤਦਾ ਹੈ `AZURE_CLIENT_ID` (ਨਹੀਂ `AZURE_OPENAI_CLIENT_ID`) ਲਈ `ManagedIdentityCredential(client_id=...)`। ਟੈਸਟਾਂ ਵਿੱਚ ਨਾਮ ਬਦਲੋ, `.env` ਫ਼ਾਈਲਾਂ, ਐਪ ਸੈਟਿੰਗਾਂ ਅਤੇ Bicep/ਇਨਫ੍ਰਾਸਟਰੱਕਚਰ ਵਿੱਚ।
14. **`max_output_tokens` ਘੱਟੋ-ਘੱਟ ਮੁੱਲ 16 ਹੈ**: Azure OpenAI, 16 ਤੋਂ ਘੱਟ ਮੁੱਲਾਂ ਨੂੰ ਇਸ ਗਲਤੀ ਨਾਲ ਰੱਦ ਕਰਦਾ ਹੈ `400 integer_below_min_value`. ਵਰਤੋ `50` ਸਮੋਕ ਟੈਸਟਾਂ ਲਈ, `1000`ਉਤਪਾਦਨ ਲਈ +। ਪੁਰਾਣੇ `max_tokens` ਦੀ ਅਜਿਹੀ ਕੋਈ ਘੱਟੋ-ਘੱਟ ਸੀਮਾ ਨਹੀਂ ਸੀ।
15. **`tenant_id` ਲਈ `AzureDeveloperCliCredential`**: ਜਦੋਂ Azure OpenAI ਸਰੋਤ ਕਿਸੇ ਹੋਰ ਟੈਨੈਂਟ ਵਿੱਚ ਹੋਵੇ, ਤਾਂ ਤੁਹਾਨੂੰ **ਲਾਜ਼ਮੀ ਤੌਰ 'ਤੇ** ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਪਾਸ ਕਰਨਾ ਚਾਹੀਦਾ ਹੈ — `tenant_id` । `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`ਇਸ ਤੋਂ ਬਿਨਾਂ, ਕ੍ਰੈਡੈਂਸ਼ਲ ਚੁੱਪਚਾਪ ਗਲਤ ਟੈਨੈਂਟ ਵਰਤਦਾ ਹੈ ਅਤੇ ਵਾਪਸ ਕਰਦਾ ਹੈ `401`.
16. **ਸਟ੍ਰੀਮਿੰਗ ਵਿੱਚ ਰੇਟ ਸੀਮਾਵਾਂ ਵੱਖਰੇ ਢੰਗ ਨਾਲ ਸਾਹਮਣੇ ਆਉਂਦੀਆਂ ਹਨ**: Chat Completions ਨਾਲ, ਆਮ ਤੌਰ 'ਤੇ 429 ਕਾਰਨ ਸਟ੍ਰੀਮ ਸ਼ੁਰੂ ਨਹੀਂ ਹੁੰਦੀ ਸੀ। Responses API ਸਟ੍ਰੀਮਿੰਗ ਨਾਲ, 429 ਗਲਤੀ **ਸਟ੍ਰੀਮ ਦੇ ਵਿਚਕਾਰ** ਆ ਸਕਦੀ ਹੈ — ਐਸਿੰਕ ਇਟਰੇਟਰ ਇੱਕ ਅਪਵਾਦ ਉਠਾਉਂਦਾ ਹੈ। ਸਟ੍ਰੀਮਿੰਗ ਲੂਪ ਨੂੰ ਹਮੇਸ਼ਾ `try/except` ਵਿੱਚ ਲਪੇਟੋ ਅਤੇ ਗਲਤੀ ਵਾਲੀ JSON ਲਾਈਨ ਦਿਓ, ਤਾਂ ਜੋ ਫਰੰਟਐਂਡ ਇਸ ਨੂੰ ਢੰਗ ਨਾਲ ਸੰਭਾਲ ਸਕੇ।
17. **ਵੈੱਬ ਐਪਾਂ ਲਈ ਸਟ੍ਰੀਮਿੰਗ ਗਲਤੀ ਸੰਭਾਲਣਾ ਲਾਜ਼ਮੀ ਹੈ**: ਪੈਟਰਨ `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` ਅਤਿ ਮਹੱਤਵਪੂਰਨ ਹੈ। ਇਸ ਤੋਂ ਬਿਨਾਂ, SSE/JSONL ਸਟ੍ਰੀਮ ਸਰਵਰ-ਪਾਸੇ ਦੀ ਕਿਸੇ ਵੀ ਗਲਤੀ 'ਤੇ ਚੁੱਪਚਾਪ ਬੰਦ ਹੋ ਜਾਂਦੀ ਹੈ ਅਤੇ ਫਰੰਟਐਂਡ ਅਟਕ ਜਾਂਦਾ ਹੈ।
18. **ਟੂਲ ਪਰਿਭਾਸ਼ਾਵਾਂ ਦਾ ਫਲੈਟ ਫਾਰਮੈਟ ਵਿੱਚ ਹੋਣਾ ਲਾਜ਼ਮੀ ਹੈ**: Responses API ਇਹ ਉਮੀਦ ਕਰਦਾ ਹੈ `{"type": "function", "name": ..., "parameters": ...}` — Chat Completions ਵਾਲਾ nested `{"type": "function", "function": {"name": ..., "parameters": ...}}`ਨਹੀਂ। ਫੰਕਸ਼ਨ-ਕਾਲ ਕੋਡ ਲਈ ਇਹ ਮਾਈਗ੍ਰੇਸ਼ਨ ਦੀ ਸਭ ਤੋਂ ਆਮ ਗਲਤੀ ਹੈ।
19. **`pydantic_function_tool()` ਅਨੁਕੂਲ ਨਹੀਂ ਹੈ**: ਇਹ `openai.pydantic_function_tool()` ਹੈਲਪਰ ਅਜੇ ਵੀ ਪੁਰਾਣਾ nested ਫਾਰਮੈਟ ਬਣਾਉਂਦਾ ਹੈ। ਇਸ ਨੂੰ `responses.create()`ਨਾਲ ਨਾ ਵਰਤੋ। ਟੂਲ ਸਕੀਮਾਵਾਂ ਹੱਥੀਂ ਪਰਿਭਾਸ਼ਿਤ ਕਰੋ ਜਾਂ ਆਉਟਪੁੱਟ ਨੂੰ ਫਲੈਟ ਕਰੋ।
20. **ਟੂਲ ਦੇ ਨਤੀਜੇ ਵਰਤਦੇ ਹਨ `function_call_output`, ਨਾ ਕਿ `role: tool`**: ਟੂਲ ਚਲਾਉਣ ਤੋਂ ਬਾਅਦ, ਜੋੜੋ `{"type": "function_call_output", "call_id": ..., "output": ...}` — ਨਾ ਕਿ `{"role": "tool", "tool_call_id": ..., "content": ...}`ਸਹਾਇਕ ਦੀ ਟੂਲ ਬੇਨਤੀ ਲਈ, ਵਰਤੋ `messages.extend(response.output)` — ਹੱਥੀਂ ਬਣਾਈ `{"role": "assistant", "tool_calls": [...]}` dict.
21. **`strict: true` ਲਾਜ਼ਮੀ ਕਰਦਾ ਹੈ `required` + `additionalProperties: false`**: ਜਦੋਂ ਵਰਤਦੇ ਹੋ `strict: true` ਕਿਸੇ ਟੂਲ 'ਤੇ, ਹਰ ਪ੍ਰਾਪਰਟੀ `required` ਐਰੇ ਵਿੱਚ ਅਤੇ `additionalProperties` ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ `false`. ਦੋਵਾਂ ਵਿੱਚੋਂ ਕੋਈ ਵੀ ਗੁੰਮ ਹੋਣ 'ਤੇ 400 ਗਲਤੀ ਆਉਂਦੀ ਹੈ।
22. **ਫੰਕਸ਼ਨ ਕਾਲ IDs ਦੇ ਖਾਸ ਪ੍ਰੀਫਿਕਸ ਹੁੰਦੇ ਹਨ**: ਜਦੋਂ few-shot `function_call` ਵਿੱਚ ਆਈਟਮਾਂ `input`ਵਿੱਚ ਦਿੰਦੇ ਹੋ, ਤਾਂ `id` ਫੀਲਡ ਦੀ ਸ਼ੁਰੂਆਤ ਇਸ ਨਾਲ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ `fc_` ਅਤੇ `call_id` ਫੀਲਡ ਦੀ ਸ਼ੁਰੂਆਤ ਇਸ ਨਾਲ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ `call_` (ਜਿਵੇਂ, `"id": "fc_example1", "call_id": "call_example1"`). ਪੁਰਾਣਾ Chat Completions `call_` ਲਈ ਪ੍ਰੀਫਿਕਸ `id` ਰੱਦ ਕਰ ਦਿੱਤਾ ਜਾਂਦਾ ਹੈ।
23. **GitHub Models, Responses API ਦਾ ਸਮਰਥਨ ਨਹੀਂ ਕਰਦਾ**: ਜੇ ਐਪ ਵਿੱਚ GitHub Models ਦਾ ਕੋਡ ਪਾਥ ਹੈ (`base_url` ਜੋ ਇਸ ਵੱਲ ਇਸ਼ਾਰਾ ਕਰਦਾ ਹੋਵੇ `models.github.ai` ਜਾਂ `models.inference.ai.azure.com`)ਤਾਂ ਇਸਨੂੰ ਪੂਰੀ ਤਰ੍ਹਾਂ ਹਟਾ ਦਿਓ। ਮਾਈਗ੍ਰੇਸ਼ਨ ਦਾ ਕੋਈ ਰਸਤਾ ਨਹੀਂ — Azure OpenAI, OpenAI ਜਾਂ ਕਿਸੇ ਅਨੁਕੂਲ ਸਥਾਨਕ ਐਂਡਪੌਇੰਟ 'ਤੇ ਸਵਿੱਚ ਕਰੋ।
24. **ਸਮੱਗਰੀ ਫਿਲਟਰ ਦੀ ਗਲਤੀ ਦੇ ਬਾਡੀ ਦੀ ਬਣਤਰ ਬਦਲ ਗਈ**: Chat Completions ਦੀਆਂ ਗਲਤੀਆਂ ਵਿੱਚ `error.body["innererror"]["content_filter_result"]` (ਇਕਵਚਨ). Responses API ਦੀਆਂ ਗਲਤੀਆਂ ਵਰਤਦੀਆਂ ਹਨ `error.body["content_filters"][0]["content_filter_results"]` (ਬਹੁਵਚਨ, ਇੱਕ ਐਰੇ ਦੇ ਅੰਦਰ). `innererror` ਕੁੰਜੀ ਹੁਣ ਮੌਜੂਦ ਨਹੀਂ ਹੈ। ਸਿੱਧੇ ਇਸ ਤੱਕ ਪਹੁੰਚ ਕਰਨ ਵਾਲਾ ਕੋਡ `innererror` ਪੈਦਾ ਕਰੇਗਾ `KeyError` ਰੰਨਟਾਈਮ 'ਤੇ — ਮਾਈਗ੍ਰੇਸ਼ਨ ਦੌਰਾਨ ਇਹ ਗੱਲ ਆਸਾਨੀ ਨਾਲ ਨਜ਼ਰਅੰਦਾਜ਼ ਹੋ ਸਕਦੀ ਹੈ, ਕਿਉਂਕਿ ਇਹ ਸਿਰਫ਼ ਉਦੋਂ ਸਾਹਮਣੇ ਆਉਂਦੀ ਹੈ ਜਦੋਂ ਸਮੱਗਰੀ ਫਿਲਟਰ ਅਸਲ ਵਿੱਚ ਸਰਗਰਮ ਹੁੰਦਾ ਹੈ। ਮਾਈਗ੍ਰੇਸ਼ਨ ਦੌਰਾਨ ਹਮੇਸ਼ਾ `innererror` ਲਈ grep ਕਰੋ।
25. **ਕੱਚੀਆਂ HTTP ਕਾਲਾਂ ਲਈ URL + ਬਾਡੀ ਮੁੜ ਲਿਖਣੀ ਲੋੜੀਂਦੀ ਹੈ**: Azure OpenAI REST ਨੂੰ ਸਿੱਧੇ ਕਾਲ ਕਰਨ ਵਾਲੀਆਂ ਐਪਾਂ (ਰਾਹੀਂ `requests`, `httpx`, `aiohttp`) ਦੀ ਵਰਤੋਂ ਕਰਦੇ ਹੋਏ `/openai/deployments/{name}/chat/completions?api-version=...` ਵੱਲ ਬਦਲਣੀਆਂ ਚਾਹੀਦੀਆਂ ਹਨ `/openai/v1/responses`ਬੇਨਤੀ ਦੀ ਬਾਡੀ ਵਿੱਚ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ `input` ਦੀ ਬਜਾਏ `messages`ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ `max_output_tokens` ਅਤੇ `store`ਅਤੇ `api-version` ਕੁਐਰੀ ਪੈਰਾਮੀਟਰ ਹਟਾ ਦਿੱਤਾ ਜਾਂਦਾ ਹੈ। ਜਵਾਬ ਦੇ ਬਾਡੀ ਦਾ ਟੈਕਸਟ ਇੱਥੇ ਹੁੰਦਾ ਹੈ `output[0].content[0].text` — **ਨਾ ਕਿ** `output_text`ਜੋ SDK ਦੀ ਸੁਵਿਧਾ ਵਾਲੀ ਪ੍ਰਾਪਰਟੀ ਹੈ ਅਤੇ ਕੱਚੇ REST JSON ਵਿੱਚ ਮੌਜੂਦ ਨਹੀਂ ਹੁੰਦੀ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->