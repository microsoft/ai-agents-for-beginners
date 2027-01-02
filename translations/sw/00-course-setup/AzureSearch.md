# Foundry IQ (Azure AI Search) Mwongozo wa Usanidi

Mwongozo huu husanidi huduma na faharasa ya Azure AI Search kwa mifano ya utafutaji wa moja kwa moja ya kozi. Jina la sasa la bidhaa ni **Foundry IQ (Azure AI Search)**. Kuunganisha faharasa kama zana inayodhibitiwa ya wakala wa Foundry ni muunganisho tofauti; tazama [mwongozo wa zana za Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Mahitaji ya Awali

Kabla ya kuanza, hakikisha una yafuatayo:

- Usajili wa Azure. Ikiwa huna usajili wa Azure, unaweza kufungua akaunti ya bila malipo kupitia [Akaunti ya Azure Isiyolipishwa](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## Hatua ya 1: Kuunda Akaunti ya Hifadhi ya Azure

1. Fuata maagizo haya, [Kuunda akaunti ya hifadhi ya Azure](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal), ili kuunda Akaunti mpya ya Hifadhi ya Azure.
   **KUMBUKA**: Hakikisha aina ya Akaunti ya Hifadhi ni Standard General Purpose V2.

## Hatua ya 2: Kuunda Foundry IQ (Azure AI Search) huduma

1. Ingia kwenye [Azure portal](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. Katika kidirisha cha kusogeza kilicho upande wa kushoto, bofya **Unda rasilimali**.
3. Katika kisanduku cha kutafutia, andika "Azure AI Search" kisha uchague **Azure AI Search** kutoka kwenye orodha ya matokeo.
4. Bofya kitufe cha **Unda** .
5. Katika kichupo cha **Misingi** , toa maelezo yafuatayo:
   - **Usajili**: Chagua usajili wako wa Azure.
   - **Kikundi cha rasilimali**: Unda kikundi kipya cha rasilimali au uchague kilichopo.
   - **Jina la rasilimali**: Weka jina la kipekee la huduma yako ya utafutaji.
   - **Eneo**: Chagua eneo lililo karibu zaidi na watumiaji wako.
   - **Kiwango cha bei**: Chagua kiwango cha bei kinachokidhi mahitaji yako. Unaweza kuanza na kiwango cha Bila Malipo kwa ajili ya majaribio.
6. Bofya **Kagua + unda**.
7. Kagua mipangilio kisha ubofye **Unda** ili kuunda huduma ya utafutaji.

## Hatua ya 3: Kuanza kutumia Foundry IQ (Azure AI Search)

1. Baada ya upelekaji kukamilika, nenda kwenye huduma yako ya utafutaji katika Azure portal.
2. Katika kidirisha cha muhtasari wa huduma ya utafutaji, nakili URL. Inapaswa kufanana na `https://<service-name>.search.windows.net`.
3. **(Inapendekezwa)** Washa ufikiaji usiotumia ufunguo kwa kutumia Microsoft Entra ID (RBAC) kama ilivyoonyeshwa katika Hatua ya 4 hapa chini — hakuna ufunguo unaohitajika. Mifano katika mwongozo huu huunda/husasisha faharasa na kupakia hati, hatua zinazohitaji **Search Service Contributor** na **Search Index Data Contributor** majukumu (au, kwa uthibitishaji unaotumia ufunguo, **ufunguo msingi wa msimamizi** — si ufunguo wa kuulizia). Ikiwa tu huwezi kutumia RBAC, fungua kidirisha cha **Mipangilio > Funguo** na unakili **ufunguo msingi wa msimamizi**.
4. Fuata hatua zilizo katika ukurasa wa [Mwongozo wa Kuanza Haraka](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) ili kuunda faharasa, kupakia data na kufanya utafutaji.

## Hatua ya 4: Kutumia Zana za Azure AI Search

Azure AI Search huunganishwa na zana mbalimbali ili kuboresha uwezo wako wa kutafuta. Unaweza kutumia Azure CLI, Python SDK, .NET SDK na zana nyingine kwa usanidi na shughuli za kina.

### Kutumia Azure CLI

1. Sakinisha Azure CLI kwa kufuata maagizo kwenye [Sakinisha Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. Ingia kwenye Azure CLI ukitumia amri:

   ```bash
   az login
   ```
3. **(Inapendekezwa) Washa ufikiaji usiotumia ufunguo kwa kutumia Microsoft Entra ID (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    RBAC ikiwa imewashwa, mifano ya Python na .NET SDK hapa chini hujithibitisha kwa kutumia `DefaultAzureCredential`, ambayo hutumia `az login` kipindi chako wakati wa uundaji wa ndani — hakuna ufunguo wa msimamizi unaohitajika. Tazama [Kuunganisha kwenye Azure AI Search kwa kutumia majukumu](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Chaguo mbadala) Uthibitishaji unaotumia ufunguo** — ikiwa tu huwezi kutumia RBAC, hifadhi pia ufunguo wa msimamizi:

#### Hifadhi sehemu ya mwisho na ufunguo wa API wa mfano wa Azure AI Search kwenye vigezo vya mazingira.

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

### Kutumia Python SDK

1. Sakinisha maktaba ya mteja ya Azure Cognitive Search na Azure Identity ya Python:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. Tumia msimbo ufuatao wa Python kuunda faharasa na kupakia hati:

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

### Kutumia .NET SDK

1. Ukitumia .NET 10 SDK, endesha amri ifuatayo ili kuunda faharasa na kupakia hati:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    Mfano wa .NET hutumia `DefaultAzureCredential`, ambayo inaweza kutumia kuingia kwako kwa Azure CLI kutoka `az login` wakati wa uundaji wa ndani.

2. Tazama [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) kwa vifurushi vilivyobainishwa, muundo wa faharasa, upakiaji wa hati na uthibitishaji wa hiari unaotumia ufunguo.

Kwa maelezo zaidi, rejelea nyaraka zifuatazo:

- [Unda huduma ya (Azure AI Search) ya Foundry IQ](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Anza kutumia Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Zana ya (Azure AI Search) ya mawakala](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Hitimisho

Umefanikiwa kusanidi Azure AI Search ukitumia Azure portal na kuunganisha zana. Sasa unaweza kuchunguza vipengele na uwezo wa kina zaidi wa Azure AI Search ili kuboresha suluhu zako za utafutaji.

Kwa usaidizi zaidi, tembelea [nyaraka za (Azure AI Search) Foundry IQ](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->