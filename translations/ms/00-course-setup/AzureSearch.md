# Foundry IQ (Azure AI Search) Panduan Persediaan

Panduan ini mengkonfigurasikan perkhidmatan dan indeks Azure AI Search untuk contoh carian langsung kursus ini. Nama produk semasa ialah **Foundry IQ (Azure AI Search)**. Menyambungkan indeks sebagai alat ejen Foundry terurus ialah integrasi berasingan; lihat [panduan alat Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Prasyarat

Sebelum bermula, pastikan anda mempunyai perkara berikut:

- Langganan Azure. Jika anda tidak mempunyai langganan Azure, anda boleh membuat akaun percuma di [Akaun Percuma Azure](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## Langkah 1: Cipta Akaun Storan Azure

1. Ikuti arahan ini, [Cipta akaun storan Azure](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal), untuk mencipta Akaun Storan Azure baharu.
   **NOTA**: Pastikan jenis Akaun Storan ialah Standard General Purpose V2.

## Langkah 2: Cipta Foundry IQ (Azure AI Search) perkhidmatan

1. Log masuk ke [portal Azure](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. Dalam anak tetingkap navigasi sebelah kiri, klik **Cipta sumber**.
3. Dalam kotak carian, taip "Azure AI Search" dan pilih **Azure AI Search** daripada senarai hasil.
4. Klik butang **Cipta** .
5. Dalam tab **Asas** , berikan maklumat berikut:
   - **Langganan**: Pilih langganan Azure anda.
   - **Kumpulan sumber**: Cipta kumpulan sumber baharu atau pilih yang sedia ada.
   - **Nama sumber**: Masukkan nama unik untuk perkhidmatan carian anda.
   - **Rantau**: Pilih rantau yang paling hampir dengan pengguna anda.
   - **Peringkat harga**: Pilih peringkat harga yang sesuai dengan keperluan anda. Anda boleh bermula dengan peringkat Percuma untuk pengujian.
6. Klik **Semak + cipta**.
7. Semak tetapan dan klik **Cipta** untuk mencipta perkhidmatan carian.

## Langkah 3: Bermula dengan Foundry IQ (Azure AI Search)

1. Setelah penggunaan selesai, pergi ke perkhidmatan carian anda dalam portal Azure.
2. Dalam anak tetingkap gambaran keseluruhan perkhidmatan carian, salin URL. URL itu sepatutnya kelihatan seperti `https://<service-name>.search.windows.net`.
3. **(Disyorkan)** Dayakan akses tanpa kunci dengan Microsoft Entra ID (RBAC) seperti yang ditunjukkan dalam Langkah 4 di bawah — tiada kunci diperlukan. Sampel dalam panduan ini mencipta/dan mengemas kini indeks serta memuat naik dokumen, yang memerlukan peranan **Search Service Contributor** dan **Search Index Data Contributor** atau, untuk pengesahan berasaskan kunci, peranan (atau, untuk pengesahan berasaskan kunci, **kunci pentadbir utama** — bukan kunci pertanyaan). Hanya jika anda tidak dapat menggunakan RBAC, buka anak tetingkap **Tetapan > Kunci** dan salin **kunci pentadbir utama**.
4. Ikuti langkah dalam halaman [Panduan mula pantas](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) untuk mencipta indeks, memuat naik data dan melakukan carian.

## Langkah 4: Gunakan Alat Azure AI Search

Azure AI Search berintegrasi dengan pelbagai alat untuk meningkatkan keupayaan carian anda. Anda boleh menggunakan Azure CLI, Python SDK, .NET SDK dan alat lain untuk konfigurasi serta operasi lanjutan.

### Menggunakan Azure CLI

1. Pasang Azure CLI dengan mengikuti arahan di [Pasang Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. Log masuk ke Azure CLI menggunakan perintah:

   ```bash
   az login
   ```
3. **(Disyorkan) Dayakan akses tanpa kunci dengan Microsoft Entra ID (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    Apabila RBAC didayakan, sampel Python dan .NET di bawah mengesahkan identiti menggunakan `DefaultAzureCredential`, yang menggunakan `az login` sesi anda semasa pembangunan setempat — tiada kunci pentadbir diperlukan. Lihat [Sambung ke Azure AI Search menggunakan peranan](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Pilihan sandaran) Pengesahan berasaskan kunci** — hanya jika anda tidak dapat menggunakan RBAC, simpan juga kunci pentadbir:

#### Simpan kedua-dua titik akhir dan kunci API untuk tika Azure AI Search dalam pemboleh ubah persekitaran.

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

### Menggunakan Python SDK

1. Pasang pustaka klien Azure Cognitive Search dan Azure Identity untuk Python:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. Gunakan kod Python berikut untuk mencipta indeks dan memuat naik dokumen:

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

### Menggunakan .NET SDK

1. Dengan .NET 10 SDK, jalankan perintah berikut untuk mencipta indeks dan memuat naik dokumen:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    Sampel .NET menggunakan `DefaultAzureCredential`, yang boleh menggunakan log masuk Azure CLI anda daripada `az login` semasa pembangunan setempat.

2. Lihat [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) untuk pakej yang dipinkan, skema indeks, muat naik dokumen dan pengesahan berasaskan kunci pilihan.

Untuk mendapatkan maklumat yang lebih terperinci, rujuk dokumentasi berikut:

- [Cipta perkhidmatan Foundry IQ (Azure AI Search) perkhidmatan](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Bermula dengan Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Alat Foundry IQ (Azure AI Search) untuk ejen](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Kesimpulan

Anda telah berjaya menyediakan Azure AI Search menggunakan portal Azure dan mengintegrasikan alat. Kini anda boleh meneroka ciri dan keupayaan Azure AI Search yang lebih lanjutan untuk meningkatkan penyelesaian carian anda.

Untuk mendapatkan bantuan lanjut, lawati [Foundry IQ (Azure AI Search) dokumentasi](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->