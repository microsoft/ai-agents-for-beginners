# Mwongozo wa Usanidi wa Foundry IQ (Azure AI Search)

Mwongozo huu husanidi huduma na faharasa ya Azure AI Search kwa mifano ya utafutaji wa moja kwa moja ya kozi. Jina la sasa la bidhaa ni **Foundry IQ (Azure AI Search)**. Kuunganisha faharasa kama zana inayosimamiwa ya wakala wa Foundry ni muunganisho tofauti; tazama [mwongozo wa zana ya Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Mahitaji ya awali

Kabla ya kuanza, hakikisha una yafuatayo:

- Usajili wa Azure. Ikiwa huna usajili wa Azure, unaweza kufungua akaunti ya bila malipo kwenye [Akaunti Bila Malipo ya Azure](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## Hatua ya 1: Unda Akaunti ya Hifadhi ya Azure

1. Fuata maagizo haya, [Unda akaunti ya hifadhi ya Azure](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal), ili kuunda Akaunti mpya ya Hifadhi ya Azure.
   **KUMBUKA**: Hakikisha aina ya Akaunti ya Hifadhi ni Standard General Purpose V2.

## Hatua ya 2: Unda huduma ya Foundry IQ (Azure AI Search)

1. Ingia kwenye [tovuti ya Azure](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. Kwenye kidirisha cha urambazaji cha upande wa kushoto, bofya **Unda rasilimali**.
3. Kwenye kisanduku cha utafutaji, andika "Azure AI Search" na uchague **Azure AI Search** kutoka kwenye orodha ya matokeo.
4. Bofya kitufe cha **Unda**.
5. Kwenye kichupo cha **Misingi**, toa maelezo yafuatayo:
   - **Usajili**: Chagua usajili wako wa Azure.
   - **Kikundi cha rasilimali**: Unda kikundi kipya cha rasilimali au chagua kilichopo.
   - **Jina la rasilimali**: Weka jina la kipekee la huduma yako ya utafutaji.
   - **Eneo**: Chagua eneo lililo karibu zaidi na watumiaji wako.
   - **Kiwango cha bei**: Chagua kiwango cha bei kinachokidhi mahitaji yako. Unaweza kuanza na kiwango cha Bila Malipo kwa majaribio.
6. Bofya **Kagua + unda**.
7. Kagua mipangilio na ubofye **Unda** ili kuunda huduma ya utafutaji.

## Hatua ya 3: Anza kutumia Foundry IQ (Azure AI Search)

1. Usambazaji utakapokamilika, nenda kwenye huduma yako ya utafutaji katika tovuti ya Azure.
2. Kwenye kidirisha cha muhtasari wa huduma ya utafutaji, nakili URL. Inapaswa kuonekana kama `https://<service-name>.search.windows.net`.
3. **(Inapendekezwa)** Washa ufikiaji bila ufunguo kwa kutumia Microsoft Entra ID (RBAC) kama inavyoonyeshwa katika Hatua ya 4 hapa chini — hakuna ufunguo unaohitajika. Sampuli katika mwongozo huu huunda/huarifu faharasa na kupakia hati, ambayo huhitaji majukumu ya **Search Service Contributor** na **Search Index Data Contributor** (au, kwa uthibitishaji unaotumia ufunguo, **primary admin key** — si ufunguo wa hoja). Ni ikiwa tu huwezi kutumia RBAC, fungua kidirisha cha **Mipangilio > Funguo** na unakili **primary admin key**.
4. Fuata hatua zilizo kwenye ukurasa wa [Mwongozo wa Kuanza Haraka](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) ili kuunda faharasa, kupakia data na kufanya utafutaji.

## Hatua ya 4: Tumia Zana za Azure AI Search

Azure AI Search huunganishwa na zana mbalimbali ili kuboresha uwezo wako wa utafutaji. Unaweza kutumia Azure CLI, Python SDK, .NET SDK na zana nyingine kwa usanidi na utendakazi wa kina.

### Kutumia Azure CLI

1. Sakinisha Azure CLI kwa kufuata maagizo kwenye [Sakinisha Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. Ingia kwenye Azure CLI kwa kutumia amri:

   ```bash
   az login
   ```
3. **(Inapendekezwa) Washa ufikiaji bila ufunguo kwa kutumia Microsoft Entra ID (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    RBAC ikiwa imewashwa, sampuli za Python na .NET zilizo hapa chini huthibitisha utambulisho kwa `DefaultAzureCredential`, ambayo hutumia kipindi chako cha `az login` wakati wa usanidi wa ndani — hakuna ufunguo wa msimamizi unaohitajika. Tazama [Unganisha kwenye Azure AI Search kwa kutumia majukumu](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Chaguo la akiba) Uthibitishaji unaotumia ufunguo** — ikiwa tu huwezi kutumia RBAC, hifadhi pia ufunguo wa msimamizi:

#### Hifadhi endpoint na API key za mfano wa Azure AI Search kwenye vigeu vya mazingira.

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

1. Sakinisha maktaba ya mteja ya Azure Cognitive Search na Azure Identity kwa Python:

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

1. Ukiwa na .NET 10 SDK, tekeleza amri ifuatayo ili kuunda faharasa na kupakia hati:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    Sampuli ya .NET hutumia `DefaultAzureCredential`, ambayo inaweza kutumia kuingia kwako kwenye Azure CLI kupitia `az login` wakati wa usanidi wa ndani.

2. Tazama [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) kwa vifurushi vilivyobainishwa, muundo wa faharasa, upakiaji wa hati na uthibitishaji wa hiari unaotumia ufunguo.

Kwa maelezo zaidi, rejelea nyaraka zifuatazo:

- [Unda huduma ya Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Anza kutumia Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Zana ya Foundry IQ (Azure AI Search) kwa mawakala](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Hitimisho

Umefanikiwa kusanidi Azure AI Search kwa kutumia tovuti ya Azure na zana zilizounganishwa. Sasa unaweza kuchunguza vipengele na uwezo wa kina zaidi wa Azure AI Search ili kuboresha suluhisho zako za utafutaji.

Kwa usaidizi zaidi, tembelea [nyaraka za Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->