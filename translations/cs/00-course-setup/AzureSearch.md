# Průvodce nastavením Foundry IQ (Azure AI Search)

Tento průvodce vás provede konfigurací služby a indexu Azure AI Search pro příklady přímého vyhledávání v kurzu. Aktuální název produktu je **Foundry IQ (Azure AI Search)**. Připojení indexu jako spravovaného nástroje agenta Foundry je samostatná integrace; viz [průvodce nástrojem Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Předpoklady

Než začnete, ujistěte se, že máte následující:

- Předplatné Azure. Pokud předplatné Azure nemáte, můžete si vytvořit bezplatný účet na stránce [Bezplatný účet Azure](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## Krok 1: Vytvoření účtu služby Azure Storage

1. Podle tohoto návodu [Vytvoření účtu služby Azure Storage](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal) vytvořte nový účet služby Azure Storage.
   **POZNÁMKA**: Ujistěte se, že typ účtu služby Storage je Standard General Purpose V2.

## Krok 2: Vytvoření služby Foundry IQ (Azure AI Search)

1. Přihlaste se na [portál Azure](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. V navigačním podokně vlevo klikněte na **Vytvořit prostředek**.
3. Do vyhledávacího pole zadejte „Azure AI Search“ a v seznamu výsledků vyberte **Azure AI Search**.
4. Klikněte na tlačítko **Vytvořit**.
5. Na kartě **Základy** zadejte následující informace:
   - **Předplatné**: Vyberte své předplatné Azure.
   - **Skupina prostředků**: Vytvořte novou skupinu prostředků nebo vyberte existující.
   - **Název prostředku**: Zadejte jedinečný název vyhledávací služby.
   - **Oblast**: Vyberte oblast nejblíže svým uživatelům.
   - **Cenová úroveň**: Zvolte cenovou úroveň, která vyhovuje vašim požadavkům. Pro testování můžete začít s úrovní Free.
6. Klikněte na **Zkontrolovat a vytvořit**.
7. Zkontrolujte nastavení a kliknutím na **Vytvořit** vytvořte vyhledávací službu.

## Krok 3: Začínáme s Foundry IQ (Azure AI Search)

1. Po dokončení nasazení přejděte na vyhledávací službu na portálu Azure.
2. V podokně přehledu vyhledávací služby zkopírujte adresu URL. Měla by vypadat takto: `https://<service-name>.search.windows.net`.
3. **(Doporučeno)** Povolte bezklíčový přístup pomocí Microsoft Entra ID (RBAC), jak je uvedeno níže v kroku 4 — není potřeba žádný klíč. Ukázky v tomto průvodci vytvářejí nebo aktualizují indexy a nahrávají dokumenty; k tomu jsou potřeba role **Search Service Contributor** a **Search Index Data Contributor** (nebo při ověřování pomocí klíče **primární klíč správce** — nikoli dotazovací klíč). Pouze pokud nemůžete použít RBAC, otevřete podokno **Nastavení > Klíče** a zkopírujte **primární klíč správce**.
4. Podle kroků na stránce [průvodce rychlým startem](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) vytvořte index, nahrajte data a proveďte vyhledávání.

## Krok 4: Použití nástrojů Azure AI Search

Azure AI Search se integruje s různými nástroji, které rozšiřují možnosti vyhledávání. Pro pokročilé konfigurace a operace můžete použít Azure CLI, Python SDK, .NET SDK a další nástroje.

### Použití Azure CLI

1. Nainstalujte Azure CLI podle pokynů na stránce [Instalace Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. Přihlaste se do Azure CLI pomocí příkazu:

   ```bash
   az login
   ```
3. **(Doporučeno) Povolte bezklíčový přístup pomocí Microsoft Entra ID (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    Pokud je povoleno RBAC, ukázky Python SDK a .NET SDK níže se ověřují pomocí `DefaultAzureCredential`, které při místním vývoji využívá vaši relaci `az login` — není potřeba žádný klíč správce. Viz [Připojení k Azure AI Search pomocí rolí](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Záložní možnost) Ověřování pomocí klíče** — pouze pokud nemůžete použít RBAC, uložte také klíč správce:

#### Uložení koncového bodu i klíče API instance Azure AI Search do proměnných prostředí.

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

### Použití Python SDK

1. Nainstalujte klientskou knihovnu Azure Cognitive Search a Azure Identity pro Python:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. Pomocí následujícího kódu Python vytvořte index a nahrajte dokumenty:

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

### Použití .NET SDK

1. Pomocí sady .NET 10 SDK spusťte následující příkaz, který vytvoří index a nahraje dokumenty:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    Ukázka .NET používá `DefaultAzureCredential`, které může při místním vývoji využívat přihlášení k Azure CLI z `az login`.

2. Informace o připnutých balíčcích, schématu indexu, nahrávání dokumentů a volitelném ověřování pomocí klíče najdete v souboru [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs).

Podrobnější informace najdete v následující dokumentaci:

- [Vytvoření služby Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Začínáme s Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Nástroj Foundry IQ (Azure AI Search) pro agenty](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Závěr

Úspěšně jste nastavili Azure AI Search pomocí portálu Azure a integrovaných nástrojů. Nyní můžete prozkoumat pokročilejší funkce a možnosti Azure AI Search a vylepšit tak svá řešení vyhledávání.

Další pomoc najdete v [dokumentaci k Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->