---
name: azure-openai-to-responses
license: MIT
---
# Мигриране на приложения на Python от Azure OpenAI Chat Completions към Responses API

> **АВТОРИТАТИВНИ УКАЗАНИЯ — СПАЗВАЙТЕ ТОЧНО**
>
> Това умение мигрира кодови бази на Python, използващи Azure OpenAI Chat Completions
> към унифицирания Responses API. Следвайте точно тези инструкции.
> Не импровизирайте при съпоставянето на параметри и не измисляйте формати на API.

---

## Активиране

Активирайте това умение, когато потребителят иска да:
- Мигрира приложение на Python от Azure OpenAI Chat Completions към Responses API
- Надстрои използването на OpenAI SDK в Python до най-новия формат на API за Azure OpenAI
- Подготви код на Python за GPT-5 или по-нови модели, които изискват Responses в Azure
- Премине от `AzureOpenAI`/`AsyncAzureOpenAI` към стандартен `OpenAI`/`AsyncOpenAI` клиент с крайна точка v1
- Коригира предупреждения за остаряване, свързани с `AzureOpenAI` конструктори или `api_version`

---

## ⚠️ Съвместимост на моделите — ПЪРВО ПРОВЕРЕТЕ

> **Преди мигрирането проверете дали внедряването ви в Azure OpenAI поддържа Responses API.**

### 1. Тествайте внедряването с бърза проверка (най-бързият начин)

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

> **Забележка**: `max_output_tokens` има **минимум 16** в Azure OpenAI. Стойности под 16 водят до грешка 400. За бързи тестове използвайте 50 или повече.

Ако това върне 404, моделът на внедряването все още не поддържа Responses — проверете справочника по-долу или внедрете отново с поддържан модел.

### 2. Проверете наличните модели във вашия регион (препоръчително)

Изпълнете вградения инструмент за съвместимост на моделите, за да видите кои модели с поддръжка на Responses API са налични във вашия конкретен регион:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

Това отправя заявка към Azure ARM в реално време и показва матрица за съвместимост — кои модели поддържат Responses, структуриран изход, инструменти и др. Използвайте `--filter gpt-5.1,gpt-5.2` за стесняване на резултатите или `--json` за скриптове.

### 3. Пълен справочник за поддръжката на модели

- **Заявка в реално време**: `python migrate.py models` (вижте по-горе — специфично за региона и винаги актуално)
- **Преглед на наличността**: [Обобщаваща таблица на моделите и наличност по региони](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **Ръководство за бърз старт и насоки**: **https://aka.ms/openai/start**

### ⚠️ Ограничения на по-старите модели

> **ПРЕДУПРЕЖДЕНИЕ**: По-старите модели (тези, които са преди `gpt-4.1`) може да не поддържат напълно всички функции на Responses API.
>
> Известни ограничения при по-старите модели:
> - **`reasoning` параметърът**: Не се поддържа при много модели без разсъждение. Мигрирайте `reasoning` само ако вече е присъствал в оригиналния код.
> - **`seed` параметърът**: Изобщо не се поддържа в Responses API — премахнете го от всички заявки.
> - **Структуриран изход чрез `text.format`**: По-старите модели може да не спазват надеждно `strict: true` JSON схемите.
> - **Оркестрация на инструментите**: GPT-5+ оркестрира извикванията на инструменти като част от вътрешното разсъждение. По-старите модели в Responses също работят, но нямат тази тясна интеграция.
> - **Ограничения за температурата**: При мигриране към `gpt-5`, температурата трябва да бъде пропусната или зададена на `1`. За по-старите модели такова ограничение няма.

### Модели за разсъждение от серията O (o1, o3-mini, o3, o4-mini)

Моделите от серията O имат специфични ограничения за параметрите. При мигриране на приложения, насочени към модели от серията O:

- **`temperature`**: Трябва да бъде `1` (или пропуснато). Моделите от серията O не приемат други стойности.
- **`max_completion_tokens` → `max_output_tokens`**: Приложенията, използващи специфичния за Azure `max_completion_tokens` трябва да преминат към `max_output_tokens`. Задайте високи стойности (4096+) защото токените за разсъждение се броят към ограничението.
- **`reasoning_effort`**: Ако приложението използва `reasoning_effort` (ниска/средна/висока), запазете я — Responses API поддържа този параметър за моделите от серията O.
- **Поведение при поточно предаване**: Моделите от серията O може да буферират изхода, докато разсъждението приключи, преди да излъчат събитията за текстови фрагменти. Поточното предаване продължава да работи, но първият `response.output_text.delta` може да пристигне със значително по-голямо закъснение, отколкото при моделите GPT.
- **`top_p`**: Не се поддържа при моделите от серията O — премахнете го, ако присъства.
- **Използване на инструменти**: Моделите от серията O поддържат инструменти чрез Responses API по същия начин като моделите GPT, но качеството на оркестрацията на извикванията на инструменти варира според модела.

**Действие — проактивно предупреждение за модела**: По време на фазата на сканиране проверете към кой модел е насочено приложението (имена на внедрявания, променливи на средата, конфигурация). Ако моделът е по-стар от `gpt-4.1` (не е GPT-4.1 или по-нов), проактивно уведомете потребителя:
- Миграцията ще работи за основен текст, чат, поточно предаване и инструменти с текущия ви модел.
- По-новите модели (`gpt-5.1`, `gpt-5.2`) предлагат по-добра оркестрация на инструментите, налагане на структуриран изход, разсъждение и наличност в различни региони.
- Когато са готови, е добре да обмислят надстройване на внедряването си — това не е пречка за миграцията.

Не блокирайте и не отказвайте миграция заради версията на модела. Предупреждението е само информативно.

### GitHub Models НЕ поддържа Responses API

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) не поддържа Responses API.**

