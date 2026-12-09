# Дневник измена

Све значајне измене курса **AI Agents for Beginners** документоване су у овој датотеци.

## [Објављено] — 2026-12-07

### Додато

- **Упутства за пријављивање на Azure помоћу личног налога** у [Подешавању курса](./00-course-setup/README.md), укључујући избор закупца, опционално фиксирање закупца, приступ пројекту Foundry, проверу подешавања и решавање проблема са потврдом идентитета.
- **Примери покретљивих агената за упите Foundry и окружења Copilot** у Лекцији 02, уз упутства за поређење агената заснованих на упитима, хостованих агената и других типова агената компаније Microsoft.
- **Опционалне удаљене A2A зависности** у [Лекцији 11](./11-agentic-protocols/README.md), издвојене из подразумеване инсталације курса јер њена бележница тока рада приказује сарадњу унутар процеса.
- **Исправљен је пример истовременог планирања путовања у Лекцији 08** тако да планер ради независно, сваки стримовани одговор буде означен ID-ом извршиоца, а водич одговара графу раздвајања тока у бележници и објашњава када треба користити секвенцијалну зависност.

### Измењено

- **Освежен је преглед курса и упутства за учење** у главном README-у и [Водичу за учење](./STUDY_GUIDE.md), уз појашњење путева за Foundry, Azure OpenAI директно и локалне добављаче, као и везе до предуслова за лекције.
- **Стандардизована је потврда идентитета за бележнице Python Agent Framework-а засноване на Foundry-у** помоћу акредитива Azure CLI-ја са опционалним циљаним избором закупца и проверљивим предусловима са конкретним упутствима. Укључена су подешавања Azure-а нити акредитиви за активно окружење.
- **Ажурирани су подразумевани фиксни бројеви верзија зависности SDK-а** и засебно су документовани опционални A2A адаптер и SDK у `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **MCP сервер Лекције 11 је мигриран на MCP SDK 2.x `MCPServer` API**, директни клијент је освежен за `streamable_http_client`, а скуп зависности MCP 1.x демонстрације Chainlit је изолован. Пример протокола приказује напредак и тражење података без застарелог узорковања које покреће сервер нити обавештења о евидентирању.
- **Исправљена су упутства за ауторизацију теста провере исправности** тако да се за идентитет радног оптерећења користи Foundry Agent Consumer уместо улоге Foundry User програмера.

### Провера ваљаности и ограничења

- Тренутни основни скуп зависности и изоловани скуп зависности за Chainlit успешно су разрешени помоћу `pip install --dry-run`; објављени индекси пакета потврдили су да су фиксне верзије Agent Framework-а, Azure-а и MCP-а актуелне.
- Шест тестова MCP складишта догађаја је прошло. Тест интеграције са повратном петљом на MCP SDK 2.3.0 излистао је алате, прихватио тражење података, покренуо сва три серверска алата и примио повратне позиве о напретку; граф истовременог планирања путовања такође је прошао на Agent Framework Core 1.26.0 користећи локалне тестне агенте.
- Ранија провера уживо обухватила је десет основних бележница Python Agent Framework-а и примере агената за упите и окружења из Лекције 02, при чему је прошло пет усмерених тестова потврде идентитета. То претходи тренутном освежавању зависности и не потврђује да све бележнице пролазе са тренутним фиксним верзијама.
- Опциони пар A2A пакета прошао је провере зависности и локално прављење клијента. Интероперабилност удаљеног A2A није тестирана.
- Пријављивање помоћу личног налога, извршавање хостованог Foundry-а, покретање бележница са Azure-ом, ток рада за повезивање са Bing-ом у Лекцији 08 и примена хостованог агента нису тестирани уживо; ток рада Лекције 08 испробан је са локалним тестним агентима.
- Нису додата подешавања пројеката нити акредитиви за активно окружење, а датотеке превода нису мењане.

## [Објављено] — 2026-12-02

### Додато

- **Преглед типова агената компаније Microsoft** у [Лекцији 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): табеле за поређење декларативних агената и агената прилагођених машинама Microsoft 365 Copilot, као и агената заснованих на упитима, гласовним упитима и хостованих агената Microsoft Foundry-а; упутства за извршно окружење Microsoft Copilot harness (преглед); водич за избор и три питања за проверу знања.
- **Унакрсне везе** из [Лекције 01](./01-intro-to-ai-agents/README.md), [Лекције 14](./14-microsoft-agent-framework/README.md) и [Лекције 16](./16-deploying-scalable-agents/README.md), као и везе до контекстног инжењеринга и меморије у Лекцијама 12 и 13.

### Измењено

- **Упутства о услузи у Лекцији 02** сада користе Microsoft Foundry Agent Service (раније Azure AI Agent Service), уклањају општу изјаву о јавном прегледу, разликују V2 скуп технологија курса од застарелих примера SDK-а за нити и извршавања, и садрже везе до актуелне документације.
- **Упутства о хостовању у Лекцији 16** сада разликују поседовање оркестрације у хостованом агенту од оркестрације којом управља Foundry у агенту заснованом на упитима. Преглед Microsoft Copilot harness-а се не препоручује за производна радна оптерећења.
- **Исправке засноване на актуелним изворима** обухватају препоруку Work IQ Dev Tools-а као пута за професионално кодирање у подржаним сценаријима декларативних агената Microsoft 365 и могућност у Copilot Studio-у да се направи агент који користи harness од агента са стандардним harness-ом.

### Напомене и позната ограничења

- Декларативни токови рада Foundry-а (преглед) повучени су из употребе **1. децембра 2026**; преглед упућује на оркестрацију засновану на коду у Microsoft Agent Framework-у и упутства за миграцију.
- Извори су проверени **2. децембра 2026**. Примери кода, бележнице, зависности и CI нису мењани. Преводе и преведене слике ће после спајања припремити Co-op Translator.

## [Објављено] — 2026-07-14

Ово издање прелази са два модела који су недавно означени као застарели, мигрира преостале бележнице лекција на стабилни Microsoft Agent Framework API и проверава ваљаност Python бележница у односу на активно окружење Microsoft Foundry-а.

### Измењено

- **Прелазак са застарелих модела (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** И `gpt-4.1` и `gpt-4.1-mini` сада су застарели (објављени датум повлачења је **14. октобар 2026**). Сва помињања у курсу (документација, `.env.example`, Python/.NET бележнице и примери) замењена су моделом `gpt-5-mini`, који није застарео. Пример рутирања модела у Лекцији 16 задржава поређење малог и великог модела помоћу `gpt-5-nano` (мали) и `gpt-5-mini` (велики). Датотеке трећих страна које су укључене у репозиторијум ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), историјски текст GitHub Models-а и напомене о могућностима вештине `azure-openai-to-responses` намерно су остављени непромењени.
- **Бележница за предају у Лекцији 14 мигрирана је на стабилни API.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) сада користи `agent_framework.orchestrations.HandoffBuilder` са `.with_start_agent(...)`, стримовање засновано на `HandoffAgentUserRequest.create_response(...)` и `event.type`, као и `FoundryChatClient` (замена за уклоњене симболе `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` из верзије пре 1.0).
- **Бележница за укључивање човека у процес у Лекцији 14 мигрирана је на стабилни API.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) сада паузира помоћу `ctx.request_info(...)` + `@response_handler` (замена за уклоњене `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), гради помоћу `WorkflowBuilder(start_executor=..., output_executors=[...])`, усмерава структурисани излаз кроз `default_options={"response_format": ...}` и користи програмирани одговор тако да се бележница покреће без надзора (без блокирајућег `input()`).
- **Конфигурација окружења** ([.env.example](../../.env.example)): имена примена модела пребачена су на `gpt-5-mini`; додати су `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (рутирање у Лекцији 16) и раније недостајући `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (browser-use у Лекцији 15).
- **Зависности** ([requirements.txt](../../requirements.txt)): `agent-framework`, `agent-framework-foundry` и `agent-framework-openai` фиксирани су на `~=1.10.0` како би скуп био усклађен и проверен (верзија 1.11.0 испоручује експерименталне измене које нарушавају компатибилност са површинама API-ја које ове лекције користе).

