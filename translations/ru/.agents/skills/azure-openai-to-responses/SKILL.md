---
name: azure-openai-to-responses
license: MIT
---
# Перенос приложений Python с Azure OpenAI Chat Completions на Responses API

> **АВТОРИТЕТНЫЕ ИНСТРУКЦИИ — СТРОГО СОБЛЮДАЙТЕ**
>
> Эта инструкция помогает переносить кодовые базы Python, использующие Azure OpenAI Chat Completions,
> на унифицированный Responses API. Точно следуйте этим указаниям.
> Не придумывайте соответствия параметров или формы API.

---

## Когда применять

Используйте эту инструкцию, когда пользователь хочет:
- Перенести приложение Python с Azure OpenAI Chat Completions на Responses API
- Обновить использование OpenAI SDK в Python до актуальной формы API для Azure OpenAI
- Подготовить код Python для GPT-5 или более новых моделей, которым в Azure требуется Responses
- Перейти с `AzureOpenAI`/`AsyncAzureOpenAI` на стандартный `OpenAI`/`AsyncOpenAI` клиент с конечной точкой v1
- Исправить предупреждения об устаревании, связанные с `AzureOpenAI` конструкторами или `api_version`

---

## ⚠️ Совместимость моделей — ПРОВЕРЬТЕ СНАЧАЛА

> **Перед переносом проверьте, поддерживает ли ваше развертывание Azure OpenAI Responses API.**

### 1. Проверьте развертывание (самый быстрый способ)

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

try:
    resp = client.responses.create(
        model=os.environ["AZURE_OPENAI_DEPLOYMENT"],
        input="ping",
        max_output_tokens=50,
        store=False,
    )
    print(f"✅ Deployment supports Responses API: {resp.output_text}")
except Exception as e:
    print(f"❌ Deployment does NOT support Responses API: {e}")
