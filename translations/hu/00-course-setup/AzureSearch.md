# Foundry IQ (Azure AI Search) Beállítási útmutató

Ez az útmutató egy Azure AI Search-szolgáltatást és -indexet állít be a kurzus közvetlen keresési példáihoz. A termék jelenlegi neve: **Foundry IQ (Azure AI Search)**. Az index felügyelt Foundry-ügynök eszközeként való csatlakoztatása külön integráció; lásd a [Foundry IQ eszközútmutatóját](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Előfeltételek

Mielőtt elkezdené, győződjön meg arról, hogy rendelkezik a következőkkel:

- Azure-előfizetés. Ha még nincs Azure-előfizetése, ingyenes fiókot hozhat létre itt: [Azure ingyenes fiók](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## 1. lépés: Azure Storage-fiók létrehozása

1. Új Azure Storage-fiók létrehozásához kövesse ezt az útmutatót: [Azure Storage-fiók létrehozása](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal).
   **MEGJEGYZÉS**: Győződjön meg arról, hogy a Storage-fiók típusa Standard General Purpose V2.

## 2. lépés: Foundry IQ (Azure AI Search) szolgáltatás létrehozása

1. Jelentkezzen be az [Azure Portalra](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. A bal oldali navigációs panelen kattintson a **Erőforrás létrehozása**.
3. elemre. A keresőmezőbe írja be, hogy „Azure AI Search”, majd válassza ki az **Azure AI Search** lehetőséget a találatok listájából.
4. Kattintson a **Létrehozás** gombra.
5. Az **Alapvető beállítások** lapon adja meg a következő adatokat:
   - **Előfizetés**: Válassza ki az Azure-előfizetését.
   - **Erőforráscsoport**: Hozzon létre egy új erőforráscsoportot, vagy válasszon ki egy meglévőt.
   - **Erőforrás neve**: Adjon meg egy egyedi nevet a keresési szolgáltatásnak.
   - **Régió**: Válassza ki a felhasználóihoz legközelebb eső régiót.
   - **Díjszabási szint**: Válassza ki az igényeinek megfelelő díjszabási szintet. Teszteléshez kezdheti az ingyenes szinttel.
6. Kattintson a **Ellenőrzés és létrehozás**.
7. elemre. Ellenőrizze a beállításokat, majd kattintson a **Létrehozás** gombra a keresési szolgáltatás létrehozásához.

## 3. lépés: Ismerkedés a Foundry IQ-val (Azure AI Search)

1. Az üzembe helyezés befejezése után keresse meg a keresési szolgáltatást az Azure Portalon.
2. A keresési szolgáltatás áttekintő paneljén másolja ki az URL-címet. Ehhez hasonlóan kell kinéznie: `https://<service-name>.search.windows.net`.
3. **(Ajánlott)** Engedélyezze a kulcs nélküli hozzáférést Microsoft Entra ID használatával (RBAC) az alábbi 4. lépésben bemutatott módon — kulcsra nincs szükség. Az útmutató példái indexeket hoznak létre,/frissítenek és dokumentumokat töltenek fel; ehhez szükséges a **Search Service Contributor** és a **Search Index Data Contributor** szerepkör, (vagy kulcsalapú hitelesítés esetén a **elsődleges rendszergazdai kulcs** — nem a lekérdezési kulcs). RBAC csak akkor nem használható, ha megnyitja a **Beállítások > Kulcsok** panelt, és kimásolja az **elsődleges rendszergazdai kulcsot**.
4. Kövesse a [Rövid útmutató](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) oldal lépéseit egy index létrehozásához, adatok feltöltéséhez és keresés végrehajtásához.

## 4. lépés: Az Azure AI Search-eszközök használata

Az Azure AI Search különféle eszközökkel integrálható, hogy továbbfejlessze a keresési képességeket. A speciális konfigurációkhoz és műveletekhez használhatja az Azure CLI-t, a Python SDK-t, a .NET SDK-t és más eszközöket.

### Az Azure CLI használata

1. Telepítse az Azure CLI-t az alábbi útmutató szerint: [Az Azure CLI telepítése](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. Jelentkezzen be az Azure CLI-be a következő paranccsal:

   ```bash
   az login
   ```
3. **(Ajánlott) Engedélyezze a kulcs nélküli hozzáférést Microsoft Entra ID használatával (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    Ha az RBAC engedélyezve van, az alábbi Python- és .NET SDK-példák hitelesítése a `DefaultAzureCredential`segítségével történik, amely a `az login` munkamenetét használja helyi fejlesztés során — rendszergazdai kulcsra nincs szükség. Lásd: [Csatlakozás az Azure AI Search szolgáltatáshoz szerepkörök használatával](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Tartalék megoldás) Kulcsalapú hitelesítés** — csak akkor, ha nem használható az RBAC; ilyenkor tárolja a rendszergazdai kulcsot is:

#### Tárolja az Azure AI Search-példány végpontját és API-kulcsát környezeti változókban.

   * **zsh / bash**
     ```bash
     # az search service show has no "endpoint" field; build the URL from the service name.
     export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
     export AZURE_SEARCH_API_KEY=$(az search admin-key show -g <resource-group> --service-name <service-name> --query "primaryKey" -o tsv)
     ```

   * **PowerShell**
     ```powershell
     # az search service show has no "endpoint" field; build the URL from the service name.
     $env:AZURE_SEARCH_SERVICE_ENDPOINT = "https://<service-name>.search.windows.net"
     $env:AZURE_SEARCH_API_KEY = $(az search admin-key show -g <resource-group> --service-name <service-name> --query "primaryKey" -o tsv)
     ```

### A Python SDK használata

1. Telepítse a Pythonhoz készült Azure Cognitive Search ügyfélkönyvtárat és az Azure Identityt:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. Index létrehozásához és dokumentumok feltöltéséhez használja a következő Python-kódot:

    ```python
    import os
    from azure.identity import DefaultAzureCredential
    from azure.search.documents import SearchClient
    from azure.search.documents.indexes import SearchIndexClient
    from azure.search.documents.indexes.models import SearchIndex, SimpleField, edm

    service_endpoint = os.getenv("AZURE_SEARCH_SERVICE_ENDPOINT")
    index_name = "sample-index"

    # Keyless (recommended): uses your `az login` identity via Entra ID RBAC.
    # Requires the "Search Service Contributor" and "Search Index Data Contributor" roles.
    credential = DefaultAzureCredential()
    # Fallback (key-based auth):
    # from azure.core.credentials import AzureKeyCredential
    # credential = AzureKeyCredential(os.getenv("AZURE_SEARCH_API_KEY"))
    index_client = SearchIndexClient(service_endpoint, credential)

    fields = [
        SimpleField(name="id", type=edm.String, key=True),
        SimpleField(name="content", type=edm.String, searchable=True),
    ]

    index = SearchIndex(name=index_name, fields=fields)

    index_client.create_index(index)

    search_client = SearchClient(service_endpoint, index_name, credential)

    documents = [
        {"id": "1", "content": "Hello world"},
        {"id": "2", "content": "Azure Cognitive Search"}
    ]

    search_client.upload_documents(documents)
    ```

### .NET SDK használata

1. .NET 10 SDK-val futtassa a következő parancsot index létrehozásához és dokumentumok feltöltéséhez:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    A .NET-példa a következőt használja: `DefaultAzureCredential`, amely helyi fejlesztés során használhatja az Azure CLI-be való bejelentkezését a `az login` segítségével.

2. Lásd: [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) a rögzített csomagokkal, az index sémájával, a dokumentumok feltöltésével és a választható, kulcsalapú hitelesítéssel kapcsolatos részletekért.

Részletesebb információért tekintse meg a következő dokumentációt:

- [Foundry IQ (Azure AI Search) szolgáltatás létrehozása](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Ismerkedés a Foundry IQ-val (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Foundry IQ (Azure AI Search) ügynököknek szánt eszköz](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Összegzés

Sikeresen beállította az Azure AI Search szolgáltatást az Azure Portal használatával, és integrálta az eszközöket. Most megismerkedhet az Azure AI Search további speciális funkcióival és képességeivel, hogy továbbfejlessze keresési megoldásait.

További segítségért látogasson el a [Foundry IQ (Azure AI Search) dokumentációjához](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->