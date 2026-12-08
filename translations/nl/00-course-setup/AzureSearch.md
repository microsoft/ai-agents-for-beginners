# Installatiehandleiding voor Foundry IQ (Azure AI Search)

In deze handleiding configureert u een Azure AI Search-service en -index voor de voorbeelden voor rechtstreeks zoeken in de cursus. De huidige productnaam is **Foundry IQ (Azure AI Search)**. Het verbinden van een index als een beheerd hulpprogramma voor Foundry-agents is een afzonderlijke integratie; zie de [handleiding voor het Foundry IQ-hulpprogramma](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Vereisten

Zorg voordat u begint dat u het volgende hebt:

- Een Azure-abonnement. Als u geen Azure-abonnement hebt, kunt u een gratis account maken via [Gratis Azure-account](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## Stap 1: Een Azure Storage-account maken

1. Volg deze instructie, [Een Azure Storage-account maken](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal), om een nieuw Azure Storage-account te maken.
   **OPMERKING**: Zorg ervoor dat het type Storage-account Standard General Purpose V2 is.

## Stap 2: Een Foundry IQ-service (Azure AI Search) maken

1. Meld u aan bij de [Azure-portal](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. Klik in het navigatievenster aan de linkerkant op **Een resource maken**.
3. Typ 'Azure AI Search' in het zoekvak en selecteer **Azure AI Search** in de lijst met resultaten.
4. Klik op de knop **Maken**.
5. Geef op het tabblad **Basisbeginselen** de volgende informatie op:
   - **Abonnement**: Selecteer uw Azure-abonnement.
   - **Resourcegroep**: Maak een nieuwe resourcegroep of selecteer een bestaande.
   - **Resourcenaam**: Voer een unieke naam in voor uw zoekservice.
   - **Regio**: Selecteer de regio die het dichtst bij uw gebruikers ligt.
   - **Prijscategorie**: Kies een prijscategorie die aan uw vereisten voldoet. U kunt beginnen met de gratis categorie om te testen.
6. Klik op **Controleren + maken**.
7. Controleer de instellingen en klik op **Maken** om de zoekservice te maken.

## Stap 3: Aan de slag met Foundry IQ (Azure AI Search)

1. Zodra de implementatie is voltooid, navigeert u in de Azure-portal naar uw zoekservice.
2. Kopieer de URL in het overzichtsvenster van de zoekservice. Deze ziet er ongeveer zo uit: `https://<service-name>.search.windows.net`.
3. **(Aanbevolen)** Schakel sleutelvrije toegang met Microsoft Entra ID (RBAC) in, zoals hieronder wordt beschreven in stap 4 — een sleutel is niet nodig. De voorbeelden in deze handleiding maken indexen en werken deze bij en uploaden documenten. Hiervoor zijn de rollen **Search Service Contributor** en **Search Index Data Contributor** vereist (of, voor verificatie op basis van een sleutel, de **primaire beheerderssleutel** — niet de querysleutel). Alleen als u RBAC niet kunt gebruiken, opent u het deelvenster **Instellingen > Sleutels** en kopieert u de **primaire beheerderssleutel**.
4. Volg de stappen op de pagina met de [Snelstartgids](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) om een index te maken, gegevens te uploaden en een zoekopdracht uit te voeren.

## Stap 4: Hulpprogramma's voor Azure AI Search gebruiken

Azure AI Search kan worden geïntegreerd met verschillende hulpprogramma's om uw zoekmogelijkheden uit te breiden. U kunt Azure CLI, de Python SDK, de .NET SDK en andere hulpprogramma's gebruiken voor geavanceerde configuraties en bewerkingen.

### Azure CLI gebruiken

1. Installeer Azure CLI door de instructies te volgen op [Azure CLI installeren](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. Meld u aan bij Azure CLI met de opdracht:

   ```bash
   az login
   ```
3. **(Aanbevolen) Sleutelvrije toegang met Microsoft Entra ID (RBAC) inschakelen:**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    Als RBAC is ingeschakeld, verifiëren de onderstaande voorbeelden voor de Python- en .NET SDK met `DefaultAzureCredential`, dat tijdens de lokale ontwikkeling uw `az login`-sessie gebruikt — er is geen beheerderssleutel nodig. Zie [Verbinding maken met Azure AI Search met behulp van rollen](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Alternatief) Verificatie op basis van een sleutel** — sla de beheerderssleutel ook op, maar alleen als u RBAC niet kunt gebruiken:

#### Sla zowel het eindpunt als de API-sleutel voor de Azure AI Search-instantie op in omgevingsvariabelen.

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

### De Python SDK gebruiken

1. Installeer de Azure Cognitive Search-clientbibliotheek en Azure Identity voor Python:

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

### De .NET SDK gebruiken

1. Voer met de .NET 10 SDK de volgende opdracht uit om een index te maken en documenten te uploaden:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    Het .NET-voorbeeld gebruikt `DefaultAzureCredential`, dat tijdens lokale ontwikkeling uw Azure CLI-aanmelding vanuit `az login` kan gebruiken.

2. Zie [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) voor de vastgelegde pakketten, het indexschema, het uploaden van documenten en optionele verificatie op basis van een sleutel.

Raadpleeg de volgende documentatie voor meer gedetailleerde informatie:

- [Een Foundry IQ-service (Azure AI Search) maken](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Aan de slag met Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Het Foundry IQ-hulpprogramma (Azure AI Search) voor agents](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Conclusie

U hebt Azure AI Search ingesteld met behulp van de Azure-portal en geïntegreerde hulpprogramma's. U kunt nu de geavanceerdere functies en mogelijkheden van Azure AI Search verkennen om uw zoekoplossingen te verbeteren.

Ga voor verdere ondersteuning naar de [documentatie over Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->