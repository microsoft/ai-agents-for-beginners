# Troubleshooting, Tábil Risk & Wetin Fit Cause Wahala

## How to Fix 400 Errors

| Error | How to Fix Am |
|-------|-----|
| `missing_required_parameter: tools[0].name` | Tool definition dey use old nested format wey Chat Completions use | Flatten am from `{"type": "function", "function": {"name": ...}}` go `{"type": "function", "name": ..., "parameters": ...}` — put name, description, parameters for top level |
| `unknown_parameter: input[N].tool_calls` | Multi-turn tool results dey use old Chat Completions format | Change `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` to `response.output` items + `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` tool dey miss `required` array | When `strict: true`, you must list all properties for `required` and `additionalProperties: false` must be set |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` tool dey miss `additionalProperties: false` | Add `"additionalProperties": false` to the parameters object |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | Few-shot function_call ID get wrong prefix | Function call IDs must start with `fc_` (for example, `fc_example1`), no be `call_` |
| `missing_required_parameter: text.format.name` | Add `"name"` key to the format dict (for example, `"name": "Output"`) |
| `invalid_type: text.format` | Make sure say `text.format` na dict wey get `type`, `name`, `strict`, `schema` keys — no be string |
| `invalid input content type` | Use `input_text`/`output_text` content types instead of Chat `text` |
| `invalid input content type` (image) | Image content still dey use `"type": "image_url"` | Change am to `"type": "input_image"` |
| `Expected object, got string` on `image_url` | `image_url` still be nested object `{"url": "..."}` | Flatten am to plain string: `"image_url": "https://..."` or `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` for `max_output_tokens` | Minimum na **16** for Azure OpenAI. Use 50+ for tests, 1000+ for production. |
| `429 Too Many Requests` while e dey stream | Rate limit don reach. Wrap streaming inside `try/except`, send error JSON give frontend, and implement backoff/retry. |
| `KeyError: 'innererror'` when content filter error happen | Content filter error body structure don change for Responses API | Chat Completions dey use `error.body["innererror"]["content_filter_result"]`; Responses API dey use `error.body["content_filters"][0]["content_filter_results"]` (plural, inside array). Change all `innererror` access. |

---

## Migration Risk Table

| Symptom | Likely Mistake | How to Fix Am |
|---------|---------------|-----|
| Empty `output_text` / response wey truncate | `max_output_tokens` reasoning models get am too low | Set `max_output_tokens=1000` or higher — reasoning tokens dey count against the limit |
| `400 invalid_type: text.format` | You pass `response_format` string instead of `text.format` dict | Use `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` on `/openai/v1/responses` | Wrong `base_url` — `/openai/v1/` suffix dey miss | Make sure say `base_url=f"{endpoint}/openai/v1/"` (get trailing slash) |
| `401 Unauthorized` after you switch go `OpenAI()` | `api_key` no set am or dem no pass token provider correct | For EntraID: `api_key=token_provider` (the callable). For API key: `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| Model dey return `deployment not found` | `model` param no match your Azure deployment name | Use `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — na the deployment name be this, no be model name |
| `json.loads(resp.output_text)` dey raise `JSONDecodeError` | Schema no dey enforced or model no support strict JSON | Make sure say `"strict": True` dey inside schema, and check say model support structured output |
| Streaming no dey yield `delta` events | You dey check wrong event type | Filter on `event.type == "response.output_text.delta"`, no be Chat's `chat.completion.chunk` |
| `400` error happen for image input after migration | You no update image content type | Change `"type": "image_url"` → `"type": "input_image"` and flatten am to `"image_url": {"url": "..."}` → `"image_url": "..."` (plain string) |
| Tool calls dey loop forever | Tool result dey miss for follow-up `input` | After you run tool, add one `{"type": "function_call_output", "call_id": ..., "output": ...}` item to `input` for the next request |
| `temperature` error with GPT-5 or o-series | Explicit `temperature` value wey no be 1 | Remove `temperature` or set am to `1` for GPT-5 and o-series models (o1, o3-mini, o3, o4-mini) |
| `top_p` error with o-series | `top_p` no dey supported | Remove `top_p` when you dey target o-series models |
| `max_completion_tokens` no recognize am | You dey use Azure-specific parameter | Change `max_completion_tokens` to `max_output_tokens`. Set am to 4096+ for o-series (reasoning tokens dey count against the limit). |
| Empty/output from o-series wey truncate | `max_output_tokens` too low | O-series dey use reasoning tokens internally. Set `max_output_tokens=4096` or higher — no be 500–1000. |
| `400 integer_below_min_value` for `max_output_tokens` | Value dey below 16 | Azure OpenAI dey enforce `max_output_tokens >= 16`. Use 50+ for smoke tests, 1000+ for production. |
| `429 Too Many Requests` as e dey stream | Azure OpenAI don rate-limit you | Stream fit stop without warning if no error handling dey. Always wrap `async for event in await coroutine:` inside `try/except` and send `{"error": str(e)}` go frontend. |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | Wrong tenant or you no login | Pass `tenant_id=os.getenv("AZURE_TENANT_ID")` by name. Run am `azd auth login --tenant <tenant-id>` for your own machine. |
| `404 Not Found` wey dey use GitHub Models (`models.github.ai`) | GitHub Models no support Responses API | Remove GitHub Models code path completely. Use Azure OpenAI, OpenAI, or compatible local endpoint (for example, Ollama wey support Responses). |
| MAF `OpenAIChatCompletionClient` still dey use Chat Completions | You dey use old MAF client for 1.0.0+ | For MAF 1.0.0+, `OpenAIChatClient` dey use Responses API by default. Change `OpenAIChatCompletionClient` to `OpenAIChatClient`. If na version before 1.0.0, upgrade go `agent-framework-openai>=1.0.0`. |
| LangChain agent dey return empty or fail when e call tools | `ChatOpenAI` no dey use Responses API | Add `use_responses_api=True` to `ChatOpenAI(...)`. Also change `.content` → `.text` for response messages. |
| `KeyError: 'innererror'` inside content filter error handler | Error body structure don change for Responses API | Change `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`. The `innererror` wrapper don comot; content filter details dey inside top-level `content_filters` array wey get `content_filter_results` (plural) inside each entry. |
| Raw HTTP call to `/openai/deployments/.../chat/completions` dey return 404 | Old Chat Completions REST endpoint | Rewrite URL to `/openai/v1/responses`. Change request body: `messages` → `input`, add `max_output_tokens` + `store: false`, remove `api-version` query param. Change how you parse response: `choices[0].message.content` → `output[0].content[0].text` (note: `output_text` na SDK convenience property, e no dey inside raw REST JSON). |

---

## Wetin Fit Cause Wahala

1. If you don use Chat Completions for conversation state before, manage your own state directly with Responses.
2. Better make you use `max_output_tokens` instead of old `max_tokens`.
3. When you dey migrate go `gpt-5`, make sure say `temperature` no dey specified or you set am to `1`.
4. Change Chat `content[].type: "text"` to Responses `content[].type: "input_text"` for user/system inputs.
5. For `text.format`, provide correct dict (for example, `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`), no be plain string.
6. The `seed` parameter no dey supported for Responses; remove am from requests.
7. **Reasoning**: Only include `reasoning` if the original code don already use am. No add `reasoning` to API calls wey no get am before — plenty models wey no use reasoning no support this parameter.
8. **`max_output_tokens` sizing**: For reasoning models (GPT-5-mini, GPT-5, o-series), use `max_output_tokens=4096` or higher — no be 50–1000. The model dey use reasoning tokens internally before e generate output wey people fit see; if limit too low, responses fit truncate or come out empty.
9. **O-series `max_completion_tokens`**: If the original code use `max_completion_tokens` (the Azure-specific one for o-series), change am to `max_output_tokens`. Responses API no accept `max_completion_tokens`.
10. **O-series `reasoning_effort`**: If the original code use `reasoning_effort` (low/medium/high), migrate am to `reasoning={"effort": "<value>"}` inside the Responses API call.
11. **O-series streaming delay**: O-series models dey do internal reasoning before dem generate output. When you dey stream, expect say e go take longer before the first `response.output_text.delta` event. Na normal — the model dey reason, e no hang.
9. **`_azure_ad_token_provider` don comot**: `AsyncOpenAI` / `OpenAI` no get `_azure_ad_token_provider` attribute. Tests or code wey access this attribute go fail with `AttributeError`. Dem dey pass token provider as `api_key` and you no fit inspect am on the client object.
10. **Snapshot / golden files**: If the test suite dey use snapshot testing, **all** snapshot files wey get Chat Completions streaming shapes (`choices[0]`, `content_filter_results`, `function_call`, and so on) must change to the new Responses shape. E easy to miss this, and e dey cause snapshot assertion failures.
11. **Mock monkeypatch path**: The monkeypatch target dey change from `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (or `Responses.create` for sync). If you use the old path, e no go do anything — the mock no go intercept, and tests go hit real API or fail.
12. **`input` no be `messages`**: Mock functions must read `kwargs.get("input")` no be `kwargs.get("messages")`. Responses API dey use `input` for conversation history.
13. **Env var naming**: Azure Identity SDK dey use `AZURE_CLIENT_ID` (no be `AZURE_OPENAI_CLIENT_ID`) for `ManagedIdentityCredential(client_id=...)`. Rename am for tests, `.env` files, app settings, and Bicep/infra.
14. **`max_output_tokens` minimum na 16**: Azure OpenAI dey reject values below 16 with `400 integer_below_min_value`. Use `50` for smoke tests, `1000`+ for production. The old `max_tokens` no get this kind minimum.
15. **`tenant_id` for `AzureDeveloperCliCredential`**: When the Azure OpenAI resource dey inside different tenant, you **must** pass `tenant_id` by name — `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`. If you no do am, the credential go use wrong tenant without warning and return `401`.
16. **Rate limits dey show up differently during streaming**: With Chat Completions, 429 usually stop the stream from starting. With Responses API streaming, 429 fit happen **while e dey stream** — the async iterator go raise exception. Always wrap the streaming loop inside `try/except` and send one error JSON line so frontend fit handle am well.
17. **Web apps must get streaming error handling**: The pattern `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` na important. Without am, the SSE/JSONL stream go stop without warning if any server-side error happen, and frontend go hang.
18. **Tool definitions must use flat format**: Responses API dey expect `{"type": "function", "name": ..., "parameters": ...}` — no be the nested format wey Chat Completions `{"type": "function", "function": {"name": ..., "parameters": ...}}`dey use. Na this be the commonest migration error for function-calling code.
19. **`pydantic_function_tool()` no compatible**: The `openai.pydantic_function_tool()` helper still dey generate the old nested format. No use am with `responses.create()`. Define tool schemas by hand or flatten the output.
20. **Results wey tool return dey use `function_call_output`, no be `role: tool`**: After you run one tool, add `{"type": "function_call_output", "call_id": ..., "output": ...}` — no be `{"role": "tool", "tool_call_id": ..., "content": ...}`. For the assistant tool request, use `messages.extend(response.output)` — no be manual `{"role": "assistant", "tool_calls": [...]}` dict.
21. **`strict: true` gats `required` + `additionalProperties: false`**: When you use `strict: true` on one tool, you gats list every property for the `required` array and `additionalProperties` gats be `false`. If you miss either one, e go cause 400 error.
22. **Function call IDs get specific prefixes**: When you dey provide few-shot `function_call` items for `input`, the `id` field gats start with `fc_` and the `call_id` field gats start with `call_` (for example, `"id": "fc_example1", "call_id": "call_example1"`). To use the old Chat Completions `call_` prefix for `id` dem go reject am.
23. **GitHub Models no dey support Responses API**: If the app get one GitHub Models code path (`base_url` wey dey point to `models.github.ai` or `models.inference.ai.azure.com`), remove am completely. No migration path dey — switch go Azure OpenAI, OpenAI, or one compatible local endpoint.
24. **Content filter error body structure don change**: Chat Completions errors use `error.body["innererror"]["content_filter_result"]` (singular). Responses API errors use `error.body["content_filters"][0]["content_filter_results"]` (plural, inside one array). The `innererror` key no dey again. Code wey directly access `innererror` go raise `KeyError` for runtime — na easy thing to miss during migration because e only show face when the content filter really trigger. Always grep for `innererror` during migration.
25. **Raw HTTP calls need URL + body rewrite**: Apps wey dey call Azure OpenAI REST directly (through `requests`, `httpx`, `aiohttp`) wey dey use `/openai/deployments/{name}/chat/completions?api-version=...` must switch go `/openai/v1/responses`. The request body dey use `input` instead of `messages`, e need `max_output_tokens` and `store`, and dem don drop the `api-version` query param. The response body text dey for `output[0].content[0].text` — **no be** `output_text`, wey be SDK convenience property wey no dey inside the raw REST JSON.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->