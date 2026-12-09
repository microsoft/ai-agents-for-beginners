# Nastavenie kurzu

## Úvod

Táto lekcia opisuje, ako spustiť ukážky kódu z tohto kurzu.

## Pripojte sa k ostatným účastníkom a získajte pomoc

Pred klonovaním repozitára sa pripojte ku [kanálu AI Agents For Beginners na Discorde](https://aka.ms/ai-agents/discord) kde získate pomoc s nastavením, odpovede na otázky o kurze a môžete sa spojiť s ostatnými účastníkmi.

## Naklonujte alebo forknite tento repozitár

Na začiatok naklonujte alebo forknite repozitár na GitHube. Vytvoríte si tak vlastnú verziu materiálov kurzu, v ktorej môžete spúšťať, testovať a upravovať kód!

Môžete to urobiť kliknutím na odkaz <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">na vytvorenie forku repozitára</a>

Teraz by ste mali mať vlastný fork tohto kurzu dostupný na nasledujúcom odkaze:

![Forknutý repozitár](../../../translated_images/sk/forked-repo.33f27ca1901baa6a.webp)

### Plytké klonovanie (odporúčané pre workshop / Codespaces)

  >Celý repozitár môže byť veľký (~3 GB) ak sťahujete úplnú históriu a všetky súbory. Ak sa zúčastňujete iba workshopu alebo potrebujete len niekoľko priečinkov s lekciami, plytký klon (alebo klon s vybranými priečinkami) stiahne oveľa menej dát.

#### Rýchly plytký klon — minimálna história, všetky súbory

Nahraďte `<your-username>` v nasledujúcich príkazoch adresou URL vášho forku (alebo adresou URL pôvodného repozitára, ak chcete).

Ak chcete naklonovať iba históriu posledného commitu (malý objem sťahovaných dát):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Ak chcete naklonovať konkrétnu vetvu:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Čiastočný (sparse) klon — minimum blobov a iba vybrané priečinky

Tento postup používa čiastočný klon a sparse-checkout (vyžaduje Git 2.25+ a odporúča sa novšia verzia Gitu s podporou čiastočného klonovania):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Prejdite do priečinka repozitára:

```bash
cd ai-agents-for-beginners
```

Potom určite, ktoré priečinky chcete (nasledujúci príklad uvádza dva priečinky):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Ak po naklonovaní a overení súborov potrebujete iba súbory a chcete uvoľniť miesto (bez histórie Gitu), odstráňte metadáta repozitára (💀nevratné — stratíte všetky funkcie Gitu):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Používanie GitHub Codespaces (odporúčané, aby ste sa vyhli veľkému lokálnemu sťahovaniu)

- Vytvorte nový Codespace pre tento repozitár cez [rozhranie GitHubu](https://github.com/codespaces).  

- V termináli novovytvoreného prostredia Codespace spustite jeden z vyššie uvedených príkazov na plytké/sparse klonovanie, aby ste do pracovného priestoru Codespace preniesli iba potrebné priečinky s lekciami.
- Voliteľné: po klonovaní v Codespaces odstráňte .git, aby ste uvoľnili ďalšie miesto (pozrite si príkazy na odstránenie vyššie).
- Poznámka: Ak chcete repozitár otvoriť priamo v Codespaces (bez ďalšieho klonovania), myslite na to, že Codespaces vytvorí prostredie devcontainer a môže stále pripraviť viac, než potrebujete.

#### Tipy

- Ak chcete upravovať/vytvárať commity, vždy nahraďte URL adresu klonu adresou svojho forku.
- Ak budete neskôr potrebovať viac histórie alebo súborov, môžete ich stiahnuť alebo upraviť sparse-checkout tak, aby zahŕňal ďalšie priečinky.

## Spustenie kódu

Tento kurz ponúka sériu Jupyter notebookov, ktoré môžete spustiť a získať tak praktické skúsenosti s tvorbou AI agentov.

Notebooky Foundry používajú **Microsoft Agent Framework (MAF)**. `FoundryChatClient` odosiela požiadavky do **Responses API vo vašom projekte Foundry**. Agent a jeho nástroje v Pythone bežia v jadre; volanie `as_agent()` nepublikuje hostovaného agenta.

Nasledujúce pokyny platia pre notebooky `*-python-agent-framework.ipynb` . Ostatné ukážky v Pythone vrátane samostatných notebookov pre Azure OpenAI a lokálne modely majú vlastné požiadavky.

## Požiadavky

- Python 3.12+
  - **POZNÁMKA**: Ak nemáte nainštalovaný Python3.12, nainštalujte ho. Potom vytvorte virtuálne prostredie pomocou python3.12, aby sa zo súboru requirements.txt nainštalovali správne verzie.
  
    >Príklad

    Vytvorte adresár virtuálneho prostredia Pythonu:

    ```bash
    python -m venv venv
    ```

    Potom aktivujte virtuálne prostredie pre:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: Pre ukážky kódu používajúce .NET nainštalujte [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) alebo novšiu verziu. Potom skontrolujte verziu nainštalovaného .NET SDK:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Vyžaduje sa na overenie totožnosti. Nainštalujte ho z [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Predplatné Azure** — Na prístup k Microsoft Foundry a Microsoft Foundry Agent Service.
- **Projekt Microsoft Foundry** — Projekt s nasadeným modelom (napr. `gpt-5-mini`). Pozrite si [krok 1](#step-1-create-a-microsoft-foundry-project) nižšie.

Do koreňového adresára tohto repozitára sme pridali súbor `requirements.txt` , ktorý obsahuje všetky balíky Pythonu potrebné na spustenie ukážok kódu.

Nainštalovať ich môžete spustením nasledujúceho príkazu v termináli v koreňovom adresári repozitára:

```bash
pip install -r requirements.txt
```

Odporúčame vytvoriť virtuálne prostredie Pythonu, aby ste predišli konfliktom a problémom.

## Nastavenie VSCode

Uistite sa, že vo VSCode používate správnu verziu Pythonu.

![obrázok](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Nastavenie Microsoft Foundry a Microsoft Foundry Agent Service

### Krok 1: Vytvorte projekt Microsoft Foundry

Na spustenie notebookov potrebujete **projekt** Microsoft Foundry s nasadeným modelom. Ak už k takému projektu máte prístup, prejdite na krok 2. V opačnom prípade vytvorte projekt v aktuálnom prostredí Microsoft Foundry; hub nie je potrebný.

1. Prejdite na [ai.azure.com](https://ai.azure.com) a prihláste sa pomocou svojho účtu Azure.
2. Vyberte **Create project** a podľa pokynov vytvorte projekt.
3. V projekte prejdite na **Build** → **Models**, vyberte podporovaný model a nasaďte ho.

### Krok 2: Získajte koncový bod projektu a názov nasadenia modelu

Vo svojom projekte na portáli Microsoft Foundry:

- **Koncový bod projektu** — Prejdite na stránku **Overview** a skopírujte URL adresu koncového bodu.

![Pripojovací reťazec projektu](../../../translated_images/sk/project-endpoint.8cf04c9975bbfbf1.webp)

- **Názov nasadenia modelu** — Prejdite na **Build** → **Models**, vyberte nasadený model a poznačte si názov jeho nasadenia.

### Krok 3: Prihláste sa do Azure pomocou `az login`

Spustite `az login` v termináli **na počítači alebo v prostredí Codespace, kde beží vaše jadro Jupyter**. Vyberte predplatné obsahujúce projekt z kroku 1.

#### Osobné účty Microsoft

Osobný účet Microsoft (napríklad `@hotmail.com` alebo `@outlook.com`) s bezplatným predplatným Azure alebo predplatným s priebežnými platbami môže používať tieto notebooky. Pracovný ani školský účet ani nového tenanta **nepotrebujete** . Vaše predplatné je už priradené k tenantovi Microsoft Entra, ktorý sa často nazýva **Default Directory**. Stále potrebujete dostupné nasadenie modelu a kvótu; volania modelu môžu byť spoplatnené.

Na portáli Azure prepnite na adresár obsahujúci vaše predplatné a skopírujte **Microsoft Entra ID → Overview → Tenant ID**. Ak už má CLI vybrané správne predplatné, príkaz `az account show --query tenantId -o tsv` vráti rovnaké ID. Nahraďte zástupné hodnoty nižšie (vrátane lomených zátvoriek):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Prečo `az login`?** Tieto notebooky používajú `AzureCliCredential` , takže používajú identitu CLI, ktorú ste vybrali, nie iný účet uložený vo vyrovnávacej pamäti editora. Kľúč API modelu nie je potrebný. Za normálnych okolností **neodovzdávajte** parameter `--scope`: SDK si vyžiada token pre službu. Ak vás CLI výslovne požiada o opätovné prihlásenie pre cieľovú skupinu Foundry, použite `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Zachovajte predponu `https://` .

#### Udeľte účastníkovi prístup k projektu

Na spustenie týchto notebookov voči existujúcemu nasadeniu použite rolu **Foundry User** (predtým **Azure AI User**) v **projekte Foundry**, alebo rovnocenné oprávnenia dátovej roviny zdedené z jeho nadradeného prostriedku. Táto rola podporuje inferenciu v projekte a tvorbu agentov. Oprávnenie zobraziť alebo spravovať prostriedok Azure samo osebe neudeľuje prístup k dátovej rovine. Vytvorenie projektu a nasadenie modelu v kroku 1 sú samostatné administratívne úlohy.

V sekcii **Access control (IAM)**, projektu pred pridaním roly skontrolujte prístup účastníka. V prípade potreby požiadajte o spustenie nasledujúceho príkazu osobu s oprávnením prideľovať roly v danom rozsahu (napríklad rolu **Owner** v danom rozsahu) . Použite **ID objektu používateľa účastníka v tenantovi projektu**, , nie jeho e-mail, ID tenanta ani ID predplatného. Účastník ho môže po prihlásení získať príkazom `az ad signed-in-user show --query id -o tsv`. Skopírujte úplné Azure **ID prostriedku** (končiace na `/accounts/<account>/projects/<project>`) z jeho vlastností na portáli; toto ID **nie je** koncový bod HTTPS.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Toto je stabilné ID roly odporúčané v dokumentácii [Microsoft Learn: riadenie prístupu pre Foundry na základe rolí](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Počkajte niekoľko minút, kým sa nové priradenie prejaví.

### Krok 4: Vytvorte súbor `.env` pre svoje nastavenia

Skopírujte ukážkový súbor:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

Otvorte `.env` a vyplňte tieto dve hodnoty:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Premenná | Kde ju nájsť |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Portál Foundry → váš projekt → stránka **Overview** s prehľadom |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Portál Foundry → **Build** → **Models** → názov nasadenia vášho nasadeného modelu |
| `AZURE_TENANT_ID` (voliteľné) | Nastavte na ID tenanta z kroku 3, aby sa požiadavky na token viazali na adresár projektu. Ak chcete použiť aktívny adresár CLI, hodnotu nenastavujte. |

To je pre väčšinu lekcií všetko! Notebooky sa automaticky overia prostredníctvom vašej relácie `az login` .

### Krok 5: Nainštalujte závislosti Pythonu

```bash
pip install -r requirements.txt
```

Spustite tento príkaz vo virtuálnom prostredí, ktoré ste vytvorili skôr, a potom vyberte toto prostredie ako jadro Jupyter notebooku.

### Overte svoje nastavenie

- [ ] Spustite `az account show` v prostredí jadra. Skontrolujte `tenantId` a predplatné `id` a porovnajte ich s adresárom a predplatným uvedenými pri projekte Foundry na portáli Azure.
- [ ] Spustite `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. Časová značka znamená, že Entra vydala token Foundry; dotaz nevypisuje samotný token. Tento krok **netestuje** oprávnenia k projektu.
- [ ] Otvorte prostriedok Foundry a projekt v danom predplatnom. Porovnajte položku **Overview → Project endpoint** s hodnotou `AZURE_AI_PROJECT_ENDPOINT` vo vašom súbore `.env`, vrátane názvu hostiteľa účtu a `/api/projects/<project-name>`. Skontrolujte názov nasadenia v tom istom projekte. Samotná URL adresa neurčuje predplatné ani tenanta.
- [ ] Po `az login`, `az account set` alebo úprave súboru `.env` reštartujte jadro Jupyter a potom spustite notebook od prvej bunky. Predbežná kontrola overuje konfiguráciu a získanie tokenu; prvé spustenie agenta overuje prístup k službe. Pri žiadosti o pomoc nezdieľajte tokeny ani výstupy účtu bez odstránenia citlivých údajov.

## Voliteľné nastavenie: Foundry IQ (Azure AI Search; lekcie 5 a 16)

Lekcie 5 a 16 predvolene používajú **znalostnú bázu v pamäti** . Lekcia 5 nikdy nekontaktuje službu Search. Lekcia 16 prejde na existujúci index iba vtedy, keď sú nastavené **obe** `AZURE_SEARCH_SERVICE_ENDPOINT` aj `AZURE_SEARCH_API_KEY` . Index iba používa na dotazovanie, preto použite **kľúč na dotazovanie**, , nie kľúč správcu. Informácie o poliach indexu nájdete v [požiadavkách lekcie 16](../16-deploying-scalable-agents/README.md#prerequisites) .

Nasledujúce kroky RBAC sa vzťahujú na samostatnú príručku na vytvorenie indexu a váš vlastný kód. Pre notebooky lekcií ich preskočte; neaktivujú bezkľúčový prístup k Search v lekcii 16.

1. **Zapnite prístup na základe rolí** vo svojej vyhľadávacej službe:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Priraďte si požadované roly** (vytváranie/načítavanie indexov a dotazovanie):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Pridajte koncový bod** do svojho súboru `.env` :

| Premenná | Kde ju nájsť |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Portál Azure → váš prostriedok **Azure AI Search** → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | Pre voliteľnú integráciu v lekcii 16: portál Azure → vaša vyhľadávacia služba → **Settings** → **Keys** → **Manage query keys** |

> **Prečo bez kľúča?** Kľúče správcu poskytujú úplný prístup na zápis do vašej vyhľadávacej služby a môžu uniknúť prostredníctvom súborov `.env` . Pri RBAC sa namiesto toho používa vaša identita `az login` — rovnaký bezkľúčový postup Entra ID, ktorý používajú notebooky kurzu (prostredníctvom `AzureCliCredential` / `DefaultAzureCredential`). Pozrite si [Pripojenie k Azure AI Search pomocou rolí](https://learn.microsoft.com/azure/search/search-security-rbac).

Úplné ukážky vytvárania indexu v Pythone a .NET nájdete v [príručke nastavenia Azure AI Search](./AzureSearch.md) .

## Ďalšie nastavenie pre notebooky, ktoré priamo volajú Azure OpenAI

Variant Azure OpenAI v Lekcii 2 a notebook so systémovou správou v Lekcii 6 volajú **Azure OpenAI** priamo namiesto toho, aby využívali projekt Foundry. Nasledujúce premenné nastavte len pre ukážky, ktoré ich používajú; pre `*-python-agent-framework.ipynb` nie sú potrebné.

| Premenná | Kde ju nájdete |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure portal → váš prostriedok **Azure OpenAI** → **Keys and Endpoint** → Endpoint (napr. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Názov nasadeného modelu (napr. `gpt-5-mini`), ktorý podporuje Responses API |
| `AZURE_OPENAI_API_KEY` | Voliteľné — iba ak namiesto `az login` / Entra ID používate overovanie pomocou kľúča |

> Rozhranie Responses API používa stabilný koncový bod `/openai/v1/`, preto nie je potrebné `api-version`. Prihláste sa pomocou `az login`, ak chcete používať bezkľúčové overovanie Entra ID.

## Alternatívny poskytovateľ: MiniMax (kompatibilný s OpenAI)

[MiniMax](https://platform.minimaxi.com/) poskytuje modely s veľkým kontextovým oknom (až 204K tokenov) prostredníctvom rozhrania API kompatibilného s OpenAI. Keďže `OpenAIChatClient` v Microsoft Agent Framework funguje s akýmkoľvek koncovým bodom kompatibilným s OpenAI, MiniMax môžete použiť ako priamu náhradu v lekciách, ktoré využívajú `OpenAIChatClient`.

Pridajte tieto premenné do súboru `.env`:

| Premenná | Kde ju nájdete |
|----------|-----------------|
| `MINIMAX_API_KEY` | [Platforma MiniMax](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | Použite `https://api.minimax.io/v1` (predvolená hodnota) |
| `MINIMAX_MODEL_ID` | Názov modelu, ktorý chcete použiť (napr. `MiniMax-M3`) |

**Príklady modelov**: `MiniMax-M3` (odporúčaný), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (rýchlejšie odpovede). Názvy a dostupnosť modelov sa môžu časom meniť a prístup k určitému modelu môže závisieť od vášho účtu.

Ukážky kódu, ktoré používajú `OpenAIChatClient` (napr. pracovný postup rezervácie hotela v Lekcii 14), automaticky rozpoznajú a použijú vašu konfiguráciu MiniMax, keď je nastavená premenná `MINIMAX_API_KEY`.

## Alternatívny poskytovateľ: Novita AI (kompatibilný s OpenAI)

[Novita AI](https://novita.ai/llm-api) poskytuje rozhranie API kompatibilné s OpenAI pre open-source aj špičkové LLM (DeepSeek, Llama, Qwen a ďalšie). Keďže `OpenAIChatClient` v Microsoft Agent Framework funguje s akýmkoľvek koncovým bodom kompatibilným s OpenAI, Novita AI môžete použiť ako priamu náhradu za Azure OpenAI alebo OpenAI.

Pridajte tieto premenné do súboru `.env`:

| Premenná | Kde ju nájdete |
|----------|-----------------|
| `NOVITA_API_KEY` | [Ovládací panel Novita AI](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | Použite `https://api.novita.ai/openai/v1` (predvolená hodnota) |
| `NOVITA_MODEL_ID` | Názov modelu, ktorý chcete použiť (napr. `moonshotai/kimi-k3`) |

**Príklady modelov**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI hostuje aj mnoho ďalších rodín open-source modelov (Llama, Qwen, GLM a ďalšie) — aktuálny zoznam dostupných modelov a ich ID nájdete v [knižnici modelov Novita AI](https://novita.ai/llm-api).

Aktuálne ukážky automaticky nepoužívajú premenné `NOVITA_*`. Ak chcete používať Novita AI, pri vytváraní `OpenAIChatClient` v spúšťanej ukážke zadajte tieto hodnoty explicitne.

## Alternatívny poskytovateľ: Foundry Local (spúšťanie modelov priamo v zariadení)

[Foundry Local](https://foundrylocal.ai) je odľahčené prostredie, ktoré sťahuje, spravuje a poskytuje jazykové modely **výlučne na vašom počítači** prostredníctvom rozhrania API kompatibilného s OpenAI — bez potreby cloudu.

Keďže `OpenAIChatClient` v Microsoft Agent Framework funguje s akýmkoľvek koncovým bodom kompatibilným s OpenAI, Foundry Local je priamou lokálnou alternatívou k Azure OpenAI.

**1. Nainštalujte Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Stiahnite a spustite model** (tým sa spustí aj lokálna služba):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Nainštalujte súpravu Python SDK**, ktorá sa používa na načítanie modelu a spustenie lokálneho koncového bodu:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Nasmerujte Microsoft Agent Framework na svoj lokálny model:**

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

> **Poznámka:** Foundry Local poskytuje koncový bod **Chat Completions** kompatibilný s OpenAI. Používajte ho na lokálny vývoj a v scenároch bez pripojenia. Ak potrebujete celú sadu funkcií rozhrania **Responses API** (konverzácie so zachovaním stavu atď.), použite Azure OpenAI alebo projekt Microsoft Foundry.

## Ďalšie nastavenie pre Lekciu 8 (pracovný postup s Bing Grounding)

Ukážka podmieneného pracovného postupu v Lekcii 8 využíva **Grounding with Bing Search**. Vyžaduje samostatný platený prostriedok Bing pripojený k vášmu projektu Foundry a tiež nasadenie modelu, ktorý tento nástroj podporuje. Požiadajte správcu projektu o zriadenie a pripojenie prostriedku; bežní používatelia notebookov potrebujú iba povolenie používať existujúce pripojenie k projektu. Aktuálny postup nastavenia nájdete v článku [Grounding agents with Bing Search tools](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools).

Ak plánujete spustiť ukážku, nastavte túto premennú v súbore `.env`:

| Premenná | Kde ju nájdete |
|----------|-----------------|
| `BING_CONNECTION_ID` | V projekte Foundry otvorte **Connections**, vyberte pripojenie Bing Search a skopírujte celé ID pripojenia k projektu. Pozrite si [príručku nastavenia Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Riešenie problémov

### „Overenie voči tenantovi zlyhalo“ alebo chyby AADSTS

Skontrolujte adresár projektu, potom spustite `az login --tenant "<tenant-id>"` a znova vyberte jeho predplatné. Ak ste nastavili `AZURE_TENANT_ID`, musí sa zhodovať. Dokončite všetky interaktívne výzvy na viacfaktorové overenie alebo udelenie súhlasu. Ak chyba pretrváva, použite konkrétny kód AADSTS na jej diagnostiku; vytvorením nového adresára nezískate prístup k existujúcemu projektu.

### 401 alebo 403 PermissionDenied

Chyba **401** zvyčajne znamená, že služba neprijala token: v časti [Overenie nastavenia](#verify-your-setup) skontrolujte prihlásenie, tenanta, koncový bod projektu a cieľovú skupinu tokenu. Chyba **403** po úspešnom získaní tokenu zvyčajne znamená, že prihlásený subjekt nemá v danom projekte rolu **Foundry User**. Pred opakovaným pokusom skontrolujte platné priradenie, rozsah a čas potrebný na rozšírenie zmien. Úspešné priame volanie modelu Azure OpenAI nedokazuje, že máte prístup k Foundry Agent Service.

### Terminál funguje, ale notebook nie

Vo VS Code vyberte pomocou možnosti **Select Kernel** prostredie Python, do ktorého ste nainštalovali `requirements.txt`. Ak si nie ste istí, v notebooku skontrolujte `import sys; print(sys.executable)`. Lokálny terminál, vzdialené jadro a Codespace môžu mať každé inú reláciu CLI. Prihláste sa v prostredí, v ktorom beží jadro, skontrolujte, či zastarané premenné shellu neprepisujú `.env`, reštartujte jadro a znova spustite notebook od prvej bunky. Konto Azure vo VS Code sa môže líšiť od `az account show`; tieto notebooky zámerne používajú druhé uvedené.

Ak iná ukážka používa `DefaultAzureCredential`, [jej reťazec poverení](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) môže pred CLI vybrať hlavný názov služby nakonfigurovaný v prostredí, spravovanú identitu alebo identitu uloženú vo vyrovnávacej pamäti VS Code. Skontrolujte, ktorá identita má rolu v projekte. Pri lokálnom cvičení založenom na CLI použite `AzureCliCredential` namiesto priraďovania povolení nechcenej identite.

### Okno prihlásenia v systéme Windows zlyhá alebo sa nedá otvoriť na diaľku

Ak sa vyskytne chyba Windows Web Account Manager (WAM), skúste prihlásenie cez prehliadač: spustite `az config set core.enable_broker_on_windows=false` a potom `az login --tenant "<tenant-id>"`. Ak chcete obnoviť WAM, nastavte možnosť späť na `true`. V prípade Codespaces, SSH alebo iného prostredia bez prehliadača spustite `az login --tenant "<tenant-id>" --use-device-code` **vo vzdialenom termináli** a postupujte podľa pokynov. Pozrite si [interaktívne prihlasovanie do Azure CLI](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### Chyby overenia certifikátu SSL v systéme macOS

Ak používate macOS a narazíte na chybu, ako je táto:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Ide o známy problém Pythonu v systéme macOS, kde sa systémovým certifikátom SSL automaticky nedôveruje. Vyskúšajte nasledujúce riešenia v uvedenom poradí:

**Možnosť 1: Spustite skript Pythonu na inštaláciu certifikátov (odporúčané)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Možnosť 2: Nainštalujte a používajte `truststore`**

```bash
pip install truststore
```

Potom pridajte nasledujúci kód na začiatok notebooku alebo skriptu, ešte pred vykonaním sieťových volaní:

```python
import truststore
truststore.inject_into_ssl()
```

## Neviete si rady?

Ak máte pri spúšťaní tohto nastavenia nejaké problémy, navštívte náš <a href="https://discord.gg/kzRShWzttr" target="_blank">Discord komunity Azure AI</a> alebo <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">vytvorte hlásenie o probléme</a>.

## Ďalšia lekcia

Teraz ste pripravení spustiť kód tohto kurzu. Prajeme vám veľa úspechov pri ďalšom spoznávaní sveta agentov AI! 

[Úvod do agentov AI a prípady ich použitia](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->