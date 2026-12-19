# Foundry IQ (Azure AI Search) häälestusjuhend

Selles juhendis seadistatakse Azure AI Searchi teenus ja indeks kursuse otseotsingu näidete jaoks. Praegune tootenimi on **Foundry IQ (Azure AI Search)**. Indeksi ühendamine hallatud Foundry agendi tööriistana on eraldi integratsioon; vaadake [Foundry IQ tööriista juhendit](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Eeltingimused

Enne alustamist veenduge, et teil oleksid järgmised asjad:

- Azure'i tellimus. Kui teil pole Azure'i tellimust, saate luua tasuta konto siin: [Azure'i tasuta konto](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## 1. samm: Azure Storage'i konto loomine

1. Järgige seda juhist: [Azure'i salvestusruumi konto loomine](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal), et luua uus Azure Storage'i konto.
   **MÄRKUS**: Veenduge, et salvestusruumi konto tüüp oleks Standard General Purpose V2.

## 2. samm: Foundry IQ (Azure AI Searchi) teenuse loomine

1. Logige sisse [Azure'i portaali](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. Klõpsake vasakpoolses navigeerimispaanis valikut **Loo ressurss**.
3. Sisestage otsinguväljale „Azure AI Search” ja valige **Azure AI Search** tulemuste loendist.
4. Klõpsake nuppu **Loo** .
5. Vahekaardil **Põhiteave** sisestage järgmised andmed:
   - **Tellimus**: Valige oma Azure'i tellimus.
   - **Ressursirühm**: Looge uus ressursirühm või valige olemasolev.
   - **Ressursi nimi**: Sisestage otsinguteenusele kordumatu nimi.
   - **Piirkond**: Valige kasutajatele lähim piirkond.
   - **Hinnastamisaste**: Valige oma vajadustele vastav hinnastamisaste. Testimiseks võite alustada tasuta astmega.
6. Klõpsake nuppu **Vaata üle ja loo**.
7. Vaadake sätted üle ja klõpsake nuppu **Loo** otsinguteenuse loomiseks.

## 3. samm: alustamine Foundry IQ-ga (Azure AI Search)

1. Kui juurutamine on lõpule jõudnud, avage Azure'i portaalis oma otsinguteenus.
2. Kopeerige otsinguteenuse ülevaatepaanilt URL. See peaks välja nägema umbes nii: `https://<service-name>.search.windows.net`.
3. **(Soovitatav)** Lubage Microsoft Entra ID abil võtmeta juurdepääs (RBAC-iga) nagu on näidatud allpool 4. juhises — võtit pole vaja. Selle juhendi näited loovad/uuendavad indekseid ja laadivad üles dokumente, milleks on vaja rolle **Search Service Contributor** ja **Search Index Data Contributor** või võtmetega autentimise korral (rollide asemel **peamist administraatorivõtit** — mitte päringuvõtit). Kui te ei saa RBAC-i kasutada, avage ainult sel juhul paan **Sätted > Võtmed** ja kopeerige **peamine administraatorivõti**.
4. Järgige juhiseid lehel [Kiirjuhend](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) indeksi loomiseks, andmete üleslaadimiseks ja otsingu tegemiseks.

## 4. samm: Azure AI Searchi tööriistade kasutamine

Azure AI Searchi saab integreerida mitmesuguste tööriistadega, et täiustada otsinguvõimalusi. Täpsemate seadistuste ja toimingute jaoks saate kasutada Azure CLI-d, Python SDK-d, .NET SDK-d ja muid tööriistu.

### Azure CLI kasutamine

1. Installige Azure CLI, järgides juhiseid lehel [Azure CLI installimine](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. Logige Azure CLI-sse sisse järgmise käsuga:

   ```bash
   az login
   ```
3. **(Soovitatav) Lubage Microsoft Entra ID abil võtmeta juurdepääs (RBAC-iga):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    Kui RBAC on lubatud, autentitakse allpool toodud Pythoni ja .NET-i SDK näidetes kasutajaga `DefaultAzureCredential`, mis kasutab teie `az login` kohalikus arenduskeskkonnas — administraatorivõtit pole vaja. Vaadake [Azure AI Searchiga rollide abil ühenduse loomine](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Varuvariant) Võtmepõhine autentimine** — salvestage administraatorivõti samuti ainult juhul, kui te ei saa RBAC-i kasutada:

#### Salvestage Azure AI Searchi eksemplari lõpp-punkt ja API-võti keskkonnamuutujatesse.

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

### Python SDK kasutamine

1. Installige Pythoni jaoks Azure Cognitive Searchi klienditeek ja Azure Identity:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. Kasutage indeksi loomiseks ja dokumentide üleslaadimiseks järgmist Pythoni koodi:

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

### .NET SDK kasutamine

1. Kasutage .NET 10 SDK-d indeksi loomiseks ja dokumentide üleslaadimiseks järgmise käsuga:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    .NET-i näide kasutab `DefaultAzureCredential`, mis saab kasutada teie Azure CLI sisselogimist `az login` kohaliku arenduse ajal.

2. Vaadake [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) kinnitatud pakettide, indeksi skeemi, dokumentide üleslaadimise ja valikulise võtme-põhise autentimise kohta.

Üksikasjalikumat teavet leiate järgmisest dokumentatsioonist:

- [Foundry IQ (Azure AI Searchi) teenuse loomine](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Alustamine Foundry IQ-ga (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Foundry IQ (Azure AI Searchi) tööriist agentidele](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Kokkuvõte

Olete Azure'i portaali abil Azure AI Searchi edukalt seadistanud ja tööriistad integreerinud. Nüüd saate tutvuda Azure AI Searchi täiustatud funktsioonide ja võimalustega, et oma otsingulahendusi täiustada.

Lisateabe saamiseks külastage [Foundry IQ (Azure AI Searchi) dokumentatsiooni](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->