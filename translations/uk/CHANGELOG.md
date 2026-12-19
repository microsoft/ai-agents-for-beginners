# Журнал змін

У цьому файлі задокументовано всі важливі зміни курсу **AI Agents for Beginners** .

## [Released] — 2026-12-07

### Додано

- **Інструкції щодо входу в Azure з особистим обліковим записом** до [Налаштування курсу](./00-course-setup/README.md), зокрема вибір клієнта, необов’язкове закріплення клієнта, доступ до проєкту Foundry, перевірку налаштування та усунення проблем автентифікації.
- **Приклади агента з підказками Foundry і harness Copilot, готові до запуску** у уроці 02, а також рекомендації щодо порівняння агентів із підказками, розміщених агентів та інших типів агентів Microsoft.
- **Необов’язкові віддалені залежності A2A** в [уроці 11](./11-agentic-protocols/README.md), винесені окремо від стандартного встановлення курсу, оскільки в робочому зошиті показано взаємодію в одному процесі.
- **Виправлено приклад паралельної обробки подорожей в уроці 08** : планувальник працює незалежно, кожну потокову відповідь позначено ідентифікатором виконавця, а посібник відповідає графу fan-out у робочому зошиті та пояснює, коли використовувати послідовну залежність.

### Змінено

- **Оновлено огляд курсу та навчальні рекомендації** в головному README та [Навчальний посібник](./STUDY_GUIDE.md): уточнено варіанти з Foundry, прямим Azure OpenAI і локальним постачальником, а також додано посилання на передумови уроків.
- **Стандартизовано автентифікацію для робочих зошитів Python Agent Framework, що використовують Foundry** : тепер застосовуються облікові дані Azure CLI з необов’язковим вибором клієнта й інформативними попередніми перевірками. Активні параметри Azure та облікові дані не включено.
- **Оновлено стандартні фіксовані версії залежностей SDK** і окремо задокументовано необов’язковий адаптер A2A та SDK у `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Сервер MCP в уроці 11 перенесено на MCP SDK 2.x `MCPServer` API**, оновлено його прямий клієнт для `streamable_http_client`, а набір залежностей MCP 1.x для демонстрації Chainlit ізольовано. У прикладі протоколу показано перебіг виконання та запит додаткових даних без застарілого збирання зразків за ініціативою сервера чи сповіщень журналювання.
- **Виправлено рекомендації щодо авторизації для smoke-тестів** : для ідентичності робочого навантаження слід використовувати роль Foundry Agent Consumer, а не роль Foundry User розробника.

### Перевірка та обмеження

- Поточні набори залежностей кореневого проєкту та ізольованого Chainlit успішно розв’язано за допомогою `pip install --dry-run`; опубліковані індекси пакетів підтвердили актуальність зафіксованих версій Agent Framework, Azure і MCP.
- Пройдено шість тестів сховища подій MCP. Під час інтеграційного запуску через loopback із MCP SDK 2.3.0 було отримано список інструментів, прийнято запит додаткових даних, запущено всі три серверні інструменти та отримано зворотні виклики перебігу виконання; граф паралельної обробки подорожей також пройшов перевірку на Agent Framework Core 1.26.0 із локальними тестовими агентами.
- Раніша перевірка в реальному середовищі охопила десять основних робочих зошитів Python Agent Framework і приклади агента з підказками та harness з уроку 02; також пройшли п’ять спеціалізованих тестів автентифікації. Перевірку проведено до поточного оновлення залежностей, тому вона не підтверджує працездатність усіх робочих зошитів із поточними зафіксованими версіями.
- Пару необов’язкових пакетів A2A перевірено на залежності та локальне створення клієнта. Взаємодію з віддаленими A2A не перевіряли.
- Вхід з особистим обліковим записом, виконання розміщених агентів Foundry, запуски робочих зошитів із підтримкою Azure, робочий процес підключення Bing з уроку 08 і розгортання розміщених агентів не перевіряли в реальному середовищі; робочий процес уроку 08 випробували з локальними тестовими агентами.
- Активні параметри проєкту й облікові дані не додавали, файли перекладу не змінювали.

## [Released] — 2026-12-02

### Додано

- **Огляд типів агентів Microsoft** в [уроці 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): порівняльні таблиці для декларативних агентів Microsoft 365 Copilot,/агентів із власним рушієм, а також агентів Microsoft Foundry із підказками, голосовими підказками та розміщених агентів; harness Microsoft Copilot (попередня версія) , рекомендації щодо середовища виконання, посібник із вибору та три запитання для перевірки знань.
- **Перехресні посилання** з [уроку 01](./01-intro-to-ai-agents/README.md), [уроку 14](./14-microsoft-agent-framework/README.md), а також [уроку 16](./16-deploying-scalable-agents/README.md), плюс посилання на інженерію контексту й пам’ять в уроках 12 і 13.

### Змінено

- **Рекомендації щодо служб у уроці 02** тепер використовують Microsoft Foundry Agent Service (раніше Azure AI Agent Service), прибирають загальне твердження про загальнодоступну попередню версію, розрізняють стек V2 курсу та застарілі приклади SDK для потоків/run і містять посилання на актуальну документацію.
- **Рекомендації щодо розміщення агентів в уроці 16** тепер розрізняють оркестрацію, якою керують у розміщеному агенті, та оркестрацію під керуванням Foundry в агенті з підказками. Попередню версію harness Microsoft Copilot не рекомендовано для робочих навантажень у промисловому середовищі.
- **Виправлення за актуальними джерелами** включають Work IQ Dev Tools як рекомендований шлях професійної розробки для підтримуваних сценаріїв декларативних агентів Microsoft 365 і можливість Copilot Studio створити агента на основі harness зі стандартного агента harness.

### Примітки та відомі обмеження

- Декларативні робочі процеси Foundry (попередню версію) виведено з експлуатації **1 грудня 2026 року**; ; в огляді натомість наведено посилання на оркестрацію на основі коду в Microsoft Agent Framework і рекомендації щодо міграції.
- Джерела перевірено **2 грудня 2026 року**. Приклади коду, робочі зошити, залежності та CI не змінено. Переклади й перекладені зображення після злиття будуть оброблені Co-op Translator.

## [Released] — 2026-07-14

У цьому випуску курс переведено з двох нещодавно застарілих моделей, решту робочих зошитів уроків перенесено на стабільний API Microsoft Agent Framework, а робочі зошити Python перевірено на активному розгортанні Microsoft Foundry.

### Змінено

- **Перехід із застарілих моделей (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Обидві моделі `gpt-4.1` та `gpt-4.1-mini` тепер застарілі (опублікована дата виведення з експлуатації **14 жовтня 2026 року**). Усі згадки в курсі замінено (документацію, `.env.example`ноутбуки Python/ноутбуки та приклади .NET) на не застарілі моделі `gpt-5-mini`. У прикладі маршрутизації моделей в уроці 16 збережено невелике порівняння/великих моделей за допомогою `gpt-5-nano` (малої) та `gpt-5-mini` (великої). Файли сторонніх постачальників, що входять до репозиторію, ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), історичний текст GitHub Models і `azure-openai-to-responses` примітки про можливості навички навмисно залишено без змін.
- **Робочий зошит передачі керування в уроці 14 перенесено на стабільний API.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) тепер використовує `agent_framework.orchestrations.HandoffBuilder` для потокового передавання на основі `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`та `FoundryChatClient` (замість вилучених символів до версії 1.0 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` символів).
- **Робочий зошит із взаємодією людини та агента в уроці 14 перенесено на стабільний API.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) тепер призупиняє виконання через `ctx.request_info(...)` + `@response_handler` (замість вилученого `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), збирається за допомогою `WorkflowBuilder(start_executor=..., output_executors=[...])`, передає структурований вивід через `default_options={"response_format": ...}`, а для автономного запуску робочого зошита використовує відповідь зі сценарію (без блокування `input()`).
- **Налаштування середовища** ([.env.example](../../.env.example)): назви розгортань моделей замінено на `gpt-5-mini`; додано `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (маршрутизацію в уроці 16) і раніше відсутній `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (використання браузера в уроці 15).
- **Залежності** ([requirements.txt](../../requirements.txt)): зафіксовано версії `agent-framework`, `agent-framework-foundry`і `agent-framework-openai` до `~=1.10.0` для узгодженого та перевіреного набору (у версії 1.11.0 з’явилися експериментальні несумісні зміни в API, які використовують ці уроки).

### Примітки та відомі обмеження

- **Перевірено на активному Microsoft Foundry.** Робочі зошити Python виконано в безголовому режимі за допомогою `nbconvert` у проєкті Microsoft Foundry з використанням `gpt-5-mini` (і `gpt-5-nano` для маршрутизації в уроці 16). Розгорніть еквівалентні незастарілі моделі у власному проєкті; робочі зошити зчитують назву розгортання з `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Для деяких уроків усе ще потрібні додаткові ресурси.** Для уроку 05 потрібен Azure AI Search; для робочого процесу з прив’язкою до Bing в уроці 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) потрібне підключення Bing і розміщені інструменти Microsoft Foundry Agent Service; для уроку 13 потрібен (Cognee) а для уроку 17 — (Foundry Local) — потрібні власні середовища виконання.

