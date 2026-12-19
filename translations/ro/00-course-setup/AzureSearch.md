# Foundry IQ (Azure AI Search) Ghid de configurare

Acest ghid configurează un serviciu și un index Azure AI Search pentru exemplele de căutare directă din curs. Numele actual al produsului este **Foundry IQ (Azure AI Search)**. Conectarea unui index ca instrument gestionat pentru agenții Foundry este o integrare separată; consultați [Ghidul instrumentului Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Cerințe preliminare

Înainte de a începe, asigurați-vă că aveți următoarele:

- Un abonament Azure. Dacă nu aveți un abonament Azure, puteți crea un cont gratuit la [Cont Azure gratuit](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## Pasul 1: Crearea unui cont Azure Storage

1. Urmați această instrucțiune, [Crearea unui cont Azure Storage](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal), pentru a crea un cont Azure Storage nou.
   **NOTĂ**: Asigurați-vă că tipul contului Storage este Standard General Purpose V2.

## Pasul 2: Crearea unui serviciu Foundry IQ (Azure AI Search) Pasul 2: Crearea unui serviciu Foundry IQ (Azure AI Search)

1. Conectați-vă la [portalul Azure](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. În panoul de navigare din stânga, faceți clic pe **Creați o resursă**.
3. În caseta de căutare, tastați „Azure AI Search” și selectați **Azure AI Search** din lista de rezultate.
4. Faceți clic pe butonul **Creare** .
5. În fila **Noțiuni de bază** , furnizați următoarele informații:
   - **Abonament**: Selectați abonamentul Azure.
   - **Grup de resurse**: Creați un grup de resurse nou sau selectați unul existent.
   - **Nume resursă**: Introduceți un nume unic pentru serviciul de căutare.
   - **Regiune**: Selectați regiunea cea mai apropiată de utilizatorii dvs.
   - **Nivel de tarifare**: Alegeți un nivel de tarifare potrivit cerințelor dvs. Puteți începe cu nivelul Gratuit pentru testare.
6. Faceți clic pe **Revizuire și creare**.
7. Revizuiți setările și faceți clic pe **Creare** pentru a crea serviciul de căutare.

## Pasul 3: Începeți să utilizați Foundry IQ (Azure AI Search)

1. După finalizarea implementării, accesați serviciul de căutare în portalul Azure.
2. În panoul de prezentare generală al serviciului de căutare, copiați adresa URL. Aceasta ar trebui să arate astfel: `https://<service-name>.search.windows.net`.
3. **(Recomandat)** Activați accesul fără chei cu Microsoft Entra ID (RBAC) așa cum se arată în pasul 4 de mai jos — nu este necesară nicio cheie. Exemplele din acest ghid creează/actualizează indexuri și încarcă documente, operațiuni care necesită rolurile **Search Service Contributor** și **Search Index Data Contributor** roluri (sau, pentru autentificarea bazată pe chei, **cheia de administrator principală** — nu cheia de interogare). Numai dacă nu puteți folosi RBAC, deschideți panoul **Setări > Chei** și copiați **cheia de administrator principală**.
4. Urmați pașii din pagina [Ghid de pornire rapidă](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) pentru a crea un index, a încărca date și a efectua o căutare.

## Pasul 4: Utilizarea instrumentelor Azure AI Search

Azure AI Search se integrează cu diverse instrumente pentru a vă îmbunătăți capacitățile de căutare. Puteți folosi Azure CLI, Python SDK, .NET SDK și alte instrumente pentru configurări și operațiuni avansate.

### Utilizarea Azure CLI

1. Instalați Azure CLI urmând instrucțiunile de la [Instalarea Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. Conectați-vă la Azure CLI folosind comanda:

   ```bash
   az login
   ```
3. **(Recomandat) Activați accesul fără chei cu Microsoft Entra ID (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    Cu RBAC activat, exemplele Python și .NET de mai jos se autentifică folosind `DefaultAzureCredential`, care utilizează `az login` sesiunea dvs. în timpul dezvoltării locale — nu este necesară o cheie de administrator. Consultați [Conectarea la Azure AI Search folosind roluri](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Alternativă) Autentificare bazată pe chei** — stocați și cheia de administrator numai dacă nu puteți folosi RBAC:

#### Stocați atât punctul final, cât și cheia API pentru instanța Azure AI Search în variabile de mediu.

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

### Utilizarea Python SDK

1. Instalați biblioteca client Azure Cognitive Search și Azure Identity pentru Python:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. Folosiți următorul cod Python pentru a crea un index și a încărca documente:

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

### Utilizarea .NET SDK

1. Cu .NET 10 SDK, executați următoarea comandă pentru a crea un index și a încărca documente:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    Exemplul .NET folosește `DefaultAzureCredential`, care poate utiliza autentificarea dvs. în Azure CLI din `az login` în timpul dezvoltării locale.

2. Consultați [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) pentru pachetele cu versiuni fixate, schema indexului, încărcarea documentelor și autentificarea opțională bazată pe chei.

Pentru informații mai detaliate, consultați următoarea documentație:

- [Crearea unui serviciu Foundry IQ (Azure AI Search) serviciu](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Începeți să utilizați Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Instrument Foundry IQ (Azure AI Search) pentru agenți](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Concluzie

Ați configurat cu succes Azure AI Search folosind portalul Azure și ați integrat instrumentele. Acum puteți explora funcționalități și capacități mai avansate ale Azure AI Search pentru a vă îmbunătăți soluțiile de căutare.

Pentru asistență suplimentară, accesați [Foundry IQ (Azure AI Search) documentația](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->