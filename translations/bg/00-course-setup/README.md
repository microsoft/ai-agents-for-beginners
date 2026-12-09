# Настройка за курса

## Въведение

В този урок ще разгледаме как да изпълнявате примерния код от курса.

## Свържете се с други обучаващи се и получете помощ

Преди да започнете да клонирате своето хранилище, присъединете се към [Discord канала AI Agents For Beginners](https://aka.ms/ai-agents/discord) за помощ с настройката, въпроси за курса или връзка с други обучаващи се.

## Клонирайте или направете разклонение на това хранилище

За начало клонирайте или направете разклонение на хранилището в GitHub. Така ще имате собствена версия на материалите от курса, в която можете да изпълнявате, тествате и променяте кода!

Можете да направите това, като щракнете върху връзката за <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">разклоняване на хранилището</a>

Вече би трябвало да имате свое разклонение на този курс на следната връзка:

![Разклонено хранилище](../../../translated_images/bg/forked-repo.33f27ca1901baa6a.webp)

### Плитко клониране (препоръчително за работилницата / Codespaces)

  >Пълното хранилище може да е голямо (~3 GB) когато изтеглите цялата история и всички файлове. Ако само участвате в работилницата или ви трябват само няколко папки с уроци, плиткото клониране (или избирателното клониране) изтегля значително по-малко данни.

#### Бързо плитко клониране — минимална история, всички файлове

Заменете `<your-username>` в командите по-долу с URL адреса на вашето разклонение (или с URL адреса на оригиналното хранилище, ако предпочитате).

За да клонирате само историята на последния комит (малко изтегляне):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

За да клонирате конкретен клон:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Частично (избирателно) клониране — минимален брой обекти и само избрани папки

Това използва частично клониране и sparse-checkout (изисква Git 2.25+ и се препоръчва съвременна версия на Git с поддръжка на частично клониране):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Влезте в папката на хранилището:

```bash
cd ai-agents-for-beginners
```

След това посочете кои папки искате (примерът по-долу показва две папки):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

След клонирането и проверката на файловете, ако ви трябват само файловете и искате да освободите място (без историята на Git), изтрийте метаданните на хранилището (💀необратимо — ще загубите всички функции на Git):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Използване на GitHub Codespaces (препоръчително, за да избегнете големи локални изтегляния)

- Създайте нов Codespace за това хранилище чрез [интерфейса на GitHub](https://github.com/codespaces).  

- В терминала на новосъздадения Codespace изпълнете една от командите за плитко/избирателно клониране по-горе, за да прехвърлите само необходимите папки с уроци в работното пространство на Codespace.
- По желание: след клониране в Codespaces премахнете .git, за да освободите допълнително място (вижте командите за премахване по-горе).
- Забележка: Ако предпочитате да отворите хранилището директно в Codespaces (без допълнително клониране), имайте предвид, че Codespaces ще изгради средата devcontainer и все пак може да задели повече ресурси, отколкото са ви необходими.

#### Съвети

- Винаги заменяйте URL адреса за клониране с този на вашето разклонение, ако искате да редактирате/правите комити.
- Ако по-късно ви трябват повече история или файлове, можете да ги извлечете или да настроите sparse-checkout така, че да включва допълнителни папки.

## Изпълнение на кода

Този курс предлага поредица от Jupyter Notebook тетрадки, които можете да изпълнявате, за да придобиете практически опит в изграждането на AI агенти.

Тетрадките за Foundry използват **Microsoft Agent Framework (MAF)**. `FoundryChatClient` изпраща заявки към **Responses API във вашия проект във Foundry**. Агентът и неговите инструменти на Python се изпълняват в ядрото; извикването на `as_agent()` не публикува хостван агент.

Инструкциите по-долу се отнасят за тетрадките `*-python-agent-framework.ipynb` . Другите примери на Python, включително отделните тетрадки за Azure OpenAI и локални модели, имат свои собствени предварителни изисквания.

## Изисквания

- Python 3.12+
  - **ЗАБЕЛЕЖКА**: Ако нямате инсталиран Python3.12, инсталирайте го. След това създайте своята venv среда с python3.12, за да се инсталират правилните версии от файла requirements.txt.
  
    >Пример

    Създайте директория за Python venv:

    ```bash
    python -m venv venv
    ```

    След това активирайте venv средата за:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: За примерния код, използващ .NET, инсталирайте [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) или по-нова версия. След това проверете инсталираната версия на .NET SDK:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Необходим за удостоверяване. Инсталирайте го от [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Абонамент за Azure** — За достъп до Microsoft Foundry и Microsoft Foundry Agent Service.
- **Проект в Microsoft Foundry** — Проект с внедрен модел (например `gpt-5-mini`). Вижте [Стъпка 1](#step-1-create-a-microsoft-foundry-project) по-долу.

В основната директория на това хранилище сме включили файл `requirements.txt` , който съдържа всички Python пакети, необходими за изпълнение на примерния код.

Можете да ги инсталирате, като изпълните следната команда в терминала от основната директория на хранилището:

```bash
pip install -r requirements.txt
```

Препоръчваме да създадете виртуална среда на Python, за да избегнете конфликти и проблеми.

## Настройка на VSCode

Уверете се, че използвате правилната версия на Python във VSCode.

![изображение](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Настройка на Microsoft Foundry и Microsoft Foundry Agent Service

### Стъпка 1: Създайте проект в Microsoft Foundry

За да изпълнявате тетрадките, ви е необходим **проект** в Microsoft Foundry с внедрен модел. Ако вече имате достъп до такъв, преминете към Стъпка 2. В противен случай създайте проекта в текущата среда на Microsoft Foundry; хъб не е необходим.

1. Отидете на [ai.azure.com](https://ai.azure.com) и влезте с вашия акаунт в Azure.
2. Изберете **Create project** и следвайте указанията, за да създадете проекта.
3. В проекта отидете на **Build** → **Models**, изберете поддържан модел и го внедрете.

### Стъпка 2: Получете крайната точка на проекта и името на внедрения модел

От вашия проект в портала на Microsoft Foundry:

- **Крайна точка на проекта** — Отидете на страницата **Overview** и копирайте URL адреса на крайната точка.

![Низ за свързване с проекта](../../../translated_images/bg/project-endpoint.8cf04c9975bbfbf1.webp)

- **Име на внедрения модел** — Отидете на **Build** → **Models**, изберете внедрения модел и запишете името на внедряването му.

### Стъпка 3: Влезте в Azure с `az login`

Изпълнете `az login` в терминал **на машината или в Codespace, където работи ядрото на Jupyter**. Изберете абонамента, съдържащ проекта от Стъпка 1.

#### Лични акаунти в Microsoft

Личен акаунт в Microsoft (като `@hotmail.com` или `@outlook.com`) с безплатен абонамент за Azure или абонамент с плащане според потреблението може да използва тези тетрадки. Не **се** нуждаете от служебен или учебен акаунт или от нов клиент. Вашият абонамент вече е свързан с клиент на Microsoft Entra, често наричан **Default Directory**. Все пак са ви необходими наличен внедрен модел и квота; извикванията към модела може да доведат до такси.

В портала на Azure превключете към директорията, съдържаща вашия абонамент, и копирайте **Microsoft Entra ID → Overview → Tenant ID**. Ако в CLI вече е избран правилният абонамент, `az account show --query tenantId -o tsv` връща същия идентификатор. Заменете заместителите по-долу (включително ъгловите скоби):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Защо `az login`?** Тези тетрадки използват `AzureCliCredential` , така че използват избраната от вас идентичност в CLI, а не друг акаунт, кеширан от редактора. Не е необходим API ключ за модела. Обикновено **не** подавате `--scope`: SDK заявява токен за услугата. Ако CLI изрично поиска да влезете отново за аудиторията на Foundry, използвайте `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Запазете префикса `https://` .

#### Предоставете на обучаващия се достъп до проекта

За да изпълнявате тези тетрадки с вече внедрен модел, използвайте ролята **Foundry User** (преди наричана **Azure AI User**) за **проекта във Foundry**, или еквивалентни разрешения за работа с данни, наследени от родителския му ресурс. Тази роля позволява извеждане на резултати от модели в проекта и изграждане на агенти. Разрешението за преглед или управление на ресурса в Azure само по себе си не предоставя достъп до данните. Създаването на проект и внедряването на модел в Стъпка 1 са отделни административни задачи.

В раздела на проекта **Access control (IAM)**, проверете достъпа на обучаващия се, преди да добавите роля. Ако е необходимо, помолете някого с разрешение да назначава роли в този обхват (например **Owner** в този обхват) да изпълни следната команда. Използвайте **идентификатора на потребителския обект на обучаващия се в клиента на проекта**, а не неговия имейл, идентификатора на клиента или на абонамента. Обучаващият се може да го получи след влизане с `az ad signed-in-user show --query id -o tsv`. Копирайте пълния Azure **идентификатор на ресурса** (завършващ на `/accounts/<account>/projects/<project>`) от свойствата на проекта в портала; това **не** е HTTPS крайната точка.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Това е постоянният идентификатор на ролята, препоръчан в [Microsoft Learn: управление на достъпа до Foundry въз основа на роли](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Изчакайте няколко минути, за да влезе в сила новото назначение.

### Стъпка 4: Създайте своя файл `.env` за настройка

Копирайте примерния файл:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

Отворете `.env` и попълнете следните две стойности:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Променлива | Къде да я намерите |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Портал на Foundry → вашият проект → страницата **Overview** на проекта |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Портал на Foundry → **Build** → **Models** → името на внедряването на вашия модел |
| `AZURE_TENANT_ID` (по избор) | Задайте идентификатора на клиента от Стъпка 3, за да насочите заявките за токени към директорията на проекта. Оставете незададено, за да използвате активната директория в CLI. |

Това е всичко за повечето уроци! Тетрадките ще се удостоверяват автоматично чрез вашата сесия `az login` .

### Стъпка 5: Инсталирайте зависимостите на Python

```bash
pip install -r requirements.txt
```

Изпълнете това във виртуалната среда, която създадохте по-рано, след което изберете тази среда като Jupyter ядро на тетрадката.

### Проверете настройката си

- [ ] Изпълнете `az account show` в средата на ядрото. Сравнете `tenantId` и абонамента `id` с директорията и абонамента, показани за проекта във Foundry в портала на Azure.
- [ ] Изпълнете `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. Времеви печат означава, че Entra е издал токен за Foundry; заявката не извежда самия токен. Това **не** проверява разрешенията за проекта.
- [ ] Отворете ресурса на Foundry и проекта в този абонамент. Сравнете **Overview → Project endpoint** с `AZURE_AI_PROJECT_ENDPOINT` във вашия файл `.env`, включително името на хоста на акаунта и `/api/projects/<project-name>`. Проверете името на внедряването в същия проект. Самият URL адрес не идентифицира абонамента или клиента.
- [ ] След `az login`, `az account set` или редактиране на `.env` рестартирайте ядрото на Jupyter и изпълнете тетрадката от първата клетка. Предварителната проверка проверява конфигурацията и получаването на токен; първото изпълнение на агента проверява достъпа до услугата. Не споделяйте токени или пълния изход с данни за акаунта, когато търсите помощ.

## Допълнителна настройка: Foundry IQ (Azure AI Search; уроци 5 и 16)

Уроци 5 и 16 използват **база от знания в паметта** по подразбиране. Урок 5 никога не се свързва с услуга за търсене. Урок 16 преминава към съществуващ индекс само когато **и двете променливи** `AZURE_SEARCH_SERVICE_ENDPOINT` и `AZURE_SEARCH_API_KEY` са зададени. Той само прави заявки към индекса, затова използвайте **ключ за заявки**, а не администраторски ключ. Вижте [предварителните изисквания за урок 16](../16-deploying-scalable-agents/README.md#prerequisites) за полетата на индекса.

Стъпките за RBAC по-долу се отнасят за отделното ръководство за създаване на индекс и за вашия собствен код. Пропуснете ги за тетрадките на уроците; те не активират Search без ключ в урок 16.

1. **Активирайте достъпа въз основа на роли** за вашата услуга за търсене:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Назначете си необходимите роли** (създаване/зареждане на индекси и изпълнение на заявки):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Добавете крайната точка** във вашия файл `.env` :

| Променлива | Къде да я намерите |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Портал на Azure → вашият ресурс **Azure AI Search** → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | За незадължителната интеграция в урок 16: портал на Azure → вашата услуга за търсене → **Settings** → **Keys** → **Manage query keys** |

> **Защо без ключ?** Администраторските ключове предоставят пълен достъп за запис до вашата услуга за търсене и могат да изтекат чрез файлове `.env` . При RBAC вместо това се използва вашата `az login` идентичност — същият модел на Entra ID без ключ, който използват тетрадките на курса (чрез `AzureCliCredential` / `DefaultAzureCredential`). Вижте [Свързване с Azure AI Search чрез роли](https://learn.microsoft.com/azure/search/search-security-rbac).

Вижте [ръководството за настройка на Azure AI Search](./AzureSearch.md) за пълни примери за създаване на индекси на Python и .NET.

## Допълнителна настройка за тетрадки, които извикват Azure OpenAI директно

Вариантът Azure OpenAI в Урок 2 и бележникът със системно съобщение в Урок 6 извикват директно **Azure OpenAI**, вместо да минават през проект на Foundry. Задайте следните променливи само за примерите, които ги използват; те не са задължителни за `*-python-agent-framework.ipynb`.

| Променлива | Къде да я намерите |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure portal → вашият ресурс **Azure OpenAI** → **Keys and Endpoint** → Endpoint (напр. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Името на внедрения от вас модел (напр. `gpt-5-mini`), който поддържа Responses API |
| `AZURE_OPENAI_API_KEY` | Незадължително — само ако използвате удостоверяване с ключ вместо `az login` / Entra ID |

> Responses API използва стабилната крайна точка `/openai/v1/`, затова не е необходим `api-version`. Влезте с `az login`, за да използвате удостоверяване с Entra ID без ключ.

## Алтернативен доставчик: MiniMax (съвместим с OpenAI)

[MiniMax](https://platform.minimaxi.com/) предоставя модели с голям контекст (до 204K токена) чрез API, съвместим с OpenAI. Тъй като `OpenAIChatClient` на Microsoft Agent Framework работи с всяка крайна точка, съвместима с OpenAI, можете да използвате MiniMax като директна алтернатива за уроците, в които се използва `OpenAIChatClient`.

Добавете тези променливи към файла си `.env`:

| Променлива | Къде да я намерите |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | Използвайте `https://api.minimax.io/v1` (стойността по подразбиране) |
| `MINIMAX_MODEL_ID` | Име на модела за използване (напр. `MiniMax-M3`) |

**Примерни модели**: `MiniMax-M3` (препоръчва се), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (по-бързи отговори). Имената и наличността на моделите може да се променят с времето, а достъпът до даден модел може да зависи от акаунта ви.

Примерите с код, в които се използва `OpenAIChatClient` (напр. работният поток за хотелски резервации в Урок 14), автоматично ще разпознаят и използват конфигурацията ви за MiniMax, когато е зададено `MINIMAX_API_KEY`.

## Алтернативен доставчик: Novita AI (съвместим с OpenAI)

[Novita AI](https://novita.ai/llm-api) предоставя API, съвместим с OpenAI, за езикови модели с отворен код и водещи модели (DeepSeek, Llama, Qwen и други). Тъй като `OpenAIChatClient` на Microsoft Agent Framework работи с всяка крайна точка, съвместима с OpenAI, можете да използвате Novita AI като директна алтернатива на Azure OpenAI или OpenAI.

Добавете тези променливи към файла си `.env`:

| Променлива | Къде да я намерите |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Dashboard](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | Използвайте `https://api.novita.ai/openai/v1` (стойността по подразбиране) |
| `NOVITA_MODEL_ID` | Име на модела за използване (напр. `moonshotai/kimi-k3`) |

**Примерни модели**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI предлага и много други семейства модели с отворен код (Llama, Qwen, GLM и други) — проверете [библиотеката с модели на Novita AI](https://novita.ai/llm-api) за актуалния списък с налични модели и идентификаторите им.

Текущите примери не използват автоматично променливите `NOVITA_*`. За да използвате Novita AI, подайте тези стойности изрично при създаването на `OpenAIChatClient` в примера, който изпълнявате.

## Алтернативен доставчик: Foundry Local (изпълнение на модели на устройството)

[Foundry Local](https://foundrylocal.ai) е олекотена среда за изпълнение, която изтегля, управлява и предоставя езикови модели **изцяло на вашата машина** чрез API, съвместим с OpenAI — не е необходим облак.

Тъй като `OpenAIChatClient` на Microsoft Agent Framework работи с всяка крайна точка, съвместима с OpenAI, Foundry Local е директна локална алтернатива на Azure OpenAI.

**1. Инсталирайте Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Изтеглете и стартирайте модел** (това също стартира локалната услуга):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Инсталирайте Python SDK**, който се използва за зареждане на модела и стартиране на локалната крайна точка:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Насочете Microsoft Agent Framework към локалния си модел:**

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

> **Забележка:** Foundry Local предоставя крайна точка **Chat Completions**, съвместима с OpenAI. Използвайте я за локална разработка и сценарии без интернет връзка. За пълния набор от функции на **Responses API** (състоянието на разговорите и др.) използвайте Azure OpenAI или проект на Microsoft Foundry.

## Допълнителна настройка за Урок 8 (работен поток за Bing Grounding)

Примерът с условен работен поток в Урок 8 използва **Grounding with Bing Search**. За него е необходим отделен платен ресурс на Bing, свързан с проекта ви във Foundry, както и внедрен модел, който поддържа инструмента. Помолете администратор на проекта да осигури и свърже ресурса; на потребителите, които ежедневно работят с бележника, им е необходимо само разрешение за използване на съществуващата връзка към проекта. Вижте [Обосноваване на агенти с инструменти за Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) за актуалните стъпки за настройка.

Задайте тази променлива в `.env`, ако планирате да изпълните примера:

| Променлива | Къде да я намерите |
|----------|-----------------|
| `BING_CONNECTION_ID` | В проекта си във Foundry отворете **Connections**, изберете връзката към Bing Search и копирайте пълния идентификатор на връзката към проекта. Вижте [ръководството за настройка на Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Отстраняване на неизправности

### „Удостоверяването към клиента не бе успешно“ или грешки AADSTS

Проверете директорията на проекта, след което изпълнете `az login --tenant "<tenant-id>"` и изберете отново абонамента му. Ако сте задали `AZURE_TENANT_ID`, той трябва да съвпада. Изпълнете всяка заявка за интерактивно многофакторно удостоверяване или съгласие. Ако грешката продължава, използвайте конкретния код AADSTS, за да я диагностицирате; създаването на нова директория не предоставя достъп до съществуващия проект.

### 401 или 403 PermissionDenied

**401** обикновено означава, че услугата не е приела токена: проверете влизането в системата, клиента, крайната точка на проекта и аудиторията на токена в [Проверка на настройката](#verify-your-setup). **403** след успешно получаване на токена обикновено означава, че на влезлия в системата принципал му липсва ролята **Foundry User** за този проект. Преди да опитате отново, проверете ефективното назначение, обхвата и времето за разпространение на промените. Успешно директно извикване на модел в Azure OpenAI не доказва достъп до Foundry Agent Service.

### Терминалът работи, но бележникът не

В VS Code използвайте **Select Kernel**, за да изберете средата на Python, в която сте инсталирали `requirements.txt`. Ако не сте сигурни, проверете `import sys; print(sys.executable)` в бележника. Локалният терминал, отдалеченото ядро и Codespace може да имат различни CLI сесии. Влезте в системата от средата, в която работи ядрото, проверете дали остарели променливи на обвивката не заместват `.env`, рестартирайте ядрото и изпълнете отново кода, като започнете от първата клетка. Акаунтът в Azure във VS Code може да се различава от `az account show`; тези бележници умишлено използват последния.

Ако в друг пример се използва `DefaultAzureCredential`, [веригата от удостоверения](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) може да избере преди CLI принципал на услугата, конфигуриран в средата, управлявана самоличност или кеширана самоличност във VS Code. Проверете коя самоличност има роля в проекта. За локално упражнение, базирано на CLI, използвайте `AzureCliCredential`, вместо да задавате разрешения на нежелана самоличност.

### Прозорецът за влизане не работи в Windows или не може да се отвори отдалечено

При грешка на Windows Web Account Manager (WAM) опитайте влизане през браузър: изпълнете `az config set core.enable_broker_on_windows=false`, след което `az login --tenant "<tenant-id>"`. Върнете настройката на `true`, за да възстановите WAM. За Codespaces, SSH или друга среда без браузър изпълнете `az login --tenant "<tenant-id>" --use-device-code` **в отдалечения терминал** и следвайте инструкциите. Вижте [интерактивно влизане в Azure CLI](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### Грешки при проверка на SSL сертификат в macOS

Ако използвате macOS и възникне грешка от следния тип:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Това е известен проблем с Python в macOS, при който системните SSL сертификати не се считат автоматично за надеждни. Опитайте следните решения по ред:

**Вариант 1: Изпълнете скрипта Install Certificates на Python (препоръчва се)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Вариант 2: Инсталирайте и използвайте `truststore`**

```bash
pip install truststore
```

След това добавете следното в началото на бележника или скрипта си, преди да правите мрежови заявки:

```python
import truststore
truststore.inject_into_ssl()
```

## Имате затруднения?

Ако срещнете проблеми при изпълнението на тази настройка, присъединете се към нашия <a href="https://discord.gg/kzRShWzttr" target="_blank">Discord на общността Azure AI</a> или <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">създайте проблем</a>.

## Следващ урок

Вече сте готови да изпълните кода за този курс. Приятно учене за света на AI агентите!

[Въведение в AI агентите и случаите на употреба на агенти](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->