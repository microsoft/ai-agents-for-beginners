# A kurzus beállítása

## Bevezetés

Ez a lecke bemutatja, hogyan futtathatók a kurzus kódmintái.

## Csatlakozz más tanulókhoz és kérj segítséget

Mielőtt klónoznád a saját repódat, csatlakozz a [AI Agents For Beginners Discord-csatornához](https://aka.ms/ai-agents/discord) ha segítségre van szükséged a beállításhoz, kérdésed van a kurzussal kapcsolatban, vagy kapcsolatba lépnél más tanulókkal.

## A repó klónozása vagy forkolása

Kezdésként klónozd vagy forkold a GitHub-repót. Így saját példányt kapsz a kurzus anyagából, amelyben futtathatod, tesztelheted és módosíthatod a kódot!

Ehhez kattints a következő hivatkozásra: <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">a repó forkolása</a>

Most már rendelkezned kell a kurzus saját forkjával az alábbi hivatkozáson:

![Forkolt repó](../../../translated_images/hu/forked-repo.33f27ca1901baa6a.webp)

### Sekély klónozás (workshophoz ajánlott / Codespaces)

  >A teljes repó nagy méretű lehet (~3 GB) ha a teljes előzményt és az összes fájlt letöltöd. Ha csak a workshopon veszel részt, vagy csak néhány leckemappára van szükséged, a sekély klónozás (vagy a ritkított klónozás) sokkal kevesebb adatot tölt le.

#### Gyors sekély klónozás — minimális előzmény, minden fájl

Az alábbi parancsokban cseréld le ezt: `<your-username>` a saját forkod URL-címére (vagy ha úgy szeretnéd, az eredeti repó URL-címére).

Csak a legutóbbi commit előzményeinek klónozásához (kis méretű letöltés):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Egy adott ág klónozásához:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Részleges (ritkított) klónozás — minimális mennyiségű blob és csak a kiválasztott mappák

Ez részleges klónozást és sparse-checkoutot használ (Git 2.25+ szükséges; a részleges klónozást támogató, korszerű Git-verzió ajánlott):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Lépj be a repó mappájába:

```bash
cd ai-agents-for-beginners
```

Ezután add meg a kívánt mappákat (az alábbi példa két mappát mutat):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

A klónozás és a fájlok ellenőrzése után, ha csak a fájlokra van szükséged, és helyet szeretnél felszabadítani (Git-előzmények nélkül), töröld a repó metaadatait (💀visszafordíthatatlan — minden Git-funkciót elveszítesz):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### A GitHub Codespaces használata (a nagy helyi letöltések elkerüléséhez ajánlott)

- Hozz létre egy új Codespace-t ehhez a repóhoz a [GitHub felületén](https://github.com/codespaces).  

- Az újonnan létrehozott Codespace termináljában futtasd a fenti sekély/ritkított klónozási parancsok egyikét, hogy csak a szükséges leckemappák kerüljenek a Codespace munkaterületére.
- Opcionális: a Codespacesen belüli klónozás után töröld a .git mappát további hely felszabadításához (lásd a fenti törlési parancsokat).
- Megjegyzés: Ha inkább közvetlenül a Codespacesben nyitod meg a repót (további klónozás nélkül), vedd figyelembe, hogy a Codespaces létrehozza a devcontainer környezetet, és így is többet foglalhat le a szükségesnél.

#### Tippek

- Mindig cseréld le a klónozási URL-t a saját forkodéra, ha szerkeszteni/commitolni szeretnél.
- Ha később több előzményre vagy fájlra lesz szükséged, letöltheted őket, vagy módosíthatod a sparse-checkout beállítását további mappák bevonásához.

## A kód futtatása

A kurzus több Jupyter Notebookot kínál, amelyek futtatásával gyakorlati tapasztalatot szerezhetsz AI-ügynökök készítésében.

A Foundry notebookok a következőt használják: **Microsoft Agent Framework (MAF)**. `FoundryChatClient` kéréseket küld a következőnek: **a Foundry-projekt Responses API-ja**. Az ügynök és Python-eszközei a kernelben futnak; a következő hívása: `as_agent()` nem tesz közzé hosztolt ügynököt.

Az alábbi utasítások az alábbi notebookokra vonatkoznak: `*-python-agent-framework.ipynb` Más Python-mintáknak, köztük a külön Azure OpenAI- és helyi modellre épülő notebookoknak saját előfeltételeik vannak.

## Követelmények

- Python 3.12+
  - **MEGJEGYZÉS**: Ha nincs telepítve a Python 3.12, mindenképpen telepítsd. Ezután hozd létre a virtuális környezetet a python3.12 használatával, hogy a requirements.txt fájlból a megfelelő verziók települjenek.
  
    >Példa

    Hozd létre a Python virtuális környezet könyvtárát:

    ```bash
    python -m venv venv
    ```

    Ezután aktiváld a virtuális környezetet az alábbi rendszerhez:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: A .NET-et használó kódmintákhoz telepítsd a [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) vagy újabb verzióját. Ezután ellenőrizd a telepített .NET SDK verzióját:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — A hitelesítéshez szükséges. Telepítsd innen: [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure-előfizetés** — A Microsoft Foundryhoz és a Microsoft Foundry Agent Service-hez való hozzáféréshez.
- **Microsoft Foundry-projekt** — Egy üzembe helyezett modellt tartalmazó projekt (például `gpt-5-mini`). Lásd az alábbi [1. lépést](#step-1-create-a-microsoft-foundry-project) a részletekért.

A repó gyökérkönyvtárában mellékeltünk egy `requirements.txt` fájlt, amely tartalmazza a kódminták futtatásához szükséges összes Python-csomagot.

Ezeket a repó gyökérkönyvtárában a következő terminálparanccsal telepítheted:

```bash
pip install -r requirements.txt
```

Az ütközések és problémák elkerülése érdekében Python virtuális környezet létrehozását javasoljuk.

## A VSCode beállítása

Győződj meg arról, hogy a megfelelő Python-verziót használod a VSCode-ban.

![kép](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## A Microsoft Foundry és a Microsoft Foundry Agent Service beállítása

### 1. lépés: Microsoft Foundry-projekt létrehozása

A notebookok futtatásához szükséged van egy Microsoft Foundry- **projektre** , amelyben üzembe van helyezve egy modell. Ha már hozzáférsz egy ilyenhez, ugorj a 2. lépésre. Ellenkező esetben hozd létre a projektet a Microsoft Foundry jelenlegi felületén; hubra nincs szükség.

1. Lépj a [ai.azure.com](https://ai.azure.com) oldalra, és jelentkezz be az Azure-fiókoddal.
2. Válaszd a **Create project** lehetőséget, és az utasításokat követve hozd létre a projektet.
3. A projektben lépj a következőre: **Build** → **Models**, válassz egy támogatott modellt, és helyezd üzembe.

### 2. lépés: A projekt végpontjának és a modell üzembehelyezési nevének lekérése

A Microsoft Foundry portálon lévő projektedből:

- **Projektvégpont** — Lépj az **Overview** oldalra, és másold ki a végpont URL-címét.

![Projekt kapcsolati sztringje](../../../translated_images/hu/project-endpoint.8cf04c9975bbfbf1.webp)

- **A modell üzembehelyezési neve** — Lépj a következőre: **Build** → **Models**, válaszd ki az üzembe helyezett modellt, és jegyezd fel az üzembehelyezési nevét.

### 3. lépés: Bejelentkezés az Azure-ba ezzel: `az login`

Futtasd ezt: `az login` egy terminálban **azon a gépen vagy abban a Codespace-ben, amelyen a Jupyter-kernel fut**. Válaszd ki az 1. lépésben létrehozott projektet tartalmazó előfizetést.

#### Személyes Microsoft-fiókok

Személyes Microsoft-fiókkal (például `@hotmail.com` vagy `@outlook.com`) és ingyenes vagy használatalapú Azure-előfizetéssel is használhatók ezek a notebookok. Munkahelyi vagy iskolai fiókra, illetve új bérlőre **nincs** szükség. Az előfizetésed már egy Microsoft Entra-bérlőhöz van társítva, amelynek neve gyakran **Default Directory**. Továbbra is szükséged lesz egy elérhető modelltelepítésre és kvótára; a modellhívások díjkötelesek lehetnek.

Az Azure portálon válts az előfizetésedet tartalmazó címtárra, és másold ki ezt: **Microsoft Entra ID → Overview → Tenant ID**. Ha a CLI-ben már a megfelelő előfizetés van kiválasztva, a következő parancs `az account show --query tenantId -o tsv` ugyanezt az azonosítót adja meg. Cseréld le az alábbi helyőrzőket (a csúcsos zárójelekkel együtt):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Miért `az login`?** Ezek a notebookok a következőt használják: `AzureCliCredential` így a CLI-ben kiválasztott identitást használják, nem pedig egy másik, a szerkesztőd által gyorsítótárazott fiókot. Modell-API-kulcsra nincs szükség. Általában **nem** kell átadnod ezt: `--scope`: az SDK tokent kér a szolgáltatáshoz. Ha a CLI kifejezetten arra kér, hogy jelentkezz be újra a Foundry célközönségéhez, használd ezt: `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Tartsd meg az `https://` előtagot.

#### Hozzáférés biztosítása a tanulónak a projekthez

Ha ezeket a notebookokat egy meglévő üzembe helyezéssel szeretnéd futtatni, használd a **Foundry User** (korábban **Azure AI User**) szerepkört a **Foundry-projekten**, vagy a szülőerőforrástól örökölt, ezzel egyenértékű adatsík-engedélyeket. Ez a szerepkör támogatja a projekten belüli következtetést és az ügynökök készítését. Az Azure-erőforrás megtekintésére vagy kezelésére vonatkozó engedély önmagában nem biztosít hozzáférést az adatsíkhoz. A projekt létrehozása és a modell üzembe helyezése az 1. lépésben külön adminisztratív feladat.

A projekt **Access control (IAM)**, oldalán ellenőrizd a tanuló hozzáférését, mielőtt szerepkört adsz hozzá. Ha szükséges, kérj meg valakit, akinek van jogosultsága szerepkörök hozzárendelésére ezen a hatókörön (például egy ottani **Owner** szerepkörű személyt) a következő parancs futtatására. Használd a tanuló **felhasználói objektumazonosítóját a projekt bérlőjében**, ne az e-mail-címét, bérlőazonosítóját vagy előfizetés-azonosítóját. A tanuló ezt bejelentkezés után az alábbival kérheti le: `az ad signed-in-user show --query id -o tsv`. Másold ki a projekt teljes Azure- **erőforrás-azonosítóját** (amely erre végződik: `/accounts/<account>/projects/<project>`) a portálon látható tulajdonságai közül; ez **nem** a HTTPS-végpont.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Ez a következő helyen ajánlott stabil szerepkör-azonosító: [Microsoft Learn: szerepköralapú hozzáférés-vezérlés a Foundryhoz](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Az új hozzárendelés érvénybe lépése néhány percet vehet igénybe.

### 4. lépés: A `.env` fájl létrehozása

Másold le a példafájlt:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

Nyisd meg ezt: `.env` és töltsd ki ezt a két értéket:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Változó | Hol található |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry portál → a projekted → **Overview** oldal |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry portál → **Build** → **Models** → az üzembe helyezett modell üzembehelyezési neve |
| `AZURE_TENANT_ID` (opcionális) | Állítsd be a 3. lépésben kapott bérlőazonosítóra, hogy a tokenkérések a projekt címtárához kötődjenek. Hagyd beállítatlanul az aktív CLI-címtár használatához. |

A legtöbb leckéhez ennyi elegendő! A notebookok automatikusan hitelesítenek a következő munkameneteden keresztül: `az login` a hitelesítéshez.

### 5. lépés: A Python-függőségek telepítése

```bash
pip install -r requirements.txt
```

Ezt a korábban létrehozott virtuális környezetben futtasd, majd válaszd ki azt a környezetet a notebook Jupyter-kerneljeként.

### A beállítás ellenőrzése

- [ ] Futtasd ezt: `az account show` a kernel környezetében. Ellenőrizd ezt: `tenantId` és az előfizetést itt: `id` az Azure portálon a Foundry-projekthez megjelenített címtár és előfizetés alapján.
- [ ] Futtasd ezt: `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. Egy időbélyeg azt jelenti, hogy az Entra kiadott egy Foundry-tokent; a lekérdezés nem írja ki magát a tokent. Ez **nem** teszteli a projektengedélyeket.
- [ ] Nyisd meg az előfizetés Foundry-erőforrását és projektjét. Hasonlítsd össze az ottani **Overview → Project endpoint** értékét ezzel: `AZURE_AI_PROJECT_ENDPOINT` a következő fájlban: `.env`beleértve a fiók gazdagépnevét és ezt: `/api/projects/<project-name>`. Ellenőrizd az üzembehelyezés nevét ugyanabban a projektben. Az URL önmagában nem azonosítja az előfizetést vagy a bérlőt.
- [ ] A következő után: `az login`, `az account set` vagy egy ilyen `.env` módosítása után indítsd újra a Jupyter-kernelt, majd futtasd a notebookot az első cellától. Az előzetes ellenőrzés a konfigurációt és a token megszerzését vizsgálja; az ügynök első futtatása a szolgáltatáshoz való hozzáférést ellenőrzi. Segítségkéréskor ne ossz meg tokeneket vagy kitakarás nélküli fiókkimenetet.

## Opcionális beállítás: Foundry IQ (Azure AI Search; 5. és 16. lecke)

Az 5. és a 16. lecke alapértelmezés szerint **memóriában tárolt tudásbázist** használ. Az 5. lecke soha nem lép kapcsolatba keresőszolgáltatással. A 16. lecke csak akkor vált át meglévő indexre, ha **mindkettő** `AZURE_SEARCH_SERVICE_ENDPOINT` és `AZURE_SEARCH_API_KEY` be van állítva. Csak lekérdezi az indexet, ezért **lekérdezési kulcsot**, használj, ne rendszergazdai kulcsot. Az indexmezőket lásd a [16. lecke előfeltételeinél](../16-deploying-scalable-agents/README.md#prerequisites) megadott leírásban.

Az alábbi RBAC-lépések a külön indexlétrehozási útmutatóra és a saját kódodra vonatkoznak. A leckék notebookjaihoz hagyd ki őket; nem engedélyezik a kulcs nélküli Search használatát a 16. leckében.

1. **Engedélyezd a szerepköralapú hozzáférést** a keresőszolgáltatásodon:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Rendeld magadhoz a szükséges szerepköröket** (indexek létrehozása/betöltése és lekérdezése):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Add hozzá a végpontot** a következő `.env` fájlodhoz:

| Változó | Hol található |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure portál → a saját **Azure AI Search** erőforrásod → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | A 16. lecke opcionális integrációjához: Azure portál → a keresőszolgáltatásod → **Settings** → **Keys** → **Manage query keys** |

> **Miért kulcs nélkül?** A rendszergazdai kulcsok teljes írási hozzáférést adnak a keresőszolgáltatáshoz, és kiszivároghatnak `.env` fájlokon keresztül. RBAC használatakor ehelyett a `az login` identitásodat használja a rendszer — ugyanazt a kulcs nélküli Entra ID-mintát, amelyet a kurzus notebookjai is használnak (ezen keresztül: `AzureCliCredential` / `DefaultAzureCredential`). Lásd: [Csatlakozás az Azure AI Search szolgáltatáshoz szerepkörök használatával](https://learn.microsoft.com/azure/search/search-security-rbac).

A Pythonban és .NET-ben készült teljes indexlétrehozási mintákért lásd az [Azure AI Search beállítási útmutatót](./AzureSearch.md) a részletekért.

## További beállítások az Azure OpenAI-t közvetlenül hívó notebookokhoz

A 2. leckében található Azure OpenAI-változat és a 6. leckében található rendszerüzenet-jegyzetfüzet közvetlenül az **Azure OpenAI**-t hívja meg, ahelyett, hogy egy Foundry-projekten keresztül tenné ezt. Csak azokhoz a mintákhoz állítsd be a következő változókat, amelyek használják őket; a `*-python-agent-framework.ipynb` esetében nem szükségesek.

| Változó | Hol találod |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure portal → a saját **Azure OpenAI**-erőforrásod → **Keys and Endpoint** → Endpoint (pl. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | A telepített modelled neve (pl. `gpt-5-mini`), amely támogatja a Responses API-t |
| `AZURE_OPENAI_API_KEY` | Nem kötelező — csak akkor kell, ha kulcsalapú hitelesítést használsz a `az login` / Entra ID helyett |

> A Responses API a stabil `/openai/v1/` végpontot használja, ezért nincs szükség `api-version`-ra. Jelentkezz be a `az login` használatával a kulcs nélküli Entra ID-hitelesítéshez.

## Alternatív szolgáltató: MiniMax (OpenAI-kompatibilis)

A [MiniMax](https://platform.minimaxi.com/) nagy kontextusú modelleket (akár 204K tokenig) kínál egy OpenAI-kompatibilis API-n keresztül. Mivel a Microsoft Agent Framework `OpenAIChatClient` eleme bármely OpenAI-kompatibilis végponttal működik, a MiniMaxot közvetlenül használható alternatívaként veheted igénybe azokhoz a leckékhez, amelyek a `OpenAIChatClient`-t használják.

Add hozzá ezeket a változókat a `.env` fájlhoz:

| Változó | Hol találod |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | Használd ezt: `https://api.minimax.io/v1` (alapértelmezett érték) |
| `MINIMAX_MODEL_ID` | A használni kívánt modell neve (pl. `MiniMax-M3`) |

**Példamodellek**: `MiniMax-M3` (ajánlott), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (gyorsabb válaszok). A modellnevek és az elérhetőség idővel változhatnak, és egy adott modellhez való hozzáférés függhet a fiókodtól.

A `OpenAIChatClient`-t használó kódminták (pl. a 14. leckében szereplő szállodafoglalási munkafolyamat) automatikusan felismerik és használják a MiniMax-konfigurációdat, ha a `MINIMAX_API_KEY` be van állítva.

## Alternatív szolgáltató: Novita AI (OpenAI-kompatibilis)

A [Novita AI](https://novita.ai/llm-api) OpenAI-kompatibilis API-t kínál nyílt forráskódú és élvonalbeli LLM-ekhez (DeepSeek, Llama, Qwen és mások). Mivel a Microsoft Agent Framework `OpenAIChatClient` eleme bármely OpenAI-kompatibilis végponttal működik, a Novita AI közvetlenül használható alternatívaként szolgálhat az Azure OpenAI vagy az OpenAI helyett.

Add hozzá ezeket a változókat a `.env` fájlhoz:

| Változó | Hol találod |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Dashboard](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | Használd ezt: `https://api.novita.ai/openai/v1` (alapértelmezett érték) |
| `NOVITA_MODEL_ID` | A használni kívánt modell neve (pl. `moonshotai/kimi-k3`) |

**Példamodellek**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. A Novita AI számos más nyílt forráskódú modellcsaládot is üzemeltet (Llama, Qwen, GLM és mások) — az elérhető modellek és modellazonosítóik aktuális listájáért nézd meg a [Novita AI modellkönyvtárát](https://novita.ai/llm-api).

A jelenlegi minták nem használják fel automatikusan a `NOVITA_*` változókat. A Novita AI használatához add át ezeket az értékeket explicit módon a `OpenAIChatClient` létrehozásakor az éppen futtatott mintában.

## Alternatív szolgáltató: Foundry Local (modellek futtatása az eszközön)

A [Foundry Local](https://foundrylocal.ai) egy könnyű futtatókörnyezet, amely nyelvi modelleket tölt le, kezel és szolgál ki **teljes egészében a saját gépeden**, egy OpenAI-kompatibilis API-n keresztül — felhő nélkül.

Mivel a Microsoft Agent Framework `OpenAIChatClient` eleme bármely OpenAI-kompatibilis végponttal működik, a Foundry Local az Azure OpenAI helyett közvetlenül használható helyi alternatíva.

**1. A Foundry Local telepítése**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Modell letöltése és futtatása** (ez elindítja a helyi szolgáltatást is):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. A modell betöltéséhez és a helyi végpont elindításához használt Python SDK telepítése:**

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. A Microsoft Agent Framework átirányítása a helyi modellre:**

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

> **Megjegyzés:** A Foundry Local OpenAI-kompatibilis **Chat Completions** végpontot tesz elérhetővé. Helyi fejlesztéshez és offline helyzetekhez használd. A teljes **Responses API** funkciókészlethez (állapottartó beszélgetések stb.) használj Azure OpenAI-t vagy Microsoft Foundry-projektet.

## További beállítások a 8. leckéhez (Bing-alapú munkafolyamat)

A 8. leckében szereplő feltételes munkafolyamat-minta a **Grounding with Bing Search** funkciót használja. Ehhez külön, fizetős Bing-erőforrásra van szükség, amely csatlakozik a Foundry-projektedhez, valamint egy olyan modelltelepítésre, amely támogatja ezt az eszközt. Kérj meg egy projektadminisztrátort az erőforrás létrehozására és csatlakoztatására; a jegyzetfüzetet naponta használóknak csak a meglévő projektkapcsolat használatára vonatkozó engedélyre van szükségük. Az aktuális beállítási lépésekért lásd a [Grounding agents with Bing Search tools](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) című útmutatót.

Ha futtatni szeretnéd a mintát, állítsd be ezt a változót a `.env` fájlban:

| Változó | Hol találod |
|----------|-----------------|
| `BING_CONNECTION_ID` | A Foundry-projektedben nyisd meg a **Connections** részt, válaszd ki a Bing Search-kapcsolatot, majd másold ki a teljes projektkapcsolat-azonosítóját. Lásd a [Bing Search beállítási útmutatóját](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Hibaelhárítás

### „Authentication failed against tenant” vagy AADSTS-hibák

Ellenőrizd a projekt címtárát, majd futtasd a `az login --tenant "<tenant-id>"` parancsot, és válaszd ki újra az előfizetését. Ha beállítottad a `AZURE_TENANT_ID` változót, annak egyeznie kell. Fejezd be az interaktív MFA- vagy hozzájárulási folyamatot. Ha a hiba továbbra is fennáll, a diagnosztizálásához használd a konkrét AADSTS-kódot; új címtár létrehozása nem biztosít hozzáférést a meglévő projekthez.

### 401-es vagy 403-as PermissionDenied hiba

A **401**-es hiba általában azt jelenti, hogy a szolgáltatás nem fogadta el a tokent: ellenőrizd a bejelentkezést, a bérlőt, a projekt végpontját és a token célközönségét a [Beállítás ellenőrzése](#verify-your-setup) útmutatóban. Sikeres tokenbeszerzés után a **403**-as hiba általában azt jelenti, hogy a bejelentkezett rendszerbiztonsági tag nem rendelkezik **Foundry User** szerepkörrel az adott projekten. Újrapróbálkozás előtt ellenőrizd a tényleges hozzárendelést, a hatókört és az érvénybe lépéshez szükséges időt. Egy közvetlen Azure OpenAI-modellhívás sikeressége nem bizonyítja a Foundry Agent Service-hez való hozzáférést.

### A terminál működik, de a jegyzetfüzet nem

A VS Code-ban a **Select Kernel** lehetőséggel válaszd ki azt a Python-környezetet, amelybe a `requirements.txt` elemet telepítetted. Ha bizonytalan vagy, ellenőrizd a `import sys; print(sys.executable)` értékét a jegyzetfüzetben. A helyi terminál, a távoli kernel és a Codespace különböző CLI-munkamenetekkel rendelkezhet. Jelentkezz be azon a helyen, ahol a kernel fut, ellenőrizd, hogy nem írják-e felül elavult rendszerhéj-változók a `.env` értékét, indítsd újra a kernelt, majd futtasd újra a kódot az első cellától. A VS Code Azure-fiókja eltérhet a `az account show` értékétől; ezek a jegyzetfüzetek szándékosan az utóbbit használják.

Ha egy másik minta a `DefaultAzureCredential` elemet használja, [annak hitelesítőadat-lánca](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) a CLI előtt kiválaszthat egy környezeti változókkal konfigurált szolgáltatásnevet, felügyelt identitást vagy gyorsítótárazott VS Code-identitást. Ellenőrizd, melyik identitás rendelkezik a projekt szerepkörével. Helyi, CLI-alapú feladathoz a `AzureCliCredential` elemet használd ahelyett, hogy nem szándékolt identitáshoz rendelnél engedélyeket.

### A bejelentkezési ablak nem működik Windows rendszeren, vagy távolról nem nyitható meg

Windows Web Account Manager (WAM) hiba esetén próbáld meg a böngészős bejelentkezést: futtasd a `az config set core.enable_broker_on_windows=false` parancsot, majd a `az login --tenant "<tenant-id>"` parancsot. A WAM visszaállításához állítsd vissza a beállítást erre: `true`. Codespaces, SSH vagy más, böngésző nélküli környezet esetén futtasd a `az login --tenant "<tenant-id>" --use-device-code` parancsot **a távoli terminálban**, majd kövesd az utasításokat. Lásd az [interaktív Azure CLI-bejelentkezésről szóló útmutatót](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### SSL-tanúsítvány-ellenőrzési hibák macOS rendszeren

Ha macOS rendszert használsz, és az alábbihoz hasonló hibát tapasztalsz:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Ez egy ismert, macOS rendszeren előforduló Python-probléma, amely miatt a rendszer SSL-tanúsítványai nem válnak automatikusan megbízhatóvá. Próbáld ki sorban a következő megoldásokat:

**1. lehetőség: Futtasd a Python Install Certificates parancsfájlját (ajánlott)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**2. lehetőség: Telepítsd és használd a `truststore` elemet**

```bash
pip install truststore
```

Ezután add hozzá a következőket a jegyzetfüzeted vagy parancsfájlod elejéhez, mielőtt bármilyen hálózati hívást indítanál:

```python
import truststore
truststore.inject_into_ssl()
```

## Elakadtál valahol?

Ha bármilyen problémád adódik a beállítás futtatásakor, csatlakozz az <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord-közösségünkhöz</a>, vagy <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">hozz létre egy hibajegyet</a>.

## Következő lecke

Most már készen állsz a kurzus kódjának futtatására. Jó tanulást az AI-ügynökök világának felfedezéséhez!

[Bevezetés az AI-ügynökökbe és az ügynökök felhasználási eseteibe](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->