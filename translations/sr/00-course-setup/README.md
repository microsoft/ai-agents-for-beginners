# Постављање курса

## Увод

Овај час ће објаснити како покренути примере кода овог курса.

## Придружите се другим ученицима и добијте помоћ

Пре него што почнете да клонирате свој репозиторијум, придружите се [AI Agents For Beginners Discord channel](https://aka.ms/ai-agents/discord) да бисте добили помоћ око постављања, одговоре на питања о курсу или да бисте се повезали с другим ученицима.

## Клонирајте или уради Fork овог репозиторијума

За почетак, молимо вас да клонирате или урадите fork GitHub репозиторијума. Ово ће направити вашу верзију материјала курса како бисте могли да покрећете, тестирајте и прилагођавате код!

Ово можете учинити кликом на линк <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">fork the repo</a>

Сада бисте требали имати своју fork-овану верзију овог курса на следећем линку:

![Forked Repo](../../../translated_images/sr/forked-repo.33f27ca1901baa6a.webp)

### Платино клонирање (препоручено за радионице / Codespaces)

  >Цео репозиторијум може бити велик (~3 GB) када скинете пуну историју и све фајлове. Ако идете само на радионицу или вам треба само неколико фасцикли са лекцијама, плићак (shallow) клон (или слабо пун клон) скида много мање.

#### Брзо плићак клонирање — минимална историја, сви фајлови

Замените `<your-username>` у доленаведеним командама са вашим fork URL-ом (или upstream URL-ом ако овај више волите).

Да бисте клонирали само најновију историју комита (мањи download):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Да клонирате одређену грану:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Делимично (sparse) клонирање — минимални блобови + само изабране фасцикле

Ово користи делимично клонирање и sparse-checkout (захтева Git 2.25+ и препоручује се модерни Git који подржава partial clone):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Уђите у фасциклу репозиторијума:

```bash
cd ai-agents-for-beginners
```

Затим наведите које фасцикле желите (пример испод показује две фасцикле):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Након клонирања и провере фајлова, ако вам требају само фајлови и желите да ослободите простор (без git историје), обришите метаподатке репозиторијума (💀неповратно — изгубићете сву Git функционалност):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Коришћење GitHub Codespaces (препоручено да избегнете велике локалне скидања)

- Направите нови Codespace за овај репозиторијум преко [GitHub UI](https://github.com/codespaces).  

- У терминалу новоствореног codespace-а, покрените једну од горе наведених shallow/sparse clone команда да бисте довели само фасцикле са лекцијама које су вам потребне у Codespace радни простор.
- Опционо: након клонирања унутар Codespaces, уклоните .git да ослободите додатни простор (погледајте команде за уклањање изнад).
- Напомена: Ако више волите да отворите репозиторијум директно у Codespaces (без додатног клонирања), имајте у виду да Codespaces конструише devcontainer окружење и можда ће и даље припремати више него што вам треба.

#### Савети

- Увек замените URL за клонирање својим fork-ом ако желите да уређујете/пошаљете измене.
- Ако касније пожелите више историје или фајлова, можете их захтевати или прилагодити sparse-checkout да укључује додатне фасцикле.

## Покретање кода

Овај курс нуди серију Jupyter свески које можете покренути да бисте добили практично искуство у изградњи AI агената.

Примери кода користе **Microsoft Agent Framework (MAF)** са `FoundryChatClient`, који се повезује на **Microsoft Foundry Agent Service V2** (Responses API) преко **Microsoft Foundry**.

Све Python свеске су омењене са `*-python-agent-framework.ipynb`.

## Захтеви

- Python 3.12+
  - **НАПОМЕНА**: Ако немате инсталиран Python3.12, уверите се да га инсталирате. Затим направите свој venv користећи python3.12 да бисте осигурали да су исправне верзије инсталиране из requirements.txt фајла.
  
    >Пример

    Направите Python venv директоријум:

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

- .NET 10+: За пример кода који користи .NET, осигурајте да инсталирате [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) или новији. Затим, проверите верзију вашег инсталираног .NET SDK-а:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Захтевано за аутентификацију. Инсталирајте са [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure претплата** — За приступ Microsoft Foundry и Microsoft Foundry Agent Service.
- **Microsoft Foundry пројекат** — Пројекат са развијеним моделом (нпр. `gpt-5-mini`). Погледајте [Step 1](#step-1-create-a-microsoft-foundry-project) испод.

Укључили смо `requirements.txt` фајл у корен овог репозиторијума који садржи све неопходне Python пакете за покретање примера кода.

Можете их инсталирати покретањем следеће команде у вашем терминалу у корену репозиторијума:

```bash
pip install -r requirements.txt
```

Препоручујемо да направите Python виртуално окружење како бисте избегли конфликте и проблеме.

## Постављање VSCode

Уверите се да користите правилну верзију Python-а у VSCode-у.

![image](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Поставите Microsoft Foundry и Microsoft Foundry Agent Service

### Корак 1: Направите Microsoft Foundry пројекат

Потребан вам је Microsoft Foundry **пројекат** са развијеним моделом за покретање свески. Направите пројекат директно у тренутном Microsoft Foundry окружењу; hub није потребан.

1. Идите на [ai.azure.com](https://ai.azure.com) и пријавите се са својим Azure налогом.
2. Изаберите **Create project** и пратите упутства за креирање свог пројекта.
3. У пројекту развијте модел (нпр. `gpt-5-mini`) преко **Models + Endpoints** → **Deploy model**.

### Корак 2: Преузмите крајњу тачку пројекта (Project Endpoint) и име развијеног модела

Из свог пројекта у Microsoft Foundry порталу:

- **Project Endpoint** — Идите на страницу **Overview** и копирајте URL крајње тачке.

![Project Connection String](../../../translated_images/sr/project-endpoint.8cf04c9975bbfbf1.webp)

- **Model Deployment Name** — Идите на **Models + Endpoints**, изаберите развијени модел и забележите **Deployment name** (нпр. `gpt-5-mini`).

### Корак 3: Пријавите се у Azure са `az login`

Већина свески се аутентификује преко ваше **Azure CLI пријаве** — користећи `AzureCliCredential` или `DefaultAzureCredential` (обе користе вашу `az login` сесију) из `azure-identity` пакета — тако да не захтевају API кључеве. Неколико лекција и опционих интеграција користе API кључеве; проверите предуслове поједине лекције за додатне променљиве окружења. Ово захтева да сте пријављени преко Azure CLI.

1. **Инсталирајте Azure CLI** ако већ нисте: [aka.ms/installazurecli](https://aka.ms/installazurecli)

2. **Пријавите се** покретањем:

    ```bash
    az login
    ```

    Или ако сте у remote/Codespace окружењу без претраживача:

    ```bash
    az login --use-device-code
    ```

3. **Изаберите своју претплату** ако вам буде тражено — изаберите ону која садржи ваш Foundry пројекат.

4. **Потврдите** да сте пријављени:

    ```bash
    az account show
    ```

> **Зашто `az login`?** Свеске се аутентификују користећи `AzureCliCredential` (или `DefaultAzureCredential`, који такође узима вашу Azure CLI пријаву) из `azure-identity` пакета. Ово значи да ваша Azure CLI сесија пружа креденцијале — нема API кључева или тајни у вашем `.env` фајлу. Ово је [препорука за безбедност](https://learn.microsoft.com/azure/developer/ai/keyless-connections).

### Корак 4: Направите свој `.env` фајл

Копирајте пример фајл:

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
AZURE_AI_PROJECT_ENDPOINT=https://<your-project>.services.ai.azure.com/api/projects/<your-project-id>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Варијабла | Где је можете пронаћи |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry портал → ваш пројекат → **Преглед** страница |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry портал → **Модели + Крајње тачке** → име вашег распоређеног модела |

То је све за већину лекција! Бележнице ће се аутоматски аутентификовати кроз вашу `az login` сесију.

### Корак 5: Инсталирајте Питхон зависности

```bash
pip install -r requirements.txt
```

Саветујемо да ово покренете унутар виртуелног окружења које сте раније креирали.

## Опционална подешавања: Azure AI претрага (Лекције 5 и 16)

Наставне свеске из Лекције 5 (Agentic RAG) и Лекције 16 раде одмах са **базом знања у меморији** — није потребно додатно Azure ресурса. Ако желите да их повежете са стварним **Azure AI Search** индексом, имајте на уму да **свеска из Лекције 16 тренутно користи аутентификацију засновану на кључу**: пребацује се са претраге у меморији на Azure AI Search само када су подешени **и** `AZURE_SEARCH_SERVICE_ENDPOINT` **и** `AZURE_SEARCH_API_KEY`, а иначе остаје на претрази у меморији — тако да да бисте је покренули против стварног индекса морате подесити и администраторски кључ. Аутентификација без кључа уз Microsoft Entra ID (RBAC) је препоручени приступ за ваш производни код, у складу са `az login` током коришћеним свуда у овом курсу.

Испод наведени кораци RBAC односе се на узорке у водичу за подешавање и ваш сопствени код. Не омогућавају аутентификацију без кључа у свесци Лекције 16; Лекција 16 и даље захтева и крајњу тачку и администраторски кључ за коришћење Azure AI Search.

1. **Омогућите приступ заснован на улогама** на вашем сервису за претрагу:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Доделите себи потребне улоге** (креирање/учитавање индекса и упите):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Додајте крајњу тачку** у ваш `.env` фајл:

| Променљива | Где је пронаћи |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure портал → ваш **Azure AI Search** ресурс → **Преглед** → URL |
| `AZURE_SEARCH_API_KEY` | Потребно (са крајњом тачком) за омогућавање Azure AI Search у свесци Лекције 16 која користи аутентификацију по кључу. Azure портал → **Подешавања** → **Кључеви** → примарни администраторски кључ |

> **Зашто без кључа?** Администраторски кључеви дају пун приступ упису вашем сервису за претрагу и могу бити пропуштени кроз `.env` фајлове. Са RBAC, користи се ваша `az login` идентитет — исти образац без кључа преко Entra ID који свеске курса користе (путем `AzureCliCredential` / `DefaultAzureCredential`). Погледајте [Пoveзивање на Azure AI Search коришћењем улога](https://learn.microsoft.com/azure/search/search-security-rbac).

Погледајте [Водич за подешавање Azure AI Search](./AzureSearch.md) за комплетне узорке креирања индекса у Питону и .NET-у.

## Додатна подешавања за лекције које директно позивају Azure OpenAI (Лекције 6 и 8)

Неке свеске у лекцијама 6 и 8 позивају **Azure OpenAI** директно (користећи **Responses API**) уместо да користе Microsoft Foundry пројекат. Ови узорци су раније користили GitHub Models, који је застарео и не подржава Responses API. Додајте ове променљиве у свој `.env` фајл:

| Променљива | Где је пронаћи |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure портал → ваш **Azure OpenAI** ресурс → **Кључеви и крајња тачка** → Крајња тачка (нпр. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Име вашег распоређеног модела (нпр. `gpt-5-mini`) који подржава Responses API |
| `AZURE_OPENAI_API_KEY` | Опционо — само ако користите аутентификацију засновану на кључу уместо `az login` / Entra ID |

> Responses API користи стабилну `/openai/v1/` крајњу тачку, тако да `api-version` није потребан. Пријавите се помоћу `az login` да бисте користили аутентификацију без кључа Entra ID.

## Алтернативни провајдер: MiniMax (компатибилан са OpenAI)

[MiniMax](https://platform.minimaxi.com/) пружа моделе са великим контекстом (до 204К токена) преко OpenAI-компатибилног API-ја. Пошто Microsoft Agent Framework-ов `OpenAIChatClient` ради са било којом OpenAI-компатибилном крајњом тачком, можете користити MiniMax као директну алтернативу за лекције које користе `OpenAIChatClient`.

Додајте ове променљиве у ваш `.env` фајл:

| Променљива | Где се налази |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax платформа](https://platform.minimaxi.com/) → API кључеви |
| `MINIMAX_BASE_URL` | Користите `https://api.minimax.io/v1` (подразумевана вредност) |
| `MINIMAX_MODEL_ID` | Име модела који ће се користити (нпр. `MiniMax-M3`) |

**Пример модела**: `MiniMax-M3` (препоручено), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (бржи одговори). Имена модела и доступност могу се временом мењати, а приступ одређеном моделу може зависити од вашег налога.

Примерци кода који користе `OpenAIChatClient` (нпр. радни ток резервације хотела у лекцији 14) аутоматски ће открити и користити вашу MiniMax конфигурацију када је постављено `MINIMAX_API_KEY`.

## Алтернативни провајдер: Novita AI (компатибилан са OpenAI)

[Novita AI](https://novita.ai/llm-api) пружа OpenAI-компатибилан API за отворене и најсавременије LLM (DeepSeek, Llama, Qwen и друге). Пошто Microsoft Agent Framework-ов `OpenAIChatClient` ради са било којим OpenAI-компатибилним крајњим тачкама, можете користити Novita AI као drop-in алтернативу Azure OpenAI или OpenAI.

Додајте ове променљиве у ваш `.env` фајл:

| Променљива | Где је пронаћи |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Control Panel](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | Користите `https://api.novita.ai/openai/v1` (подразумевана вредност) |
| `NOVITA_MODEL_ID` | Назив модела за коришћење (нпр. `moonshotai/kimi-k3`) |

**Примери модела**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI такође хостује многе друге породице отворених модела (Llama, Qwen, GLM и друге) — проверите [Novita AI библиотеку модела](https://novita.ai/llm-api) за тренутну листу доступних модела и њихове ID-еве.

Тренутни примери аутоматски не користе `NOVITA_*` променљиве. Да бисте користили Novita AI, проследите ове вредности јасно када конструишете `OpenAIChatClient` у примеру који покрећете.

## Алтернативни провајдер: Foundry Local (Покретање модела на уређају)

[Foundry Local](https://foundrylocal.ai) је лагано окружење које преузима, управља и служи језичке моделе **потпуно на вашем рачунару** преко OpenAI-компатибилног API-ја — није потребан облак.

Пошто Microsoft Agent Framework-ов `OpenAIChatClient` ради са било којим OpenAI-компатибилним крајњим тачкама, Foundry Local је drop-in локална алтернатива Azure OpenAI.

**1. Инсталирајте Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Преузмите и покрените модел** (ово такође покреће локални сервис):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Инсталирајте Python SDK** који се користи за учитавање модела и покретање локалне крајње тачке:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Усмерите Microsoft Agent Framework на ваш локални модел:**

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

> **Напомена:** Foundry Local излаже OpenAI-компатибилан **Chat Completions** крајњу тачку. Користите је за локални развој и офлајн сценарије. За цео скуп могућности **Responses API-ја** (статусни разговори итд.) користите Azure OpenAI или Microsoft Foundry пројекат.

## Додатна подешавања за лекцију 8 (Bing Grounding радни ток)

Условни радни ток у лекцији 8 користи **Bing grounding** преко Microsoft Foundry. Ако планирате да покренете тај пример, додајте ову променљиву у ваш `.env` фајл:

| Променљива | Где је пронаћи |
|----------|-----------------|
| `BING_CONNECTION_ID` | Microsoft Foundry портал → ваш пројекат → **Управљање** → **Повезани ресурси** → ваша Bing веза → копирајте ID везе |

## Решавање проблема

### Грешке при провери SSL сертификата на macOS

Ако сте на macOS и наиђете на грешку као што је:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Ово је познат проблем са Python-ом на macOS-у где системски SSL сертификати нису аутоматски прихваћени. Испробајте следећа решења по реду:

**Опција 1: Покрените Install Certificates скрипту Python-а (препоручено)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Опција 2: Користите `connection_verify=False` у вашем ноутбуку (само за GitHub Models ноутбуке)**

У ноутбуку Лекције 6 (`06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb`) већ је укључен коментаром искључен начин рада. Откоментирајте `connection_verify=False` када наиђете на грешке са сертификатима:

```python
client = ChatCompletionsClient(
    endpoint=endpoint,
    credential=AzureKeyCredential(token),
    connection_verify=False,  # Disable SSL verification if you encounter certificate errors
)
```

> **⚠️ Упозорење:** Искључивање SSL верификације (`connection_verify=False`) смањује безбедност прескачући валидацију сертификата. Користите ово само као привремено решење у развојним окружењима. Никада немојте користити у продукцији.

**Опција 3: Инсталирајте и користите `truststore`**

```bash
pip install truststore
```

Затим додајте следеће на почетак вашег ноутбука или скрипте пре било каквих мрежних позива:

```python
import truststore
truststore.inject_into_ssl()
```

## Заглавили сте негде?

Ако имате било каквих проблема са покретањем овог подешавања, придружите се нашем <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI заједничком Discord серверу</a> или <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">отворите тикет</a>.

## Следећа лекција

Сада сте спремни да покренете код за овај курс. Срећно у учењу више о свету AI агената!

[Увод у AI агенте и случајеве употребе агената](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->