# Nastavení kurzu

## Úvod

V této lekci se dozvíte, jak spouštět ukázky kódu z tohoto kurzu.

## Připojte se k ostatním účastníkům a získejte pomoc

Než začnete klonovat svůj repozitář, připojte se ke [kanálu AI Agents For Beginners na Discordu](https://aka.ms/ai-agents/discord) kde můžete získat pomoc s nastavením, položit otázky ke kurzu nebo se spojit s ostatními účastníky.

## Naklonujte nebo forkněte tento repozitář

Nejprve naklonujte nebo forkněte repozitář na GitHubu. Vytvoříte si tak vlastní verzi materiálů kurzu, ve které můžete kód spouštět, testovat a upravovat!

To provedete kliknutím na odkaz pro <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">vytvoření forku repozitáře</a>

Nyní byste měli mít vlastní fork tohoto kurzu na následujícím odkazu:

![Forknutý repozitář](../../../translated_images/cs/forked-repo.33f27ca1901baa6a.webp)

### Mělký klon (doporučeno pro workshop / Codespaces)

  >Úplný repozitář může být velký (~3 GB) pokud stáhnete celou historii a všechny soubory. Pokud se účastníte pouze workshopu nebo potřebujete jen několik složek s lekcemi, mělký klon (nebo řídký klon) stáhne mnohem méně dat.

#### Rychlý mělký klon — minimální historie, všechny soubory

Nahraďte `<your-username>` v níže uvedených příkazech adresou URL svého forku (nebo adresou URL původního repozitáře, pokud dáváte přednost jí).

Chcete-li naklonovat pouze nejnovější commit (malý objem stahovaných dat):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Chcete-li naklonovat konkrétní větev:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Částečný (řídký) klon — minimum blobů a pouze vybrané složky

Tento postup používá částečný klon a sparse-checkout (vyžaduje Git 2.25+; doporučujeme moderní verzi Gitu s podporou částečného klonování):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Přejděte do složky repozitáře:

```bash
cd ai-agents-for-beginners
```

Poté určete požadované složky (níže uvedený příklad ukazuje dvě složky):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Pokud po naklonování a ověření souborů potřebujete jen soubory a chcete uvolnit místo (bez historie Gitu), smažte metadata repozitáře (💀nevratné — přijdete o všechny funkce Gitu):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Použití GitHub Codespaces (doporučeno, chcete-li se vyhnout stahování velkého objemu dat do místního počítače)

- Vytvořte pro tento repozitář nový Codespace pomocí [rozhraní GitHubu](https://github.com/codespaces).  

- V terminálu nově vytvořeného prostředí Codespace spusťte jeden z výše uvedených příkazů pro mělké/řídké klonování, abyste do pracovního prostoru Codespace stáhli jen potřebné složky s lekcemi.
- Volitelné: po naklonování v Codespaces odstraňte .git a uvolněte další místo (viz příkazy pro odstranění výše).
- Poznámka: Pokud chcete repozitář otevřít přímo v Codespaces (bez dalšího klonování), mějte na paměti, že Codespaces vytvoří prostředí devcontainer a může přesto připravit více, než potřebujete.

#### Tipy

- Pokud chcete provádět úpravy/commity, vždy nahraďte adresu URL pro klonování adresou svého forku.
- Pokud později budete potřebovat více historie nebo souborů, můžete je stáhnout nebo upravit sparse-checkout tak, aby zahrnoval další složky.

## Spouštění kódu

Tento kurz nabízí řadu Jupyter Notebooků, které můžete spouštět a získat tak praktické zkušenosti s vytvářením AI agentů.

Notebooky pro Foundry používají **Microsoft Agent Framework (MAF)**. `FoundryChatClient` odesílá požadavky do **Responses API ve vašem projektu Foundry**. Agent a jeho nástroje v Pythonu běží v jádře; volání `as_agent()` nepublikuje hostovaného agenta.

Níže uvedené pokyny platí pro notebooky `*-python-agent-framework.ipynb` . Ostatní ukázky v Pythonu, včetně samostatných notebooků pro Azure OpenAI a místní modely, mají vlastní předpoklady.

## Požadavky

- Python 3.12+
  - **POZNÁMKA**: Pokud nemáte nainstalovaný Python 3.12, nainstalujte jej. Poté vytvořte virtuální prostředí pomocí python3.12, aby se ze souboru requirements.txt nainstalovaly správné verze.
  
    >Příklad

    Vytvořte adresář virtuálního prostředí Pythonu:

    ```bash
    python -m venv venv
    ```

    Poté aktivujte virtuální prostředí pro:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: Pro ukázky kódu používající .NET nainstalujte [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) nebo novější verzi. Poté zkontrolujte verzi nainstalované sady .NET SDK:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Vyžaduje se pro ověřování. Nainstalujte jej z [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Předplatné Azure** — Pro přístup k Microsoft Foundry a Microsoft Foundry Agent Service.
- **Projekt Microsoft Foundry** — Projekt s nasazeným modelem (např. `gpt-5-mini`). Viz [krok 1](#step-1-create-a-microsoft-foundry-project) níže.

V kořenovém adresáři tohoto repozitáře jsme přiložili soubor `requirements.txt` , který obsahuje všechny balíčky Pythonu potřebné ke spuštění ukázek kódu.

Nainstalovat je můžete spuštěním následujícího příkazu v terminálu v kořenovém adresáři repozitáře:

```bash
pip install -r requirements.txt
```

Doporučujeme vytvořit virtuální prostředí Pythonu, abyste předešli konfliktům a problémům.

## Nastavení VSCode

Ujistěte se, že ve VSCode používáte správnou verzi Pythonu.

![obrázek](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Nastavení Microsoft Foundry a Microsoft Foundry Agent Service

### Krok 1: Vytvořte projekt Microsoft Foundry

Ke spouštění notebooků potřebujete **projekt** Microsoft Foundry s nasazeným modelem. Pokud k němu již máte přístup, přejděte ke kroku 2. Jinak projekt vytvořte v aktuálním rozhraní Microsoft Foundry; hub není vyžadován.

1. Přejděte na [ai.azure.com](https://ai.azure.com) a přihlaste se svým účtem Azure.
2. Vyberte **Create project** a podle pokynů vytvořte projekt.
3. V projektu přejděte na **Build** → **Models**, vyberte podporovaný model a nasaďte jej.

### Krok 2: Získejte koncový bod projektu a název nasazení modelu

Ve svém projektu na portálu Microsoft Foundry:

- **Koncový bod projektu** — Přejděte na stránku **Overview** a zkopírujte adresu URL koncového bodu.

![Připojovací řetězec projektu](../../../translated_images/cs/project-endpoint.8cf04c9975bbfbf1.webp)

- **Název nasazení modelu** — Přejděte na **Build** → **Models**, vyberte nasazený model a poznamenejte si název jeho nasazení.

### Krok 3: Přihlaste se k Azure pomocí `az login`

Spusťte `az login` v terminálu **na počítači nebo v prostředí Codespace, kde běží vaše jádro Jupyter**. Vyberte předplatné obsahující projekt z kroku 1.

#### Osobní účty Microsoft

Osobní účet Microsoft (například `@hotmail.com` nebo `@outlook.com`) s bezplatným předplatným Azure nebo předplatným s průběžnými platbami může tyto notebooky používat. Pracovní ani školní účet či nového tenanta **nepotřebujete** . Vaše předplatné je již spojeno s tenantem Microsoft Entra, který se často nazývá **Default Directory**. Stále potřebujete dostupné nasazení modelu a kvótu; volání modelu mohou být zpoplatněna.

Na portálu Azure přepněte do adresáře obsahujícího vaše předplatné a zkopírujte **Microsoft Entra ID → Overview → Tenant ID**. Pokud je v CLI již vybráno správné předplatné, `az account show --query tenantId -o tsv` vrátí stejné ID. Nahraďte níže uvedené zástupné hodnoty (včetně špičatých závorek):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Proč `az login`?** Tyto notebooky používají `AzureCliCredential` a proto využívají identitu CLI, kterou jste vybrali, nikoli jiný účet uložený v mezipaměti editoru. Klíč API modelu není vyžadován. Obvykle **není** třeba předávat `--scope`: sada SDK si vyžádá token pro danou službu. Pokud vás CLI výslovně požádá o opětovné přihlášení pro cílovou službu Foundry, použijte `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Zachovejte předponu `https://` .

#### Udělení přístupu k projektu účastníkovi

Chcete-li tyto notebooky spouštět proti existujícímu nasazení, použijte roli **Foundry User** (dříve **Azure AI User**) v rámci **projektu Foundry**, nebo ekvivalentní oprávnění k datové rovině zděděná z nadřazeného prostředku. Tato role podporuje inferenci v projektu a vytváření agentů. Oprávnění k zobrazení nebo správě prostředku Azure samo o sobě přístup k datové rovině neuděluje. Vytvoření projektu a nasazení modelu v kroku 1 jsou samostatné administrativní úkony.

V části projektu **Access control (IAM)**, před přidáním role ověřte přístup účastníka. V případě potřeby požádejte někoho s oprávněním přiřazovat role v daném rozsahu (například roli **Owner** v tomto rozsahu) aby spustil následující příkaz. Použijte **ID uživatelského objektu účastníka v tenantovi projektu**, nikoli jeho e-mail, ID tenanta ani ID předplatného. Účastník jej může po přihlášení získat pomocí `az ad signed-in-user show --query id -o tsv`. Zkopírujte úplné Azure **ID prostředku** (končící na `/accounts/<account>/projects/<project>`) z vlastností projektu na portálu; **nejde** o koncový bod HTTPS.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Toto je stabilní ID role doporučené v dokumentaci [Microsoft Learn: řízení přístupu na základě rolí pro Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Nové přiřazení se může projevit až po několika minutách.

### Krok 4: Vytvořte soubor `.env` pro své nastavení

Zkopírujte ukázkový soubor:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

Otevřete `.env` a vyplňte tyto dvě hodnoty:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Proměnná | Kde ji najít |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Portál Foundry → váš projekt → stránka **Overview** projektu |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Portál Foundry → **Build** → **Models** → název nasazení vašeho modelu |
| `AZURE_TENANT_ID` (volitelné) | Nastavením na ID tenanta z kroku 3 omezíte požadavky na token na adresář projektu. Pokud hodnotu nenastavíte, použije se aktivní adresář CLI. |

To je pro většinu lekcí vše! Notebooky se automaticky ověří prostřednictvím vaší relace `az login` .

### Krok 5: Nainstalujte závislosti Pythonu

```bash
pip install -r requirements.txt
```

Spusťte tento příkaz v dříve vytvořeném virtuálním prostředí a poté toto prostředí vyberte jako jádro Jupyter pro notebook.

### Ověření nastavení

- [ ] Spusťte `az account show` v prostředí jádra. Zkontrolujte `tenantId` a předplatné `id` proti adresáři a předplatnému uvedeným u projektu Foundry na portálu Azure.
- [ ] Spusťte `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. Časové razítko znamená, že Entra vydala token pro Foundry; dotaz nevypisuje samotný token. Tímto se **netestují** oprávnění k projektu.
- [ ] Otevřete prostředek Foundry a projekt v daném předplatném. Porovnejte jeho **Overview → Project endpoint** s hodnotou `AZURE_AI_PROJECT_ENDPOINT` ve vašem souboru `.env`, včetně názvu hostitele účtu a `/api/projects/<project-name>`. Ve stejném projektu zkontrolujte název nasazení. Samotná adresa URL neurčuje předplatné ani tenanta.
- [ ] Po `az login`, `az account set` nebo úpravě `.env` restartujte jádro Jupyter a poté spusťte notebook od první buňky. Předběžná kontrola ověřuje konfiguraci a získání tokenu; první spuštění agenta ověřuje přístup ke službě. Při žádosti o pomoc nesdílejte tokeny ani výstup s údaji o účtu bez odstranění citlivých údajů.

## Volitelné nastavení: Foundry IQ (Azure AI Search; lekce 5 a 16)

Lekce 5 a 16 používají ve výchozím nastavení **znalostní bázi v paměti** . Lekce 5 službu Search nikdy nekontaktuje. Lekce 16 přepne na existující index pouze tehdy, když jsou nastaveny **obě** `AZURE_SEARCH_SERVICE_ENDPOINT` a `AZURE_SEARCH_API_KEY` . Index pouze dotazuje, proto použijte **dotazovací klíč**, nikoli klíč správce. Požadovaná pole indexu najdete v [předpokladech lekce 16](../16-deploying-scalable-agents/README.md#prerequisites) .

Níže uvedené kroky RBAC platí pro samostatného průvodce vytvořením indexu a váš vlastní kód. U notebooků k lekcím je přeskočte; neumožňují bezklíčový přístup ke službě Search v lekci 16.

1. **Povolte řízení přístupu na základě rolí** u své vyhledávací služby:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Přiřaďte si požadované role** (vytváření/načítání indexů a dotazování):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Přidejte koncový bod** do svého souboru `.env` :

| Proměnná | Kde ji najít |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Portál Azure → váš prostředek **Azure AI Search** → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | Pro volitelnou integraci v lekci 16: portál Azure → vaše vyhledávací služba → **Settings** → **Keys** → **Manage query keys** |

> **Proč bez klíčů?** Klíče správce poskytují úplný přístup pro zápis do vyhledávací služby a mohou uniknout prostřednictvím souborů `.env` . Při použití RBAC se místo toho používá vaše identita `az login` — stejný bezklíčový způsob ověřování pomocí Entra ID, který používají notebooky kurzu (prostřednictvím `AzureCliCredential` / `DefaultAzureCredential`). Viz [Připojení k Azure AI Search pomocí rolí](https://learn.microsoft.com/azure/search/search-security-rbac).

Úplné příklady vytvoření indexu v Pythonu a .NET najdete v [průvodci nastavením Azure AI Search](./AzureSearch.md) .

## Další nastavení pro notebooky, které volají Azure OpenAI přímo

Varianta Azure OpenAI v lekci 2 a sešit se systémovou zprávou v lekci 6 volají přímo **Azure OpenAI** místo toho, aby využívaly projekt Foundry. Následující proměnné nastavte pouze pro ukázky, které je používají; pro `*-python-agent-framework.ipynb` nejsou potřeba.

| Proměnná | Kde ji najít |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure Portal → váš prostředek **Azure OpenAI** → **Klíče a koncový bod** → Koncový bod (např. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Název nasazeného modelu (např. `gpt-5-mini`), který podporuje Responses API |
| `AZURE_OPENAI_API_KEY` | Nepovinné — pouze pokud místo `az login` / Entra ID používáte ověřování pomocí klíče |

> Responses API používá stabilní koncový bod `/openai/v1/`, takže `api-version` není potřeba. Přihlaste se pomocí `az login` a použijte ověřování Entra ID bez klíče.

## Alternativní poskytovatel: MiniMax (kompatibilní s OpenAI)

[MiniMax](https://platform.minimaxi.com/) poskytuje modely s velkým kontextovým oknem (až 204 tisíc tokenů) prostřednictvím rozhraní API kompatibilního s OpenAI. Protože `OpenAIChatClient` Microsoft Agent Frameworku funguje s libovolným koncovým bodem kompatibilním s OpenAI, můžete MiniMax použít jako přímou alternativu v lekcích, které využívají `OpenAIChatClient`.

Přidejte tyto proměnné do souboru `.env`:

| Proměnná | Kde ji najít |
|----------|-----------------|
| `MINIMAX_API_KEY` | [Platforma MiniMax](https://platform.minimaxi.com/) → Klíče API |
| `MINIMAX_BASE_URL` | Použijte `https://api.minimax.io/v1` (výchozí hodnota) |
| `MINIMAX_MODEL_ID` | Název modelu, který chcete použít (např. `MiniMax-M3`) |

**Příklady modelů**: `MiniMax-M3` (doporučený), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (rychlejší odpovědi). Názvy a dostupnost modelů se mohou časem měnit a přístup k určitému modelu může záviset na vašem účtu.

Ukázky kódu využívající `OpenAIChatClient` (např. pracovní postup rezervace hotelu v lekci 14) automaticky rozpoznají a použijí konfiguraci MiniMax, pokud je nastaveno `MINIMAX_API_KEY`.

## Alternativní poskytovatel: Novita AI (kompatibilní s OpenAI)

[Novita AI](https://novita.ai/llm-api) poskytuje rozhraní API kompatibilní s OpenAI pro modely LLM s otevřeným zdrojovým kódem i špičkové modely (DeepSeek, Llama, Qwen a další). Protože `OpenAIChatClient` Microsoft Agent Frameworku funguje s libovolným koncovým bodem kompatibilním s OpenAI, můžete Novita AI použít jako přímou alternativu k Azure OpenAI nebo OpenAI.

Přidejte tyto proměnné do souboru `.env`:

| Proměnná | Kde ji najít |
|----------|-----------------|
| `NOVITA_API_KEY` | [Řídicí panel Novita AI](https://novita.ai/settings/key-management) → Klíče API |
| `NOVITA_BASE_URL` | Použijte `https://api.novita.ai/openai/v1` (výchozí hodnota) |
| `NOVITA_MODEL_ID` | Název modelu, který chcete použít (např. `moonshotai/kimi-k3`) |

**Příklady modelů**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI také hostuje mnoho dalších rodin modelů s otevřeným zdrojovým kódem (Llama, Qwen, GLM a další) — aktuální seznam dostupných modelů a jejich ID najdete v [knihovně modelů Novita AI](https://novita.ai/llm-api).

Aktuální ukázky proměnné `NOVITA_*` automaticky nepoužívají. Chcete-li použít Novita AI, předejte tyto hodnoty explicitně při vytváření `OpenAIChatClient` v ukázce, kterou spouštíte.

## Alternativní poskytovatel: Foundry Local (spouštění modelů na zařízení)

[Foundry Local](https://foundrylocal.ai) je nenáročné běhové prostředí, které stahuje, spravuje a obsluhuje jazykové modely **zcela na vašem vlastním počítači** prostřednictvím rozhraní API kompatibilního s OpenAI — bez nutnosti cloudu.

Protože `OpenAIChatClient` Microsoft Agent Frameworku funguje s libovolným koncovým bodem kompatibilním s OpenAI, je Foundry Local přímou místní alternativou k Azure OpenAI.

**1. Nainstalujte Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Stáhněte a spusťte model** (tím se také spustí místní služba):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Nainstalujte Python SDK** používané k načtení modelu a spuštění místního koncového bodu:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Nasměrujte Microsoft Agent Framework na místní model:**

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

> **Poznámka:** Foundry Local zpřístupňuje koncový bod **Chat Completions** kompatibilní s OpenAI. Používejte jej pro místní vývoj a scénáře offline. Chcete-li využívat úplnou sadu funkcí **Responses API** (stavové konverzace atd.), použijte Azure OpenAI nebo projekt Microsoft Foundry.

## Další nastavení pro lekci 8 (pracovní postup Bing Grounding)

Ukázka podmíněného pracovního postupu v lekci 8 využívá **Grounding with Bing Search**. Vyžaduje samostatný placený prostředek Bing připojený k vašemu projektu Foundry a také nasazení modelu, které tento nástroj podporuje. Požádejte správce projektu, aby prostředek zřídil a připojil; běžní uživatelé sešitů potřebují pouze oprávnění používat existující připojení projektu. Aktuální postup nastavení najdete v článku [Grounding agentů pomocí nástrojů Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools).

Pokud plánujete spustit ukázku, nastavte tuto proměnnou v souboru `.env`:

| Proměnná | Kde ji najít |
|----------|-----------------|
| `BING_CONNECTION_ID` | V projektu Foundry otevřete **Připojení**, vyberte připojení Bing Search a zkopírujte celé ID připojení projektu. Viz [příručka nastavení Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Řešení problémů

### „Ověřování vůči tenantovi se nezdařilo“ nebo chyby AADSTS

Zkontrolujte adresář projektu, poté spusťte `az login --tenant "<tenant-id>"` a znovu vyberte jeho předplatné. Pokud nastavíte `AZURE_TENANT_ID`, musí odpovídat. Dokončete případné interaktivní výzvy k vícefaktorovému ověření nebo udělení souhlasu. Pokud chyba přetrvává, použijte k diagnostice konkrétní kód AADSTS; vytvoření nového adresáře nezajistí přístup k existujícímu projektu.

### 401 nebo 403 PermissionDenied

Chyba **401** obvykle znamená, že služba token nepřijala: zkontrolujte přihlášení, tenanta, koncový bod projektu a cílovou skupinu tokenu v části [Ověření nastavení](#verify-your-setup). Chyba **403** po úspěšném získání tokenu obvykle znamená, že přihlášená identita nemá v daném projektu roli **Foundry User**. Před dalším pokusem zkontrolujte efektivní přiřazení, rozsah a dobu potřebnou k propsání změn. Úspěšné přímé volání modelu Azure OpenAI nedokazuje, že máte přístup ke službě Foundry Agent Service.

### Terminál funguje, ale sešit ne

Ve VS Code vyberte pomocí **Vybrat jádro** prostředí Python, do kterého jste nainstalovali `requirements.txt`. Pokud si nejste jistí, zkontrolujte v sešitu `import sys; print(sys.executable)`. Místní terminál, vzdálené jádro a Codespace mohou mít každé jinou relaci CLI. Přihlaste se tam, kde běží jádro, zkontrolujte, zda zastaralé proměnné shellu nepřepisují `.env`, restartujte jádro a znovu spusťte buňky od první. Účet Azure ve VS Code se může lišit od `az account show`; tyto sešity záměrně používají druhý uvedený účet.

Pokud jiná ukázka používá `DefaultAzureCredential`, [její řetězec přihlašovacích údajů](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) může před CLI vybrat instanční objekt nakonfigurovaný v prostředí, spravovanou identitu nebo identitu VS Code uloženou v mezipaměti. Zkontrolujte, která identita má roli v projektu. Pro místní cvičení založené na CLI použijte `AzureCliCredential` místo přiřazování oprávnění nechtěné identitě.

### Přihlašovací okno ve Windows nefunguje nebo se na vzdáleném prostředí nemůže otevřít

Pokud dojde k chybě Windows Web Account Manager (WAM), zkuste přihlášení přes prohlížeč: spusťte `az config set core.enable_broker_on_windows=false` a poté `az login --tenant "<tenant-id>"`. Chcete-li obnovit WAM, nastavte možnost zpět na `true`. V Codespaces, přes SSH nebo v jiném prostředí bez prohlížeče spusťte `az login --tenant "<tenant-id>" --use-device-code` **ve vzdáleném terminálu** a postupujte podle pokynů. Viz [interaktivní přihlášení k Azure CLI](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### Chyby ověření certifikátu SSL v systému macOS

Pokud používáte macOS a narazíte například na tuto chybu:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Jde o známý problém Pythonu v systému macOS, kde nejsou systémové certifikáty SSL automaticky považovány za důvěryhodné. Vyzkoušejte postupně následující řešení:

**Možnost 1: Spusťte skript Pythonu pro instalaci certifikátů (doporučeno)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Možnost 2: Nainstalujte a použijte `truststore`**

```bash
pip install truststore
```

Před prováděním síťových volání pak přidejte následující kód na začátek sešitu nebo skriptu:

```python
import truststore
truststore.inject_into_ssl()
```

## Zasekli jste se?

Pokud při spouštění tohoto nastavení narazíte na nějaké problémy, připojte se na náš <a href="https://discord.gg/kzRShWzttr" target="_blank">Discord komunity Azure AI</a> nebo <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">vytvořte hlášení o problému</a>.

## Další lekce

Nyní můžete spustit kód tohoto kurzu. Přejeme příjemné další poznávání světa agentů AI! 

[Úvod do agentů AI a případy použití agentů](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->