# Veiledning for oppsett av Foundry IQ (Azure AI Search)

Denne veiledningen konfigurerer en Azure AI Search-tjeneste og -indeks for kursets eksempler på direkte søk. Det nåværende produktnavnet er **Foundry IQ (Azure AI Search)**. Å koble en indeks til som et administrert verktøy for Foundry-agenter er en separat integrasjon. Se [veiledningen for Foundry IQ-verktøyet](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Forutsetninger

Før du begynner, må du kontrollere at du har følgende:

- Et Azure-abonnement. Hvis du ikke har et Azure-abonnement, kan du opprette en gratis konto på [Azure Free Account](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## Trinn 1: Opprett en Azure Storage Account

1. Følg denne instruksjonen, [Opprett en Azure Storage Account](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal), for å opprette en ny Azure Storage Account.
   **MERK**: Kontroller at typen Storage Account er Standard General Purpose V2.

## Trinn 2: Opprett en Foundry IQ (Azure AI Search)-tjeneste

1. Logg på [Azure-portalen](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. Klikk på **Opprett en ressurs** i navigasjonsruten til venstre.
3. Skriv «Azure AI Search» i søkeboksen, og velg **Azure AI Search** fra resultatlisten.
4. Klikk på **Opprett**.
5. Oppgi følgende informasjon i fanen **Grunnleggende**:
   - **Abonnement**: Velg Azure-abonnementet ditt.
   - **Ressursgruppe**: Opprett en ny ressursgruppe eller velg en eksisterende.
   - **Ressursnavn**: Skriv inn et unikt navn for søketjenesten.
   - **Område**: Velg området som er nærmest brukerne dine.
   - **Prisnivå**: Velg et prisnivå som passer til kravene dine. Du kan starte med Gratis-nivået for testing.
6. Klikk på **Se gjennom + opprett**.
7. Gå gjennom innstillingene, og klikk på **Opprett** for å opprette søketjenesten.

## Trinn 3: Kom i gang med Foundry IQ (Azure AI Search)

1. Når distribusjonen er fullført, går du til søketjenesten i Azure-portalen.
2. Kopier URL-adressen i oversiktsruten for søketjenesten. Den skal se slik ut: `https://<service-name>.search.windows.net`.
3. **(Anbefalt)** Aktiver nøkkelfri tilgang med Microsoft Entra ID (RBAC), som vist i trinn 4 nedenfor — ingen nøkkel er nødvendig. Eksemplene i denne veiledningen oppretter/oppdaterer indekser og laster opp dokumenter, noe som krever rollene **Search Service Contributor** og **Search Index Data Contributor** (eller, for nøkkelbasert autentisering, **den primære administrasjonsnøkkelen** — ikke spørringsnøkkelen). Hvis du ikke kan bruke RBAC, åpner du bare ruten **Innstillinger > Nøkler** og kopierer **den primære administrasjonsnøkkelen**.
4. Følg trinnene på siden [Hurtigstartveiledning](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) for å opprette en indeks, laste opp data og utføre et søk.

## Trinn 4: Bruk Azure AI Search-verktøy

Azure AI Search integreres med ulike verktøy for å forbedre søkefunksjonene dine. Du kan bruke Azure CLI, Python SDK, .NET SDK og andre verktøy til avanserte konfigurasjoner og operasjoner.

### Bruke Azure CLI

1. Installer Azure CLI ved å følge instruksjonene på [Installer Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. Logg på Azure CLI med kommandoen:

   ```bash
   az login
   ```
3. **(Anbefalt) Aktiver nøkkelfri tilgang med Microsoft Entra ID (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    Når RBAC er aktivert, autentiseres Python- og .NET SDK-eksemplene nedenfor med `DefaultAzureCredential`, som bruker økten din i `az login` under lokal utvikling — ingen administrasjonsnøkkel er nødvendig. Se [Koble til Azure AI Search ved hjelp av roller](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Reservealternativ) Nøkkelbasert autentisering** — lagre også administrasjonsnøkkelen hvis du ikke kan bruke RBAC:

#### Lagre både endepunktet og API-nøkkelen for Azure AI Search-forekomsten i miljøvariabler.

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

### Bruke Python SDK

1. Installer klientbiblioteket Azure Cognitive Search og Azure Identity for Python:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. Bruk følgende Python-kode til å opprette en indeks og laste opp dokumenter:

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

### Bruke .NET SDK

1. Kjør følgende kommando med .NET 10 SDK for å opprette en indeks og laste opp dokumenter:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    .NET-eksemplet bruker `DefaultAzureCredential`, som kan bruke Azure CLI-påloggingen din fra `az login` under lokal utvikling.

2. Se [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) for de låste pakkene, indeksskjemaet, dokumentopplastingen og valgfri nøkkelbasert autentisering.

Du finner mer detaljert informasjon i følgende dokumentasjon:

- [Opprett en Foundry IQ (Azure AI Search)-tjeneste](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Kom i gang med Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Foundry IQ (Azure AI Search)-verktøy for agenter](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Konklusjon

Du har konfigurert Azure AI Search ved hjelp av Azure-portalen og integrerte verktøy. Nå kan du utforske mer avanserte funksjoner i Azure AI Search for å forbedre søkeløsningene dine.

Hvis du trenger mer hjelp, kan du gå til [dokumentasjonen for Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->