## [Released] — 2026-07-13

У цьому випуску додано два нові уроки, які завершують цикл розгортання — від масштабування агентів у Microsoft Foundry до запуску на одній робочій станції, — а також конвеєр smoke-тестування, оновлену навігацію курсу, нові навички для учнів і оновлений брендинг.

### Додано

- **Урок 16 — Розгортання масштабованих агентів за допомогою Microsoft Foundry.** Новий урок [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) і робочий зошит, готовий до запуску [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) зі створенням агента підтримки клієнтів для промислового використання (інструменти, RAG, пам’ять, маршрутизація моделей, кешування відповідей, погодження людиною, етап оцінювання та трасування OpenTelemetry), з діаграмами середовищ/розгортання/і виконання Mermaid, перевіркою знань, завданням і практичним випробуванням.
- **Урок 17 — Створення локальних агентів ШІ за допомогою Foundry Local і Qwen.** Новий урок [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) і робочий зошит [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) зі створенням інженерного асистента, що повністю працює на пристрої (виклик функцій Qwen через Foundry Local, ізольовані інструменти для роботи з файлами, локальний RAG із Chroma, необов’язковий локальний MCP), з діаграмами лише для локального / локального RAG / виклику інструментів, перевіркою знань, завданням і практичним випробуванням.
- **Конвеєр smoke-тестування.** Новий [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) робочий процес [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) і каталоги для кожного уроку в [tests/](./tests/README.md) для агентів, які можна розгорнути, в уроках 01, 04, 05 і 16, а також індексний README, що зіставляє кожен каталог з уроком і назвою розміщеного агента. В урок 16 додано розділ «Перевірка розгорнутого агента за допомогою smoke-тестів»; в уроках 01/04/і 05 додано необов’язкове посилання на smoke-тестування.
- **Навички для учнів.** Нові навички Agent Skills у `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (містять матеріали уроків 16 і 17), а [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (описує перевірку прикладів робочих зошитів на активному Microsoft Foundry / і налаштування Azure OpenAI).
- **Засіб запуску перевірки робочих зошитів.** Новий [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) виконує кожен робочий зошит Python у безголовому режимі за допомогою `nbconvert` і виводить матрицю PASS/FAIL (та `results.json`). Автоматично визначає кореневу папку репозиторію та Python, виключає робочі зошити, що не належать до курсу (`.venv`, `site-packages`, `translations`, шаблонні ресурси навичок) і `.NET` робочі зошити за замовчуванням, а також підтримує `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`і `-Python`.
- **Навігація курсу.** Додано посилання на попередній/і наступний уроки для уроків 11–15 (яких раніше бракувало) , тож увесь курс послідовно з’єднано від 00 до 18 в обох напрямках.
- **Нові мініатюри.** Мініатюри уроків 16 і 17, а також оновлене зображення репозиторію для соцмереж [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (тепер рекламує два нові уроки та `aka.ms/ai-agents-beginners` URL-адресу).
- **Залежності** ([requirements.txt](../../requirements.txt)): додано `foundry-local-sdk` і `chromadb` для уроку 17.

### Змінено

- **Головний файл [README.md](./README.md)** таблиця уроків: тепер уроки 16 і 17 містять посилання на свої матеріали (раніше позначені як «Незабаром»); зображення репозиторію оновлено до `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: додано уроки 16 і 17 до посібника з описом кожного уроку та навчальних траєкторій, а також розділ «Перевірка розгорнутих агентів за допомогою smoke-тестів».
- **[AGENTS.md](./AGENTS.md)**: оновлено кількість уроків і/опис (00–18), додано розділ перевірки за допомогою smoke-тестування та приклади іменування зразків для уроків 16/і 17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "«Попередній урок» тепер веде до уроку 17 (раніше — до уроку 15), замикаючи послідовність.
- **Стандартизовано посилання на моделі, які не є застарілими.** Замінено всі `gpt-4o` / `gpt-4o-mini` посилання в усьому курсі (документації, `.env.example`, ноутбуках Python/та прикладах .NET) на `gpt-4.1-mini` — `gpt-4o` (усі версії) буде виведено з експлуатації у 2026 році. У прикладі маршрутизації моделей в уроці 16 збережено невелике/порівняння великої моделі з `gpt-4.1-mini` (малою) та `gpt-4.1` (великою). Тепер у ноутбуках Python модель вибирається зі змінних середовища (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) замість жорсткого зазначення її назви.

