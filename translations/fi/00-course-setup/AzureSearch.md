# Foundry IQ:n (Azure AI Search) määritysopas

Tässä oppaassa määritetään Azure AI Search -palvelu ja -indeksi kurssin suorahakuesimerkkejä varten. Tuotteen nykyinen nimi on **Foundry IQ (Azure AI Search)**. Indeksin yhdistäminen hallitun Foundry-agentin työkaluksi on erillinen integrointi; katso [Foundry IQ -työkaluopas](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Edellytykset

Varmista ennen aloittamista, että sinulla on seuraavat:

- Azure-tilaus. Jos sinulla ei ole Azure-tilausta, voit luoda ilmaisen tilin täällä: [Azure Free Account](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## Vaihe 1: Luo Azure-tallennustili

1. Luo uusi Azure-tallennustili noudattamalla näitä ohjeita: [Azure-tallennustilin luominen](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal).
   **HUOMAUTUS**: Varmista, että tallennustilin tyyppi on Standard General Purpose V2.

## Vaihe 2: Luo Foundry IQ (Azure AI Search) -palvelu

1. Kirjaudu sisään [Azure-portaaliin](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. Napsauta vasemmanpuoleisessa siirtymisruudussa **Luo resurssi**.
3. Kirjoita hakuruutuun "Azure AI Search" ja valitse tulosluettelosta **Azure AI Search**.
4. Napsauta **Luo**-painiketta.
5. Anna seuraavat tiedot **Perustiedot**-välilehdessä:
   - **Tilaus**: Valitse Azure-tilauksesi.
   - **Resurssiryhmä**: Luo uusi resurssiryhmä tai valitse aiemmin luotu.
   - **Resurssin nimi**: Anna hakupalvelullesi yksilöllinen nimi.
   - **Alue**: Valitse käyttäjiäsi lähinnä oleva alue.
   - **Hinnoittelutaso**: Valitse tarpeisiisi sopiva hinnoittelutaso. Voit aloittaa maksuttomalla tasolla testausta varten.
6. Napsauta **Tarkista ja luo**.
7. Tarkista asetukset ja luo hakupalvelu napsauttamalla **Luo**.

## Vaihe 3: Aloittaminen Foundry IQ:lla (Azure AI Search)

1. Kun käyttöönotto on valmis, siirry hakupalveluusi Azure-portaalissa.
2. Kopioi hakupalvelun yleiskuvausruudussa näkyvä URL-osoite. Sen pitäisi näyttää tältä: `https://<service-name>.search.windows.net`.
3. **(Suositeltava)** Ota käyttöön avaimeton käyttö Microsoft Entra ID:n (RBAC) avulla, kuten alla olevassa vaiheessa 4 näytetään — avainta ei tarvita. Tämän oppaan esimerkit luovat/päivittävät indeksejä ja lataavat asiakirjoja, mikä edellyttää rooleja **Search Service Contributor** ja **Search Index Data Contributor** (tai avainpohjaisessa todennuksessa **ensisijaista järjestelmänvalvojan avainta** — ei kyselyavainta). Jos et voi käyttää RBAC:tä, avaa **Asetukset > Avaimet** -ruutu ja kopioi **ensisijainen järjestelmänvalvojan avain**.
4. Luo indeksi, lataa tietoja ja tee haku noudattamalla [Pika-aloitusopas](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) -sivun ohjeita.

## Vaihe 4: Azure AI Search -työkalujen käyttö

Azure AI Search integroituu useisiin työkaluihin hakutoimintojen parantamiseksi. Voit käyttää Azure CLI:tä, Python SDK:ta, .NET SDK:ta ja muita työkaluja edistyneisiin määrityksiin ja toimintoihin.

### Azure CLI:n käyttäminen

1. Asenna Azure CLI noudattamalla ohjeita sivulla [Azure CLI:n asentaminen](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. Kirjaudu Azure CLI:hin seuraavalla komennolla:

   ```bash
   az login
   ```
3. **(Suositeltava) Ota käyttöön avaimeton käyttö Microsoft Entra ID:n (RBAC) avulla:**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    Kun RBAC on käytössä, alla olevat Python- ja .NET SDK -esimerkit todentavat käyttäen arvoa `DefaultAzureCredential`, joka käyttää paikallisen kehityksen aikana `az login`-istuntoasi — järjestelmänvalvojan avainta ei tarvita. Katso [Yhdistä Azure AI Searchiin roolien avulla](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Varavaihtoehto) Avainpohjainen todennus** — tallenna järjestelmänvalvojan avain myös, jos et voi käyttää RBAC:tä:

#### Azure AI Search -esiintymän päätepisteen ja API-avaimen tallentaminen ympäristömuuttujiin.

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

### Python SDK:n käyttäminen

1. Asenna Azure Cognitive Search -asiakaskirjasto ja Azure Identity for Python:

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

### .NET SDK:n käyttäminen

1. Luo indeksi ja lataa asiakirjoja .NET 10 SDK:lla suorittamalla seuraava komento:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    .NET-esimerkki käyttää arvoa `DefaultAzureCredential`, joka voi käyttää Azure CLI -kirjautumistasi arvosta `az login` paikallisen kehityksen aikana.

2. Katso tiedostosta [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) kiinnitetyt paketit, indeksin skeema, asiakirjojen lataus ja valinnainen avainpohjainen todennus.

Lisätietoja on seuraavissa ohjeissa:

- [Foundry IQ (Azure AI Search) -palvelun luominen](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Aloittaminen Foundry IQ:lla (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Foundry IQ (Azure AI Search) -työkalu agenteille](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Yhteenveto

Azure AI Search on nyt määritetty onnistuneesti Azure-portaalin ja integroitujen työkalujen avulla. Voit nyt tutustua Azure AI Searchin edistyneempiin ominaisuuksiin ja toimintoihin hakuratkaisujesi parantamiseksi.

Jos tarvitset lisäapua, tutustu [Foundry IQ (Azure AI Search) -dokumentaatioon](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->