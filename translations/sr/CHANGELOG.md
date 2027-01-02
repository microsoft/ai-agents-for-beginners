# Евиденција промена

Све значајне промене у курсу **AI Agents for Beginners** документоване су у овој датотеци.

## [Released] — 2026-12-07

### Додато

- **Упутства за пријављивање на Azure личним налогом** у [Подешавање курса](./00-course-setup/README.md), укључујући избор закупца, опционално фиксирање закупца, приступ Foundry пројекту, проверу подешавања и решавање проблема са аутентификацијом.
- **Примери агената за упите Foundry и оквира Copilot који могу да се покрену** у лекцији 02, уз упутства за поређење агената типа prompt, hosted и других типова Microsoft агената.
- **Опционалне удаљене A2A зависности** у [лекцију 11](./11-agentic-protocols/README.md), издвојене из подразумеване инсталације курса јер њена бележница тока рада демонстрира сарадњу унутар процеса.
- **Исправљен је пример истовременог планирања путовања у лекцији 08** тако да планер ради независно, сваки емитовани одговор буде означен ID-јем извршиоца, а водич одговара графу расподеле бележнице и објашњава када треба користити секвенцијалну зависност.

### Измењено

- **Освежени су преглед курса и смернице за учење** у главном README-у и [Водич за учење](./STUDY_GUIDE.md), уз појашњење путања за Foundry, директни Azure OpenAI и локалне провајдере, као и везе ка предусловима за лекције.
- **Стандардизована је аутентификација за бележнице Python Agent Framework-а засноване на Foundry-ју** на Azure CLI акредитиве, уз опционално навођење закупца и корисне провере пре покретања. Нису укључена подешавања нити акредитиви активног Azure окружења.
- **Ажуриране су подразумеване верзије зависности SDK-а** а опциони A2A адаптер и SDK су посебно документовани у `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **MCP сервер лекције 11 је мигриран на MCP SDK 2.x `MCPServer` API**, освежен је његов директни клијент за `streamable_http_client`, а скуп зависности MCP 1.x за Chainlit демонстрацију је изолован. Пример протокола демонстрира напредак и захтев за унос података без застарелог узорковања или обавештења о евидентирању која покреће сервер.
- **Исправљена су упутства за ауторизацију теста исправности** тако да за идентитет радног оптерећења користе Foundry Agent Consumer, а не улогу Foundry User програмера.

### Валидација и ограничења

- Тренутни основни скуп зависности и изоловани скуп за Chainlit успешно су разрешени помоћу `pip install --dry-run`; објављени индекси пакета потврдили су да су фиксиране верзије Agent Framework-а, Azure-а и MCP-а актуелне.
- Шест тестова MCP складишта догађаја је прошло. Интеграционо покретање преко loopback везе на MCP SDK 2.3.0 излистало је алатке, прихватило захтев за унос података, покренуло све три серверске алатке и примило повратне позиве о напретку; граф истовременог планирања путовања такође је прошао на Agent Framework Core 1.26.0 користећи локалне тестне агенте.
- Ранија провера уживо обухватила је десет основних бележница Python Agent Framework-а и примере агента за упите и оквира из лекције 02, а прошло је и пет циљаних тестова аутентификације. Провера је обављена пре тренутног освежавања зависности и не доказује да све бележнице пролазе са садашњим фиксираним верзијама.
- Опциони пар A2A пакета прошао је провере зависности и локалну конструкцију клијента. Интероперабилност са удаљеним A2A системима није тестирана.
- Пријављивање личним налогом, извршавање хостовано на Foundry-ју, покретања бележница заснована на Azure-у, ток рада за повезивање са Bing-ом у лекцији 08 и примена хостованих агената нису тестирани уживо; ток рада лекције 08 испробан је помоћу локалних тестних агената.
- Нису додата подешавања нити акредитиви активних пројеката, а датотеке превода нису мењане.

## [Released] — 2026-12-02

### Додато

- **Преглед типова Microsoft агената** у [лекцију 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): упоредне табеле за декларативне агенте Microsoft 365 Copilot-а,/прилагођене агенте са сопственим механизмом и агенте Microsoft Foundry за упите, гласовне упите и хостоване агенте; оквир Microsoft Copilot (преглед) смернице за време извршавања; водич за избор и три питања за проверу знања.
- **Укрштене везе** из [лекције 01](./01-intro-to-ai-agents/README.md), [лекције 14](./14-microsoft-agent-framework/README.md), и [лекције 16](./16-deploying-scalable-agents/README.md), као и везе ка пројектовању контекста и меморији у лекцијама 12 и 13.

### Измењено

- **Смернице за услуге у лекцији 02** сада користе Microsoft Foundry Agent Service (раније Azure AI Agent Service), уклањају општу изјаву да је услуга у јавном прегледу, разликују V2 стек курса од примера за застарели SDK thread/run и повезују са актуелном документацијом.
- **Смернице за хостовање у лекцији 16** сада разликују оркестрацију коју власник обавља у хостованом агенту од оркестрације којом управља Foundry у агенту за упите. Преглед оквира Microsoft Copilot не препоручује се за продукциона радна оптерећења.
- **Исправке на основу актуелних извора** укључују Work IQ Dev Tools као препоручени пут за професионални развој у подржаним сценаријима декларативних агената Microsoft 365 и могућност у Copilot Studio-у да се од агента са стандардним оквиром направи агент који користи тај оквир.

### Напомене и позната ограничења

- Декларативни токови рада Foundry-ја (у прегледу) повучени су **1. децембра 2026.**; у прегледу се упућује на оркестрацију засновану на коду Microsoft Agent Framework-а и упутства за миграцију.
- Извори проверени **2. децембра 2026.**. Примери кода, бележнице, зависности и CI нису мењани. Преводи и преведене слике препуштени су Co-op Translator-у након спајања.

## [Released] — 2026-07-14

Овим издањем курс напушта два недавно застарела модела, преостале бележнице лекција прелазе на стабилни API Microsoft Agent Framework-а, а Python бележнице су проверене у односу на активно постављање Microsoft Foundry-ја.

### Измењено

- **Напуштени застарели модели (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Оба `gpt-4.1` и `gpt-4.1-mini` сада су застарела (објављени датум повлачења **14. октобар 2026.**). Замењено је свако помињање у курсу (документација, `.env.example`, Python/.NET бележнице и примери) не-застарелим моделима `gpt-5-mini`. Пример усмеравања модела у лекцији 16 задржава малу/велику разлику користећи `gpt-5-nano` (мали) и `gpt-5-mini` (велики). Датотеке трећих страна које су укључене у репозиторијум ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), историјски текст GitHub Models и `azure-openai-to-responses` белешке о могућностима вештине намерно су остављени непромењени.
- **Бележница о предаји у лекцији 14 мигрирана на стабилни API.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) сада користи `agent_framework.orchestrations.HandoffBuilder` са `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`стримингом заснованим на `FoundryChatClient` (који замењује уклоњене симболе из периода пре 1.0 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` симбола).
- **Бележница за рад са човеком у петљи у лекцији 14 мигрирана на стабилни API.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) сада прави паузу преко `ctx.request_info(...)` + `@response_handler` (који замењује уклоњени `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), изграђује се помоћу `WorkflowBuilder(start_executor=..., output_executors=[...])`, управља структурисаним излазом преко `default_options={"response_format": ...}`, а користи скриптовани одговор како би бележница радила без надзора (без блокирања `input()`).
- **Конфигурација окружења** ([.env.example](../../.env.example)): имена примене модела су промењена у `gpt-5-mini`; додато је `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (усмеравање лекције 16) и раније недостајући `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (browser-use лекције 15).
- **Зависности** ([requirements.txt](../../requirements.txt)): фиксирано је `agent-framework`, `agent-framework-foundry`, и `agent-framework-openai` на `~=1.10.0` за доследан и валидиран скуп (1.11.0 доноси експерименталне измене које нарушавају компатибилност са интерфејсима које користе ове лекције).

### Напомене и позната ограничења

- **Валидирано у односу на активни Microsoft Foundry.** Python бележнице су извршене без графичког интерфејса помоћу `nbconvert` у Microsoft Foundry пројекту користећи `gpt-5-mini` (и `gpt-5-nano` за усмеравање у лекцији 16). У свом пројекту примените еквивалентне моделе који нису застарели; бележнице преузимају назив примене из `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Неке лекције и даље захтевају додатне ресурсе.** За лекцију 05 потребан је Azure AI Search; ток рада за Bing grounding у лекцији 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) захтева Bing везу и хостоване алатке Microsoft Foundry Agent Service-а; лекција 13 (Cognee) и лекција 17 (Foundry Local) захтевају сопствена окружења за извршавање.

