# Дневник на промените

Всички значими промени в курса **AI Agents for Beginners** са документирани в този файл.

## [Released] — 2026-12-07

### Добавено

- **Указания за влизане в Azure с личен акаунт** в [Настройка на курса](./00-course-setup/README.md), включително избор на клиент, незадължително задаване на клиент, достъп до проект във Foundry, проверка на настройката и отстраняване на проблеми с удостоверяването.
- **Примери с изпълним prompt агент във Foundry и Copilot harness** в Lesson 02, заедно с указания за сравнение на prompt, hosted и други типове агенти на Microsoft.
- **Незадължителни зависимости за отдалечен A2A** в [Lesson 11](./11-agentic-protocols/README.md), отделени от стандартната инсталация на курса, тъй като бележникът с работния процес демонстрира сътрудничество в рамките на един процес.
- **Коригиран е примерът за едновременно планиране на пътуване в Lesson 08** така че планировчикът да работи независимо, всеки предаван поточно отговор да е обозначен с идентификатора на изпълнителя, а ръководството да съответства на графа за разклоняване на бележника и да обяснява кога да се използва последователна зависимост.

### Променено

- **Обновени са общият преглед на курса и указанията за обучение** в основния README и [Study Guide](./STUDY_GUIDE.md), като се поясняват пътищата за Foundry, директен Azure OpenAI и локален доставчик и се добавят връзки към предварителните изисквания за уроците.
- **Удостоверяването за бележниците на Python Agent Framework, свързани с Foundry, е стандартизирано** чрез идентификационни данни на Azure CLI с незадължително задаване на клиент и полезни предварителни проверки. Не са включени настройки или идентификационни данни за активна среда на Azure.
- **Обновени са фиксираните версии на зависимостите на SDK по подразбиране** и адаптерът A2A и SDK са описани отделно като незадължителни в `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Сървърът MCP в Lesson 11 е мигриран към MCP SDK 2.x `MCPServer` API**, а директният клиент за него е обновен за `streamable_http_client`, а наборът зависимости MCP 1.x за демонстрацията на Chainlit е изолиран. Примерът с протокола демонстрира напредъка и elicitation, без остарели известия за вземане на проби или регистриране, инициирани от сървъра.
- **Коригирани са указанията за оторизация на smoke test** така че за идентичността на работното натоварване да се използва Foundry Agent Consumer, а не ролята Foundry User на разработчика.

### Проверка и ограничения

- Текущите набори зависимости в корена и в изолирания Chainlit са разрешени успешно с `pip install --dry-run`; публикуваните индекси на пакетите потвърдиха, че фиксираните версии на Agent Framework, Azure и MCP са актуални.
- Шест теста за хранилището на събития MCP преминаха успешно. Интеграционното изпълнение чрез loopback с MCP SDK 2.3.0 изброи инструментите, прие elicitation, изпълни и трите инструмента на сървъра и получи обратно извиквания за напредъка; графът за едновременно планиране на пътуване също премина успешно с Agent Framework Core 1.26.0, използвайки локални тестови агенти.
- При по-ранна проверка в активна среда бяха обхванати десет основни бележника на Python Agent Framework, както и примерите с prompt агент и harness от Lesson 02; пет целеви теста за удостоверяване преминаха успешно. Тази проверка предшества текущото обновяване на зависимостите и не доказва, че всеки бележник работи с настоящите фиксирани версии.
- Незадължителната двойка пакети A2A премина проверките на зависимостите и локалното създаване на клиент. Не е тествана оперативната съвместимост с отдалечен A2A.
- Влизането с личен акаунт, изпълнението на hosted Foundry, изпълнението на бележници, поддържано от Azure, работният процес за свързване с Bing в Lesson 08 и внедряването на hosted агент не бяха тествани в активна среда; работният процес на Lesson 08 беше изпитан с локални тестови агенти.
- Не бяха добавени настройки или идентификационни данни за активен проект и файловете с преводи не бяха променяни.

## [Released] — 2026-12-02

### Добавено

- **Общ преглед на типовете агенти на Microsoft** в [Lesson 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): таблици за сравнение на декларативните агенти на Microsoft 365 Copilot/с персонализирана машина и prompt агенти, агенти с гласово въвеждане и hosted агенти на Microsoft Foundry; harness на Microsoft Copilot (предварителна версия) указания за изпълнение; ръководство за избор и три въпроса за проверка на знанията.
- **Връзки между уроците** от [Lesson 01](./01-intro-to-ai-agents/README.md), [Lesson 14](./14-microsoft-agent-framework/README.md), както и [Lesson 16](./16-deploying-scalable-agents/README.md), плюс връзки към проектиране на контекст и памет в уроци 12 и 13.

### Променено

- **Указанията за услугата в Lesson 02** вече използват Microsoft Foundry Agent Service (по-рано Azure AI Agent Service), премахват общото твърдение, че е в публична предварителна версия, разграничават стека V2 на курса от примерите с остарял thread/run SDK и водят към актуалната документация.
- **Указанията за хостване в Lesson 16** вече разграничават оркестрацията, управлявана от хоствания агент, от оркестрацията, управлявана от Foundry при prompt агент. Предварителната версия на harness на Microsoft Copilot не се препоръчва за продукционни натоварвания.
- **Корекциите според актуалните източници** включват Work IQ Dev Tools като препоръчвания pro-code път за поддържаните сценарии с декларативни агенти на Microsoft 365 и възможността в Copilot Studio да се създаде агент с harness въз основа на агент със стандартен harness.

### Бележки и известни ограничения

- Декларативните работни процеси на Foundry (в предварителна версия) бяха прекратени на **1 декември 2026 г.**; в общия преглед се посочва кодово-базираната оркестрация на Microsoft Agent Framework и указанията за миграция.
- Източниците са проверени на **2 декември 2026 г.**. Примерите с код, бележниците, зависимостите и CI не са променени. Преводите и преведените изображения се оставят на Co-op Translator след сливането.

## [Released] — 2026-07-14

Тази версия преминава от два модела, които наскоро бяха обявени за остарели, мигрира останалите бележници с уроци към стабилния API на Microsoft Agent Framework и проверява бележниците на Python спрямо активно внедряване на Microsoft Foundry.

### Променено

- **Преминаване от остарелите модели (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** И двата модела `gpt-4.1` и `gpt-4.1-mini` вече са обявени за остарели (обявена дата за прекратяване **14 октомври 2026 г.**). Всички споменавания в курса бяха заменени (документация, `.env.example`, Python/бележници и примери за .NET) с неостарелия модел `gpt-5-mini`. Примерът за маршрутизиране на модели в Lesson 16 запазва малко/голямо сравнение с помощта на `gpt-5-nano` (малък) и `gpt-5-mini` (голям). Файловете на външни доставчици, копирани в хранилището ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), историческият текст за GitHub Models и `azure-openai-to-responses` бележките за възможностите на умението умишлено са оставени без промяна.
- **Бележникът за предаване на управлението в Lesson 14 е мигриран към стабилния API.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) вече използва `agent_framework.orchestrations.HandoffBuilder` с поточно предаване, базирано на `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`, и `FoundryChatClient` (заменя премахнатите символи от версия преди 1.0 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` символи).
- **Бележникът за взаимодействие с човек в цикъла в Lesson 14 е мигриран към стабилния API.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) сега поставя на пауза чрез `ctx.request_info(...)` + `@response_handler` (заменяйки премахнатите `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), компилира с `WorkflowBuilder(start_executor=..., output_executors=[...])`, подава структурирания изход чрез `default_options={"response_format": ...}`, и използва скриптиран отговор, така че бележникът да се изпълнява без надзор (без блокиране `input()`).
- **Конфигурация на средата** ([.env.example](../../.env.example)): имената на внедрените модели са заменени с `gpt-5-mini`; добавени са `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (маршрутизирането в Lesson 16) и липсващият преди това `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (използване на браузър в Lesson 15).
- **Зависимости** ([requirements.txt](../../requirements.txt)): фиксирани версии на `agent-framework`, `agent-framework-foundry`, и `agent-framework-openai` до `~=1.10.0` за самосъгласуван и проверен набор (1.11.0 въвежда експериментални несъвместими промени в използваните от тези уроци интерфейси).

### Бележки и известни ограничения

- **Проверено спрямо активен Microsoft Foundry.** Бележниците на Python бяха изпълнени без интерфейс с `nbconvert` спрямо проект на Microsoft Foundry, използвайки `gpt-5-mini` (и `gpt-5-nano` за маршрутизиране в Lesson 16). Внедрете еквивалентни модели, които не са обявени за остарели, в собствения си проект; бележниците четат името на внедряването от `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Някои уроци все още изискват допълнителни ресурси.** Lesson 05 изисква Azure AI Search; работният процес за Bing grounding в Lesson 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) изисква връзка с Bing и хоствани инструменти на Microsoft Foundry Agent Service; Lesson 13 (Cognee) и Lesson 17 (Foundry Local) изискват собствени среди за изпълнение.

