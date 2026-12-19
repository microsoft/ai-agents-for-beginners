# استكشاف الأخطاء وإصلاحها، وجدول المخاطر والمشكلات الشائعة

## استكشاف أخطاء استجابات 400 وإصلاحها

| الخطأ | الإصلاح |
|-------|-----|
| `missing_required_parameter: tools[0].name` | تعريف الأداة يستخدم التنسيق المتداخل القديم الخاص بـ Chat Completions | حوِّل من `{"type": "function", "function": {"name": ...}}` إلى `{"type": "function", "name": ..., "parameters": ...}` — انقل الاسم والوصف والمعلمات إلى المستوى الأعلى |
| `unknown_parameter: input[N].tool_calls` | نتائج الأدوات متعددة الأدوار تستخدم التنسيق القديم الخاص بـ Chat Completions | استبدل `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` بـ `response.output` العناصر، بالإضافة إلى `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` الأداة مفقودة `required` مصفوفة | عندما `strict: true`، يجب إدراج جميع الخصائص في `required` و `additionalProperties: false` يجب ضبطه |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` الأداة مفقودة `additionalProperties: false` | أضف `"additionalProperties": false` إلى كائن المعلمات |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | مثال توضيحي function_call بادئة المعرّف غير صحيحة | يجب أن تبدأ معرّفات استدعاءات الدوال بـ `fc_` (على سبيل المثال، `fc_example1`)، وليس `call_` |
| `missing_required_parameter: text.format.name` | أضف `"name"` مفتاحًا إلى قاموس التنسيق (على سبيل المثال، `"name": "Output"`) |
| `invalid_type: text.format` | تأكد من أن `text.format` قاموس يحتوي على مفاتيح `type`, `name`, `strict`, `schema` — وليس سلسلة نصية |
| `invalid input content type` | استخدم `input_text`/`output_text` أنواع المحتوى بدلًا من أنواع Chat `text` |
| `invalid input content type` (الصورة) | محتوى الصور لا يزال يستخدم `"type": "image_url"` | غيّر إلى `"type": "input_image"` |
| `Expected object, got string` في `image_url` | `image_url` لا يزال كائنًا متداخلًا `{"url": "..."}` | حوّله إلى سلسلة نصية عادية: `"image_url": "https://..."` أو `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` لـ `max_output_tokens` | الحد الأدنى هو **16** في Azure OpenAI. استخدم 50+ للاختبارات، و1000+ للإنتاج. |
| `429 Too Many Requests` أثناء البث | مقيّد المعدل. أَحِط البث بـ `try/except`، وأرسل JSON للخطأ إلى الواجهة الأمامية، وطبّق التراجع التدريجي/إعادة المحاولة. |
| `KeyError: 'innererror'` عند حدوث خطأ في عامل تصفية المحتوى | تغيّر هيكل نص الخطأ الخاص بعامل تصفية المحتوى في Responses API | استخدم Chat Completions `error.body["innererror"]["content_filter_result"]`؛ بينما تستخدم Responses API `error.body["content_filters"][0]["content_filter_results"]` (صيغة الجمع، داخل مصفوفة). أعد كتابة كل عمليات `innererror` الوصول. |

---

## جدول مخاطر الترحيل

| العَرَض | الخطأ المحتمل | الإصلاح |
|---------|---------------|-----|
| فارغ `output_text` / استجابة مبتورة | `max_output_tokens` قيمة منخفضة جدًا لنماذج الاستدلال | اضبط `max_output_tokens=1000` على هذه القيمة أو أعلى — تُحتسب رموز الاستدلال ضمن الحد |
| `400 invalid_type: text.format` | تم تمرير `response_format` سلسلة نصية بدلًا من `text.format` قاموس | استخدم `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` في `/openai/v1/responses` | خطأ `base_url` — اللاحقة `/openai/v1/` مفقودة | تأكد من استخدام `base_url=f"{endpoint}/openai/v1/"` (مع شرطة مائلة في النهاية) |
| `401 Unauthorized` بعد التبديل إلى `OpenAI()` | `api_key` لم يتم ضبطه أو لم يُمرر موفّر الرمز المميز على نحو صحيح | بالنسبة إلى EntraID: `api_key=token_provider` (القابل للاستدعاء). بالنسبة إلى مفتاح API: `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| يعيد النموذج `deployment not found` | `model` لا تتطابق المعلمة مع اسم نشر Azure الخاص بك | استخدم `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — هذا اسم النشر، وليس اسم النموذج |
| `json.loads(resp.output_text)` يُصدر `JSONDecodeError` | لم يُفرض المخطط أو أن النموذج لا يدعم JSON الصارم | تأكد من وجود `"strict": True` في المخطط، وتحقق من أن النموذج يدعم المخرجات المنظَّمة |
| لا ينتج البث أي `delta` أحداث | التحقق من نوع الحدث الخطأ | رشّح حسب `event.type == "response.output_text.delta"`، وليس حسب `chat.completion.chunk` |
| `400` خطأ عند إدخال صورة بعد الترحيل | لم يتم تحديث نوع محتوى الصورة | غيّر `"type": "image_url"` → `"type": "input_image"` واجعل `"image_url": {"url": "..."}` → `"image_url": "..."` (سلسلة نصية عادية) |
| تتكرر استدعاءات الأدوات بلا نهاية | نتيجة الأداة مفقودة في الطلب اللاحق `input` | بعد تنفيذ أداة، ألحِق عنصر `{"type": "function_call_output", "call_id": ..., "output": ...}` بـ `input` في الطلب التالي |
| `temperature` خطأ مع GPT-5 أو نماذج o-series | قيمة `temperature` صريحة غير 1 | أزِل `temperature` أو اضبطه على `1` لنماذج GPT-5 وo-series (o1, o3-mini, o3, o4-mini) |
| `top_p` خطأ مع نماذج o-series | `top_p` غير مدعوم | أزِل `top_p` عند استهداف نماذج o-series |
| `max_completion_tokens` غير معروف | استخدام معلمة خاصة بـ Azure | استبدل `max_completion_tokens` بـ `max_output_tokens`. اضبطه على 4096+ لنماذج o-series (تُحتسب رموز الاستدلال ضمن الحد). |
| فارغ/مخرجات o-series مبتورة | `max_output_tokens` قيمة منخفضة جدًا | تستخدم نماذج O-series رموز الاستدلال داخليًا. اضبط `max_output_tokens=4096` على هذه القيمة أو أعلى — وليس 500–1000. |
| `400 integer_below_min_value` لـ `max_output_tokens` | قيمة أقل من 16 | يفرض Azure OpenAI حدًا أدنى قدره `max_output_tokens >= 16`. استخدم 50+ لاختبارات التحقق الأولية، و1000+ للإنتاج. |
| `429 Too Many Requests` في منتصف البث | تقييد المعدل من Azure OpenAI | ينقطع البث بصمت من دون معالجة للأخطاء. أَحِط دائمًا `async for event in await coroutine:` بـ `try/except` وأرسل `{"error": str(e)}` إلى الواجهة الأمامية. |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | المستأجر غير صحيح أو لم يتم تسجيل الدخول | مرّر `tenant_id=os.getenv("AZURE_TENANT_ID")` صراحةً. شغّل `azd auth login --tenant <tenant-id>` محليًا. |
| `404 Not Found` استخدام GitHub Models (`models.github.ai`) | GitHub Models لا يدعم Responses API | أزِل مسار GitHub Models بالكامل. استخدم Azure OpenAI أو OpenAI أو نقطة نهاية محلية متوافقة (مثل Ollama مع دعم Responses). |
| MAF `OpenAIChatCompletionClient` لا يزال يستخدم Chat Completions | استخدام عميل MAF القديم في الإصدار 1.0.0+ | في MAF 1.0.0+، `OpenAIChatClient` يستخدم Responses API افتراضيًا. استبدل `OpenAIChatCompletionClient` بـ `OpenAIChatClient`. للإصدارات الأقدم من 1.0.0، حدّث إلى `agent-framework-openai>=1.0.0`. |
| يعيد وكيل LangChain استجابة فارغة أو يفشل عند استدعاء الأدوات | `ChatOpenAI` لا يستخدم Responses API | أضف `use_responses_api=True` إلى `ChatOpenAI(...)`. غيّر أيضًا `.content` → `.text` في رسائل الاستجابة. |
| `KeyError: 'innererror'` في معالج أخطاء عامل تصفية المحتوى | تغيّر هيكل نص الخطأ في Responses API | أعِد كتابة `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`. لم يعد هناك `innererror` غلاف؛ أصبحت تفاصيل عامل تصفية المحتوى الآن في مصفوفة `content_filters` ذات مستوى أعلى تحتوي على `content_filter_results` (صيغة الجمع) داخل كل إدخال. |
| استدعاء HTTP مباشر إلى `/openai/deployments/.../chat/completions` يعيد 404 | نقطة نهاية REST القديمة لـ Chat Completions | أعِد كتابة عنوان URL إلى `/openai/v1/responses`. غيّر نص الطلب: `messages` → `input`، أضف `max_output_tokens` + `store: false`، أزِل `api-version` معلمة الاستعلام. غيّر تحليل الاستجابة: `choices[0].message.content` → `output[0].content[0].text` (ملاحظة: `output_text` خاصية ملائمة في SDK، وليست موجودة في JSON الخاص باستجابة REST الخام). |

---

## مشكلات شائعة

1. إذا كنت تستخدم Chat Completions سابقًا لإدارة حالة المحادثة، فأدِر الحالة بنفسك صراحةً باستخدام Responses.
2. فضّل `max_output_tokens` على الإصدار القديم `max_tokens`.
3. عند الترحيل إلى `gpt-5`، تأكد من أن `temperature` غير محدد أو مضبوط على `1`.
4. استبدل Chat `content[].type: "text"` بـ Responses `content[].type: "input_text"` لمدخلات المستخدم/والنظام.
5. بالنسبة إلى `text.format`، مرّر قاموسًا صالحًا (على سبيل المثال، `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`)، وليس سلسلة نصية عادية.
6. المعلمة `seed` غير مدعومة في Responses؛ أزِلها من الطلبات.
7. **الاستدلال**: لا تُضمّن `reasoning` إلا إذا كان الكود الأصلي يستخدمها بالفعل. لا تضف `reasoning` إلى استدعاءات API التي لم تكن تتضمنها — إذ لا تدعم نماذج كثيرة غير مخصّصة للاستدلال هذه المعلمة.
8. **`max_output_tokens` تحديد الحجم**: بالنسبة إلى نماذج الاستدلال (GPT-5-mini وGPT-5 ونماذج o-series)استخدم `max_output_tokens=4096` أو أعلى — وليس 50–1000. يستخدم النموذج رموز الاستدلال داخليًا قبل إنشاء المخرجات المرئية؛ وتؤدي الحدود المنخفضة جدًا إلى استجابات مبتورة أو فارغة.
9. **نماذج O-series `max_completion_tokens`**: إذا استخدم الكود الأصلي `max_completion_tokens` (المعلمة الخاصة بـ Azure لنماذج o-series)فاستبدلها بـ `max_output_tokens`. لا تقبل Responses API `max_completion_tokens`.
10. **نماذج O-series `reasoning_effort`**: إذا كان الكود الأصلي يستخدم `reasoning_effort` (منخفض/متوسط/مرتفع)فحوّلها إلى `reasoning={"effort": "<value>"}` في استدعاء Responses API.
11. **تأخير البث في نماذج O-series**: تُجري نماذج O-series استدلالًا داخليًا قبل إنشاء المخرجات. عند استخدام البث، توقّع تأخرًا أطول قبل ظهور أول `response.output_text.delta` حدث. هذا أمر طبيعي — فالنموذج يستدل، وليس متوقفًا.
9. **`_azure_ad_token_provider` لم تعد موجودة**: `AsyncOpenAI` / `OpenAI` ليس لها `_azure_ad_token_provider` خاصية. ستفشل الاختبارات أو الشيفرة التي تصل إلى هذه الخاصية مع `AttributeError`. يُمرر موفّر الرمز المميز باعتباره `api_key` ولا يمكن فحصه من خلال كائن العميل.
10. **اللقطات / الملفات المرجعية**: إذا كانت مجموعة الاختبارات تستخدم اختبار اللقطات، **فكل** ملفات اللقطات التي تتضمن أشكال بث Chat Completions (`choices[0]`, `content_filter_results`, `function_call`، إلخ،) يجب تحديثها لتطابق شكل Responses الجديد. يسهل إغفال ذلك، مما يؤدي إلى فشل تأكيدات اللقطات.
11. **مسار الترقيع الوهمي**: يتغير هدف الترقيع الوهمي من `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (أو `Responses.create` للاستدعاءات المتزامنة). استخدام المسار القديم لا يفعل شيئًا بصمت — فلن يعترض المحاكاة الطلب، وستصل الاختبارات إلى API الحقيقي أو تفشل.
12. **`input` لا `messages`**: يجب أن تقرأ الدوال المحاكية `kwargs.get("input")` وليس `kwargs.get("messages")`. تستخدم Responses API `input` لسجل المحادثة.
13. **تسمية متغيرات البيئة**: تستخدم Azure Identity SDK `AZURE_CLIENT_ID` (وليس `AZURE_OPENAI_CLIENT_ID`) لـ `ManagedIdentityCredential(client_id=...)`. أعد تسميته في الاختبارات و `.env` الملفات وإعدادات التطبيق وBicep/والبنية التحتية.
14. **`max_output_tokens` الحد الأدنى هو 16**: يرفض Azure OpenAI القيم الأقل من 16 مع الخطأ `400 integer_below_min_value`. استخدم `50` لاختبارات التحقق الأولية، و `1000`+ للإنتاج. لم يكن لدى `max_tokens` هذا الحد الأدنى.
15. **`tenant_id` لـ `AzureDeveloperCliCredential`**: عندما يكون مورد Azure OpenAI في مستأجر مختلف، **يجب** تمرير `tenant_id` صراحةً — `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`. من دون ذلك، تستخدم بيانات الاعتماد المستأجر الخطأ بصمت وتُرجع `401`.
16. **تظهر حدود المعدل بطريقة مختلفة أثناء البث**: مع Chat Completions، كان خطأ 429 يمنع عادةً بدء البث. أما مع البث في Responses API، فقد يحدث خطأ 429 **في منتصف البث** — ويُصدر المكرّر غير المتزامن استثناءً. أَحِط دائمًا حلقة البث بـ `try/except` وأرسل سطر JSON للخطأ كي تتمكن الواجهة الأمامية من معالجته بسلاسة.
17. **معالجة أخطاء البث إلزامية لتطبيقات الويب**: النمط `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` ضروري. ومن دونه، يتوقف بث SSE/أو JSONL بصمت عند أي خطأ على جانب الخادم، وتظل الواجهة الأمامية معلّقة.
18. **يجب أن تستخدم تعريفات الأدوات تنسيقًا مسطحًا**: تتوقع Responses API `{"type": "function", "name": ..., "parameters": ...}` — وليس التنسيق المتداخل الخاص بـ Chat Completions `{"type": "function", "function": {"name": ..., "parameters": ...}}`. هذا هو خطأ الترحيل الأكثر شيوعًا في الشيفرة التي تستدعي الدوال.
19. **`pydantic_function_tool()` غير متوافق**: المساعد `openai.pydantic_function_tool()` لا يزال ينشئ التنسيق المتداخل القديم. لا تستخدمه مع `responses.create()`. عرّف مخططات الأدوات يدويًا أو حوّل المخرجات إلى تنسيق مسطح.
20. **تستخدم نتائج الأدوات `function_call_output`، وليس `role: tool`**: بعد تنفيذ أداة، ألحِق `{"type": "function_call_output", "call_id": ..., "output": ...}` — وليس `{"role": "tool", "tool_call_id": ..., "content": ...}`بالنسبة إلى طلب الأداة من المساعد، استخدم `messages.extend(response.output)` — وليس `{"role": "assistant", "tool_calls": [...]}` dict.
21. **`strict: true` يتطلب `required` + `additionalProperties: false`**: عند استخدام `strict: true` على أداة، يجب إدراج كل خاصية في المصفوفة `required` المصفوفة، ويجب أن تكون `additionalProperties` كلاهما `false`. يؤدي عدم تضمين أيٍّ منهما إلى خطأ 400.
22. **تحتوي معرّفات استدعاء الدوال على بادئات محددة**: عند تقديم أمثلة few-shot `function_call` ضمن `input`، يجب أن يبدأ الحقل `id` بـ `fc_` ويجب أن يبدأ الحقل `call_id` بـ `call_` (مثلًا، `"id": "fc_example1", "call_id": "call_example1"`). يؤدي استخدام بادئة Chat Completions القديمة `call_` بادئة لـ `id` إلى رفض الطلب.
23. **لا يدعم GitHub Models واجهة Responses API**: إذا كان للتطبيق مسار برمجي لـ GitHub Models (`base_url` يشير إلى `models.github.ai` أو `models.inference.ai.azure.com`)، فاحذفه بالكامل. لا يوجد مسار للترحيل — انتقل إلى Azure OpenAI أو OpenAI أو نقطة نهاية محلية متوافقة.
24. **تغيّرت بنية نص استجابة خطأ مرشح المحتوى**: كانت أخطاء Chat Completions تستخدم `error.body["innererror"]["content_filter_result"]` (صيغة المفرد). أما أخطاء Responses API فتستخدم `error.body["content_filters"][0]["content_filter_results"]` (صيغة الجمع، داخل مصفوفة). لم يعد المفتاح `innererror` غير موجود. وستؤدي الشيفرة التي تصل مباشرةً إلى `innererror` إلى إطلاق `KeyError` وقت التشغيل — يسهل إغفال ذلك أثناء الترحيل، إذ لا يظهر إلا عند تفعيل مرشح المحتوى فعلًا. ابحث دائمًا باستخدام grep عن `innererror` أثناء الترحيل.
25. **تحتاج استدعاءات HTTP الخام إلى إعادة كتابة عنوان URL ونص الطلب**: يجب على التطبيقات التي تستدعي Azure OpenAI REST مباشرةً (عبر `requests`, `httpx`, `aiohttp`) باستخدام `/openai/deployments/{name}/chat/completions?api-version=...` التحول إلى `/openai/v1/responses`يستخدم نص الطلب `input` بدلًا من `messages`ويتطلب `max_output_tokens` و `store`ويُحذف وسيط الاستعلام `api-version` يوجد نص جسم الاستجابة في `output[0].content[0].text` — **وليس** `output_text`وهي خاصية ملائمة يوفرها SDK ولا توجد في JSON الخام لـ REST.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->