---
name: azure-openai-to-responses
license: MIT
---
# Перенесення застосунків Python з Azure OpenAI Chat Completions на Responses API

> **АВТОРИТЕТНІ ВКАЗІВКИ — ТОЧНО ДОТРИМУЙТЕСЯ ЇХ**
>
> Цей навик переносить кодові бази Python, що використовують Azure OpenAI Chat Completions,
> на уніфікований Responses API. Точно дотримуйтеся цих інструкцій.
> Не вигадуйте зіставлень параметрів або форм API.

---

## Умови активації

Активуйте цей навик, коли користувач хоче:
- Перенести застосунок Python з Azure OpenAI Chat Completions на Responses API
- Оновити використання Python OpenAI SDK до найновішої форми API для Azure OpenAI
- Підготувати код Python для моделей GPT-5 і новіших, яким в Azure потрібен Responses
- Перейти з `AzureOpenAI`/`AsyncAzureOpenAI` на стандартний `OpenAI`/`AsyncOpenAI` клієнт із кінцевою точкою v1
- Виправити попередження про застарілість, пов’язані з `AzureOpenAI` конструкторами або `api_version`

---

## ⚠️ Сумісність моделей — СПЕРШУ ПЕРЕВІРТЕ

> **Перш ніж переносити, перевірте, чи підтримує ваше розгортання Azure OpenAI Responses API.**

### 1. Перевірте роботу розгортання (найшвидший спосіб)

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

> **Примітка**: `max_output_tokens` має **мінімальне значення 16** в Azure OpenAI. Значення нижче 16 спричиняють помилку 400. Для перевірок використовуйте значення від 50.

Якщо повертається 404, модель розгортання ще не підтримує Responses — перегляньте довідник нижче або повторно розгорніть її з підтримуваною моделлю.

### 2. Перевірте доступні моделі у своєму регіоні (рекомендований спосіб)

Запустіть вбудований засіб перевірки сумісності моделей, щоб дізнатися, які моделі з підтримкою Responses API доступні саме у вашому регіоні:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

Цей засіб надсилає запит до Azure ARM у реальному часі та показує матрицю сумісності — які моделі підтримують Responses, структурований вивід, інструменти тощо. Використовуйте `--filter gpt-5.1,gpt-5.2` для звуження результатів або `--json` для створення скриптів.

### 3. Повний довідник підтримки моделей

- **Запит у реальному часі**: `python migrate.py models` (див. вище — залежить від регіону й завжди актуальний)
- **Переглянути доступність**: [Зведена таблиця моделей і доступність у регіонах](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **Короткий посібник і рекомендації**: **https://aka.ms/openai/start**

### ⚠️ Обмеження старіших моделей

> **ПОПЕРЕДЖЕННЯ**: Старіші моделі (ті, що передують `gpt-4.1`) можуть не повністю підтримувати всі функції Responses API.
>
> Відомі обмеження старіших моделей:
> - **`reasoning` параметр**: Не підтримується багатьма моделями без міркувань. Переносьте `reasoning` лише якщо він уже був у вихідному коді.
> - **`seed` параметр**: У Responses API взагалі не підтримується — вилучіть його з усіх запитів.
> - **Структурований вивід через `text.format`**: Старіші моделі можуть ненадійно дотримуватися `strict: true` схем JSON.
> - **Оркестрація інструментів**: GPT-5+ оркеструє виклики інструментів у межах внутрішнього процесу міркування. Старіші моделі в Responses теж працюють, але не мають такої глибокої інтеграції.
> - **Обмеження температури**: Під час перенесення на `gpt-5`температуру потрібно пропустити або встановити на `1`. Для старіших моделей такого обмеження немає.

### Моделі міркування серії O (o1, o3-mini, o3, o4-mini)

Моделі серії O мають унікальні обмеження параметрів. Під час перенесення застосунків, що використовують моделі серії O:

- **`temperature`**: Має бути `1` (або не вказано). Моделі серії O не приймають інших значень.
- **`max_completion_tokens` → `max_output_tokens`**: Застосунки, що використовують специфічний для Azure параметр `max_completion_tokens` мають перейти на `max_output_tokens`. Установіть високі значення (4096+) оскільки токени міркування враховуються в ліміті.
- **`reasoning_effort`**: Якщо застосунок використовує `reasoning_effort` (низьке/середнє/високе), залиште параметр — Responses API підтримує його для моделей серії O.
- **Поведінка потокового передавання**: Моделі серії O можуть буферизувати вивід, доки не завершиться міркування, перш ніж надсилати події дельт тексту. Потокове передавання працює, але перший `response.output_text.delta` може надійти із більшою затримкою, ніж у моделей GPT.
- **`top_p`**: Не підтримується в моделях серії O — вилучіть, якщо є.
- **Використання інструментів**: Моделі серії O підтримують інструменти через Responses API так само, як моделі GPT, але якість оркестрації викликів інструментів залежить від моделі.

**Дія — завчасно повідомте про модель**: На етапі сканування перевірте, яку модель використовує застосунок (назви розгортань, змінні середовища, конфігурацію). Якщо модель старіша за `gpt-4.1` (не gpt-4.1+), завчасно повідомте користувача:
- Перенесення працюватиме з поточною моделлю для базового тексту, чату, потокового передавання та інструментів.
- Новіші моделі (`gpt-5.1`, `gpt-5.2`) краще оркеструють інструменти, забезпечують дотримання формату структурованого виводу, підтримують міркування та доступні в більшій кількості регіонів.
- За нагоди варто оновити розгортання — це не є перешкодою для перенесення.

Не блокуйте й не відмовляйтеся від перенесення через версію моделі. Це лише інформаційна рекомендація.

### GitHub Models НЕ підтримує Responses API

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) не підтримує Responses API.**