```

> **Примечание**: `max_output_tokens` имеет **минимум 16** в Azure OpenAI. Значения ниже 16 приводят к ошибке 400. Для проверок используйте 50 или больше.

Если возвращается ошибка 404, модель развертывания пока не поддерживает Responses — проверьте приведенную ниже справочную информацию или разверните поддерживаемую модель.

### 2. Проверьте доступные в вашем регионе модели (рекомендуется)

Запустите встроенный инструмент проверки совместимости моделей, чтобы узнать, какие модели с поддержкой Responses API доступны именно в вашем регионе:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

Инструмент выполняет актуальный запрос к Azure ARM и показывает матрицу совместимости — какие модели поддерживают Responses, структурированный вывод, инструменты и т. д. Используйте `--filter gpt-5.1,gpt-5.2` для уточнения результатов или `--json` для написания сценариев.

### 3. Полная справка по поддержке моделей

- **Актуальный запрос**: `python migrate.py models` (см. выше — зависит от региона и всегда актуален)
- **Просмотр доступности**: [Сводная таблица моделей и доступность по регионам](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **Краткое руководство и рекомендации**: **https://aka.ms/openai/start**

### ⚠️ Ограничения старых моделей

> **ПРЕДУПРЕЖДЕНИЕ**: Старые модели (то есть выпущенные до `gpt-4.1`) могут поддерживать не все функции Responses API.
>
> Известные ограничения старых моделей:
> - **`reasoning` параметр**: Не поддерживается во многих моделях без рассуждений. Переносите `reasoning` только в том случае, если параметр уже был в исходном коде.
> - **`seed` параметр**: Совсем не поддерживается в Responses API — удалите его из всех запросов.
> - **Структурированный вывод с помощью `text.format`**: Старые модели могут ненадежно соблюдать `strict: true` схемы JSON.
> - **Оркестрация инструментов**: GPT-5+ оркестрирует вызовы инструментов в рамках внутренних рассуждений. Старые модели с Responses тоже работают, но у них нет такой глубокой интеграции.
> - **Ограничения на temperature**: При переносе на `gpt-5`параметр temperature нужно опустить или задать значение `1`. Для старых моделей такого ограничения нет.

### Модели рассуждений серии O (o1, o3-mini, o3, o4-mini)

У моделей серии O есть уникальные ограничения на параметры. При переносе приложений, ориентированных на модели серии O:

- **`temperature`**: должен иметь значение `1` (или быть опущен). Модели серии O не принимают другие значения.
- **`max_completion_tokens` → `max_output_tokens`**: Приложения, использующие специфичный для Azure параметр `max_completion_tokens` должны перейти на `max_output_tokens`. Задавайте большие значения (4096+) , поскольку токены рассуждений учитываются в лимите.
- **`reasoning_effort`**: Если приложение использует `reasoning_effort` (low/medium/high), оставьте параметр: Responses API поддерживает его для моделей серии O.
- **Поведение потоковой передачи**: Модели серии O могут буферизовать вывод, пока не завершатся рассуждения, и только потом отправлять события с дельтами текста. Потоковая передача по-прежнему работает, но первое событие `response.output_text.delta` может прийти с большей задержкой, чем у моделей GPT.
- **`top_p`**: Не поддерживается в моделях серии O — удалите, если параметр присутствует.
- **Использование инструментов**: Модели серии O поддерживают инструменты через Responses API так же, как модели GPT, но качество оркестрации вызовов инструментов зависит от модели.

**Действие — заранее сообщите о модели**: На этапе сканирования проверьте, на какую модель нацелено приложение (имена развертываний, переменные окружения, конфигурация). Если модель выпущена до `gpt-4.1` (то есть это не gpt-4.1 или новее), заранее сообщите пользователю:
- Перенос будет работать с базовым текстом, чатом, потоковой передачей и инструментами в используемой сейчас модели.
- Более новые модели (`gpt-5.1`, `gpt-5.2`) обеспечивают более качественную оркестрацию инструментов, соблюдение требований к структурированному выводу, рассуждения и доступность в большем числе регионов.
- Пользователю стоит рассмотреть обновление развертывания, когда это будет удобно, — оно не является обязательным условием переноса.

Не блокируйте перенос и не отказывайтесь от него из-за версии модели. Это только информационная рекомендация.

### GitHub Models НЕ поддерживает Responses API

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) не поддерживает Responses API.**

Если в кодовой базе есть путь для GitHub Models (ищите `base_url` указывающий на `models.github.ai` или `models.inference.ai.azure.com`), **полностью удалите его** при переносе. Для Responses API требуется Azure OpenAI, OpenAI или совместимая локальная конечная точка (например Ollama с поддержкой Responses).

Действие на этапе сканирования:
- Отметьте все пути для GitHub Models, которые нужно удалить.

---

## Перенос фреймворков

Во многих приложениях поверх OpenAI используются высокоуровневые фреймворки. При их переносе меняется собственный API фреймворка, а не только базовые вызовы OpenAI.

### Microsoft Agent Framework (MAF)

**Сначала проверьте версию MAF** — порядок переноса зависит от того, используете ли вы MAF 1.0.0+ или бета-версию до 1.0.0/или rc.

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **уже использует Responses API** — перенос не требуется. Если в кодовой базе используется устаревший `OpenAIChatCompletionClient` (который использует `chat.completions.create`), замените его на `OpenAIChatClient`.

| До | После |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

Чтобы проверить версию: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF до 1.0.0 (бета-версии/выпуски rc)

В MAF до 1.0.0 `OpenAIChatClient` использовал Chat Completions. Обновитесь до `agent-framework-openai>=1.0.0` где `OpenAIChatClient` по умолчанию использует Responses API.

Другие изменения не требуются — API `Agent` и инструменты остаются прежними.

### LangChain (`langchain-openai`)

Добавьте `use_responses_api=True` в `ChatOpenAI()`. Также обновите способ доступа к ответу с `.content` на `.text`.

| До | После |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

Полные примеры кода до и/после см. в файле [cheat-sheet.md](./references/cheat-sheet.md).

---

## Рекомендации по переносу фронтенда

> **Responses API относится к серверной части.** Перенесите серверную часть Python; HTTP-контракт фронтенда должен остаться без изменений, кроме случаев, когда серверная часть лишь перенаправляет запросы. В таком случае рассмотрите возможность использовать форму запроса Responses, чтобы исключить промежуточный уровень преобразования. Если фронтенд напрямую обращается к OpenAI с ключом на стороне клиента, сначала перенесите эти вызовы на серверную часть.

### `@microsoft/ai-chat-protocol` об устаревании

Пакет `@microsoft/ai-chat-protocol` npm устарел и должен быть заменен на [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream). Если он обнаружен во фронтенде:

1. Замените тег script CDN:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. Удалите `AIChatProtocolClient` создание экземпляра (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. Замените `client.getStreamedCompletion(messages)` на прямой `fetch()` вызов конечной точки потоковой передачи серверной части.
4. Замените `for await (const response of result)` на `for await (const chunk of readNDJSONStream(response.body))`.
5. Измените доступ к свойствам с `response.delta.content` / `response.error` на `chunk.delta.content` / `chunk.error`.

---

## Цели

- Найти все места вызова Python, использующие Chat Completions или устаревший Completions с Azure OpenAI.
- Предложить план переноса и его последовательность для кодовой базы Python.
- Внести безопасные минимальные изменения для перехода на Responses API.
- Обновить вызывающий код для обработки схемы вывода Responses; не добавлять обертки для обратной совместимости.
- Запустить тесты/и линтеры; исправить простые ошибки, возникшие в результате переноса.
- Подготовить небольшие, удобные для проверки наборы изменений и предоставить итоговую сводку с различиями (не создавать коммиты).

---

## Ограничения

- Изменяйте только файлы внутри рабочей области git. Никогда не записывайте файлы за ее пределами.
- Не сохраняйте механизмы совместимости со старым кодом; перенесите код на новую форму API.
- Не оставляйте комментарии-заглушки о/переходе или резервные файлы.
- Сохраняйте семантику потоковой передачи, если она использовалась ранее; в противном случае используйте режим без потоковой передачи.
- Если включен режим подтверждения, запрашивайте разрешение перед выполнением команд или сетевых запросов.
- Не запускайте `git add`/`git commit`/`git push`; вносите только изменения в рабочее дерево.

---

## Шаг 0: перенос клиента Azure OpenAI (Предварительное условие)

Если в кодовой базе используются конструкторы `AzureOpenAI` или `AsyncAzureOpenAI` , сначала перейдите на стандартные конструкторы `OpenAI` / `AsyncOpenAI` . Конструкторы, специфичные для Azure, устарели в `openai>=1.108.1`.

### Почему используется путь API v1?

Новая конечная точка `/openai/v1` использует стандартный `OpenAI()` клиент вместо `AzureOpenAI()`, не требует параметра `api_version` и работает одинаково в OpenAI и Azure OpenAI. Один и тот же код клиента останется актуальным и в будущем — управлять версиями не потребуется.

### Основные изменения

| До | После |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | Полностью удалить |

### Контрольный список очистки

- Удалите аргумент `api_version` при создании клиента.
- Удалите переменные окружения `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` из `.env`настроек приложения и файлов инфраструктуры Bicep./Переименуйте
- в `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` в `.env`, настройках приложения, инфраструктуре Bicep и тестовых фикстурах/в соответствии со стандартной конвенцией Azure Identity SDK (Убедитесь, что).
- в `openai>=1.108.1` или `requirements.txt` Перенос переменных окружения `pyproject.toml`.

### Переменная окружения

| Старое имя | Действие | Примечания |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **Удалить** | Нет `api_version` не требуется с конечной точкой v1 |
| `AZURE_OPENAI_API_VERSION` | **Удалить** | То же, что выше |
| `AZURE_OPENAI_CLIENT_ID` | **Переименовать** → `AZURE_CLIENT_ID` | Стандартная конвенция Azure Identity SDK для `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **Оставить** | По-прежнему требуется для `base_url` создания |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **Оставить** | Используется как `model` параметр в `responses.create` |
| `AZURE_OPENAI_API_KEY` | **Оставить** | Используется как `api_key` для аутентификации по ключу |

