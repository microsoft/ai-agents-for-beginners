# Foundry IQ (Azure AI Search) Guida alla configurazione

Questa guida configura un servizio e un indice di Azure AI Search per gli esempi di ricerca diretta del corso. Il nome attuale del prodotto è **Foundry IQ (Azure AI Search)**. La connessione di un indice come strumento gestito di un agente Foundry è un'integrazione separata; consulta la [guida agli strumenti di Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Prerequisiti

Prima di iniziare, assicurati di disporre di quanto segue:

- Una sottoscrizione di Azure. Se non hai una sottoscrizione di Azure, puoi creare un account gratuito qui: [Account gratuito Azure](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## Passaggio 1: creare un account di archiviazione di Azure

1. Segui queste istruzioni, [Creare un account di archiviazione di Azure](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal), per creare un nuovo account di archiviazione di Azure.
   **NOTA**: Assicurati che il tipo di account di archiviazione sia Standard General Purpose V2.

## Passaggio 2: creare un servizio (Azure AI Search) Foundry IQ

1. Accedi al [portale di Azure](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. Nel riquadro di spostamento a sinistra, fai clic su **Crea una risorsa**.
3. Nella casella di ricerca, digita "Azure AI Search" e seleziona **Azure AI Search** nell'elenco dei risultati.
4. Fai clic sul pulsante **Crea** .
5. Nella scheda **Informazioni di base** , specifica le seguenti informazioni:
   - **Sottoscrizione**: Seleziona la tua sottoscrizione di Azure.
   - **Gruppo di risorse**: Crea un nuovo gruppo di risorse o selezionane uno esistente.
   - **Nome risorsa**: Inserisci un nome univoco per il servizio di ricerca.
   - **Area**: Seleziona l'area più vicina ai tuoi utenti.
   - **Piano tariffario**: Scegli un piano tariffario adatto alle tue esigenze. Puoi iniziare con il piano gratuito per i test.
6. Fai clic su **Rivedi e crea**.
7. Esamina le impostazioni e fai clic su **Crea** per creare il servizio di ricerca.

## Passaggio 3: iniziare a usare Foundry IQ (Azure AI Search)

1. Al termine della distribuzione, vai al servizio di ricerca nel portale di Azure.
2. Nel riquadro di panoramica del servizio di ricerca, copia l'URL. Dovrebbe essere simile a `https://<service-name>.search.windows.net`.
3. **(Consigliato)** Abilita l'accesso senza chiave con Microsoft Entra ID (RBAC) come illustrato nel Passaggio 4 qui sotto: non è necessaria alcuna chiave. Gli esempi di questa guida creano/indici di aggiornamento e caricano documenti, operazioni che richiedono i ruoli **Search Service Contributor** e **Search Index Data Contributor** oppure, per l'autenticazione basata su chiave, il ruolo (o, per l'autenticazione basata su chiave, la **chiave amministratore primaria** — non la chiave di query). Solo se non puoi usare RBAC, apri il riquadro **Impostazioni > Chiavi** e copia la **chiave amministratore primaria**.
4. Segui i passaggi della [guida di avvio rapido](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) per creare un indice, caricare dati ed eseguire una ricerca.

## Passaggio 4: usare gli strumenti di Azure AI Search

Azure AI Search si integra con vari strumenti per migliorare le funzionalità di ricerca. Puoi usare Azure CLI, Python SDK, .NET SDK e altri strumenti per configurazioni e operazioni avanzate.

### Uso di Azure CLI

1. Installa Azure CLI seguendo le istruzioni disponibili in [Installare Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. Accedi ad Azure CLI con il comando:

   ```bash
   az login
   ```
3. **(Consigliato) Abilita l'accesso senza chiave con Microsoft Entra ID (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    Con RBAC abilitato, gli esempi di Python e .NET SDK qui sotto eseguono l'autenticazione con `DefaultAzureCredential`, che usa la tua `az login` sessione durante lo sviluppo locale: non è necessaria alcuna chiave amministratore. Vedi [Connettersi ad Azure AI Search usando i ruoli](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Alternativa) Autenticazione basata su chiave** — solo se non puoi usare RBAC, archivia anche la chiave amministratore:

#### Archivia sia l'endpoint sia la chiave API del servizio Azure AI Search nelle variabili di ambiente.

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

### Uso di Python SDK

1. Installa la libreria client di Azure Cognitive Search e Azure Identity per Python:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. Usa il seguente codice Python per creare un indice e caricare documenti:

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

### Uso di .NET SDK

1. Con .NET 10 SDK, esegui il seguente comando per creare un indice e caricare documenti:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    L'esempio .NET usa `DefaultAzureCredential`, che può usare l'accesso effettuato tramite Azure CLI da `az login` durante lo sviluppo locale.

2. Vedi [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) per i pacchetti bloccati a versioni specifiche, lo schema dell'indice, il caricamento dei documenti e l'autenticazione facoltativa basata su chiave.

Per informazioni più dettagliate, consulta la seguente documentazione:

- [Creare un servizio Foundry IQ (Azure AI Search) service](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Iniziare a usare Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Strumento Foundry IQ (Azure AI Search) per gli agenti](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Conclusione

Hai configurato correttamente Azure AI Search usando il portale di Azure e integrato gli strumenti. Ora puoi esplorare funzionalità e capacità più avanzate di Azure AI Search per migliorare le tue soluzioni di ricerca.

Per ulteriore assistenza, visita la [documentazione di Foundry IQ (Azure AI Search) documentazione](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->