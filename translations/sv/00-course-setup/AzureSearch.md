# Installationsguide för Foundry IQ (Azure AI Search)

Den här guiden konfigurerar en Azure AI Search-tjänst och ett index för kursens exempel på direktsökning. Det aktuella produktnamnet är **Foundry IQ (Azure AI Search)**. Att ansluta ett index som ett hanterat verktyg för Foundry-agent är en separat integrering. Se [guiden för Foundry IQ-verktyget](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Förutsättningar

Se till att du har följande innan du börjar:

- En Azure-prenumeration. Om du inte har någon Azure-prenumeration kan du skapa ett kostnadsfritt konto på [Azure Free Account](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## Steg 1: Skapa ett Azure Storage-konto

1. Följ anvisningarna i [Skapa ett Azure Storage-konto](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal) för att skapa ett nytt Azure Storage-konto.
   **OBS**: Kontrollera att typen av Storage-konto är Standard General Purpose V2.

## Steg 2: Skapa en Foundry IQ-tjänst (Azure AI Search)

1. Logga in på [Azure-portalen](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. Klicka på **Skapa en resurs** i navigeringsfönstret till vänster.
3. Skriv "Azure AI Search" i sökrutan och välj **Azure AI Search** i resultatlistan.
4. Klicka på knappen **Skapa**.
5. Ange följande information på fliken **Grundläggande**:
   - **Prenumeration**: Välj din Azure-prenumeration.
   - **Resursgrupp**: Skapa en ny resursgrupp eller välj en befintlig.
   - **Resursnamn**: Ange ett unikt namn för söktjänsten.
   - **Region**: Välj den region som ligger närmast dina användare.
   - **Prisnivå**: Välj en prisnivå som passar dina behov. Du kan börja med den kostnadsfria nivån för testning.
6. Klicka på **Granska + skapa**.
7. Granska inställningarna och klicka på **Skapa** för att skapa söktjänsten.

## Steg 3: Kom igång med Foundry IQ (Azure AI Search)

1. När distributionen är klar går du till söktjänsten i Azure-portalen.
2. Kopiera URL:en i söktjänstens översiktspanel. Den bör se ut så här: `https://<service-name>.search.windows.net`.
3. **(Rekommenderas)** Aktivera nyckellös åtkomst med Microsoft Entra ID (RBAC), enligt steg 4 nedan — ingen nyckel behövs. Exemplen i den här guiden skapar/uppdaterar index och laddar upp dokument, vilket kräver rollerna **Search Service Contributor** och **Search Index Data Contributor** (eller, för nyckelbaserad autentisering, **primär administratörsnyckel** — inte frågenyckeln). Om du inte kan använda RBAC öppnar du endast då panelen **Inställningar > Nycklar** och kopierar **den primära administratörsnyckeln**.
4. Följ stegen på sidan [Snabbstartsguide](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) för att skapa ett index, ladda upp data och utföra en sökning.

## Steg 4: Använd Azure AI Search-verktyg

Azure AI Search integreras med olika verktyg för att förbättra dina sökfunktioner. Du kan använda Azure CLI, Python SDK, .NET SDK och andra verktyg för avancerade konfigurationer och åtgärder.

### Använda Azure CLI

1. Installera Azure CLI genom att följa anvisningarna på [Installera Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. Logga in på Azure CLI med kommandot:

   ```bash
   az login
   ```
3. **(Rekommenderas) Aktivera nyckellös åtkomst med Microsoft Entra ID (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    När RBAC är aktiverat autentiseras Python- och .NET SDK-exemplen nedan med `DefaultAzureCredential`, som använder din `az login`-session vid lokal utveckling — ingen administratörsnyckel behövs. Se [Anslut till Azure AI Search med hjälp av roller](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Reservlösning) Nyckelbaserad autentisering** — endast om du inte kan använda RBAC lagrar du även administratörsnyckeln:

#### Lagra både slutpunkt och API-nyckel för Azure AI Search-instansen i miljövariabler.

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

### Använda Python SDK

1. Installera klientbiblioteket Azure Cognitive Search och Azure Identity för Python:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. Använd följande Python-kod för att skapa ett index och ladda upp dokument:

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

### Använda .NET SDK

1. Kör följande kommando med .NET 10 SDK för att skapa ett index och ladda upp dokument:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    .NET-exemplet använder `DefaultAzureCredential`, som kan använda din Azure CLI-inloggning från `az login` vid lokal utveckling.

2. Se [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) för de versionslåsta paketen, indexschemat, dokumentuppladdningen och valfri nyckelbaserad autentisering.

Mer detaljerad information finns i följande dokumentation:

- [Skapa en Foundry IQ-tjänst (Azure AI Search)](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Kom igång med Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Foundry IQ-verktyg (Azure AI Search) för agenter](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Slutsats

Du har konfigurerat Azure AI Search med Azure-portalen och integrerade verktyg. Nu kan du utforska fler avancerade funktioner och möjligheter i Azure AI Search för att förbättra dina söklösningar.

Besök [dokumentationen för Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/) om du behöver ytterligare hjälp.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->