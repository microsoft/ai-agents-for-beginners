# Penyiapan Kursus

## Pendahuluan

Pelajaran ini akan membahas cara menjalankan contoh kode dalam kursus ini.

## Bergabung dengan Peserta Lain dan Dapatkan Bantuan

Sebelum mulai mengkloning repo Anda, bergabunglah dengan [kanal Discord AI Agents For Beginners](https://aka.ms/ai-agents/discord) untuk mendapatkan bantuan penyiapan, mengajukan pertanyaan tentang kursus, atau terhubung dengan peserta lain.

## Kloning atau Fork Repo Ini

Untuk memulai, silakan kloning atau fork repositori GitHub. Ini akan membuat versi materi kursus Anda sendiri sehingga Anda dapat menjalankan, menguji, dan menyesuaikan kode!

Anda dapat melakukannya dengan mengeklik tautan untuk <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">melakukan fork repo</a>

Sekarang Anda seharusnya memiliki versi fork kursus ini pada tautan berikut:

![Repo Hasil Fork](../../../translated_images/id/forked-repo.33f27ca1901baa6a.webp)

### Kloning Dangkal (direkomendasikan untuk lokakarya / Codespaces)

  >Repositori lengkap dapat berukuran besar (~3 GB) jika Anda mengunduh seluruh riwayat dan semua file. Jika Anda hanya mengikuti lokakarya atau hanya memerlukan beberapa folder pelajaran, kloning dangkal (atau kloning sparse) mengunduh data jauh lebih sedikit.

#### Kloning dangkal cepat — riwayat minimal, semua file

Ganti `<your-username>` dalam perintah di bawah ini dengan URL fork Anda (atau URL upstream jika Anda mau).

Untuk mengkloning hanya riwayat commit terbaru (unduhan kecil):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Untuk mengkloning branch tertentu:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Kloning parsial (sparse) — blob minimal + hanya folder yang dipilih

Ini menggunakan kloning parsial dan sparse-checkout (memerlukan Git 2.25+ dan disarankan menggunakan Git modern yang mendukung kloning parsial):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Masuk ke folder repo:

```bash
cd ai-agents-for-beginners
```

Kemudian tentukan folder yang Anda inginkan (contoh di bawah menunjukkan dua folder):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Setelah mengkloning dan memverifikasi file, jika Anda hanya memerlukan file dan ingin mengosongkan ruang (tanpa riwayat git), hapus metadata repositori (💀tidak dapat dibatalkan — Anda akan kehilangan semua fungsi Git):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Menggunakan GitHub Codespaces (direkomendasikan untuk menghindari unduhan besar secara lokal)

- Buat Codespace baru untuk repo ini melalui [antarmuka GitHub](https://github.com/codespaces).  

- Di terminal codespace yang baru dibuat, jalankan salah satu perintah kloning dangkal/sparse di atas untuk membawa hanya folder pelajaran yang Anda butuhkan ke ruang kerja Codespace.
- Opsional: setelah mengkloning di dalam Codespaces, hapus .git untuk mendapatkan kembali ruang tambahan (lihat perintah penghapusan di atas).
- Catatan: Jika Anda lebih suka membuka repo langsung di Codespaces (tanpa kloning tambahan), ketahuilah bahwa Codespaces akan membangun lingkungan devcontainer dan mungkin tetap menyediakan lebih dari yang Anda perlukan.

#### Kiat

- Selalu ganti URL kloning dengan URL fork Anda jika ingin mengedit/melakukan commit.
- Jika nanti Anda memerlukan lebih banyak riwayat atau file, Anda dapat mengambilnya atau menyesuaikan sparse-checkout agar menyertakan folder tambahan.

## Menjalankan Kode

Kursus ini menyediakan serangkaian Jupyter Notebook yang dapat Anda jalankan untuk mendapatkan pengalaman langsung membangun AI Agent.

Notebook Foundry menggunakan **Microsoft Agent Framework (MAF)**. `FoundryChatClient` mengirim permintaan ke **Responses API pada proyek Foundry Anda**. Agent dan tool Python-nya berjalan di kernel; pemanggilan `as_agent()` tidak menerbitkan agent yang dihosting.

Petunjuk di bawah ini berlaku untuk notebook `*-python-agent-framework.ipynb` . Contoh Python lainnya, termasuk notebook Azure OpenAI dan model lokal yang terpisah, memiliki prasyarat masing-masing.

## Persyaratan

- Python 3.12+
  - **CATATAN**: Jika Python3.12 belum terinstal, pastikan Anda menginstalnya. Kemudian buat venv menggunakan python3.12 untuk memastikan versi yang benar diinstal dari file requirements.txt.
  
    >Contoh

    Buat direktori venv Python:

    ```bash
    python -m venv venv
    ```

    Kemudian aktifkan lingkungan venv untuk:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: Untuk contoh kode yang menggunakan .NET, pastikan Anda menginstal [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) atau versi yang lebih baru. Kemudian, periksa versi .NET SDK yang terinstal:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Diperlukan untuk autentikasi. Instal dari [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Langganan Azure** — Untuk mengakses Microsoft Foundry dan Microsoft Foundry Agent Service.
- **Proyek Microsoft Foundry** — Proyek dengan model yang telah di-deploy (misalnya, `gpt-5-mini`). Lihat [Langkah 1](#step-1-create-a-microsoft-foundry-project) di bawah.

Kami telah menyertakan file `requirements.txt` di direktori root repositori ini yang berisi semua paket Python yang diperlukan untuk menjalankan contoh kode.

Anda dapat menginstalnya dengan menjalankan perintah berikut di terminal pada direktori root repositori:

```bash
pip install -r requirements.txt
```

Kami menyarankan Anda membuat lingkungan virtual Python untuk menghindari konflik dan masalah.

## Menyiapkan VSCode

Pastikan Anda menggunakan versi Python yang tepat di VSCode.

![gambar](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Menyiapkan Microsoft Foundry dan Microsoft Foundry Agent Service

### Langkah 1: Membuat Proyek Microsoft Foundry

Anda memerlukan **proyek** Microsoft Foundry dengan model yang telah di-deploy untuk menjalankan notebook. Jika sudah memiliki akses ke proyek tersebut, lanjutkan ke Langkah 2. Jika belum, buat proyek di antarmuka Microsoft Foundry saat ini; hub tidak diperlukan.

1. Buka [ai.azure.com](https://ai.azure.com) dan masuk dengan akun Azure Anda.
2. Pilih **Create project** dan ikuti petunjuk untuk membuat proyek Anda.
3. Dalam proyek, buka **Build** → **Models**, pilih model yang didukung dan deploy model tersebut.

### Langkah 2: Mendapatkan Endpoint Proyek dan Nama Deployment Model

Dari proyek Anda di portal Microsoft Foundry:

- **Endpoint Proyek** — Buka halaman **Overview** dan salin URL endpoint.

![String Koneksi Proyek](../../../translated_images/id/project-endpoint.8cf04c9975bbfbf1.webp)

- **Nama Deployment Model** — Buka **Build** → **Models**, pilih model yang telah Anda deploy dan catat nama deployment-nya.

### Langkah 3: Masuk ke Azure dengan `az login`

Jalankan `az login` di terminal **pada mesin atau di Codespace yang menjalankan kernel Jupyter Anda**. Pilih langganan yang berisi proyek dari Langkah 1.

#### Akun Microsoft pribadi

Akun Microsoft pribadi (seperti `@hotmail.com` atau `@outlook.com`) dengan langganan Azure gratis atau bayar sesuai pemakaian dapat menggunakan notebook ini. Anda **tidak** memerlukan akun kantor atau sekolah maupun tenant baru. Langganan Anda sudah dikaitkan dengan tenant Microsoft Entra, yang sering disebut **Default Directory**. Anda tetap memerlukan deployment model dan kuota yang tersedia; pemanggilan model dapat dikenai biaya.

Di portal Azure, beralihlah ke direktori yang berisi langganan Anda dan salin **Microsoft Entra ID → Overview → Tenant ID**. Jika CLI sudah memilih langganan yang tepat, `az account show --query tenantId -o tsv` akan memberikan ID yang sama. Ganti placeholder di bawah ini (termasuk tanda kurung siku):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Mengapa `az login`?** Notebook ini menggunakan `AzureCliCredential` sehingga menggunakan identitas CLI yang Anda pilih, bukan akun lain yang disimpan dalam cache oleh editor Anda. Kunci API model tidak diperlukan. Biasanya Anda **tidak** perlu meneruskan `--scope`: SDK meminta token untuk layanan tersebut. Jika CLI secara eksplisit meminta Anda masuk lagi untuk audiens Foundry, gunakan `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Pertahankan prefiks `https://` .

#### Berikan akses proyek kepada peserta

Untuk menjalankan notebook ini terhadap deployment yang sudah ada, gunakan **Foundry User** (sebelumnya **Azure AI User**) pada **proyek Foundry**, atau izin bidang data yang setara dan diwarisi dari sumber daya induknya. Peran ini mendukung inferensi proyek dan pembuatan agent. Izin untuk melihat atau mengelola sumber daya Azure saja tidak memberikan akses bidang data. Membuat proyek dan melakukan deployment model pada Langkah 1 adalah tugas administratif yang terpisah.

Di bagian **Access control (IAM)**, proyek, periksa akses peserta sebelum menambahkan peran. Jika perlu, mintalah seseorang yang memiliki izin untuk menetapkan peran pada cakupan tersebut (misalnya, **Owner** di sana) untuk menjalankan perintah berikut. Gunakan **ID objek pengguna peserta di tenant proyek**, bukan email, ID tenant, atau ID langganannya. Peserta dapat memperolehnya setelah masuk dengan `az ad signed-in-user show --query id -o tsv`. Salin **ID sumber daya** (yang berakhir dengan `/accounts/<account>/projects/<project>`) Azure lengkap proyek dari properti di portal; itu **bukan** endpoint HTTPS.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Ini adalah ID peran stabil yang direkomendasikan dalam [Microsoft Learn: kontrol akses berbasis peran untuk Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Tunggu beberapa menit hingga penetapan baru berlaku.

### Langkah 4: Membuat File `.env` Anda

Salin file contoh:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

Buka `.env` dan isi dua nilai berikut:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Variabel | Lokasi untuk menemukannya |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Portal Foundry → proyek Anda → halaman **Overview** proyek |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Portal Foundry → **Build** → **Models** → nama deployment model yang telah Anda deploy |
| `AZURE_TENANT_ID` (opsional) | Atur ke ID tenant dari Langkah 3 untuk mengarahkan permintaan token ke direktori proyek. Biarkan tidak diatur untuk menggunakan direktori CLI yang aktif. |

Itu saja untuk sebagian besar pelajaran! Notebook akan melakukan autentikasi secara otomatis melalui sesi `az login` Anda.

### Langkah 5: Menginstal Dependensi Python

```bash
pip install -r requirements.txt
```

Jalankan ini di dalam lingkungan virtual yang Anda buat sebelumnya, lalu pilih lingkungan tersebut sebagai kernel Jupyter notebook.

### Verifikasi penyiapan Anda

- [ ] Jalankan `az account show` di lingkungan kernel. Periksa `tenantId` dan langganan `id` dengan membandingkannya dengan direktori dan langganan yang ditampilkan untuk proyek Foundry di portal Azure.
- [ ] Jalankan `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. Stempel waktu berarti Entra telah menerbitkan token Foundry; kueri tersebut tidak mencetak token itu sendiri. Ini **tidak** menguji izin proyek.
- [ ] Buka sumber daya Foundry dan proyek pada langganan tersebut. Bandingkan **Overview → Project endpoint** dengan `AZURE_AI_PROJECT_ENDPOINT` di `.env`Anda, termasuk nama host akun dan `/api/projects/<project-name>`. Periksa nama deployment di proyek yang sama. URL saja tidak mengidentifikasi langganan atau tenant.
- [ ] Setelah `az login`, `az account set` atau mengedit `.env` , mulai ulang kernel Jupyter, lalu jalankan notebook dari sel pertama. Pemeriksaan awal memeriksa konfigurasi dan perolehan token; eksekusi agent pertama memeriksa akses layanan. Jangan bagikan token atau keluaran akun yang belum disunting saat meminta bantuan.

## Penyiapan Opsional: Foundry IQ (Azure AI Search; Pelajaran 5 dan 16)

Pelajaran 5 dan 16 secara default menggunakan **basis pengetahuan dalam memori** . Pelajaran 5 tidak pernah menghubungi layanan Search. Pelajaran 16 beralih ke indeks yang sudah ada hanya jika **kedua variabel** `AZURE_SEARCH_SERVICE_ENDPOINT` dan `AZURE_SEARCH_API_KEY` diatur. Pelajaran ini hanya melakukan kueri terhadap indeks, jadi gunakan **kunci kueri**, bukan kunci admin. Lihat [prasyarat Pelajaran 16](../16-deploying-scalable-agents/README.md#prerequisites) untuk bidang indeks.

Langkah-langkah RBAC di bawah ini berlaku untuk panduan pembuatan indeks yang terpisah dan kode Anda sendiri. Lewati langkah-langkah tersebut untuk notebook pelajaran; langkah-langkah itu tidak mengaktifkan Search tanpa kunci dalam Pelajaran 16.

1. **Aktifkan akses berbasis peran** pada layanan pencarian Anda:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Tetapkan peran yang diperlukan kepada diri Anda sendiri** (membuat/memuat indeks dan melakukan kueri):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Tambahkan endpoint** ke file `.env` Anda:

| Variabel | Lokasi untuk menemukannya |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Portal Azure → sumber daya **Azure AI Search** Anda → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | Untuk integrasi opsional Pelajaran 16: Portal Azure → layanan pencarian Anda → **Settings** → **Keys** → **Manage query keys** |

> **Mengapa tanpa kunci?** Kunci admin memberikan akses tulis penuh ke layanan pencarian Anda dan dapat bocor melalui file `.env` . Dengan RBAC, identitas `az login` Anda digunakan sebagai gantinya — pola Entra ID tanpa kunci yang sama dengan yang digunakan notebook kursus (melalui `AzureCliCredential` / `DefaultAzureCredential`). Lihat [Menghubungkan ke Azure AI Search menggunakan peran](https://learn.microsoft.com/azure/search/search-security-rbac).

Lihat [panduan penyiapan Azure AI Search](./AzureSearch.md) untuk contoh lengkap pembuatan indeks dalam Python dan .NET.

## Penyiapan Tambahan untuk Notebook yang Memanggil Azure OpenAI Secara Langsung

Varian Azure OpenAI di Pelajaran 2 dan notebook pesan sistem di Pelajaran 6 memanggil **Azure OpenAI** secara langsung, bukan melalui proyek Foundry. Tetapkan variabel berikut hanya untuk sampel yang menggunakannya; variabel tersebut tidak diperlukan untuk `*-python-agent-framework.ipynb`.

| Variabel | Tempat menemukannya |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Portal Azure → sumber daya **Azure OpenAI** Anda → **Keys and Endpoint** → Endpoint (mis. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Nama model yang Anda terapkan (mis. `gpt-5-mini`) yang mendukung Responses API |
| `AZURE_OPENAI_API_KEY` | Opsional — hanya jika Anda menggunakan autentikasi berbasis kunci alih-alih `az login` / ID Entra |

> Responses API menggunakan endpoint stabil `/openai/v1/`, jadi `api-version` tidak diperlukan. Masuk dengan `az login` untuk menggunakan autentikasi ID Entra tanpa kunci.

## Penyedia Alternatif: MiniMax (Kompatibel dengan OpenAI)

[MiniMax](https://platform.minimaxi.com/) menyediakan model berkonteks besar (hingga 204K token) melalui API yang kompatibel dengan OpenAI. Karena `OpenAIChatClient` dari Microsoft Agent Framework berfungsi dengan endpoint apa pun yang kompatibel dengan OpenAI, Anda dapat menggunakan MiniMax sebagai alternatif langsung untuk pelajaran yang menggunakan `OpenAIChatClient`.

Tambahkan variabel berikut ke file `.env` Anda:

| Variabel | Tempat menemukannya |
|----------|-----------------|
| `MINIMAX_API_KEY` | [Platform MiniMax](https://platform.minimaxi.com/) → Kunci API |
| `MINIMAX_BASE_URL` | Gunakan `https://api.minimax.io/v1` (nilai default) |
| `MINIMAX_MODEL_ID` | Nama model yang akan digunakan (mis., `MiniMax-M3`) |

**Contoh model**: `MiniMax-M3` (disarankan), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (respons lebih cepat). Nama dan ketersediaan model dapat berubah seiring waktu, dan akses ke model tertentu mungkin bergantung pada akun Anda.

Sampel kode yang menggunakan `OpenAIChatClient` (mis., alur kerja pemesanan hotel Pelajaran 14) akan secara otomatis mendeteksi dan menggunakan konfigurasi MiniMax Anda jika `MINIMAX_API_KEY` ditetapkan.

## Penyedia Alternatif: Novita AI (Kompatibel dengan OpenAI)

[Novita AI](https://novita.ai/llm-api) menyediakan API yang kompatibel dengan OpenAI untuk LLM sumber terbuka dan mutakhir (DeepSeek, Llama, Qwen, dan lainnya). Karena `OpenAIChatClient` dari Microsoft Agent Framework berfungsi dengan endpoint apa pun yang kompatibel dengan OpenAI, Anda dapat menggunakan Novita AI sebagai alternatif langsung untuk Azure OpenAI atau OpenAI.

Tambahkan variabel berikut ke file `.env` Anda:

| Variabel | Tempat menemukannya |
|----------|-----------------|
| `NOVITA_API_KEY` | [Dasbor Novita AI](https://novita.ai/settings/key-management) → Kunci API |
| `NOVITA_BASE_URL` | Gunakan `https://api.novita.ai/openai/v1` (nilai default) |
| `NOVITA_MODEL_ID` | Nama model yang akan digunakan (mis., `moonshotai/kimi-k3`) |

**Contoh model**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI juga menghosting banyak keluarga model sumber terbuka lainnya (Llama, Qwen, GLM, dan lainnya) — lihat [pustaka model Novita AI](https://novita.ai/llm-api) untuk daftar model yang tersedia saat ini dan ID modelnya.

Sampel saat ini tidak menggunakan variabel `NOVITA_*` secara otomatis. Untuk menggunakan Novita AI, berikan nilai-nilai ini secara eksplisit saat membuat `OpenAIChatClient` dalam sampel yang Anda jalankan.

## Penyedia Alternatif: Foundry Local (Jalankan Model di Perangkat)

[Foundry Local](https://foundrylocal.ai) adalah runtime ringan yang mengunduh, mengelola, dan menyajikan model bahasa **sepenuhnya di mesin Anda sendiri** melalui API yang kompatibel dengan OpenAI — tanpa memerlukan cloud.

Karena `OpenAIChatClient` dari Microsoft Agent Framework berfungsi dengan endpoint apa pun yang kompatibel dengan OpenAI, Foundry Local adalah alternatif lokal langsung untuk Azure OpenAI.

**1. Instal Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Unduh dan jalankan model** (ini juga memulai layanan lokal):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Instal SDK Python** yang digunakan untuk memuat model dan memulai endpoint lokal:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Arahkan Microsoft Agent Framework ke model lokal Anda:**

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from agent_framework.openai import OpenAIChatCompletionClient

# Downloads (if needed) and loads the model, then starts the local OpenAI-compatible web service.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("phi-4-mini")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()

# Foundry Local serves the Chat Completions API, so use the Chat Completions client.
chat_client = OpenAIChatCompletionClient(
    base_url=manager.urls[0].rstrip("/") + "/v1",   # e.g. http://127.0.0.1:<port>/v1
    api_key="not-required",                          # Foundry Local does not check the key
    model=model.id,
)

agent = chat_client.as_agent(
    name="LocalAgent",
    instructions="You are a helpful assistant running fully on-device.",
)
```

> **Catatan:** Foundry Local menyediakan endpoint **Chat Completions** yang kompatibel dengan OpenAI. Gunakan untuk pengembangan lokal dan skenario luring. Untuk rangkaian fitur lengkap **Responses API** (percakapan stateful, dll.), gunakan Azure OpenAI atau proyek Microsoft Foundry.

## Penyiapan Tambahan untuk Pelajaran 8 (Alur Kerja Bing Grounding)

Sampel alur kerja kondisional di Pelajaran 8 menggunakan **Grounding with Bing Search**. Sampel ini memerlukan sumber daya Bing berbayar terpisah yang tersambung ke proyek Foundry Anda, serta penerapan model yang mendukung alat tersebut. Minta administrator proyek untuk menyediakan dan menyambungkan sumber daya ini; pengguna notebook sehari-hari hanya memerlukan izin untuk menggunakan koneksi proyek yang sudah ada. Lihat [Grounding agen dengan alat Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) untuk langkah-langkah penyiapan terkini.

Tetapkan variabel ini di `.env` jika Anda berencana menjalankan sampel:

| Variabel | Tempat menemukannya |
|----------|-----------------|
| `BING_CONNECTION_ID` | Di proyek Foundry Anda, buka **Connections**, pilih koneksi Bing Search, lalu salin ID koneksi proyek lengkapnya. Lihat [panduan penyiapan Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Pemecahan Masalah

### “Autentikasi gagal terhadap tenant” atau kesalahan AADSTS

Periksa direktori proyek, lalu jalankan `az login --tenant "<tenant-id>"` dan pilih kembali langganannya. Jika Anda menetapkan `AZURE_TENANT_ID`, nilainya harus cocok. Selesaikan permintaan MFA atau persetujuan interaktif apa pun. Jika kesalahan masih terjadi, gunakan kode AADSTS spesifik untuk mendiagnosisnya; membuat direktori baru tidak memberikan akses ke proyek yang sudah ada.

### 401 atau 403 PermissionDenied

**401** biasanya berarti layanan tidak menerima token: periksa proses masuk, tenant, endpoint proyek, dan audiens token di [Verifikasi penyiapan Anda](#verify-your-setup). **403** setelah perolehan token berhasil biasanya berarti prinsipal yang masuk tidak memiliki peran **Foundry User** di proyek tersebut. Periksa penetapan efektif, cakupan, dan waktu propagasi sebelum mencoba lagi. Panggilan model Azure OpenAI langsung yang berhasil tidak membuktikan adanya akses ke Foundry Agent Service.

### Terminal berfungsi, tetapi notebook tidak

Di VS Code, gunakan **Select Kernel** untuk memilih lingkungan Python tempat Anda menginstal `requirements.txt`. Jika ragu, periksa `import sys; print(sys.executable)` di notebook. Terminal lokal, kernel jarak jauh, dan Codespace dapat memiliki sesi CLI yang berbeda. Masuk di tempat kernel berjalan, periksa apakah ada variabel shell usang yang menimpa `.env`, mulai ulang kernel, lalu jalankan kembali dari sel pertama. Akun Azure di VS Code mungkin berbeda dari `az account show`; notebook ini memang sengaja menggunakan yang terakhir.

Jika sampel lain menggunakan `DefaultAzureCredential`, [rantai kredensialnya](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) dapat memilih prinsipal layanan yang dikonfigurasi melalui lingkungan, identitas terkelola, atau identitas VS Code yang tersimpan di cache sebelum CLI. Periksa identitas mana yang memiliki peran proyek. Untuk latihan lokal berbasis CLI, gunakan `AzureCliCredential` alih-alih memberikan izin kepada identitas yang tidak dimaksudkan.

### Jendela masuk gagal di Windows atau tidak dapat dibuka dari jarak jauh

Jika terjadi kesalahan Windows Web Account Manager (WAM), coba masuk melalui browser: jalankan `az config set core.enable_broker_on_windows=false`, lalu `az login --tenant "<tenant-id>"`. Atur kembali opsi ke `true` untuk memulihkan WAM. Untuk Codespaces, SSH, atau lingkungan lain tanpa browser, jalankan `az login --tenant "<tenant-id>" --use-device-code` **di terminal jarak jauh** dan ikuti instruksinya. Lihat [masuk interaktif Azure CLI](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### Kesalahan Verifikasi Sertifikat SSL di macOS

Jika Anda menggunakan macOS dan menemukan kesalahan seperti:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Ini adalah masalah yang diketahui pada Python di macOS, ketika sertifikat SSL sistem tidak otomatis dipercaya. Coba solusi berikut secara berurutan:

**Opsi 1: Jalankan skrip Install Certificates Python (disarankan)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Opsi 2: Instal dan gunakan `truststore`**

```bash
pip install truststore
```

Kemudian tambahkan berikut ini di bagian atas notebook atau skrip Anda sebelum melakukan panggilan jaringan:

```python
import truststore
truststore.inject_into_ssl()
```

## Mengalami Kendala?

Jika Anda mengalami masalah saat menjalankan penyiapan ini, bergabunglah dengan <a href="https://discord.gg/kzRShWzttr" target="_blank">Discord Komunitas Azure AI</a> kami atau <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">buat laporan masalah</a>.

## Pelajaran Berikutnya

Kini Anda siap menjalankan kode untuk kursus ini. Selamat belajar lebih banyak tentang dunia Agen AI! 

[Pengantar Agen AI dan Kasus Penggunaan Agen](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->