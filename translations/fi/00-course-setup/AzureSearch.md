# Foundry IQ (Azure AI Search) Asennusopas

Tässä oppaassa määritetään Azure AI Search -palvelu ja indeksi kurssin suoran haun esimerkkejä varten. Tuotteen nykyinen nimi on **Foundry IQ (Azure AI Search)**. Indeksin yhdistäminen hallitun Foundry-agentin työkaluksi on erillinen integraatio; katso [Foundry IQ -työkaluopas](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Edellytykset

Varmista ennen aloittamista, että sinulla on seuraavat:

- Azure-tilaus. Jos sinulla ei ole Azure-tilausta, voit luoda maksuttoman tilin osoitteessa [Azure Free Account](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## Vaihe 1: Luo Azure Storage -tili

1. Luo uusi Azure Storage -tili noudattamalla ohjetta [Luo Azure Storage -tili](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal).
   **HUOMAUTUS**: Varmista, että Storage Account -tilin tyyppi on Standard General Purpose V2.

## Vaihe 2: Luo Foundry IQ (Azure AI Search) -palvelu

1. Kirjaudu sisään [Azure-portaaliin](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. Napsauta vasemmanpuoleisessa siirtymisruudussa **Luo resurssi**.
3. Kirjoita hakukenttään "Azure AI Search" ja valitse **Azure AI Search** hakutulosten luettelosta.
4. Napsauta painiketta **Luo** .
5. Anna seuraavat tiedot välilehdellä **Perustiedot** :
   - **Tilaus**: Valitse Azure-tilauksesi.
   - **Resurssiryhmä**: Luo uusi resurssiryhmä tai valitse aiemmin luotu.
   - **Resurssin nimi**: Anna hakupalvelulle yksilöllinen nimi.
   - **Alue**: Valitse käyttäjiäsi lähinnä oleva alue.
   - **Hinnoittelutaso**: Valitse tarpeisiisi sopiva hinnoittelutaso. Voit aloittaa maksuttomalla tasolla testausta varten.
6. Napsauta **Tarkista ja luo**.
7. Tarkista asetukset ja napsauta **Luo** luodaksesi hakupalvelun.

## Vaihe 3: Aloita Foundry IQ:n käyttö (Azure AI Search)

1. Kun käyttöönotto on valmis, siirry Azure-portaalissa hakupalveluusi.
2. Kopioi hakupalvelun yleiskuvausruudusta URL-osoite. Sen pitäisi näyttää tältä `https://<service-name>.search.windows.net`.
3. **(Suositus)** Ota käyttöön avaimeton käyttö Microsoft Entra ID:n avulla (RBAC) kuten vaiheessa 4 alla kuvataan — avainta ei tarvita. Tämän oppaan esimerkit luovat/ja päivittävät indeksejä sekä lataavat asiakirjoja, mikä edellyttää rooleja **Search Service Contributor** ja **Search Index Data Contributor** tai (tai avainpohjaisessa todennuksessa **ensisijaista järjestelmänvalvojan avainta** — ei kyselyavainta). Jos et voi käyttää RBAC:tä, avaa vain tällöin **Asetukset > Avaimet** -ruutu ja kopioi **ensisijainen järjestelmänvalvojan avain**.
4. Luo indeksi, lataa tietoja ja suorita haku noudattamalla [pika-aloitusoppaan](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) ohjeita.

## Vaihe 4: Azure AI Search -työkalujen käyttö

Azure AI Search integroituu useisiin työkaluihin, jotka parantavat hakutoimintoja. Voit käyttää Azure CLI:tä, Python SDK:ta, .NET SDK:ta ja muita työkaluja edistyneisiin määrityksiin ja toimintoihin.

### Azure CLI:n käyttö

1. Asenna Azure CLI noudattamalla ohjeita osoitteessa [Asenna Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. Kirjaudu Azure CLI:hin komennolla:

   ```bash
   az login
   ```
3. **(Suositus) Ota käyttöön avaimeton käyttö Microsoft Entra ID:n avulla (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    Kun RBAC on käytössä, alla olevat Python- ja .NET SDK -esimerkit todentavat käyttäjän seuraavalla `DefaultAzureCredential`, joka käyttää `az login` istuntoasi paikallisen kehityksen aikana — järjestelmänvalvojan avainta ei tarvita. Katso [Yhdistä Azure AI Searchiin roolien avulla](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Varavaihtoehto) Avainpohjainen todennus** — tallenna järjestelmänvalvojan avainkin vain, jos et voi käyttää RBAC:tä:

#### Tallenna Azure AI Search -esiintymän päätepiste ja API-avain ympäristömuuttujiin.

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

### Python SDK:n käyttö

1. Asenna Azure Cognitive Search -asiakaskirjasto ja Azure Identity Pythonille:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. Luo indeksi ja lataa asiakirjoja seuraavalla Python-koodilla:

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

### .NET SDK:n käyttö

1. Luo indeksi ja lataa asiakirjoja suorittamalla seuraava komento .NET 10 SDK:lla:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    .NET-esimerkki käyttää `DefaultAzureCredential`, joka voi hyödyntää Azure CLI -kirjautumistasi `az login` paikallisen kehityksen aikana.

2. Katso [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) kiinnitetyt paketit, indeksin rakenteen, asiakirjojen lataamisen ja valinnaisen avainpohjaisen todennuksen.

Tarkempia tietoja on seuraavissa ohjeissa:

- [Luo Foundry IQ:n (Azure AI Search) palvelu](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Aloita Foundry IQ:n (Azure AI Searchin)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Foundry IQ:n (Azure AI Searchin) agenttien työkalun](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Yhteenveto

Olet määrittänyt Azure AI Searchin onnistuneesti Azure-portaalin avulla ja integroinut työkaluja. Voit nyt tutustua Azure AI Searchin edistyneempiin ominaisuuksiin ja toimintoihin hakuratkaisujesi parantamiseksi.

Saat lisäapua osoitteesta [Foundry IQ:n (Azure AI Searchin) dokumentaatio](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->