Примеры кода настройки клиента (синхронный, асинхронный, EntraID, ключ API, несколько клиентов)см. в файле [cheat-sheet.md](./references/cheat-sheet.md).

---

## Шаг 1: поиск мест вызова устаревшего API

Запустите сценарий [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) , чтобы найти все места вызова, требующие переноса:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

Или выполните поиск вручную — каждое совпадение является целью переноса:

```bash
# Legacy API calls (must rewrite)
rg "chat\.completions\.create"
rg "ChatCompletion\.create"
rg "Completion\.create"

# Deprecated Azure client constructors (must replace)
rg "AzureOpenAI\("
rg "AsyncAzureOpenAI\("

# Response shape access patterns (must update)
rg "choices\[0\]\.message\.content"
rg "choices\[0\]\.delta\.content"
rg "choices\[0\]\.message\.function_call"
rg "choices\[0\]\.message\.tool_calls"

# Tool definitions in old nested format (must flatten)
rg '"function":\s*{\s*"name"'
rg "pydantic_function_tool"

# Tool results in old format (must convert to function_call_output)
rg '"role":\s*"tool"'
rg '"tool_call_id"'

# Deprecated parameters (must remove or rename)
rg "response_format"
rg "max_tokens\b"        # rename to max_output_tokens
rg "['\"]seed['\"]"      # remove entirely

# Deprecated env vars (clean up)
rg "AZURE_OPENAI_API_VERSION|AZURE_OPENAI_VERSION"
rg "AZURE_OPENAI_CLIENT_ID"  # should be AZURE_CLIENT_ID

# GitHub Models endpoints (must remove — Responses API not supported)
rg "models\.github\.ai|models\.inference\.ai\.azure"

# Framework-level legacy patterns (must update)
rg "OpenAIChatCompletionClient"  # MAF 1.0.0+: replace with OpenAIChatClient
rg "ChatOpenAI\(" | grep -v "use_responses_api"  # LangChain: needs use_responses_api=True

# Test infrastructure (must update)
rg "ChatCompletionChunk|AsyncCompletions\.create" tests/
rg "_azure_ad_token_provider" tests/
rg "prompt_filter_results|content_filter_results" tests/
rg "choices\[0\]" tests/

# Content filter error body access (must update — structure changed)
rg 'innererror.*content_filter_result|error\.body\["innererror"\]'
rg "content_filter_result\[" # old singular form — now content_filter_results (plural) inside content_filters array

# Raw HTTP calls to Chat Completions endpoint (must update URL)
rg "/openai/deployments/.*/chat/completions"
rg "api-version="
```