## [Released] — 2026-07-13

Тази версия добавя два нови урока, които завършват поредицата за внедряване — мащабиране на агентите с Microsoft Foundry и свеждането им до една работна станция — както и конвейер за smoke test, обновена навигация в курса, нови умения за обучаемите и актуализирано оформление.

### Добавено

- **Lesson 16 — Внедряване на мащабируеми агенти с Microsoft Foundry.** Нов урок [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) и изпълним бележник [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) за създаване на производствен агент за поддръжка на клиенти (инструменти, RAG, памет, маршрутизиране на модели, кеширане на отговори, човешко одобрение, етап за оценяване и проследяване чрез OpenTelemetry), с диаграми Mermaid за средата за разработка/внедряване/и изпълнение, проверка на знанията, задание и предизвикателство.
- **Lesson 17 — Създаване на локални AI агенти с Foundry Local и Qwen.** Нов урок [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) и бележник [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) за създаване на изцяло локален помощник за инженерни задачи (извикване на функции Qwen чрез Foundry Local, инструменти за файлове в изолирана среда, локален RAG с Chroma, незадължителен локален MCP), с диаграми само за локална работа / локален RAG / и извикване на инструменти, проверка на знанията, задание и предизвикателство.
- **Конвейер за smoke test.** Нов [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) работен процес [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) плюс каталози за всеки урок в [tests/](./tests/README.md) за агентите, които могат да бъдат внедрени, в уроци 01, 04, 05 и 16, с README индекс, който свързва всеки каталог с урока и името на hosted агента. В Lesson 16 е добавен раздел „Проверка на внедрен агент със smoke test“; в уроци 01/04/и 05 е добавено незадължително указание за smoke test.
- **Умения за обучаемите.** Нови Agent Skills в `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (за обединяване на указанията от уроци 16 и 17 в пакет), и [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (за проверка на примерите с бележници спрямо активен Microsoft Foundry / настройка на Azure OpenAI).
- **Изпълнител за проверка на бележници.** Нов [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) за изпълнение на всеки бележник на Python без интерфейс с `nbconvert` и отпечатване на матрица PASS/FAIL (плюс `results.json`). Автоматично открива корена на хранилището и Python, изключва бележниците, които не са за курса (`.venv`, `site-packages`, `translations`, ресурсите на шаблоните за умения) и `.NET` бележниците по подразбиране и поддържа `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, и `-Python`.
- **Навигация в курса.** Добавени са връзки към предишния/и следващия урок за уроци 11–15 (които преди това липсваха) така че целият курс да е свързан от 00 до 18 и в двете посоки.
- **Нови миниатюри.** Миниатюри за уроци 16 и 17, както и обновено изображение за социалните мрежи на хранилището [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (вече представя двата нови урока и `aka.ms/ai-agents-beginners` URL).
- **Зависимости** ([requirements.txt](../../requirements.txt)): добавени са `foundry-local-sdk` и `chromadb` за Lesson 17.

### Променено

- **Основният [README.md](./README.md)** таблица с уроците: уроци 16 и 17 вече водят към съдържанието си (преди това „Очаквайте скоро“); изображението на хранилището е обновено до `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: добавени са уроци 16 и 17 в ръководството за всеки урок и в учебните пътеки, както и раздел „Проверка на внедрени агенти със smoke test“.
- **[AGENTS.md](./AGENTS.md)**: актуализиран е броят на уроците/описание (00–18), добавен е раздел за проверка със smoke test, както и примери за именуване на образци за уроци 16/и 17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "„Предишен урок“ вече води към Lesson 17 (преди това водеше към Lesson 15), с което веригата е завършена.
- **Стандартизирани препратки към модели, които не са остарели.** Замени всички `gpt-4o` / `gpt-4o-mini` препратки в целия курс (документацията, `.env.example`, Python/тетрадките и примерите за .NET) с `gpt-4.1-mini` — `gpt-4o` (всички версии) се оттегля през 2026 г. Примерът за маршрутизиране на модели в урок 16 запазва малък/голям контраст, като използва `gpt-4.1-mini` (малък) и `gpt-4.1` (голям). Тетрадките за Python вече избират модела от променливи на средата (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) вместо да задават името на модела директно.

### Бележки и известни ограничения

- **Проверка на оторизацията.** Конфигурирайте тайните за Azure OIDC (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) и задайте самоличността на натоварването **Foundry Agent Consumer** за всеки целеви агент или на ниво проект при тестване на няколко агента. Самоличността на работния поток не се нуждае от ролята **Foundry User** . Вижте [README за тестовете/README.md](./tests/README.md).
- **Урок 17 е само за локално изпълнение.** Той няма крайна точка за Foundry Responses, затова действието за проверка не е приложимо; проверете го, като изпълните тетрадката на работната си станция.

## [Released] — 2026-07-06

Тази версия прехвърля курса към **Azure OpenAI Responses API**, стандартизира имената на продуктите като **Microsoft Foundry** и **Microsoft Agent Framework (MAF)**, оттегля GitHub Models, актуализира версиите на SDK и добавя ново съдържание за локалните модели и хостването на други рамки в Foundry.

### Добавено

- **Умение за миграция** — Инсталирано е [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) умението Agent (от [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) в `.agents/skills/`, включително справочните материали и скрипта за сканиране.
- **Foundry Local (изпълнение на модели на устройството)** — Нова секция „Алтернативен доставчик: Foundry Local“ в [00-course-setup/README.md](./00-course-setup/README.md) обхващаща инсталирането (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`и свързването `FoundryLocalManager` с Microsoft Agent Framework чрез `OpenAIChatClient`.
- **Хостване на агенти LangChain / и LangGraph в Microsoft Foundry** — Нова секция в [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) плюс изпълним пример [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) с използване на `langchain-azure-ai[hosting]` и `ResponsesHostServer` (протокола `/responses` протокол), базиран на [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Нова секция „Пример от реалния свят: Microsoft Project Opal“ в [15-browser-use/README.md](./15-browser-use/README.md) представяща Opal като корпоративен агент за управление на компютър и свързваща го с концепциите на курса (човек в цикъла, доверие/сигурност, планиране, умения).
- **Втори пример на Python за урок 02** — Добавен е [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (вижте „Променено“ — мигриран от предишната тетрадка за Semantic Kernel) и добавен като връзка в README на урока.
- **Модели и доставчици** раздел, добавен към [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Променено

- **Chat Completions → Responses API (Python).** Примерите, които извикваха модела директно, бяха мигрирани от Chat Completions към Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), като използват клиента `OpenAI` за стабилната крайна точка на Azure OpenAI `/openai/v1/` крайна точка (не `api_version`). Засегнатите примери включват:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — пълното ръководство за извикване на функции (схемата на инструмента е преобразувана във формат Responses, а резултатите от инструментите се връщат като `function_call_output`, `max_output_tokens`, и т.н.).
- **GitHub Models → Azure OpenAI.** GitHub Models е оттеглян (оттегля се **юли 2026 г.**) и не поддържа Responses API. Всички пътища в кода, използващи GitHub Models, бяха преобразувани към Azure OpenAI / Microsoft Foundry във всички примери за Python и .NET:
  - Python: тетрадките за работни потоци от урок 08 (`01`–`03`), урок 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + съпътстваща документация `.md` и тетрадките за работни потоци dotNET от урок 08/`.md` (`01`–`03`) вече използват `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` с `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Предишният `02-semantic-kernel.ipynb` беше преработен, за да използва Microsoft Agent Framework с Azure OpenAI (Responses API) и преименуван на `02-python-agent-framework-azure-openai.ipynb`.
- **Стандартизирани по `FoundryChatClient` + `as_agent`.** README файловете и кодът в тетрадките, където се прави препратка към `AzureAIProjectAgentProvider` бяха стандартизирани според каноничния шаблон, използван в урок 01 и собствените примери на рамката: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` с `provider.as_agent(...)`. Актуализирано във файловете README и тетрадките за уроци 02–14 (например паметта в урок 13 и всички тетрадки от урок 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Имена на продукти.** Преименувано в цялото съдържание на английски:
  - „Azure AI Foundry“ / „Azure AI Studio“ → **Microsoft Foundry**
  - „Azure AI Agent Service“ → **Microsoft Foundry Agent Service**
  - (Без промяна: „Azure OpenAI“, „Azure AI Search“, „Azure AI Inference“ и имената на променливите на средата.)
- **Зависимости** ([requirements.txt](../../requirements.txt)):
  - Фиксирана версия `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Фиксирана версия `openai>=1.108.1` (минимум за Responses API).
  - Премахнато `azure-ai-inference` (използваше се само от мигрираните примери за GitHub Models).
- **Конфигурация на средата** ([.env.example](../../.env.example)): премахнати са променливите за GitHub Models (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); добавени са `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`и незадължителни `AZURE_OPENAI_API_KEY`; имената са актуализирани до Microsoft Foundry.
- **Документация** — Актуализирани са [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)и [STUDY_GUIDE.md](./STUDY_GUIDE.md) за горепосоченото (променливи на средата за настройка, фрагмент за проверка, насоки за доставчиците, именуване).

### Премахнато

- Инструкциите за въвеждане в GitHub Models и променливите на средата са премахнати от документацията за настройка (заменено от Azure OpenAI / Microsoft Foundry).

### Сигурност / Поверителност (почистване на публично споделяното съдържание)

- Изчистени са изходните данни от изпълнението на тетрадките Jupyter, които разкриваха реален **идентификатор на абонамент за Azure**, група ресурси / имена на ресурси и идентификатор на връзка с Bing, както и локални **пътища до файлове и потребителски имена на разработчици**, в:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Потвърдено е, че в проследяваното английско съдържание не са останали API ключове, токени, идентификатори на абонаменти или лични пътища (единствените `GITHUB_TOKEN` препратки, които остават, са токенът на GitHub Actions в работните потоци и PAT за сървъра GitHub MCP при настройката на урок 11 — и двете са легитимни и не са свързани с GitHub Models).

### Бележки и известни ограничения

- **Не са изпълнявани/компилирани.** Това са образователни примери, актуализирани за коректност на API/и именуването; те не са изпълнявани спрямо активни ресурси на Azure, а примерите за .NET не са компилирани в тази среда. Проверете ги спрямо собственото си разполагане в Microsoft Foundry / Azure OpenAI.
- **Разполагането на модела трябва да поддържа Responses API.** Използвайте разполагане, например `gpt-4.1-mini`, `gpt-4.1`, или `gpt-5.x` модел. По-старите модели поддържат основните възможности на Responses, но не всички функции.
- **Версия на рамката за агенти.** Примерите са предназначени за най-новата версия на MAF (`>=1.10.0`). Каноничното извикване за създаване на агент е `client.as_agent(...)`; API бяха проверени спрямо публикуваната документация на рамката и инсталирана компилация. Ако фиксирате друга версия, потвърдете наличността на методите (`as_agent` спрямо `create_agent`).
- **Тетрадка 04 за работни потоци от урок 08** умишлено запазва `AzureAIAgentClient` (от `agent-framework-azure-ai`) защото използва хоствани инструменти на Microsoft Foundry Agent Service (обосноваване с Bing, интерпретатор на код); тя вече използва Responses.
- **.Разполагане по подразбиране за .NET.** В два примера за работни потоци dotNET от урок 08 преди това беше зададен директно конкретен модел; сега по подразбиране се използва `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Ако даден пример разчита на мултимодален/вход за визия, задайте `AZURE_OPENAI_DEPLOYMENT` подходящ модел.
- **Foundry Local** предоставя крайна точка, съвместима с OpenAI **Chat Completions** и е предназначен за локална разработка; използвайте Azure OpenAI / Microsoft Foundry за пълния набор от функции на Responses API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->