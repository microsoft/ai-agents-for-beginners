# Усунення несправностей, таблиця ризиків і підводні камені

## Усунення помилок 400

| Помилка | Виправлення |
|-------|-----|
| `missing_required_parameter: tools[0].name` | Визначення інструмента використовує старий вкладений формат Chat Completions | Перетворіть із `{"type": "function", "function": {"name": ...}}` на `{"type": "function", "name": ..., "parameters": ...}` — name, description і parameters мають бути на верхньому рівні |
| `unknown_parameter: input[N].tool_calls` | Результати інструментів у кількох ходах використовують старий формат Chat Completions | Замініть `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` на `response.output` items + `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` відсутній tool `required` масив | Коли `strict: true`, усі властивості мають бути перелічені в `required` і `additionalProperties: false` має бути встановлено |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` відсутній tool `additionalProperties: false` | Додайте `"additionalProperties": false` до об’єкта параметрів |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | Приклади для кількох ходів function_call ID має неправильний префікс | ID викликів функцій мають починатися з `fc_` (наприклад, `fc_example1`), а не з `call_` |
| `missing_required_parameter: text.format.name` | Додайте `"name"` ключ до словника format (наприклад, `"name": "Output"`) |
| `invalid_type: text.format` | Переконайтеся, що `text.format` — це словник із ключами `type`, `name`, `strict`, `schema` , а не рядок |
| `invalid input content type` | Використовуйте `input_text`/`output_text` типи вмісту замість Chat `text` |
| `invalid input content type` (зображення) | Вміст зображення досі використовує `"type": "image_url"` | Замініть на `"type": "input_image"` |
| `Expected object, got string` у `image_url` | `image_url` досі є вкладеним об’єктом `{"url": "..."}` | Перетворіть на звичайний рядок: `"image_url": "https://..."` або `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` для `max_output_tokens` | Мінімум становить **16** в Azure OpenAI. Для тестів використовуйте 50+, для виробництва — 1000+. |
| `429 Too Many Requests` під час потокової передачі | Обмежено частоту запитів. Обгорніть потокову передачу в `try/except`, передайте JSON-помилку інтерфейсу та реалізуйте затримку між повторними спробами/повторна спроба. |
| `KeyError: 'innererror'` у разі помилки фільтра вмісту | Структура тіла помилки фільтра вмісту змінилася в Responses API | Chat Completions використовував `error.body["innererror"]["content_filter_result"]`; Responses API використовує `error.body["content_filters"][0]["content_filter_results"]` (у множині, всередині масиву). Перепишіть усі звернення до `innererror` цього атрибута. |

---

## Таблиця ризиків міграції

| Симптом | Ймовірна помилка | Виправлення |
|---------|---------------|-----|
| Порожня `output_text` / обрізана відповідь | `max_output_tokens` занадто низьке значення для моделей із міркуваннями | Встановіть `max_output_tokens=1000` або вище — токени міркувань враховуються в ліміті |
| `400 invalid_type: text.format` | Передано `response_format` рядок замість `text.format` словника | Використовуйте `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` у `/openai/v1/responses` | Неправильний `base_url` — відсутній суфікс `/openai/v1/` суфікс | Переконайтеся, що `base_url=f"{endpoint}/openai/v1/"` (має завершальний слеш) |
| `401 Unauthorized` після переходу на `OpenAI()` | `api_key` не задано або постачальника токенів передано неправильно | Для EntraID: `api_key=token_provider` (виклику функції). Для ключа API: `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| Модель повертає `deployment not found` | `model` параметр не відповідає імені вашого розгортання Azure | Використовуйте `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — це ім’я розгортання, а не моделі |
| `json.loads(resp.output_text)` викликає помилку `JSONDecodeError` | Схему не застосовано або модель не підтримує строгий JSON | Переконайтеся, що `"strict": True` вказано в схемі, і перевірте, чи модель підтримує структурований вивід |
| Потокова передача не повертає подій `delta` подій | Перевіряється неправильний тип події | Фільтруйте за `event.type == "response.output_text.delta"`, а не за типом події Chat `chat.completion.chunk` |
| `400` помилка під час передавання зображення після міграції | Тип вмісту зображення не оновлено | Замініть `"type": "image_url"` → `"type": "input_image"` і перетворіть на звичайний рядок `"image_url": {"url": "..."}` → `"image_url": "..."` (звичайний рядок) |
| Виклики інструмента зациклюються | У наступному запиті немає результату інструмента `input` | Після виконання інструмента додайте елемент `{"type": "function_call_output", "call_id": ..., "output": ...}` до `input` у наступному запиті |
| `temperature` помилка з GPT-5 або моделями серії o | Явне значення `temperature` відмінне від 1 | Видаліть `temperature` або встановіть значення `1` для моделей GPT-5 і серії o (o1, o3-mini, o3, o4-mini) |
| `top_p` помилка з моделями серії o | `top_p` не підтримується | Видаліть `top_p` під час роботи з моделями серії o |
| `max_completion_tokens` не розпізнано | Використовується параметр, специфічний для Azure | Замініть `max_completion_tokens` на `max_output_tokens`. Для серії o задайте 4096+ (токени міркувань враховуються в ліміті). |
| Порожній/обрізаний вивід моделі серії o | `max_output_tokens` занадто низьке значення | Моделі серії o використовують токени міркувань внутрішньо. Встановіть `max_output_tokens=4096` або вище — не 500–1000. |
| `400 integer_below_min_value` для `max_output_tokens` | Значення менше 16 | Azure OpenAI вимагає значення не нижче `max_output_tokens >= 16`. Для швидких тестів використовуйте 50+, для виробництва — 1000+. |
| `429 Too Many Requests` під час потокової передачі | Обмеження частоти запитів з боку Azure OpenAI | Потік переривається непомітно, якщо не обробляти помилки. Завжди обгортайте `async for event in await coroutine:` у `try/except` і передавайте `{"error": str(e)}` інтерфейсу. |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | Неправильний tenant або не виконано вхід | Передавайте `tenant_id=os.getenv("AZURE_TENANT_ID")` явно. Запустіть `azd auth login --tenant <tenant-id>` локально. |
| `404 Not Found` під час використання GitHub Models (`models.github.ai`) | GitHub Models не підтримує Responses API | Повністю видаліть шлях коду для GitHub Models. Використовуйте Azure OpenAI, OpenAI або сумісну локальну кінцеву точку (наприклад, Ollama з підтримкою Responses). |
| MAF `OpenAIChatCompletionClient` досі використовує Chat Completions | Використовується застарілий клієнт MAF у версії 1.0.0+ | У MAF 1.0.0+ `OpenAIChatClient` за замовчуванням використовує Responses API. Замініть `OpenAIChatCompletionClient` на `OpenAIChatClient`. Для версій до 1.0.0 оновіть до `agent-framework-openai>=1.0.0`. |
| Агент LangChain повертає порожній результат або не працює з викликами інструментів | `ChatOpenAI` не використовує Responses API | Додайте `use_responses_api=True` до `ChatOpenAI(...)`. Також замініть `.content` → `.text` у повідомленнях-відповідях. |
| `KeyError: 'innererror'` в обробнику помилок фільтра вмісту | Структура тіла помилки змінилася в Responses API | Перепишіть `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`. `innererror` обгортку видалено; відомості про фільтр вмісту тепер містяться у верхньорівневому `content_filters` масиві з `content_filter_results` (у множині) всередині кожного елемента. |
| Необроблений HTTP-запит до `/openai/deployments/.../chat/completions` повертає 404 | Стара кінцева точка REST API Chat Completions | Перепишіть URL на `/openai/v1/responses`. Змініть тіло запиту: `messages` → `input`, додайте `max_output_tokens` + `store: false`, видаліть `api-version` параметр запиту. Змініть розбір відповіді: `choices[0].message.content` → `output[0].content[0].text` (зауважте: `output_text` — це зручна властивість SDK, її немає в необробленому JSON REST API). |

---

## Підводні камені

1. Якщо раніше ви використовували Chat Completions для збереження стану розмови, керуйте ним самостійно за допомогою Responses.
2. Надавайте перевагу `max_output_tokens` застарілому `max_tokens`.
3. Під час переходу на `gpt-5`переконайтеся, що `temperature` не вказано або встановлено значення `1`.
4. Замініть Chat `content[].type: "text"` на Responses `content[].type: "input_text"` для користувацьких/і системних повідомлень.
5. Для `text.format`передавайте коректний словник (наприклад, `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`), а не звичайний рядок.
6. Параметр `seed` не підтримується в Responses; вилучіть його із запитів.
7. **Міркування**: Додавайте `reasoning` лише якщо він уже використовувався в початковому коді. Не додавайте `reasoning` до викликів API, у яких його не було: багато моделей без міркувань не підтримують цей параметр.
8. **`max_output_tokens` обмеження**: Для моделей із міркуваннями (GPT-5-mini, GPT-5, серії o)використовуйте `max_output_tokens=4096` або вище — не 50–1000. Модель внутрішньо використовує токени міркувань перед створенням видимого виводу; надто низькі ліміти призводять до обрізаних або порожніх відповідей.
9. **Моделі серії o `max_completion_tokens`**: Якщо в початковому коді використовувався `max_completion_tokens` (параметр Azure, специфічний для серії o)замініть на `max_output_tokens`. Responses API не приймає `max_completion_tokens`.
10. **Моделі серії o `reasoning_effort`**: Якщо в початковому коді використовується `reasoning_effort` (низьке/середнє/високе), замініть його на `reasoning={"effort": "<value>"}` у виклику Responses API.
11. **Затримка потокової передачі в моделях серії o**: Моделі серії o виконують внутрішні міркування перед створенням виводу. Під час потокової передачі очікуйте довшої затримки перед першою `response.output_text.delta` подією. Це нормально — модель міркує, а не зависла.
9. **`_azure_ad_token_provider` видалено**: `AsyncOpenAI` / `OpenAI` не мають атрибута `_azure_ad_token_provider` . Тести або код, що звертаються до цього атрибута, завершаться помилкою `AttributeError`. Постачальника токенів передають як `api_key` і його не можна перевірити через об’єкт клієнта.
10. **Знімки стану / еталонні файли**: Якщо в наборі тестів використовується тестування зі знімками стану, **усі** файли знімків стану, що містять структури потокової передачі Chat Completions (`choices[0]`, `content_filter_results`, `function_call`, тощо,) потрібно оновити до нової структури Responses. Про це легко забути, і тоді перевірки знімків стану завершуватимуться помилкою.
11. **Шлях для підміни за допомогою mock і monkeypatch**: Ціль monkeypatch змінюється з `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (або `Responses.create` для синхронного виклику). Старий шлях непомітно нічого не робить — mock не перехоплює виклик, і тести звертаються до реального API або завершуються помилкою.
12. **`input` не `messages`**: Mock-функції мають зчитувати `kwargs.get("input")` , а не `kwargs.get("messages")`. Responses API використовує `input` для історії розмови.
13. **Назви змінних середовища**: Azure Identity SDK використовує `AZURE_CLIENT_ID` (а не `AZURE_OPENAI_CLIENT_ID`) для `ManagedIdentityCredential(client_id=...)`. Перейменуйте їх у тестах, `.env` файлах, параметрах програми та інфраструктурі Bicep/.
14. **`max_output_tokens` мінімальне значення — 16**: Azure OpenAI відхиляє значення нижче 16 з помилкою `400 integer_below_min_value`. Для швидких тестів використовуйте `50` , для виробництва — `1000`. У старого `max_tokens` такого мінімуму не було.
15. **`tenant_id` для `AzureDeveloperCliCredential`**: Якщо ресурс Azure OpenAI належить іншому tenant, ви **маєте** передати `tenant_id` явно — `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`. Інакше облікові дані непомітно використовують неправильний tenant, і повертається помилка `401`.
16. **Обмеження частоти запитів у потоковому режимі обробляються інакше**: У Chat Completions помилка 429 зазвичай не давала потоку запуститися. У потоковому режимі Responses API помилка 429 може виникнути **посеред потоку** — асинхронний ітератор генерує виняток. Завжди обгортайте цикл потокової передачі в `try/except` і передавайте рядок JSON з помилкою, щоб інтерфейс міг коректно її обробити.
17. **Обробка помилок потокової передачі обов’язкова для вебзастосунків**: Шаблон `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` є критично важливим. Без нього потік SSE/JSONL непомітно обривається через будь-яку помилку на сервері, а інтерфейс зависає.
18. **Визначення інструментів мають використовувати плаский формат**: Responses API очікує `{"type": "function", "name": ..., "parameters": ...}` — а не вкладений формат Chat Completions `{"type": "function", "function": {"name": ..., "parameters": ...}}`. Це найпоширеніша помилка міграції коду, що викликає функції.
19. **`pydantic_function_tool()` несумісний**: Помічник `openai.pydantic_function_tool()` досі генерує старий вкладений формат. Не використовуйте його з `responses.create()`. Визначайте схеми інструментів вручну або перетворюйте вивід на плаский формат.
20. **Результати інструментів використовують `function_call_output`, а не `role: tool`**: Після виконання інструмента додавайте `{"type": "function_call_output", "call_id": ..., "output": ...}` — а не `{"role": "tool", "tool_call_id": ..., "content": ...}`Для запиту інструмента від асистента використовуйте `messages.extend(response.output)` — а не ручний `{"role": "assistant", "tool_calls": [...]}` словник.
21. **`strict: true` вимагає `required` + `additionalProperties: false`**: Під час використання `strict: true` для інструмента кожну властивість потрібно вказати в `required` масиві, а `additionalProperties` має бути `false`. Якщо чогось із цього бракує, виникає помилка 400.
22. **Ідентифікатори викликів функцій мають певні префікси**: Якщо ви надаєте приклади few-shot `function_call` елементи в `input`, поле `id` має починатися з `fc_` , а поле `call_id` має починатися з `call_` (наприклад, `"id": "fc_example1", "call_id": "call_example1"`). Використання старого префікса Chat Completions `call_` для `id` відхиляється.
23. **GitHub Models не підтримує Responses API**: Якщо в застосунку є шлях виконання коду GitHub Models (`base_url` , що вказує на `models.github.ai` або `models.inference.ai.azure.com`), повністю видаліть його. Шляху міграції немає — перейдіть на Azure OpenAI, OpenAI або сумісну локальну кінцеву точку.
24. **Структура тіла помилки фільтра вмісту змінилася**: У помилках Chat Completions використовувалася `error.body["innererror"]["content_filter_result"]` (однина). У помилках Responses API використовується `error.body["content_filters"][0]["content_filter_results"]` (множина, всередині масиву). Ключ `innererror` більше не існує. Код, який безпосередньо звертається до `innererror` викличе `KeyError` під час виконання — під час міграції це легко не помітити, оскільки проблема проявляється лише тоді, коли спрацьовує фільтр вмісту. Під час міграції завжди шукайте `innererror` під час міграції.
25. **Для прямих HTTP-викликів потрібно змінити URL і тіло запиту**: Застосунки, які безпосередньо викликають REST API Azure OpenAI (через `requests`, `httpx`, `aiohttp`) , використовуючи `/openai/deployments/{name}/chat/completions?api-version=...` мають перейти на `/openai/v1/responses`. У тілі запиту використовується `input` замість `messages`, потрібно вказати `max_output_tokens` і `store`, а `api-version` параметр запиту видаляється. Текст тіла відповіді міститься в `output[0].content[0].text` — **, а не** `output_text`що є зручною властивістю SDK, якої немає в необробленому JSON REST API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->