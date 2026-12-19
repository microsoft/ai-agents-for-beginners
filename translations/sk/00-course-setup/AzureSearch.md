# Foundry IQ (Azure AI Search) Sprievodca nastavením

Táto príručka konfiguruje službu a index Azure AI Search pre príklady priameho vyhľadávania v kurze. Aktuálny názov produktu je **Foundry IQ (Azure AI Search)**. Prepojenie indexu ako spravovaného nástroja agenta Foundry je samostatná integrácia; pozrite si [Sprievodcu nástrojom Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Požiadavky

Skôr než začnete, pripravte si:

- Predplatné Azure. Ak predplatné Azure nemáte, môžete si vytvoriť bezplatné konto na stránke [Bezplatné konto Azure](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## Krok 1: Vytvorenie účtu Azure Storage

1. Podľa tohto návodu [Vytvorenie účtu Azure Storage](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal)vytvorte nový účet Azure Storage.
   **POZNÁMKA**: Skontrolujte, či je typ účtu Storage Standard General Purpose V2.

## Krok 2: Vytvorenie služby (Azure AI Search) Foundry IQ

1. Prihláste sa na [portál Azure](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. Na navigačnom paneli vľavo kliknite na položku **Vytvoriť prostriedok**.
3. Do vyhľadávacieho poľa zadajte „Azure AI Search“ a vyberte **Azure AI Search** zo zoznamu výsledkov.
4. Kliknite na tlačidlo **Vytvoriť** .
5. Na karte **Základy** zadajte tieto informácie:
   - **Predplatné**: Vyberte svoje predplatné Azure.
   - **Skupina prostriedkov**: Vytvorte novú skupinu prostriedkov alebo vyberte existujúcu.
   - **Názov prostriedku**: Zadajte jedinečný názov vyhľadávacej služby.
   - **Oblasť**: Vyberte oblasť, ktorá je najbližšie k vašim používateľom.
   - **Cenová úroveň**: Vyberte cenovú úroveň, ktorá vyhovuje vašim požiadavkám. Na testovanie môžete začať s bezplatnou úrovňou.
6. Kliknite na tlačidlo **Skontrolovať a vytvoriť**.
7. Skontrolujte nastavenia a kliknutím na tlačidlo **Vytvoriť** vytvorte vyhľadávaciu službu.

## Krok 3: Začíname so službou (Azure AI Search)

1. Po dokončení nasadenia prejdite na svoju vyhľadávaciu službu na portáli Azure.
2. Na paneli prehľadu vyhľadávacej služby skopírujte URL adresu. Mala by vyzerať takto `https://<service-name>.search.windows.net`.
3. **(Odporúčané)** Povoľte prístup bez kľúča pomocou Microsoft Entra ID (RBAC) ako je znázornené v kroku 4 nižšie — bez potreby kľúča. Ukážky v tejto príručke vytvárajú/a aktualizujú indexy a nahrávajú dokumenty, čo si vyžaduje roly **Search Service Contributor** a **Search Index Data Contributor** alebo (v prípade overovania pomocou kľúča **primárny kľúč správcu** — nie kľúč dotazu). Ak nemôžete použiť RBAC, otvorte panel **Nastavenia > Kľúče** a skopírujte **primárny kľúč správcu**.
4. Postupujte podľa krokov na stránke [Sprievodca rýchlym začiatkom](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) a vytvorte index, nahrajte údaje a vykonajte vyhľadávanie.

## Krok 4: Používanie nástrojov Azure AI Search

Azure AI Search sa integruje s rôznymi nástrojmi, ktoré rozširujú možnosti vyhľadávania. Na pokročilú konfiguráciu a operácie môžete používať Azure CLI, Python SDK, .NET SDK a ďalšie nástroje.

### Používanie Azure CLI

1. Nainštalujte Azure CLI podľa pokynov na stránke [Inštalácia Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. Prihláste sa do Azure CLI pomocou príkazu:

   ```bash
   az login
   ```
3. **(Odporúčané) Povoľte prístup bez kľúča pomocou Microsoft Entra ID (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    Ak je povolené RBAC, ukážky Python SDK a .NET SDK uvedené nižšie sa overujú pomocou `DefaultAzureCredential`, ktorý používa vaše `az login` prihlásenie počas lokálneho vývoja — bez potreby kľúča správcu. Pozrite si [Pripojenie k Azure AI Search pomocou rolí](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Náhradné riešenie) Overovanie pomocou kľúča** — iba ak nemôžete použiť RBAC, uložte aj kľúč správcu:

#### Uložte koncový bod aj kľúč API inštancie Azure AI Search do premenných prostredia.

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

### Používanie Python SDK

1. Nainštalujte klientsku knižnicu Azure Cognitive Search a Azure Identity pre Python:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. Pomocou nasledujúceho kódu Pythonu vytvorte index a nahrajte dokumenty:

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

### Používanie .NET SDK

1. Pomocou .NET 10 SDK spustite nasledujúci príkaz na vytvorenie indexu a nahratie dokumentov:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    Ukážka .NET používa `DefaultAzureCredential`, ktorá môže počas lokálneho vývoja použiť vaše prihlásenie do Azure CLI z `az login` .

2. Pozrite si súbor [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) kde nájdete verzie balíkov, schému indexu, nahrávanie dokumentov a voliteľné overovanie pomocou kľúča.

Podrobnejšie informácie nájdete v tejto dokumentácii:

- [Vytvorenie služby Foundry IQ (Azure AI Search) služba](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Začíname so službou Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Nástroj Foundry IQ (Azure AI Search) pre agentov](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Záver

Úspešne ste nastavili Azure AI Search pomocou portálu Azure a integrovali nástroje. Teraz môžete preskúmať pokročilejšie funkcie a možnosti služby Azure AI Search a rozšíriť tak svoje vyhľadávacie riešenia.

Ďalšiu pomoc nájdete v [dokumentácii Foundry IQ (Azure AI Search) .](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->