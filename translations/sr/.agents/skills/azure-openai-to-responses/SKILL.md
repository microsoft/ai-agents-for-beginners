---
name: azure-openai-to-responses
license: MIT
---
# Миграција Python апликација са Azure OpenAI Chat Completions на Responses API

> **ЗВАНИЧНЕ СМЕРНИЦЕ — ТАЧНО ИХ ПРАТИТЕ**
>
> Ова вештина служи за миграцију Python кодних база које користе Azure OpenAI Chat Completions
> на обједињени Responses API. Прецизно пратите ова упутства.
> Не импровизујте са мапирањем параметара нити измишљајте облике API-ја.

---

## Покретачи

Активирајте ову вештину када корисник жели да:
- Мигрира Python апликацију са Azure OpenAI Chat Completions на Responses API
- Надогради коришћење Python OpenAI SDK-а на најновији облик API-ја за Azure OpenAI
- Припреми Python код за GPT-5 или новије моделе који на Azure-у захтевају Responses
- Пређе са `AzureOpenAI`/`AsyncAzureOpenAI` на стандардни `OpenAI`/`AsyncOpenAI` клијент са крајњом тачком v1
- Отклони упозорења о застарелости у вези са `AzureOpenAI` конструкторима или `api_version`

---

## ⚠️ Компатибилност модела — ПРВО ПРОВЕРИТЕ

> **Пре миграције проверите да ли ваша Azure OpenAI имплементација подржава Responses API.**

### 1. Тестирајте имплементацију (најбржи начин)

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

> **Напомена**: `max_output_tokens` има **минимум 16** у Azure OpenAI. Вредности мање од 16 доводе до грешке 400. За тестове користите 50 или више.

Ако ово врати 404, модел имплементације још не подржава Responses — проверите референцу испод или поново поставите подржани модел.

### 2. Проверите доступне моделе у свом региону (препоручено)

Покрените уграђени алат за проверу компатибилности модела да бисте видели шта је доступно са подршком за Responses API у вашем региону:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

Ово уживо упитује Azure ARM и приказује матрицу компатибилности — који модели подржавају Responses, структурисани излаз, алате итд. Користите `--filter gpt-5.1,gpt-5.2` да бисте сузили резултате или `--json` за скриптовање.

### 3. Потпуна референца подршке за моделе

- **Упит уживо**: `python migrate.py models` (погледајте изнад — специфично за регион и увек ажурно)
- **Преглед доступности**: [Табела сажетка модела и регионална доступност](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **Брзи почетак и смернице**: **https://aka.ms/openai/start**

### ⚠️ Ограничења старијих модела

> **УПОЗОРЕЊЕ**: Старији модели (они који су претходили `gpt-4.1`) можда не подржавају у потпуности све функције Responses API-ја.
>
> Позната ограничења старијих модела:
> - **`reasoning` параметар**: Није подржан код многих модела без резоновања. Мигрирајте га само `reasoning` ако је већ био присутан у изворном коду.
> - **`seed` параметар**: Уопште није подржан у Responses API-ју — уклоните га из свих захтева.
> - **Структурисани излаз преко `text.format`**: Старији модели можда не примењују поуздано `strict: true` JSON шеме.
> - **Оркестрација алата**: GPT-5+ оркестрира позиве алата као део интерног резоновања. Старији модели у Responses API-ју и даље раде, али немају ову дубоку интеграцију.
> - **Ограничења температуре**: При миграцији на `gpt-5`, temperature мора бити изостављен или постављен на `1`. За старије моделе нема таквог ограничења.

### O-серија модела за резоновање (o1, o3-mini, o3, o4-mini)

Модели O-серије имају посебна ограничења параметара. При миграцији апликација које циљају моделе O-серије:

- **`temperature`**: Мора бити `1` (или изостављен). Модели O-серије не прихватају друге вредности.
- **`max_completion_tokens` → `max_output_tokens`**: Апликације које користе Azure-специфични параметар `max_completion_tokens` морају да пређу на `max_output_tokens`. Поставите високе вредности (4096+) јер се токени за резоновање рачунају у ограничење.
- **`reasoning_effort`**: Ако апликација користи `reasoning_effort` (ниску/средњу/високу), задржите је — Responses API подржава овај параметар за моделе O-серије.
- **Понашање стримовања**: Модели O-серије могу да задрже излаз у баферу док се резоновање не заврши, па тек онда емитују догађаје делте текста. Стримовање и даље функционише, али први `response.output_text.delta` може стићи са већим кашњењем него код GPT модела.
- **`top_p`**: Није подржано у моделима O-серије — уклоните ако постоји.
- **Коришћење алата**: Модели O-серије подржавају алате преко Responses API-ја исто као GPT модели, али квалитет оркестрације позива алата варира од модела до модела.

**Поступак — проактивно обавештавање о моделу**: Током фазе скенирања проверите који модел апликација циља (називи имплементација, променљиве окружења, конфигурација). Ако је модел старији од `gpt-4.1` (није gpt-4.1+), проактивно обавестите корисника:
- Миграција ће функционисати за основни текст, ћаскање, стримовање и алате на њиховом тренутном моделу.
- Новији модели (`gpt-5.1`, `gpt-5.2`) нуде бољу оркестрацију алата, примену структурисаног излаза, резоновање и доступност у више региона.
- Требало би да размотре надоградњу своје имплементације када буду спремни — то не спречава миграцију.

Не блокирајте нити одбијајте миграцију на основу верзије модела. Обавештење је информативно.

### GitHub Models НЕ подржава Responses API

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) не подржава Responses API.**