## [Released] — 2026-07-13

Ово издање додаје две нове лекције које заокружују путању примене — проширивање агената до Microsoft Foundry-ја и свођење на једну радну станицу — као и цевовод за тестирање исправности, освежену навигацију курса, нове вештине за полазнике и ажурирани визуелни идентитет.

### Додато

- **Лекција 16 — Примена скалабилних агената помоћу Microsoft Foundry-ја.** Нова лекција [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) и бележница која може да се покрене [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) за изградњу продукционог агента за корисничку подршку (алатке, RAG, меморију, усмеравање модела, кеширање одговора, људско одобрење, капију за евалуацију и праћење помоћу OpenTelemetry-ја), са Mermaid дијаграмима за развој/примену/и време извршавања, провером знања, задатком и изазовом.
- **Лекција 17 — Креирање локалних AI агената помоћу Foundry Local-а и Qwen-а.** Нова лекција [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) и бележница [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) за изградњу инжењерског асистента који у потпуности ради на уређају (позивање функција Qwen-а преко Foundry Local-а, алатке за датотеке у изолованом окружењу, локални RAG са Chroma-ом и опциони локални MCP), са дијаграмима који приказују само локалне / локални RAG / позиве алатки, провером знања, задатком и изазовом.
- **Цевовод за тестирање исправности.** Нови [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) ток рада [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) и каталози за сваку лекцију у [tests/](./tests/README.md) за агенте који могу да се примене у лекцијама 01, 04, 05 и 16, са README индексом који повезује сваки каталог са лекцијом и именом хостованог агента. У лекцији 16 додат је одељак „Провера примењеног агента тестовима исправности“; лекцијама 01/04/и 05 додата је опционална веза ка тестирању исправности.
- **Вештине за полазнике.** Нове Agent Skills у `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (које обједињују упутства из лекција 16 и 17), и [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (о томе како проверити узорке бележница у односу на активни Microsoft Foundry / подешавање Azure OpenAI).
- **Покретач за валидацију бележница.** Нови [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) који извршава сваку Python бележницу без графичког интерфејса помоћу `nbconvert` и приказује матрицу ПРОШЛО/НИЈЕ ПРОШЛО (плус `results.json`). Он аутоматски открива основни директоријум репозиторијума и Python, искључује бележнице које нису део курса (`.venv`, `site-packages`, `translations`, ресурсе шаблона вештина) и `.NET` бележнице подразумевано, а подржава `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, и `-Python`.
- **Навигација курса.** Додате су везе ка претходној/и следећој лекцији за лекције 11–15 (које су раније недостајале) тако да је цео курс повезан редом 00 → 18 у оба смера.
- **Нове сличице.** Сличице лекција 16 и 17, као и освежена слика репозиторијума за друштвене мреже [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (сада промовише две нове лекције и `aka.ms/ai-agents-beginners` URL).
- **Зависности** ([requirements.txt](../../requirements.txt)): додати су `foundry-local-sdk` и `chromadb` за лекцију 17.

### Измењено

- **Главни [README.md](./README.md)** табела лекција: лекције 16 и 17 сада воде ка свом садржају (раније је писало „Ускоро“); слика репозиторијума је ажурирана на `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: додате су лекције 16 и 17 у водич по лекцијама и путање учења, као и одељак „Провера примењених агената тестовима исправности“.
- **[AGENTS.md](./AGENTS.md)**: ажуриран је број лекција/опис (00–18), додат је одељак о валидацији тестирањем исправности и примери именовања узорака за лекције 16/и 17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "„Претходна лекција“ сада води на лекцију 17 (раније је водила на лекцију 15), чиме је ланац заокружен.
- **Стандардизовани упућивачи на моделе који нису застарели.** Заменили смо све `gpt-4o` / `gpt-4o-mini` референце у курсу (документацији, `.env.example`Python/.NET свескама и примерима) са `gpt-4.1-mini` — `gpt-4o` (свим верзијама) се повлачи 2026. године. Пример усмеравања модела у лекцији 16 задржава малу/и велику разлику користећи `gpt-4.1-mini` (мали) и `gpt-4.1` (велики). Python свеске сада бирају модел из променљивих окружења (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) уместо да назив модела буде хардкодиран.

### Напомене и позната ограничења

- **Тестирање ауторизације.** Подесите Azure OIDC тајне (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) и доделите идентитет радног оптерећења **Foundry Agent Consumer** сваком циљном агенту или на нивоу пројекта ако тестирате више агената. Идентитету радног тока није потребна улога **Foundry User** . Погледајте [тестова/README.md](./tests/README.md).
- **Лекција 17 је само локална.** Нема Foundry Responses крајњу тачку, па се радња тестирања ауторизације не примењује; проверите је покретањем свеске на својој радној станици.

## [Released] — 2026-07-06

Ово издање пребацује курс на **Azure OpenAI Responses API**, стандардизује називе производа на **Microsoft Foundry** и **Microsoft Agent Framework (MAF)**, укида GitHub Models, ажурира верзије SDK-ова и додаје нови садржај о локалним моделима и хостовању других оквира на Foundry-ју.

### Додато

- **Вештина за миграцију** — Инсталирана је [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (из [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) у оквиру `.agents/skills/`, укључујући њене референце и скрипту за скенирање.
- **Foundry Local (покретање модела на уређају)** — Нови одељак „Алтернативни добављач: Foundry Local“ у [00-course-setup/README.md](./00-course-setup/README.md) обухвата инсталацију (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`и повезивање `FoundryLocalManager` са Microsoft Agent Framework-ом преко `OpenAIChatClient`.
- **Хостовање LangChain / и LangGraph агената на Microsoft Foundry-ју** — Нови одељак у [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) плус пример који се може покренути [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) који користи `langchain-azure-ai[hosting]` и `ResponsesHostServer` (протокол `/responses` протокол), засновано на [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Нови одељак „Пример из стварног света: Microsoft Project Opal“ у [15-browser-use/README.md](./15-browser-use/README.md) представља Opal као корпоративног агента за интеракцију са рачунаром и повезује га са концептима курса (човек у петљи, поверење/безбедност, планирање, вештине).
- **Други Python пример за лекцију 02** — Додат је [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (погледајте „Измењено“ — мигриран је са претходне свеске Semantic Kernel) и повезан у README-ју лекције.
- **Модели и добављачи** одељак је додат у [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Измењено

- **Chat Completions → Responses API (Python).** Примери који су директно позивали модел пребачени су са Chat Completions на Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), користећи клијент `OpenAI` са стабилном Azure OpenAI `/openai/v1/` крајњом тачком (без `api_version`). Обухваћени примери укључују:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — комплетан водич за позивање функција (шема алата је сведена на Responses формат, а резултати алата враћају се као `function_call_output`, `max_output_tokens`, итд.).
- **GitHub Models → Azure OpenAI.** GitHub Models је застарео (повлачи се **у јулу 2026.**) и не подржава Responses API. Све путање кода за GitHub Models пребачене су на Azure OpenAI / Microsoft Foundry у Python и .NET примерима:
  - Python: свеске радног тока лекције 08 (`01`–`03`), лекција 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + пратећа `.md` документација и .NET свеске радног тока лекције 08/`.md` (`01`–`03`) сада користе `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` са `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Претходни `02-semantic-kernel.ipynb` је преписан тако да користи Microsoft Agent Framework са Azure OpenAI (Responses API) и преименован у `02-python-agent-framework-azure-openai.ipynb`.
- **Стандардизација на `FoundryChatClient` + `as_agent`.** README и код свески који су упућивали на `AzureAIProjectAgentProvider` стандардизовани су према канонском обрасцу који користе лекција 01 и примери самог оквира: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` са `provider.as_agent(...)`. Ажурирано у README датотекама и свескама лекција 02–14 (нпр. меморија у лекцији 13, све свеске лекције 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Називи производа.** Преименовано у целом садржају на енглеском:
  - „Azure AI Foundry“ / „Azure AI Studio“ → **Microsoft Foundry**
  - „Azure AI Agent Service“ → **Microsoft Foundry Agent Service**
  - (Непромењено: „Azure OpenAI“, „Azure AI Search“, „Azure AI Inference“ и називи променљивих окружења.)
- **Зависности** ([requirements.txt](../../requirements.txt)):
  - Закачене верзије `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Закачена верзија `openai>=1.108.1` (минимална верзија за Responses API).
  - Уклоњен `azure-ai-inference` (коришћен је само у мигрираним примерима за GitHub Models).
- **Конфигурација окружења** ([.env.example](../../.env.example)): уклоњене су променљиве за GitHub Models (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); додате су `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`и опционалне `AZURE_OPENAI_API_KEY`; ажурирани су називи на Microsoft Foundry.
- **Документација** — Ажурирани су [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md), и [STUDY_GUIDE.md](./STUDY_GUIDE.md) за претходно наведено (променљиве окружења за подешавање, исечак за проверу, смернице за добављаче, називи).

### Уклоњено

- кораци за почетак рада са GitHub Models и променљиве окружења из документације за подешавање (замењени су Azure OpenAI-јем / Microsoft Foundry-јем).

### Безбедност / Приватност (уклањање осетљивих података из јавног садржаја)

- Обриcани су излазни резултати извршавања Jupyter свески који су откривали стварни **Azure ID претплате**, групе ресурса / називе ресурса и ID Bing везе, као и **локалне путање датотека и корисничка имена програмера**, у:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Проверено је да у праћеном садржају на енглеском језику више нема API кључева, токена, ID-јева претплата ни личних путања (једини `GITHUB_TOKEN` преостали упућивачи су GitHub Actions токен у радним токовима и PAT за GitHub MCP сервер у подешавању лекције 11 — оба су оправдана и нису повезана са GitHub Models).

### Напомене и позната ограничења

- **Није извршено/није компајлирано.** Ово су образовни примери ажурирани ради исправности API-ја/и назива; нису покренути над активним Azure ресурсима, а .NET примери нису компајлирани у овом окружењу. Проверите их у сопственом Microsoft Foundry / Azure OpenAI окружењу.
- **Примена модела мора да подржава Responses API.** Користите примену као што је `gpt-4.1-mini`, `gpt-4.1`, или `gpt-5.x` модел. Старији модели подржавају основне функције Responses API-ја, али не и све функције.
- **Верзија оквира за агенте.** Примери су намењени најновијој верзији MAF-а (`>=1.10.0`). Канонски позив за креирање агента је `client.as_agent(...)`; API-ји су проверени према објављеној документацији оквира и инсталираној верзији. Ако користите другу верзију, проверите доступност метода (`as_agent` у односу на `create_agent`).
- **Свеска радног тока 04 лекције 08** намерно задржава `AzureAIAgentClient` (од `agent-framework-azure-ai`) јер користи хостоване алате Microsoft Foundry Agent Service-а (Bing grounding, тумач кода); већ је заснована на Responses API-ју.
- **.Подразумевана .NET примена.** Два .NET примера радног тока лекције 08 раније су имала хардкодиран одређени модел; сада подразумевано користе `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Ако се пример ослања на мултимодални/улаз са видом, подесите `AZURE_OPENAI_DEPLOYMENT` на одговарајући модел.
- **Foundry Local** излаже OpenAI-компатибилну **Chat Completions** крајњу тачку и намењен је локалном развоју; за пун скуп функција Responses API-ја користите Azure OpenAI / Microsoft Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->