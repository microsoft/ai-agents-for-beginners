# Nastavenie kurzu

## Úvod

Táto lekcia sa bude venovať tomu, ako spúšťať ukážky kódu v tomto kurze.

## Pridajte sa k ostatným študentom a získajte pomoc

Skôr než začnete klonovať svoje úložisko, pridajte sa na [kanál Discordu AI Agents For Beginners](https://aka.ms/ai-agents/discord) a získajte pomoc s nastavením, odpovede na otázky o kurze alebo sa spojte s ostatnými študentmi.

## Naklonujte alebo rozvetvite toto úložisko

Najprv naklonujte alebo rozvetvite úložisko na GitHube. Vytvoríte si tak vlastnú verziu materiálov kurzu, v ktorej môžete spúšťať, testovať a upravovať kód!

Urobíte to kliknutím na odkaz <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">rozvetviť úložisko</a>

Teraz by ste mali mať vlastnú rozvetvenú verziu tohto kurzu na tomto odkaze:

![Rozvetvené úložisko](../../../translated_images/sk/forked-repo.33f27ca1901baa6a.webp)

### Povrchné klonovanie (odporúčané pre workshop / Codespaces)

  >Celé úložisko môže byť veľké (~3 GB) pri stiahnutí celej histórie a všetkých súborov. Ak sa zúčastňujete iba na workshope alebo potrebujete len niekoľko priečinkov s lekciami, povrchné klonovanie (alebo riedke klonovanie) stiahne oveľa menej údajov.

#### Rýchle povrchné klonovanie — minimálna história, všetky súbory

Nahraďte `<your-username>` v nižšie uvedených príkazoch adresou URL svojho rozvetveného úložiska (alebo adresou nadradeného úložiska, ak vám to viac vyhovuje).

Ak chcete naklonovať iba najnovšiu históriu revízií (malé stiahnutie):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Ak chcete naklonovať konkrétnu vetvu:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Čiastočné (riedke) klonovanie — minimum objektov blob + iba vybrané priečinky

Používa sa čiastočné klonovanie a sparse-checkout (vyžaduje Git 2.25+; odporúča sa moderná verzia Gitu s podporou čiastočného klonovania):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Prejdite do priečinka úložiska:

```bash
cd ai-agents-for-beginners
```

Potom zadajte priečinky, ktoré chcete (nižšie uvedený príklad ukazuje dva priečinky):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Po naklonovaní a overení súborov, ak potrebujete iba súbory a chcete uvoľniť miesto (bez histórie Gitu), odstráňte metadáta úložiska (💀 nevratné — stratíte všetky funkcie Gitu):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Používanie GitHub Codespaces (odporúča sa, aby ste sa vyhli veľkým lokálnym stiahnutiam)

- Vytvorte pre toto úložisko nové prostredie Codespace pomocou [používateľského rozhrania GitHubu](https://github.com/codespaces).  

- V termináli novovytvoreného prostredia Codespace spustite jeden z vyššie uvedených príkazov na povrchné/alebo riedke klonovanie, aby ste do pracovného priestoru Codespace pridali iba potrebné priečinky s lekciami.
- Voliteľné: po naklonovaní v prostredí Codespaces odstráňte .git, aby ste uvoľnili ďalšie miesto (pozrite si vyššie uvedené príkazy na odstránenie).
- Poznámka: Ak chcete otvoriť úložisko priamo v prostredí Codespaces (bez ďalšieho klonovania), majte na pamäti, že Codespaces vytvorí prostredie devcontainer a môže pripraviť viac, než potrebujete.

#### Tipy

- Ak chcete upravovať úložisko, vždy nahraďte adresu URL na klonovanie adresou svojho rozvetveného úložiska/a potvrdiť zmeny.
- Ak budete neskôr potrebovať viac histórie alebo súborov, môžete ich načítať alebo upraviť sparse-checkout tak, aby zahŕňal ďalšie priečinky.

## Spustenie kódu

Tento kurz obsahuje sériu notebookov Jupyter, ktoré môžete spúšťať a prakticky si vyskúšať vytváranie agentov AI.

Notebooky Foundry používajú **Microsoft Agent Framework (MAF)**. `FoundryChatClient` odosiela požiadavky do **rozhrania Responses API vo vašom projekte Foundry**. Agent a jeho nástroje Pythonu sa spúšťajú v jadre; volanie `as_agent()` nezverejní hostovaného agenta.

Nižšie uvedené pokyny sa vzťahujú na `*-python-agent-framework.ipynb` notebooky. Ostatné ukážky Pythonu vrátane samostatných notebookov Azure OpenAI a lokálnych modelov majú vlastné predpoklady.

## Požiadavky

- Python 3.12+
  - **POZNÁMKA**: Ak nemáte nainštalovaný Python 3.12, nainštalujte si ho. Potom vytvorte virtuálne prostredie pomocou python3.12, aby sa zo súboru requirements.txt nainštalovali správne verzie.
  
    >Príklad

    Vytvorte priečinok virtuálneho prostredia Pythonu:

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

- .NET 10+: Pri ukážkach kódu používajúcich .NET si nainštalujte [súpravu SDK .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) alebo novšiu. Potom skontrolujte nainštalovanú verziu súpravy SDK .NET:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Vyžaduje sa na overenie. Nainštalujte ho zo stránky [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Predplatné Azure** — Na prístup k Microsoft Foundry a Microsoft Foundry Agent Service.
- **Projekt Microsoft Foundry** — Projekt s nasadeným modelom (napr. `gpt-5-mini`). Pozrite si [krok 1](#step-1-create-a-microsoft-foundry-project) nižšie.

Pridali sme `requirements.txt` súbor do koreňového priečinka tohto úložiska. Obsahuje všetky potrebné balíky Pythonu na spustenie ukážok kódu.

Môžete ich nainštalovať spustením nasledujúceho príkazu v termináli v koreňovom priečinku úložiska:

```bash
pip install -r requirements.txt
```

Odporúčame vytvoriť virtuálne prostredie Pythonu, aby ste predišli konfliktom a problémom.

## Nastavenie VSCode

Uistite sa, že vo VSCode používate správnu verziu Pythonu.

![obrázok](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Nastavenie Microsoft Foundry a Microsoft Foundry Agent Service

### Krok 1: Vytvorenie projektu Microsoft Foundry

Na spustenie notebookov potrebujete projekt Microsoft Foundry **projekt** s nasadeným modelom. Ak už k takému projektu máte prístup, prejdite na krok 2. V opačnom prípade vytvorte projekt v aktuálnom prostredí Microsoft Foundry; centrum nie je potrebné.

1. Prejdite na [ai.azure.com](https://ai.azure.com) a prihláste sa pomocou svojho konta Azure.
2. Vyberte **Vytvoriť projekt** a podľa pokynov vytvorte projekt.
3. V projekte prejdite na **Vytvoriť** → **Modely**, vyberte podporovaný model a nasaďte ho.

### Krok 2: Získanie koncového bodu projektu a názvu nasadenia modelu

V projekte na portáli Microsoft Foundry:

- **Koncový bod projektu** — Prejdite na stránku **Prehľad** a skopírujte URL koncového bodu.

![Reťazec pripojenia projektu](../../../translated_images/sk/project-endpoint.8cf04c9975bbfbf1.webp)

- **Názov nasadenia modelu** — Prejdite na **Vytvoriť** → **Modely**, vyberte nasadený model a poznačte si jeho názov nasadenia.

### Krok 3: Prihlásenie do Azure pomocou `az login`

Spustite `az login` v termináli **v počítači alebo prostredí Codespace, v ktorom sa spúšťa jadro Jupyter**. Vyberte predplatné obsahujúce projekt z kroku 1.

#### Osobné kontá Microsoft

Osobné konto Microsoft (napríklad `@hotmail.com` alebo `@outlook.com`) s predplatným Azure Free alebo priebežným platením možno použiť s týmito notebookmi. Nepotrebujete **pracovné** ani školské konto ani nového tenanta. Vaše predplatné je už priradené k tenantovi Microsoft Entra, ktorý sa často nazýva **Predvolený adresár**. Stále potrebujete dostupné nasadenie modelu a kvótu; volania modelu môžu byť spoplatnené.

Na portáli Azure prepnite na adresár obsahujúci vaše predplatné a skopírujte **Microsoft Entra ID → Prehľad → ID tenanta**. Ak už má CLI vybraté správne predplatné, `az account show --query tenantId -o tsv` vráti rovnaké ID. Nižšie uvedené zástupné hodnoty nahraďte (vrátane lomených zátvoriek):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Prečo `az login`?** Tieto notebooky používajú `AzureCliCredential` a preto používajú identitu CLI, ktorú ste si vybrali, nie iné konto uložené vo vyrovnávacej pamäti editora. Kľúč API modelu nie je potrebný. Zvyčajne nemusíte **odovzdávať** parameter `--scope`: súprava SDK si vyžiada token pre službu. Ak vás CLI výslovne požiada, aby ste sa znova prihlásili pre cieľovú skupinu Foundry, použite `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Zachovajte predponu `https://` .

#### Udelenie prístupu študentovi k projektu

Ak chcete spúšťať tieto notebooky s existujúcim nasadením, použite rolu **Používateľ Foundry** (predtým nazývanú **Používateľ Azure AI**) v rozsahu **projektu Foundry**, alebo ekvivalentné povolenia pre dátovú rovinu zdedené z nadradeného prostriedku. Táto rola umožňuje inferenciu v projekte a vytváranie agentov. Povolenie na zobrazenie alebo správu prostriedku Azure samo osebe neudeľuje prístup k dátovej rovine. Vytvorenie projektu a nasadenie modelu v kroku 1 sú samostatné administratívne úlohy.

V projekte v časti **Riadenie prístupu (IAM)**, pred pridaním roly skontrolujte prístup študenta. V prípade potreby požiadajte niekoho, kto má povolenie prideľovať roly v danom rozsahu (napríklad **vlastníka** v danom rozsahu) o spustenie nasledujúceho príkazu. Použite **ID objektu používateľa v tenantovi projektu**, nie jeho e-mail, ID tenanta ani ID predplatného. Študent ho môže získať po prihlásení pomocou `az ad signed-in-user show --query id -o tsv`. Skopírujte úplné ID prostriedku Azure projektu **ID prostriedku** (končiace sa na `/accounts/<account>/projects/<project>`) z vlastností projektu na portáli; nejde o **HTTPS** koncový bod.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Toto je stabilné ID roly odporúčané v článku [Microsoft Learn: riadenie prístupu na základe rolí pre Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Účinnosť nového priradenia sa môže prejaviť až o niekoľko minút.

### Krok 4: Vytvorenie súboru `.env` konfigurácie

Skopírujte vzorový súbor:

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

| Premenná | Kde ju nájdete |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Portál Foundry → váš projekt → **Prehľad** stránka |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Portál Foundry → **Vytvoriť** → **Modely** → názov nasadenia nasadeného modelu |
| `AZURE_TENANT_ID` (voliteľné) | Nastavte ID tenanta z kroku 3, aby sa požiadavky na tokeny smerovali do adresára projektu. Ak chcete použiť aktívny adresár CLI, ponechajte hodnotu nenastavenú. |

To je všetko potrebné pre väčšinu lekcií! Notebooky sa automaticky overia prostredníctvom vašej relácie `az login` CLI

### Krok 5: Inštalácia závislostí Pythonu

```bash
pip install -r requirements.txt
```

Spustite to vo virtuálnom prostredí, ktoré ste vytvorili skôr, a potom vyberte toto prostredie ako jadro Jupyter pre notebook.

### Overenie nastavenia

- [ ] Spustite `az account show` v prostredí jadra. Skontrolujte `tenantId` a predplatné `id` podľa adresára a predplatného zobrazených pre projekt Foundry na portáli Azure.
- [ ] Spustite `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. Časová značka znamená, že Entra vydalo token Foundry; dotaz sa vyhne vypísaniu samotného tokenu. Týmto sa **neoverujú** povolenia projektu.
- [ ] Otvorte prostriedok Foundry a projekt daného predplatného. Porovnajte ich **Prehľad → Koncový bod projektu** s hodnotou `AZURE_AI_PROJECT_ENDPOINT` vo vašom `.env`, a to vrátane názvu hostiteľa konta a `/api/projects/<project-name>`. Skontrolujte názov nasadenia v tom istom projekte. Samotná adresa URL neurčuje predplatné ani tenanta.
- [ ] Po `az login`, `az account set` alebo po `.env` úprave reštartujte jadro Jupyter a spustite notebook od prvej bunky. Predbežné kontroly overujú konfiguráciu a získanie tokenu; prvé spustenie agenta overuje prístup k službe. Pri žiadosti o pomoc nezdieľajte tokeny ani neupravený výstup údajov o konte.

## Voliteľné nastavenie: Foundry IQ (Azure AI Search; lekcie 5 a 16)

Lekcie 5 a 16 predvolene používajú **znalostnú bázu v pamäti** Lekcia 5 nikdy nekontaktuje službu Search. Lekcia 16 prejde na existujúci index iba vtedy, keď sú nastavené **obe** `AZURE_SEARCH_SERVICE_ENDPOINT` hodnoty `AZURE_SEARCH_API_KEY` Dotazuje sa iba na index, preto použite **kľúč na dotazovanie**, nie kľúč správcu. Pozrite si [predpoklady lekcie 16](../16-deploying-scalable-agents/README.md#prerequisites) pre polia indexu.

Kroky RBAC nižšie sa týkajú samostatného sprievodcu vytvorením indexu a vášho vlastného kódu. Pri notebookoch lekcií ich preskočte; neumožňujú bezkľúčové používanie Search v lekcii 16.

1. **Povoľte riadenie prístupu na základe rolí** v službe Search:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Priraďte si požadované roly** (na vytváranie/a načítanie indexov a na dotazovanie):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Pridajte koncový bod** do svojho `.env` súboru:

| Premenná | Kde ju nájdete |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Portál Azure → váš prostriedok **Azure AI Search** → **Prehľad** → URL |
| `AZURE_SEARCH_API_KEY` | Pre voliteľnú integráciu s lekciou 16: portál Azure → vaša služba Search → **Nastavenia** → **Kľúče** → **Spravovať kľúče na dotazovanie** |

> **Prečo používať prístup bez kľúča?** Kľúče správcu poskytujú úplný prístup na zápis do služby Search a môžu uniknúť prostredníctvom `.env` súborov. Pri použití RBAC sa namiesto toho používa vaša `az login` identita — rovnaký bezkľúčový vzor Microsoft Entra ID, aký používajú notebooky kurzu (pomocou `AzureCliCredential` / `DefaultAzureCredential`). Pozrite si [Pripojenie k Azure AI Search pomocou rolí](https://learn.microsoft.com/azure/search/search-security-rbac).

Celý návod [na nastavenie Azure AI Search](./AzureSearch.md) vrátane ukážok vytvárania indexov v Pythone a .NET nájdete tu.

## Ďalšie nastavenie notebookov, ktoré priamo volajú Azure OpenAI

Variant Azure OpenAI v lekcii 2 a notebook so systémovou správou v lekcii 6 volajú **Azure OpenAI** priamo namiesto použitia projektu Foundry. Nasledujúce premenné nastavte iba pre ukážky, ktoré ich používajú; pre `*-python-agent-framework.ipynb`.

| Premenná | Kde ju nájdete |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure Portal → váš prostriedok **Azure OpenAI** → **Kľúče a koncový bod** → Koncový bod (napr. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Názov nasadeného modelu (napr. `gpt-5-mini`) ktorý podporuje rozhranie Responses API |
| `AZURE_OPENAI_API_KEY` | Voliteľné — iba ak používate overovanie pomocou kľúča namiesto `az login` / Entra ID |

> Rozhranie Responses API používa stabilný koncový bod `/openai/v1/` sa preto nevyžaduje. Prihláste sa pomocou `api-version` a použite overovanie Entra ID bez kľúča. `az login` Alternatívny poskytovateľ: MiniMax

## Kompatibilný s OpenAI (MiniMax)

[ponúka modely s veľkým kontextovým oknom](https://platform.minimaxi.com/) až do 204 tisíc tokenov (prostredníctvom rozhrania API kompatibilného s OpenAI. Keďže) Microsoft Agent Framework `OpenAIChatClient` funguje s ľubovoľným koncovým bodom kompatibilným s OpenAI, MiniMax môžete použiť ako priamu náhradu v lekciách, ktoré používajú `OpenAIChatClient`.

Pridajte tieto premenné do súboru `.env` :

| Premenná | Kde ju nájdete |
|----------|-----------------|
| `MINIMAX_API_KEY` | [Platforma MiniMax](https://platform.minimaxi.com/) → Kľúče API |
| `MINIMAX_BASE_URL` | Použite `https://api.minimax.io/v1` (predvolenú hodnotu) |
| `MINIMAX_MODEL_ID` | Názov modelu, ktorý chcete použiť (napr. `MiniMax-M3`) |

**Príklady modelov**: `MiniMax-M3` (odporúčané), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (rýchlejšie odpovede). Názvy a dostupnosť modelov sa môžu časom meniť a prístup k danému modelu môže závisieť od vášho účtu.

Ukážky kódu, ktoré používajú `OpenAIChatClient` (napr. pracovný postup rezervácie hotela v lekcii 14) automaticky zistia a použijú konfiguráciu MiniMax, keď je nastavené `MINIMAX_API_KEY` .

## Alternatívny poskytovateľ: Novita AI (Kompatibilný s OpenAI)

[Novita AI](https://novita.ai/llm-api) ponúka rozhranie API kompatibilné s OpenAI pre open source aj najmodernejšie LLM (DeepSeek, Llama, Qwen a ďalšie). Keďže `OpenAIChatClient` Microsoft Agent Framework funguje s ľubovoľným koncovým bodom kompatibilným s OpenAI, Novita AI môžete použiť ako priamu náhradu za Azure OpenAI alebo OpenAI.

Pridajte tieto premenné do súboru `.env` :

| Premenná | Kde ju nájdete |
|----------|-----------------|
| `NOVITA_API_KEY` | [Ovládací panel Novita AI](https://novita.ai/settings/key-management) → Kľúče API |
| `NOVITA_BASE_URL` | Použite `https://api.novita.ai/openai/v1` (predvolenú hodnotu) |
| `NOVITA_MODEL_ID` | Názov modelu, ktorý chcete použiť (napr. `moonshotai/kimi-k3`) |

**Príklady modelov**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI hostuje aj mnoho ďalších rodín open source modelov (Llama, Qwen, GLM a ďalšie) — aktuálny zoznam dostupných modelov a ich ID nájdete v [knižnici modelov Novita AI](https://novita.ai/llm-api) .

Aktuálne ukážky automaticky nepoužívajú premenné `NOVITA_*` . Ak chcete použiť Novita AI, pri vytváraní `OpenAIChatClient` v ukážke, ktorú spúšťate, zadajte tieto hodnoty explicitne.

## Alternatívny poskytovateľ: Foundry Local (Spúšťajte modely lokálne na zariadení)

[Foundry Local](https://foundrylocal.ai) je nenáročné prostredie, ktoré sťahuje, spravuje a poskytuje jazykové modely **priamo vo vašom počítači** prostredníctvom rozhrania API kompatibilného s OpenAI — bez potreby cloudu.

Keďže `OpenAIChatClient` Microsoft Agent Framework funguje s ľubovoľným koncovým bodom kompatibilným s OpenAI, Foundry Local je lokálnou alternatívou k Azure OpenAI, ktorú môžete použiť ako priamu náhradu.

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

**3. Nainštalujte súpravu Python SDK** ktorá slúži na načítanie modelu a spustenie lokálneho koncového bodu:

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

> **Poznámka:** Foundry Local poskytuje rozhranie **Chat Completions** kompatibilné s OpenAI. Používajte ho na lokálny vývoj a v scenároch bez pripojenia. Ak chcete využívať všetky funkcie rozhrania **Responses API** v plnom rozsahu (stavové konverzácie a pod.), použite Azure OpenAI alebo projekt Microsoft Foundry.

## Ďalšie nastavenie pre lekciu 8 (Pracovný postup Bing Grounding)

Podmienený pracovný postup v lekcii 8 používa **Grounding s Bing Search**. Vyžaduje samostatný platený prostriedok Bing pripojený k vášmu projektu Foundry a nasadený model, ktorý tento nástroj podporuje. Požiadajte správcu projektu o zriadenie a pripojenie prostriedku; bežní používatelia notebookov potrebujú iba povolenie na používanie existujúceho pripojenia projektu. Pozrite si [Nástroje Grounding agentov s Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) kde nájdete aktuálne kroky nastavenia.

Ak plánujete spustiť ukážku, nastavte túto premennú v súbore `.env` :

| Premenná | Kde ju nájdete |
|----------|-----------------|
| `BING_CONNECTION_ID` | V projekte Foundry otvorte položku **Pripojenia**, vyberte pripojenie Bing Search a skopírujte celé ID pripojenia projektu. Pozrite si [príručku nastavenia Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Riešenie problémov

### „Overenie voči tenantovi zlyhalo“ alebo chyby AADSTS

Skontrolujte adresár projektu a potom spustite `az login --tenant "<tenant-id>"` a znova vyberte jeho predplatné. Ak ste nastavili `AZURE_TENANT_ID`, musí sa zhodovať. Dokončite všetky interaktívne výzvy na viacfaktorové overenie alebo udelenie súhlasu. Ak chyba pretrváva, diagnostikujte ju pomocou konkrétneho kódu AADSTS; vytvorením nového adresára nezískate prístup k existujúcemu projektu.

### Chyba 401 alebo 403 PermissionDenied

Chyba **401** zvyčajne znamená, že služba neprijala token: skontrolujte prihlásenie, tenanta, koncový bod projektu a cieľovú skupinu tokenu v časti [Overenie nastavenia](#verify-your-setup). Chyba **403** po úspešnom získaní tokenu zvyčajne znamená, že prihlásený objekt nemá rolu **Foundry User** v danom projekte. Pred opakovaním skontrolujte efektívne priradenie, rozsah a čas propagácie. Úspešné priame volanie modelu Azure OpenAI nedokazuje prístup k službe Foundry Agent Service.

### Terminál funguje, ale notebook nie

Vo VS Code použite možnosť **Vybrať jadro** a zvoľte prostredie Python, v ktorom ste nainštalovali `requirements.txt`. Ak si nie ste istí, skontrolujte `import sys; print(sys.executable)` v notebooku. Lokálny terminál, vzdialené jadro a Codespace môžu mať rôzne relácie CLI. Prihláste sa tam, kde beží jadro, skontrolujte, či staré premenné prostredia shellu neprepisujú `.env`, reštartujte jadro a znova spustite bunky od začiatku. Konto Azure vo VS Code sa môže líšiť od `az account show`; tieto notebooky zámerne používajú druhé z nich.

Ak iná ukážka používa `DefaultAzureCredential`, [jeho reťazec prihlasovacích údajov](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) môže pred CLI vybrať objekt služby nakonfigurovaný v prostredí, spravovanú identitu alebo identitu uloženú vo VS Code. Skontrolujte, ktorá identita má rolu v projekte. Pri lokálnom cvičení založenom na CLI použite `AzureCliCredential` namiesto udeľovania povolení nechcenej identite.

### Prihlasovacie okno v systéme Windows zlyhá alebo sa nedá otvoriť vzdialene

Ak sa vyskytne chyba Windows Web Account Manager ((WAM)) skúste prihlásenie cez prehliadač: spustite `az config set core.enable_broker_on_windows=false`, potom `az login --tenant "<tenant-id>"`. Ak chcete obnoviť používanie WAM, nastavte túto možnosť späť na `true` . V Codespaces, cez SSH alebo v inom prostredí bez prehliadača spustite `az login --tenant "<tenant-id>" --use-device-code` **vo vzdialenom termináli** a postupujte podľa pokynov. Pozrite si [interaktívne prihlásenie cez Azure CLI](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### Chyby overenia certifikátu SSL v systéme macOS

Ak používate macOS a narazíte na chybu, ako je táto:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Ide o známy problém Pythonu v systéme macOS, kde sa systémové certifikáty SSL automaticky nepovažujú za dôveryhodné. Vyskúšajte nasledujúce riešenia v uvedenom poradí:

**Možnosť 1: Spustite skript Python Install Certificates (odporúčané)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Možnosť 2: Nainštalujte a použite `truststore`**

```bash
pip install truststore
```

Potom pred akýmikoľvek sieťovými volaniami pridajte nasledujúci kód na začiatok notebooku alebo skriptu:

```python
import truststore
truststore.inject_into_ssl()
```

## Zasekli ste sa?

Ak máte s týmto nastavením akékoľvek problémy, zastavte sa na našom serveri <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> alebo <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">vytvorte problém</a>.

## Nasledujúca lekcia

Teraz môžete spustiť kód tohto kurzu. Prajeme príjemné objavovanie sveta agentov umelej inteligencie! 

[Úvod do agentov umelej inteligencie a prípady použitia agentov](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->