# Sprievodca nastavením Foundry IQ (Azure AI Search)

Tento sprievodca nastavuje službu a index Azure AI Search pre príklady priameho vyhľadávania v kurze. Aktuálny názov produktu je **Foundry IQ (Azure AI Search)**. Pripojenie indexu ako spravovaného nástroja agenta Foundry je samostatná integrácia. Pozrite si [sprievodcu nástrojom Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Požiadavky

Skôr než začnete, uistite sa, že máte:

- Predplatné Azure. Ak predplatné Azure nemáte, môžete si vytvoriť bezplatné konto na stránke [Bezplatné konto Azure](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## Krok 1: Vytvorenie účtu služby Azure Storage

1. Podľa pokynov na stránke [Vytvorenie účtu služby Azure Storage](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal) vytvorte nový účet služby Azure Storage.
   **POZNÁMKA**: Uistite sa, že typ účtu služby Storage je Standard General Purpose V2.

## Krok 2: Vytvorenie služby Foundry IQ (Azure AI Search)

1. Prihláste sa na [portál Azure](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. Na ľavej navigačnej table kliknite na **Vytvoriť prostriedok**.
3. Do vyhľadávacieho poľa zadajte „Azure AI Search“ a v zozname výsledkov vyberte **Azure AI Search**.
4. Kliknite na tlačidlo **Vytvoriť**.
5. Na karte **Základy** zadajte nasledujúce informácie:
   - **Predplatné**: Vyberte svoje predplatné Azure.
   - **Skupina prostriedkov**: Vytvorte novú skupinu prostriedkov alebo vyberte existujúcu.
   - **Názov prostriedku**: Zadajte jedinečný názov služby vyhľadávania.
   - **Oblasť**: Vyberte oblasť najbližšiu k používateľom.
   - **Cenová úroveň**: Vyberte cenovú úroveň, ktorá vyhovuje vašim požiadavkám. Na testovanie môžete začať s bezplatnou úrovňou.
6. Kliknite na **Skontrolovať a vytvoriť**.
7. Skontrolujte nastavenia a kliknutím na **Vytvoriť** vytvorte službu vyhľadávania.

## Krok 3: Začíname s Foundry IQ (Azure AI Search)

1. Po dokončení nasadenia prejdite na svoju službu vyhľadávania na portáli Azure.
2. Na table prehľadu služby vyhľadávania skopírujte URL adresu. Mala by vyzerať takto: `https://<service-name>.search.windows.net`.
3. **(Odporúčané)** Povoľte prístup bez kľúča pomocou Microsoft Entra ID (RBAC), ako je uvedené v kroku 4 nižšie — kľúč nie je potrebný. Ukážky v tomto sprievodcovi vytvárajú a aktualizujú indexy a nahrávajú dokumenty, čo vyžaduje roly **Prispievateľ služby vyhľadávania** a **Prispievateľ údajov indexu vyhľadávania** (alebo pri overovaní pomocou kľúča **primárny kľúč správcu** — nie kľúč dotazu). Iba ak nemôžete použiť RBAC, otvorte tablu **Nastavenia > Kľúče** a skopírujte **primárny kľúč správcu**.
4. Podľa krokov na stránke [Sprievodca rýchlym spustením](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) vytvorte index, nahrajte údaje a vykonajte vyhľadávanie.

## Krok 4: Používanie nástrojov Azure AI Search

Azure AI Search sa integruje s rôznymi nástrojmi, ktoré rozširujú možnosti vyhľadávania. Na pokročilé konfigurácie a operácie môžete použiť Azure CLI, súpravu SDK pre Python, súpravu SDK pre .NET a ďalšie nástroje.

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

    Keď je povolený RBAC, ukážky v jazykoch Python a .NET uvedené nižšie sa overujú pomocou `DefaultAzureCredential`, ktoré pri lokálnom vývoji používa vašu reláciu `az login` — kľúč správcu nie je potrebný. Pozrite si [Pripojenie k Azure AI Search pomocou rolí](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Náhradný postup) Overovanie pomocou kľúča** — iba ak nemôžete použiť RBAC, uložte aj kľúč správcu:

#### Uložte koncový bod aj kľúč rozhrania API inštancie Azure AI Search do premenných prostredia.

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

### Používanie súpravy SDK pre Python

1. Nainštalujte klientsku knižnicu Azure Cognitive Search a Azure Identity pre Python:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. Pomocou nasledujúceho kódu v jazyku Python vytvorte index a nahrajte dokumenty:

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

### Používanie súpravy SDK pre .NET

1. Pomocou súpravy SDK pre .NET 10 spustite nasledujúci príkaz na vytvorenie indexu a nahratie dokumentov:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    Ukážka pre .NET používa `DefaultAzureCredential`, ktorá pri lokálnom vývoji môže využiť vaše prihlásenie do Azure CLI z `az login`.

2. Informácie o pripnutých balíkoch, schéme indexu, nahrávaní dokumentov a voliteľnom overovaní pomocou kľúča nájdete v súbore [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs).

Podrobnejšie informácie nájdete v nasledujúcej dokumentácii:

- [Vytvorenie služby Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Začíname s Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Nástroj Foundry IQ (Azure AI Search) pre agentov](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Záver

Úspešne ste nastavili Azure AI Search pomocou portálu Azure a integrovaných nástrojov. Teraz môžete preskúmať pokročilejšie funkcie a možnosti Azure AI Search a vylepšiť svoje riešenia vyhľadávania.

Ďalšiu pomoc nájdete v [dokumentácii k Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->