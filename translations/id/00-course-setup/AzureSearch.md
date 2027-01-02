# Foundry IQ (Azure AI Search) Panduan Penyiapan

Panduan ini mengonfigurasi layanan dan indeks Azure AI Search untuk contoh penelusuran langsung dalam kursus. Nama produk saat ini adalah **Foundry IQ (Azure AI Search)**. Menghubungkan indeks sebagai alat agen Foundry terkelola adalah integrasi terpisah; lihat [panduan alat Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Prasyarat

Sebelum memulai, pastikan Anda memiliki hal-hal berikut:

- Langganan Azure. Jika Anda belum memiliki langganan Azure, Anda dapat membuat akun gratis di [Akun Gratis Azure](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## Langkah 1: Buat Akun Azure Storage

1. Ikuti petunjuk ini, [Buat akun Azure Storage](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal), untuk membuat Akun Azure Storage baru.
   **CATATAN**: Pastikan jenis Akun Storage adalah Standard General Purpose V2.

## Langkah 2: Buat layanan (Azure AI Search) Foundry IQ

1. Masuk ke [portal Azure](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. Di panel navigasi sebelah kiri, klik **Buat sumber daya**.
3. Di kotak pencarian, ketik "Azure AI Search" lalu pilih **Azure AI Search** dari daftar hasil.
4. Klik tombol **Buat** .
5. Pada tab **Dasar** , berikan informasi berikut:
   - **Langganan**: Pilih langganan Azure Anda.
   - **Grup sumber daya**: Buat grup sumber daya baru atau pilih yang sudah ada.
   - **Nama sumber daya**: Masukkan nama unik untuk layanan pencarian Anda.
   - **Wilayah**: Pilih wilayah yang paling dekat dengan pengguna Anda.
   - **Tingkat harga**: Pilih tingkat harga yang sesuai dengan kebutuhan Anda. Anda dapat memulai dengan tingkat Gratis untuk pengujian.
6. Klik **Tinjau + buat**.
7. Tinjau pengaturan, lalu klik **Buat** untuk membuat layanan pencarian.

## Langkah 3: Mulai menggunakan Foundry IQ (Azure AI Search)

1. Setelah penerapan selesai, buka layanan pencarian Anda di portal Azure.
2. Di panel ikhtisar layanan pencarian, salin URL. Formatnya akan terlihat seperti `https://<service-name>.search.windows.net`.
3. **(Direkomendasikan)** Aktifkan akses tanpa kunci dengan Microsoft Entra ID (RBAC) seperti yang ditunjukkan pada Langkah 4 di bawah — tidak diperlukan kunci. Contoh dalam panduan ini membuat/memperbarui indeks dan mengunggah dokumen, yang memerlukan peran **Search Service Contributor** dan **Search Index Data Contributor** atau, untuk autentikasi berbasis kunci, peran (kunci admin utama **— bukan kunci kueri** . Hanya jika Anda tidak dapat menggunakan RBAC, buka panel)Pengaturan **Kunci > dan salin** kunci admin utama **.**.
4. Ikuti langkah-langkah di halaman [Panduan mulai cepat](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) untuk membuat indeks, mengunggah data, dan melakukan pencarian.

## Langkah 4: Gunakan Alat Azure AI Search

Azure AI Search terintegrasi dengan berbagai alat untuk meningkatkan kemampuan pencarian Anda. Anda dapat menggunakan Azure CLI, Python SDK, .NET SDK, dan alat lainnya untuk konfigurasi dan operasi tingkat lanjut.

### Menggunakan Azure CLI

1. Instal Azure CLI dengan mengikuti petunjuk di [Instal Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. Masuk ke Azure CLI menggunakan perintah:

   ```bash
   az login
   ```
3. **(Direkomendasikan) Aktifkan akses tanpa kunci dengan Microsoft Entra ID (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    Dengan RBAC diaktifkan, contoh Python dan .NET SDK di bawah ini melakukan autentikasi dengan `DefaultAzureCredential`, yang menggunakan `az login` sesi Anda selama pengembangan lokal — tidak diperlukan kunci admin. Lihat [Sambungkan ke Azure AI Search menggunakan peran](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Alternatif) Autentikasi berbasis kunci** — hanya jika Anda tidak dapat menggunakan RBAC, simpan juga kunci admin:

#### Simpan endpoint dan kunci API instans Azure AI Search sebagai variabel lingkungan.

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

1. Instal pustaka klien Azure Cognitive Search dan Azure Identity untuk Python:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. Gunakan kode Python berikut untuk membuat indeks dan mengunggah dokumen:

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

1. Dengan .NET 10 SDK, jalankan perintah berikut untuk membuat indeks dan mengunggah dokumen:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    Contoh .NET menggunakan `DefaultAzureCredential`, yang dapat menggunakan proses masuk Azure CLI Anda dari `az login` selama pengembangan lokal.

2. Lihat [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) untuk paket yang dipatok versinya, skema indeks, pengunggahan dokumen, dan autentikasi berbasis kunci opsional.

Untuk informasi yang lebih terperinci, lihat dokumentasi berikut:

- [Buat layanan Foundry IQ (Azure AI Search) layanan](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Mulai menggunakan Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Alat Foundry IQ (Azure AI Search) untuk agen](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Kesimpulan

Anda telah berhasil menyiapkan Azure AI Search menggunakan portal Azure dan mengintegrasikan berbagai alat. Kini Anda dapat menjelajahi fitur dan kemampuan Azure AI Search yang lebih canggih untuk meningkatkan solusi pencarian Anda.

Untuk bantuan lebih lanjut, kunjungi [dokumentasi Foundry IQ (Azure AI Search) .](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->