Ако кодовата база съдържа път за GitHub Models (потърсете `base_url` сочи към `models.github.ai` или `models.inference.ai.azure.com`), **премахнете го изцяло** по време на миграцията. Responses API изисква Azure OpenAI, OpenAI или съвместима локална крайна точка (например Ollama с поддръжка на Responses).

Действие по време на сканирането:
- Отбележете за премахване всички пътища за GitHub Models.

---

## Мигриране на рамки

Много приложения използват рамки от по-високо ниво върху OpenAI. При мигрирането им се променя собственото API на рамката, а не само базовите извиквания към OpenAI.

### Microsoft Agent Framework (MAF)

**Първо проверете версията на MAF** — миграцията зависи от това дали използвате MAF 1.0.0+ или бета версия преди 1.0.0/rc.

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **вече използва Responses API** — не е необходима миграция. Ако кодовата база използва наследения `OpenAIChatCompletionClient` (който използва `chat.completions.create`), заменете го с `OpenAIChatClient`.

| Преди | След |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

За да проверите версията си: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF преди 1.0.0 (бета/rc издания)

В MAF преди версия 1.0.0 `OpenAIChatClient` използваше Chat Completions. Надстройте до `agent-framework-openai>=1.0.0` където `OpenAIChatClient` използва Responses API по подразбиране.

Не са необходими други промени — `Agent` и API за инструменти остават същите.

### LangChain (`langchain-openai`)

Добавете `use_responses_api=True` към `ChatOpenAI()`. Актуализирайте и достъпа до отговора от `.content` към `.text`.

| Преди | След |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

За пълни примери на код преди и/след промяната вижте [cheat-sheet.md](./references/cheat-sheet.md).

---

## Насоки за мигриране на фронтенда

> **Responses API е отговорност на сървъра.** Мигрирайте бекенда си на Python; HTTP интерфейсът на фронтенда трябва да остане непроменен, освен ако бекендът ви не е тънък посредник — в такъв случай обмислете приемането на формата на заявките на Responses, за да премахнете слоя за преобразуване. Ако фронтендът извиква OpenAI директно с ключ от страна на клиента, първо преместете тези извиквания в бекенд.

### `@microsoft/ai-chat-protocol` остаряване

Пакетът `@microsoft/ai-chat-protocol` npm е остарял и трябва да бъде заменен с [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream). Ако го срещнете във фронтенд:

1. Заменете CDN script тага:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. Премахнете `AIChatProtocolClient` инициализирането (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. Заменете `client.getStreamedCompletion(messages)` с директно `fetch()` извикване към крайната точка за поточно предаване на бекенда.
4. Заменете `for await (const response of result)` с `for await (const chunk of readNDJSONStream(response.body))`.
5. Актуализирайте достъпа до свойството от `response.delta.content` / `response.error` на `chunk.delta.content` / `chunk.error`.

---

## Цели

- Изброяване на всички места в Python, които извикват Chat Completions или наследения Completions за Azure OpenAI.
- Предлагане на план за миграция и последователност от стъпки за кодовата база на Python.
- Прилагане на безопасни, минимални промени за преминаване към Responses API.
- Актуализиране на извикващия код за обработка на схемата на изхода на Responses; без обвивки за обратна съвместимост.
- Изпълнение на тестове/и проверки за стил; отстраняване на тривиални проблеми, причинени от миграцията.
- Подготовка на малки, лесни за преглед набори от промени и предоставяне на окончателно обобщение с разлики (не правете комит).

---

## Ограничения

- Променяйте само файлове в работната директория на Git. Никога не записвайте извън нея.
- Не запазвайте временни решения за обратна съвместимост; мигрирайте кода към новия формат на API.
- Не оставяйте коментари-залепки/за прехода или резервни файлове.
- Запазете семантиката на поточното предаване, ако е използвана преди; в противен случай използвайте режим без поточно предаване.
- Поискайте одобрение, преди да изпълнявате команди или мрежови повиквания, ако е активиран режим на одобрение.
- Не изпълнявайте `git add`/`git commit`/`git push`; правете само промени в работното дърво.

---

## Стъпка 0: Мигриране на Azure OpenAI клиента (Предварително условие)

Ако кодовата база използва `AzureOpenAI` или `AsyncAzureOpenAI` конструктори, първо мигрирайте към стандартните `OpenAI` / `AsyncOpenAI` конструктори. Специфичните за Azure конструктори са остарели в `openai>=1.108.1`.

### Защо пътят на API v1?

Новата `/openai/v1` крайна точка използва стандартния `OpenAI()` клиент вместо `AzureOpenAI()`, не изисква параметър `api_version` и работи еднакво с OpenAI и Azure OpenAI. Кодът с този клиент е подготвен и за бъдещето — не е необходимо управление на версиите.

### Основни промени

| Преди | След |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | Премахнете изцяло |

### Списък за почистване

- Премахнете `api_version` аргумента от създаването на клиента.
- Премахнете `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` променливите на средата от `.env`, настройките на приложението и файловете на Bicep/за инфраструктурата.
- Преименувайте `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` в `.env`, настройките на приложението, Bicep/инфраструктурата и тестовите фикстури (стандартната конвенция на Azure Identity SDK).
- Уверете се, че `openai>=1.108.1` в `requirements.txt` или `pyproject.toml`.

### Мигриране на променливи на средата

| Стара променлива на средата | Действие | Бележки |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **Премахнете** | Не е `api_version` необходимо с крайната точка v1 |
| `AZURE_OPENAI_API_VERSION` | **Премахнете** | Същото като по-горе |
| `AZURE_OPENAI_CLIENT_ID` | **Преименувайте** → `AZURE_CLIENT_ID` | Стандартната конвенция на Azure Identity SDK за `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **Запазете** | Все още е необходимо за създаването на `base_url` обект |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **Запазете** | Използва се като `model` параметър в `responses.create` |
| `AZURE_OPENAI_API_KEY` | **Запазете** | Използва се като `api_key` за удостоверяване с ключ |

За примери с код за настройка на клиента (синхронен, асинхронен, EntraID, API ключ, многонаемателен), вижте [cheat-sheet.md](./references/cheat-sheet.md).

---

## Стъпка 1: Откриване на наследени места за извикване

Изпълнете скрипта [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) за откриване на всички места за извикване, които трябва да бъдат мигрирани:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

Или изпълнете тези търсения ръчно — всеки резултат е цел за миграция:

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

### Евристики (откриване и пренаписване)

- **Клиент Chat Completions**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Конструктори на Azure клиента**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **Инструменти**: преобразувайте дефинициите на инструменти за извикване на функции от вложен формат (`{"type": "function", "function": {"name": ...}}`) в плосък формат на Responses (`{"type": "function", "name": ...}`); използвайте `tool_choice`; връщайте резултатите от инструментите като `{"type": "function_call_output", "call_id": ..., "output": ...}` елементи (а не като `{"role": "tool", ...}`).
- **Повторни цикли на инструментите**: когато моделът връща извиквания на функции, добавяйте `response.output` елементи към разговора (а не ръчен `{"role": "assistant", "tool_calls": [...]}` речник), след което добавяйте `function_call_output` елементи за всеки резултат.
- **Примери за инструменти с few-shot обучение**: ако разговорът включва твърдо зададени примери за извиквания на инструменти, преобразувайте ги в `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` елементи. ИД-тата трябва да започват с `fc_`.
- **`pydantic_function_tool()`**: този помощен метод все още генерира стария вложен формат и е **несъвместим** с `responses.create()`. Заменете го с ръчни дефиниции на инструменти или обвивка за сплескване.
- **Многоходов разговор**: поддържайте историята на разговора в приложението; подавайте предишните ходове чрез `input` елементи.
- **Форматиране**: заменете най-горното ниво на Chat `response_format` с `text.format` в Responses. Каноничната форма: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **Елементи на съдържанието**: заменете Chat `content[].type: "text"` с Responses `content[].type: "input_text"` за ходовете на потребителя и/системата.
- **Елементи със съдържание на изображение**: заменете Chat `content[].type: "image_url"` с Responses `content[].type: "input_image"`. Полето `image_url` се променя от вложен обект `{"url": "..."}` в обикновен низ. За примери преди/и след преобразуването вижте справочния лист.
- **Усилие на разсъждение**: **мигрирайте само `reasoning` ако вече присъства в оригиналния код**.
- **Обработка на грешки при филтриране на съдържание**: структурата на тялото на грешката се промени. Chat Completions използваше `error.body["innererror"]["content_filter_result"]` (единствено число); Responses API използва `error.body["content_filters"][0]["content_filter_results"]` (множествено число, в масив). Кодът, който осъществява достъп до `innererror` ще предизвика `KeyError`. Пренапишете го, за да използва новия път.
- **Директни HTTP заявки**: ако приложението извиква директно REST API на Azure OpenAI (чрез `requests`, `httpx`, и др.) с помощта на `/openai/deployments/{name}/chat/completions?api-version=...`, пренапишете го така, че да използва `/openai/v1/responses`. Тялото на заявката се променя: `messages` → `input`, добавете `max_output_tokens` и `store: false`, премахнете `api-version` параметъра на заявката. Тялото на отговора се променя: `choices[0].message.content` → `output[0].content[0].text` (забележка: `output_text` е свойство за удобство на SDK, което не присъства в необработения JSON на REST).

---

## Стъпка 2: Извършване на миграцията

### Бележки за миграцията (Chat Completions → Responses)

- **Защо да мигрирате**: Responses е унифицираният API за текст, инструменти и поточно предаване; Chat Completions е наследен API. При GPT-5 Responses е задължителен за най-добра производителност.
- **HTTP**: Крайната точка на Azure се променя от `/openai/deployments/{name}/chat/completions` на `/openai/v1/responses`.
- **Полета**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` остава.
- **Форматиране**: `response_format` → `text.format` с подходящ обект.
- **Елементи на съдържанието**: Заменете Chat `content[].type: "text"` с Responses `content[].type: "input_text"` за ходовете на системата и/потребителя.
- **Елементи със съдържание на изображение**: Заменете Chat `content[].type: "image_url"` с Responses `content[].type: "input_image"`. Сплескайте полето `image_url` от `{"image_url": {"url": "..."}}` до `{"image_url": "..."}` (обикновен низ — или HTTPS URL, или `data:image/...;base64,...` URI с данни).

### Справочник за съпоставяне на параметри

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (масив от елементи) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (обект) |
| `temperature` | `temperature` (без промяна) |
| `stop` | `stop` (без промяна) |
| `frequency_penalty` | `frequency_penalty` (без промяна) |
| `presence_penalty` | `presence_penalty` (без промяна) |
| `tools` / извикване на функции | `tools` (без промяна) |
| `seed` | **Премахнете** (не се поддържа) |
| `store` | `store` (зададено на `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (обикновен низ) |

За пълни примери на код преди/и след преобразуването вижте [cheat-sheet.md](./references/cheat-sheet.md).

За миграцията на тестовата инфраструктура (мокове, моментни снимки, проверки), вижте [test-migration.md](./references/test-migration.md).

За отстраняване на грешки и особености вижте [troubleshooting.md](./references/troubleshooting.md).

---

## Запазване на данни и състояние

- Задайте `store: false` за всички заявки към Responses.
- Не разчитайте на предишни идентификатори на съобщения или съхраняван от сървъра контекст; управлявайте състоянието от страна на клиента и сведете метаданните до минимум.

---

## Критерии за приемане

### Проверки на ниво код (всички трябва да преминат)

- [ ] Няма съвпадения за `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` в мигрираните файлове.
- [ ] Няма съвпадения за `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — всички конструктори използват `OpenAI`/`AsyncOpenAI` с крайна точка v1.
- [ ] Няма съвпадения за `rg "models\.github\.ai|models\.inference\.ai\.azure"` — пътищата в кода за GitHub Models са премахнати.
- [ ] Няма съвпадения за `rg "OpenAIChatCompletionClient"` — кодът на MAF 1.0.0+ използва `OpenAIChatClient` (който използва Responses API). Във версии преди 1.0.0 надстройте до `agent-framework-openai>=1.0.0`.
- [ ] Всички `ChatOpenAI(...)` извиквания включват `use_responses_api=True`.
- [ ] Няма съвпадения за `rg "choices\[0\]"` — достъпът до всички отговори използва `resp.output_text` или схемата за изхода на Responses.
- [ ] Няма `response_format` на най-горно ниво; целият структуриран изход използва `text={"format": {...}}`.
- [ ] `openai>=1.108.1` и `azure-identity` в `requirements.txt` или `pyproject.toml`; зависимостите са преинсталирани.
- [ ] `store=False` зададено при всяко `responses.create` извикване.
- [ ] Няма `api_version` при създаването на клиента; `AZURE_OPENAI_API_VERSION` премахнато от файловете на средата и инфраструктурата.

### Проверки на тестовата инфраструктура (всички трябва да преминат)

- [ ] Няма съвпадения за `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] Няма съвпадения за `rg "_azure_ad_token_provider" tests/` — проверките са актуализирани, за да потвърждават `isinstance(client, AsyncOpenAI)` или `base_url`.
- [ ] Няма съвпадения за `rg "prompt_filter_results|content_filter_results" tests/` — моковете за специфичните за Azure филтри са премахнати.
- [ ] Моковете използват `kwargs.get("input")` не `kwargs.get("messages")`.
- [ ] Моментните снимки / златните файлове са актуализирани към формата за поточно предаване на Responses (без `choices[0]`, `function_call`, `logprobs`, и др.).
- [ ] `pytest` преминава без грешки след всички актуализации на тестовете.

### Проверки на поведението (проверете ръчно или чрез тестова среда)

- [ ] **Основно завършване**: непоточното `responses.create` връща непразен `output_text`.
- [ ] **Паритет на поточното предаване**: ако оригиналният код е използвал поточно предаване, мигрираният код предава поточно и генерира `response.output_text.delta` събития с непразни делти.
- [ ] **Структуриран изход**: ако се използва `text.format` с `json_schema`, `json.loads(resp.output_text)` успява и съответства на схемата.
- [ ] **Цикъл на извикване на инструменти**: ако се използват инструменти, моделът извиква инструменти, приложението ги изпълнява и последващата заявка връща окончателен `output_text` (без безкраен цикъл).
- [ ] **Паритет на асинхронната обработка**: ако е използвано `AsyncAzureOpenAI` , `AsyncOpenAI` еквивалентното работи с `await`.
- [ ] **Честота на грешките**: няма нови грешки 400 или/401/404 в сравнение с базовото ниво преди миграцията.

### Резултати

- Обобщението включва редактираните файлове, преди/и след миграцията — броя на остарелите места за извикване, както и следващите стъпки.
- Промените са само редакции в работното дърво (без комити).

---

## Изисквания към версията на SDK

| Пакет | Минимална версия |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | Най-нова (за удостоверяване чрез EntraID) |

---

## Справочни материали

- [Справочен лист — всички фрагменти от код](./references/cheat-sheet.md)
- [Миграция на тестове — мокове, моментни снимки, проверки](./references/test-migration.md)
- [Отстраняване на неизправности — грешки, таблица на рисковете, особености](./references/troubleshooting.md)
- [detect_legacy.py — автоматизиран скенер](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Стартов комплект за Azure OpenAI](https://aka.ms/openai/start)
- [Документация за Azure OpenAI Responses API](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Жизнен цикъл на версиите на Azure OpenAI API](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [Справочник за OpenAI Responses API](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->