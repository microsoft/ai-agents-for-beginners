# 🛠️ Penggunaan Alat Lanjutan dengan Microsoft Foundry (Responses API) (.NET)

## 📋 Objektif Pembelajaran

Buku nota ini menunjukkan corak integrasi alat bertaraf perusahaan menggunakan Microsoft Agent Framework dalam .NET dengan Microsoft Foundry (Responses API). Anda akan belajar membina ejen canggih dengan berbilang alat khusus, dengan memanfaatkan C## dengan penaipan kukuh serta ciri perusahaan .NET.

### Keupayaan Alat Lanjutan yang Akan Anda Kuasai

- 🔧 **Seni Bina Berbilang Alat**: Membina ejen dengan pelbagai keupayaan khusus
- 🎯 **Pelaksanaan Alat Selamat Jenis**: Memanfaatkan C## dengan pengesahan masa kompilasi
- 📊 **Corak Alat Perusahaan**: Reka bentuk alat dan pengendalian ralat yang sedia untuk pengeluaran
- 🔗 **Penggubahan Alat**: Menggabungkan alat untuk aliran kerja perniagaan yang kompleks

## 🎯 Kelebihan Seni Bina Alat .NET

### Ciri Alat Perusahaan

- **Pengesahan Masa Kompilasi**: Penaipan kukuh memastikan parameter alat adalah betul
- **Suntikan Kebergantungan**: Integrasi bekas IoC untuk pengurusan alat
- **Corak Asinkron/Await**: Pelaksanaan alat tanpa sekatan dengan pengurusan sumber yang betul
- **Pengelogan Berstruktur**: Integrasi pengelogan terbina dalam untuk pemantauan pelaksanaan alat

### Corak Sedia untuk Pengeluaran

- **Pengendalian Pengecualian**: Pengurusan ralat menyeluruh dengan pengecualian bertip
- **Pengurusan Sumber**: Corak pelupusan dan pengurusan memori yang betul
- **Pemantauan Prestasi**: Metrik dan pembilang prestasi terbina dalam
- **Pengurusan Konfigurasi**: Konfigurasi selamat jenis dengan pengesahan

## 🔧 Seni Bina Teknikal

### Komponen Alat Teras .NET

- **Microsoft.Extensions.AI**: Lapisan abstraksi alat yang disatukan
- **Microsoft.Agents.AI**: Orkestrasi alat bertaraf perusahaan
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

## 🛠️ Kategori dan Corak Alat

### 1. **Alat Pemprosesan Data**

- **Pengesahan Input**: Penaipan kukuh dengan anotasi data
- **Operasi Transformasi**: Penukaran dan pemformatan data yang selamat jenis
- **Logik Perniagaan**: Alat pengiraan dan analisis khusus domain
- **Pemformatan Output**: Penjanaan respons berstruktur

### 2. **Alat Integrasi** 

- **Penyambung API**: Integrasi perkhidmatan RESTful dengan HttpClient
- **Alat Pangkalan Data**: Integrasi Entity Framework untuk capaian data
- **Operasi Fail**: Operasi sistem fail yang selamat dengan pengesahan
- **Perkhidmatan Luaran**: Corak integrasi perkhidmatan pihak ketiga

### 3. **Alat Utiliti**

- **Pemprosesan Teks**: Utiliti manipulasi dan pemformatan rentetan
- **Operasi Tarikh/dan Masa**: Pengiraan tarikh yang peka budaya/dan masa
- **Alat Matematik**: Pengiraan tepat dan operasi statistik
- **Alat Pengesahan**: Pengesahan peraturan perniagaan dan pengesahan data

Bersedia untuk membina ejen bertaraf perusahaan dengan keupayaan alat yang berkuasa dan selamat jenis dalam .NET? Mari kita reka bentuk penyelesaian bertaraf profesional! 🏢⚡

## 🚀 Bermula

Ejen dalam sampel ini berjalan dalam proses. Ejen tersebut memanggil Responses API projek untuk inferens model; ejen tersebut bukan versi ejen berdaftar dalam Foundry. Pakej SDK yang dipinkan menandakan sesetengah jenis Responses dan alat sebagai eksperimen; contoh ini memilih untuk mendayakan diagnostik tersebut secara eksplisit.

### Prasyarat

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) atau lebih baharu
- Langganan [Azure](https://azure.microsoft.com/free/) dengan projek Microsoft Foundry dan penggunaan model yang menyokong Responses
- Azure [CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — log masuk dengan `az login`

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

Atau gunakan CLI dotnet:

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

Lihat [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs) untuk kod lengkap.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->