# Устранение неполадок, таблица рисков и подводные камни

## Устранение ошибок 400

| Ошибка | Исправление |
|-------|-----|
| `missing_required_parameter: tools[0].name` | В определении инструмента используется старый вложенный формат Chat Completions | Преобразуйте из `{"type": "function", "function": {"name": ...}}` в `{"type": "function", "name": ..., "parameters": ...}` — name, description и parameters должны находиться на верхнем уровне |
| `unknown_parameter: input[N].tool_calls` | Результаты вызова инструмента в нескольких ходах используют старый формат Chat Completions | Замените `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` на `response.output` элементы + `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` tool отсутствует `required` массив | Когда `strict: true`все свойства должны быть перечислены в `required` и `additionalProperties: false` должны быть заданы |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` tool отсутствует `additionalProperties: false` | Добавьте `"additionalProperties": false` в объект параметров |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | Примеры few-shot function_call ID имеет неверный префикс | Идентификаторы вызовов функций должны начинаться с `fc_` (например, `fc_example1`), а не `call_` |
| `missing_required_parameter: text.format.name` | Добавьте `"name"` ключ в словарь формата (например, `"name": "Output"`) |
| `invalid_type: text.format` | Убедитесь, что `text.format` — это словарь с `type`, `name`, `strict`, `schema` ключами, а не строка |
| `invalid input content type` | Используйте `input_text`/`output_text` типы содержимого вместо Chat `text` |
| `invalid input content type` (image) | Содержимое изображения по-прежнему использует `"type": "image_url"` | Измените на `"type": "input_image"` |
| `Expected object, got string` у `image_url` | `image_url` по-прежнему является вложенным объектом `{"url": "..."}` | Преобразуйте в обычную строку: `"image_url": "https://..."` или `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` для `max_output_tokens` | Минимум — **16** в Azure OpenAI. Для тестов используйте 50+, для production — 1000+. |
| `429 Too Many Requests` во время потоковой передачи | Ограничение частоты запросов. Оберните потоковую передачу в `try/except`, передавайте JSON с ошибкой во frontend и реализуйте экспоненциальную задержку/повторной попытки. |
| `KeyError: 'innererror'` при ошибке фильтра содержимого | Структура тела ошибки фильтра содержимого изменилась в Responses API | Chat Completions использовал `error.body["innererror"]["content_filter_result"]`; Responses API использует `error.body["content_filters"][0]["content_filter_results"]` (во множественном числе, внутри массива). Перепишите весь `innererror` доступ. |

---

## Таблица рисков миграции

| Симптом | Вероятная ошибка | Исправление |
|---------|---------------|-----|
| Пустой `output_text` / усеченный ответ | `max_output_tokens` слишком низкое значение для reasoning-моделей | Задайте `max_output_tokens=1000` или выше — токены рассуждений учитываются в лимите |
| `400 invalid_type: text.format` | Передан `response_format` строка вместо `text.format` словаря | Используйте `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` для `/openai/v1/responses` | Неверный `base_url` — отсутствует `/openai/v1/` суффикс | Убедитесь, что `base_url=f"{endpoint}/openai/v1/"` (с завершающей косой чертой) |
| `401 Unauthorized` после перехода на `OpenAI()` | `api_key` не задан или поставщик токенов передан неправильно | Для EntraID: `api_key=token_provider` (вызываемый объект). Для API key: `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| Модель возвращает `deployment not found` | `model` параметр не совпадает с именем развертывания Azure | Используйте `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — это имя развертывания, а не модели |
| `json.loads(resp.output_text)` выдает ошибку `JSONDecodeError` | Схема не применяется или модель не поддерживает строгий JSON | Убедитесь, что `"strict": True` присутствует в схеме, и проверьте, что модель поддерживает структурированный вывод |
| При потоковой передаче не выдаются `delta` события | Проверяется неверный тип события | Фильтруйте по `event.type == "response.output_text.delta"`, а не по Chat `chat.completion.chunk` |
| `400` ошибка при вводе изображения после миграции | Тип содержимого изображения не обновлен | Измените `"type": "image_url"` → `"type": "input_image"` и преобразуйте `"image_url": {"url": "..."}` → `"image_url": "..."` (в обычную строку) |
| Вызовы инструментов зацикливаются | В последующем запросе отсутствует результат инструмента `input` | После выполнения инструмента добавьте элемент `{"type": "function_call_output", "call_id": ..., "output": ...}` в `input` в следующем запросе |
| `temperature` ошибка с GPT-5 или моделями серии o | Явное `temperature` значение, отличное от 1 | Удалите `temperature` или задайте значение `1` для моделей GPT-5 и серии o (o1, o3-mini, o3, o4-mini) |
| `top_p` ошибка с моделями серии o | `top_p` не поддерживается | Удалите `top_p` при работе с моделями серии o |
| `max_completion_tokens` не распознано | Используется параметр, специфичный для Azure | Замените `max_completion_tokens` на `max_output_tokens`. Задайте 4096+ для моделей серии o (токены рассуждений учитываются в лимите). |
| Пустой/усеченный вывод моделей серии o | `max_output_tokens` слишком низкое значение | В моделях серии O внутренне используются токены рассуждений. Задайте `max_output_tokens=4096` или выше — не 500–1000. |
| `400 integer_below_min_value` для `max_output_tokens` | Значение меньше 16 | Azure OpenAI требует `max_output_tokens >= 16`. Используйте 50+ для дымовых тестов, 1000+ для production. |
| `429 Too Many Requests` в середине потока | Ограничение частоты запросов Azure OpenAI | Поток обрывается без предупреждения при отсутствии обработки ошибок. Всегда оборачивайте `async for event in await coroutine:` в `try/except` и передавайте `{"error": str(e)}` во frontend. |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | Неверный tenant или пользователь не вошел в систему | Передавайте `tenant_id=os.getenv("AZURE_TENANT_ID")` явно. Запускайте `azd auth login --tenant <tenant-id>` локально. |
| `404 Not Found` с использованием GitHub Models (`models.github.ai`) | GitHub Models не поддерживает Responses API | Полностью удалите путь кода GitHub Models. Используйте Azure OpenAI, OpenAI или совместимую локальную конечную точку (например, Ollama с поддержкой Responses). |
| MAF `OpenAIChatCompletionClient` по-прежнему использует Chat Completions | Используется устаревший клиент MAF в версии 1.0.0+ | В MAF 1.0.0+, `OpenAIChatClient` по умолчанию использует Responses API. Замените `OpenAIChatCompletionClient` на `OpenAIChatClient`. Для версий до 1.0.0 обновитесь до `agent-framework-openai>=1.0.0`. |
| LangChain agent возвращает пустой результат или завершается с ошибкой при вызове инструментов | `ChatOpenAI` не использует Responses API | Добавьте `use_responses_api=True` в `ChatOpenAI(...)`. Также измените `.content` → `.text` в сообщениях response. |
| `KeyError: 'innererror'` в обработчике ошибок фильтра содержимого | Структура тела ошибки изменилась в Responses API | Перепишите `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`. Обертка `innererror` удалена; сведения о фильтре содержимого теперь находятся в массиве верхнего уровня `content_filters` с `content_filter_results` (во множественном числе) в каждой записи. |
| Прямой HTTP-вызов `/openai/deployments/.../chat/completions` возвращает 404 | Старый REST endpoint Chat Completions | Перепишите URL на `/openai/v1/responses`. Измените тело запроса: `messages` → `input`, добавьте `max_output_tokens` + `store: false`, удалите `api-version` параметр запроса. Измените разбор ответа: `choices[0].message.content` → `output[0].content[0].text` (примечание: `output_text` — это вспомогательное свойство SDK, отсутствующее в необработанном JSON REST). |

---

## Подводные камни

1. Если раньше для состояния диалога использовался Chat Completions, явно управляйте собственным состоянием с помощью Responses.
2. Предпочитайте `max_output_tokens` устаревшему `max_tokens`.
3. При переходе на `gpt-5`убедитесь, что `temperature` не указан или имеет значение `1`.
4. Замените Chat `content[].type: "text"` на Responses `content[].type: "input_text"` для пользовательских/и системных входных данных.
5. Для `text.format`передавайте корректный словарь (например, `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`), а не обычную строку.
6. Параметр `seed` не поддерживается в Responses; удалите его из запросов.
7. **Рассуждения**: Включайте только `reasoning` если исходный код уже его использовал. Не добавляйте `reasoning` в вызовы API, где его не было: многие модели без рассуждений не поддерживают этот параметр.
8. **`max_output_tokens` настройка размера**: Для reasoning-моделей (GPT-5-mini, GPT-5, моделей серии o)используйте `max_output_tokens=4096` или выше — не 50–1000. Модель внутренне использует токены рассуждений до генерации видимого вывода; слишком низкие лимиты приводят к усеченным или пустым ответам.
9. **Модели серии O `max_completion_tokens`**: Если исходный код использовал `max_completion_tokens` (параметр Azure для моделей серии o)замените на `max_output_tokens`. Responses API не принимает `max_completion_tokens`.
10. **Модели серии O `reasoning_effort`**: Если исходный код использует `reasoning_effort` (low/medium/high)перенесите их в `reasoning={"effort": "<value>"}` при вызове Responses API.
11. **Задержка потоковой передачи моделей серии O**: Модели серии O выполняют внутренние рассуждения до генерации вывода. При потоковой передаче ожидайте более длительную задержку до первого `response.output_text.delta` события. Это нормально: модель рассуждает, а не зависла.
9. **`_azure_ad_token_provider` удален**: `AsyncOpenAI` / `OpenAI` не имеют `_azure_ad_token_provider` атрибута. Тесты или код, обращающиеся к этому атрибуту, завершатся ошибкой `AttributeError`. Поставщик токенов передается как `api_key` и не может быть проверен в объекте клиента.
10. **Снапшоты / эталонные файлы**: Если в наборе тестов используются снапшот-тесты, **все** файлы снапшотов, содержащие формы потоковой передачи Chat Completions (`choices[0]`, `content_filter_results`, `function_call`и т. д.) необходимо обновить до новой формы Responses. Это легко упустить, и тогда проверки снапшотов завершаются с ошибкой.
11. **Путь monkeypatch для mock**: Цель monkeypatch меняется с `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (или `Responses.create` для синхронного режима). Использование старого пути ничего не делает: mock не перехватит вызов, и тесты обратятся к реальному API или завершатся с ошибкой.
12. **`input` нет `messages`**: Функции mock должны считывать `kwargs.get("input")` не `kwargs.get("messages")`. Responses API использует `input` для истории диалога.
13. **Имена переменных среды**: Azure Identity SDK использует `AZURE_CLIENT_ID` (а не `AZURE_OPENAI_CLIENT_ID`) для `ManagedIdentityCredential(client_id=...)`. Переименуйте в тестах, `.env` файлах, настройках приложения и инфраструктуре Bicep/инфраструктуре.
14. **`max_output_tokens` минимум — 16**: . Azure OpenAI отклоняет значения ниже 16 с ошибкой `400 integer_below_min_value`. Используйте `50` для дымовых тестов, `1000`+ для production. Старый `max_tokens` не имел такого минимума.
15. **`tenant_id` для `AzureDeveloperCliCredential`**: Если ресурс Azure OpenAI находится в другом tenant, вы **обязательно** передайте `tenant_id` явно — `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`. Без этого учетные данные незаметно используют неверный tenant и возвращают `401`.
16. **Ограничения частоты запросов проявляются иначе при потоковой передаче**: В Chat Completions ошибка 429 обычно не позволяла начать поток. При потоковой передаче Responses API ошибка 429 может возникнуть **в середине потока** — асинхронный итератор вызывает исключение. Всегда оборачивайте цикл потоковой передачи в `try/except` и передавайте строку JSON с ошибкой, чтобы frontend мог корректно ее обработать.
17. **Для веб-приложений обязательна обработка ошибок потоковой передачи**: Шаблон `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` критически важен. Без него поток SSE/JSONL незаметно обрывается при любой серверной ошибке, и frontend зависает.
18. **Определения инструментов должны использовать плоский формат**: Responses API ожидает `{"type": "function", "name": ..., "parameters": ...}` , а не вложенный формат Chat Completions `{"type": "function", "function": {"name": ..., "parameters": ...}}`. Это самая частая ошибка миграции в коде вызова функций.
19. **`pydantic_function_tool()` несовместим**: Помощник `openai.pydantic_function_tool()` по-прежнему создает старый вложенный формат. Не используйте его с `responses.create()`. Определяйте схемы инструментов вручную или преобразуйте вывод в плоский формат.
20. **В результатах вызова инструмента используется `function_call_output`, а не `role: tool`**: После выполнения инструмента добавляйте `{"type": "function_call_output", "call_id": ..., "output": ...}` — не `{"role": "tool", "tool_call_id": ..., "content": ...}`Для запроса ассистента к инструменту используйте `messages.extend(response.output)` — не вручную `{"role": "assistant", "tool_calls": [...]}` словарь.
21. **`strict: true` требует `required` + `additionalProperties: false`**: При использовании `strict: true` для инструмента каждое свойство должно быть указано в `required` массиве, а `additionalProperties` должно быть `false`. Отсутствие любого из них приводит к ошибке 400.
22. **У идентификаторов вызовов функций есть определённые префиксы**: При передаче few-shot `function_call` элементов в `input`поле `id` должно начинаться с `fc_` и поле `call_id` должно начинаться с `call_` (например, `"id": "fc_example1", "call_id": "call_example1"`). Использование старого префикса Chat Completions `call_` для `id` отклоняется.
23. **GitHub Models не поддерживает Responses API**: Если в приложении есть ветка кода для GitHub Models (`base_url` указывающая на `models.github.ai` или `models.inference.ai.azure.com`), полностью удалите её. Пути миграции нет — перейдите на Azure OpenAI, OpenAI или совместимую локальную конечную точку.
24. **Изменилась структура тела ошибки фильтра содержимого**: В ошибках Chat Completions использовалось `error.body["innererror"]["content_filter_result"]` (единственное число)В ошибках Responses API используется `error.body["content_filters"][0]["content_filter_results"]` (множественное число, внутри массива). Ключ `innererror` больше не существует. Код, который напрямую обращается к `innererror` приведёт к ошибке `KeyError` во время выполнения — это легко упустить при миграции, поскольку проблема проявляется только при срабатывании фильтра содержимого. При миграции всегда ищите `innererror` во время миграции.
25. **Для прямых HTTP-вызовов нужно переписать URL и тело запроса**: Приложения, напрямую вызывающие Azure OpenAI REST API (через `requests`, `httpx`, `aiohttp`) с помощью `/openai/deployments/{name}/chat/completions?api-version=...` должны перейти на `/openai/v1/responses`. В теле запроса используется `input` вместо `messages`, требуется `max_output_tokens` и `store`, а параметр `api-version` запроса отбрасывается. Текст тела ответа находится в `output[0].content[0].text` — **— не** `output_text`, это вспомогательное свойство SDK, которого нет в необработанном JSON REST-ответа.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->