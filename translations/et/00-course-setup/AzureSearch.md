# Foundry IQ (Azure AI Search) häälestusjuhend

Selles juhendis seadistatakse Azure AI Searchi teenus ja register kursuse otseotsingu näidete jaoks. Toote praegune nimi on **Foundry IQ (Azure AI Search)**. Registri ühendamine hallatava Foundry agendi tööriistana on eraldi integratsioon; vaadake [Foundry IQ tööriista juhendit](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Eeltingimused

Enne alustamist veenduge, et teil on järgmine:

- Azure’i tellimus. Kui teil pole Azure’i tellimust, saate luua tasuta konto lehel [Azure Free Account](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## 1. samm: Azure Storage Accounti loomine

1. Järgige uut Azure Storage Accounti luues juhist [Azure’i salvestuskonto loomine](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal).
   **MÄRKUS**: veenduge, et Storage Accounti tüüp oleks Standard General Purpose V2.

## 2. samm: Foundry IQ (Azure AI Search) teenuse loomine

1. Logige sisse [Azure’i portaali](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. Klõpsake vasakpoolses navigeerimispaanis valikul **Loo ressurss**.
3. Tippige otsinguväljale „Azure AI Search” ja valige tulemite loendist **Azure AI Search**.
4. Klõpsake nuppu **Loo**.
5. Sisestage vahekaardil **Põhiteave** järgmised andmed:
   - **Tellimus**: valige oma Azure’i tellimus.
   - **Ressursirühm**: looge uus ressursirühm või valige olemasolev.
   - **Ressursi nimi**: sisestage otsinguteenuse kordumatu nimi.
   - **Piirkond**: valige oma kasutajatele lähim piirkond.
   - **Hinnatase**: valige oma vajadustele vastav hinnatase. Testimiseks võite alustada tasuta tasemega.
6. Klõpsake **Vaata üle ja loo**.
7. Vaadake sätted üle ja klõpsake otsinguteenuse loomiseks nuppu **Loo**.

## 3. samm: Foundry IQ (Azure AI Search) kasutamise alustamine

1. Kui juurutamine on lõpule jõudnud, avage Azure’i portaalis oma otsinguteenus.
2. Kopeerige otsinguteenuse ülevaatepaanilt URL. See peaks välja nägema nii: `https://<service-name>.search.windows.net`.
3. **(Soovitatav)** Lubage võtmeta juurdepääs Microsoft Entra ID (RBAC) abil, nagu näidatud allpool 4. sammus — võtit pole vaja. Selle juhendi näidised loovad ja värskendavad registreid ning laadivad üles dokumente, milleks on vaja rolle **Search Service Contributor** ja **Search Index Data Contributor** (võtmel põhineva autentimise korral aga **primary admin key** — mitte päringuvõtit). Avage paan **Sätted > Võtmed** ja kopeerige **primary admin key** ainult siis, kui te ei saa RBAC-i kasutada.
4. Järgige lehel [Kiirjuhend](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) olevaid juhiseid registri loomiseks, andmete üleslaadimiseks ja otsingu tegemiseks.

## 4. samm: Azure AI Searchi tööriistade kasutamine

Azure AI Search integreerub mitmesuguste tööriistadega, et täiustada otsinguvõimalusi. Täpsemate konfiguratsioonide ja toimingute jaoks saate kasutada Azure CLI-d, Python SDK-d, .NET SDK-d ja muid tööriistu.

### Azure CLI kasutamine

1. Installige Azure CLI, järgides juhiseid lehel [Azure CLI installimine](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. Logige Azure CLI-sse sisse käsuga:

   ```bash
   az login
   ```
3. **(Soovitatav) Lubage võtmeta juurdepääs Microsoft Entra ID (RBAC) abil:**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    Kui RBAC on lubatud, kasutavad allolevad Python ja .NET SDK näidised autentimiseks `DefaultAzureCredential`, mis kasutab kohaliku arenduse ajal teie `az login` seanssi — administraatorivõtit pole vaja. Vt [Azure AI Searchiga ühenduse loomine rollide abil](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Varuvariant) Võtmel põhinev autentimine** — salvestage administraatorivõti samuti ainult siis, kui te ei saa RBAC-i kasutada:

#### Azure AI Searchi eksemplari lõpp-punkti ja API-võtme salvestamine keskkonnamuutujatesse.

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

1. Installige Azure Cognitive Searchi klienditeek ja Azure Identity for Python:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. Kasutage registri loomiseks ja dokumentide üleslaadimiseks järgmist Pythoni koodi:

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

1. Registri loomiseks ja dokumentide üleslaadimiseks käivitage .NET 10 SDK-ga järgmine käsk:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    .NET-i näidis kasutab `DefaultAzureCredential`, mis saab kohaliku arenduse ajal kasutada teie Azure CLI sisselogimist allikast `az login`.

2. Kinnitatud pakettide, registri skeemi, dokumentide üleslaadimise ja valikulise võtmel põhineva autentimise kohta leiate teavet failist [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs).

Üksikasjalikumat teavet leiate järgmisest dokumentatsioonist:

- [Foundry IQ (Azure AI Search) teenuse loomine](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Foundry IQ (Azure AI Search) kasutamise alustamine](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Foundry IQ (Azure AI Search) tööriist agentide jaoks](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Kokkuvõte

Olete Azure’i portaali ja integreeritud tööriistade abil Azure AI Searchi edukalt häälestanud. Nüüd saate uurida Azure AI Searchi täpsemaid funktsioone ja võimalusi, et täiustada oma otsingulahendusi.

Lisateabe saamiseks külastage [Foundry IQ (Azure AI Search) dokumentatsiooni](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->