### Эвристики (обнаружение и переписывание)

- **Клиент Chat Completions**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Конструкторы клиента Azure**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **Инструменты**: преобразуйте определения инструментов function-calling из вложенного формата (`{"type": "function", "function": {"name": ...}}`) в плоский формат Responses (`{"type": "function", "name": ...}`); используйте `tool_choice`; возвращайте результаты инструментов в виде элементов `{"type": "function_call_output", "call_id": ..., "output": ...}` items (а не `{"role": "tool", ...}`).
- **Обратные преобразования инструментов**: когда модель возвращает вызовы функций, добавляйте `response.output` элементы в диалог (а не вручную созданный `{"role": "assistant", "tool_calls": [...]}` словарь), затем добавляйте `function_call_output` элементы для каждого результата.
- **Примеры инструментов в few-shot**: если в диалоге есть жестко заданные примеры вызовов инструментов, преобразуйте их в `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` элементы. Идентификаторы должны начинаться с `fc_`.
- **`pydantic_function_tool()`**: этот вспомогательный метод по-прежнему генерирует старый вложенный формат и **несовместим** с `responses.create()`. Замените его ручными определениями инструментов или оберткой для преобразования в плоский формат.
- **Несколько ходов диалога**: храните историю диалога в приложении; передавайте предыдущие ходы через `input` элементы.
- **Форматирование**: замените верхнеуровневый `response_format` Chat `text.format` в Responses. Каноническая структура: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **Элементы содержимого**: замените Chat `content[].type: "text"` на Responses `content[].type: "input_text"` для ходов пользователя/и системы.
- **Элементы содержимого с изображениями**: замените Chat `content[].type: "image_url"` на Responses `content[].type: "input_image"`. Поле `image_url` меняется из вложенного объекта `{"url": "..."}` на плоскую строку. Примеры до/и после приведены в шпаргалке.
- **Уровень усилий рассуждения**: **переносите `reasoning` только если он уже есть в исходном коде**.
- **Обработка ошибок фильтрации содержимого**: структура тела ошибки изменилась. В Chat Completions использовалось `error.body["innererror"]["content_filter_result"]` (единственное число); в Responses API используется `error.body["content_filters"][0]["content_filter_results"]` (множественное число внутри массива). Код, обращающийся к `innererror` вызовет ошибку `KeyError`. Измените его, используя новый путь.
- **Прямые HTTP-вызовы**: если приложение напрямую вызывает REST API Azure OpenAI (через `requests`, `httpx`и т. д.) с помощью `/openai/deployments/{name}/chat/completions?api-version=...`, перепишите их на `/openai/v1/responses`. Тело запроса меняется: `messages` → `input`, добавьте `max_output_tokens` и `store: false`, удалите `api-version` параметр запроса. Тело ответа меняется: `choices[0].message.content` → `output[0].content[0].text` (примечание: `output_text` это удобное свойство SDK, отсутствующее в необработанном JSON REST API).

