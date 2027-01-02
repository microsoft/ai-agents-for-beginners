# Foundry IQ (Azure AI Search) Gabay sa Pag-setup

Inilalarawan ng gabay na ito kung paano i-configure ang isang serbisyo at index ng Azure AI Search para sa mga halimbawa ng direktang paghahanap sa kurso. Ang kasalukuyang pangalan ng produkto ay **Foundry IQ (Azure AI Search)**. Hiwalay na integrasyon ang pagkonekta ng index bilang pinamamahalaang tool ng ahente ng Foundry; tingnan ang [gabay sa tool ng Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Mga Kinakailangan

Bago magsimula, tiyaking mayroon ka ng mga sumusunod:

- Isang subscription sa Azure. Kung wala kang subscription sa Azure, maaari kang gumawa ng libreng account sa [Libreng Account sa Azure](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## Hakbang 1: Gumawa ng Storage Account sa Azure

1. Sundin ang tagubiling ito, [Gumawa ng storage account sa Azure](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal), para gumawa ng bagong Storage Account sa Azure.
   **TANDAAN**: Tiyaking Standard General Purpose V2 ang uri ng Storage Account.

## Hakbang 2: Gumawa ng Foundry IQ (Azure AI Search) na serbisyo

1. Mag-sign in sa [Azure portal](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. Sa pane ng nabigasyon sa kaliwa, i-click ang **Gumawa ng resource**.
3. Sa box para sa paghahanap, i-type ang "Azure AI Search" at piliin ang **Azure AI Search** mula sa listahan ng mga resulta.
4. I-click ang button na **Gumawa** .
5. Sa tab na **Mga Pangunahing Kaalaman** , ibigay ang sumusunod na impormasyon:
   - **Subscription**: Piliin ang iyong subscription sa Azure.
   - **Resource group**: Gumawa ng bagong resource group o pumili ng dati nang grupo.
   - **Pangalan ng resource**: Maglagay ng natatanging pangalan para sa iyong serbisyo sa paghahanap.
   - **Rehiyon**: Piliin ang rehiyong pinakamalapit sa iyong mga user.
   - **Antas ng pagpepresyo**: Pumili ng antas ng pagpepresyo na angkop sa iyong mga pangangailangan. Maaari kang magsimula sa Free tier para sa pagsubok.
6. I-click ang **Suriin + gumawa**.
7. Suriin ang mga setting at i-click ang **Gumawa** para gawin ang serbisyo sa paghahanap.

## Hakbang 3: Magsimula sa Foundry IQ (Azure AI Search)

1. Kapag kumpleto na ang deployment, pumunta sa iyong serbisyo sa paghahanap sa Azure portal.
2. Sa pane ng pangkalahatang-ideya ng serbisyo sa paghahanap, kopyahin ang URL. Dapat ganito ang hitsura nito: `https://<service-name>.search.windows.net`.
3. **(Inirerekomenda)** Paganahin ang access na walang key gamit ang Microsoft Entra ID (RBAC) gaya ng ipinapakita sa Hakbang 4 sa ibaba — hindi kailangan ng key. Gumagawa ang mga sample sa gabay na ito ng/mga index, nag-a-update ng mga ito at nag-a-upload ng mga dokumento, na nangangailangan ng mga role na **Search Service Contributor** at **Search Index Data Contributor** na role (o, kung key-based na pagpapatotoo ang gagamitin, ang **pangunahing admin key** — hindi ang query key). Kung hindi mo lang magagamit ang RBAC, buksan ang pane na **Mga Setting > Mga Key** at kopyahin ang **pangunahing admin key**.
4. Sundin ang mga hakbang sa pahina ng [Gabay sa mabilisang pagsisimula](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) para gumawa ng index, mag-upload ng data, at magsagawa ng paghahanap.

## Hakbang 4: Gamitin ang mga Tool ng Azure AI Search

Nakikipag-integrate ang Azure AI Search sa iba't ibang tool upang mapahusay ang mga kakayahan mo sa paghahanap. Maaari kang gumamit ng Azure CLI, Python SDK, .NET SDK at iba pang tool para sa mga advanced na configuration at operasyon.

### Paggamit ng Azure CLI

1. I-install ang Azure CLI sa pamamagitan ng pagsunod sa mga tagubilin sa [I-install ang Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. Mag-sign in sa Azure CLI gamit ang command na:

   ```bash
   az login
   ```
3. **(Inirerekomenda) Paganahin ang access na walang key gamit ang Microsoft Entra ID (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    Kapag pinagana ang RBAC, nagpapatotoo ang mga sample ng Python at .NET SDK sa pamamagitan ng `DefaultAzureCredential`, na gumagamit ng iyong `az login` session habang lokal na nagde-develop — hindi kailangan ng admin key. Tingnan ang [Kumonekta sa Azure AI Search gamit ang mga role](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Pamamaraan bilang fallback) Pagpapatotoo gamit ang key** — kung hindi mo lang magagamit ang RBAC, itabi rin ang admin key:

#### Itabi ang endpoint at API key ng instance ng Azure AI Search sa mga environment variable.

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

### Paggamit ng Python SDK

1. I-install ang client library ng Azure Cognitive Search at ang Azure Identity para sa Python:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. Gamitin ang sumusunod na Python code para gumawa ng index at mag-upload ng mga dokumento:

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

### Paggamit ng .NET SDK

1. Gamit ang .NET 10 SDK, patakbuhin ang sumusunod na command para gumawa ng index at mag-upload ng mga dokumento:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    Gumagamit ang .NET sample ng `DefaultAzureCredential`, na maaaring gumamit ng iyong pag-sign in sa Azure CLI mula sa `az login` habang lokal na nagde-develop.

2. Tingnan ang [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) para sa mga naka-pin na package, schema ng index, pag-upload ng dokumento, at opsyonal na pagpapatotoo gamit ang key.

Para sa mas detalyadong impormasyon, sumangguni sa sumusunod na dokumentasyon:

- [Gumawa ng Foundry IQ (Azure AI Search) na serbisyo](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Magsimula sa Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Foundry IQ (Azure AI Search) na tool para sa mga ahente](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Konklusyon

Matagumpay mong na-set up ang Azure AI Search gamit ang Azure portal at mga integrated na tool. Maaari mo na ngayong tuklasin ang mas advanced na mga feature at kakayahan ng Azure AI Search upang mapahusay ang iyong mga solusyon sa paghahanap.

Para sa karagdagang tulong, bisitahin ang [Foundry IQ (Azure AI Search) dokumentasyon](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->