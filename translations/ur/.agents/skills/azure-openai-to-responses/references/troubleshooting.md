# مسائل کا حل، خطرات کی جدول اور اہم باتیں

## 400 کی خرابیوں کا حل

| خرابی | درستگی |
|-------|-----|
| `missing_required_parameter: tools[0].name` | ٹول کی تعریف میں Chat Completions کا پرانا نیسٹڈ فارمیٹ استعمال ہو رہا ہے | اس سے فلیٹ کریں `{"type": "function", "function": {"name": ...}}` میں بدلیں `{"type": "function", "name": ..., "parameters": ...}` — name، description، parameters اوپری سطح پر رکھیں |
| `unknown_parameter: input[N].tool_calls` | متعدد ٹرنز کے ٹول نتائج میں Chat Completions کا پرانا فارمیٹ استعمال ہو رہا ہے | اسے بدلیں `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` سے `response.output` items + `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` tool موجود نہیں `required` array | جب `strict: true`، تو تمام پراپرٹیز کو `required` میں درج کرنا ضروری ہے اور `additionalProperties: false` کو سیٹ کرنا ضروری ہے |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` tool موجود نہیں `additionalProperties: false` | شامل کریں `"additionalProperties": false` parameters آبجیکٹ میں |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | Few-shot function_call ID کا سابقہ غلط ہے | Function call IDs کا آغاز اس سے ہونا چاہیے `fc_` (مثلاً، `fc_example1`)سے نہیں `call_` |
| `missing_required_parameter: text.format.name` | شامل کریں `"name"` format dict میں key (مثلاً، `"name": "Output"`) |
| `invalid_type: text.format` | یقینی بنائیں کہ `text.format` ایک dict ہے جس میں `type`, `name`, `strict`, `schema` keys ہوں — string نہیں |
| `invalid input content type` | استعمال کریں `input_text`/`output_text` Chat کے بجائے content types `text` |
| `invalid input content type` (image) | تصویر کا مواد اب بھی استعمال کرتا ہے `"type": "image_url"` | اس میں بدلیں `"type": "input_image"` |
| `Expected object, got string` میں `image_url` | `image_url` اب بھی نیسٹڈ آبجیکٹ ہے `{"url": "..."}` | سادہ string میں تبدیل کریں: `"image_url": "https://..."` یا `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` کے لیے `max_output_tokens` | کم از کم حد ہے **16** Azure OpenAI پر۔ ٹیسٹ کے لیے 50+ اور پروڈکشن کے لیے 1000+ استعمال کریں۔ |
| `429 Too Many Requests` streaming کے دوران | Rate limit لگ گئی ہے۔ Streaming کو اس میں لپیٹیں `try/except`، frontend کو error JSON بھیجیں، اور backoff نافذ کریں/retry۔ |
| `KeyError: 'innererror'` content filter کی خرابی پر | Responses API میں content filter کی خرابی کے body کا ڈھانچہ بدل گیا ہے | Chat Completions میں استعمال ہوتا تھا `error.body["innererror"]["content_filter_result"]`؛ Responses API استعمال کرتی ہے `error.body["content_filters"][0]["content_filter_results"]` (جمع کی صورت، ایک array کے اندر)تمام `innererror` رسائی۔ |

---

## مائیگریشن کے خطرات کی جدول

| علامت | ممکنہ غلطی | درستگی |
|---------|---------------|-----|
| خالی `output_text` / کٹا ہوا response | `max_output_tokens` reasoning models کے لیے بہت کم | سیٹ کریں `max_output_tokens=1000` یا زیادہ — reasoning tokens بھی حد میں شمار ہوتے ہیں |
| `400 invalid_type: text.format` | بطور `response_format` string دیا گیا، بجائے `text.format` dict کے | استعمال کریں `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` پر `/openai/v1/responses` | غلط `base_url` — suffix غائب ہے `/openai/v1/` یقینی بنائیں کہ | کو `base_url=f"{endpoint}/openai/v1/"` (آخر میں slash کے ساتھ) |
| `401 Unauthorized` پر منتقل ہونے کے بعد `OpenAI()` | `api_key` سیٹ نہیں، یا token provider درست طور پر نہیں دیا گیا | EntraID کے لیے: `api_key=token_provider` (قابلِ کال)۔ API key کے لیے: `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| ماڈل واپس کرتا ہے `deployment not found` | `model` param آپ کے Azure deployment name سے مطابقت نہیں رکھتا | استعمال کریں `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — یہ deployment name ہے، model name نہیں |
| `json.loads(resp.output_text)` خرابی دیتا ہے `JSONDecodeError` | Schema نافذ نہیں ہوا یا ماڈل strict JSON کو سپورٹ نہیں کرتا | یقینی بنائیں کہ `"strict": True` schema میں موجود ہے، اور تصدیق کریں کہ ماڈل structured output کو سپورٹ کرتا ہے |
| Streaming میں کوئی `delta` events نہیں ملتے | غلط event type چیک کیا جا رہا ہے | اس پر فلٹر کریں `event.type == "response.output_text.delta"`، Chat کے `chat.completion.chunk` |
| `400` image input پر مائیگریشن کے بعد خرابی | Image content type اپ ڈیٹ نہیں کیا گیا | بدلیں `"type": "image_url"` → `"type": "input_image"` اور اسے تبدیل کریں `"image_url": {"url": "..."}` → `"image_url": "..."` (سادہ string میں) |
| Tool calls کا loop لامتناہی چلتا ہے | اگلی درخواست میں tool result موجود نہیں `input` | ٹول چلانے کے بعد، ایک `{"type": "function_call_output", "call_id": ..., "output": ...}` item کو `input` اگلی درخواست میں شامل کریں |
| `temperature` GPT-5 یا o-series کے ساتھ خرابی | واضح `temperature` کی قدر 1 کے علاوہ ہے | ہٹائیں `temperature` یا اسے سیٹ کریں `1` GPT-5 اور o-series ماڈلز کے لیے (o1, o3-mini, o3, o4-mini) |
| `top_p` o-series کے ساتھ خرابی | `top_p` سپورٹڈ نہیں | ہٹائیں `top_p` o-series ماڈلز کے لیے استعمال کرتے وقت |
| `max_completion_tokens` پہچانا نہیں گیا | Azure کے لیے مخصوص parameter استعمال ہو رہا ہے | بدلیں `max_completion_tokens` سے `max_output_tokens`۔ o-series کے لیے اسے 4096+ پر سیٹ کریں (reasoning tokens بھی حد میں شمار ہوتے ہیں). |
| خالی/o-series سے کٹا ہوا output | `max_output_tokens` بہت کم | O-series اندرونی طور پر reasoning tokens استعمال کرتی ہے۔ سیٹ کریں `max_output_tokens=4096` یا زیادہ — 500–1000 نہیں۔ |
| `400 integer_below_min_value` کے لیے `max_output_tokens` | قیمت 16 سے کم ہے | Azure OpenAI نافذ کرتا ہے `max_output_tokens >= 16`۔ smoke tests کے لیے 50+ اور پروڈکشن کے لیے 1000+ استعمال کریں۔ |
| `429 Too Many Requests` stream کے دوران | Azure OpenAI کی جانب سے Rate limit لگ گئی | Error handling کے بغیر stream خاموشی سے ٹوٹ جاتی ہے۔ ہمیشہ اسے لپیٹیں `async for event in await coroutine:` میں `try/except` اور `{"error": str(e)}` frontend کو بھیجیں۔ |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | غلط tenant یا لاگ اِن نہیں | واضح طور پر پاس کریں `tenant_id=os.getenv("AZURE_TENANT_ID")` ۔ مقامی طور پر چلائیں `azd auth login --tenant <tenant-id>` ۔ |
| `404 Not Found` GitHub Models استعمال کرتے وقت (`models.github.ai`) | GitHub Models، Responses API کو سپورٹ نہیں کرتا | GitHub Models کا code path مکمل طور پر ہٹا دیں۔ Azure OpenAI، OpenAI یا مطابقت رکھنے والا مقامی endpoint استعمال کریں (مثلاً، Responses کی سپورٹ والا Ollama). |
| MAF `OpenAIChatCompletionClient` اب بھی Chat Completions استعمال کر رہا ہے | 1.0.0+ میں پرانا MAF client استعمال ہو رہا ہے | MAF 1.0.0+ میں، `OpenAIChatClient` ڈیفالٹ طور پر Responses API استعمال کرتا ہے۔ بدلیں `OpenAIChatCompletionClient` کو `OpenAIChatClient`۔ 1.0.0 سے پہلے کے ورژن کے لیے، اپ گریڈ کریں `agent-framework-openai>=1.0.0`. |
| LangChain agent خالی نتیجہ دیتا ہے یا tool calls کے ساتھ ناکام ہوتا ہے | `ChatOpenAI` Responses API استعمال نہیں کر رہا | شامل کریں `use_responses_api=True` کو `ChatOpenAI(...)`۔ اس کے علاوہ، تبدیل کریں `.content` → `.text` response messages پر۔ |
| `KeyError: 'innererror'` content filter کی خرابی کے handler میں | Responses API میں خرابی کے body کا ڈھانچہ بدل گیا ہے | دوبارہ لکھیں `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`۔ `innererror` wrapper ختم ہو گیا ہے؛ content filter کی تفصیلات اب اوپری سطح کے `content_filters` array میں ہیں، جس میں `content_filter_results` (جمع) ہر entry کے اندر ہے۔ |
| Raw HTTP call برائے `/openai/deployments/.../chat/completions` 404 واپس کرتا ہے | Chat Completions کا پرانا REST endpoint | URL کو دوبارہ لکھ کر یہ کریں `/openai/v1/responses`۔ درخواست کے body میں تبدیلی کریں: `messages` → `input`، شامل کریں `max_output_tokens` + `store: false`، ہٹائیں `api-version` query param۔ response parsing میں تبدیلی کریں: `choices[0].message.content` → `output[0].content[0].text` (نوٹ: `output_text` SDK کی سہولت کے لیے موجود property ہے، raw REST JSON میں نہیں). |

---

## اہم باتیں

1. اگر آپ پہلے conversation state کے لیے Chat Completions استعمال کرتے تھے، تو Responses کے ساتھ اپنی state خود واضح طور پر منظم کریں۔
2. ترجیح دیں `max_output_tokens` پرانے کے بجائے `max_tokens`.
3. پر منتقل ہوتے وقت `gpt-5`یقینی بنائیں کہ `temperature` مخصوص نہ ہو یا اسے اس پر سیٹ کیا گیا ہو `1`.
4. Chat کو بدلیں `content[].type: "text"` Responses سے `content[].type: "input_text"` user کے/اور system inputs کے لیے۔
5. کے لیے `text.format`مناسب dict فراہم کریں (مثلاً، `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`)، سادہ string نہیں۔
6. یہ `seed` parameter، Responses میں سپورٹ نہیں ہوتا؛ اسے درخواستوں سے ہٹا دیں۔
7. **Reasoning**: صرف اسی صورت میں شامل کریں `reasoning` جب اصل code میں یہ پہلے سے استعمال ہو رہا ہو۔ `reasoning` ایسی API calls میں شامل نہ کریں جن میں یہ پہلے موجود نہیں تھا — بہت سے non-reasoning ماڈلز اس parameter کو سپورٹ نہیں کرتے۔
8. **`max_output_tokens` سائز مقرر کرنا**: reasoning models کے لیے (GPT-5-mini, GPT-5, o-series)استعمال کریں `max_output_tokens=4096` یا زیادہ — 50–1000 نہیں۔ نظر آنے والا output بنانے سے پہلے ماڈل اندرونی طور پر reasoning tokens استعمال کرتا ہے؛ بہت کم حد کے باعث response کٹ سکتے ہیں یا خالی آ سکتے ہیں۔
9. **O-series `max_completion_tokens`**: اگر اصل code میں استعمال ہوا تھا `max_completion_tokens` (o-series کے لیے Azure-specific)تو اس سے بدلیں `max_output_tokens`۔ Responses API اسے قبول نہیں کرتی `max_completion_tokens`.
10. **O-series `reasoning_effort`**: اگر اصل code استعمال کرتا ہے `reasoning_effort` (low/medium/high)تو اسے منتقل کریں `reasoning={"effort": "<value>"}` Responses API کی call میں۔
11. **O-series کی streaming میں تاخیر**: O-series ماڈلز output بنانے سے پہلے اندرونی reasoning کرتے ہیں۔ Streaming کے دوران پہلے `response.output_text.delta` event سے پہلے زیادہ تاخیر متوقع ہے۔ یہ معمول کی بات ہے — ماڈل reasoning کر رہا ہے، رکا ہوا نہیں۔
9. **`_azure_ad_token_provider` ختم ہو گیا ہے**: `AsyncOpenAI` / `OpenAI` میں موجود نہیں ہوتا `_azure_ad_token_provider` attribute۔ اس attribute تک رسائی رکھنے والے tests یا code ناکام ہوں گے `AttributeError`۔ Token provider کو `api_key` کے طور پر دیا جاتا ہے اور client object پر اس کا معائنہ نہیں کیا جا سکتا۔
10. **Snapshot / golden files**: اگر test suite میں snapshot testing استعمال ہوتی ہے، تو **تمام** Chat Completions کی streaming shapes پر مشتمل snapshot files (`choices[0]`, `content_filter_results`, `function_call`وغیرہ) کو Responses کی نئی shape کے مطابق اپ ڈیٹ کرنا ضروری ہے۔ یہ بات آسانی سے نظر انداز ہو جاتی ہے اور snapshot assertions ناکام ہو جاتی ہیں۔
11. **Mock monkeypatch کا راستہ**: monkeypatch کا ہدف بدل کر یہ ہو جاتا ہے `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (یا `Responses.create` sync کے لیے)۔ پرانا راستہ استعمال کرنے سے خاموشی سے کچھ نہیں ہوتا — mock مداخلت نہیں کرتا، اور tests اصل API کو استعمال کرتے ہیں یا ناکام ہو جاتے ہیں۔
12. **`input` نہیں `messages`**: Mock functions کو پڑھنا چاہیے `kwargs.get("input")` نہ کہ `kwargs.get("messages")`۔ Responses API استعمال کرتی ہے `input` conversation history کے لیے۔
13. **Env var کے نام**: Azure Identity SDK استعمال کرتا ہے `AZURE_CLIENT_ID` (نہیں `AZURE_OPENAI_CLIENT_ID`) کے لیے `ManagedIdentityCredential(client_id=...)`۔ tests، `.env` files، app settings اور Bicep/infra میں نام بدلیں۔
14. **`max_output_tokens` کم از کم حد 16 ہے**: Azure OpenAI، 16 سے کم قدروں کو اس خرابی کے ساتھ مسترد کرتا ہے `400 integer_below_min_value`۔ استعمال کریں `50` smoke tests کے لیے، `1000`+ پروڈکشن کے لیے۔ پرانے `max_tokens` میں ایسی کوئی کم از کم حد نہیں تھی۔
15. **`tenant_id` کے لیے `AzureDeveloperCliCredential`**: جب Azure OpenAI resource کسی دوسرے tenant میں ہو، تو آپ کو **ضرور** واضح طور پر پاس کرنا چاہیے `tenant_id` — `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`۔ اس کے بغیر، credential خاموشی سے غلط tenant استعمال کرتا ہے اور یہ واپس کرتا ہے `401`.
16. **Streaming میں rate limits مختلف انداز سے ظاہر ہوتی ہیں**: Chat Completions کے ساتھ، عموماً 429 کی وجہ سے stream شروع نہیں ہوتی تھی۔ Responses API streaming میں، 429 **stream کے دوران** آ سکتی ہے — async iterator ایک exception اٹھاتا ہے۔ ہمیشہ streaming loop کو اس میں لپیٹیں `try/except` اور error JSON کی ایک سطر بھیجیں تاکہ frontend اسے مناسب طریقے سے سنبھال سکے۔
17. **Web apps میں streaming کی error handling لازمی ہے**: یہ طریقہ `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` انتہائی اہم ہے۔ اس کے بغیر، SSE/JSONL stream کسی بھی server-side error پر خاموشی سے بند ہو جاتی ہے اور frontend انتظار میں اٹکا رہتا ہے۔
18. **Tool definitions کا flat format استعمال کرنا ضروری ہے**: Responses API کو یہ format درکار ہے `{"type": "function", "name": ..., "parameters": ...}` — Chat Completions کے نیسٹڈ format کے بجائے `{"type": "function", "function": {"name": ..., "parameters": ...}}`۔ یہ function-calling code کی مائیگریشن میں سب سے عام غلطی ہے۔
19. **`pydantic_function_tool()` مطابقت نہیں رکھتا**: یہ `openai.pydantic_function_tool()` helper اب بھی پرانا نیسٹڈ format تیار کرتا ہے۔ اسے `responses.create()`کے ساتھ استعمال نہ کریں۔ Tool schemas خود متعین کریں یا output کو flat format میں بدلیں۔
20. **ٹول کے نتائج میں استعمال کریں `function_call_output`، نہ کہ `role: tool`**: ٹول چلانے کے بعد، شامل کریں `{"type": "function_call_output", "call_id": ..., "output": ...}` — نہ کہ `{"role": "tool", "tool_call_id": ..., "content": ...}`۔ اسسٹنٹ کی ٹول درخواست کے لیے، استعمال کریں `messages.extend(response.output)` — دستی `{"role": "assistant", "tool_calls": [...]}` dict۔
21. **`strict: true` لازم ہے `required` + `additionalProperties: false`**: استعمال کرتے وقت `strict: true` ہر پراپرٹی کو `required` ایرے میں درج ہونا چاہیے، اور `additionalProperties` ہونا چاہیے `false`۔ ان میں سے کسی ایک کے غائب ہونے پر 400 کی خرابی آتی ہے۔
22. **فنکشن کال IDs کے مخصوص سابقے ہوتے ہیں**: جب few-shot `function_call` آئٹمز کو `input`فیلڈ کے `id` کا آغاز اس سے ہونا چاہیے `fc_` اور `call_id` فیلڈ کا آغاز اس سے ہونا چاہیے `call_` (مثلاً، `"id": "fc_example1", "call_id": "call_example1"`)۔ پرانے Chat Completions `call_` کے لیے سابقہ `id` مسترد کر دیا جاتا ہے۔
23. **GitHub Models، Responses API کو سپورٹ نہیں کرتا**: اگر ایپ میں GitHub Models کا کوئی کوڈ پاتھ ہو (`base_url` جو اشارہ کرتا ہو `models.github.ai` یا `models.inference.ai.azure.com`)تو اسے مکمل طور پر ہٹا دیں۔ منتقلی کا کوئی راستہ نہیں — Azure OpenAI، OpenAI، یا کسی موافق مقامی endpoint پر منتقل ہو جائیں۔
24. **مواد کے فلٹر کی خرابی کے باڈی کا ڈھانچہ تبدیل ہو گیا ہے**: Chat Completions کی خرابیوں میں `error.body["innererror"]["content_filter_result"]` (واحد صورت)استعمال ہوتی تھی۔ Responses API کی خرابیوں میں `error.body["content_filters"][0]["content_filter_results"]` (جمع صورت، ایک array کے اندر)۔ وہ `innererror` کلید اب موجود نہیں۔ جو کوڈ براہِ راست `innererror` رن ٹائم پر خرابی پیدا کرے گا `KeyError` — مائیگریشن کے دوران اسے نظر انداز کرنا آسان ہے، کیونکہ یہ صرف اسی وقت سامنے آتا ہے جب مواد کا فلٹر حقیقتاً متحرک ہو۔ مائیگریشن کے دوران ہمیشہ تلاش کریں `innererror` ۔
25. **خام HTTP کالز کے لیے URL اور body کو دوبارہ لکھنا ضروری ہے**: وہ ایپس جو براہِ راست Azure OpenAI REST کو کال کرتی ہیں (کے ذریعے `requests`, `httpx`, `aiohttp`) استعمال کرتے ہوئے `/openai/deployments/{name}/chat/completions?api-version=...` پر منتقل ہونا چاہیے `/openai/v1/responses`۔ درخواست کا body استعمال کرتا ہے `input` کے بجائے `messages`لازم ہے `max_output_tokens` اور `store`، اور `api-version` query param ہٹا دیا جاتا ہے۔ جواب کے body کا متن یہاں موجود ہوتا ہے `output[0].content[0].text` — **نہیں** `output_text`، جو SDK کی سہولت کے لیے دستیاب پراپرٹی ہے، مگر خام REST JSON میں موجود نہیں ہوتی۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->