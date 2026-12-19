# Решавање проблема, табела ризика и замке

## Решавање грешака 400

| Грешка | Исправка |
|-------|-----|
| `missing_required_parameter: tools[0].name` | Дефиниција алата користи стари угнежђени формат Chat Completions | Спљоштите из `{"type": "function", "function": {"name": ...}}` у `{"type": "function", "name": ..., "parameters": ...}` — име, опис и параметри иду на највиши ниво |
| `unknown_parameter: input[N].tool_calls` | Резултати алата у више потеза користе стари формат Chat Completions | Замените `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` са `response.output` ставкама + `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` недостаје алат `required` низу | Када `strict: true`сва својства морају бити наведена у `required` и `additionalProperties: false` морају бити подешена |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` недостаје алат `additionalProperties: false` | Додајте `"additionalProperties": false` објекту параметара |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | Примера из неколико корака function_call ID има погрешан префикс | ID-ови позива функција морају да почињу са `fc_` (нпр. `fc_example1`), а не са `call_` |
| `missing_required_parameter: text.format.name` | Додајте `"name"` кључ у речник формата (нпр. `"name": "Output"`) |
| `invalid_type: text.format` | Проверите да ли је `text.format` речник са кључевима `type`, `name`, `strict`, `schema` — а не стринг |
| `invalid input content type` | Користите `input_text`/`output_text` типове садржаја уместо типова Chat `text` |
| `invalid input content type` (слика) | Садржај слике и даље користи `"type": "image_url"` | Промените у `"type": "input_image"` |
| `Expected object, got string` на `image_url` | `image_url` је и даље угнежђени објекат `{"url": "..."}` | Спљоштите у обичан стринг: `"image_url": "https://..."` или `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` за `max_output_tokens` | Минимум је **16** на Azure OpenAI. Користите 50+ за тестове, а 1000+ за продукцију. |
| `429 Too Many Requests` током стримовања | Ограничен је број захтева. Обмотајте стримовање у `try/except`, проследите JSON грешке интерфејсу и примените експоненцијално чекање/поновни покушај. |
| `KeyError: 'innererror'` при грешци филтера садржаја | Структура тела грешке филтера садржаја промењена је у Responses API-ју | Chat Completions је користио `error.body["innererror"]["content_filter_result"]`; Responses API користи `error.body["content_filters"][0]["content_filter_results"]` (множину, унутар низа). Измените сав `innererror` приступ. |

---

## Табела ризика при миграцији

| Симптом | Вероватна грешка | Исправка |
|---------|---------------|-----|
| Празан `output_text` / скраћен одговор | `max_output_tokens` прениско за моделе за резоновање | Подесите на `max_output_tokens=1000` или више — токени за резоновање урачунавају се у ограничење |
| `400 invalid_type: text.format` | Прослеђен је `response_format` стринг уместо `text.format` речника | Користите `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` на `/openai/v1/responses` | Погрешан `base_url` — недостаје суфикс `/openai/v1/` суфикс | Проверите да ли је `base_url=f"{endpoint}/openai/v1/"` (са косом цртом на крају) |
| `401 Unauthorized` након преласка на `OpenAI()` | `api_key` није подешен или добављач токена није правилно прослеђен | За EntraID: `api_key=token_provider` (позивљиву функцију). За API кључ: `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| Модел враћа `deployment not found` | `model` параметар се не поклапа са именом Azure примене | Користите `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — то је име примене, а не име модела |
| `json.loads(resp.output_text)` изазива `JSONDecodeError` | Шема није примењена или модел не подржава строги JSON | Проверите да ли је `"strict": True` у шеми и проверите да ли модел подржава структурирани излаз |
| Стримовање не даје `delta` догађаје | Проверавате погрешан тип догађаја | Филтрирајте по `event.type == "response.output_text.delta"`, а не по типу из Chat-а `chat.completion.chunk` |
| `400` грешка при уносу слике након миграције | Тип садржаја слике није ажуриран | Промените `"type": "image_url"` → `"type": "input_image"` и спљоштите `"image_url": {"url": "..."}` → `"image_url": "..."` (обичан стринг) |
| Позиви алата се врте у бесконачној петљи | Недостаје резултат алата у накнадном захтеву `input` | Након извршавања алата додајте ставку `{"type": "function_call_output", "call_id": ..., "output": ...}` у `input` следећем захтеву |
| `temperature` грешка са GPT-5 или моделима o-series | Изричита вредност `temperature` различита од 1 | Уклоните `temperature` или поставите на `1` за моделе GPT-5 и o-series (o1, o3-mini, o3, o4-mini) |
| `top_p` грешка са моделима o-series | `top_p` није подржано | Уклоните `top_p` при коришћењу модела o-series |
| `max_completion_tokens` није препознато | Коришћење параметра специфичног за Azure | Замените `max_completion_tokens` са `max_output_tokens`. Поставите на 4096+ за o-series (токени за резоновање урачунавају се у ограничење). |
| Празан/скраћен излаз модела o-series | `max_output_tokens` прениско | Модели o-series интерно користе токене за резоновање. Поставите на `max_output_tokens=4096` или више — не 500–1000. |
| `400 integer_below_min_value` за `max_output_tokens` | Вредност мања од 16 | Azure OpenAI захтева најмање `max_output_tokens >= 16`. Користите 50+ за брзе тестове, а 1000+ за продукцију. |
| `429 Too Many Requests` усред стрима | Azure OpenAI ограничава број захтева | Стрим се прекида без упозорења ако се грешке не обраде. Увек обмотајте `async for event in await coroutine:` у `try/except` и проследите `{"error": str(e)}` интерфејсу. |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | Погрешан закупац или нисте пријављени | Проследите `tenant_id=os.getenv("AZURE_TENANT_ID")` изричито. Покрените `azd auth login --tenant <tenant-id>` локално. |
| `404 Not Found` коришћење GitHub Models-а (`models.github.ai`) | GitHub Models не подржава Responses API | У потпуности уклоните путању кода за GitHub Models. Користите Azure OpenAI, OpenAI или компатибилну локалну крајњу тачку (нпр. Ollama са подршком за Responses). |
| MAF `OpenAIChatCompletionClient` и даље користи Chat Completions | Коришћење застарелог MAF клијента у верзији 1.0.0+ | У MAF-у 1.0.0+, `OpenAIChatClient` подразумевано користи Responses API. Замените `OpenAIChatCompletionClient` са `OpenAIChatClient`. За верзије старије од 1.0.0, надоградите на `agent-framework-openai>=1.0.0`. |
| LangChain агент враћа празан резултат или не успева при позивима алата | `ChatOpenAI` не користи Responses API | Додајте `use_responses_api=True` у `ChatOpenAI(...)`. Такође промените `.content` → `.text` у порукама одговора. |
| `KeyError: 'innererror'` у обрађивачу грешака филтера садржаја | Структура тела грешке промењена је у Responses API-ју | Измените `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`. Обмотач `innererror` више не постоји; детаљи филтера садржаја сада су у низу највишег нивоа `content_filters` са `content_filter_results` (у множини) унутар сваке ставке. |
| Необрађени HTTP позив ка `/openai/deployments/.../chat/completions` враћа 404 | Стара REST крајња тачка Chat Completions | Измените URL у `/openai/v1/responses`. Измените тело захтева: `messages` → `input`, додајте `max_output_tokens` + `store: false`, уклоните `api-version` параметар упита. Измените обраду одговора: `choices[0].message.content` → `output[0].content[0].text` (напомена: `output_text` је помоћно својство SDK-а и не постоји у необрађеном REST JSON-у). |

---

## Замке

1. Ако сте раније користили Chat Completions за стање разговора, сами изричито управљајте стањем помоћу Responses-а.
2. Дајте предност `max_output_tokens` у односу на застарели `max_tokens`.
3. При миграцији на `gpt-5`проверите да `temperature` није наведен или је постављен на `1`.
4. Замените Chat `content[].type: "text"` са Responses `content[].type: "input_text"` за кориснички/и системски унос.
5. За `text.format`обезбедите одговарајући речник (нпр. `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`), а не обичан стринг.
6. Параметар `seed` није подржан у Responses-у; уклоните га из захтева.
7. **Резоновање**: Укључите `reasoning` само ако га је оригинални код већ користио. Немојте додавати `reasoning` у API позиве који га раније нису имали — многи модели без резоновања не подржавају овај параметар.
8. **`max_output_tokens` величина**: За моделе за резоновање (GPT-5-mini, GPT-5, o-series), користите `max_output_tokens=4096` или више — не 50–1000. Модел интерно користи токене за резоновање пре генерисања видљивог излаза; прениска ограничења доводе до скраћених или празних одговора.
9. **Модели o-series `max_completion_tokens`**: Ако је оригинални код користио `max_completion_tokens` (специфично за Azure код модела o-series), замените га са `max_output_tokens`. Responses API не прихвата `max_completion_tokens`.
10. **Модели o-series `reasoning_effort`**: Ако оригинални код користи `reasoning_effort` (ниско/средње/високо), у позиву Responses API-ја замените то са `reasoning={"effort": "<value>"}` .
11. **Кашњење при стримовању са моделима o-series**: Модели o-series обављају интерно резоновање пре генерисања излаза. При стримовању очекујте дуже кашњење пре првог `response.output_text.delta` догађаја. То је нормално — модел резонује, није заглављен.
9. **`_azure_ad_token_provider` више не постоји**: `AsyncOpenAI` / `OpenAI` немају атрибут `_azure_ad_token_provider` . Тестови или код који приступају овом атрибуту неће успети са грешком `AttributeError`. Добављач токена се прослеђује као `api_key` и не може да се прегледа на клијентском објекту.
10. **Снимци стања / златне датотеке**: Ако пакет тестова користи тестирање снимцима стања, **све** датотеке снимака стања које садрже облике стримовања из Chat Completions-а (`choices[0]`, `content_filter_results`, `function_call`, итд.) морају се ажурирати тако да одговарају новом облику Responses-а. Ово је лако превидети и доводи до пада провере тврдњи над снимцима стања.
11. **Путања за monkeypatch мока**: Циљ monkeypatch-а мења се са `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (или `Responses.create` за синхрони позив). Коришћење старе путање не ради ништа без упозорења — мок неће пресрести позив, па ће тестови слати захтеве стварном API-ју или пасти.
12. **`input` не `messages`**: Функције мока морају да читају `kwargs.get("input")` а не `kwargs.get("messages")`. Responses API користи `input` за историју разговора.
13. **Именовање променљивих окружења**: Azure Identity SDK користи `AZURE_CLIENT_ID` (а не `AZURE_OPENAI_CLIENT_ID`) за `ManagedIdentityCredential(client_id=...)`. Преименујте у тестовима, `.env` датотекама, поставкама апликације и Bicep/инфраструктури.
14. **`max_output_tokens` минимум је 16**: Azure OpenAI одбија вредности мање од 16 уз грешку `400 integer_below_min_value`. Користите `50` за брзе тестове, `1000`+ за продукцију. Стари `max_tokens` није имао такво ограничење.
15. **`tenant_id` за `AzureDeveloperCliCredential`**: Када је Azure OpenAI ресурс у другом закупцу, **морате** га проследити `tenant_id` изричито — `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`. Без тога, акредитиви неприметно користе погрешног закупца и враћају `401`.
16. **Ограничења броја захтева другачије се испољавају при стримовању**: Код Chat Completions-а, грешка 429 обично спречава покретање стрима. При стримовању Responses API-ја, грешка 429 може да се јави **усред стрима** — асинхрони итератор изазива изузетак. Увек обмотајте петљу стримовања у `try/except` и проследите JSON ред са грешком како би интерфејс могао правилно да је обради.
17. **Обрада грешака стримовања је обавезна за веб-апликације**: Образац `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` је кључан. Без њега, SSE/ток JSONL-а се нечујно прекида при било којој грешци на страни сервера, а интерфејс остаје да чека.
18. **Дефиниције алата морају користити спљоштени формат**: Responses API очекује `{"type": "function", "name": ..., "parameters": ...}` — не угнежђени формат Chat Completions-а `{"type": "function", "function": {"name": ..., "parameters": ...}}`. Ово је најчешћа грешка при миграцији кода који позива функције.
19. **`pydantic_function_tool()` није компатибилан**: Помоћна функција `openai.pydantic_function_tool()` и даље генерише стари угнежђени формат. Немојте је користити са `responses.create()`. Ручно дефинишите шеме алата или спљоштите излаз.
20. **Резултати алата користе `function_call_output`, а не `role: tool`**: Након извршавања алата, додајте `{"type": "function_call_output", "call_id": ..., "output": ...}` — а не `{"role": "tool", "tool_call_id": ..., "content": ...}`За захтев асистента за коришћење алата користите `messages.extend(response.output)` — а не ручни `{"role": "assistant", "tool_calls": [...]}` речник.
21. **`strict: true` захтева `required` + `additionalProperties: false`**: Када користите `strict: true` за алат, свако својство мора бити наведено у `required` низу, а `additionalProperties` мора бити `false`. Недостатак било чега од тога доводи до грешке 400.
22. **ИД-ови позива функција имају одређене префиксе**: Када наводите few-shot `function_call` ставке у `input`поље `id` мора да почиње са `fc_` а поље `call_id` мора да почиње са `call_` (нпр. `"id": "fc_example1", "call_id": "call_example1"`). Коришћење старог префикса Chat Completions за `call_` је одбијено. `id` није подржано.
23. **GitHub Models не подржава Responses API**: Ако апликација има путању кода за GitHub Models (`base_url` која упућује на `models.github.ai` или `models.inference.ai.azure.com`), уклоните је у потпуности. Не постоји пут за миграцију — пређите на Azure OpenAI, OpenAI или компатибилну локалну крајњу тачку.
24. **Структура тела грешке филтера садржаја је промењена**: Грешке Chat Completions користиле су `error.body["innererror"]["content_filter_result"]` (једнину). Грешке Responses API-ја користе `error.body["content_filters"][0]["content_filter_results"]` (множину, унутар низа). Кључ `innererror` више не постоји. Код који му директно приступа `innererror` изазваће грешку `KeyError` у време извршавања — ово је лако превидети током миграције јер се појављује само када се филтер садржаја заиста активира. Током миграције обавезно претражите `innererror` .
25. **За сирове HTTP позиве потребно је преписати URL и тело захтева**: Апликације које директно позивају Azure OpenAI REST (путем `requests`, `httpx`, `aiohttp`) користећи `/openai/deployments/{name}/chat/completions?api-version=...` морају да пређу на `/openai/v1/responses`користи `input` уместо `messages`захтева `max_output_tokens` и `store`параметар упита се изоставља. Текст тела одговора налази се у `api-version` а не `output[0].content[0].text` — **а не** `output_text`, што је својство погодности SDK-ја које није присутно у сировом JSON-у REST одговора.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->