Ако кодна база има путању кода за GitHub Models (потражите `base_url` који упућује на `models.github.ai` или `models.inference.ai.azure.com`), **потпуно га уклоните** током миграције. Responses API захтева Azure OpenAI, OpenAI или компатибилну локалну крајњу тачку (нпр. Ollama са подршком за Responses).

Поступак током скенирања:
- Означите све путање кода за GitHub Models ради уклањања.

---

## Миграција оквира

Многе апликације користе оквире вишег нивоа засноване на OpenAI-ју. При њиховој миграцији мења се сопствени API оквира — не само основни OpenAI позиви.

### Microsoft Agent Framework (MAF)

**Прво проверите верзију MAF-а** — миграција зависи од тога да ли користите MAF 1.0.0+ или бета верзију пре 1.0.0/rc.

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **већ користи Responses API** — миграција није потребна. Ако кодна база користи застарели `OpenAIChatCompletionClient` (који користи `chat.completions.create`), замените га са `OpenAIChatClient`.

| Пре | После |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

Да бисте проверили верзију: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF пре 1.0.0 (бета/rc издања)

У MAF-у пре 1.0.0, `OpenAIChatClient` користио је Chat Completions. Надоградите на `agent-framework-openai>=1.0.0` где `OpenAIChatClient` подразумевано користи Responses API.

Нису потребне друге измене — `Agent` и API-ји алата остају исти.

### LangChain (`langchain-openai`)

Додајте `use_responses_api=True` у `ChatOpenAI()`. Такође ажурирајте приступ одговору са `.content` на `.text`.

| Пре | После |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

За потпуне примере кода пре и/после погледајте [cheat-sheet.md](./references/cheat-sheet.md).

---

## Смернице за миграцију фронтенда

> **Responses API је ствар сервера.** Мигрирајте Python позадински део; HTTP уговор фронтенда треба да остане непромењен, осим ако је ваш позадински део само танки посреднички слој — у том случају размислите о усвајању облика захтева Responses да бисте уклонили слој за превођење. Ако фронтенд директно позива OpenAI помоћу кључа на страни клијента, прво преместите те позиве на позадински део.

### `@microsoft/ai-chat-protocol` застарелости

Пакет `@microsoft/ai-chat-protocol` npm је застарео и треба га заменити са [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream). Ако наиђете на њега у фронтенду:

1. Замените CDN ознаку script:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. Уклоните `AIChatProtocolClient` инстанцирање (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. Замените `client.getStreamedCompletion(messages)` директним `fetch()` позивом крајње тачке позадинског дела за стримовање.
4. Замените `for await (const response of result)` са `for await (const chunk of readNDJSONStream(response.body))`.
5. Ажурирајте приступ својствима са `response.delta.content` / `response.error` на `chunk.delta.content` / `chunk.error`.

---

## Циљеви

- Наведите сва места у Python коду која позивају Chat Completions или застарели Completions преко Azure OpenAI.
- Предложите план миграције и редослед корака за Python кодну базу.
- Примените безбедне, минималне измене за прелазак на Responses API.
- Ажурирајте позиваоце тако да користе шему излаза Responses; без омотача за повратну компатибилност.
- Покрените тестове/и линтере; отклоните ситне проблеме настале услед миграције.
- Припремите мале измене које се лако прегледају и завршни сажетак са разликама (не правите commit).

---

## Ограничења

- Мењајте само датотеке унутар Git радног простора. Никада не уписујте ван њега.
- Не задржавајте заобилазна решења за повратну компатибилност; мигрирајте код на нови облик API-ја.
- Не остављајте застареле/коментаре о преласку нити резервне датотеке.
- Сачувајте семантику стримовања ако се претходно користила; у супротном користите режим без стримовања.
- Затражите одобрење пре покретања команди или мрежних позива ако је укључен режим одобравања.
- Не покрећите `git add`/`git commit`/`git push`; унесите само измене у радно стабло.

---

## Корак 0: Миграција Azure OpenAI клијента (Предуслов)

Ако кодна база користи `AzureOpenAI` или `AsyncAzureOpenAI` конструкторе, прво пређите на стандардне `OpenAI` / `AsyncOpenAI` конструкторе. Конструктори специфични за Azure су застарели у `openai>=1.108.1`.

### Зашто путања API-ја v1?

Нова `/openai/v1` крајња тачка користи стандардни `OpenAI()` клијент уместо `AzureOpenAI()`, не захтева параметар `api_version` и функционише исто за OpenAI и Azure OpenAI. Исти код клијента остаје применљив и убудуће — управљање верзијама није потребно.

### Кључне измене

| Пре | После |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | Уклоните у потпуности |

### Контролна листа за чишћење

- Уклоните `api_version` аргумент из конструкције клијента.
- Уклоните `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` променљиве окружења из `.env`, поставки апликације и Bicep/инфраструктурних датотека.
- Преименујте `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` у `.env`, поставкама апликације, Bicep/инфраструктури и тестним подацима (стандардна конвенција Azure Identity SDK-а).
- Проверите да ли `openai>=1.108.1` у `requirements.txt` или `pyproject.toml`.

### Миграција променљивих окружења

| Стара променљива окружења | Радња | Напомене |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **Уклоните** | Није `api_version` потребно са крајњом тачком v1 |
| `AZURE_OPENAI_API_VERSION` | **Уклоните** | Исто као изнад |
| `AZURE_OPENAI_CLIENT_ID` | **Преименујте** → `AZURE_CLIENT_ID` | Стандардна конвенција Azure Identity SDK-а за `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **Задржите** | И даље је потребно за `base_url` конструкцију |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **Задржите** | Користи се као параметар `model` у `responses.create` |
| `AZURE_OPENAI_API_KEY` | **Задржите** | Користи се као `api_key` за аутентификацију помоћу кључа |

Примере кода за подешавање клијента (синхроног, асинхроног, EntraID, API кључа, више закупаца), погледајте [cheat-sheet.md](./references/cheat-sheet.md).

---

## Корак 1: Откривање места са застарелим позивима

Покрените скрипту [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) да бисте пронашли сва места позива која треба мигрирати:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

Или ручно извршите ове претраге — свако подударање је циљ миграције:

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

### Хеуристике (откривање и преписивање)

- **Клијент Chat Completions**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Azure конструктори клијента**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **Алати**: претворите дефиниције алата за позивање функција из угнежђеног формата (`{"type": "function", "function": {"name": ...}}`) у равни формат Responses (`{"type": "function", "name": ...}`); користите `tool_choice`; резултате алата вратите као ставке `{"type": "function_call_output", "call_id": ..., "output": ...}` ставке (не `{"role": "tool", ...}`).
- **Кружни токови алата**: када модел врати позиве функција, додајте `response.output` ставке у разговор (не ручни `{"role": "assistant", "tool_calls": [...]}` dict), а затим додајте `function_call_output` ставке за сваки резултат.
- **Примери алата са неколико примера**: ако разговор садржи хардкодиране примере позива алата, претворите их у `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` ставке. ИД-ови морају да почињу са `fc_`.
- **`pydantic_function_tool()`**: овај помоћни програм и даље генерише стари угнежђени формат и **није компатибилан** са `responses.create()`. Замените га ручним дефиницијама алата или омотачем који их претвара у равну структуру.
- **Више потеза**: одржавајте историју разговора у апликацији; прослеђујте претходне потезе преко `input` ставки.
- **Форматирање**: замените највиши ниво Chat-а `response_format` са `text.format` у Responses-у. Канонски облик: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **Ставке садржаја**: замените Chat `content[].type: "text"` са Responses-ом `content[].type: "input_text"` за корисничке/и системске потезе.
- **Ставке садржаја слика**: замените Chat `content[].type: "image_url"` са Responses-ом `content[].type: "input_image"`. Поље `image_url` се мења из угнежђеног објекта `{"url": "..."}` у равни стринг. Погледајте варалицу за примере пре/и после.
- **Напор расуђивања**: **мигрирајте само `reasoning` ако већ постоји у изворном коду**.
- **Обрада грешака филтера садржаја**: структура тела грешке је промењена. Chat Completions је користио `error.body["innererror"]["content_filter_result"]` (једнину); Responses API користи `error.body["content_filters"][0]["content_filter_results"]` (множину, унутар низа). Код који приступа `innererror` изазваће `KeyError`. Промените га да користи нову путању.
- **Директни HTTP позиви**: ако апликација директно позива Azure OpenAI REST API (преко `requests`, `httpx`, итд.) користећи `/openai/deployments/{name}/chat/completions?api-version=...`, промените у `/openai/v1/responses`. Тело захтева се мења: `messages` → `input`, додајте `max_output_tokens` и `store: false`, уклоните `api-version` параметар упита. Тело одговора се мења: `choices[0].message.content` → `output[0].content[0].text` (напомена: `output_text` је помоћно својство SDK-а које није присутно у сировом REST JSON-у).

---

## 2. корак: примените миграцију

### Напомене о миграцији (Chat Completions → Responses)

- **Зашто мигрирати**: Responses је обједињени API за текст, алате и стримовање; Chat Completions је застарео. За GPT-5 је Responses неопходан за најбоље перформансе.
- **HTTP**: Azure крајња тачка се мења са `/openai/deployments/{name}/chat/completions` на `/openai/v1/responses`.
- **Поља**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` остаје непромењено.
- **Форматирање**: `response_format` → `text.format` са исправним објектом.
- **Ставке садржаја**: Замените Chat `content[].type: "text"` са Responses-ом `content[].type: "input_text"` за системске/и корисничке потезе.
- **Ставке садржаја слика**: Замените Chat `content[].type: "image_url"` са Responses-ом `content[].type: "input_image"`. Претворите поље `image_url` из `{"image_url": {"url": "..."}}` у `{"image_url": "..."}` (обичан стринг — или HTTPS URL или `data:image/...;base64,...` URI података).

### Референца за мапирање параметара

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (низ ставки) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (објекат) |
| `temperature` | `temperature` (непромењено) |
| `stop` | `stop` (непромењено) |
| `frequency_penalty` | `frequency_penalty` (непромењено) |
| `presence_penalty` | `presence_penalty` (непромењено) |
| `tools` / позивање функција | `tools` (непромењено) |
| `seed` | **Уклоните** (није подржано) |
| `store` | `store` (постављено на `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (раван стринг) |

За комплетне примере кода пре/и после, погледајте [cheat-sheet.md](./references/cheat-sheet.md).

За миграцију тестне инфраструктуре (мокови, снимци, провере), погледајте [test-migration.md](./references/test-migration.md).

За решавање проблема са грешкама и уобичајеним замкама погледајте [troubleshooting.md](./references/troubleshooting.md).

---

## Задржавање података и стање

- Поставите `store: false` у свим захтевима Responses API-ја.
- Не ослањајте се на ИД-ове претходних порука нити на контекст сачуван на серверу; управљајте стањем на клијентској страни и сведите метаподатке на минимум.

---

## Критеријуми прихватања

### Провере на нивоу кода (све морају да прођу)

- [ ] Нула подударања за `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` у мигрираним датотекама.
- [ ] Нула подударања за `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — сви конструктори користе `OpenAI`/`AsyncOpenAI` са крајњом тачком v1.
- [ ] Нула подударања за `rg "models\.github\.ai|models\.inference\.ai\.azure"` — уклоњене су путање кода за GitHub Models.
- [ ] Нула подударања за `rg "OpenAIChatCompletionClient"` — код који користи MAF 1.0.0+ користи `OpenAIChatClient` (који користи Responses API). За верзије пре 1.0.0 надоградите на `agent-framework-openai>=1.0.0`.
- [ ] Сви `ChatOpenAI(...)` позиви укључују `use_responses_api=True`.
- [ ] Нула подударања за `rg "choices\[0\]"` — приступ свим одговорима користи `resp.output_text` или шему излаза Responses API-ја.
- [ ] Нема `response_format` на највишем нивоу; сав структурисани излаз користи `text={"format": {...}}`.
- [ ] `openai>=1.108.1` и `azure-identity` у `requirements.txt` или `pyproject.toml`; зависности су поново инсталиране.
- [ ] `store=False` постављено при сваком `responses.create` позиву.
- [ ] Нема `api_version` у конструкцији клијента; `AZURE_OPENAI_API_VERSION` уклоњено из датотека окружења и инфраструктуре.

### Провере тестне инфраструктуре (све морају да прођу)

- [ ] Нула подударања за `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] Нула подударања за `rg "_azure_ad_token_provider" tests/` — провере су ажуриране тако да проверавају `isinstance(client, AsyncOpenAI)` или `base_url`.
- [ ] Нула подударања за `rg "prompt_filter_results|content_filter_results" tests/` — уклоњени су Azure-специфични мокови филтера.
- [ ] Мок фикстуре користе `kwargs.get("input")` а не `kwargs.get("messages")`.
- [ ] Снимци / златне датотеке су ажуриране тако да одговарају облику стримовања Responses API-ја (нема `choices[0]`, `function_call`, `logprobs`, итд.).
- [ ] `pytest` пролази без грешака након свих ажурирања тестова.

### Провере понашања (проверите ручно или помоћу тестног окружења)

- [ ] **Основни довршетак**: без стримовања `responses.create` враћа непразан `output_text`.
- [ ] **Усклађеност стримовања**: ако је изворни код користио стримовање, мигрирани код стримује и генерише `response.output_text.delta` догађаје са непразним деловима.
- [ ] **Структурисани излаз**: ако се користи `text.format` са `json_schema`, `json.loads(resp.output_text)` успешно се извршава и одговара шеми.
- [ ] **Циклус позива алата**: ако се користе алати, модел упућује позиве алата, апликација их извршава, а наредни захтев враћа коначни `output_text` (нема бесконачне петље).
- [ ] **Усклађеност асинхроног рада**: ако је коришћен `AsyncAzureOpenAI` , `AsyncOpenAI` еквивалентно функционише са `await`.
- [ ] **Стопа грешака**: нема нових грешака 400/401/или 404 у поређењу са основном вредношћу пре миграције.

### Резултати

- Сажетак садржи измењене датотеке, број појављивања старих позивних места пре/и после, као и наредне кораке.
- Измене су само у радном стаблу (без урезивања измена).

---

## Захтеви за верзије SDK-а

| Пакет | Најмања верзија |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | Најновија (за EntraID аутентификацију) |

---

## Референце

- [Варалица — сви исечци кода](./references/cheat-sheet.md)
- [Миграција тестова — мокови, снимци, провере](./references/test-migration.md)
- [Решавање проблема — грешке, табела ризика, уобичајене замке](./references/troubleshooting.md)
- [detect_legacy.py — аутоматизовани скенер](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Почетни комплет за Azure OpenAI](https://aka.ms/openai/start)
- [Документација за Azure OpenAI Responses API](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Животни циклус верзија Azure OpenAI API-ја](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [Референца за OpenAI Responses API](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->