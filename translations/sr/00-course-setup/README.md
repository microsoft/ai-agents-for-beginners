# Podešavanje kursa

## Uvod

U ovoj lekciji ćete naučiti kako da pokrenete primere koda iz ovog kursa.

## Povežite se s drugim polaznicima i zatražite pomoć

Pre nego što počnete da klonirate svoj repozitorijum, pridružite se kanalu [AI Agents For Beginners na Discordu](https://aka.ms/ai-agents/discord) da biste dobili pomoć oko podešavanja, postavili pitanja o kursu ili se povezali s drugim polaznicima.

## Klonirajte ili račvajte ovaj repozitorijum

Za početak, klonirajte ili račvajte GitHub repozitorijum. Tako ćete napraviti sopstvenu verziju materijala za kurs, koju možete da pokrećete, testirate i menjate!

To možete da uradite klikom na vezu za <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">račvanje repozitorijuma</a>

Sada bi trebalo da imate sopstvenu račvanu verziju ovog kursa na sledećoj vezi:

![Račvani repozitorijum](../../../translated_images/sr/forked-repo.33f27ca1901baa6a.webp)

### Plitko kloniranje (preporučeno za radionicu / Codespaces)

  >Čitav repozitorijum može biti velik (~3 GB) kada preuzmete celu istoriju i sve datoteke. Ako prisustvujete samo radionici ili vam je potrebno samo nekoliko fascikli s lekcijama, plitko kloniranje (ili retko kloniranje) preuzima mnogo manje podataka.

#### Brzo plitko kloniranje — minimalna istorija, sve datoteke

Zamenite `<your-username>` u narednim komandama URL-om svoje račve (ili URL-om izvornog repozitorijuma, ako vam tako više odgovara).

Da biste klonirali samo istoriju najnovijih izmene (malo preuzimanje):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Da biste klonirali određenu granu:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Delimično (retko) kloniranje — minimalni blobovi + samo izabrane fascikle

Ovo koristi delimično kloniranje i sparse-checkout (potreban je Git 2.25+; preporučuje se savremeni Git s podrškom za delimično kloniranje):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Uđite u fasciklu repozitorijuma:

```bash
cd ai-agents-for-beginners
```

Zatim navedite koje fascikle želite (primer u nastavku prikazuje dve fascikle):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Nakon kloniranja i provere datoteka, ako su vam potrebne samo datoteke i želite da oslobodite prostor (bez Git istorije), izbrišite metapodatke repozitorijuma (💀nepovratno — izgubićete sve Git funkcije):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Korišćenje GitHub Codespaces (preporučuje se da biste izbegli velika lokalna preuzimanja)

- Kreirajte novi Codespace za ovaj repozitorijum preko [GitHub korisničkog interfejsa](https://github.com/codespaces).  

- U terminalu novokreiranog Codespace-a pokrenite jednu od gorenavedenih komandi za plitko/ili retko kloniranje da biste u radni prostor Codespace-a preuzeli samo fascikle s lekcijama koje su vam potrebne.
- Opcionalno: nakon kloniranja u Codespaces-u, uklonite .git da biste oslobodili dodatni prostor (pogledajte gorenavedene komande za uklanjanje).
- Napomena: ako želite da otvorite repozitorijum direktno u Codespaces-u (bez dodatnog kloniranja), imajte na umu da će Codespaces napraviti devcontainer okruženje i možda ipak obezbediti više resursa nego što vam je potrebno.

#### Saveti

- Uvek zamenite URL za kloniranje URL-om svoje račve ako želite da uređujete i/pravite izmene.
- Ako vam kasnije bude potrebno više istorije ili datoteka, možete da ih preuzmete ili prilagodite sparse-checkout tako da uključi dodatne fascikle.

## Pokretanje koda

Ovaj kurs sadrži niz Jupyter sveski koje možete da pokrenete kako biste stekli praktično iskustvo u izradi AI agenata.

Sveske Foundry koriste **Microsoft Agent Framework (MAF)**. `FoundryChatClient` šalje zahteve ka **Responses API-ju u vašem projektu Foundry**. Agent i njegovi Python alati rade u kernelu; pozivanje `as_agent()` ne objavljuje hostovanog agenta.

Uputstva u nastavku odnose se na `*-python-agent-framework.ipynb` sveske. Ostali Python primeri, uključujući zasebne sveske za Azure OpenAI i lokalne modele, imaju sopstvene preduslove.

## Zahtevi

- Python 3.12+
  - **NAPOMENA**: Ako nemate instaliran Python3.12, obavezno ga instalirajte. Zatim kreirajte virtuelno okruženje pomoću python3.12 da biste osigurali instalaciju odgovarajućih verzija iz datoteke requirements.txt.
  
    >Primer

    Kreirajte fasciklu virtuelnog okruženja za Python:

    ```bash
    python -m venv venv
    ```

    Zatim aktivirajte virtuelno okruženje za:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: Za primere koda koji koriste .NET, obavezno instalirajte [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ili noviju verziju. Zatim proverite instaliranu verziju .NET SDK-a:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Potreban za autentifikaciju. Instalirajte sa [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure pretplata** — Za pristup uslugama Microsoft Foundry i Microsoft Foundry Agent Service.
- **Microsoft Foundry projekat** — Projekat s primenjenim modelom (npr. `gpt-5-mini`). Pogledajte [1. korak](#step-1-create-a-microsoft-foundry-project) u nastavku.

Uključili smo `requirements.txt` datoteku u korenu ovog repozitorijuma koja sadrži sve potrebne Python pakete za pokretanje primera koda.

Možete ih instalirati tako što ćete pokrenuti sledeću komandu u terminalu, u korenu repozitorijuma:

```bash
pip install -r requirements.txt
```

Preporučujemo da kreirate virtuelno Python okruženje kako biste izbegli sukobe i probleme.

## Podešavanje VSCode-a

Uverite se da koristite odgovarajuću verziju Pythona u VSCode-u.

![slika](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Podešavanje usluga Microsoft Foundry i Microsoft Foundry Agent Service

### 1. korak: Kreirajte Microsoft Foundry projekat

Potreban vam je Microsoft Foundry **projekat** s primenjenim modelom da biste pokrenuli sveske. Ako već imate pristup projektu, pređite na 2. korak. U suprotnom, kreirajte projekat u aktuelnom Microsoft Foundry okruženju; čvorište nije potrebno.

1. Idite na [ai.azure.com](https://ai.azure.com) i prijavite se pomoću svog Azure naloga.
2. Izaberite **Kreiraj projekat** i pratite uputstva da biste kreirali projekat.
3. U projektu idite na **Build** → **Models**, izaberite podržani model i primenite ga.

### 2. korak: Preuzmite krajnju tačku projekta i ime primene modela

U svom projektu na portalu Microsoft Foundry:

- **Krajnja tačka projekta** — Idite na stranicu **Pregled** i kopirajte URL krajnje tačke.

![Niz za povezivanje projekta](../../../translated_images/sr/project-endpoint.8cf04c9975bbfbf1.webp)

- **Ime primene modela** — Idite na **Build** → **Models**, izaberite primenjeni model i zabeležite ime njegove primene.

### 3. korak: Prijavite se u Azure pomoću `az login`

Pokrenite `az login` u terminalu **na računaru ili u Codespace-u u kom je pokrenut Jupyter kernel**. Izaberite pretplatu koja sadrži projekat iz 1. koraka.

#### Lični Microsoft nalozi

Lični Microsoft nalog (kao što je `@hotmail.com` ili `@outlook.com`) s besplatnom Azure pretplatom ili pretplatom s plaćanjem po korišćenju može da koristi ove sveske. Nije vam **potreban** poslovni ili školski nalog niti novi tenant. Vaša pretplata je već povezana s tenantom Microsoft Entra, koji se često naziva **Podrazumevani direktorijum**. I dalje su vam potrebni dostupna primena modela i квота; pozivi modelu mogu da izazovu troškove.

Na порталу Azure pređite na direktorijum koji sadrži vašu pretplatu i kopirajte **Microsoft Entra ID → Pregled → ID tenanta**. Ako je u CLI-ju već izabrana ispravna pretplata, `az account show --query tenantId -o tsv` daje isti ID. Zamenite dolenavedene rezervisane vrednosti (uključujući ugaone zagrade):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Zašto `az login`?** Ove sveske koriste `AzureCliCredential` pa koriste CLI identitet koji ste izabrali, a ne neki drugi nalog keširan u uređivaču. API ključ za model nije potreban. Obično vam nije potrebno da **prosledite** parametar `--scope`: SDK traži token za uslugu. Ako CLI izričito zatraži da se ponovo prijavite za publiku Foundry-ja, upotrebite `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Zadržite prefiks `https://` .

#### Dodelite polazniku приступ проекту

Da biste pokrenuli ove sveske koristeći postojeću primenu, upotrebite ulogu **Foundry User** (ranije nazvanu **Azure AI User**) na nivou **Foundry projekta**, ili ekvivalentne dozvole za ravan podataka nasleđene od nadređenog resursa. Ova uloga omogućava zaključivanje u projektu i izradu agenata. Dozvola za pregled ili upravljanje Azure resursom sama po sebi ne daje pristup ravni podataka. Kreiranje projekta i primena modela u 1. koraku zasebni su administrativni zadaci.

U odeljku **Контрола приступа (IAM)**, пројекта проверите приступ полазника пре додавања улоге. Ако је потребно, замолите некога ко има дозволу да додељује улоге на том нивоу (на пример, некога с улогом **Owner** на том нивоу) да покрене следећу команду. Користите **ИД објекта корисника полазника у тенанту пројекта**, а не његову адресу е-поште, ID тенанта или ID претплате. Полазник може да га добије након пријављивања помоћу `az ad signed-in-user show --query id -o tsv`. Копирајте пуни Azure **ID ресурса** (који се завршава са `/accounts/<account>/projects/<project>`) из својстава ресурса на порталу; то **није** HTTPS крајња тачка.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Ово је стабилни ID улоге препоручен у документу [Microsoft Learn: Контрола приступа заснована на улогама за Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Сачекајте неколико минута да ново додељивање ступи на снагу.

### 4. корак: Креирајте своју `.env` датотеку

Копирајте пример датотеке:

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
| `AZURE_AI_PROJECT_ENDPOINT` | Портал Foundry → ваш пројекат → страница **Преглед** страница |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Портал Foundry → **Build** → **Models** → име примене примењеног модела |
| `AZURE_TENANT_ID` (опционо) | Подесите на ID тенанта из 3. корака да бисте усмерили захтеве за токене у директоријум пројекта. Оставите непостављено да бисте користили активни CLI директоријум. |

То је све за већину лекција! Сveske ће се аутоматски аутентификовати преко ваше `az login` сесије.

### 5. корак: Инсталирајте Python зависности

```bash
pip install -r requirements.txt
```

Покрените ово у виртуелном окружењу које сте раније креирали, а затим изаберите то окружење као Jupyter kernel сveske.

### Проверите подешавање

- [ ] Покрените `az account show` у окружењу kernel-а. Проверите `tenantId` и претплату `id` у односу на директоријум и претплату приказане за пројекат Foundry на порталу Azure.
- [ ] Покрените `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. Временска ознака значи да је Entra издао Foundry токен; упит избегава исписивање самог токена. Ово **не** проверава дозволе за пројекат.
- [ ] Отворите Foundry ресурс и пројекат те претплате. Упоредите њихов одељак **Преглед → Крајња тачка пројекта** са вредношћу `AZURE_AI_PROJECT_ENDPOINT` у вашем `.env`, укључујући име хоста налога и `/api/projects/<project-name>`. Проверите име примене у том истом пројекту. Сам URL не идентификује претплату ни тенант.
- [ ] Након `az login`, `az account set` или `.env` измене, поново покрените Jupyter kernel, а затим покрените сvesку од прве ћелије. Прелиминарне провере проверавају конфигурацију и прибављање токена; прво покретање агента проверава приступ услузи. Не делите токене нити неочишћен излаз налога када тражите помоћ.

## Опционално подешавање: Foundry IQ (Azure AI Search; лекције 5 и 16)

Лекције 5 и 16 подразумевано користе **базу знања у меморији** Лекција 5 никада не приступа услузи Search. Лекција 16 користи постојећи индекс само када су постављене **обе** `AZURE_SEARCH_SERVICE_ENDPOINT` вредности `AZURE_SEARCH_API_KEY` . Индекс се само упитује, зато користите **кључ за упите**, а не администраторски кључ. Погледајте [предуслове за лекцију 16](../16-deploying-scalable-agents/README.md#prerequisites) за поља индекса.

Кораци за RBAC у наставку односе се на засебан водич за креирање индекса и ваш сопствени код. Прескочите их за сvesке лекција; они не омогућавају приступ услузи Search без кључа у лекцији 16.

1. **Омогућите приступ заснован на улогама** на услузи Search:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Доделите себи потребне улоге** (за креирање/учитавање индекса и упите):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Додајте крајњу тачку** у своју `.env` датотеку:

| Променљива | Где је пронаћи |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Портал Azure → ваш ресурс **Azure AI Search** → **Преглед** → URL |
| `AZURE_SEARCH_API_KEY` | За опциону интеграцију лекције 16: портал Azure → ваша услуга Search → **Подешавања** → **Кључеви** → **Управљање кључевима за упите** |

> **Зашто без кључа?** Администраторски кључеви дају пуни приступ уписивању у вашу услугу Search и могу да процуре преко `.env` датотека. Уз RBAC се уместо тога користи ваш `az login` идентитет — исти образац Microsoft Entra ID-а без кључа који користе сvesке овог курса (преко `AzureCliCredential` / `DefaultAzureCredential`). Погледајте [Повезивање са Azure AI Search-ом помоћу улога](https://learn.microsoft.com/azure/search/search-security-rbac).

Погледајте [водич за подешавање Azure AI Search-а](./AzureSearch.md) за комплетне примере креирања индекса у Python-у и .NET-у.

## Додатно подешавање за сvesке које директно позивају Azure OpenAI

Варијанта Azure OpenAI-а у лекцији 2 и свеска са системском поруком у лекцији 6 позивају **Azure OpenAI** директно, уместо преко Foundry пројекта. Подесите следеће променљиве само за примере који их користе; оне нису неопходне за `*-python-agent-framework.ipynb`.

| Променљива | Где је пронаћи |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure портал → ваш **Azure OpenAI** ресурс → **Кључеви и крајња тачка** → Крајња тачка (нпр. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Назив вашег примењеног модела (нпр. `gpt-5-mini`) који подржава Responses API |
| `AZURE_OPENAI_API_KEY` | Опционо — само ако користите аутентификацију помоћу кључа уместо `az login` / Entra ID |

> Responses API користи стабилну `/openai/v1/` крајњу тачку, па није потребан `api-version` Пријавите се помоћу `az login` да бисте користили Entra ID аутентификацију без кључа.

## Алтернативни добављач: MiniMax (Компатибилно са OpenAI-јем)

[MiniMax](https://platform.minimaxi.com/) нуди моделе са великим контекстом (до 204K токена) преко API-ја компатибилног са OpenAI-јем. Пошто `OpenAIChatClient` функционише са било којом крајњом тачком компатибилном са OpenAI-јем, MiniMax можете користити као замену у лекцијама које користе `OpenAIChatClient`.

Додајте ове променљиве у своју `.env` датотеку:

| Променљива | Где је пронаћи |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API кључеви |
| `MINIMAX_BASE_URL` | Користите `https://api.minimax.io/v1` (подразумевану вредност) |
| `MINIMAX_MODEL_ID` | Назив модела који треба користити (нпр., `MiniMax-M3`) |

**Примери модела**: `MiniMax-M3` (препоручен), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (бржи одговори). Називи и доступност модела могу се временом мењати, а приступ одређеном моделу може зависити од вашег налога.

Примери кода који користе `OpenAIChatClient` (нпр., ток рада резервације хотела у лекцији 14) аутоматски ће открити и користити вашу MiniMax конфигурацију када је `MINIMAX_API_KEY` подешено.

## Алтернативни добављач: Novita AI (Компатибилно са OpenAI-јем)

[Novita AI](https://novita.ai/llm-api) нуди API компатибилан са OpenAI-јем за моделе отвореног кода и најсавременије LLM моделе (DeepSeek, Llama, Qwen и друге). Пошто `OpenAIChatClient` функционише са било којом крајњом тачком компатибилном са OpenAI-јем, Novita AI можете користити као замену за Azure OpenAI или OpenAI.

Додајте ове променљиве у своју `.env` датотеку:

| Променљива | Где је пронаћи |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Dashboard](https://novita.ai/settings/key-management) → API кључеви |
| `NOVITA_BASE_URL` | Користите `https://api.novita.ai/openai/v1` (подразумевану вредност) |
| `NOVITA_MODEL_ID` | Назив модела који треба користити (нпр., `moonshotai/kimi-k3`) |

**Примери модела**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI нуди и многе друге породице модела отвореног кода (Llama, Qwen, GLM и други) — погледајте [библиотеку модела Novita AI](https://novita.ai/llm-api) за ажуран списак доступних модела и њихових ID-јева.

Тренутни примери не користе аутоматски `NOVITA_*` променљиве. Да бисте користили Novita AI, проследите ове вредности изричито приликом прављења `OpenAIChatClient` у примеру који покрећете.

## Алтернативни добављач: Foundry Local (Покретање модела на уређају)

[Foundry Local](https://foundrylocal.ai) је лагано окружење за извршавање које преузима, управља и покреће језичке моделе **у потпуности на вашем рачунару** преко API-ја компатибилног са OpenAI-јем — без потребе за облаком.

Пошто `OpenAIChatClient` функционише са било којом крајњом тачком компатибилном са OpenAI-јем, Foundry Local је локална замена за Azure OpenAI.

**1. Инсталирајте Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Преузмите и покрените модел** (ово ће покренути и локалну услугу):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Инсталирајте Python SDK** који се користи за учитавање модела и покретање локалне крајње тачке:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Усмерите Microsoft Agent Framework ка свом локалном моделу:**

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

> **Напомена:** Foundry Local излаже крајњу тачку компатибилну са OpenAI-јем за **Chat Completions** . Користите је за локални развој и рад без мреже. За све могућности API-ја **Responses API** — (разговори са стањем и слично), користите Azure OpenAI или Microsoft Foundry пројекат.

## Додатна подешавања за лекцију 8 (Ток рада Bing Grounding)

Пример условног тока рада у лекцији 8 користи **Grounding with Bing Search**. Захтева посебан ресурс Bing који се плаћа и који је повезан са вашим Foundry пројектом, као и примену модела која подржава алатку. Замолите администратора пројекта да обезбеди и повеже ресурс; корисницима који свакодневно раде са свескама потребна је само дозвола за коришћење постојеће везе пројекта. Погледајте [Агенти за Grounding са алаткама Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) за актуелна упутства за подешавање.

Подесите ову променљиву у `.env` ако планирате да покренете пример:

| Променљива | Где је пронаћи |
|----------|-----------------|
| `BING_CONNECTION_ID` | У свом Foundry пројекту отворите **Везе**, изаберите везу Bing Search и копирајте њен пун ID везе пројекта. Погледајте [водич за подешавање Bing Search-а](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Решавање проблема

### „Аутентификација није успела за закупца“ или AADSTS грешке

Проверите директоријум пројекта, а затим покрените `az login --tenant "<tenant-id>"` и поново изаберите његову претплату. Ако сте подесили `AZURE_TENANT_ID`, она мора да се подудара. Довршите све интерактивне MFA кораке или захтеве за сагласност. Ако се грешка и даље јавља, употребите конкретни AADSTS код да бисте је дијагностиковали; креирање новог директоријума не даје приступ постојећем пројекту.

### Грешка 401 или 403 PermissionDenied

Грешка **401** обично значи да услуга није прихватила токен: проверите пријављивање, закупца, крајњу тачку пројекта и публику токена у одељку [Проверите подешавања](#verify-your-setup). Грешка **403** након успешног прибављања токена обично значи да пријављени налог нема улогу **Foundry User** у том пројекту. Проверите додељену улогу, опсег и време пропагације пре поновног покушаја. Успешан директан позив Azure OpenAI моделу не доказује да имате приступ услузи Foundry Agent Service.

### Терминал ради, али свеска не ради

У VS Code-у изаберите **Select Kernel** да бисте изабрали Python окружење у које сте инсталирали `requirements.txt`. Ако нисте сигурни, проверите `import sys; print(sys.executable)` у свесци. Локални терминал, удаљено језгро и Codespace могу имати различите CLI сесије. Пријавите се тамо где се покреће језгро, проверите да ли застареле променљиве љуске замењују вредност `.env`, поново покрените језгро и извршите ћелије поново, почевши од прве. Azure налог у VS Code-у може се разликовати од налога `az account show`; ове свеске намерно користе ово друго.

Ако други пример користи `DefaultAzureCredential`, [његов ланац акредитива](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) може да изабере принципала услуге конфигурисаног у окружењу, управљани идентитет или кеширани VS Code идентитет уместо CLI идентитета. Проверите који идентитет има улогу у пројекту. За локалну вежбу засновану на CLI-ју користите `AzureCliCredential` уместо да додељујете дозволе ненамераваном идентитету.

### Прозор за пријављивање не ради у оперативном систему Windows или не може да се отвори на удаљеној локацији

У случају грешке Windows Web Account Manager-а ((WAM)) покушајте пријављивање преко прегледача: покрените `az config set core.enable_broker_on_windows=false`, а затим `az login --tenant "<tenant-id>"`. Вратите опцију на `true` да бисте поново користили WAM. За Codespaces, SSH или друго окружење без прегледача покрените `az login --tenant "<tenant-id>" --use-device-code` **у удаљеном терминалу** и пратите упутства. Погледајте [интерактивно пријављивање у Azure CLI](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### Грешке при провери SSL сертификата у macOS-у

Ако користите macOS и наиђете на грешку попут ове:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Ово је познат проблем са Python-ом у macOS-у, где системски SSL сертификати нису аутоматски поуздани. Испробајте следећа решења наведеним редоследом:

**Опција 1: Покрените Python скрипту Install Certificates (препоручено)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Опција 2: Инсталирајте и користите `truststore`**

```bash
pip install truststore
```

Затим додајте следеће на почетак свеске или скрипте пре упућивања било каквих мрежних позива:

```python
import truststore
truststore.inject_into_ssl()
```

## Запели сте?

Ако имате проблема са покретањем овог подешавања, придружите нам се на нашем <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord серверу</a> или <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">пријавите проблем</a>.

## Следећа лекција

Сада сте спремни да покренете код за овај курс. Желимо вам много успеха у даљем упознавању света AI агената! 

[Увод у AI агенте и случајеве њихове употребе](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->