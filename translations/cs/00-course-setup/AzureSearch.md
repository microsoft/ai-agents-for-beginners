# Foundry IQ (Azure AI Search) Průvodce nastavením

Tento průvodce nastavuje službu Azure AI Search a index pro příklady přímého vyhledávání v kurzu. Současný název produktu je **Foundry IQ (Azure AI Search)**. Propojení indexu jako spravovaného nástroje agenta Foundry je samostatná integrace; viz [Průvodce nástrojem Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Předpoklady

Než začnete, ujistěte se, že máte následující:

- Předplatné Azure. Pokud předplatné Azure nemáte, můžete si vytvořit bezplatný účet na [Bezplatný účet Azure](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## Krok 1: Vytvoření účtu služby Azure Storage

1. Postupujte podle tohoto návodu, [Vytvoření účtu úložiště Azure](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal), a vytvořte nový účet služby Azure Storage.
   **POZNÁMKA**: Ujistěte se, že typ účtu úložiště je Standard General Purpose V2.

## Krok 2: Vytvoření služby (Azure AI Search) Foundry IQ

1. Přihlaste se k [portálu Azure](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. V navigačním podokně vlevo klikněte na **Vytvořit prostředek**.
3. Do vyhledávacího pole zadejte „Azure AI Search“ a vyberte **Azure AI Search** ze seznamu výsledků.
4. Klikněte na tlačítko **Vytvořit** .
5. Na kartě **Základy** zadejte následující informace:
   - **Předplatné**: Vyberte své předplatné Azure.
   - **Skupina prostředků**: Vytvořte novou skupinu prostředků nebo vyberte existující.
   - **Název prostředku**: Zadejte jedinečný název vyhledávací služby.
   - **Oblast**: Vyberte oblast nejbližší vašim uživatelům.
   - **Cenová úroveň**: Zvolte cenovou úroveň, která odpovídá vašim požadavkům. Pro testování můžete začít s úrovní Free.
6. Klikněte na **Zkontrolovat a vytvořit**.
7. Zkontrolujte nastavení a kliknutím na **Vytvořit** vytvořte vyhledávací službu.

## Krok 3: Začínáme s (Azure AI Search)

1. Po dokončení nasazení přejděte v portálu Azure ke své vyhledávací službě.
2. V podokně přehledu vyhledávací služby zkopírujte adresu URL. Měla by vypadat takto `https://<service-name>.search.windows.net`.
3. **(Doporučeno)** Povolte přístup bez klíče pomocí Microsoft Entra ID (RBAC) jak je uvedeno v kroku 4 níže – není potřeba žádný klíč. Ukázky v tomto průvodci vytvářejí/aktualizují indexy a nahrávají dokumenty, což vyžaduje role **Přispěvatel služby Search** a **Přispěvatel dat indexu Search** nebo v případě ověřování pomocí klíče roli (nebo v případě ověřování pomocí klíče **primární klíč správce** – nikoli klíč dotazu). Pokud nemůžete použít RBAC, otevřete podokno **Nastavení > Klíče** a zkopírujte **primární klíč správce**.
4. Postupujte podle kroků na stránce [Průvodce rychlým startem](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) a vytvořte index, nahrajte data a proveďte vyhledávání.

## Krok 4: Použití nástrojů Azure AI Search

Azure AI Search se integruje s různými nástroji, které rozšiřují možnosti vyhledávání. Pro pokročilé konfigurace a operace můžete použít Azure CLI, Python SDK, .NET SDK a další nástroje.

### Použití Azure CLI

1. Nainstalujte Azure CLI podle pokynů na stránce [Instalace Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. Přihlaste se do Azure CLI pomocí příkazu:

   ```bash
   az login
   ```
3. **(Doporučeno) Povolte přístup bez klíče pomocí Microsoft Entra ID (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    Při povoleném RBAC se níže uvedené ukázky Python SDK a .NET SDK ověřují pomocí `DefaultAzureCredential`, který používá váš `az login` během místního vývoje – není potřeba klíč správce. Viz [Připojení k Azure AI Search pomocí rolí](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Náhradní možnost) Ověřování pomocí klíče** – pouze pokud nemůžete použít RBAC, uložte také klíč správce:

#### Uložte koncový bod i klíč API instance Azure AI Search do proměnných prostředí.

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

2. Pomocí následujícího kódu Pythonu vytvořte index a nahrajte dokumenty:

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

1. Pomocí .NET 10 SDK spusťte následující příkaz a vytvořte index a nahrajte dokumenty:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    Ukázka .NET používá `DefaultAzureCredential`, který může při místním vývoji použít vaše přihlášení k Azure CLI z `az login` během místního vývoje.

2. Viz [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) kde najdete připnuté balíčky, schéma indexu, nahrání dokumentů a volitelné ověřování pomocí klíče.

Podrobnější informace najdete v následující dokumentaci:

- [Vytvoření služby (Azure AI Search) Foundry IQ](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Začínáme s Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Nástroj (Azure AI Search) Foundry IQ pro agenty](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Závěr

Úspěšně jste nastavili Azure AI Search pomocí portálu Azure a integrovali nástroje. Nyní můžete prozkoumat pokročilejší funkce a možnosti Azure AI Search a vylepšit tak svá vyhledávací řešení.

Další pomoc najdete v [dokumentaci Foundry IQ (Azure AI Search) dokumentaci](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->