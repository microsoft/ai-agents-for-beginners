# Foundry IQ (Azure AI Search) sąrankos vadovas

Šiame vadove sukonfigūruojama Azure AI Search tarnyba ir indeksas tiesioginės paieškos pavyzdžiams kurse. Dabartinis produkto pavadinimas yra **Foundry IQ (Azure AI Search)**. Indekso prijungimas kaip valdomo Foundry agento įrankio yra atskira integracija; žr. [Foundry IQ įrankio vadovą](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Būtinosios sąlygos

Prieš pradėdami įsitikinkite, kad turite:

- Azure prenumeratą. Jei neturite Azure prenumeratos, galite susikurti nemokamą paskyrą puslapyje [Nemokama Azure paskyra](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## 1 veiksmas: sukurkite Azure Storage paskyrą

1. Vadovaudamiesi šia instrukcija [Azure saugyklos paskyros kūrimas](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal), sukurkite naują Azure Storage paskyrą.
   **PASTABA**: įsitikinkite, kad Storage paskyros tipas yra „Standard General Purpose V2“.

## 2 veiksmas: sukurkite Foundry IQ (Azure AI Search) tarnybą

1. Prisijunkite prie [Azure portalo](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. Kairiojoje naršymo srityje spustelėkite **Kurti išteklių**.
3. Paieškos lauke įveskite „Azure AI Search“ ir rezultatų sąraše pasirinkite **Azure AI Search**.
4. Spustelėkite mygtuką **Kurti**.
5. Skirtuke **Pagrindai** pateikite šią informaciją:
   - **Prenumerata**: pasirinkite savo Azure prenumeratą.
   - **Išteklių grupė**: sukurkite naują išteklių grupę arba pasirinkite esamą.
   - **Ištekliaus pavadinimas**: įveskite unikalų paieškos tarnybos pavadinimą.
   - **Regionas**: pasirinkite regioną, esantį arčiausiai jūsų naudotojų.
   - **Kainodaros lygis**: pasirinkite jūsų poreikius atitinkantį kainodaros lygį. Testavimą galite pradėti nuo nemokamo lygio.
6. Spustelėkite **Peržiūrėti ir kurti**.
7. Peržiūrėkite parametrus ir spustelėkite **Kurti**, kad sukurtumėte paieškos tarnybą.

## 3 veiksmas: pradėkite naudoti Foundry IQ (Azure AI Search)

1. Baigę diegti, Azure portale pereikite į savo paieškos tarnybą.
2. Paieškos tarnybos apžvalgos srityje nukopijuokite URL. Jis turėtų atrodyti taip: `https://<service-name>.search.windows.net`.
3. **(Rekomenduojama)** Įjunkite prieigą be raktų naudodami Microsoft Entra ID (RBAC), kaip parodyta toliau pateiktame 4 veiksme — rakto nereikia. Šiame vadove pateikti pavyzdžiai kuria ir atnaujina indeksus bei įkelia dokumentus, todėl jiems reikia **Search Service Contributor** ir **Search Index Data Contributor** vaidmenų (arba, naudojant autentifikavimą raktu, **pirminio administratoriaus rakto** — ne užklausų rakto). Jei negalite naudoti RBAC, atidarykite sritį **Parametrai > Raktai** ir nukopijuokite **pirminio administratoriaus raktą**.
4. Vadovaukitės [trumpojo vadovo](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) nurodymais, kad sukurtumėte indeksą, įkeltumėte duomenis ir atliktumėte paiešką.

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

    Įjungus RBAC, toliau pateikti Python ir .NET SDK pavyzdžiai autentifikuojami naudojant `DefaultAzureCredential`, kuris vietinio kūrimo metu naudoja jūsų `az login` seansą — administratoriaus rakto nereikia. Žr. [Prisijungimas prie Azure AI Search naudojant vaidmenis](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Atsarginis variantas) Autentifikavimas raktu** — naudokite tik jei negalite naudoti RBAC; taip pat išsaugokite administratoriaus raktą:

#### Išsaugokite Azure AI Search egzemplioriaus galinį punktą ir API raktą aplinkos kintamuosiuose.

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

1. Įdiekite Azure Cognitive Search klientų biblioteką ir Azure Identity, skirtas Python:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. Naudokite šį Python kodą indeksui sukurti ir dokumentams įkelti:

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

1. Naudodami .NET 10 SDK, vykdykite šią komandą indeksui sukurti ir dokumentams įkelti:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    .NET pavyzdyje naudojamas `DefaultAzureCredential`, kuris vietinio kūrimo metu gali naudoti jūsų prisijungimą prie Azure CLI iš `az login`.

2. Informacijos apie prisegtus paketus, indekso schemą, dokumentų įkėlimą ir pasirenkamą autentifikavimą raktu ieškokite faile [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs).

Išsamesnės informacijos rasite šiuose dokumentuose:

- [Foundry IQ (Azure AI Search) tarnybos kūrimas](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Darbo su Foundry IQ (Azure AI Search) pradžia](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Foundry IQ (Azure AI Search) įrankis agentams](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Išvada

Sėkmingai nustatėte Azure AI Search naudodami Azure portalą ir integruotus įrankius. Dabar galite išbandyti pažangesnes Azure AI Search funkcijas ir galimybes, kad patobulintumėte savo paieškos sprendimus.

Jei reikia papildomos pagalbos, apsilankykite [Foundry IQ (Azure AI Search) dokumentacijoje](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->