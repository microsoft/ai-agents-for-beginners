# Подешавање курса

## Увод

У овој лекцији ћете научити како да покренете примере кода из овог курса.

## Придружите се другим полазницима и потражите помоћ

Пре него што почнете да клонирате репозиторијум, придружите се [Discord каналу AI Agents For Beginners](https://aka.ms/ai-agents/discord) за помоћ око подешавања, питања о курсу или повезивање са другим полазницима.

## Клонирајте или форкујте овај репозиторијум

За почетак, клонирајте или форкујте GitHub репозиторијум. Тако ћете направити сопствену верзију материјала курса, у којој можете да покрећете, тестирате и мењате код!

То можете да урадите кликом на везу за <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">форковање репозиторијума</a>

Сада би требало да имате сопствену форковану верзију овог курса на следећој вези:

![Форковани репозиторијум](../../../translated_images/sr/forked-repo.33f27ca1901baa6a.webp)

### Плитко клонирање (препоручено за радионицу / Codespaces)

  >Комплетан репозиторијум може бити велик (~3 GB) када преузмете целу историју и све датотеке. Ако само учествујете у радионици или вам је потребно само неколико директоријума са лекцијама, плитко клонирање (или селективно клонирање) преузима знатно мање података.

#### Брзо плитко клонирање — минимална историја, све датотеке

Замените `<your-username>` у наредним командама URL адресом свог форка (или URL адресом изворног репозиторијума, ако желите).

Да бисте клонирали само најновији комит (мало преузимање):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Да бисте клонирали одређену грану:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Делимично (селективно) клонирање — минималан број blob објеката и само изабрани директоријуми

Ово користи делимично клонирање и sparse-checkout (потребан је Git 2.25+, а препоручује се новија верзија Git-а са подршком за делимично клонирање):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Пређите у директоријум репозиторијума:

```bash
cd ai-agents-for-beginners
```

Затим наведите жељене директоријуме (пример испод приказује два директоријума):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Ако вам након клонирања и провере датотека требају само датотеке и желите да ослободите простор (без git историје), избришите метаподатке репозиторијума (💀неповратно — изгубићете све Git функције):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Коришћење GitHub Codespaces (препоручено како бисте избегли велика локална преузимања)

- Направите нови Codespace за овај репозиторијум преко [GitHub интерфејса](https://github.com/codespaces).  

- У терминалу новонаправљеног Codespace окружења покрените једну од горњих команди за плитко/селективно клонирање да бисте у радни простор Codespace окружења преузели само потребне директоријуме са лекцијама.
- Опционално: након клонирања у Codespaces окружењу уклоните .git да бисте ослободили додатни простор (погледајте горње команде за уклањање).
- Напомена: Ако желите да отворите репозиторијум директно у Codespaces окружењу (без додатног клонирања), имајте у виду да ће Codespaces направити devcontainer окружење и можда ипак доделити више ресурса него што вам је потребно.

#### Савети

- Увек замените URL за клонирање адресом свог форка ако желите да уређујете/правите комите.
- Ако вам касније затреба више историје или датотека, можете их преузети или прилагодити sparse-checkout тако да укључи додатне директоријуме.

## Покретање кода

Овај курс нуди низ Jupyter бележница које можете да покренете како бисте стекли практично искуство у прављењу AI агената.

Foundry бележнице користе **Microsoft Agent Framework (MAF)**. `FoundryChatClient` шаље захтеве ка **Responses API интерфејсу у вашем Foundry пројекту**. Агент и његови Python алати раде у кернелу; позивање `as_agent()` не објављује хостованог агента.

Упутства у наставку важе за `*-python-agent-framework.ipynb` бележнице. Други Python примери, укључујући засебне Azure OpenAI бележнице и бележнице за локалне моделе, имају сопствене предуслове.

## Захтеви

- Python 3.12+
  - **НАПОМЕНА**: Ако немате инсталиран Python3.12, обавезно га инсталирајте. Затим направите venv помоћу python3.12 да бисте обезбедили инсталирање исправних верзија из датотеке requirements.txt.
  
    >Пример

    Направите директоријум за Python venv:

    ```bash
    python -m venv venv
    ```

    Затим активирајте venv окружење за:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: За примере кода који користе .NET, обавезно инсталирајте [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) или новију верзију. Затим проверите инсталирану верзију .NET SDK-а:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Потребан за потврду идентитета. Инсталирајте га са [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure претплата** — За приступ услугама Microsoft Foundry и Microsoft Foundry Agent Service.
- **Microsoft Foundry пројекат** — Пројекат са распоређеним моделом (нпр. `gpt-5-mini`). Погледајте [корак 1](#step-1-create-a-microsoft-foundry-project) испод.

Укључили смо датотеку `requirements.txt` у коренски директоријум овог репозиторијума која садржи све Python пакете потребне за покретање примера кода.

Можете да их инсталирате покретањем следеће команде у терминалу, из коренског директоријума репозиторијума:

```bash
pip install -r requirements.txt
```

Препоручујемо да направите Python виртуелно окружење како бисте избегли сукобе и проблеме.

## Подешавање VSCode-а

Уверите се да користите исправну верзију Python-а у VSCode-у.

![слика](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Подешавање услуга Microsoft Foundry и Microsoft Foundry Agent Service

### Корак 1: Направите Microsoft Foundry пројекат

Потребан вам је Microsoft Foundry **пројекат** са распоређеним моделом да бисте покренули бележнице. Ако већ имате приступ таквом пројекту, пређите на корак 2. У супротном, направите пројекат у актуелном Microsoft Foundry окружењу; чвориште није потребно.

1. Идите на [ai.azure.com](https://ai.azure.com) и пријавите се својим Azure налогом.
2. Изаберите **Create project** и пратите упутства за прављење пројекта.
3. У пројекту идите на **Build** → **Models**, изаберите подржани модел и распоредите га.

### Корак 2: Преузмите крајњу тачку пројекта и назив распоређеног модела

У свом пројекту на Microsoft Foundry порталу:

- **Крајња тачка пројекта** — Идите на страницу **Overview** и копирајте URL адресу крајње тачке.

![Ниска за повезивање са пројектом](../../../translated_images/sr/project-endpoint.8cf04c9975bbfbf1.webp)

- **Назив распоређеног модела** — Идите на **Build** → **Models**, изаберите распоређени модел и забележите назив његовог распоређивања.

### Корак 3: Пријавите се на Azure помоћу `az login`

Покрените `az login` у терминалу **на рачунару или у Codespace окружењу које покреће ваш Jupyter кернел**. Изаберите претплату која садржи пројекат из корака 1.

#### Лични Microsoft налози

Лични Microsoft налог (као што је `@hotmail.com` или `@outlook.com`) са бесплатном Azure претплатом или претплатом са плаћањем по потрошњи може да користи ове бележнице. Пословни или школски налог, као ни нови закупац, **нису** вам потребни. Ваша претплата је већ повезана са Microsoft Entra закупцем, који се често назива **Default Directory**. И даље су вам потребни доступан распоређени модел и квота; позиви модела могу се наплаћивати.

На Azure порталу пређите у директоријум који садржи вашу претплату и копирајте **Microsoft Entra ID → Overview → Tenant ID**. Ако је у CLI-ју већ изабрана исправна претплата, `az account show --query tenantId -o tsv` даје исти ID. Замените чуваре места испод (укључујући угласте заграде):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Зашто `az login`?** Ове бележнице користе `AzureCliCredential` па зато користе CLI идентитет који сте изабрали, а не неки други налог кеширан у уређивачу. API кључ за модел није потребан. Обично **не** прослеђујете `--scope`: SDK тражи токен за услугу. Ако CLI изричито затражи да се поново пријавите за Foundry публику, користите `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Задржите префикс `https://` у адреси.

#### Омогућите полазнику приступ пројекту

Да бисте покренули ове бележнице са постојећим распоређеним моделом, користите улогу **Foundry User** (раније **Azure AI User**) на **Foundry пројекту**, или еквивалентне дозволе за раван података наслеђене од његовог надређеног ресурса. Ова улога подржава закључивање у пројекту и прављење агената. Дозвола за преглед или управљање Azure ресурсом сама по себи не даје приступ равни података. Прављење пројекта и распоређивање модела у кораку 1 засебни су административни задаци.

У одељку пројекта **Access control (IAM)**, проверите приступ полазника пре додавања улоге. Ако је потребно, замолите некога ко има дозволу да додељује улоге у том опсегу (на пример, некога ко тамо има улогу **Owner** у том опсегу) да покрене следећу команду. Користите полазников **ID корисничког објекта у закупцу пројекта**, а не његову адресу е-поште, ID закупца или ID претплате. Полазник га након пријављивања може добити помоћу `az ad signed-in-user show --query id -o tsv`. Копирајте пун Azure **ID ресурса** (завршава се са `/accounts/<account>/projects/<project>`) из својстава пројекта на порталу; то **није** HTTPS крајња тачка.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Ово је стабилни ID улоге препоручен у документацији [Microsoft Learn: контрола приступа заснована на улогама за Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Сачекајте неколико минута да нова додела ступи на снагу.

### Корак 4: Направите своју `.env` датотеку

Копирајте датотеку са примером:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

Отворите `.env` и попуните ове две вредности:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Променљива | Где је пронаћи |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry портал → ваш пројекат → страница **Overview** на порталу |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry портал → **Build** → **Models** → назив распоређивања вашег модела |
| `AZURE_TENANT_ID` (опционално) | Поставите на ID закупца из корака 3 да бисте захтеве за токен усмерили на директоријум пројекта. Оставите непостављено да бисте користили активни CLI директоријум. |

То је све за већину лекција! Бележнице ће аутоматски потврдити идентитет преко ваше `az login` сесије.

### Корак 5: Инсталирајте Python зависности

```bash
pip install -r requirements.txt
```

Покрените ово у виртуелном окружењу које сте раније направили, а затим изаберите то окружење као Jupyter кернел бележнице.

### Проверите подешавање

- [ ] Покрените `az account show` у окружењу кернела. Упоредите `tenantId` и претплату `id` са директоријумом и претплатом приказаним за Foundry пројекат на Azure порталу.
- [ ] Покрените `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. Временска ознака значи да је Entra издао Foundry токен; упит не исписује сам токен. Ово **не** проверава дозволе за пројекат.
- [ ] Отворите Foundry ресурс и пројекат те претплате. Упоредите његову ставку **Overview → Project endpoint** са `AZURE_AI_PROJECT_ENDPOINT` у вашој датотеци `.env`, укључујући име хоста налога и `/api/projects/<project-name>`. Проверите назив распоређивања у том истом пројекту. Сам URL не идентификује претплату или закупца.
- [ ] Након `az login`, `az account set` или измене датотеке `.env` поново покрените Jupyter кернел, а затим покрените бележницу од прве ћелије. Почетна провера испитује конфигурацију и прибављање токена; прво покретање агента проверава приступ услузи. Када тражите помоћ, не делите токене или испис налога из којег нису уклоњени осетљиви подаци.

## Опционално подешавање: Foundry IQ (Azure AI Search; лекције 5 и 16)

Лекције 5 и 16 подразумевано користе **базу знања у меморији** . Лекција 5 никада не контактира услугу Search. Лекција 16 прелази на постојећи индекс само када су постављени **и** `AZURE_SEARCH_SERVICE_ENDPOINT` и `AZURE_SEARCH_API_KEY` . Она само поставља упите индексу, па користите **кључ за упите**, а не администраторски кључ. За поља индекса погледајте [предуслове за лекцију 16](../16-deploying-scalable-agents/README.md#prerequisites) .

Кораци за RBAC у наставку важе за засебан водич за прављење индекса и ваш сопствени код. Прескочите их за бележнице лекција; они не омогућавају Search без кључа у лекцији 16.

1. **Омогућите приступ заснован на улогама** на својој услузи за претрагу:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Доделите себи потребне улоге** (прављење/учитавање индекса и постављање упита):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Додајте крајњу тачку** у своју датотеку `.env` :

| Променљива | Где је пронаћи |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure портал → ваш ресурс **Azure AI Search** → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | За опционалну интеграцију у лекцији 16: Azure портал → ваша услуга за претрагу → **Settings** → **Keys** → **Manage query keys** |

> **Зашто без кључа?** Администраторски кључеви дају пун приступ за писање вашој услузи за претрагу и могу да процуре преко датотека `.env` . Уз RBAC се уместо тога користи ваш `az login` идентитет — исти Entra ID образац без кључа који користе бележнице курса (преко `AzureCliCredential` / `DefaultAzureCredential`). Погледајте [Повезивање са Azure AI Search помоћу улога](https://learn.microsoft.com/azure/search/search-security-rbac).

Погледајте [водич за подешавање Azure AI Search](./AzureSearch.md) за комплетне примере прављења индекса у Python-у и .NET-у.

## Додатно подешавање за бележнице које директно позивају Azure OpenAI

Варијанта Azure OpenAI у лекцији 2 и свеска са системском поруком у лекцији 6 директно позивају **Azure OpenAI** уместо да користе Foundry пројекат. Подесите следеће променљиве само за примере који их користе; оне нису потребне за `*-python-agent-framework.ipynb`.

| Променљива | Где да је пронађете |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Портал Azure → ваш ресурс **Azure OpenAI** → **Keys and Endpoint** → Endpoint (нпр. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Име вашег распоређеног модела (нпр. `gpt-5-mini`) који подржава Responses API |
| `AZURE_OPENAI_API_KEY` | Опционално — само ако користите потврду идентитета засновану на кључу уместо `az login` / Entra ID |

> Responses API користи стабилну крајњу тачку `/openai/v1/`, тако да `api-version` није потребан. Пријавите се помоћу `az login` да бисте користили потврду идентитета Entra ID без кључа.

## Алтернативни добављач: MiniMax (компатибилан са OpenAI-јем)

[MiniMax](https://platform.minimaxi.com/) пружа моделе са великим контекстом (до 204K токена) преко API-ја компатибилног са OpenAI-јем. Пошто `OpenAIChatClient` у Microsoft Agent Framework-у ради са било којом крајњом тачком компатибилном са OpenAI-јем, MiniMax можете да користите као директну замену у лекцијама које користе `OpenAIChatClient`.

Додајте ове променљиве у своју датотеку `.env`:

| Променљива | Где да је пронађете |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | Користите `https://api.minimax.io/v1` (подразумевана вредност) |
| `MINIMAX_MODEL_ID` | Име модела који желите да користите (нпр. `MiniMax-M3`) |

**Примери модела**: `MiniMax-M3` (препоручено), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (бржи одговори). Називи модела и њихова доступност могу се временом мењати, а приступ одређеном моделу може зависити од вашег налога.

Примери кода који користе `OpenAIChatClient` (нпр. ток рада за резервацију хотела у лекцији 14) аутоматски ће открити и користити вашу конфигурацију MiniMax када је подешен `MINIMAX_API_KEY`.

## Алтернативни добављач: Novita AI (компатибилан са OpenAI-јем)

[Novita AI](https://novita.ai/llm-api) пружа API компатибилан са OpenAI-јем за моделе отвореног кода и најсавременије LLM моделе (DeepSeek, Llama, Qwen и друге). Пошто `OpenAIChatClient` у Microsoft Agent Framework-у ради са било којом крајњом тачком компатибилном са OpenAI-јем, Novita AI можете да користите као директну замену за Azure OpenAI или OpenAI.

Додајте ове променљиве у своју датотеку `.env`:

| Променљива | Где да је пронађете |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Dashboard](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | Користите `https://api.novita.ai/openai/v1` (подразумевана вредност) |
| `NOVITA_MODEL_ID` | Име модела који желите да користите (нпр. `moonshotai/kimi-k3`) |

**Примери модела**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI такође нуди многе друге породице модела отвореног кода (Llama, Qwen, GLM и друге) — погледајте [библиотеку модела Novita AI](https://novita.ai/llm-api) за тренутну листу доступних модела и њихових ID-јева.

Тренутни примери не користе аутоматски променљиве `NOVITA_*`. Да бисте користили Novita AI, проследите ове вредности изричито приликом конструисања `OpenAIChatClient` у примеру који покрећете.

## Алтернативни добављач: Foundry Local (покретање модела на уређају)

[Foundry Local](https://foundrylocal.ai) је лагано окружење за извршавање које преузима, управља и нуди језичке моделе **у потпуности на вашем рачунару** преко API-ја компатибилног са OpenAI-јем — без потребе за облаком.

Пошто `OpenAIChatClient` у Microsoft Agent Framework-у ради са било којом крајњом тачком компатибилном са OpenAI-јем, Foundry Local је директна локална замена за Azure OpenAI.

**1. Инсталирајте Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Преузмите и покрените модел** (тиме се покреће и локална услуга):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Инсталирајте Python SDK** који се користи за учитавање модела и покретање локалне крајње тачке:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Усмерите Microsoft Agent Framework ка локалном моделу:**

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

> **Напомена:** Foundry Local излаже крајњу тачку **Chat Completions** компатибилну са OpenAI-јем. Користите је за локални развој и сценарије без мреже. За комплетан скуп функција **Responses API**-ја (разговори са стањем итд.), користите Azure OpenAI или Microsoft Foundry пројекат.

## Додатно подешавање за лекцију 8 (ток рада Bing Grounding)

Пример условног тока рада у лекцији 8 користи **Grounding with Bing Search**. За то је потребан засебан Bing ресурс који се плаћа и који је повезан са вашим Foundry пројектом, као и распоређени модел који подржава ову алатку. Замолите администратора пројекта да обезбеди и повеже ресурс; корисницима свеске који је свакодневно користе потребна је само дозвола за коришћење постојеће везе са пројектом. Погледајте [Grounding агената помоћу алатки Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) за актуелне кораке подешавања.

Подесите ову променљиву у `.env` ако планирате да покренете пример:

| Променљива | Где да је пронађете |
|----------|-----------------|
| `BING_CONNECTION_ID` | У свом Foundry пројекту отворите **Connections**, изаберите везу Bing Search и копирајте њен пун ID везе са пројектом. Погледајте [водич за подешавање Bing Search-а](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Решавање проблема

### „Потврда идентитета није успела за закупца“ или грешке AADSTS

Проверите директоријум пројекта, затим покрените `az login --tenant "<tenant-id>"` и поново изаберите његову претплату. Ако сте подесили `AZURE_TENANT_ID`, мора да се подудара. Довршите све интерактивне MFA или захтеве за сагласност. Ако се грешка и даље јавља, користите конкретан AADSTS код да бисте је дијагностиковали; креирање новог директоријума не даје приступ постојећем пројекту.

### 401 или 403 PermissionDenied

**401** обично значи да услуга није прихватила токен: проверите пријаву, закупца, крајњу тачку пројекта и публику токена у одељку [Провера подешавања](#verify-your-setup). **403** након успешног преузимања токена обично значи да пријављени принципал нема улогу **Foundry User** у том пројекту. Пре поновног покушаја проверите ефективно додељивање, опсег и време пропагације. Успешан директан позив Azure OpenAI моделу не доказује да имате приступ услузи Foundry Agent Service.

### Терминал ради, али свеска не ради

У VS Code-у изаберите **Select Kernel** да бисте изабрали Python окружење у које сте инсталирали `requirements.txt`. Ако нисте сигурни, проверите `import sys; print(sys.executable)` у свесци. Локални терминал, удаљено језгро и Codespace могу да имају различите CLI сесије. Пријавите се тамо где се језгро покреће, проверите да ли застареле променљиве љуске надјачавају `.env`, поново покрените језгро и покрените све поново од прве ћелије. Azure налог у VS Code-у може да се разликује од `az account show`; ове свеске намерно користе ово друго.

Ако други пример користи `DefaultAzureCredential`, [његов ланац акредитива](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) може да изабере главни налог услуге конфигурисан у окружењу, управљани идентитет или кеширани VS Code идентитет пре CLI-ја. Проверите који идентитет има улогу у пројекту. За локалну вежбу засновану на CLI-ју користите `AzureCliCredential` уместо да додељујете дозволе ненамераваном идентитету.

### Прозор за пријављивање не ради у оперативном систему Windows или не може да се отвори на удаљеној машини

Ако наиђете на грешку Windows Web Account Manager-а (WAM), покушајте да се пријавите преко прегледача: покрените `az config set core.enable_broker_on_windows=false`, а затим `az login --tenant "<tenant-id>"`. Вратите опцију на `true` да бисте поново омогућили WAM. За Codespaces, SSH или друго окружење без прегледача, покрените `az login --tenant "<tenant-id>" --use-device-code` **у удаљеном терминалу** и пратите упутства. Погледајте [интерактивно пријављивање у Azure CLI](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### Грешке при провери SSL сертификата у macOS-у

Ако користите macOS и наиђете на грешку као што је:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Ово је познат проблем са Python-ом у macOS-у где системски SSL сертификати нису аутоматски означени као поуздани. Испробајте следећа решења редом:

**Опција 1: Покрените Python скрипту Install Certificates (препоручено)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Опција 2: Инсталирајте и користите `truststore`**

```bash
pip install truststore
```

Затим додајте следеће на почетак свеске или скрипте пре упућивања мрежних позива:

```python
import truststore
truststore.inject_into_ssl()
```

## Заглавили сте негде?

Ако имате проблема са покретањем овог подешавања, придружите нам се на <a href="https://discord.gg/kzRShWzttr" target="_blank">Discord серверу Azure AI Community</a> или <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">пријавите проблем</a>.

## Следећа лекција

Сада сте спремни да покренете код за овај курс. Желимо вам да уживате у даљем учењу о свету AI агената! 

[Увод у AI агенте и случајеви употребе агената](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->