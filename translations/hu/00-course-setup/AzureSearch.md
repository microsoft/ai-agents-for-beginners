# Foundry IQ (Azure AI Search) beállítási útmutató

Ez az útmutató egy Azure AI Search-szolgáltatást és -indexet konfigurál a tananyag közvetlen keresési példáihoz. A termék jelenlegi neve **Foundry IQ (Azure AI Search)**. Az index felügyelt Foundry-ügynök eszközeként való csatlakoztatása külön integráció; lásd a [Foundry IQ-eszköz útmutatóját](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Előfeltételek

Mielőtt elkezdené, győződjön meg arról, hogy rendelkezik a következőkkel:

- Egy Azure-előfizetés. Ha nincs Azure-előfizetése, létrehozhat egy ingyenes fiókot az [Azure ingyenes fiók](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691) oldalon.

## 1. lépés: Azure Storage-fiók létrehozása

1. Új Azure Storage-fiók létrehozásához kövesse ezt az útmutatót: [Azure Storage-fiók létrehozása](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal).
   **MEGJEGYZÉS**: Győződjön meg róla, hogy a Storage-fiók típusa Standard General Purpose V2.

## 2. lépés: Foundry IQ (Azure AI Search)-szolgáltatás létrehozása

1. Jelentkezzen be az [Azure Portalra](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. A bal oldali navigációs panelen kattintson az **Erőforrás létrehozása** elemre.
3. A keresőmezőbe írja be, hogy „Azure AI Search”, majd válassza ki az **Azure AI Search** elemet az eredménylistából.
4. Kattintson a **Létrehozás** gombra.
5. Az **Alapok** lapon adja meg a következő adatokat:
   - **Előfizetés**: Válassza ki az Azure-előfizetését.
   - **Erőforráscsoport**: Hozzon létre egy új erőforráscsoportot, vagy válasszon ki egy meglévőt.
   - **Erőforrás neve**: Adjon meg egy egyedi nevet a keresési szolgáltatásnak.
   - **Régió**: Válassza ki a felhasználóihoz legközelebbi régiót.
   - **Díjszabási szint**: Válassza ki az igényeinek megfelelő díjszabási szintet. Teszteléshez kezdheti az ingyenes szinttel.
6. Kattintson az **Ellenőrzés + létrehozás** elemre.
7. Ellenőrizze a beállításokat, majd kattintson a **Létrehozás** gombra a keresési szolgáltatás létrehozásához.

## 3. lépés: Ismerkedés a Foundry IQ (Azure AI Search) szolgáltatással

1. Az üzembe helyezés befejeződése után lépjen a keresési szolgáltatáshoz az Azure Portalon.
2. A keresési szolgáltatás áttekintő paneljén másolja ki az URL-címet. Ennek ilyen formájúnak kell lennie: `https://<service-name>.search.windows.net`.
3. **(Ajánlott)** Engedélyezze a kulcs nélküli hozzáférést Microsoft Entra ID-val (RBAC) az alábbi 4. lépésben leírtak szerint — nincs szükség kulcsra. Az útmutató mintái indexeket hoznak létre/frissítenek, és dokumentumokat töltenek fel, amihez a **Search Service Contributor** és a **Search Index Data Contributor** szerepkör szükséges (kulcsalapú hitelesítés esetén pedig a **primary admin key** — nem a lekérdezési kulcs). Csak akkor, ha nem tud RBAC-t használni, nyissa meg a **Beállítások > Kulcsok** panelt, és másolja ki a **primary admin key** értékét.
4. Index létrehozásához, adatok feltöltéséhez és keresés végrehajtásához kövesse a [Rövid útmutató](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) oldalon található lépéseket.

## 4. lépés: Azure AI Search-eszközök használata

Az Azure AI Search számos eszközzel integrálható a keresési képességek bővítése érdekében. Speciális konfigurációkhoz és műveletekhez használhatja az Azure CLI-t, a Python SDK-t, a .NET SDK-t és más eszközöket.

### Az Azure CLI használata

1. Telepítse az Azure CLI-t az [Azure CLI telepítése](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691) oldalon található utasításokat követve.
2. Jelentkezzen be az Azure CLI-be a következő paranccsal:

   ```bash
   az login
   ```
3. **(Ajánlott) Kulcs nélküli hozzáférés engedélyezése Microsoft Entra ID-val (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    Ha az RBAC engedélyezve van, az alábbi Python- és .NET SDK-minták a `DefaultAzureCredential` használatával hitelesítenek, amely a helyi fejlesztés során az Ön `az login` munkamenetét használja — nincs szükség rendszergazdai kulcsra. Lásd: [Csatlakozás az Azure AI Searchhöz szerepkörökkel](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Tartalék megoldás) Kulcsalapú hitelesítés** — csak akkor, ha nem tud RBAC-t használni, tárolja a rendszergazdai kulcsot is:

#### Az Azure AI Search-példány végpontját és API-kulcsát is tárolja környezeti változókban.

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

### A .NET SDK használata

1. A .NET 10 SDK-val futtassa a következő parancsot index létrehozásához és dokumentumok feltöltéséhez:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    A .NET-minta a `DefaultAzureCredential` megoldást használja, amely a helyi fejlesztés során a `az login`-ból származó Azure CLI-bejelentkezést használhatja.

2. A rögzített csomagokkal, az index sémájával, a dokumentumok feltöltésével és az opcionális kulcsalapú hitelesítéssel kapcsolatban lásd az [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) fájlt.

Részletesebb információkért tekintse meg a következő dokumentációt:

- [Foundry IQ (Azure AI Search)-szolgáltatás létrehozása](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Ismerkedés a Foundry IQ (Azure AI Search) szolgáltatással](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Foundry IQ (Azure AI Search)-eszköz ügynökök számára](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Összegzés

Sikeresen beállította az Azure AI Searchöt az Azure Portal és integrált eszközök használatával. Most felfedezheti az Azure AI Search fejlettebb funkcióit és képességeit, és továbbfejlesztheti keresési megoldásait.

További segítségért látogasson el a [Foundry IQ (Azure AI Search) dokumentációjához](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->