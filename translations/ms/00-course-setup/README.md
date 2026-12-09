# Persediaan Kursus

## Pengenalan

Pelajaran ini menerangkan cara menjalankan contoh kod dalam kursus ini.

## Sertai Pelajar Lain dan Dapatkan Bantuan

Sebelum anda mula mengklon repositori anda, sertai [saluran Discord AI Agents For Beginners](https://aka.ms/ai-agents/discord) untuk mendapatkan bantuan persediaan, bertanya tentang kursus atau berhubung dengan pelajar lain.

## Klon atau Fork Repositori Ini

Untuk bermula, sila klon atau fork repositori GitHub ini. Ini akan menghasilkan versi bahan kursus anda sendiri supaya anda boleh menjalankan, menguji dan mengubah suai kod!

Anda boleh melakukannya dengan mengklik pautan untuk <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">fork repositori</a>

Anda kini sepatutnya mempunyai versi fork kursus ini pada pautan berikut:

![Repositori yang Difork](../../../translated_images/ms/forked-repo.33f27ca1901baa6a.webp)

### Klon Cetek (disyorkan untuk bengkel / Codespaces)

  >Repositori penuh mungkin bersaiz besar (~3 GB) apabila anda memuat turun seluruh sejarah dan semua fail. Jika anda hanya menghadiri bengkel atau hanya memerlukan beberapa folder pelajaran, klon cetek (atau klon jarang) memuat turun jauh lebih sedikit data.

#### Klon cetek pantas — sejarah minimum, semua fail

Gantikan `<your-username>` dalam perintah di bawah dengan URL fork anda (atau URL repositori asal jika anda lebih suka).

Untuk mengklon hanya sejarah commit terkini (muat turun kecil):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Untuk mengklon cabang tertentu:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Klon separa (jarang) — blob minimum + hanya folder terpilih

Ini menggunakan klon separa dan sparse-checkout (memerlukan Git 2.25+ dan Git moden dengan sokongan klon separa disyorkan):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Pergi ke folder repositori:

```bash
cd ai-agents-for-beginners
```

Kemudian tentukan folder yang anda mahukan (contoh di bawah menunjukkan dua folder):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Selepas mengklon dan mengesahkan fail, jika anda hanya memerlukan fail dan mahu mengosongkan ruang (tanpa sejarah git), sila padam metadata repositori (💀tidak boleh dipulihkan — anda akan kehilangan semua fungsi Git):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Menggunakan GitHub Codespaces (disyorkan untuk mengelakkan muat turun besar ke komputer setempat)

- Cipta Codespace baharu untuk repositori ini melalui [antara muka GitHub](https://github.com/codespaces).  

- Dalam terminal codespace yang baru dicipta, jalankan salah satu perintah klon cetek/jarang di atas untuk membawa hanya folder pelajaran yang anda perlukan ke ruang kerja Codespace.
- Pilihan: selepas mengklon dalam Codespaces, buang .git untuk mendapatkan semula ruang tambahan (lihat perintah pembuangan di atas).
- Nota: Jika anda lebih suka membuka repositori secara terus dalam Codespaces (tanpa klon tambahan), ketahui bahawa Codespaces akan membina persekitaran devcontainer dan mungkin masih menyediakan lebih daripada yang anda perlukan.

#### Petua

- Sentiasa gantikan URL klon dengan fork anda jika anda mahu mengedit/membuat commit.
- Jika anda memerlukan lebih banyak sejarah atau fail kemudian, anda boleh mengambilnya atau melaraskan sparse-checkout untuk memasukkan folder tambahan.

## Menjalankan Kod

Kursus ini menyediakan satu siri Jupyter Notebook yang boleh anda jalankan untuk mendapatkan pengalaman praktikal membina AI Agent.

Notebook Foundry menggunakan **Microsoft Agent Framework (MAF)**. `FoundryChatClient` menghantar permintaan kepada **Responses API pada projek Foundry anda**. Ejen dan alat Pythonnya berjalan dalam kernel; memanggil `as_agent()` tidak menerbitkan ejen yang dihoskan.

Arahan di bawah terpakai pada notebook `*-python-agent-framework.ipynb` . Contoh Python lain, termasuk notebook Azure OpenAI dan model setempat yang berasingan, mempunyai prasyarat masing-masing.

## Keperluan

- Python 3.12+
  - **NOTA**: Jika Python3.12 belum dipasang, pastikan anda memasangnya. Kemudian cipta venv anda menggunakan python3.12 untuk memastikan versi yang betul dipasang daripada fail requirements.txt.
  
    >Contoh

    Cipta direktori venv Python:

    ```bash
    python -m venv venv
    ```

    Kemudian aktifkan persekitaran venv untuk:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: Untuk contoh kod yang menggunakan .NET, pastikan anda memasang [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) atau versi yang lebih baharu. Kemudian, semak versi .NET SDK yang dipasang:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Diperlukan untuk pengesahan. Pasang daripada [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Langganan Azure** — Untuk akses kepada Microsoft Foundry dan Microsoft Foundry Agent Service.
- **Projek Microsoft Foundry** — Projek dengan model yang telah digunakan (contohnya, `gpt-5-mini`). Lihat [Langkah 1](#step-1-create-a-microsoft-foundry-project) di bawah.

Kami telah menyertakan fail `requirements.txt` dalam direktori akar repositori ini yang mengandungi semua pakej Python yang diperlukan untuk menjalankan contoh kod.

Anda boleh memasangnya dengan menjalankan perintah berikut dalam terminal anda pada direktori akar repositori:

```bash
pip install -r requirements.txt
```

Kami mengesyorkan agar anda mencipta persekitaran maya Python untuk mengelakkan sebarang konflik dan masalah.

## Persediaan VSCode

Pastikan anda menggunakan versi Python yang betul dalam VSCode.

![imej](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Sediakan Microsoft Foundry dan Microsoft Foundry Agent Service

### Langkah 1: Cipta Projek Microsoft Foundry

Anda memerlukan **projek** Microsoft Foundry dengan model yang telah digunakan untuk menjalankan notebook. Jika anda sudah mempunyai akses kepada projek sedemikian, teruskan ke Langkah 2. Jika tidak, cipta projek dalam pengalaman Microsoft Foundry semasa; hab tidak diperlukan.

1. Pergi ke [ai.azure.com](https://ai.azure.com) dan log masuk dengan akaun Azure anda.
2. Pilih **Create project** dan ikuti arahan untuk mencipta projek anda.
3. Dalam projek, pergi ke **Build** → **Models**, pilih model yang disokong dan gunakan model tersebut.

### Langkah 2: Dapatkan Titik Akhir Projek dan Nama Penggunaan Model

Daripada projek anda dalam portal Microsoft Foundry:

- **Titik Akhir Projek** — Pergi ke halaman **Overview** dan salin URL titik akhir.

![Rentetan Sambungan Projek](../../../translated_images/ms/project-endpoint.8cf04c9975bbfbf1.webp)

- **Nama Penggunaan Model** — Pergi ke **Build** → **Models**, pilih model yang telah anda gunakan dan catat nama penggunaannya.

### Langkah 3: Log Masuk ke Azure dengan `az login`

Jalankan `az login` dalam terminal **pada mesin atau dalam Codespace yang menjalankan kernel Jupyter anda**. Pilih langganan yang mengandungi projek daripada Langkah 1.

#### Akaun Microsoft peribadi

Akaun Microsoft peribadi (seperti `@hotmail.com` atau `@outlook.com`) dengan langganan Azure percuma atau bayar mengikut penggunaan boleh menggunakan notebook ini. Anda **tidak** memerlukan akaun kerja atau sekolah ataupun penyewa baharu. Langganan anda sudah dikaitkan dengan penyewa Microsoft Entra, yang sering dipanggil **Default Directory**. Anda masih memerlukan penggunaan model dan kuota yang tersedia; panggilan model mungkin dikenakan caj.

Dalam portal Azure, tukar kepada direktori yang mengandungi langganan anda dan salin **Microsoft Entra ID → Overview → Tenant ID**. Jika CLI sudah memilih langganan yang betul, `az account show --query tenantId -o tsv` memberikan ID yang sama. Gantikan pemegang tempat di bawah (termasuk kurungan sudut):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Mengapa `az login`?** Notebook ini menggunakan `AzureCliCredential` supaya ia menggunakan identiti CLI yang anda pilih, bukan akaun lain yang dicache oleh editor anda. Kunci API model tidak diperlukan. Biasanya anda **tidak** perlu menghantar `--scope`: SDK meminta token untuk perkhidmatan tersebut. Jika CLI secara jelas meminta anda log masuk semula untuk audiens Foundry, gunakan `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Kekalkan awalan `https://` tersebut.

#### Berikan pelajar akses kepada projek

Untuk menjalankan notebook ini dengan penggunaan sedia ada, gunakan **Foundry User** (dahulunya **Azure AI User**) pada **projek Foundry**, atau kebenaran satah data setara yang diwarisi daripada sumber induknya. Peranan ini menyokong inferens projek dan pembinaan ejen. Kebenaran untuk melihat atau mengurus sumber Azure sahaja tidak memberikan akses satah data. Mencipta projek dan menggunakan model dalam Langkah 1 ialah tugas pentadbiran yang berasingan.

Dalam **Access control (IAM)**, projek, semak akses pelajar sebelum menambah peranan. Jika perlu, minta seseorang yang mempunyai kebenaran untuk menetapkan peranan pada skop tersebut (contohnya, **Owner** di situ) untuk menjalankan perintah berikut. Gunakan **ID objek pengguna pelajar dalam penyewa projek**, bukan e-mel, ID penyewa atau ID langganan mereka. Pelajar boleh mendapatkannya selepas log masuk dengan `az ad signed-in-user show --query id -o tsv`. Salin **ID sumber** (yang berakhir dengan `/accounts/<account>/projects/<project>`) Azure penuh projek daripada sifatnya dalam portal; ia **bukan** titik akhir HTTPS.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Ini ialah ID peranan stabil yang disyorkan dalam [Microsoft Learn: kawalan akses berasaskan peranan untuk Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Tunggu beberapa minit untuk penetapan baharu berkuat kuasa.

### Langkah 4: Cipta Fail `.env` Anda

Salin fail contoh:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

Buka `.env` dan isikan dua nilai berikut:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Pemboleh ubah | Tempat mendapatkannya |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Portal Foundry → projek anda → halaman **Overview** tersebut |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Portal Foundry → **Build** → **Models** → nama penggunaan model yang telah anda gunakan |
| `AZURE_TENANT_ID` (pilihan) | Tetapkan kepada ID penyewa daripada Langkah 3 untuk menetapkan permintaan token kepada direktori projek. Biarkan tidak ditetapkan untuk menggunakan direktori CLI yang aktif. |

Itu sahaja untuk kebanyakan pelajaran! Notebook akan membuat pengesahan secara automatik melalui sesi `az login` anda.

### Langkah 5: Pasang Kebergantungan Python

```bash
pip install -r requirements.txt
```

Jalankan ini dalam persekitaran maya yang anda cipta sebelum ini, kemudian pilih persekitaran tersebut sebagai kernel Jupyter notebook.

### Sahkan persediaan anda

- [ ] Jalankan `az account show` dalam persekitaran kernel. Semak `tenantId` dan langganan `id` dengan direktori dan langganan yang dipaparkan untuk projek Foundry dalam portal Azure.
- [ ] Jalankan `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. Cap masa bermaksud Entra telah mengeluarkan token Foundry; pertanyaan ini mengelakkan token itu sendiri daripada dipaparkan. Ini **tidak** menguji kebenaran projek.
- [ ] Buka sumber dan projek Foundry bagi langganan tersebut. Bandingkan **Overview → Project endpoint** dengan `AZURE_AI_PROJECT_ENDPOINT` dalam `.env`anda, termasuk nama hos akaun dan `/api/projects/<project-name>`. Semak nama penggunaan dalam projek yang sama. URL sahaja tidak mengenal pasti langganan atau penyewa.
- [ ] Selepas `az login`, `az account set` atau pengeditan `.env` , mulakan semula kernel Jupyter, kemudian jalankan notebook dari sel pertama. Semakan prapenerbangan memeriksa konfigurasi dan pemerolehan token; pelaksanaan ejen pertama memeriksa akses perkhidmatan. Jangan kongsi token atau output akaun yang belum disunting apabila meminta bantuan.

## Persediaan Pilihan: Foundry IQ (Azure AI Search; Pelajaran 5 dan 16)

Pelajaran 5 dan 16 menggunakan **pangkalan pengetahuan dalam memori** secara lalai. Pelajaran 5 tidak pernah menghubungi perkhidmatan Search. Pelajaran 16 bertukar kepada indeks sedia ada hanya apabila **kedua-dua** `AZURE_SEARCH_SERVICE_ENDPOINT` dan `AZURE_SEARCH_API_KEY` ditetapkan. Ia hanya membuat pertanyaan pada indeks, jadi gunakan **kunci pertanyaan**, bukan kunci pentadbir. Lihat [prasyarat Pelajaran 16](../16-deploying-scalable-agents/README.md#prerequisites) untuk medan indeks.

Langkah RBAC di bawah terpakai pada panduan penciptaan indeks yang berasingan dan kod anda sendiri. Langkau langkah ini untuk notebook pelajaran; langkah ini tidak mendayakan Search tanpa kunci dalam Pelajaran 16.

1. **Dayakan akses berasaskan peranan** pada perkhidmatan carian anda:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Tetapkan peranan yang diperlukan kepada diri anda** (cipta/muatkan indeks dan buat pertanyaan):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Tambahkan titik akhir** pada fail `.env` anda:

| Pemboleh ubah | Tempat mendapatkannya |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Portal Azure → sumber **Azure AI Search** anda → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | Untuk penyepaduan pilihan Pelajaran 16: Portal Azure → perkhidmatan carian anda → **Settings** → **Keys** → **Manage query keys** |

> **Mengapa tanpa kunci?** Kunci pentadbir memberikan akses tulis penuh kepada perkhidmatan carian anda dan boleh bocor melalui fail `.env` . Dengan RBAC, identiti `az login` anda digunakan sebagai ganti — corak Entra ID tanpa kunci yang sama digunakan oleh notebook kursus (melalui `AzureCliCredential` / `DefaultAzureCredential`). Lihat [Sambung ke Azure AI Search menggunakan peranan](https://learn.microsoft.com/azure/search/search-security-rbac).

Lihat [panduan persediaan Azure AI Search](./AzureSearch.md) untuk contoh penuh penciptaan indeks dalam Python dan .NET.

## Persediaan Tambahan untuk Notebook yang Memanggil Azure OpenAI Secara Terus

Varian Azure OpenAI dalam Lesson 2 dan buku nota mesej sistem dalam Lesson 6 memanggil **Azure OpenAI** secara langsung dan bukannya melalui projek Foundry. Tetapkan pemboleh ubah berikut hanya untuk sampel yang menggunakannya; pemboleh ubah ini tidak diperlukan untuk `*-python-agent-framework.ipynb`.

| Pemboleh ubah | Tempat untuk mencarinya |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Portal Azure → sumber **Azure OpenAI** anda → **Keys and Endpoint** → Endpoint (cth. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Nama model yang anda gunakan (cth. `gpt-5-mini`) yang menyokong Responses API |
| `AZURE_OPENAI_API_KEY` | Pilihan — hanya jika anda menggunakan pengesahan berasaskan kunci dan bukannya `az login` / Entra ID |

> Responses API menggunakan endpoint `/openai/v1/` yang stabil, jadi `api-version` tidak diperlukan. Daftar masuk dengan `az login` untuk menggunakan pengesahan Entra ID tanpa kunci.

## Pembekal Alternatif: MiniMax (Serasi dengan OpenAI)

[MiniMax](https://platform.minimaxi.com/) menyediakan model konteks besar (sehingga 204K token) melalui API yang serasi dengan OpenAI. Memandangkan `OpenAIChatClient` Microsoft Agent Framework berfungsi dengan mana-mana endpoint yang serasi dengan OpenAI, anda boleh menggunakan MiniMax sebagai alternatif terus untuk pelajaran yang menggunakan `OpenAIChatClient`.

Tambahkan pemboleh ubah ini pada fail `.env` anda:

| Pemboleh ubah | Tempat untuk mencarinya |
|----------|-----------------|
| `MINIMAX_API_KEY` | [Platform MiniMax](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | Gunakan `https://api.minimax.io/v1` (nilai lalai) |
| `MINIMAX_MODEL_ID` | Nama model yang hendak digunakan (cth., `MiniMax-M3`) |

**Contoh model**: `MiniMax-M3` (disyorkan), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (respons lebih pantas). Nama dan ketersediaan model boleh berubah dari semasa ke semasa, dan akses kepada model tertentu mungkin bergantung pada akaun anda.

Sampel kod yang menggunakan `OpenAIChatClient` (cth., aliran kerja tempahan hotel Lesson 14) akan mengesan dan menggunakan konfigurasi MiniMax anda secara automatik apabila `MINIMAX_API_KEY` ditetapkan.

## Pembekal Alternatif: Novita AI (Serasi dengan OpenAI)

[Novita AI](https://novita.ai/llm-api) menyediakan API yang serasi dengan OpenAI untuk LLM sumber terbuka dan terkemuka (DeepSeek, Llama, Qwen dan banyak lagi). Memandangkan `OpenAIChatClient` Microsoft Agent Framework berfungsi dengan mana-mana endpoint yang serasi dengan OpenAI, anda boleh menggunakan Novita AI sebagai alternatif terus kepada Azure OpenAI atau OpenAI.

Tambahkan pemboleh ubah ini pada fail `.env` anda:

| Pemboleh ubah | Tempat untuk mencarinya |
|----------|-----------------|
| `NOVITA_API_KEY` | [Papan Pemuka Novita AI](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | Gunakan `https://api.novita.ai/openai/v1` (nilai lalai) |
| `NOVITA_MODEL_ID` | Nama model yang hendak digunakan (cth., `moonshotai/kimi-k3`) |

**Contoh model**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI juga mengehoskan banyak keluarga model sumber terbuka yang lain (Llama, Qwen, GLM dan banyak lagi) — semak [pustaka model Novita AI](https://novita.ai/llm-api) untuk senarai model yang tersedia dan ID model terkini.

Sampel semasa tidak menggunakan pemboleh ubah `NOVITA_*` secara automatik. Untuk menggunakan Novita AI, hantarkan nilai ini secara eksplisit apabila membina `OpenAIChatClient` dalam sampel yang anda jalankan.

## Pembekal Alternatif: Foundry Local (Jalankan Model pada Peranti)

[Foundry Local](https://foundrylocal.ai) ialah masa jalan ringan yang memuat turun, mengurus dan menyediakan model bahasa **sepenuhnya pada mesin anda sendiri** melalui API yang serasi dengan OpenAI — tanpa memerlukan awan.

Oleh sebab `OpenAIChatClient` Microsoft Agent Framework berfungsi dengan mana-mana endpoint yang serasi dengan OpenAI, Foundry Local ialah alternatif setempat terus kepada Azure OpenAI.

**1. Pasang Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Muat turun dan jalankan model** (ini juga memulakan perkhidmatan setempat):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Pasang SDK Python** yang digunakan untuk memuatkan model dan memulakan endpoint setempat:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Halakan Microsoft Agent Framework kepada model setempat anda:**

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

> **Nota:** Foundry Local menyediakan endpoint **Chat Completions** yang serasi dengan OpenAI. Gunakannya untuk pembangunan setempat dan senario luar talian. Untuk set ciri **Responses API** yang lengkap (perbualan berkeadaan dan sebagainya), gunakan Azure OpenAI atau projek Microsoft Foundry.

## Persediaan Tambahan untuk Lesson 8 (Aliran Kerja Bing Grounding)

Sampel aliran kerja bersyarat dalam Lesson 8 menggunakan **Grounding dengan Bing Search**. Ia memerlukan sumber Bing berbayar yang berasingan dan disambungkan kepada projek Foundry anda, serta penggunaan model yang menyokong alat tersebut. Minta pentadbir projek menyediakan dan menyambungkan sumber itu; pengguna buku nota harian hanya memerlukan kebenaran untuk menggunakan sambungan projek sedia ada. Lihat [Grounding agents with Bing Search tools](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) untuk langkah persediaan terkini.

Tetapkan pemboleh ubah ini dalam `.env` jika anda merancang untuk menjalankan sampel:

| Pemboleh ubah | Tempat untuk mencarinya |
|----------|-----------------|
| `BING_CONNECTION_ID` | Dalam projek Foundry anda, buka **Connections**, pilih sambungan Bing Search, kemudian salin ID sambungan projek penuhnya. Lihat [panduan persediaan Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Penyelesaian Masalah

### “Pengesahan gagal terhadap penyewa” atau ralat AADSTS

Semak direktori projek, kemudian jalankan `az login --tenant "<tenant-id>"` dan pilih langganannya sekali lagi. Jika anda menetapkan `AZURE_TENANT_ID`, nilainya mestilah sepadan. Lengkapkan sebarang gesaan MFA interaktif atau persetujuan. Jika ralat berterusan, gunakan kod AADSTS khusus untuk mendiagnosisnya; mencipta direktori baharu tidak memberikan akses kepada projek sedia ada.

### 401 atau 403 PermissionDenied

**401** biasanya bermaksud perkhidmatan tidak menerima token: semak daftar masuk, penyewa, endpoint projek dan khalayak token dalam [Sahkan persediaan anda](#verify-your-setup). **403** selepas pemerolehan token yang berjaya biasanya bermaksud prinsipal yang telah mendaftar masuk tidak mempunyai peranan **Foundry User** pada projek itu. Semak penetapan berkuat kuasa, skop dan masa penyebaran sebelum mencuba semula. Panggilan model Azure OpenAI secara langsung yang berjaya tidak membuktikan akses kepada Foundry Agent Service.

### Terminal berfungsi tetapi buku nota tidak

Dalam VS Code, gunakan **Select Kernel** untuk memilih persekitaran Python tempat anda memasang `requirements.txt`. Semak `import sys; print(sys.executable)` dalam buku nota jika tidak pasti. Terminal setempat, kernel jauh dan Codespace masing-masing boleh mempunyai sesi CLI yang berbeza. Daftar masuk di tempat kernel dijalankan, semak sama ada pemboleh ubah shell lama mengatasi `.env`, mulakan semula kernel dan jalankan semula dari sel pertama. Akaun Azure VS Code mungkin berbeza daripada `az account show`; buku nota ini memang menggunakan akaun yang disebut kemudian.

Jika sampel lain menggunakan `DefaultAzureCredential`, [rantaian kelayakannya](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) boleh memilih prinsipal perkhidmatan yang dikonfigurasikan dalam persekitaran, identiti terurus atau identiti VS Code yang dicache sebelum CLI. Semak identiti yang mempunyai peranan projek. Untuk latihan setempat berasaskan CLI, gunakan `AzureCliCredential` dan bukannya memberikan kebenaran kepada identiti yang tidak dimaksudkan.

### Tetingkap daftar masuk gagal pada Windows atau tidak dapat dibuka dari jauh

Jika berlaku ralat Windows Web Account Manager (WAM), cuba daftar masuk melalui pelayar: jalankan `az config set core.enable_broker_on_windows=false`, kemudian `az login --tenant "<tenant-id>"`. Tetapkan pilihan itu kembali kepada `true` untuk memulihkan WAM. Untuk Codespaces, SSH atau persekitaran lain tanpa pelayar, jalankan `az login --tenant "<tenant-id>" --use-device-code` **dalam terminal jauh** dan ikut arahannya. Lihat [daftar masuk Azure CLI interaktif](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### Ralat Pengesahan Sijil SSL pada macOS

Jika anda menggunakan macOS dan menemui ralat seperti:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Ini ialah isu yang diketahui dengan Python pada macOS, apabila sijil SSL sistem tidak dipercayai secara automatik. Cuba penyelesaian berikut mengikut turutan:

**Pilihan 1: Jalankan skrip Install Certificates Python (disyorkan)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Pilihan 2: Pasang dan gunakan `truststore`**

```bash
pip install truststore
```

Kemudian tambahkan yang berikut di bahagian atas buku nota atau skrip anda sebelum membuat sebarang panggilan rangkaian:

```python
import truststore
truststore.inject_into_ssl()
```

## Menghadapi Masalah?

Jika anda menghadapi sebarang masalah semasa menjalankan persediaan ini, sertai <a href="https://discord.gg/kzRShWzttr" target="_blank">Discord Komuniti Azure AI</a> kami atau <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">buat isu</a>.

## Pelajaran Seterusnya

Anda kini bersedia untuk menjalankan kod bagi kursus ini. Selamat belajar lebih lanjut tentang dunia Ejen AI!

[Pengenalan kepada Ejen AI dan Kes Penggunaan Ejen](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->