# Foundry IQ (Azure AI Search) konfigūravimo vadovas

Šiame vadove sukonfigūruojama Azure AI Search paslauga ir indeksas, skirti tiesioginės paieškos pavyzdžiams kurse. Dabartinis produkto pavadinimas yra **Foundry IQ (Azure AI Search)**. Indekso prijungimas kaip valdomo Foundry agento įrankio yra atskira integracija; žr. [Foundry IQ įrankio vadovą](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Būtinosios sąlygos

Prieš pradėdami įsitikinkite, kad turite:

- Azure prenumeratą. Jei Azure prenumeratos neturite, galite susikurti nemokamą paskyrą svetainėje [Azure nemokama paskyra](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## 1 veiksmas: sukurkite Azure Storage paskyrą

1. Vadovaudamiesi šia instrukcija, [sukurkite Azure saugyklos paskyrą](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal), sukurkite naują Azure Storage paskyrą.
   **PASTABA**: Įsitikinkite, kad saugyklos paskyros tipas yra „Standard General Purpose V2“.

## 2 veiksmas: sukurkite Foundry IQ (Azure AI Search) paslaugą

1. Prisijunkite prie [Azure portalo](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. Kairėje esančioje naršymo srityje spustelėkite **Kurti išteklių**.
3. Paieškos lauke įveskite „Azure AI Search“ ir pasirinkite **Azure AI Search** iš rezultatų sąrašo.
4. Spustelėkite mygtuką **Kurti** .
5. Skirtuke **Pagrindai** nurodykite šią informaciją:
   - **Prenumerata**: Pasirinkite savo Azure prenumeratą.
   - **Išteklių grupė**: Sukurkite naują išteklių grupę arba pasirinkite esamą.
   - **Ištekliaus pavadinimas**: Įveskite unikalų paieškos paslaugos pavadinimą.
   - **Regionas**: Pasirinkite arčiausiai jūsų naudotojų esantį regioną.
   - **Kainodaros lygis**: Pasirinkite jūsų poreikius atitinkantį kainodaros lygį. Testavimą galite pradėti naudodami nemokamą lygį.
6. Spustelėkite **Peržiūrėti ir kurti**.
7. Peržiūrėkite parametrus ir spustelėkite **Kurti** , kad sukurtumėte paieškos paslaugą.

## 3 veiksmas: pradėkite naudoti Foundry IQ (Azure AI Search)

1. Baigę diegti, Azure portale atverkite savo paieškos paslaugą.
2. Paieškos paslaugos apžvalgos srityje nukopijuokite URL. Jis turėtų atrodyti taip `https://<service-name>.search.windows.net`.
3. **(Rekomenduojama)** Įjunkite prieigą be raktų naudodami Microsoft Entra ID (RBAC) kaip parodyta 4 veiksme toliau — rakto nereikia. Šiame vadove pateikti pavyzdžiai kuria/atnaujina indeksus ir įkelia dokumentus; tam reikia vaidmenų **Search Service Contributor** ir **Search Index Data Contributor** arba, jei naudojamas autentifikavimas raktu, (arba, jei naudojamas autentifikavimas raktu, **pagrindinio administratoriaus rakto** — ne užklausos rakto). Jei negalite naudoti RBAC, atverkite sritį **Parametrai > Raktai** ir nukopijuokite **pagrindinio administratoriaus raktą**.
4. Atlikite veiksmus, nurodytus puslapyje [Trumpasis vadovas](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) , kad sukurtumėte indeksą, įkeltumėte duomenis ir atliktumėte paiešką.

## 4 veiksmas: naudokite Azure AI Search įrankius

Azure AI Search integruojama su įvairiais įrankiais, kurie išplečia paieškos galimybes. Išplėstinei konfigūracijai ir operacijoms galite naudoti Azure CLI, Python SDK, .NET SDK ir kitus įrankius.

### Azure CLI naudojimas

1. Įdiekite Azure CLI vadovaudamiesi instrukcijomis puslapyje [Azure CLI diegimas](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. Prisijunkite prie Azure CLI naudodami komandą:

   ```bash
   az login
   ```
3. **(Rekomenduojama) Įjunkite prieigą be raktų naudodami Microsoft Entra ID (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    Įjungus RBAC, toliau pateikti Python ir .NET SDK pavyzdžiai autentifikuojasi naudodami `DefaultAzureCredential`, kuris naudoja jūsų `az login` sesiją vietinio kūrimo metu — administratoriaus rakto nereikia. Žr. [Prisijungimas prie Azure AI Search naudojant vaidmenis](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Atsarginis variantas) Autentifikavimas raktu** — jei negalite naudoti RBAC, išsaugokite ir administratoriaus raktą:

#### Azure AI Search egzemplioriaus galinį punktą ir API raktą išsaugokite aplinkos kintamuosiuose.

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

### Python SDK naudojimas

1. Įdiekite Azure Cognitive Search kliento biblioteką ir Azure Identity, skirtą Python:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. Norėdami sukurti indeksą ir įkelti dokumentus, naudokite šį Python kodą:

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

### .NET SDK naudojimas

1. Naudodami .NET 10 SDK, vykdykite šią komandą, kad sukurtumėte indeksą ir įkeltumėte dokumentus:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    .NET pavyzdyje naudojama `DefaultAzureCredential`, kuri vietinio kūrimo metu gali naudoti jūsų Azure CLI prisijungimo duomenis iš `az login` vietinio kūrimo metu.

2. Žr. [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) , kur nurodyti fiksuoti paketai, indekso schema, dokumentų įkėlimas ir pasirenkamas autentifikavimas raktu.

Išsamesnės informacijos ieškokite šioje dokumentacijoje:

- [Sukurkite Foundry IQ (Azure AI Search) paslaugą](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Darbo su Foundry IQ pradžia (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Foundry IQ (Azure AI Search) įrankis agentams](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Išvada

Sėkmingai nustatėte Azure AI Search naudodami Azure portalą ir integruotus įrankius. Dabar galite išbandyti pažangesnes Azure AI Search funkcijas ir galimybes, kad patobulintumėte savo paieškos sprendimus.

Jei reikia daugiau pagalbos, apsilankykite [Foundry IQ (Azure AI Search) dokumentacijoje](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->