### Примітки та відомі обмеження

- **Перевірка авторизації.** Налаштуйте секрети Azure OIDC (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) та призначте ідентичність робочого навантаження **Foundry Agent Consumer** для кожного цільового агента або на рівні проєкту, якщо перевіряєте кілька агентів. Ідентичності робочого процесу не потрібна роль розробника **Foundry User** . Див. [README тестів/README.md](./tests/README.md).
- **Урок 17 працює лише локально.** Для нього немає кінцевої точки Foundry Responses, тому дія перевірки не застосовується; перевірте його, запустивши ноутбук на своїй робочій станції.

## [Released] — 2026-07-06

У цьому випуску курс переведено на **Azure OpenAI Responses API**, стандартизовано назви продуктів відповідно до **Microsoft Foundry** і **Microsoft Agent Framework (MAF)**, виведено з експлуатації GitHub Models, оновлено версії SDK і додано новий вміст про локальні моделі та розміщення інших фреймворків у Foundry.

### Додано

- **Навичка міграції** — Встановлено [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (з [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) у `.agents/skills/`, включно з її довідковими матеріалами та скриптом сканера.
- **Foundry Local (запуск моделей на пристрої)** — Новий розділ «Альтернативний постачальник: Foundry Local» у [00-course-setup/README.md](./00-course-setup/README.md) з інструкціями щодо встановлення (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`і налаштування з’єднання `FoundryLocalManager` з Microsoft Agent Framework через `OpenAIChatClient`.
- **Розміщення агентів LangChain / і LangGraph у Microsoft Foundry** — Новий розділ у [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) і робочий приклад [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) із використанням `langchain-azure-ai[hosting]` і `ResponsesHostServer` (протоколу `/responses` — на основі)Microsoft Learn [Microsoft Project Opal](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **— Новий розділ «Приклад із реального світу: Microsoft Project Opal» у** 15-browser-use [README.md/де Opal представлено як корпоративного агента для взаємодії з комп’ютером і пов’язано з поняттями курсу](./15-browser-use/README.md) людина в контурі керування, довіра (безпека, планування, навички/Другий приклад Python для уроку 02).
- **— Додано** 02-python-agent-framework-azure-openai.ipynb [див. розділ «Змінено» — перенесено з попереднього ноутбука Semantic Kernel](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (і додано посилання на нього в README уроку.) Моделі та постачальники
- **розділ додано до** STUDY_GUIDE [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Змінено

- **Chat Completions → Responses API (Python).** Приклади, у яких модель викликалася напряму, переведено з Chat Completions на Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`)із використанням `OpenAI` клієнта зі стабільною кінцевою точкою Azure OpenAI `/openai/v1/` кінцевої точки (ні `api_version`). Зміни торкнулися таких прикладів:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — повний посібник із виклику функцій (схему інструмента приведено до формату Responses, результати інструментів повертаються як `function_call_output`, `max_output_tokens`тощо.).
- **GitHub Models → Azure OpenAI.** GitHub Models застаріває (і буде виведено з експлуатації в **липні 2026 року**) та не підтримує Responses API. Усі шляхи коду GitHub Models переведено на Azure OpenAI / Microsoft Foundry у прикладах Python і .NET:
  - Python: ноутбуки робочих процесів уроку 08 (`01`–`03`), урок 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` і відповідні `.md` документи, а також ноутбуки робочих процесів dotNET уроку 08/`.md` (`01`–`03`) тепер використовують `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` із `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Попередній `02-semantic-kernel.ipynb` переписано для використання Microsoft Agent Framework з Azure OpenAI (Responses API) і перейменовано на `02-python-agent-framework-azure-openai.ipynb`.
- **Стандартизовано `FoundryChatClient` + `as_agent`.** README та код ноутбуків, де були посилання на `AzureAIProjectAgentProvider` приведено до канонічного шаблону, який використовується в уроці 01 і власних прикладах фреймворку: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` із `provider.as_agent(...)`. Оновлено в README і ноутбуках уроків 02–14 (наприклад, пам’ять в уроці 13, усі ноутбуки уроку 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Назви продуктів.** У всьому англомовному вмісті перейменовано:
  - «Azure AI Foundry» / «Azure AI Studio» → **Microsoft Foundry**
  - «Azure AI Agent Service» → **Microsoft Foundry Agent Service**
  - (Без змін: «Azure OpenAI», «Azure AI Search», «Azure AI Inference» і назви змінних середовища.)
- **Залежності** ([requirements.txt](../../requirements.txt)):
  - Зафіксовано версію `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Зафіксовано версію `openai>=1.108.1` (мінімуму для Responses API).
  - Видалено `azure-ai-inference` (використовувалася лише в перенесених прикладах GitHub Models).
- **Налаштування середовища** ([.env.example](../../.env.example)): видалено змінні GitHub Models (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); додано `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`і необов’язковий параметр `AZURE_OPENAI_API_KEY`; назви оновлено відповідно до Microsoft Foundry.
- **Документація** — Оновлено [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md), а також [STUDY_GUIDE.md](./STUDY_GUIDE.md) для зазначених вище (змінних середовища налаштування, фрагмента перевірки, рекомендацій щодо постачальників і назв).

### Видалено

- інструкції з початку роботи з GitHub Models і змінні середовища з документації з налаштування (замінено на Azure OpenAI / Microsoft Foundry).

### Безпека / Конфіденційність (очищення загальнодоступного вмісту)

- Видалено результати виконання в ноутбуках Jupyter, які розкривали справжній **ідентифікатор підписки Azure**, групи ресурсів / назви ресурсів та ідентифікатор підключення Bing, а також локальні **шляхи до файлів і імена користувачів розробників**, у таких файлах:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Перевірено: у відстежуваному англомовному вмісті не залишилося ключів API, токенів, ідентифікаторів підписок або особистих шляхів (є `GITHUB_TOKEN` посилання, що залишилися, — це токен GitHub Actions у робочих процесах і PAT сервера GitHub MCP у налаштуваннях уроку 11; обидва є належними та не пов’язані з GitHub Models).

### Примітки та відомі обмеження

- **Не запускалися/не компілювалися.** Ці навчальні приклади оновлено для коректності API/і назв; їх не запускали з активними ресурсами Azure, а приклади .NET не компілювали в цьому середовищі. Перевірте їх у власному розгортанні Microsoft Foundry / Azure OpenAI.
- **Розгортання моделі має підтримувати Responses API.** Використовуйте розгортання, наприклад `gpt-4.1-mini`, `gpt-4.1`, або `gpt-5.x` модель. Старіші моделі підтримують основні можливості Responses, але не всі функції.
- **Версія фреймворку агентів.** У прикладах використовується остання версія MAF (`>=1.10.0`). Канонічний виклик створення агента — `client.as_agent(...)`; API перевірено за опублікованою документацією фреймворку та встановленою збіркою. Якщо ви використовуєте іншу фіксовану версію, перевірте наявність методів (`as_agent` порівняно з `create_agent`).
- **Ноутбук робочого процесу 04 уроку 08** навмисно залишає `AzureAIAgentClient` (від `agent-framework-azure-ai`) оскільки в ньому використовуються розміщені інструменти Microsoft Foundry Agent Service (заземлення Bing, інтерпретатор коду); він уже працює на Responses API.
- **.Розгортання за замовчуванням у .NET.** У двох прикладах робочих процесів dotNET уроку 08 раніше була жорстко задана конкретна модель; тепер за замовчуванням використовується `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Якщо для прикладу потрібне мультимодальне/введення зображень, задайте `AZURE_OPENAI_DEPLOYMENT` відповідну модель.
- **Foundry Local** надає сумісну з OpenAI **кінцеву точку Chat Completions** і призначений для локальної розробки; використовуйте Azure OpenAI / Microsoft Foundry, щоб отримати повний набір функцій Responses API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->