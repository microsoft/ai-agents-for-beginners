# Foundry IQ (Azure AI Search) Vodnik za nastavitev

Ta vodnik konfigurira storitev in indeks Azure AI Search za primere neposrednega iskanja v tečaju. Trenutno ime izdelka je **Foundry IQ (Azure AI Search)**. Povezovanje indeksa kot upravljanega orodja agenta Foundry je ločena integracija; glejte [vodnik za orodje Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Zahteve

Preden začnete, se prepričajte, da imate naslednje:

- Naročnino na Azure. Če je še nimate, lahko brezplačen račun ustvarite na strani [Brezplačni račun Azure](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## 1. korak: Ustvarite račun za shrambo Azure

1. Sledite navodilom [Ustvarjanje računa za shrambo Azure](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal), da ustvarite nov račun za shrambo Azure.
   **OPOMBA**: Prepričajte se, da je vrsta računa za shrambo Standard General Purpose V2.

## 2. korak: Ustvarite Foundry IQ (Azure AI Search) storitev

1. Prijavite se v [portal Azure](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. V levem podoknu za krmarjenje kliknite **Ustvari vir**.
3. V iskalno polje vnesite »Azure AI Search« in izberite **Azure AI Search** na seznamu rezultatov.
4. Kliknite gumb **Ustvari** .
5. Na zavihku **Osnove** vnesite naslednje podatke:
   - **Naročnina**: Izberite svojo naročnino na Azure.
   - **Skupina virov**: Ustvarite novo skupino virov ali izberite obstoječo.
   - **Ime vira**: Vnesite enolično ime za storitev iskanja.
   - **Regija**: Izberite regijo, ki je najbližje vašim uporabnikom.
   - **Cenovna raven**: Izberite cenovno raven, ki ustreza vašim zahtevam. Za preizkušanje lahko začnete z brezplačno ravnjo.
6. Kliknite **Pregled + ustvarjanje**.
7. Preglejte nastavitve in kliknite **Ustvari** , da ustvarite storitev iskanja.

## 3. korak: Začnite uporabljati Foundry IQ (Azure AI Search)

1. Ko je uvedba končana, v portalu Azure odprite svojo storitev iskanja.
2. V podoknu s pregledom storitve iskanja kopirajte URL. Videti bi moral biti takole `https://<service-name>.search.windows.net`.
3. **(Priporočeno)** Omogočite dostop brez ključev z Microsoft Entra ID (RBAC) kot je prikazano v 4. koraku spodaj — ključ ni potreben. Vzorci v tem vodniku ustvarijo/in posodobijo indekse ter naložijo dokumente, za kar potrebujete vlogi **Search Service Contributor** in **Search Index Data Contributor** ali pa za preverjanje pristnosti na podlagi ključa vlogo (oziroma za preverjanje pristnosti na podlagi ključa **primarni skrbniški ključ** — ne poizvedovalnega ključa). Če ne morete uporabljati RBAC, odprite podokno **Nastavitve > Ključi** in kopirajte **primarni skrbniški ključ**.
4. Sledite korakom na strani [Vodnik za hitri začetek](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) , da ustvarite indeks, naložite podatke in izvedete iskanje.

## 4. korak: Uporaba orodij Azure AI Search

Azure AI Search se integrira z različnimi orodji, ki izboljšajo vaše zmogljivosti iskanja. Za napredne konfiguracije in operacije lahko uporabljate Azure CLI, Python SDK, .NET SDK in druga orodja.

### Uporaba Azure CLI

1. Namestite Azure CLI po navodilih na strani [Namestitev Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. Prijavite se v Azure CLI z ukazom:

   ```bash
   az login
   ```
3. **(Priporočeno) Omogočite dostop brez ključev z Microsoft Entra ID (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    Ko je RBAC omogočen, se vzorci za Python in .NET SDK spodaj za preverjanje pristnosti povežejo z `DefaultAzureCredential`, ki med lokalnim razvojem uporablja vašo `az login` sejo — skrbniški ključ ni potreben. Glejte [Povezovanje z Azure AI Search z uporabo vlog](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Nadomestna možnost) Preverjanje pristnosti na podlagi ključa** — samo če ne morete uporabljati RBAC, shranite tudi skrbniški ključ:

#### Shranite končno točko in ključ API za primerek Azure AI Search v spremenljivke okolja.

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

### Uporaba Python SDK

1. Namestite odjemalsko knjižnico Azure Cognitive Search in Azure Identity za Python:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. Z naslednjo kodo Python ustvarite indeks in naložite dokumente:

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

### Uporaba .NET SDK

1. Z ogrodjem .NET 10 SDK zaženite naslednji ukaz, da ustvarite indeks in naložite dokumente:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    Vzorec za .NET uporablja `DefaultAzureCredential`, ki lahko med lokalnim razvojem uporabi vašo prijavo v Azure CLI `az login` .

2. Glejte [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) za zaklenjene različice paketov, shemo indeksa, nalaganje dokumentov in izbirno preverjanje pristnosti na podlagi ključa.

Podrobnejše informacije najdete v naslednji dokumentaciji:

- [Ustvarjanje storitve Foundry IQ (Azure AI Search) storitev](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Začetek uporabe Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Orodje Foundry IQ (Azure AI Search) za agente](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Zaključek

Uspešno ste nastavili Azure AI Search s portalom Azure in integriranimi orodji. Zdaj lahko raziščete naprednejše funkcije in zmogljivosti Azure AI Search ter izboljšate svoje rešitve za iskanje.

Če potrebujete dodatno pomoč, obiščite [dokumentacijo za Foundry IQ (Azure AI Search) dokumentacija](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->