# Nastavení kurzu

## Úvod

V této lekci se dozvíte, jak spouštět ukázky kódu z tohoto kurzu.

## Připojte se k ostatním studentům a získejte pomoc

Než začnete klonovat své úložiště, připojte se ke kanálu [AI Agents For Beginners Discord](https://aka.ms/ai-agents/discord) kde získáte pomoc s nastavením, odpovědi na otázky týkající se kurzu nebo se spojíte s ostatními studenty.

## Naklonujte nebo forkněte toto úložiště

Začněte naklonováním nebo forknutím úložiště na GitHubu. Vytvoříte si tak vlastní kopii studijních materiálů, ve které můžete spouštět, testovat a upravovat kód!

To provedete kliknutím na odkaz <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">forknout úložiště</a>

Nyní byste měli mít vlastní fork tohoto kurzu na následujícím odkazu:

![Forknuté úložiště](../../../translated_images/cs/forked-repo.33f27ca1901baa6a.webp)

### Mělký klon (doporučeno pro workshop / Codespaces)

  >Celé úložiště může být velké (~3 GB) při stažení celé historie a všech souborů. Pokud se účastníte pouze workshopu nebo potřebujete jen několik složek s lekcemi, mělký klon (nebo řídký klon) stáhne mnohem méně dat.

#### Rychlý mělký klon — minimální historie, všechny soubory

V níže uvedených příkazech nahraďte `<your-username>` adresou URL svého forku (nebo adresou URL původního úložiště, pokud chcete).

Klonování pouze nejnovější historie potvrzení (malé stažení):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Klonování konkrétní větve:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Částečný (řídký) klon — minimum objektů blob a pouze vybrané složky

Využívá částečné klonování a sparse-checkout (vyžaduje Git 2.25+; doporučujeme moderní Git s podporou částečného klonování):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Přejděte do složky úložiště:

```bash
cd ai-agents-for-beginners
```

Potom určete, které složky chcete (níže uvedený příklad ukazuje dvě složky):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Po naklonování a ověření souborů, pokud potřebujete pouze soubory a chcete uvolnit místo (bez historie Gitu), odstraňte metadata úložiště (💀 nevratné — přijdete o veškerou funkcionalitu Gitu):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Použití GitHub Codespaces (doporučeno, abyste se vyhnuli rozsáhlému stahování do místního počítače)

- Vytvořte pro toto úložiště nový Codespace prostřednictvím [uživatelského rozhraní GitHubu](https://github.com/codespaces).  

- V terminálu nově vytvořeného Codespace spusťte jeden z výše uvedených příkazů pro mělké/nebo řídké klonování, abyste do pracovního prostoru Codespace přenesli pouze potřebné složky s lekcemi.
- Volitelné: po klonování v Codespaces odeberte .git a uvolněte další místo (příkazy pro odebrání jsou uvedeny výše).
- Poznámka: Pokud chcete úložiště otevřít přímo v Codespaces (bez dalšího klonování), pamatujte, že Codespaces vytvoří prostředí devcontaineru a může přesto zřídit více, než potřebujete.

#### Tipy

- Pokud chcete provádět úpravy/potvrzení změn.
- Pokud budete později potřebovat více historie nebo souborů, můžete je načíst nebo upravit nastavení sparse-checkout tak, aby zahrnovalo další složky.

## Spuštění kódu

Tento kurz obsahuje řadu notebooků Jupyter, které můžete spouštět a prakticky si tak vyzkoušet vytváření agentů AI.

Notebooky Foundry používají **Microsoft Agent Framework (MAF)**. `FoundryChatClient` odesílá požadavky do **Responses API ve vašem projektu Foundry**. Agent a jeho nástroje v Pythonu běží v jádře; volání `as_agent()` nezveřejní hostovaného agenta.

Níže uvedené pokyny se vztahují na `*-python-agent-framework.ipynb` notebooky. Ostatní ukázky v Pythonu, včetně samostatných notebooků pro Azure OpenAI a místní modely, mají vlastní předpoklady.

## Požadavky

- Python 3.12+
  - **POZNÁMKA**: Pokud nemáte nainstalovaný Python 3.12, nainstalujte jej. Poté vytvořte virtuální prostředí pomocí python3.12, abyste zajistili instalaci správných verzí uvedených v souboru requirements.txt.
  
    >Příklad

    Vytvoření adresáře virtuálního prostředí Pythonu:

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

- .NET 10+: U ukázek kódu používajících .NET nezapomeňte nainstalovat [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) nebo novější verzi. Poté zkontrolujte nainstalovanou verzi .NET SDK:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — vyžaduje se pro ověřování. Nainstalujte z [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Předplatné Azure** — pro přístup k Microsoft Foundry a Microsoft Foundry Agent Service.
- **Projekt Microsoft Foundry** — projekt s nasazeným modelem (např. `gpt-5-mini`). Viz [Krok 1](#step-1-create-a-microsoft-foundry-project) níže.

Do kořenové složky tohoto úložiště jsme přidali soubor `requirements.txt` obsahující všechny balíčky Pythonu potřebné ke spouštění ukázek kódu.

Nainstalujete je spuštěním následujícího příkazu v terminálu v kořenové složce úložiště:

```bash
pip install -r requirements.txt
```

Doporučujeme vytvořit virtuální prostředí Pythonu, abyste předešli konfliktům a problémům.

## Nastavení VSCode

Ujistěte se, že ve VSCode používáte správnou verzi Pythonu.

![obrázek](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Nastavení Microsoft Foundry a Microsoft Foundry Agent Service

### Krok 1: Vytvoření projektu Microsoft Foundry

Ke spouštění notebooků potřebujete projekt Microsoft Foundry **projekt** s nasazeným modelem. Pokud už k nějakému máte přístup, přejděte ke kroku 2. V opačném případě vytvořte projekt v aktuálním prostředí Microsoft Foundry; hub není potřeba.

1. Přejděte na [ai.azure.com](https://ai.azure.com) a přihlaste se pomocí svého účtu Azure.
2. Vyberte **Vytvořit projekt** a podle pokynů vytvořte projekt.
3. V projektu přejděte na **Sestavení** → **Modely**, vyberte podporovaný model a nasaďte ho.

### Krok 2: Získání koncového bodu projektu a názvu nasazení modelu

V projektu na portálu Microsoft Foundry:

- **Koncový bod projektu** — Přejděte na stránku **Přehled** a zkopírujte adresu URL koncového bodu.

![Připojovací řetězec projektu](../../../translated_images/cs/project-endpoint.8cf04c9975bbfbf1.webp)

- **Název nasazení modelu** — Přejděte na **Sestavení** → **Modely**, vyberte nasazený model a poznamenejte si jeho název nasazení.

### Krok 3: Přihlášení k Azure pomocí `az login`

Spusťte `az login` v terminálu **na počítači nebo v Codespace, ve kterém běží jádro Jupyter**. Vyberte předplatné obsahující projekt z kroku 1.

#### Osobní účty Microsoft

Osobní účet Microsoft (například `@hotmail.com` nebo `@outlook.com`) s předplatným Azure zdarma nebo s průběžnými platbami lze použít s těmito notebooky. Nepotřebujete **pracovní** ani školní účet nebo nového tenanta. Vaše předplatné je už přiřazeno k tenantovi Microsoft Entra, často označovanému jako **Výchozí adresář**. Stále potřebujete dostupné nasazení modelu a kvótu; volání modelu mohou být zpoplatněna.

Na portálu Azure přepněte do adresáře obsahujícího vaše předplatné a zkopírujte **Microsoft Entra ID → Přehled → ID tenanta**. Pokud už je v rozhraní příkazového řádku vybráno správné předplatné, `az account show --query tenantId -o tsv` vrátí stejné ID. Nahraďte níže uvedené zástupné symboly (včetně špičatých závorek):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Proč `az login`?** Tyto notebooky používají `AzureCliCredential` a proto využívají identitu CLI, kterou jste zvolili, nikoli jiný účet uložený v editoru. Klíč API modelu není potřeba. Obvykle **nemusíte** předávat `--scope`: sada SDK si vyžádá token pro danou službu. Pokud vás CLI výslovně požádá o opětovné přihlášení pro cílovou skupinu Foundry, použijte `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Zachovejte `https://` předponu.

#### Udělení přístupu studujícímu k projektu

Chcete-li tyto notebooky spouštět s existujícím nasazením, použijte roli **Foundry User** (dříve nazývanou **Azure AI User**) v **projektu Foundry**, nebo ekvivalentní oprávnění k datové rovině zděděná z nadřazeného prostředku. Tato role umožňuje odvozování v projektu a vytváření agentů. Oprávnění k zobrazení nebo správě prostředku Azure sama o sobě přístup k datové rovině neudělují. Vytvoření projektu a nasazení modelu v kroku 1 jsou samostatné úlohy správy.

V projektu přejděte do části **Řízení přístupu (IAM)**, a před přidáním role zkontrolujte přístup studujícího. V případě potřeby požádejte někoho, kdo může přiřazovat role v tomto oboru (například **Vlastníka** v daném oboru) o spuštění následujícího příkazu. Použijte **ID objektu uživatele v tenantovi projektu**, nikoli jeho e-mail, ID tenanta nebo ID předplatného. Studující ho může získat po přihlášení pomocí `az ad signed-in-user show --query id -o tsv`. Zkopírujte úplné ID prostředku Azure daného projektu **ID prostředku** (končící na `/accounts/<account>/projects/<project>`) z vlastností na portálu; toto ID **není** koncový bod HTTPS.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Jde o stabilní ID role doporučené v dokumentaci [Microsoft Learn: řízení přístupu na základě rolí pro Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Počkejte několik minut, než se nové přiřazení projeví.

### Krok 4: Vytvoření souboru `.env` File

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
| `AZURE_AI_PROJECT_ENDPOINT` | Portál Foundry → váš projekt → **Přehled** stránka |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Portál Foundry → **Sestavení** → **Modely** → název nasazení vašeho nasazeného modelu |
| `AZURE_TENANT_ID` (volitelné) | Nastavte ID tenanta z kroku 3, aby se požadavky na token směrovaly do adresáře projektu. Pokud ho nenastavíte, použije se aktivní adresář CLI. |

To stačí pro většinu lekcí! Notebooky se automaticky ověří prostřednictvím vaší relace `az login` relace.

### Krok 5: Instalace závislostí Pythonu

```bash
pip install -r requirements.txt
```

Spusťte tento příkaz ve virtuálním prostředí, které jste vytvořili dříve, a poté toto prostředí vyberte jako jádro Jupyter pro notebook.

### Ověření nastavení

- [ ] Spusťte `az account show` v prostředí jádra. Zkontrolujte `tenantId` a předplatné `id` podle adresáře a předplatného uvedených u projektu Foundry na portálu Azure.
- [ ] Spusťte `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. Časové razítko znamená, že Entra vydalo token Foundry; dotaz se vyhne vypsání samotného tokenu. Tím se **netestují** oprávnění k projektu.
- [ ] Otevřete prostředek Foundry a projekt v daném předplatném. Porovnejte jejich **Přehled → Koncový bod projektu** s hodnotou `AZURE_AI_PROJECT_ENDPOINT` ve vašem `.env`, včetně názvu hostitele účtu a `/api/projects/<project-name>`. Zkontrolujte název nasazení ve stejném projektu. Samotná adresa URL neurčuje předplatné ani tenanta.
- [ ] Po `az login`, `az account set` nebo po `.env` úpravě restartujte jádro Jupyter a spusťte notebook od první buňky. Předběžné kontroly ověřují konfiguraci a získání tokenu; první spuštění agenta ověřuje přístup ke službě. Při žádosti o pomoc nesdílejte tokeny ani neanonymizovaný výstup účtu.

## Volitelné nastavení: Foundry IQ (Azure AI Search; lekce 5 a 16)

Lekce 5 a 16 standardně používají **znalostní bázi v paměti** Lekce 5 se nikdy nepřipojuje ke službě Search. Lekce 16 přejde k existujícímu indexu pouze tehdy, jsou-li nastaveny **obě** `AZURE_SEARCH_SERVICE_ENDPOINT` a `AZURE_SEARCH_API_KEY` proměnné. Index se pouze dotazuje, proto použijte **klíč pro dotazování**, nikoli klíč správce. Viz [předpoklady lekce 16](../16-deploying-scalable-agents/README.md#prerequisites) pro pole indexu.

Níže uvedené kroky RBAC se vztahují na samostatný návod k vytvoření indexu a na vlastní kód. U notebooků lekcí je přeskočte; neumožňují bezklíčový přístup k Search v lekci 16.

1. **Povolte řízení přístupu na základě rolí** ve službě Search:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Přiřaďte si požadované role** (vytvoření/načítání indexů a dotazování):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Přidejte koncový bod** do svého `.env` souboru:

| Proměnná | Kde ji najít |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Portál Azure → váš prostředek **Azure AI Search** → **Přehled** → Adresa URL |
| `AZURE_SEARCH_API_KEY` | Pro volitelnou integraci s lekcí 16: portál Azure → vaše služba Search → **Nastavení** → **Klíče** → **Správa klíčů pro dotazování** |

> **Proč přístup bez klíče?** Klíče správce poskytují úplný přístup k zápisu do služby Search a mohou uniknout prostřednictvím souborů `.env` . Při použití RBAC se místo toho využívá vaše `az login` identita — stejný bezklíčový vzor Microsoft Entra ID, jaký používají notebooky kurzu (prostřednictvím `AzureCliCredential` / `DefaultAzureCredential`). Viz [Připojení k Azure AI Search pomocí rolí](https://learn.microsoft.com/azure/search/search-security-rbac).

Úplné ukázky vytváření indexů v Pythonu a .NET najdete v [průvodci nastavením Azure AI Search](./AzureSearch.md) .

## Další nastavení pro notebooky, které přímo volají Azure OpenAI

Varianta Azure OpenAI v lekci 2 a notebook se systémovou zprávou v lekci 6 volají **Azure OpenAI** přímo, místo aby používaly projekt Foundry. Následující proměnné nastavte pouze pro ukázky, které je používají; pro `*-python-agent-framework.ipynb`.

| Proměnná | Kde ji najít |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | portál Azure → váš prostředek **Azure OpenAI** → **Klíče a koncový bod** → Koncový bod (např. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Název nasazeného modelu (např. `gpt-5-mini`) který podporuje Responses API |
| `AZURE_OPENAI_API_KEY` | Volitelné — pouze pokud místo `az login` / Entra ID |

> Rozhraní Responses API používá stabilní `/openai/v1/` koncový bod, takže není potřeba žádný `api-version` Přihlaste se pomocí `az login` a použijte ověřování Entra ID bez klíče.

## Alternativní poskytovatel: MiniMax (Kompatibilní s OpenAI)

[MiniMax](https://platform.minimaxi.com/) nabízí modely s velkým kontextovým oknem (až 204 tisíc tokenů) prostřednictvím rozhraní API kompatibilního s OpenAI. Protože `OpenAIChatClient` Microsoft Agent Framework funguje s jakýmkoli koncovým bodem kompatibilním s OpenAI, můžete MiniMax použít jako přímou náhradu v lekcích, které využívají `OpenAIChatClient`.

Přidejte tyto proměnné do souboru `.env` :

| Proměnná | Kde ji najít |
|----------|-----------------|
| `MINIMAX_API_KEY` | [Platforma MiniMax](https://platform.minimaxi.com/) → Klíče API |
| `MINIMAX_BASE_URL` | Použijte `https://api.minimax.io/v1` (výchozí hodnotu) |
| `MINIMAX_MODEL_ID` | Název modelu (např. `MiniMax-M3`) |

**Příklady modelů**: `MiniMax-M3` (doporučený), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (rychlejší odpovědi). Názvy modelů a jejich dostupnost se mohou časem měnit a přístup ke konkrétnímu modelu může záviset na vašem účtu.

Ukázky kódu, které používají `OpenAIChatClient` (např. pracovní postup rezervace hotelu v lekci 14) automaticky rozpoznají a použijí konfiguraci MiniMax, pokud je nastavena proměnná `MINIMAX_API_KEY` je nastaveno.

## Alternativní poskytovatel: Novita AI (Kompatibilní s OpenAI)

[Novita AI](https://novita.ai/llm-api) nabízí rozhraní API kompatibilní s OpenAI pro open-source i špičkové jazykové modely (DeepSeek, Llama, Qwen a další). Protože `OpenAIChatClient` Microsoft Agent Framework funguje s jakýmkoli koncovým bodem kompatibilním s OpenAI, můžete Novita AI použít jako přímou náhradu za Azure OpenAI nebo OpenAI.

Přidejte tyto proměnné do souboru `.env` :

| Proměnná | Kde ji najít |
|----------|-----------------|
| `NOVITA_API_KEY` | [Řídicí panel Novita AI](https://novita.ai/settings/key-management) → Klíče API |
| `NOVITA_BASE_URL` | Použijte `https://api.novita.ai/openai/v1` (výchozí hodnotu) |
| `NOVITA_MODEL_ID` | Název modelu (např. `moonshotai/kimi-k3`) |

**Příklady modelů**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI nabízí také mnoho dalších rodin open-source modelů (Llama, Qwen, GLM a další) — aktuální seznam dostupných modelů a jejich ID najdete v [knihovně modelů Novita AI](https://novita.ai/llm-api) .

Aktuální ukázky automaticky nepoužívají proměnné `NOVITA_*` Při použití Novita AI předejte tyto hodnoty explicitně při vytváření `OpenAIChatClient` v právě spouštěné ukázce.

## Alternativní poskytovatel: Foundry Local (Spouštění modelů lokálně na zařízení)

[Foundry Local](https://foundrylocal.ai) je nenáročné běhové prostředí, které stahuje, spravuje a zpřístupňuje jazykové modely **přímo ve vašem počítači** prostřednictvím rozhraní API kompatibilního s OpenAI — bez nutnosti cloudu.

Protože `OpenAIChatClient` Microsoft Agent Framework funguje s jakýmkoli koncovým bodem kompatibilním s OpenAI, Foundry Local je lokální náhradou za Azure OpenAI.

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

**3. Nainstalujte sadu Python SDK** která slouží k načtení modelu a spuštění místního koncového bodu:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Nasměrujte Microsoft Agent Framework na svůj místní model:**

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

> **Poznámka:** Foundry Local zpřístupňuje rozhraní OpenAI kompatibilní s **Chat Completions** koncovým bodem. Používejte jej pro místní vývoj a práci offline. Pro úplnou sadu funkcí rozhraní API **Responses** — například (stavové konverzace apod.)— použijte Azure OpenAI nebo projekt Microsoft Foundry.

## Další nastavení pro lekci 8 (Pracovní postup Bing Grounding)

Ukázka podmíněného pracovního postupu v lekci 8 používá **Grounding s Bing Search**. Vyžaduje samostatný placený prostředek Bing připojený k vašemu projektu Foundry a také nasazení modelu podporující tento nástroj. Požádejte správce projektu o zřízení a připojení prostředku; uživatelé notebooku potřebují pouze oprávnění používat stávající připojení projektu. Aktuální postup nastavení najdete v části [Agenti Grounding s nástroji Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) .

Nastavte tuto proměnnou v `.env` pokud plánujete spustit ukázku:

| Proměnná | Kde ji najít |
|----------|-----------------|
| `BING_CONNECTION_ID` | V projektu Foundry otevřete **Připojení**, vyberte připojení Bing Search a zkopírujte celé ID připojení projektu. Viz [průvodce nastavením Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Řešení problémů

### „Ověření vůči tenantovi se nezdařilo“ nebo chyby AADSTS

Zkontrolujte adresář projektu a poté spusťte `az login --tenant "<tenant-id>"` a znovu vyberte jeho předplatné. Pokud nastavíte `AZURE_TENANT_ID`, musí se shodovat. Dokončete případné interaktivní ověření MFA nebo výzvu k udělení souhlasu. Pokud chyba přetrvává, diagnostikujte ji pomocí konkrétního kódu AADSTS; vytvořením nového adresáře nezískáte přístup ke stávajícímu projektu.

### Chyba 401 nebo 403 PermissionDenied

Chyba **401** obvykle znamená, že služba token nepřijala: zkontrolujte přihlášení, tenanta, koncový bod projektu a cílovou skupinu tokenu v části [Ověření nastavení](#verify-your-setup). Chyba **403** po úspěšném získání tokenu obvykle znamená, že přihlášená identita nemá roli **Foundry User** v tomto projektu. Před dalším pokusem zkontrolujte účinné přiřazení, rozsah a dobu potřebnou k promítnutí změn. Úspěšné přímé volání modelu Azure OpenAI nedokazuje přístup ke službě Foundry Agent Service.

### Terminál funguje, ale notebook ne

Ve VS Code použijte **Vybrat jádro** a zvolte prostředí Pythonu, ve kterém jste nainstalovali `requirements.txt`. Pokud si nejste jistí, zkontrolujte v notebooku `import sys; print(sys.executable)` . Místní terminál, vzdálené jádro a Codespace mohou mít každé jinou relaci CLI. Přihlaste se tam, kde běží jádro, zkontrolujte zastaralé proměnné prostředí shellu, které přepisují `.env`, restartujte jádro a znovu spusťte notebook od první buňky. Účet Azure ve VS Code se může lišit od účtu `az account show`; tyto notebooky záměrně používají druhý uvedený účet.

Pokud jiná ukázka používá `DefaultAzureCredential`, [řetězec přihlašovacích údajů](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) může před CLI vybrat instanční objekt nakonfigurovaný v prostředí, spravovanou identitu nebo identitu uloženou ve VS Code. Zkontrolujte, která identita má přiřazenou roli projektu. Pro místní cvičení využívající CLI použijte `AzureCliCredential` místo přidělování oprávnění nechtěné identitě.

### Přihlašovací okno ve Windows nefunguje nebo se nedokáže otevřít vzdáleně

V případě chyby Windows Web Account Manager (WAM) zkuste přihlášení v prohlížeči: spusťte `az config set core.enable_broker_on_windows=false`a poté `az login --tenant "<tenant-id>"`. Chcete-li obnovit WAM, nastavte možnost zpět na `true` . V Codespaces, SSH nebo jiném prostředí bez prohlížeče spusťte `az login --tenant "<tenant-id>" --use-device-code` **ve vzdáleném terminálu** a postupujte podle pokynů. Viz [interaktivní přihlášení k Azure CLI](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### Chyby ověřování certifikátu SSL v systému macOS

Pokud používáte macOS a narazíte na podobnou chybu:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Jde o známý problém Pythonu v systému macOS, kde se systémovým certifikátům SSL automaticky nedůvěřuje. Vyzkoušejte následující řešení v uvedeném pořadí:

**Možnost 1: Spusťte skript Pythonu Install Certificates (doporučeno)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Možnost 2: Nainstalujte a použijte `truststore`**

```bash
pip install truststore
```

Poté před jakýmkoli síťovým voláním přidejte následující řádek na začátek notebooku nebo skriptu:

```python
import truststore
truststore.inject_into_ssl()
```

## Někde jste se zasekli?

Pokud máte s tímto nastavením potíže, připojte se k naší komunitě na <a href="https://discord.gg/kzRShWzttr" target="_blank">Discordu komunity Azure AI</a> nebo <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">vytvořte hlášení o problému</a>.

## Další lekce

Nyní můžete spustit kód tohoto kurzu. Přejeme příjemné další poznávání světa agentů AI! 

[Úvod do agentů AI a případy jejich použití](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->