---

## Шаг 2. Выполните миграцию

### Примечания по миграции (Chat Completions → Responses)

- **Зачем выполнять миграцию**: Responses — это единый API для текста, инструментов и потоковой передачи; Chat Completions устарел. Для GPT-5 Responses обязателен, чтобы обеспечить максимальную производительность.
- **HTTP**: конечная точка Azure меняется с `/openai/deployments/{name}/chat/completions` на `/openai/v1/responses`.
- **Поля**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` остается без изменений.
- **Форматирование**: `response_format` → `text.format` с корректным объектом.
- **Элементы содержимого**: Замените Chat `content[].type: "text"` на Responses `content[].type: "input_text"` для ходов системы/и пользователя.
- **Элементы содержимого с изображениями**: Замените Chat `content[].type: "image_url"` на Responses `content[].type: "input_image"`. Преобразуйте поле `image_url` из `{"image_url": {"url": "..."}}` в `{"image_url": "..."}` (обычную строку — либо URL HTTPS, либо `data:image/...;base64,...` URI данных).

### Справочник соответствия параметров

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (массив элементов) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (объект) |
| `temperature` | `temperature` (без изменений) |
| `stop` | `stop` (без изменений) |
| `frequency_penalty` | `frequency_penalty` (без изменений) |
| `presence_penalty` | `presence_penalty` (без изменений) |
| `tools` / вызов функций | `tools` (без изменений) |
| `seed` | **Удалить** (не поддерживается) |
| `store` | `store` (установить значение `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (плоская строка) |

Полные примеры кода до/и после миграции см. [cheat-sheet.md](./references/cheat-sheet.md).

О миграции тестовой инфраструктуры (моков, снимков и проверок)см. [test-migration.md](./references/test-migration.md).

Устранение ошибок и разбор подводных камней — см. [troubleshooting.md](./references/troubleshooting.md).

---

## Хранение данных и состояние

- Задайте `store: false` для всех запросов Responses.
- Не полагайтесь на предыдущие идентификаторы сообщений или контекст, хранящийся на сервере; управляйте состоянием на стороне клиента и сводите метаданные к минимуму.

---

## Критерии приемки

### Проверки на уровне кода (все должны пройти)

