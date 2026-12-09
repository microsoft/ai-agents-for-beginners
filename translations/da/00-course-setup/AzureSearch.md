# Konfigurationsvejledning til Foundry IQ (Azure AI Search)

Denne vejledning konfigurerer en Azure AI Search-tjeneste og et indeks til kursets eksempler på direkte søgning. Det aktuelle produktnavn er **Foundry IQ (Azure AI Search)**. Det er en separat integration at tilknytte et indeks som et administreret Foundry-agentværktøj. Se [vejledningen til Foundry IQ-værktøjet](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Forudsætninger

Sørg for, at du har følgende, før du begynder:

- Et Azure-abonnement. Hvis du ikke har et Azure-abonnement, kan du oprette en gratis konto på [Azure Free Account](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## Trin 1: Opret en Azure Storage Account

1. Følg denne vejledning, [Opret en Azure storage account](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal), for at oprette en ny Azure Storage Account.
   **NOTE**: Sørg for, at typen af Storage Account er Standard General Purpose V2.

## Trin 2: Opret en Foundry IQ-tjeneste (Azure AI Search)

1. Log på [Azure-portalen](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. Klik på **Opret en ressource** i navigationsruden til venstre.
3. Skriv "Azure AI Search" i søgefeltet, og vælg **Azure AI Search** på listen over resultater.
4. Klik på knappen **Opret**.
5. Angiv følgende oplysninger under fanen **Grundlæggende**:
   - **Abonnement**: Vælg dit Azure-abonnement.
   - **Ressourcegruppe**: Opret en ny ressourcegruppe, eller vælg en eksisterende.
   - **Ressourcenavn**: Angiv et entydigt navn til din søgetjeneste.
   - **Område**: Vælg det område, der er tættest på dine brugere.
   - **Prisniveau**: Vælg et prisniveau, der passer til dine krav. Du kan begynde med det gratis niveau til test.
6. Klik på **Gennemse + opret**.
7. Gennemse indstillingerne, og klik på **Opret** for at oprette søgetjenesten.

## Trin 3: Kom godt i gang med Foundry IQ (Azure AI Search)

1. Når udrulningen er fuldført, skal du gå til din søgetjeneste i Azure-portalen.
2. Kopiér URL-adressen i oversigtsruden for søgetjenesten. Den bør se sådan ud: `https://<service-name>.search.windows.net`.
3. **(Anbefales)** Aktivér nøglefri adgang med Microsoft Entra ID (RBAC) som vist i trin 4 nedenfor — der er ikke brug for en nøgle. Eksemplerne i denne vejledning opretter/opdaterer indekser og uploader dokumenter, hvilket kræver rollerne **Search Service Contributor** og **Search Index Data Contributor** (eller, ved nøglebaseret godkendelse, **den primære administratornøgle** — ikke forespørgselsnøglen). Kun hvis du ikke kan bruge RBAC, skal du åbne ruden **Indstillinger > Nøgler** og kopiere **den primære administratornøgle**.
4. Følg trinnene på siden [Hurtigstartvejledning](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) for at oprette et indeks, overføre data og udføre en søgning.

## Trin 4: Brug Azure AI Search-værktøjer

Azure AI Search kan integreres med forskellige værktøjer for at forbedre dine søgefunktioner. Du kan bruge Azure CLI, Python SDK, .NET SDK og andre værktøjer til avancerede konfigurationer og handlinger.

### Brug af Azure CLI

1. Installer Azure CLI ved at følge instruktionerne på [Installer Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. Log på Azure CLI med kommandoen:

   ```bash
   az login
   ```
3. **(Anbefales) Aktivér nøglefri adgang med Microsoft Entra ID (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    Når RBAC er aktiveret, godkender Python- og .NET SDK-eksemplerne nedenfor med `DefaultAzureCredential`, som bruger din `az login`-session under lokal udvikling — der er ikke brug for en administratornøgle. Se [Opret forbindelse til Azure AI Search ved hjælp af roller](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Alternativ) Nøglebaseret godkendelse** — kun hvis du ikke kan bruge RBAC, skal du også gemme administratornøglen:

#### Gem både slutpunkt og API-nøgle for Azure AI Search-forekomsten i miljøvariabler.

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

### Brug af Python SDK

1. Installer klientbiblioteket Azure Cognitive Search og Azure Identity til Python:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. Brug følgende Python-kode til at oprette et indeks og overføre dokumenter:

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

### Brug af .NET SDK

1. Kør følgende kommando med .NET 10 SDK for at oprette et indeks og overføre dokumenter:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    .NET-eksemplet bruger `DefaultAzureCredential`, som kan bruge dit Azure CLI-login fra `az login` under lokal udvikling.

2. Se [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) for de fastlåste pakker, indeksskemaet, dokumentoverførslen og valgfri nøglebaseret godkendelse.

Du kan finde flere oplysninger i følgende dokumentation:

- [Opret en Foundry IQ-tjeneste (Azure AI Search)](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Kom godt i gang med Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Foundry IQ-værktøj (Azure AI Search) til agenter](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Konklusion

Du har nu konfigureret Azure AI Search via Azure-portalen og integrerede værktøjer. Du kan nu udforske flere avancerede funktioner og muligheder i Azure AI Search for at forbedre dine søgeløsninger.

Besøg [dokumentationen til Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/) for yderligere hjælp.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->