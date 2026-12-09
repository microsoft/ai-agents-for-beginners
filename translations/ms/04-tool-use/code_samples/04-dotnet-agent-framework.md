# 🛠️ Penggunaan Alat Lanjutan dengan Microsoft Foundry (Responses API) (.NET)

## 📋 Objektif Pembelajaran

Buku nota ini menunjukkan corak penyepaduan alat bertaraf perusahaan menggunakan Microsoft Agent Framework dalam .NET dengan Microsoft Foundry (Responses API). Anda akan belajar membina ejen canggih dengan berbilang alat khusus, memanfaatkan penaipan kukuh C# dan ciri perusahaan .NET.

### Keupayaan Alat Lanjutan yang Akan Anda Kuasai

- 🔧 **Seni Bina Berbilang Alat**: Membina ejen dengan berbilang keupayaan khusus
- 🎯 **Pelaksanaan Alat Selamat Jenis**: Memanfaatkan pengesahan masa kompilasi C#
- 📊 **Corak Alat Perusahaan**: Reka bentuk alat sedia pengeluaran dan pengendalian ralat
- 🔗 **Penggabungan Alat**: Menggabungkan alat untuk aliran kerja perniagaan yang kompleks

## 🎯 Kelebihan Seni Bina Alat .NET

### Ciri Alat Perusahaan

- **Pengesahan Masa Kompilasi**: Penaipan kukuh memastikan ketepatan parameter alat
- **Suntikan Kebergantungan**: Penyepaduan bekas IoC untuk pengurusan alat
- **Corak Async/Await**: Pelaksanaan alat tanpa sekatan dengan pengurusan sumber yang betul
- **Pengelogan Berstruktur**: Penyepaduan pengelogan terbina dalam untuk pemantauan pelaksanaan alat

### Corak Sedia Pengeluaran

- **Pengendalian Pengecualian**: Pengurusan ralat menyeluruh dengan pengecualian bertip
- **Pengurusan Sumber**: Corak pelupusan dan pengurusan memori yang betul
- **Pemantauan Prestasi**: Metrik dan pembilang prestasi terbina dalam
- **Pengurusan Konfigurasi**: Konfigurasi selamat jenis dengan pengesahan

## 🔧 Seni Bina Teknikal

### Komponen Teras Alat .NET

- **Microsoft.Extensions.AI**: Lapisan abstraksi alat yang disatukan
- **Microsoft.Agents.AI**: Pengorkestraan alat bertaraf perusahaan
- **Microsoft Foundry (Responses API)**: Klien API berprestasi tinggi dengan pengumpulan sambungan

### Saluran Paip Pelaksanaan Alat

```mermaid
graph LR
    A[User Request] --> B[Agent Analysis]
    B --> C[Tool Selection]
    C --> D[Type Validation]
    B --> E[Parameter Binding]
    E --> F[Tool Execution]
    C --> F
    F --> G[Result Processing]
    D --> G
    G --> H[Response]
```

## 🛠️ Kategori & Corak Alat

### 1. **Alat Pemprosesan Data**

- **Pengesahan Input**: Penaipan kukuh dengan anotasi data
- **Operasi Transformasi**: Penukaran dan pemformatan data yang selamat jenis
- **Logik Perniagaan**: Alat pengiraan dan analisis khusus domain
- **Pemformatan Output**: Penjanaan respons berstruktur

### 2. **Alat Penyepaduan** 

- **Penyambung API**: Penyepaduan perkhidmatan RESTful dengan HttpClient
- **Alat Pangkalan Data**: Penyepaduan Entity Framework untuk akses data
- **Operasi Fail**: Operasi sistem fail yang selamat dengan pengesahan
- **Perkhidmatan Luaran**: Corak penyepaduan perkhidmatan pihak ketiga

### 3. **Alat Utiliti**

- **Pemprosesan Teks**: Utiliti manipulasi dan pemformatan rentetan
- **Operasi Tarikh/Masa**: Pengiraan tarikh/masa yang peka budaya
- **Alat Matematik**: Pengiraan ketepatan tinggi dan operasi statistik
- **Alat Pengesahan**: Pengesahan peraturan perniagaan dan pengesahan data

Bersedia untuk membina ejen bertaraf perusahaan dengan keupayaan alat yang berkuasa dan selamat jenis dalam .NET? Mari reka bentuk beberapa penyelesaian bertaraf profesional! 🏢⚡

## 🚀 Bermula

Ejen dalam sampel ini berjalan dalam proses. Ejen tersebut memanggil API Responses projek untuk inferens model; ia bukan versi ejen berdaftar dalam Foundry. Pakej SDK yang dipinkan menandakan sesetengah jenis Responses dan alat sebagai percubaan; contoh ini memilih untuk mengaktifkan diagnostik tersebut secara jelas.

### Prasyarat

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) atau lebih tinggi
- [Langganan Azure](https://azure.microsoft.com/free/) dengan projek Microsoft Foundry dan penggunaan model yang menyokong Responses
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — log masuk dengan `az login`

### Pemboleh Ubah Persekitaran yang Diperlukan

```bash
# zsh/bash
export AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
export AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

```powershell
# PowerShell
$env:AZURE_AI_PROJECT_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>"
$env:AZURE_AI_MODEL_DEPLOYMENT_NAME = "<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

### Kod Sampel

Untuk menjalankan contoh kod,

```bash
# zsh/bash
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

Atau menggunakan CLI dotnet:

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

Lihat [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs) untuk kod lengkap.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->