- [ ] Ни одного совпадения с `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` в переносимых файлах.
- [ ] Ни одного совпадения с `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — во всех конструкторах используется `OpenAI`/`AsyncOpenAI` с конечной точкой v1.
- [ ] Ни одного совпадения с `rg "models\.github\.ai|models\.inference\.ai\.azure"` — пути кода GitHub Models удалены.
- [ ] Ни одного совпадения с `rg "OpenAIChatCompletionClient"` — в коде MAF 1.0.0+ используется `OpenAIChatClient` (который использует Responses API). Для версий до 1.0.0 выполните обновление до `agent-framework-openai>=1.0.0`.
- [ ] Все вызовы `ChatOpenAI(...)` содержат `use_responses_api=True`.
- [ ] Ни одного совпадения с `rg "choices\[0\]"` — для доступа к ответу везде используется `resp.output_text` или схема вывода Responses.
- [ ] Нет `response_format` на верхнем уровне; для структурированного вывода везде используются `text={"format": {...}}`.
- [ ] `openai>=1.108.1` и `azure-identity` в `requirements.txt` или `pyproject.toml`; зависимости установлены заново.
- [ ] `store=False` Задается для каждого вызова `responses.create` .
- [ ] Нет `api_version` при создании клиента; удален `AZURE_OPENAI_API_VERSION` из файлов среды и инфраструктуры.

### Проверки тестовой инфраструктуры (все должны пройти)

- [ ] Ни одного совпадения с `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] Ни одного совпадения с `rg "_azure_ad_token_provider" tests/` — проверки обновлены и проверяют `isinstance(client, AsyncOpenAI)` или `base_url`.
- [ ] Ни одного совпадения с `rg "prompt_filter_results|content_filter_results" tests/` — моки фильтрации, специфичные для Azure, удалены.
- [ ] В фикстурах моков используется `kwargs.get("input")` а не `kwargs.get("messages")`.
- [ ] Снимки / эталонные файлы обновлены в соответствии с форматом потоковой передачи Responses (без `choices[0]`, `function_call`, `logprobs`и т. д.).
- [ ] `pytest` проходит без ошибок после обновления всех тестов.

### Поведенческие проверки (проверить вручную или с помощью тестового стенда)

- [ ] **Базовое завершение**: непотоковый запрос `responses.create` возвращает непустой ответ `output_text`.
- [ ] **Соответствие потокового режима**: если исходный код использовал потоковую передачу, перенесенный код передает поток и выдает `response.output_text.delta` события с непустыми приращениями.
- [ ] **Структурированный вывод**: если используется `text.format` с `json_schema`, `json.loads(resp.output_text)` успешно выполняется и соответствует схеме.
- [ ] **Цикл вызова инструментов**: если используются инструменты, модель вызывает их, приложение выполняет вызовы, а последующий запрос возвращает окончательный `output_text` (бесконечного цикла нет).
- [ ] **Соответствие асинхронного режима**: если использовался `AsyncAzureOpenAI` , аналогичная функциональность `AsyncOpenAI` работает с `await`.
- [ ] **Частота ошибок**: нет новых ошибок 400/401/и 404 по сравнению с исходным уровнем до миграции.

### Результаты

- В сводке указаны измененные файлы, число устаревших точек вызова до/и после миграции, а также дальнейшие шаги.
- Изменения внесены только в рабочую копию (коммиты отсутствуют).

---

## Требования к версиям SDK

| Пакет | Минимальная версия |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | Последняя версия (для аутентификации EntraID) |

---

## Ссылки

- [Шпаргалка — все фрагменты кода](./references/cheat-sheet.md)
- [Миграция тестов — моки, снимки, проверки](./references/test-migration.md)
- [Устранение неполадок — ошибки, таблица рисков, подводные камни](./references/troubleshooting.md)
- [detect_legacy.py — автоматический сканер](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Стартовый набор Azure OpenAI](https://aka.ms/openai/start)
- [Документация Azure OpenAI Responses API](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Жизненный цикл версий API Azure OpenAI](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [Справочник OpenAI Responses API](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->