### Напомене и позната ограничења

- **Проверено у односу на активни Microsoft Foundry.** Python бележнице су извршене без графичког интерфејса помоћу `nbconvert` у пројекту Microsoft Foundry-а који користи `gpt-5-mini` (и `gpt-5-nano` за рутирање у Лекцији 16). У свом пројекту примените еквивалентне моделе који нису застарели; бележнице читају име примене из `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **За неке лекције су и даље потребни додатни ресурси.** За Лекцију 05 је потребан Azure AI Search; за ток рада заснован на Bing-у у Лекцији 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) потребни су Bing веза и хостовани алати Microsoft Foundry Agent Service-а; за Лекцију 13 (Cognee) и Лекцију 17 (Foundry Local) потребна су засебна извршна окружења.

## [Објављено] — 2026-07-13

Ово издање додаје две нове лекције које заокружују пут примене — скалирање агената до Microsoft Foundry-а и свођење на једну радну станицу — као и линију цевовода за тестирање исправности, освежену навигацију кроз курс, нове вештине за полазнике и ажурирани визуелни идентитет.

### Додато

- **Лекција 16 — Примена скалабилних агената уз Microsoft Foundry.** Нова лекција [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) и покретљива бележница [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) за изградњу производног агента за корисничку подршку (алати, RAG, меморија, рутирање модела, кеширање одговора, одобрење човека, капија за евалуацију и праћење помоћу OpenTelemetry-а), са Mermaid дијаграмима развоја/примене/извршавања, провером знања, задатком и изазовом.
- **Лекција 17 — Креирање локалних агената са вештачком интелигенцијом уз Foundry Local и Qwen.** Нова лекција [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) и бележница [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) за изградњу инжењерског помоћника који у потпуности ради на уређају (позивање функција модела Qwen преко Foundry Local-а, алати за датотеке у изолованом окружењу, локални RAG са Chroma-ом, опционални локални MCP), са дијаграмима који приказују само локални рад / локални RAG / позивање алата, провером знања, задатком и изазовом.
- **Цевовод за тестирање исправности.** Нови ток рада [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) и каталози за сваку лекцију у [tests/](./tests/README.md) за агенте који се могу применити у Лекцијама 01, 04, 05 и 16, са индексном датотеком README која повезује сваки каталог са одговарајућом лекцијом и именом хостованог агента. Лекција 16 добија одељак „Провера примењеног агента тестовима исправности“; Лекције 01/04/05 добијају опционалну упутницу на тестирање исправности.
- **Вештине за полазнике.** Нове вештине Agent Skills у `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (обједињују упутства из Лекција 16 и 17) и [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (како проверити ваљаност примера у бележницама у односу на активно окружење Microsoft Foundry-а / Azure OpenAI-а).
- **Покретач за проверу ваљаности бележница.** Нова датотека [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) која извршава сваку Python бележницу без графичког интерфејса помоћу `nbconvert` и исписује матрицу ПРОШАО/ПАО (уз `results.json`). Аутоматски открива корен репозиторијума и Python, подразумевано изузима бележнице које нису део курса (`.venv`, `site-packages`, `translations`, средства предлошка вештине) и бележнице `.NET`, а подржава `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet` и `-Python`.
- **Навигација кроз курс.** Додате су везе ка претходној/наредној лекцији за Лекције 11–15 (раније су недостајале) тако да је цео курс повезан у оба смера од 00 до 18.
- **Нове сличице.** Сличице лекција 16 и 17, као и освежена друштвена слика репозиторијума [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (сада промовише две нове лекције и URL `aka.ms/ai-agents-beginners`).
- **Зависности** ([requirements.txt](../../requirements.txt)): додати су `foundry-local-sdk` и `chromadb` за Лекцију 17.

### Измењено

- **Табела лекција у главном [README.md](./README.md)**: Лекције 16 и 17 сада воде до свог садржаја (раније је писало „Ускоро“); слика репозиторијума ажурирана је на `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: Лекције 16 и 17 додате су у водич по лекцијама и путање учења, као и одељак „Провера примењених агената тестовима исправности“.
- **[AGENTS.md](./AGENTS.md)**: ажуриран је број/опис лекција (00–18), додат је одељак за проверу исправности тестирањем и примери именовања узорака за Лекције 16 и 17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: „Претходна лекција“ сада води до Лекције 17 (раније Лекције 15), чиме је низ затворен.
- **Стандардизоване референце на моделе који нису застарели.** Замењене су све `gpt-4o` / `gpt-4o-mini` референце у целом курсу (документација, `.env.example`, Python/.NET бележнице и примери) моделом `gpt-4.1-mini` — `gpt-4o` (све верзије) се повлачи из употребе 2026. Пример усмеравања ка моделу у лекцији 16 задржава контраст између малог/великог модела користећи `gpt-4.1-mini` (мали) и `gpt-4.1` (велики). Python бележнице сада бирају модел из променљивих окружења (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) уместо да назив модела буде унапред задат у коду.

### Напомене и позната ограничења

- **Овлашћење за основни тест.** Подесите Azure OIDC тајне (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) и доделите идентитету радног оптерећења улогу **Foundry Agent Consumer** за сваког циљног агента, или на нивоу пројекта када тестирате више агената. Идентитету радног тока није потребна програмерска улога **Foundry User** . Погледајте [tests/README.md](./tests/README.md).
- **Лекција 17 је само локална.** Она нема Foundry Responses крајњу тачку, па се радња основног теста не примењује; проверите је покретањем бележнице на својој радној станици.

## [Released] — 2026-07-06

Ово издање пребацује курс на **Azure OpenAI Responses API**, стандардизује називе производа на **Microsoft Foundry** и **Microsoft Agent Framework (MAF)**, повлачи GitHub Models из употребе, ажурира верзије SDK-ова и додаје нови садржај о локалним моделима и хостовању других радних оквира на Foundry-ју.

### Додато

- **Вештина за миграцију** — Инсталирана је [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) агентска вештина (из [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) у `.agents/skills/`, укључујући њене референце и скрипту за скенирање.
- **Foundry Local (покретање модела на уређају)** — Нови одељак „Алтернативни добављач: Foundry Local“ у [00-course-setup/README.md](./00-course-setup/README.md) обухвата инсталацију (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`и повезивање `FoundryLocalManager` са Microsoft Agent Framework-ом преко `OpenAIChatClient`.
- **Хостовање LangChain / LangGraph агената на Microsoft Foundry-ју** — Нови одељак у [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) и пример који се може покренути [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) који користи `langchain-azure-ai[hosting]` и `ResponsesHostServer` (протокол `/responses` протокол), на основу [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Нови одељак „Пример из стварног света: Microsoft Project Opal“ у [15-browser-use/README.md](./15-browser-use/README.md) који представља Opal као пословног агента за коришћење рачунара и повезује га са концептима курса (човек у процесу, поверење/безбедност, планирање, Skills).
- **Други Python пример за лекцију 02** — Додата је [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (погледајте „Измењено“ — мигрирана из претходне Semantic Kernel бележнице) и повезана у README датотеци лекције.
- **Модели и добављачи** одељак је додат у [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Измењено

- **Chat Completions → Responses API (Python).** Примери који су директно позивали модел мигрирани су са Chat Completions на Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), користећи `OpenAI` клијент према стабилној Azure OpenAI `/openai/v1/` крајњој тачки (без `api_version`). Обухваћени примери укључују:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — комплетан водич за позивање функција (шема алата сведена на Responses формат, резултати алата враћају се као `function_call_output`, `max_output_tokens`, итд.).
- **GitHub Models → Azure OpenAI.** GitHub Models је застарео (повлачи се у **јулу 2026.**) и не подржава Responses API. Све путање кода за GitHub Models пребачене су на Azure OpenAI / Microsoft Foundry у Python и .NET примерима:
  - Python: бележнице радних токова за лекцију 08 (`01`–`03`), лекција 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` и пратећа `.md` документација, као и dotNET бележнице радних токова за лекцију 08/`.md` (`01`–`03`) сада користе `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` са `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Претходна `02-semantic-kernel.ipynb` је поново написана тако да користи Microsoft Agent Framework са Azure OpenAI (Responses API) и преименована у `02-python-agent-framework-azure-openai.ipynb`.
- **Стандардизација на `FoundryChatClient` + `as_agent`.** README и код у бележницама који су користили `AzureAIProjectAgentProvider` стандардизовани су према канонском обрасцу који користе лекција 01 и примери самог радног оквира: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` са `provider.as_agent(...)`. Ажурирано у README датотекама и бележницама лекција 02–14 (нпр. меморија у лекцији 13, све бележнице лекције 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Називи производа.** Преименовано у целом садржају на енглеском:
  - „Azure AI Foundry“ / „Azure AI Studio“ → **Microsoft Foundry**
  - „Azure AI Agent Service“ → **Microsoft Foundry Agent Service**
  - (Непромењени су: „Azure OpenAI“, „Azure AI Search“, „Azure AI Inference“ и називи променљивих окружења.)
- **Зависности** ([requirements.txt](../../requirements.txt)):
  - Фиксиране верзије за `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Фиксирана верзија за `openai>=1.108.1` (минимална верзија за Responses API).
  - Уклоњен `azure-ai-inference` (коришћен је само у мигрираним GitHub Models примерима).
- **Конфигурација окружења** ([.env.example](../../.env.example)): уклоњене су GitHub Models променљиве (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); додати су `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`, и опциони `AZURE_OPENAI_API_KEY`; назив је ажуриран на Microsoft Foundry.
- **Документација** — Ажурирани су [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md), и [STUDY_GUIDE.md](./STUDY_GUIDE.md) у складу са наведеним (променљиве окружења за подешавање, исечак за проверу, смернице за добављаче, називи).

### Уклоњено

- Кораци за почетак рада са GitHub Models и променљиве окружења из документације за подешавање (замењени са Azure OpenAI / Microsoft Foundry).

### Безбедност / Приватност (чишћење за јавно дељење)

- Очишћени су излази извршавања Jupyter бележница који су откривали стварни **ID Azure претплате**, групу ресурса / називе ресурса и ID Bing везе, као и програмерске **локалне путање датотека и корисничка имена**, у:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Проверено је да у праћеном садржају на енглеском нису остали API кључеви, токени, ID-ови претплата или личне путање (преостале `GITHUB_TOKEN` референце су GitHub Actions токен у радним токовима и PAT за GitHub MCP сервер у подешавању лекције 11 — обе су легитимне и нису повезане са GitHub Models).

### Напомене и позната ограничења

- **Није извршено/компајлирано.** Ово су образовни примери ажурирани ради исправности API-ја/назива; нису покренути на активним Azure ресурсима, а .NET примери нису компајлирани у овом окружењу. Проверите их на сопственој Microsoft Foundry / Azure OpenAI инстанци.
- **Инстанца модела мора да подржава Responses API.** Користите инстанцу као што је `gpt-4.1-mini`, `gpt-4.1`, или `gpt-5.x` модел. Старији модели подржавају основне функције Responses API-ја, али не и све могућности.
- **Верзија радног оквира за агенте.** Примери су намењени најновијој верзији MAF-а (`>=1.10.0`). Канонски позив за креирање агента је `client.as_agent(...)`; API-ји су проверени према објављеној документацији радног оквира и инсталираној верзији. Ако фиксирате другу верзију, проверите доступност метода (`as_agent` наспрам `create_agent`).
- **Бележница 04 радног тока у лекцији 08** намерно задржава `AzureAIAgentClient` (из `agent-framework-azure-ai`) јер користи хостоване алате Microsoft Foundry Agent Service-а (утемељење помоћу Bing-а, интерпретер кода); већ је заснована на Responses API-ју.
- **.NET подразумевана инстанца.** Два dotNET примера радног тока из лекције 08 раније су имала конкретан модел унапред задат у коду; сада подразумевано користе `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Ако се пример ослања на мултимодални/визуелни улаз, подесите `AZURE_OPENAI_DEPLOYMENT` на одговарајући модел.
- **Foundry Local** пружа крајњу тачку компатибилну са OpenAI **Chat Completions** и намењен је локалном развоју; користите Azure OpenAI / Microsoft Foundry за комплетан скуп функција Responses API-ја.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->