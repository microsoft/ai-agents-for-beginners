# Налаштування курсу

## Вступ

У цьому уроці ви дізнаєтеся, як запускати приклади коду з цього курсу.

## Приєднуйтеся до інших учасників і отримуйте допомогу

Перш ніж клонувати репозиторій, приєднайтеся до [каналу AI Agents For Beginners у Discord](https://aka.ms/ai-agents/discord) щоб отримати допомогу з налаштуванням, поставити запитання про курс або поспілкуватися з іншими учасниками.

## Клонуйте цей репозиторій або створіть його форк

Для початку клонуйте репозиторій GitHub або створіть його форк. Так ви отримаєте власну версію матеріалів курсу, у якій зможете запускати, тестувати й змінювати код!

Це можна зробити, натиснувши посилання для <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">створення форка репозиторію</a>

Тепер ваша власна копія курсу має бути доступна за таким посиланням:

![Форк репозиторію](../../../translated_images/uk/forked-repo.33f27ca1901baa6a.webp)

### Поверхневе клонування (рекомендовано для практичного заняття / Codespaces)

  >Повний репозиторій може бути великим (~3 ГБ) якщо завантажити всю історію та всі файли. Якщо ви лише берете участь у практичному занятті або вам потрібні лише кілька папок уроків, поверхневе клонування (або вибіркове клонування) завантажує значно менше даних.

#### Швидке поверхневе клонування — мінімальна історія, усі файли

Замініть `<your-username>` у наведених нижче командах на URL вашого форка (або URL вихідного репозиторію, якщо бажаєте).

Щоб клонувати лише історію останнього коміту (невеликий обсяг завантаження):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Щоб клонувати певну гілку:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Часткове (вибіркове) клонування — мінімум blob-об'єктів і лише вибрані папки

Тут використовуються часткове клонування та sparse-checkout (потрібен Git 2.25+; рекомендовано сучасну версію Git із підтримкою часткового клонування):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Перейдіть до папки репозиторію:

```bash
cd ai-agents-for-beginners
```

Потім укажіть потрібні папки (у прикладі нижче наведено дві папки):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Якщо після клонування та перевірки файлів вам потрібні лише файли і ви хочете звільнити місце (без історії Git), видаліть метадані репозиторію (💀незворотно — ви втратите всі функції Git):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Використання GitHub Codespaces (рекомендовано, щоб уникнути великого локального завантаження)

- Створіть новий Codespace для цього репозиторію через [інтерфейс GitHub](https://github.com/codespaces).  

- У терміналі щойно створеного Codespace виконайте одну з наведених вище команд поверхневого/вибіркового клонування, щоб перенести до робочого простору Codespace лише потрібні папки уроків.
- Необов'язково: після клонування в Codespaces видаліть .git, щоб звільнити додаткове місце (див. команди видалення вище).
- Примітка: якщо ви бажаєте відкрити репозиторій безпосередньо в Codespaces (без додаткового клонування), майте на увазі, що Codespaces створить середовище devcontainer і все одно може надати більше ресурсів, ніж вам потрібно.

#### Поради

- Завжди замінюйте URL клонування на URL свого форка, якщо хочете редагувати файли/створювати коміти.
- Якщо згодом вам знадобиться більше історії або файлів, ви можете завантажити їх або налаштувати sparse-checkout для включення додаткових папок.

## Запуск коду

Цей курс містить низку блокнотів Jupyter, які можна запускати, щоб отримати практичний досвід створення ШІ-агентів.

Блокноти Foundry використовують **Microsoft Agent Framework (MAF)**. `FoundryChatClient` надсилає запити до **Responses API у вашому проєкті Foundry**. Агент і його інструменти Python працюють у ядрі; виклик `as_agent()` не публікує розміщеного агента.

Наведені нижче інструкції стосуються блокнотів `*-python-agent-framework.ipynb` . Інші приклади Python, зокрема окремі блокноти Azure OpenAI та локальних моделей, мають власні попередні вимоги.

## Вимоги

- Python 3.12+
  - **ПРИМІТКА**: Якщо у вас не встановлено Python 3.12, обов'язково встановіть його. Потім створіть venv за допомогою python3.12, щоб забезпечити встановлення правильних версій із файлу requirements.txt.
  
    >Приклад

    Створіть каталог Python venv:

    ```bash
    python -m venv venv
    ```

    Потім активуйте середовище venv для:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: для прикладів коду з .NET обов'язково встановіть [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) або новішу версію. Потім перевірте встановлену версію .NET SDK:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — потрібен для автентифікації. Установіть за адресою [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Підписка Azure** — для доступу до Microsoft Foundry та Microsoft Foundry Agent Service.
- **Проєкт Microsoft Foundry** — проєкт із розгорнутою моделлю (наприклад, `gpt-5-mini`). Див. [Крок 1](#step-1-create-a-microsoft-foundry-project) нижче.

Ми додали файл `requirements.txt` до кореня цього репозиторію; він містить усі пакети Python, потрібні для запуску прикладів коду.

Їх можна встановити, виконавши таку команду в терміналі з кореня репозиторію:

```bash
pip install -r requirements.txt
```

Рекомендуємо створити віртуальне середовище Python, щоб уникнути конфліктів і проблем.

## Налаштування VSCode

Переконайтеся, що у VSCode використовується правильна версія Python.

![зображення](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Налаштування Microsoft Foundry та Microsoft Foundry Agent Service

### Крок 1: Створіть проєкт Microsoft Foundry

Для запуску блокнотів вам потрібен **проєкт** Microsoft Foundry із розгорнутою моделлю. Якщо ви вже маєте доступ до такого проєкту, перейдіть до кроку 2. Інакше створіть проєкт у поточному інтерфейсі Microsoft Foundry; хаб не потрібен.

1. Перейдіть на [ai.azure.com](https://ai.azure.com) і ввійдіть за допомогою облікового запису Azure.
2. Виберіть **Create project** і дотримуйтеся вказівок, щоб створити проєкт.
3. У проєкті перейдіть до **Build** → **Models**, виберіть підтримувану модель і розгорніть її.

### Крок 2: Отримайте кінцеву точку проєкту та ім'я розгортання моделі

У своєму проєкті на порталі Microsoft Foundry:

- **Кінцева точка проєкту** — перейдіть на сторінку **Overview** і скопіюйте URL кінцевої точки.

![Рядок підключення проєкту](../../../translated_images/uk/project-endpoint.8cf04c9975bbfbf1.webp)

- **Ім'я розгортання моделі** — перейдіть до **Build** → **Models**, виберіть розгорнуту модель і запишіть ім'я її розгортання.

### Крок 3: Увійдіть до Azure за допомогою `az login`

Виконайте `az login` у терміналі **на комп'ютері або в Codespace, де працює ваше ядро Jupyter**. Виберіть підписку, що містить проєкт із кроку 1.

#### Особисті облікові записи Microsoft

Особистий обліковий запис Microsoft (наприклад, `@hotmail.com` або `@outlook.com`) із безкоштовною підпискою Azure або підпискою з оплатою за використання може використовувати ці блокноти. Вам **не** потрібен робочий чи навчальний обліковий запис або новий клієнт. Ваша підписка вже пов'язана з клієнтом Microsoft Entra, який часто називається **Default Directory**. Вам усе одно потрібні доступне розгортання моделі та квота; виклики моделі можуть бути платними.

На порталі Azure перейдіть до каталогу, що містить вашу підписку, і скопіюйте **Microsoft Entra ID → Overview → Tenant ID**. Якщо в CLI вже вибрано правильну підписку, `az account show --query tenantId -o tsv` повертає той самий ідентифікатор. Замініть наведені нижче заповнювачі (включно з кутовими дужками):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Чому `az login`?** Ці блокноти використовують `AzureCliCredential` тому вони застосовують вибраний вами обліковий запис CLI, а не інший обліковий запис, збережений у кеші редактора. Ключ API моделі не потрібен. Зазвичай **не** потрібно передавати `--scope`: SDK запитує токен для служби. Якщо CLI явно просить вас знову ввійти для аудиторії Foundry, використайте `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Збережіть префікс `https://` .

#### Надайте учаснику доступ до проєкту

Щоб запускати ці блокноти з наявним розгортанням, використовуйте роль **Foundry User** (раніше **Azure AI User**) для **проєкту Foundry**, або еквівалентні дозволи на роботу з даними, успадковані від його батьківського ресурсу. Ця роль дає змогу виконувати інференс у проєкті та створювати агентів. Дозвіл на перегляд або керування ресурсом Azure сам по собі не надає доступу до даних. Створення проєкту та розгортання моделі на кроці 1 — окремі адміністративні завдання.

У розділі проєкту **Access control (IAM)**, перевірте доступ учасника, перш ніж додавати роль. За потреби попросіть когось із дозволом призначати ролі в цій області (наприклад, користувача з роллю **Owner** у цій області) виконати таку команду. Використовуйте **ідентифікатор об'єкта користувача учасника в клієнті проєкту**, а не його електронну адресу, ідентифікатор клієнта чи підписки. Учасник може отримати його після входу за допомогою `az ad signed-in-user show --query id -o tsv`. Скопіюйте повний Azure **ідентифікатор ресурсу** (що закінчується на `/accounts/<account>/projects/<project>`) із властивостей проєкту на порталі; це **не** кінцева точка HTTPS.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Це стабільний ідентифікатор ролі, рекомендований у [Microsoft Learn: керування доступом на основі ролей для Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Зачекайте кілька хвилин, доки нове призначення набуде чинності.

### Крок 4: Створіть файл `.env` для свого проєкту

Скопіюйте файл прикладу:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

Відкрийте `.env` і заповніть ці два значення:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Змінна | Де знайти |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Портал Foundry → ваш проєкт → сторінка **Overview** проєкту |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Портал Foundry → **Build** → **Models** → ім'я розгортання вашої розгорнутої моделі |
| `AZURE_TENANT_ID` (необов'язково) | Установіть ідентифікатор клієнта з кроку 3, щоб прив'язати запити токенів до каталогу проєкту. Залиште незаданим, щоб використовувати активний каталог CLI. |

Для більшості уроків це все! Блокноти автоматично автентифікуватимуться через ваш сеанс `az login` .

### Крок 5: Установіть залежності Python

```bash
pip install -r requirements.txt
```

Виконайте цю команду у віртуальному середовищі, створеному раніше, а потім виберіть це середовище як ядро Jupyter для блокнота.

### Перевірте налаштування

- [ ] Виконайте `az account show` у середовищі ядра. Порівняйте `tenantId` і підписку `id` з каталогом і підпискою, зазначеними для проєкту Foundry на порталі Azure.
- [ ] Виконайте `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. Позначка часу означає, що Entra видав токен Foundry; запит не виводить сам токен. Це **не** перевіряє дозволи проєкту.
- [ ] Відкрийте ресурс Foundry і проєкт у цій підписці. Порівняйте значення **Overview → Project endpoint** зі значенням `AZURE_AI_PROJECT_ENDPOINT` у вашому файлі `.env`, включно з іменем хоста облікового запису та `/api/projects/<project-name>`. Перевірте ім'я розгортання в тому самому проєкті. Сам URL не визначає підписку або клієнта.
- [ ] Після виконання `az login`, `az account set` або редагування `.env` перезапустіть ядро Jupyter, а потім запустіть блокнот із першої комірки. Попередня перевірка перевіряє конфігурацію та отримання токена; перший запуск агента перевіряє доступ до служби. Звертаючись по допомогу, не надавайте токени або вивід даних облікового запису без приховування конфіденційної інформації.

## Необов'язкове налаштування: Foundry IQ (Azure AI Search; уроки 5 і 16)

Уроки 5 і 16 за замовчуванням використовують **базу знань у пам'яті** . Урок 5 ніколи не звертається до служби Search. Урок 16 переходить на наявний індекс, лише коли задано **обидві змінні** `AZURE_SEARCH_SERVICE_ENDPOINT` і `AZURE_SEARCH_API_KEY` . Він лише запитує індекс, тому використовуйте **ключ запиту**, а не ключ адміністратора. Вимоги до полів індексу див. у розділі [попередні вимоги уроку 16](../16-deploying-scalable-agents/README.md#prerequisites) .

Наведені нижче кроки RBAC стосуються окремого посібника зі створення індексу та вашого власного коду. Пропустіть їх для блокнотів уроків; вони не вмикають безключовий доступ до Search в уроці 16.

1. **Увімкніть доступ на основі ролей** у своїй службі пошуку:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Призначте собі необхідні ролі** (створення/завантаження індексів і виконання запитів):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Додайте кінцеву точку** до свого файлу `.env` :

| Змінна | Де знайти |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Портал Azure → ваш ресурс **Azure AI Search** → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | Для необов'язкової інтеграції в уроці 16: портал Azure → ваша служба пошуку → **Settings** → **Keys** → **Manage query keys** |

> **Чому без ключа?** Ключі адміністратора надають повний доступ на запис до служби пошуку та можуть витекти через файли `.env` . З RBAC натомість використовується ваш обліковий запис `az login` — той самий безключовий підхід Entra ID, який використовують блокноти курсу (через `AzureCliCredential` / `DefaultAzureCredential`). Див. [Підключення до Azure AI Search за допомогою ролей](https://learn.microsoft.com/azure/search/search-security-rbac).

Див. повні приклади створення індексу на Python і .NET у [посібнику з налаштування Azure AI Search](./AzureSearch.md) .

## Додаткове налаштування для блокнотів, які викликають Azure OpenAI безпосередньо

Варіант Azure OpenAI в уроці 2 та ноутбук із системним повідомленням в уроці 6 викликають **Azure OpenAI** безпосередньо, а не через проєкт Foundry. Установлюйте наведені нижче змінні лише для прикладів, у яких вони використовуються; для `*-python-agent-framework.ipynb` вони не потрібні.

| Змінна | Де її знайти |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Портал Azure → ваш ресурс **Azure OpenAI** → **Ключі та кінцева точка** → Кінцева точка (наприклад, `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Назва розгорнутої моделі (наприклад, `gpt-5-mini`), яка підтримує Responses API |
| `AZURE_OPENAI_API_KEY` | Необов’язково — лише якщо ви використовуєте автентифікацію за ключем замість `az login` / Entra ID |

> Responses API використовує стабільну кінцеву точку `/openai/v1/`, тому `api-version` не потрібен. Увійдіть за допомогою `az login`, щоб використовувати автентифікацію Entra ID без ключа.

## Альтернативний постачальник: MiniMax (сумісний з OpenAI)

[MiniMax](https://platform.minimaxi.com/) надає моделі з великим контекстом (до 204K токенів) через API, сумісний з OpenAI. Оскільки `OpenAIChatClient` Microsoft Agent Framework працює з будь-якою кінцевою точкою, сумісною з OpenAI, ви можете використовувати MiniMax як безпосередню альтернативу для уроків, у яких використовується `OpenAIChatClient`.

Додайте ці змінні до файлу `.env`:

| Змінна | Де її знайти |
|----------|-----------------|
| `MINIMAX_API_KEY` | [Платформа MiniMax](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | Використовуйте `https://api.minimax.io/v1` (значення за замовчуванням) |
| `MINIMAX_MODEL_ID` | Назва моделі для використання (наприклад, `MiniMax-M3`) |

**Приклади моделей**: `MiniMax-M3` (рекомендована), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (швидші відповіді). Назви й доступність моделей можуть змінюватися з часом, а доступ до певної моделі може залежати від вашого облікового запису.

Зразки коду, у яких використовується `OpenAIChatClient` (наприклад, робочий процес бронювання готелю з уроку 14), автоматично виявлять і використають вашу конфігурацію MiniMax, якщо задано `MINIMAX_API_KEY`.

## Альтернативний постачальник: Novita AI (сумісний з OpenAI)

[Novita AI](https://novita.ai/llm-api) надає API, сумісний з OpenAI, для моделей LLM з відкритим кодом і передових моделей (DeepSeek, Llama, Qwen та інших). Оскільки `OpenAIChatClient` Microsoft Agent Framework працює з будь-якою кінцевою точкою, сумісною з OpenAI, ви можете використовувати Novita AI як безпосередню альтернативу Azure OpenAI або OpenAI.

Додайте ці змінні до файлу `.env`:

| Змінна | Де її знайти |
|----------|-----------------|
| `NOVITA_API_KEY` | [Панель керування Novita AI](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | Використовуйте `https://api.novita.ai/openai/v1` (значення за замовчуванням) |
| `NOVITA_MODEL_ID` | Назва моделі для використання (наприклад, `moonshotai/kimi-k3`) |

**Приклади моделей**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI також розміщує багато інших сімейств моделей з відкритим кодом (Llama, Qwen, GLM та інші) — перегляньте [бібліотеку моделей Novita AI](https://novita.ai/llm-api), щоб побачити поточний список доступних моделей та їхні ідентифікатори.

Поточні зразки не використовують змінні `NOVITA_*` автоматично. Щоб використовувати Novita AI, явно передайте ці значення під час створення `OpenAIChatClient` у зразку, який ви запускаєте.

## Альтернативний постачальник: Foundry Local (запуск моделей на пристрої)

[Foundry Local](https://foundrylocal.ai) — це легке середовище виконання, яке завантажує, керує та обслуговує мовні моделі **безпосередньо на вашому комп’ютері** через API, сумісний з OpenAI, — без потреби у хмарі.

Оскільки `OpenAIChatClient` Microsoft Agent Framework працює з будь-якою кінцевою точкою, сумісною з OpenAI, Foundry Local є безпосередньою локальною альтернативою Azure OpenAI.

**1. Установіть Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Завантажте та запустіть модель** (це також запускає локальну службу):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Установіть Python SDK**, який використовується для завантаження моделі та запуску локальної кінцевої точки:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Спрямуйте Microsoft Agent Framework на локальну модель:**

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from agent_framework.openai import OpenAIChatCompletionClient

# Downloads (if needed) and loads the model, then starts the local OpenAI-compatible web service.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("phi-4-mini")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()

# Foundry Local serves the Chat Completions API, so use the Chat Completions client.
chat_client = OpenAIChatCompletionClient(
    base_url=manager.urls[0].rstrip("/") + "/v1",   # e.g. http://127.0.0.1:<port>/v1
    api_key="not-required",                          # Foundry Local does not check the key
    model=model.id,
)

agent = chat_client.as_agent(
    name="LocalAgent",
    instructions="You are a helpful assistant running fully on-device.",
)
```

> **Примітка:** Foundry Local надає кінцеву точку **Chat Completions**, сумісну з OpenAI. Використовуйте її для локальної розробки та сценаріїв без підключення до мережі. Щоб отримати повний набір функцій **Responses API** (розмови зі збереженням стану тощо), використовуйте Azure OpenAI або проєкт Microsoft Foundry.

## Додаткове налаштування для уроку 8 (робочий процес Bing Grounding)

У зразку умовного робочого процесу з уроку 8 використовується **Grounding with Bing Search**. Для цього потрібен окремий платний ресурс Bing, підключений до вашого проєкту Foundry, а також розгортання моделі, що підтримує цей інструмент. Попросіть адміністратора проєкту підготувати ресурс і підключити його; для щоденної роботи з ноутбуком потрібен лише дозвіл на використання наявного підключення проєкту. Поточні інструкції з налаштування див. у розділі [Агенти Grounding з інструментами Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools).

Якщо плануєте запускати зразок, задайте цю змінну у файлі `.env`:

| Змінна | Де її знайти |
|----------|-----------------|
| `BING_CONNECTION_ID` | У проєкті Foundry відкрийте **Підключення**, виберіть підключення Bing Search і скопіюйте повний ідентифікатор підключення проєкту. Див. [посібник із налаштування Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Усунення несправностей

### «Не вдалося виконати автентифікацію в клієнті» або помилки AADSTS

Перевірте каталог проєкту, а потім запустіть `az login --tenant "<tenant-id>"` і знову виберіть його підписку. Якщо ви задали `AZURE_TENANT_ID`, його значення має збігатися. Пройдіть будь-який інтерактивний запит MFA або надання згоди. Якщо помилка не зникає, скористайтеся конкретним кодом AADSTS, щоб діагностувати проблему; створення нового каталогу не надає доступу до наявного проєкту.

### 401 або 403 PermissionDenied

**401** зазвичай означає, що служба не прийняла токен: перевірте вхід, клієнт, кінцеву точку проєкту та аудиторію токена в розділі [Перевірка налаштувань](#verify-your-setup). **403** після успішного отримання токена зазвичай означає, що підписаному суб’єкту бракує ролі **Foundry User** у цьому проєкті. Перш ніж повторити спробу, перевірте ефективне призначення ролі, область дії та час поширення змін. Успішний прямий виклик моделі Azure OpenAI не підтверджує доступ до Foundry Agent Service.

### Термінал працює, а ноутбук — ні

У VS Code скористайтеся командою **Вибрати ядро**, щоб вибрати середовище Python, у якому ви встановили `requirements.txt`. Якщо не впевнені, перевірте `import sys; print(sys.executable)` у ноутбуці. Локальний термінал, віддалене ядро та Codespace можуть використовувати різні сеанси CLI. Увійдіть у систему там, де працює ядро, перевірте, чи не перевизначають застарілі змінні оболонки значення `.env`, перезапустіть ядро та виконайте команди з першої комірки. Обліковий запис Azure у VS Code може відрізнятися від `az account show`; у цих ноутбуках навмисно використовується останній.

Якщо інший зразок використовує `DefaultAzureCredential`, [його ланцюжок облікових даних](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) може вибрати налаштований у середовищі суб’єкт-службу, керовану ідентичність або кешовану ідентичність VS Code, перш ніж звернутися до CLI. Перевірте, якій ідентичності призначено роль проєкту. Для локальної вправи на основі CLI використовуйте `AzureCliCredential`, а не призначайте дозволи ненавмисно вибраній ідентичності.

### Вікно входу не працює у Windows або не відкривається віддалено

У разі помилки Windows Web Account Manager (WAM) спробуйте ввійти через браузер: запустіть `az config set core.enable_broker_on_windows=false`, а потім `az login --tenant "<tenant-id>"`. Щоб відновити WAM, поверніть параметру значення `true`. У Codespaces, SSH або іншому середовищі без браузера запустіть `az login --tenant "<tenant-id>" --use-device-code` **у віддаленому терміналі** та дотримуйтеся вказівок. Див. [інтерактивний вхід до Azure CLI](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### Помилки перевірки SSL-сертифіката в macOS

Якщо ви працюєте в macOS і зіткнулися з помилкою на зразок:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Це відома проблема Python у macOS: системні SSL-сертифікати не довіряються автоматично. Спробуйте наведені нижче рішення по порядку:

**Варіант 1: Запустіть скрипт Python для встановлення сертифікатів (рекомендовано)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Варіант 2: Установіть і використовуйте `truststore`**

```bash
pip install truststore
```

Потім додайте наведений нижче код на початку ноутбука або скрипту, перш ніж виконувати будь-які мережеві виклики:

```python
import truststore
truststore.inject_into_ssl()
```

## Не виходить?

Якщо під час налаштування виникли проблеми, приєднуйтеся до нашого <a href="https://discord.gg/kzRShWzttr" target="_blank">спільноти Azure AI у Discord</a> або <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">створіть запит про проблему</a>.

## Наступний урок

Тепер ви готові запускати код цього курсу. Бажаємо цікавого навчання про світ агентів ШІ! 

[Вступ до агентів ШІ та сценарії їх використання](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->