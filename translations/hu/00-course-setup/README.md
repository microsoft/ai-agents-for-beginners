# A kurzus beállítása

## Bevezetés

Ez a lecke bemutatja, hogyan futtathatók a kurzus kódmintái.

## Csatlakozz más tanulókhoz, és kérj segítséget

Mielőtt klónoznád a tárolót, csatlakozz a [AI Agents For Beginners Discord-csatornához](https://aka.ms/ai-agents/discord) ha segítségre van szükséged a beállításhoz, kérdéseid vannak a kurzussal kapcsolatban, vagy kapcsolatba szeretnél lépni más tanulókkal.

## A tároló klónozása vagy elágaztatása

Első lépésként klónozd vagy ágaztasd el a GitHub-tárolót. Így létrejön a kurzusanyag saját példánya, amelyben futtathatod, tesztelheted és módosíthatod a kódot!

Ehhez kattints a következő hivatkozásra: <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">a tároló elágaztatása</a>

Most már rendelkezned kell a kurzus saját, elágaztatott példányával, amelyet az alábbi hivatkozáson érhetsz el:

![Elágaztatott tároló](../../../translated_images/hu/forked-repo.33f27ca1901baa6a.webp)

### Sekély klónozás (műhelymunkához ajánlott / Codespaces)

  >A teljes tároló nagy méretű lehet (~3 GB) ha a teljes előzményt és az összes fájlt töltöd le. Ha csak a műhelymunkán veszel részt, vagy csak néhány lecke mappájára van szükséged, a sekély klónozás (vagy a ritka klónozás) jóval kevesebb adatot tölt le.

#### Gyors sekély klónozás — minimális előzmény, minden fájl

Cseréld le a következőre: `<your-username>` az alábbi parancsokban a saját elágazásod URL-címét (vagy ha úgy szeretnéd, az eredeti tároló URL-címét).

A legutóbbi véglegesítés előzményeinek klónozása (kis méretű letöltés):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Egy adott ág klónozása:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Részleges (ritka) klónozás — minimális blobok, csak a kiválasztott mappák

Ez részleges klónozást és sparse-checkoutot használ (a Git 2.25-ös vagy újabb verziója szükséges hozzá; részleges klónozást támogató, korszerű Git használata ajánlott):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Lépj be a tároló mappájába:

```bash
cd ai-agents-for-beginners
```

Ezután add meg, mely mappákat szeretnéd (az alábbi példa két mappát mutat be):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

A klónozás és a fájlok ellenőrzése után, ha csak a fájlokra van szükséged, és tárhelyet szeretnél felszabadítani (Git-előzmények nélkül), töröld a tároló metaadatait (💀 visszafordíthatatlan — elveszíted az összes Git-funkciót):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### GitHub Codespaces használata (helyi, nagy méretű letöltések elkerüléséhez ajánlott)

- Hozz létre egy új Codespace-et ehhez a tárolóhoz a következőn keresztül: [GitHub felület](https://github.com/codespaces).  

- Az újonnan létrehozott Codespace termináljában futtasd a fenti sekély klónozási parancsok egyikét/hogy csak a szükséges lecke-mappák kerüljenek a Codespace-munkaterületre.
- Nem kötelező: a Codespaces-környezetben végzett klónozás után töröld a .git mappát a további tárhely felszabadításához (lásd a fenti törlési parancsokat).
- Megjegyzés: Ha inkább közvetlenül a Codespaces-környezetben nyitnád meg a tárolót (további klónozás nélkül), vedd figyelembe, hogy a Codespaces létrehozza a fejlesztői konténer környezetét, és így a szükségesnél több erőforrást is lefoglalhat.

#### Tippek

- Ha szerkeszteni szeretnéd, mindig cseréld le a klónozási URL-címet a saját elágazásod címére/és véglegesítsd a módosításokat.
- Ha később további előzményekre vagy fájlokra lesz szükséged, lekérheted őket, vagy módosíthatod a sparse-checkout beállítását további mappák bevonásához.

## A kód futtatása

Ez a kurzus Jupyter-jegyzetfüzeteket kínál, amelyekkel gyakorlati tapasztalatot szerezhetsz az AI-ügynökök létrehozásában.

A Foundry-jegyzetfüzetek a következőt használják: **Microsoft Agent Framework (MAF)**. `FoundryChatClient` kéréseket küld a **Foundry-projekted Responses API-jának**. Az ügynök és a Python-eszközei a kernelben futnak; a meghívása `as_agent()` nem tesz közzé üzemeltetett ügynököt.

Az alábbi utasítások a következőkre vonatkoznak: `*-python-agent-framework.ipynb` jegyzetfüzetek. Más Python-kódmintáknak, köztük a különálló Azure OpenAI- és helyi modellhez készült jegyzetfüzeteknek saját előfeltételeik vannak.

## Követelmények

- Python 3.12 vagy újabb
  - **MEGJEGYZÉS**: Ha nincs telepítve a Python 3.12, telepítsd. Ezután a megfelelő verziók requirements.txt fájlból történő telepítéséhez a python3.12 használatával hozd létre a virtuális környezetet.
  
    >Példa

    Python virtuális környezet mappájának létrehozása:

    ```bash
    python -m venv venv
    ```

    Ezután aktiváld a virtuális környezetet ehhez:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10 vagy újabb: A .NET-et használó kódmintákhoz telepítsd a következőt: [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) vagy újabb verziót. Ezután ellenőrizd a telepített .NET SDK verzióját:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Hitelesítéshez szükséges. Innen telepíthető: [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure-előfizetés** — A Microsoft Foundry és a Microsoft Foundry Agent Service eléréséhez.
- **Microsoft Foundry-projekt** — Egy üzembe helyezett modellel rendelkező projekt (például `gpt-5-mini`). Lásd alább: [1. lépés](#step-1-create-a-microsoft-foundry-project) .

A tároló gyökérmappájában mellékeltünk egy `requirements.txt` fájlt, amely tartalmazza a kódminták futtatásához szükséges összes Python-csomagot.

A csomagokat a következő parancs futtatásával telepítheted a terminálban, a tároló gyökérmappájából:

```bash
pip install -r requirements.txt
```

Javasoljuk Python virtuális környezet létrehozását az ütközések és problémák elkerüléséhez.

## A VSCode beállítása

Győződj meg róla, hogy a Python megfelelő verzióját használod a VSCode-ban.

![kép](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## A Microsoft Foundry és a Microsoft Foundry Agent Service beállítása

### 1. lépés: Microsoft Foundry-projekt létrehozása

A jegyzetfüzetek futtatásához egy Microsoft Foundry **projektre** van szükséged, amelyben egy modell üzembe van helyezve. Ha már hozzáférsz egy ilyenhez, ugorj a 2. lépésre. Egyébként hozd létre a projektet a Microsoft Foundry jelenlegi felületén; hubra nincs szükség.

1. Lépj a következő címre: [ai.azure.com](https://ai.azure.com) és jelentkezz be az Azure-fiókoddal.
2. Válaszd a **Projekt létrehozása** lehetőséget, majd kövesd az utasításokat a projekt létrehozásához.
3. A projektben lépj a következőre: **Build** → **Models**, válassz egy támogatott modellt, és helyezd üzembe.

### 2. lépés: A projektvégpont és a modell üzembehelyezési nevének lekérése

A Microsoft Foundry portálon nyisd meg a projektet:

- **Projektvégpont** — Lépj az **Áttekintés** lapra, és másold ki a végpont URL-címét.

![Projektkapcsolati karakterlánc](../../../translated_images/hu/project-endpoint.8cf04c9975bbfbf1.webp)

- **Modell üzembehelyezési neve** — Lépj a következőre: **Build** → **Models**, válaszd ki az üzembe helyezett modellt, és jegyezd fel az üzembehelyezési nevét.

### 3. lépés: Jelentkezz be az Azure-ba a következővel: `az login`

Futtasd a `az login` parancsot egy terminálban **azon a gépen vagy Codespace-ben, ahol a Jupyter kernel fut**. Válaszd ki az 1. lépésben létrehozott projektet tartalmazó előfizetést.

#### Személyes Microsoft-fiókok

Személyes Microsoft-fiókkal (például `@hotmail.com` vagy `@outlook.com`) Azure ingyenes vagy használatalapú előfizetéssel is használhatók ezek a jegyzetfüzetek. Nincs **szükséged** munkahelyi vagy iskolai fiókra, illetve új bérlőre. Az előfizetésed már hozzá van rendelve egy Microsoft Entra-bérlőhöz, amelyet gyakran így neveznek: **Alapértelmezett címtár**. Továbbra is szükséged lesz egy elérhető modellüzembe helyezésre és kvótára; a modellhívások díjkötelesek lehetnek.

Az Azure Portalon válts át arra a címtárra, amely az előfizetésedet tartalmazza, és másold ki a **Microsoft Entra ID → Áttekintés → Bérlőazonosító**. Ha a CLI-ben már a megfelelő előfizetés van kiválasztva, a `az account show --query tenantId -o tsv` ugyanazt az azonosítót adja meg. Cseréld le az alábbi helyőrzőket (a szögletes zárójelekkel együtt):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Miért? `az login`?** Ezek a jegyzetfüzetek a következőt használják: `AzureCliCredential` így a kiválasztott CLI-identitást használják, nem a szerkesztőben gyorsítótárazott másik fiókot. Nincs szükség modell-API-kulcsra. Általában nem **kell** megadnod a `--scope`paramétert: az SDK tokent kér a szolgáltatáshoz. Ha a CLI kifejezetten arra kér, hogy jelentkezz be újra a Foundry-erőforráshoz, használd a `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`előtagot. Tartsd meg a `https://` előtagot.

#### A tanuló hozzáférésének biztosítása a projekthez

Ha meglévő üzembe helyezésen szeretnéd futtatni ezeket a jegyzetfüzeteket, használd a **Foundry User** (korábbi nevén **Azure AI User**) szerepkört a **Foundry-projekten**, vagy az annak szülő erőforrásától örökölt, azzal egyenértékű adatsík-engedélyeket. Ez a szerepkör lehetővé teszi a projektkövetkeztetést és az ügynökök létrehozását. Az Azure-erőforrás megtekintésére vagy kezelésére vonatkozó engedély önmagában nem biztosít adatsík-hozzáférést. A projekt létrehozása és a modell üzembe helyezése az 1. lépésben külön rendszergazdai feladat.

A projekt **Hozzáférés-vezérlés (IAM)**, részében ellenőrizd a tanuló hozzáférését, mielőtt szerepkört rendelsz hozzá. Ha szükséges, kérj meg valakit, akinek van engedélye szerepkörök hozzárendelésére az adott hatókörben (például egy **Tulajdonost** azon a hatókörön belül) a következő parancs futtatására. Használd a tanuló **felhasználói objektumazonosítóját a projekt bérlőjében**, ne az e-mail-címét, a bérlőazonosítóját vagy az előfizetés-azonosítóját. Bejelentkezés után a tanuló a következővel kérheti le az azonosítót: `az ad signed-in-user show --query id -o tsv`. Másold ki a projekt teljes Azure-beli **erőforrás-azonosítóját** (amelynek vége `/accounts/<account>/projects/<project>`) a portál tulajdonságaiból; ez **nem** a HTTPS-végpont.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Ez a Microsoft Learn által ajánlott stabil szerepkör-azonosító a következőhöz: [szerepköralapú hozzáférés-vezérlés a Foundryban](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Az új hozzárendelés érvénybe lépéséhez várj néhány percet.

### 4. lépés: Hozd létre a `.env` fájlt

Másold le a példafájlt:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

Nyisd meg a `.env` fájlt, és töltsd ki ezt a két értéket:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Változó | Hol található? |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry-portál → projekt → **Áttekintés** lap |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry-portál → **Build** → **Models** → az üzembe helyezett modell üzembehelyezési neve |
| `AZURE_TENANT_ID` (nem kötelező) | Állítsd be a 3. lépésben megadott bérlőazonosítóra, hogy a tokenkérelmek a projekt címtárához legyenek rögzítve. Hagyd beállítás nélkül, ha az aktív CLI-címtárat szeretnéd használni. |

A legtöbb leckéhez ennyi elegendő! A jegyzetfüzetek automatikusan hitelesítenek a következőn keresztül: `az login` munkameneted.

### 5. lépés: Python-függőségek telepítése

```bash
pip install -r requirements.txt
```

Futtasd ezt a korábban létrehozott virtuális környezetben, majd válaszd ki ezt a környezetet a jegyzetfüzet Jupyter-kerneljeként.

### A beállítás ellenőrzése

- [ ] Futtasd a `az account show` parancsot a kernel környezetében. Ellenőrizd, hogy a `tenantId` és az előfizetés `id` megegyezik-e az Azure Portalon a Foundry-projektnél látható címtárral és előfizetéssel.
- [ ] Futtasd a `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`parancsot. Az időbélyeg azt jelenti, hogy az Entra kiadott egy Foundry-tokent; a lekérdezés nem jeleníti meg magát a tokent. Ez nem **ellenőrzi** a projekthez való jogosultságokat.
- [ ] Nyisd meg az előfizetés Foundry-erőforrását és projektjét. Hasonlítsd össze a **Áttekintés → Projektvégpont** értékét a `AZURE_AI_PROJECT_ENDPOINT` fájlbeli értékkel `.env`, beleértve a fiók állomásnevét és a `/api/projects/<project-name>`értékét is. Ellenőrizd az üzembehelyezési nevet ugyanabban a projektben. Az URL önmagában nem azonosítja az előfizetést vagy a bérlőt.
- [ ] A `az login`, `az account set` módosítását `.env` vagy egy szerkesztést követően indítsd újra a Jupyter-kernelt, majd futtasd a jegyzetfüzetet az első cellától. Az előzetes ellenőrzések a konfigurációt és a token beszerzését vizsgálják; az első ügynökfuttatás a szolgáltatáshoz való hozzáférést ellenőrzi. Segítségkéréskor ne ossz meg tokeneket vagy kitakarás nélküli fiókadatokat.

## Nem kötelező beállítás: Foundry IQ (Azure AI Search; 5. és 16. lecke)

Az 5. és a 16. lecke alapértelmezés szerint egy **memóriában tárolt tudásbázist** használ. Az 5. lecke nem kapcsolódik Search-szolgáltatáshoz. A 16. lecke csak akkor vált át meglévő index használatára, ha **mindkettő** `AZURE_SEARCH_SERVICE_ENDPOINT` és `AZURE_SEARCH_API_KEY` be van állítva. A lecke csak lekérdezi az indexet, ezért használj **lekérdezési kulcsot**, rendszergazdai kulcs helyett. Lásd a [16. lecke előfeltételeit](../16-deploying-scalable-agents/README.md#prerequisites) az indexmezőkkel kapcsolatban.

Az alábbi RBAC-lépések a különálló indexlétrehozási útmutatóra és a saját kódodra vonatkoznak. Hagyd ki őket a leckék jegyzetfüzeteinél; ezek nem teszik lehetővé a kulcs nélküli Search használatát a 16. leckében.

1. **Szerepköralapú hozzáférés engedélyezése** a Search-szolgáltatáson:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Rendeld hozzá magadhoz a szükséges szerepköröket** (indexek létrehozása/indexek feltöltése és lekérdezése):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Add hozzá a végpontot** a következőhöz: `.env` fájl:

| Változó | Hol található? |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure Portal → a **Azure AI Search** erőforrásod → **Áttekintés** → URL |
| `AZURE_SEARCH_API_KEY` | A 16. lecke nem kötelező integrációjához: Azure Portal → a Search-szolgáltatásod → **Beállítások** → **Kulcsok** → **Lekérdezési kulcsok kezelése** |

> **Miért érdemes kulcs nélkül használni??** A rendszergazdai kulcsok teljes írási hozzáférést biztosítanak a Search-szolgáltatáshoz, és kiszivároghatnak a `.env` fájlokon keresztül. RBAC használatakor helyettük a `az login` rendszered használatos — ugyanaz a kulcs nélküli Entra ID-minta, amelyet a kurzus jegyzetfüzetei is alkalmaznak (a következőn keresztül: `AzureCliCredential` / `DefaultAzureCredential`). Lásd: [Csatlakozás az Azure AI Searchhöz szerepkörökkel](https://learn.microsoft.com/azure/search/search-security-rbac).

A teljes, indexlétrehozási Python- és .NET-kódmintákért lásd az [Azure AI Search beállítási útmutatót](./AzureSearch.md) .

## További beállítások az Azure OpenAI-t közvetlenül hívó jegyzetfüzetekhez

A 2. leckében szereplő Azure OpenAI-változat és a 6. leckében található rendszerüzenet-notebook közvetlenül hívja **Azure OpenAI** ahelyett, hogy egy Foundry-projekten keresztül működne. Az alábbi változókat csak azoknál a mintáknál állítsd be, amelyek használják őket; ezek nem szükségesek a következőhöz: `*-python-agent-framework.ipynb`.

| Változó | Hol található |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure Portal → a saját **Azure OpenAI** erőforrásod → **Kulcsok és végpont** → Végpont (pl. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Az üzembe helyezett modell neve (pl. `gpt-5-mini`) amely támogatja a Responses API-t |
| `AZURE_OPENAI_API_KEY` | Nem kötelező — csak akkor szükséges, ha kulcsalapú hitelesítést használsz az alábbi helyett: `az login` / Entra ID |

> A Responses API stabil `/openai/v1/` végpontot használ, ezért nincs szükség `api-version` beállítására. Jelentkezz be a következővel: `az login` a kulcs nélküli Entra ID-hitelesítés használatához.

## Alternatív szolgáltató: MiniMax (OpenAI-kompatibilis)

[A MiniMax](https://platform.minimaxi.com/) nagy kontextusablakú modelleket kínál (akár 204K tokenig) egy OpenAI-kompatibilis API-n keresztül. Mivel a Microsoft Agent Framework `OpenAIChatClient` bármely OpenAI-kompatibilis végponttal működik, a MiniMax helyettesítő alternatívaként használható azoknál a leckéknél, amelyek a következőt használják: `OpenAIChatClient`.

Add hozzá ezeket a változókat a következőhöz: `.env` fájl:

| Változó | Hol található |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API-kulcsok |
| `MINIMAX_BASE_URL` | Használd a `https://api.minimax.io/v1` (alapértelmezett értéket) |
| `MINIMAX_MODEL_ID` | Használandó modell neve (pl. `MiniMax-M3`) |

**Példamodellek**: `MiniMax-M3` (ajánlott), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (gyorsabb válaszok). A modellnevek és az elérhetőség idővel változhatnak, és egy adott modellhez való hozzáférés a fiókodtól is függhet.

A következőt használó kódminták: `OpenAIChatClient` (pl. a 14. lecke szállodafoglalási munkafolyamata) automatikusan felismerik és használják a MiniMax-konfigurációdat, ha a következő `MINIMAX_API_KEY` be van állítva.

## Alternatív szolgáltató: Novita AI (OpenAI-kompatibilis)

[A Novita AI](https://novita.ai/llm-api) OpenAI-kompatibilis API-t kínál nyílt forráskódú és élvonalbeli LLM-ekhez (DeepSeek, Llama, Qwen és mások). Mivel a Microsoft Agent Framework `OpenAIChatClient` bármely OpenAI-kompatibilis végponttal működik, a Novita AI az Azure OpenAI vagy az OpenAI helyettesítő alternatívájaként használható.

Add hozzá ezeket a változókat a következőhöz: `.env` fájl:

| Változó | Hol található |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI irányítópult](https://novita.ai/settings/key-management) → API-kulcsok |
| `NOVITA_BASE_URL` | Használd a `https://api.novita.ai/openai/v1` (alapértelmezett értéket) |
| `NOVITA_MODEL_ID` | Használandó modell neve (pl. `moonshotai/kimi-k3`) |

**Példamodellek**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. A Novita AI számos más nyílt forráskódú modellcsaládot is kínál (Llama, Qwen, GLM és mások) — az aktuálisan elérhető modellek és modellazonosítóik listáját a [Novita AI modellkönyvtárában](https://novita.ai/llm-api) találod.

Az aktuális minták nem használják automatikusan a `NOVITA_*` változókat. A Novita AI használatához add át ezeket az értékeket kifejezetten a következő létrehozásakor: `OpenAIChatClient` az éppen futtatott mintában.

## Alternatív szolgáltató: Foundry Local (Modellek futtatása az eszközön)

[A Foundry Local](https://foundrylocal.ai) egy könnyű futtatókörnyezet, amely nyelvi modelleket tölt le, kezel és szolgál ki **teljes egészében a saját gépeden** egy OpenAI-kompatibilis API-n keresztül — felhő nélkül.

Mivel a Microsoft Agent Framework `OpenAIChatClient` bármely OpenAI-kompatibilis végponttal működik, a Foundry Local az Azure OpenAI helyben futó alternatívájaként használható.

**1. A Foundry Local telepítése**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Modell letöltése és futtatása** (ez egyúttal elindítja a helyi szolgáltatást is):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. A Python SDK telepítése** amely a modell betöltésére és a helyi végpont elindítására szolgál:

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

> **Megjegyzés:** A Foundry Local OpenAI-kompatibilis **Chat Completions** végpontot biztosít. Helyi fejlesztéshez és internetkapcsolat nélküli használathoz alkalmazd. A teljes **Responses API** funkciókészlethez (állapottartó beszélgetésekhez stb.)használj Azure OpenAI-t vagy Microsoft Foundry-projektet.

## További beállítás a 8. leckéhez (Bing Grounding-munkafolyamat)

A 8. leckében szereplő feltételes munkafolyamat-minta a következőt használja: **Grounding a Bing Search segítségével**. Ehhez külön, fizetős Bing-erőforrásra van szükség, amely csatlakozik a Foundry-projekthez, valamint egy olyan modell üzembe helyezésére, amely támogatja az eszközt. Kérd meg a projekt egyik rendszergazdáját az erőforrás létrehozására és csatlakoztatására; a notebookot napi szinten használóknak csak a meglévő projektkapcsolat használatára kell jogosultságot kapniuk. Lásd: [Grounding-ügynökök Bing Search-eszközökkel](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) az aktuális beállítási lépésekért.

Állítsd be ezt a változót a következőben: `.env` ha futtatni szeretnéd a mintát:

| Változó | Hol található |
|----------|-----------------|
| `BING_CONNECTION_ID` | A Foundry-projektedben nyisd meg a **Kapcsolatok**, részt, válaszd ki a Bing Search-kapcsolatot, majd másold ki a projektkapcsolat teljes azonosítóját. Lásd a [Bing Search beállítási útmutatóját](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Hibaelhárítás

### „Sikertelen hitelesítés a bérlővel” vagy AADSTS-hibák

Ellenőrizd a projekt könyvtárát, majd futtasd a következőt: `az login --tenant "<tenant-id>"` és válaszd ki újra az előfizetését. Ha beállítod a következőt: `AZURE_TENANT_ID`, annak egyeznie kell. Hajts végre minden interaktív MFA- vagy hozzájárulási kérést. Ha a hiba továbbra is fennáll, a diagnosztizáláshoz használd a konkrét AADSTS-kódot; új könyvtár létrehozása nem biztosít hozzáférést a meglévő projekthez.

### 401-es vagy 403-as PermissionDenied-hiba

A **401** általában azt jelenti, hogy a szolgáltatás nem fogadta el a tokent: ellenőrizd a bejelentkezést, a bérlőt, a projektvégpontot és a token célközönségét a következő részben: [A beállítás ellenőrzése](#verify-your-setup). A **403** a sikeres tokenbeszerzés után általában azt jelenti, hogy a bejelentkezett identitásnak nincs **Foundry User** szerepköre az adott projekten. Újrapróbálkozás előtt ellenőrizd a tényleges hozzárendelést, a hatókört és a propagálási időt. Az Azure OpenAI-modell közvetlen, sikeres meghívása nem bizonyítja a Foundry Agent Service-hez való hozzáférést.

### A terminál működik, de a notebook nem

A VS Code-ban használd a **Kernel kiválasztása** lehetőséget annak a Python-környezetnek a kiválasztásához, ahová telepítetted a következőt: `requirements.txt`. Ha bizonytalan vagy, ellenőrizd a notebookban a következőt: `import sys; print(sys.executable)` . A helyi terminál, a távoli kernel és a Codespace külön CLI-munkameneteket használhat. Jelentkezz be azon a helyen, ahol a kernel fut, ellenőrizd, hogy nincsenek-e elavult shell-változók, amelyek felülírják a következőt: `.env`, indítsd újra a kernelt, majd futtasd újra a kódot az első cellától. A VS Code Azure-fiókja eltérhet a következőtől: `az account show`; ezek a notebookok szándékosan az utóbbit használják.

Ha egy másik minta a következőt használja: `DefaultAzureCredential`, [a hitelesítő adatok lánca](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) a CLI előtt kiválaszthat környezeti változókkal konfigurált szolgáltatásnevet, felügyelt identitást vagy gyorsítótárazott VS Code-identitást. Ellenőrizd, melyik identitás rendelkezik a projektszerepkörrel. Helyi, CLI-alapú feladathoz használd a következőt: `AzureCliCredential` ahelyett, hogy egy nem szándékolt identitáshoz rendelnél jogosultságokat.

### A bejelentkezési ablak nem működik Windows rendszeren, vagy távolról nem nyitható meg

Windows Web Account Manager- ( (WAM) ) hiba esetén próbáld meg a böngészős bejelentkezést: futtasd a következőt: `az config set core.enable_broker_on_windows=false`, majd a következőt: `az login --tenant "<tenant-id>"`. A WAM visszaállításához állítsd vissza ezt a beállítást: `true` . Codespaces, SSH vagy más, böngésző nélküli környezet esetén futtasd a következőt: `az login --tenant "<tenant-id>" --use-device-code` **a távoli terminálban** és kövesd az utasításait. Lásd: [interaktív Azure CLI-bejelentkezés](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### SSL-tanúsítvány-ellenőrzési hibák macOS rendszeren

Ha macOS rendszert használsz, és ehhez hasonló hibát tapasztalsz:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Ez egy ismert macOS-es Python-probléma, amelynél a rendszer SSL-tanúsítványai nem válnak automatikusan megbízhatóvá. Próbáld ki az alábbi megoldásokat sorrendben:

**1. lehetőség: Futtasd a Python tanúsítványtelepítő szkriptjét (ajánlott)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**2. lehetőség: Telepítsd és használd a következőt: `truststore`**

```bash
pip install truststore
```

Ezután add hozzá az alábbi sort a notebook vagy a szkript elejéhez, mielőtt bármilyen hálózati hívást kezdeményeznél:

```python
import truststore
truststore.inject_into_ssl()
```

## Elakadtál valahol?

Ha bármilyen problémád adódik a beállítás futtatása során, csatlakozz a <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discordhoz</a> vagy <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">hozz létre egy hibajegyet</a>.

## Következő lecke

Most már készen állsz arra, hogy futtasd a kurzus kódját. Jó tanulást az AI-ügynökök világának további megismeréséhez! 

[Bevezetés az AI-ügynökökbe és az ügynökök felhasználási eseteibe](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->