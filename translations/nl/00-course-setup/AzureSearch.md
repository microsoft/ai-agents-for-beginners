# Foundry IQ (Azure AI Search) Installatiehandleiding

Deze handleiding configureert een Azure AI Search-service en -index voor de voorbeelden van rechtstreeks zoeken in de cursus. De huidige productnaam is **Foundry IQ (Azure AI Search)**. Een index verbinden als een beheerd Foundry-agenthulpmiddel is een afzonderlijke integratie; zie de [handleiding voor Foundry IQ-hulpmiddelen](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Vereisten

Zorg voordat je begint dat je het volgende hebt:

- Een Azure-abonnement. Als je geen Azure-abonnement hebt, kun je gratis een account maken via [Gratis Azure-account](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## Stap 1: Een Azure Storage-account maken

1. Volg deze instructie: [Een Azure Storage-account maken](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal)om een nieuw Azure Storage-account te maken.
   **OPMERKING**: Zorg ervoor dat het type Storage-account Standard General Purpose V2 is.

## Stap 2: Een Foundry IQ (Azure AI Search) -service maken

1. Meld je aan bij de [Azure-portal](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. Klik in het navigatievenster aan de linkerkant op **Een resource maken**.
3. Typ in het zoekvak "Azure AI Search" en selecteer **Azure AI Search** in de lijst met resultaten.
4. Klik op de knop **Maken** .
5. Geef op het tabblad **Basisbeginselen** de volgende informatie op:
   - **Abonnement**: Selecteer je Azure-abonnement.
   - **Resourcegroep**: Maak een nieuwe resourcegroep of selecteer een bestaande.
   - **Resourcenaam**: Voer een unieke naam in voor je Search-service.
   - **Regio**: Selecteer de regio die het dichtst bij je gebruikers ligt.
   - **Prijscategorie**: Kies een prijscategorie die aan je vereisten voldoet. Je kunt beginnen met de gratis categorie om te testen.
6. Klik op **Controleren en maken**.
7. Controleer de instellingen en klik op **Maken** om de Search-service te maken.

## Stap 3: Aan de slag met Foundry IQ (Azure AI Search)

1. Ga nadat de implementatie is voltooid naar je Search-service in de Azure-portal.
2. Kopieer in het overzichtsvenster van de Search-service de URL. Deze ziet er als volgt uit: `https://<service-name>.search.windows.net`.
3. **(Aanbevolen)** Schakel sleutelvrije toegang in met Microsoft Entra ID (RBAC) zoals hieronder wordt getoond in stap 4 — hiervoor is geen sleutel nodig. De voorbeelden in deze handleiding maken/indexen bij en uploaden documenten. Hiervoor zijn de rollen **Search Service Contributor** en **Search Index Data Contributor** vereist (of, voor verificatie met een sleutel, de **primaire beheerderssleutel** — niet de querysleutel). Als je RBAC niet kunt gebruiken, open je het deelvenster **Instellingen > Sleutels** en kopieer je de **primaire beheerderssleutel**.
4. Volg de stappen op de pagina [Snelstartgids](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) om een index te maken, gegevens te uploaden en een zoekopdracht uit te voeren.

## Stap 4: Azure AI Search-hulpmiddelen gebruiken

Azure AI Search kan worden geïntegreerd met verschillende hulpmiddelen om je zoekmogelijkheden uit te breiden. Je kunt Azure CLI, Python SDK, .NET SDK en andere hulpmiddelen gebruiken voor geavanceerde configuraties en bewerkingen.

### Azure CLI gebruiken

1. Installeer Azure CLI volgens de instructies op [Azure CLI installeren](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. Meld je aan bij Azure CLI met de opdracht:

   ```bash
   az login
   ```
3. **(Aanbevolen) Schakel sleutelvrije toegang in met Microsoft Entra ID (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    Als RBAC is ingeschakeld, verifiëren de Python- en .NET SDK-voorbeelden hieronder zich met `DefaultAzureCredential`, dat tijdens lokale ontwikkeling je `az login` -sessie gebruikt — een beheerderssleutel is niet nodig. Zie [Verbinding maken met Azure AI Search met rollen](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Terugvaloptie) Verificatie met een sleutel** — sla de beheerderssleutel alleen op als je RBAC niet kunt gebruiken:

#### Sla zowel het eindpunt als de API-sleutel van de Azure AI Search-instantie op in omgevingsvariabelen.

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

### Python SDK gebruiken

1. Installeer de clientbibliotheek Azure Cognitive Search en Azure Identity voor Python:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. Gebruik de volgende Python-code om een index te maken en documenten te uploaden:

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

### .NET SDK gebruiken

1. Voer met de .NET 10 SDK de volgende opdracht uit om een index te maken en documenten te uploaden:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    Het .NET-voorbeeld gebruikt `DefaultAzureCredential`, dat tijdens lokale ontwikkeling je Azure CLI-aanmelding kan gebruiken. `az login` tijdens lokale ontwikkeling.

2. Zie [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) voor de vastgezette pakketten, het indexschema, het uploaden van documenten en optionele verificatie met een sleutel.

Raadpleeg de volgende documentatie voor meer gedetailleerde informatie:

- [Een Foundry IQ (Azure AI Search) -service maken](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Aan de slag met Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Foundry IQ (Azure AI Search) -hulpmiddel voor agents](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Conclusie

Je hebt Azure AI Search ingesteld via de Azure-portal en geïntegreerd met hulpmiddelen. Je kunt nu de geavanceerdere functies en mogelijkheden van Azure AI Search verkennen om je zoekoplossingen uit te breiden.

Ga voor verdere hulp naar de [Foundry IQ (Azure AI Search) documentatie](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->