Якщо в кодовій базі є шлях виконання для GitHub Models (знайдіть `base_url` із посиланням на `models.github.ai` або `models.inference.ai.azure.com`), **повністю вилучіть його** під час перенесення. Для Responses API потрібна Azure OpenAI, OpenAI або сумісна локальна кінцева точка (наприклад, Ollama з підтримкою Responses).

Дія під час сканування:
- Позначте всі шляхи виконання для GitHub Models, які потрібно вилучити.

---

## Перенесення фреймворків

У багатьох застосунках поверх OpenAI використовуються високорівневі фреймворки. Під час їх перенесення змінюється власний API фреймворку, а не лише виклики OpenAI.

### Microsoft Agent Framework (MAF)

**Спершу перевірте версію MAF** — спосіб перенесення залежить від того, чи використовуєте ви MAF 1.0.0+ або бета-версію до 1.0.0/rc.

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **вже використовує Responses API** — переносити нічого не потрібно. Якщо кодова база використовує застарілий `OpenAIChatCompletionClient` (який використовує `chat.completions.create`), замініть його на `OpenAIChatClient`.

| До | Після |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

Щоб перевірити версію: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF до 1.0.0 (бета-версії/випуски rc)

У MAF до 1.0.0 `OpenAIChatClient` використовувався Chat Completions. Оновіть до `agent-framework-openai>=1.0.0` де `OpenAIChatClient` типово використовує Responses API.

Інших змін не потрібно — `Agent` і API інструментів залишаються незмінними.

### LangChain (`langchain-openai`)

Додайте `use_responses_api=True` до `ChatOpenAI()`. Також оновіть доступ до відповіді з `.content` на `.text`.

| До | Після |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

Щоб переглянути повні приклади коду до/і після, див. [cheat-sheet.md](./references/cheat-sheet.md).

---

## Рекомендації щодо перенесення фронтенду

> **Responses API стосується серверної частини.** Перенесіть бекенд Python; HTTP-контракт фронтенду має залишитися незмінним, якщо тільки ваш бекенд не є простим транзитним прошарком — у такому разі можна використовувати форму запиту Responses, щоб усунути шар перетворення. Якщо фронтенд безпосередньо викликає OpenAI з клієнтським ключем, спершу перенесіть ці виклики на бекенд.

### `@microsoft/ai-chat-protocol` застарілий

Пакет `@microsoft/ai-chat-protocol` npm застарів, його потрібно замінити на [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream). Якщо ви виявите його у фронтенді:

1. Замініть тег скрипту CDN:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. Видаліть `AIChatProtocolClient` створення екземпляра (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. Замініть `client.getStreamedCompletion(messages)` на прямий `fetch()` виклик потокової кінцевої точки бекенду.
4. Замініть `for await (const response of result)` на `for await (const chunk of readNDJSONStream(response.body))`.
5. Оновіть доступ до властивості з `response.delta.content` / `response.error` на `chunk.delta.content` / `chunk.error`.

---

## Цілі

- Перелічіть усі місця виклику в Python, де використовується Chat Completions або застарілий Completions з Azure OpenAI.
- Запропонуйте план і послідовність перенесення кодової бази Python.
- Внесіть безпечні мінімальні зміни для переходу на Responses API.
- Оновіть викликачів, щоб вони використовували схему виводу Responses; обгортки для зворотної сумісності не потрібні.
- Запустіть тести/і лінтери; виправте незначні проблеми, спричинені перенесенням.
- Підготуйте невеликі зміни, які легко переглянути, і надайте підсумок із відмінностями (не фіксуйте зміни).

---

## Обмеження

- Змінюйте файли лише в робочій області git. Ніколи не записуйте файли за її межами.
- Не зберігайте перехідні засоби зворотної сумісності; перенесіть код на нову форму API.
- Не залишайте застарілі/коментарі про перехід або резервні файли.
- Збережіть семантику потокового передавання, якщо воно використовувалося раніше; інакше використовуйте режим без потокового передавання.
- Якщо ввімкнено режим підтвердження, запитуйте дозвіл перед виконанням команд або мережевих викликів.
- Не запускайте `git add`/`git commit`/`git push`; вносьте лише зміни до робочого дерева.

---

## Крок 0: перенесення клієнта Azure OpenAI (Передумова)

Якщо в кодовій базі використовуються `AzureOpenAI` або `AsyncAzureOpenAI` конструктори, спершу перейдіть на стандартні `OpenAI` / `AsyncOpenAI` конструктори. Специфічні для Azure конструктори застаріли в `openai>=1.108.1`.

### Чому шлях API v1?

Нова `/openai/v1` кінцева точка використовує стандартний `OpenAI()` клієнт замість `AzureOpenAI()`, не потребує параметра `api_version` і однаково працює з OpenAI та Azure OpenAI. Той самий код клієнта буде актуальним і надалі — керувати версіями не потрібно.

### Основні зміни

| До | Після |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | Повністю вилучити |

### Контрольний список очищення

- Вилучіть `api_version` аргумент під час створення клієнта.
- Вилучіть `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` змінні середовища з `.env`, параметрів застосунку та файлів Bicep/інфраструктури.
- Перейменуйте `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` у `.env`, параметрах застосунку, Bicep/інфраструктурі та тестових наборах даних (відповідає стандартній домовленості Azure Identity SDK).
- Переконайтеся, що `openai>=1.108.1` у `requirements.txt` або `pyproject.toml`.

### Перенесення змінних середовища

| Стара змінна середовища | Дія | Примітки |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **Вилучити** | Не `api_version` потрібно з кінцевою точкою v1 |
| `AZURE_OPENAI_API_VERSION` | **Вилучити** | Те саме, що й вище |
| `AZURE_OPENAI_CLIENT_ID` | **Перейменувати** → `AZURE_CLIENT_ID` | Стандартна домовленість Azure Identity SDK для `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **Залишити** | Усе ще потрібно для `base_url` створення |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **Залишити** | Використовується як `model` параметр у `responses.create` |
| `AZURE_OPENAI_API_KEY` | **Залишити** | Використовується як `api_key` для автентифікації за ключем |

Приклади коду налаштування клієнта (синхронний, асинхронний, EntraID, ключ API, кілька клієнтів), див. [cheat-sheet.md](./references/cheat-sheet.md).

---

## Крок 1: виявлення місць виклику застарілого API

Запустіть скрипт [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) для пошуку всіх місць виклику, які потрібно перенести:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

Або виконайте ці пошуки вручну — кожен збіг потрібно перенести:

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

### Евристики (виявлення та переписування)

- **клієнт Chat Completions**: `client.chat.completions.create` → `client.responses.create(...)`.
- **конструктори клієнта Azure**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **Інструменти**: перетворіть визначення інструментів виклику функцій із вкладеного формату (`{"type": "function", "function": {"name": ...}}`) на плоский формат Responses (`{"type": "function", "name": ...}`); використовуйте `tool_choice`; повертайте результати інструментів як елементи `{"type": "function_call_output", "call_id": ..., "output": ...}` items (а не `{"role": "tool", ...}`).
- **Повторні цикли викликів інструментів**: коли модель повертає виклики функцій, додайте `response.output` елементи до розмови (а не вручну `{"role": "assistant", "tool_calls": [...]}` словник), а потім додайте `function_call_output` елементи для кожного результату.
- **Приклади викликів інструментів для few-shot**: якщо розмова містить жорстко задані приклади викликів інструментів, перетворіть їх на `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` елементи. Ідентифікатори мають починатися з `fc_`.
- **`pydantic_function_tool()`**: цей помічник усе ще створює старий вкладений формат і є **несумісним** із `responses.create()`. Замініть його ручними визначеннями інструментів або обгорткою для сплощення.
- **Кілька ходів розмови**: зберігайте історію розмови в застосунку; передавайте попередні ходи через `input` елементи.
- **Форматування**: замініть верхньорівневий `response_format` у Chat на `text.format` у Responses. Канонічна структура: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **Елементи вмісту**: замініть Chat `content[].type: "text"` на Responses `content[].type: "input_text"` для ходів користувача/і системи.
- **Елементи вмісту зображень**: замініть Chat `content[].type: "image_url"` на Responses `content[].type: "input_image"`. Поле `image_url` змінюється з вкладеного об’єкта `{"url": "..."}` на плаский рядок. Див. шпаргалку з прикладами до/і після.
- **Рівень зусиль міркування**: **переносьте лише `reasoning` якщо він уже є в початковому коді**.
- **Обробка помилок фільтра вмісту**: структура тіла відповіді змінилася. У Chat Completions використовувався `error.body["innererror"]["content_filter_result"]` (однина); API Responses використовує `error.body["content_filters"][0]["content_filter_results"]` (множину всередині масиву). Код, який звертається до `innererror` спричинить помилку `KeyError`. Переробіть його, щоб використовувати новий шлях.
- **Безпосередні HTTP-виклики**: якщо застосунок безпосередньо викликає REST API Azure OpenAI (через `requests`, `httpx`тощо.) використовуючи `/openai/deployments/{name}/chat/completions?api-version=...`, переробіть на `/openai/v1/responses`. Тіло запиту змінюється: `messages` → `input`, додайте `max_output_tokens` і `store: false`, видаліть `api-version` параметр запиту. Тіло відповіді змінюється: `choices[0].message.content` → `output[0].content[0].text` (примітка: `output_text` є зручним властивістю SDK, якої немає в необробленому JSON REST-відповіді).

---

## Крок 2: застосування міграції

### Примітки щодо міграції (Chat Completions → Responses)

- **Навіщо переходити**: Responses — це уніфікований API для тексту, інструментів і потокової передачі; Chat Completions — застарілий API. Для GPT-5 Responses є обов’язковим для найкращої продуктивності.
- **HTTP**: Кінцева точка Azure змінюється з `/openai/deployments/{name}/chat/completions` на `/openai/v1/responses`.
- **Поля**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` залишається.
- **Форматування**: `response_format` → `text.format` із належним об’єктом.
- **Елементи вмісту**: Замініть Chat `content[].type: "text"` на Responses `content[].type: "input_text"` для ходів системи/і користувача.
- **Елементи вмісту зображень**: Замініть Chat `content[].type: "image_url"` на Responses `content[].type: "input_image"`. Сплощуйте поле `image_url` з `{"image_url": {"url": "..."}}` до `{"image_url": "..."}` (простого рядка — URL-адреси HTTPS або `data:image/...;base64,...` URI даних).

### Довідник зіставлення параметрів

| Chat Completions | API Responses |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (масив елементів) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (об’єкт) |
| `temperature` | `temperature` (без змін) |
| `stop` | `stop` (без змін) |
| `frequency_penalty` | `frequency_penalty` (без змін) |
| `presence_penalty` | `presence_penalty` (без змін) |
| `tools` / виклику функцій | `tools` (без змін) |
| `seed` | **Вилучити** (не підтримується) |
| `store` | `store` (задати значення `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (плаский рядок) |

Повні приклади коду до/і після міграції див. у [cheat-sheet.md](./references/cheat-sheet.md).

Щодо міграції тестової інфраструктури (моків, знімків стану й перевірок)див. [test-migration.md](./references/test-migration.md).

Щодо усунення помилок і підводних каменів див. [troubleshooting.md](./references/troubleshooting.md).

---

## Зберігання даних і стан

- Установлюйте `store: false` для всіх запитів Responses.
- Не покладайтеся на ідентифікатори попередніх повідомлень або контекст, що зберігається на сервері; керуйте станом на боці клієнта й мінімізуйте метадані.

---

## Критерії приймання

### Перевірки на рівні коду (усі мають пройти)

- [ ] Жодного збігу для `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` у перенесених файлах.
- [ ] Жодного збігу для `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — усі конструктори використовують `OpenAI`/`AsyncOpenAI` із кінцевою точкою v1.
- [ ] Жодного збігу для `rg "models\.github\.ai|models\.inference\.ai\.azure"` — шляхи коду GitHub Models видалено.
- [ ] Жодного збігу для `rg "OpenAIChatCompletionClient"` — код MAF 1.0.0+ використовує `OpenAIChatClient` (який використовує API Responses). Для версій до 1.0.0 виконайте оновлення до `agent-framework-openai>=1.0.0`.
- [ ] Усі `ChatOpenAI(...)` виклики містять `use_responses_api=True`.
- [ ] Жодного збігу для `rg "choices\[0\]"` — для доступу до всіх відповідей використовується `resp.output_text` або схема виводу Responses.
- [ ] Жодного `response_format` на верхньому рівні; для всього структурованого виводу використовується `text={"format": {...}}`.
- [ ] `openai>=1.108.1` і `azure-identity` у `requirements.txt` або `pyproject.toml`; залежності перевстановлено.
- [ ] `store=False` установлено для кожного `responses.create` виклику.
- [ ] Жодного `api_version` під час створення клієнта; `AZURE_OPENAI_API_VERSION` видалено з файлів середовища й інфраструктури.

### Перевірки тестової інфраструктури (усі мають пройти)

- [ ] Жодного збігу для `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] Жодного збігу для `rg "_azure_ad_token_provider" tests/` — перевірки оновлено для тестування `isinstance(client, AsyncOpenAI)` або `base_url`.
- [ ] Жодного збігу для `rg "prompt_filter_results|content_filter_results" tests/` — моки фільтрів Azure видалено.
- [ ] У тестових фікстурах використовується `kwargs.get("input")` а не `kwargs.get("messages")`.
- [ ] Знімки стану / еталонні файли оновлено відповідно до форми потокової передачі Responses (без `choices[0]`, `function_call`, `logprobs`тощо.).
- [ ] `pytest` проходить без помилок після оновлення всіх тестів.

### Поведінкові перевірки (перевірити вручну або за допомогою тестового стенда)

- [ ] **Базове завершення**: непотоковий виклик `responses.create` повертає непорожній результат `output_text`.
- [ ] **Паритет потокової передачі**: якщо в початковому коді використовувалася потокова передача, перенесений код передає потоком і генерує `response.output_text.delta` події з непорожніми частковими результатами.
- [ ] **Структурований вивід**: якщо використовується `text.format` з `json_schema`, `json.loads(resp.output_text)` виконується успішно й відповідає схемі.
- [ ] **Цикл виклику інструментів**: якщо використовуються інструменти, модель викликає їх, застосунок виконує ці виклики, а наступний запит повертає остаточний результат `output_text` (без нескінченного циклу).
- [ ] **Паритет асинхронності**: якщо використовувався `AsyncAzureOpenAI` , аналогічна функціональність працює з `AsyncOpenAI` еквівалент працює з `await`.
- [ ] **Частота помилок**: немає нових помилок 400/401/або 404 порівняно з базовим рівнем до міграції.

### Результати

- Підсумок містить перелік змінених файлів, кількість застарілих місць виклику до/і після, а також подальші кроки.
- Зміни є лише правками робочої копії (без комітів).

---

## Вимоги до версій SDK

| Пакет | Мінімальна версія |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | Остання версія (для автентифікації EntraID) |

---

## Довідкові матеріали

- [Шпаргалка — усі фрагменти коду](./references/cheat-sheet.md)
- [Міграція тестів — моки, знімки стану, перевірки](./references/test-migration.md)
- [Усунення неполадок — помилки, таблиця ризиків, підводні камені](./references/troubleshooting.md)
- [detect_legacy.py — автоматизований сканер](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Стартовий набір Azure OpenAI](https://aka.ms/openai/start)
- [Документація API Responses Azure OpenAI](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Життєвий цикл версій API Azure OpenAI](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [Довідник API Responses OpenAI](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->