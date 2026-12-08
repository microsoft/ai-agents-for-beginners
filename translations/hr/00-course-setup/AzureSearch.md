# Vodič za postavljanje Foundry IQ-a (Azure AI Search)

Ovaj vodič konfigurira uslugu i indeks Azure AI Search za primjere izravnog pretraživanja u tečaju. Trenutačni naziv proizvoda je **Foundry IQ (Azure AI Search)**. Povezivanje indeksa kao upravljanog alata agenta Foundry zasebna je integracija; pogledajte [Vodič za alat Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Preduvjeti

Prije početka provjerite imate li sljedeće:

- Pretplatu na Azure. Ako nemate pretplatu na Azure, možete otvoriti besplatan račun na stranici [Besplatan račun za Azure](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## 1. korak: Stvaranje računa za pohranu u Azureu

1. Slijedite ove upute, [Stvaranje računa za pohranu u Azureu](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal), kako biste stvorili novi račun za pohranu u Azureu.
   **NAPOMENA**: Provjerite je li vrsta računa za pohranu Standard General Purpose V2.

## 2. korak: Stvaranje usluge Foundry IQ (Azure AI Search)

1. Prijavite se na [portal Azure](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. U navigacijskom oknu s lijeve strane kliknite **Stvori resurs**.
3. U okvir za pretraživanje upišite „Azure AI Search” i na popisu rezultata odaberite **Azure AI Search**.
4. Kliknite gumb **Stvori**.
5. Na kartici **Osnove** navedite sljedeće podatke:
   - **Pretplata**: Odaberite svoju pretplatu na Azure.
   - **Grupa resursa**: Stvorite novu grupu resursa ili odaberite postojeću.
   - **Naziv resursa**: Unesite jedinstveni naziv usluge pretraživanja.
   - **Regija**: Odaberite regiju koja je najbliža vašim korisnicima.
   - **Razina cijena**: Odaberite razinu cijena koja odgovara vašim zahtjevima. Za testiranje možete započeti s besplatnom razinom.
6. Kliknite **Pregled + stvaranje**.
7. Pregledajte postavke i kliknite **Stvori** da biste stvorili uslugu pretraživanja.

## 3. korak: Početak rada s Foundry IQ-om (Azure AI Search)

1. Nakon dovršetka implementacije otvorite svoju uslugu pretraživanja na portalu Azure.
2. U oknu pregleda usluge pretraživanja kopirajte URL. Trebao bi izgledati ovako: `https://<service-name>.search.windows.net`.
3. **(Preporučeno)** Omogućite pristup bez ključa pomoću Microsoft Entra ID-a (RBAC), kao što je prikazano u 4. koraku u nastavku — ključ nije potreban. Primjeri u ovom vodiču stvaraju/ažuriraju indekse i prenose dokumente, za što su potrebne uloge **Suradnik usluge pretraživanja** i **Suradnik podataka indeksa pretraživanja** (ili, za provjeru autentičnosti pomoću ključa, **primarni administratorski ključ** — ne ključ upita). Samo ako ne možete koristiti RBAC, otvorite okno **Postavke > Ključevi** i kopirajte **primarni administratorski ključ**.
4. Slijedite korake na stranici [Vodič za brzi početak](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) kako biste stvorili indeks, prenijeli podatke i izvršili pretraživanje.

## 4. korak: Korištenje alata Azure AI Search

Azure AI Search integrira se s raznim alatima kako bi poboljšao mogućnosti pretraživanja. Za napredne konfiguracije i operacije možete koristiti Azure CLI, Python SDK, .NET SDK i druge alate.

### Korištenje Azure CLI-ja

1. Instalirajte Azure CLI slijedeći upute na stranici [Instalacija Azure CLI-ja](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. Prijavite se u Azure CLI pomoću naredbe:

   ```bash
   az login
   ```
3. **(Preporučeno) Omogućite pristup bez ključa pomoću Microsoft Entra ID-a (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    Ako je RBAC omogućen, donji primjeri za Python i .NET SDK provjeravaju autentičnost pomoću `DefaultAzureCredential`, koji tijekom lokalnog razvoja koristi vašu sesiju `az login` — administratorski ključ nije potreban. Pogledajte [Povezivanje s Azure AI Searchom pomoću uloga](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Zamjenska mogućnost) Provjera autentičnosti pomoću ključa** — samo ako ne možete koristiti RBAC, pohranite i administratorski ključ:

#### Pohranite krajnju točku i API ključ za instancu Azure AI Searcha u varijable okruženja.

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

### Korištenje Python SDK-a

1. Instalirajte klijentsku biblioteku Azure Cognitive Search i Azure Identity za Python:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. Upotrijebite sljedeći Python kod za stvaranje indeksa i prijenos dokumenata:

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

### Korištenje .NET SDK-a

1. Pomoću .NET 10 SDK-a pokrenite sljedeću naredbu za stvaranje indeksa i prijenos dokumenata:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    Primjer za .NET koristi `DefaultAzureCredential`, koji tijekom lokalnog razvoja može upotrijebiti vašu prijavu u Azure CLI iz `az login`.

2. U datoteci [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) potražite zaključane verzije paketa, shemu indeksa, prijenos dokumenata i neobaveznu provjeru autentičnosti pomoću ključa.

Za detaljnije informacije pogledajte sljedeću dokumentaciju:

- [Stvaranje usluge Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Početak rada s Foundry IQ-om (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Alat Foundry IQ (Azure AI Search) za agente](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Zaključak

Uspješno ste postavili Azure AI Search pomoću portala Azure i integriranih alata. Sada možete istražiti naprednije značajke i mogućnosti Azure AI Searcha kako biste poboljšali svoja rješenja za pretraživanje.

Za dodatnu pomoć posjetite [dokumentaciju za Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->