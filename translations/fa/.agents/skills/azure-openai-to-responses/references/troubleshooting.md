# عیب‌یابی، جدول ریسک و نکات مهم

## عیب‌یابی خطاهای ۴۰۰

| خطا | راه‌حل |
|-------|-----|
| `missing_required_parameter: tools[0].name` | تعریف ابزار از قالب تو‌در‌توی قدیمی Chat Completions استفاده می‌کند | تبدیل کنید از `{"type": "function", "function": {"name": ...}}` به `{"type": "function", "name": ..., "parameters": ...}` — نام، توضیحات و پارامترها در سطح بالایی قرار می‌گیرند |
| `unknown_parameter: input[N].tool_calls` | نتایج ابزار در چند نوبت از قالب قدیمی Chat Completions استفاده می‌کنند | جایگزین کنید `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` با `response.output` items به‌علاوه `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` ابزار موجود نیست `required` آرایه | وقتی `strict: true`، همهٔ ویژگی‌ها باید در `required` و `additionalProperties: false` تنظیم شوند |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` ابزار موجود نیست `additionalProperties: false` | اضافه کنید `"additionalProperties": false` به شیء parameters |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | شناسهٔ function_call پیشوند نادرست دارد | شناسه‌های فراخوانی تابع باید با این شروع شوند: `fc_` (برای مثال، `fc_example1`)، نه `call_` |
| `missing_required_parameter: text.format.name` | اضافه کنید `"name"` به دیکشنری format (برای مثال، `"name": "Output"`) |
| `invalid_type: text.format` | مطمئن شوید `text.format` دیکشنری‌ای است با کلیدهای `type`, `name`, `strict`, `schema` — نه یک رشته |
| `invalid input content type` | از `input_text`/`output_text` content type به‌جای Chat استفاده کنید `text` |
| `invalid input content type` (تصویر) | محتوای تصویر هنوز از `"type": "image_url"` | تغییر دهید به `"type": "input_image"` |
| `Expected object, got string` در `image_url` | `image_url` هنوز یک شیء تو‌در‌تو است `{"url": "..."}` | به یک رشتهٔ ساده تبدیل کنید: `"image_url": "https://..."` یا `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` برای `max_output_tokens` | حداقل مقدار، **16** در Azure OpenAI است. برای آزمون‌ها از ۵۰ یا بیشتر و برای محیط تولید از ۱۰۰۰ یا بیشتر استفاده کنید. |
| `429 Too Many Requests` هنگام پخش جریانی | محدودیت نرخ اعمال شده است. پخش جریانی را درون `try/except`قرار دهید، JSON خطا را به رابط کاربری ارسال کنید و عقب‌نشانی را پیاده‌سازی کنید/تلاش مجدد. |
| `KeyError: 'innererror'` در صورت بروز خطای فیلتر محتوا | ساختار بدنهٔ خطای فیلتر محتوا در Responses API تغییر کرده است | در Chat Completions از `error.body["innererror"]["content_filter_result"]`استفاده می‌شد؛ در Responses API از `error.body["content_filters"][0]["content_filter_results"]` (به‌صورت جمع، درون یک آرایه)استفاده می‌شود. همهٔ دسترسی‌های `innererror` را بازنویسی کنید. |

---

## جدول ریسک مهاجرت

| نشانه | اشتباه محتمل | راه‌حل |
|---------|---------------|-----|
| خالی `output_text` / پاسخ بریده‌شده | `max_output_tokens` برای مدل‌های استدلالی خیلی کم است | تنظیم کنید روی `max_output_tokens=1000` یا بیشتر — توکن‌های استدلال هم از این سقف کم می‌شوند |
| `400 invalid_type: text.format` | رشته `response_format` به‌جای `text.format` دیکشنری | استفاده کنید از `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` در `/openai/v1/responses` | نادرست `base_url` — پسوند `/openai/v1/` جا افتاده | مطمئن شوید `base_url=f"{endpoint}/openai/v1/"` (با اسلش پایانی) |
| `401 Unauthorized` پس از جابه‌جایی به `OpenAI()` | `api_key` تنظیم نشده یا ارائه‌دهندهٔ توکن به‌درستی ارسال نشده است | برای EntraID: `api_key=token_provider` (تابع قابل فراخوانی). برای کلید API: `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| مدل برمی‌گرداند `deployment not found` | `model` پارامتر با نام استقرار Azure شما مطابقت ندارد | استفاده کنید از `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — این نام استقرار است، نه نام مدل |
| `json.loads(resp.output_text)` ایجاد می‌کند `JSONDecodeError` | طرح‌واره اعمال نشده یا مدل از JSON سخت‌گیرانه پشتیبانی نمی‌کند | مطمئن شوید `"strict": True` در طرح‌واره وجود دارد و بررسی کنید که مدل از خروجی ساخت‌یافته پشتیبانی می‌کند |
| پخش جریانی هیچ `delta` رویدادی برنمی‌گرداند | نوع رویداد نادرست بررسی شده است | فیلتر کنید بر اساس `event.type == "response.output_text.delta"`، نه مورد Chat با نام `chat.completion.chunk` |
| `400` پس از مهاجرت، خطا هنگام ورودی تصویر | نوع محتوای تصویر به‌روزرسانی نشده است | تغییر دهید `"type": "image_url"` → `"type": "input_image"` و تبدیل کنید `"image_url": {"url": "..."}` → `"image_url": "..."` (به رشتهٔ ساده) |
| فراخوانی‌های ابزار بی‌نهایت تکرار می‌شوند | نتیجهٔ ابزار در پیام پیگیری وجود ندارد `input` | پس از اجرای یک ابزار، یک مورد `{"type": "function_call_output", "call_id": ..., "output": ...}` را به `input` در درخواست بعدی اضافه کنید |
| `temperature` خطا با GPT-5 یا مدل‌های سری o | مقدار صریح `temperature` غیر از ۱ | حذف کنید `temperature` یا تنظیم کنید روی `1` برای مدل‌های GPT-5 و سری o (o1، o3-mini، o3، o4-mini) |
| `top_p` خطا با مدل‌های سری o | `top_p` پشتیبانی نمی‌شود | حذف کنید `top_p` هنگام استفاده از مدل‌های سری o |
| `max_completion_tokens` شناخته نمی‌شود | استفاده از پارامتر ویژهٔ Azure | جایگزین کنید `max_completion_tokens` با `max_output_tokens`. برای مدل‌های سری o روی ۴۰۹۶ یا بیشتر تنظیم کنید (توکن‌های استدلال از این سقف کم می‌شوند). |
| خالی/خروجی بریده‌شده از مدل‌های سری o | `max_output_tokens` خیلی کم است | مدل‌های سری o درون‌سیستمی از توکن‌های استدلال استفاده می‌کنند. تنظیم کنید روی `max_output_tokens=4096` یا بیشتر — نه ۵۰۰ تا ۱۰۰۰. |
| `400 integer_below_min_value` برای `max_output_tokens` | مقدار کمتر از ۱۶ | Azure OpenAI اعمال می‌کند `max_output_tokens >= 16`. برای آزمون‌های اولیه از ۵۰ یا بیشتر و برای محیط تولید از ۱۰۰۰ یا بیشتر استفاده کنید. |
| `429 Too Many Requests` در میانهٔ جریان | محدودیت نرخ از طرف Azure OpenAI اعمال شده است | جریان بدون مدیریت خطا بی‌صدا قطع می‌شود. همیشه آن را درون `async for event in await coroutine:` قرار دهید `try/except` و ارسال کنید `{"error": str(e)}` به رابط کاربری. |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | مستأجر اشتباه است یا وارد سیستم نشده‌اید | ارسال کنید `tenant_id=os.getenv("AZURE_TENANT_ID")` به‌صراحت. اجرا کنید `azd auth login --tenant <tenant-id>` به‌صورت محلی. |
| `404 Not Found` استفاده از GitHub Models (`models.github.ai`) | GitHub Models از Responses API پشتیبانی نمی‌کند | مسیر کد GitHub Models را به‌طور کامل حذف کنید. از Azure OpenAI، OpenAI یا یک نقطهٔ پایانی محلی سازگار استفاده کنید (برای مثال، Ollama با پشتیبانی از Responses). |
| MAF `OpenAIChatCompletionClient` هنوز از Chat Completions استفاده می‌کند | استفاده از کلاینت قدیمی MAF در نسخهٔ 1.0.0 به بعد | در MAF نسخهٔ 1.0.0 به بعد، `OpenAIChatClient` به‌طور پیش‌فرض از Responses API استفاده می‌کند. جایگزین کنید `OpenAIChatCompletionClient` با `OpenAIChatClient`. برای نسخه‌های پیش از 1.0.0، ارتقا دهید به `agent-framework-openai>=1.0.0`. |
| عامل LangChain خروجی خالی برمی‌گرداند یا هنگام فراخوانی ابزارها با خطا مواجه می‌شود | `ChatOpenAI` از Responses API استفاده نمی‌کند | اضافه کنید `use_responses_api=True` به `ChatOpenAI(...)`. همچنین تغییر دهید `.content` → `.text` در پیام‌های پاسخ. |
| `KeyError: 'innererror'` در گردانندهٔ خطای فیلتر محتوا | ساختار بدنهٔ خطا در Responses API تغییر کرده است | بازنویسی کنید `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`. پوشش‌دهندهٔ `innererror` حذف شده است؛ جزئیات فیلتر محتوا اکنون در سطح بالای `content_filters` آرایه‌ای با `content_filter_results` (حالت جمع) درون هر ورودی قرار دارند. |
| فراخوانی خام HTTP به `/openai/deployments/.../chat/completions` خطای ۴۰۴ برمی‌گرداند | نقطهٔ پایانی قدیمی REST برای Chat Completions | نشانی URL را بازنویسی کنید به `/openai/v1/responses`. بدنهٔ درخواست را تغییر دهید: `messages` → `input`، اضافه کنید `max_output_tokens` + `store: false`، حذف کنید `api-version` پارامتر query. تجزیهٔ پاسخ را تغییر دهید: `choices[0].message.content` → `output[0].content[0].text` (توجه: `output_text` ویژگی کمکی SDK است و در JSON خام REST وجود ندارد). |

---

## نکات مهم

1. اگر پیش‌تر از Chat Completions برای وضعیت گفتگو استفاده می‌کردید، وضعیت را صریحاً با Responses خودتان مدیریت کنید.
2. ترجیح دهید از `max_output_tokens` به‌جای نسخهٔ قدیمی `max_tokens`.
3. هنگام مهاجرت به `gpt-5`مطمئن شوید که `temperature` مشخص نشده یا روی `1`.
4. Chat را جایگزین کنید `content[].type: "text"` با Responses `content[].type: "input_text"` برای ورودی‌های کاربر/و system.
5. برای `text.format`یک دیکشنری مناسب ارائه کنید (برای مثال، `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`)، نه یک رشتهٔ ساده.
6. پارامتر `seed` در Responses پشتیبانی نمی‌شود؛ آن را از درخواست‌ها حذف کنید.
7. **استدلال**: فقط وارد کنید `reasoning` اگر کد اصلی از قبل از آن استفاده می‌کرد. اضافه نکنید `reasoning` به فراخوانی‌های API که قبلاً این پارامتر را نداشتند — بسیاری از مدل‌های غیراستدلالی از این پارامتر پشتیبانی نمی‌کنند.
8. **`max_output_tokens` اندازه‌گذاری**: برای مدل‌های استدلالی (GPT-5-mini، GPT-5، مدل‌های سری o)استفاده کنید از `max_output_tokens=4096` یا بیشتر — نه ۵۰ تا ۱۰۰۰. مدل پیش از تولید خروجی قابل مشاهده، درون‌سیستمی از توکن‌های استدلال استفاده می‌کند؛ محدودیت‌های خیلی کم باعث پاسخ‌های بریده‌شده یا خالی می‌شوند.
9. **مدل‌های سری o `max_completion_tokens`**: اگر کد اصلی از `max_completion_tokens` (ویژهٔ Azure برای مدل‌های سری o)استفاده می‌کرد، جایگزین کنید با `max_output_tokens`. Responses API، `max_completion_tokens`.
10. **مدل‌های سری o `reasoning_effort`**: اگر کد اصلی از `reasoning_effort` (کم/متوسط/زیاد)استفاده می‌کند، آن را در فراخوانی Responses API به `reasoning={"effort": "<value>"}` تبدیل کنید.
11. **تأخیر پخش جریانی مدل‌های سری o**: مدل‌های سری o پیش از تولید خروجی، استدلال درونی انجام می‌دهند. هنگام پخش جریانی، انتظار تأخیر بیشتری را پیش از نخستین `response.output_text.delta` رویداد داشته باشید. این طبیعی است — مدل در حال استدلال است، نه اینکه گیر کرده باشد.
9. **`_azure_ad_token_provider` حذف شده است**: `AsyncOpenAI` / `OpenAI` ویژگی `_azure_ad_token_provider` ندارند. آزمون‌ها یا کدی که به این ویژگی دسترسی دارند با خطا مواجه می‌شوند `AttributeError`. ارائه‌دهندهٔ توکن به‌صورت `api_key` ارسال می‌شود و از روی شیء کلاینت قابل بررسی نیست.
10. **فایل‌های snapshot / مبنای طلایی**: اگر مجموعهٔ آزمون از آزمون snapshot استفاده می‌کند، **همهٔ** فایل‌های snapshot حاوی ساختارهای پخش جریانی Chat Completions (`choices[0]`, `content_filter_results`, `function_call`و موارد مشابه،) باید به ساختار جدید Responses به‌روزرسانی شوند. به‌سادگی ممکن است این مورد از قلم بیفتد و باعث شکست assertionهای snapshot شود.
11. **مسیر monkeypatch ساختگی**: هدف monkeypatch از `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (یا `Responses.create` برای حالت همگام)تغییر می‌کند. استفاده از مسیر قدیمی بی‌سروصدا بی‌اثر است — mock درخواست را رهگیری نمی‌کند و آزمون‌ها به API واقعی وصل می‌شوند یا شکست می‌خورند.
12. **`input` نه `messages`**: توابع mock باید از `kwargs.get("input")` بخوانند، نه از `kwargs.get("messages")`. Responses API برای تاریخچهٔ گفتگو از `input` استفاده می‌کند.
13. **نام‌گذاری متغیر محیطی**: SDK مربوط به Azure Identity از `AZURE_CLIENT_ID` (استفاده می‌کند، نه `AZURE_OPENAI_CLIENT_ID`) برای `ManagedIdentityCredential(client_id=...)`. نام را در آزمون‌ها، `.env` فایل‌ها، تنظیمات برنامه و Bicep/زیرساخت تغییر دهید.
14. **`max_output_tokens` حداقل مقدار، ۱۶ است**: Azure OpenAI مقادیر کمتر از ۱۶ را با خطای `400 integer_below_min_value`رد می‌کند. استفاده کنید از `50` برای آزمون‌های اولیه، `1000`یا بیشتر برای محیط تولید. مورد قدیمی `max_tokens` چنین حداقلی نداشت.
15. **`tenant_id` برای `AzureDeveloperCliCredential`**: وقتی منبع Azure OpenAI در مستأجر دیگری قرار دارد، **باید** ارسال کنید `tenant_id` به‌صراحت — `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`. در غیر این صورت، اعتبارنامه بی‌سروصدا از مستأجر نادرست استفاده می‌کند و خطای `401`.
16. **محدودیت نرخ در پخش جریانی به‌شکل متفاوتی بروز می‌کند**: در Chat Completions، معمولاً خطای 429 مانع شروع جریان می‌شد. در پخش جریانی Responses API، خطای 429 ممکن است **در میانهٔ جریان** رخ دهد — تکرارگر ناهمگام یک استثنا ایجاد می‌کند. همیشه حلقهٔ پخش جریانی را درون `try/except` قرار دهید و یک خط JSON خطا ارسال کنید تا رابط کاربری بتواند آن را به‌درستی مدیریت کند.
17. **مدیریت خطاهای پخش جریانی برای برنامه‌های وب ضروری است**: الگوی `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` بسیار مهم است. بدون آن، جریان SSE/JSONL هنگام هر خطای سمت سرور بی‌صدا قطع می‌شود و رابط کاربری معطل می‌ماند.
18. **تعریف ابزارها باید از قالب تخت استفاده کنند**: Responses API انتظار دارد از `{"type": "function", "name": ..., "parameters": ...}` استفاده شود — نه قالب تو‌در‌توی Chat Completions با نام `{"type": "function", "function": {"name": ..., "parameters": ...}}`. این رایج‌ترین خطای مهاجرت در کد فراخوانی تابع است.
19. **`pydantic_function_tool()` ناسازگار است**: کمک‌یار `openai.pydantic_function_tool()` هنوز قالب تو‌در‌توی قدیمی را تولید می‌کند. از آن با `responses.create()`استفاده نکنید. طرح‌واره‌های ابزار را دستی تعریف کنید یا خروجی را تخت کنید.
20. **نتایج ابزار از `function_call_output`، نه `role: tool`**: پس از اجرای یک ابزار، اضافه کنید `{"type": "function_call_output", "call_id": ..., "output": ...}` — نه `{"role": "tool", "tool_call_id": ..., "content": ...}`برای درخواست ابزارِ دستیار، از `messages.extend(response.output)` — نه یک `{"role": "assistant", "tool_calls": [...]}` دیکشنری دستی
21. **`strict: true` به `required` + `additionalProperties: false`**: هنگام استفاده از `strict: true` برای یک ابزار، هر ویژگی باید در آرایهٔ `required` فهرست شود و `additionalProperties` باید `false`باشد. نبودن هرکدام باعث خطای ۴۰۰ می‌شود.
22. **شناسه‌های فراخوانی تابع پیشوندهای مشخصی دارند**: هنگام ارائهٔ نمونه‌های few-shot از `function_call` در `input`، فیلد `id` باید با `fc_` و فیلد `call_id` باید با `call_` (برای مثال، `"id": "fc_example1", "call_id": "call_example1"`)استفاده از پیشوند قدیمی Chat Completions برای `call_` پذیرفته نمی‌شود. `id` پذیرفته نمی‌شود.
23. **GitHub Models از Responses API پشتیبانی نمی‌کند**: اگر برنامه مسیر کدی برای GitHub Models دارد (`base_url` که به `models.github.ai` یا `models.inference.ai.azure.com`)اشاره می‌کند، آن را کاملاً حذف کنید. مسیری برای مهاجرت وجود ندارد — به Azure OpenAI، OpenAI یا یک نقطهٔ پایانی محلی سازگار تغییر دهید.
24. **ساختار بدنهٔ خطای فیلتر محتوا تغییر کرده است**: خطاهای Chat Completions از `error.body["innererror"]["content_filter_result"]` (مفرد)استفاده می‌کردند. خطاهای Responses API از `error.body["content_filters"][0]["content_filter_results"]` (جمع، درون یک آرایه)استفاده می‌کنند. کلید `innererror` دیگر وجود ندارد. کدی که مستقیماً به `innererror` دسترسی داشته باشد، در زمان اجرا خطای `KeyError` ایجاد می‌کند — این مورد هنگام مهاجرت به‌راحتی از چشم می‌افتد، چون فقط وقتی آشکار می‌شود که فیلتر محتوا واقعاً فعال شود. هنگام مهاجرت حتماً برای `innererror` جست‌وجو کنید.
25. **فراخوانی‌های خام HTTP به بازنویسی URL و بدنه نیاز دارند**: برنامه‌هایی که مستقیماً REST مربوط به Azure OpenAI را فراخوانی می‌کنند (از طریق `requests`, `httpx`, `aiohttp`) با استفاده از `/openai/deployments/{name}/chat/completions?api-version=...` باید به `/openai/v1/responses`تغییر دهند. بدنهٔ درخواست از `input` به‌جای `messages`استفاده می‌کند، به `max_output_tokens` و `store`نیاز دارد، و پارامتر پرس‌وجوی `api-version` حذف شده است. متن بدنهٔ پاسخ در `output[0].content[0].text` — **قرار دارد،** `output_text`نه در آن؛ این ویژگیِ راحتیِ SDK است و در JSON خام REST وجود ندارد.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->