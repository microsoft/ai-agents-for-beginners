# Отстраняване на неизправности, таблица на рисковете и подводни камъни

## Отстраняване на грешки 400

| Грешка | Корекция |
|-------|-----|
| `missing_required_parameter: tools[0].name` | Дефиницията на инструмента използва стария вложен формат на Chat Completions | Преобразувайте от `{"type": "function", "function": {"name": ...}}` в `{"type": "function", "name": ..., "parameters": ...}` — името, описанието и параметрите трябва да са на най-горното ниво |
| `unknown_parameter: input[N].tool_calls` | Резултатите от многоходови извиквания на инструменти използват стария формат на Chat Completions | Заменете `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` с `response.output` елементи + `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` липсва инструмент `required` масив | Когато `strict: true`всички свойства трябва да са посочени в `required` и `additionalProperties: false` трябва да е зададено |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` липсва инструмент `additionalProperties: false` | Добавете `"additionalProperties": false` към обекта с параметри |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | Few-shot function_call ID има грешен префикс | ID на извикванията на функции трябва да започват с `fc_` (напр. `fc_example1`)а не с `call_` |
| `missing_required_parameter: text.format.name` | Добавете `"name"` ключа към речника на формата (напр. `"name": "Output"`) |
| `invalid_type: text.format` | Уверете се, че `text.format` е речник с ключове `type`, `name`, `strict`, `schema` — не низ |
| `invalid input content type` | Използвайте `input_text`/`output_text` типове съдържание вместо Chat `text` |
| `invalid input content type` (изображение) | Съдържанието на изображението все още използва `"type": "image_url"` | Променете на `"type": "input_image"` |
| `Expected object, got string` в `image_url` | `image_url` все още е вложен обект `{"url": "..."}` | Преобразувайте в обикновен низ: `"image_url": "https://..."` или `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` за `max_output_tokens` | Минимумът е **16** за Azure OpenAI. За тестове използвайте 50+, а за продукция — 1000+. |
| `429 Too Many Requests` по време на поточно предаване | Ограничено е по честота. Обвийте поточното предаване в `try/except`, изпратете JSON с грешката към frontend-а и реализирайте повторен опит с нарастващо изчакване/повторен опит. |
| `KeyError: 'innererror'` при грешка на филтъра за съдържание | Структурата на тялото на грешката на филтъра за съдържание е променена в Responses API | Chat Completions използваше `error.body["innererror"]["content_filter_result"]`; Responses API използва `error.body["content_filters"][0]["content_filter_results"]` (в множествено число, във вътрешността на масив). Пренапишете всички `innererror` достъпи. |

---

## Таблица на рисковете при миграция

| Симптом | Вероятна грешка | Корекция |
|---------|---------------|-----|
| Празен `output_text` / съкратен отговор | `max_output_tokens` твърде ниско за модели за разсъждение | Задайте `max_output_tokens=1000` или повече — токените за разсъждение се броят към лимита |
| `400 invalid_type: text.format` | Подаден е `response_format` низ вместо `text.format` речник | Използвайте `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` в `/openai/v1/responses` | Грешен `base_url` — липсва суфиксът `/openai/v1/` суфикс | Уверете се, че е зададено `base_url=f"{endpoint}/openai/v1/"` (с наклонена черта накрая) |
| `401 Unauthorized` след преминаването към `OpenAI()` | `api_key` не е зададен или доставчикът на токени не е подаден правилно | За EntraID: `api_key=token_provider` (извикваемата функция). За API ключ: `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| Моделът връща `deployment not found` | `model` параметърът не съвпада с името на вашето внедряване в Azure | Използвайте `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — това е името на внедряването, а не името на модела |
| `json.loads(resp.output_text)` извежда `JSONDecodeError` | Схемата не се налага или моделът не поддържа строг JSON | Уверете се, че `"strict": True` е включено в схемата и проверете дали моделът поддържа структурирани изходни данни |
| Поточното предаване не генерира `delta` събития | Проверява се грешен тип събитие | Филтрирайте по `event.type == "response.output_text.delta"`, а не по типа на Chat `chat.completion.chunk` |
| `400` грешка при входно изображение след миграция | Типът съдържание на изображението не е актуализиран | Променете `"type": "image_url"` → `"type": "input_image"` и преобразувайте в обикновен низ `"image_url": {"url": "..."}` → `"image_url": "..."` (обикновен низ) |
| Извикванията на инструменти се повтарят безкрайно | Липсва резултатът от инструмента в последващата заявка `input` | След изпълнение на инструмент добавете елемент `{"type": "function_call_output", "call_id": ..., "output": ...}` към `input` в следващата заявка |
| `temperature` грешка с GPT-5 или модели от серията o | Изрична стойност `temperature` различна от 1 | Премахнете `temperature` или задайте стойност `1` за GPT-5 и модели от серията o (o1, o3-mini, o3, o4-mini) |
| `top_p` грешка с модели от серията o | `top_p` не се поддържа | Премахнете `top_p` при използване на модели от серията o |
| `max_completion_tokens` не е разпознато | Използва се параметър, специфичен за Azure | Заменете `max_completion_tokens` с `max_output_tokens`. Задайте 4096+ за модели от серията o (токените за разсъждение се броят към лимита). |
| Празен/съкратен изход от модели от серията o | `max_output_tokens` твърде ниско | Моделите от серията o използват вътрешно токени за разсъждение. Задайте `max_output_tokens=4096` или повече — не 500–1000. |
| `400 integer_below_min_value` за `max_output_tokens` | Стойност под 16 | Azure OpenAI налага минимум `max_output_tokens >= 16`. Използвайте 50+ за бързи тестове и 1000+ за продукция. |
| `429 Too Many Requests` по средата на поточното предаване | Ограничено е по честота от Azure OpenAI | Потокът прекъсва безшумно без обработка на грешки. Винаги обвивайте `async for event in await coroutine:` в `try/except` и изпращайте `{"error": str(e)}` към frontend-а. |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | Грешен tenant или не сте влезли | Подайте `tenant_id=os.getenv("AZURE_TENANT_ID")` изрично. Изпълнете `azd auth login --tenant <tenant-id>` локално. |
| `404 Not Found` при използване на GitHub Models (`models.github.ai`) | GitHub Models не поддържа Responses API | Премахнете изцяло пътя с код за GitHub Models. Използвайте Azure OpenAI, OpenAI или съвместима локална крайна точка (напр. Ollama с поддръжка на Responses). |
| MAF `OpenAIChatCompletionClient` все още използва Chat Completions | Използва се остарелият клиент на MAF във версия 1.0.0+ | В MAF 1.0.0+ `OpenAIChatClient` използва Responses API по подразбиране. Заменете `OpenAIChatCompletionClient` с `OpenAIChatClient`. За версии преди 1.0.0 надстройте до `agent-framework-openai>=1.0.0`. |
| Агентът на LangChain връща празен резултат или се проваля при извиквания на инструменти | `ChatOpenAI` не използва Responses API | Добавете `use_responses_api=True` към `ChatOpenAI(...)`. Променете също `.content` → `.text` в съобщенията с отговор. |
| `KeyError: 'innererror'` в обработчика на грешки на филтъра за съдържание | Структурата на тялото на грешката е променена в Responses API | Пренапишете `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`. Обвивката `innererror` вече я няма; подробностите за филтъра за съдържание вече са в най-горно ниво `content_filters` масив с `content_filter_results` (в множествено число) във всеки елемент. |
| Сурово HTTP извикване към `/openai/deployments/.../chat/completions` връща 404 | Стара REST крайна точка на Chat Completions | Пренапишете URL адреса на `/openai/v1/responses`. Променете тялото на заявката: `messages` → `input`, добавете `max_output_tokens` + `store: false`, премахнете `api-version` параметъра на заявката. Променете обработката на отговора: `choices[0].message.content` → `output[0].content[0].text` (забележка: `output_text` е удобство на SDK, а не присъства в суровия REST JSON). |

---

## Подводни камъни

1. Ако преди сте използвали Chat Completions за състоянието на разговора, управлявайте състоянието изрично със Responses.
2. Предпочитайте `max_output_tokens` пред остарелия `max_tokens`.
3. При мигриране към `gpt-5`уверете се, че `temperature` не е посочено или е зададено на `1`.
4. Заменете Chat `content[].type: "text"` с Responses `content[].type: "input_text"` за потребителски/и системни входни данни.
5. За `text.format`предоставете подходящ речник (напр. `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`)а не обикновен низ.
6. Параметърът `seed` не се поддържа в Responses; премахнете го от заявките.
7. **Разсъждение**: Включвайте само `reasoning` ако оригиналният код вече го е използвал. Не добавяйте `reasoning` към извиквания на API, в които го е нямало — много модели без разсъждение не поддържат този параметър.
8. **`max_output_tokens` задаване на лимит**: За модели за разсъждение (GPT-5-mini, GPT-5, модели от серията o)използвайте `max_output_tokens=4096` или повече — не 50–1000. Моделът използва вътрешно токени за разсъждение, преди да генерира видимия изход; твърде ниските лимити водят до съкратени или празни отговори.
9. **Модели от серията o `max_completion_tokens`**: Ако оригиналният код е използвал `max_completion_tokens` (специфичния за Azure параметър за модели от серията o)заменете го с `max_output_tokens`. Responses API не приема `max_completion_tokens`.
10. **Модели от серията o `reasoning_effort`**: Ако оригиналният код използва `reasoning_effort` (ниско/средно/високо)мигрирайте го към `reasoning={"effort": "<value>"}` в извикването на Responses API.
11. **Забавяне при поточно предаване с модели от серията o**: Моделите от серията o извършват вътрешно разсъждение, преди да генерират изход. При поточно предаване очаквайте по-дълго забавяне преди първото `response.output_text.delta` събитие. Това е нормално — моделът разсъждава, а не е блокирал.
9. **`_azure_ad_token_provider` вече го няма**: `AsyncOpenAI` / `OpenAI` нямат атрибут `_azure_ad_token_provider` Тестовете или кодът, които използват този атрибут, ще се провалят с `AttributeError`. Доставчикът на токени се подава като `api_key` и не може да бъде проверен в обекта на клиента.
10. **Моментни снимки / базови файлове**: Ако тестовият набор използва тестване с моментни снимки, **всички** файлове с моментни снимки, съдържащи структури за поточно предаване на Chat Completions (`choices[0]`, `content_filter_results`, `function_call`и др.) трябва да бъдат актуализирани до новата структура на Responses. Лесно е да пропуснете това, което води до неуспешни проверки на моментните снимки.
11. **Път за monkeypatch на mock**: Целта на monkeypatch се променя от `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (или `Responses.create` за синхронни извиквания). Използването на стария път няма видим ефект — mock няма да прихване извикването и тестовете ще достигнат реалния API или ще се провалят.
12. **`input` не `messages`**: Mock функциите трябва да четат `kwargs.get("input")` а не `kwargs.get("messages")`. Responses API използва `input` за историята на разговора.
13. **Именуване на променливите на средата**: Azure Identity SDK използва `AZURE_CLIENT_ID` (а не `AZURE_OPENAI_CLIENT_ID`) за `ManagedIdentityCredential(client_id=...)`. Преименувайте в тестовете, `.env` файловете, настройките на приложението и инфраструктурата на Bicep/.
14. **`max_output_tokens` минимумът е 16**: Azure OpenAI отхвърля стойности под 16 с грешка `400 integer_below_min_value`. Използвайте `50` за бързи тестове, `1000`+ за продукция. Старият `max_tokens` нямаше такъв минимум.
15. **`tenant_id` за `AzureDeveloperCliCredential`**: Когато ресурсът на Azure OpenAI е в друг tenant, **трябва** да подадете `tenant_id` изрично — `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`. В противен случай идентификационните данни безшумно използват грешния tenant и връщат `401`.
16. **Ограниченията на честотата се проявяват различно при поточно предаване**: При Chat Completions отговор 429 обикновено не позволяваше стартирането на потока. При поточно предаване с Responses API отговор 429 може да възникне **по средата на потока** — асинхронният итератор предизвиква изключение. Винаги обвивайте цикъла за поточно предаване в `try/except` и изпращайте ред с JSON за грешката, за да може frontend-ът да я обработи правилно.
17. **Обработката на грешки при поточно предаване е задължителна за уеб приложения**: Шаблонът `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` е критичен. Без него SSE/потокът JSONL прекъсва безшумно при всяка грешка от страна на сървъра, а frontend-ът блокира.
18. **Дефинициите на инструментите трябва да използват плосък формат**: Responses API очаква `{"type": "function", "name": ..., "parameters": ...}` — а не вложения формат на Chat Completions `{"type": "function", "function": {"name": ..., "parameters": ...}}`. Това е най-честата грешка при миграция на код за извикване на функции.
19. **`pydantic_function_tool()` е несъвместим**: Помощната функция `openai.pydantic_function_tool()` все още генерира стария вложен формат. Не я използвайте с `responses.create()`. Дефинирайте схемите на инструментите ръчно или преобразувайте изхода в плосък формат.
20. **Резултатите от инструментите използват `function_call_output`, а не `role: tool`**: След изпълнение на инструмент добавете `{"type": "function_call_output", "call_id": ..., "output": ...}` — не `{"role": "tool", "tool_call_id": ..., "content": ...}`. За заявката на асистента към инструмента използвайте `messages.extend(response.output)` — не ръчен `{"role": "assistant", "tool_calls": [...]}` речник.
21. **`strict: true` изисква `required` + `additionalProperties: false`**: При използване на `strict: true` за инструмент всяко свойство трябва да бъде посочено в масива `required` и `additionalProperties` трябва да бъде `false`. Пропускането на което и да е от двете води до грешка 400.
22. **ИД-тата на извикванията на функции имат специфични префикси**: Когато предоставяте few-shot `function_call` елементи в `input`полето `id` трябва да започва с `fc_` а полето `call_id` трябва да започва с `call_` (напр. `"id": "fc_example1", "call_id": "call_example1"`). Използването на стария префикс на Chat Completions за `call_` се отхвърля `id` .
23. **GitHub Models не поддържа Responses API**: Ако приложението има път за код на GitHub Models (`base_url` сочещ към `models.github.ai` или `models.inference.ai.azure.com`), премахнете го изцяло. Няма път за миграция — преминете към Azure OpenAI, OpenAI или съвместима локална крайна точка.
24. **Структурата на тялото на грешка за филтър на съдържанието се промени**: Грешките на Chat Completions използваха `error.body["innererror"]["content_filter_result"]` (единствено число). Грешките на Responses API използват `error.body["content_filters"][0]["content_filter_results"]` (множествено число, в масив). Ключът `innererror` вече не съществува. Кодът, който осъществява директен достъп до `innererror` ще доведе до грешка `KeyError` по време на изпълнение — това лесно може да се пропусне при миграция, тъй като се проявява само когато филтърът за съдържание действително се задейства. По време на миграцията винаги търсете с grep за `innererror` .
25. **Необработените HTTP извиквания изискват пренаписване на URL адреса и тялото**: Приложенията, които извикват директно Azure OpenAI REST (чрез `requests`, `httpx`, `aiohttp`) използвайки `/openai/deployments/{name}/chat/completions?api-version=...` трябва да преминат към `/openai/v1/responses`. В тялото на заявката се използва `input` вместо `messages`, изисква се `max_output_tokens` и `store`, а `api-version` параметърът на заявката се премахва. Текстът на тялото на отговора е в `output[0].content[0].text` — **а не** `output_text`, което е удобно свойство на SDK, което не присъства в необработения JSON на REST.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->