# 🎨 Corak Reka Bentuk Agentik dengan Microsoft Foundry (Responses API) (.NET)

## 📋 Objektif Pembelajaran

Contoh ini menunjukkan corak reka bentuk gred perusahaan untuk membina ejen pintar menggunakan Microsoft Agent Framework dalam .NET dengan (Responses API) Microsoft Foundry. Anda akan mempelajari corak profesional dan pendekatan seni bina yang menjadikan ejen sedia untuk pengeluaran, mudah diselenggara dan boleh diskalakan.

### Corak Reka Bentuk Perusahaan

- 🏭 **Corak Factory**: Penciptaan ejen piawai dengan suntikan kebergantungan
- 🔧 **Corak Builder**: Konfigurasi dan persediaan ejen menggunakan API berantai
- 🧵 **Corak Selamat Benang**: Pengurusan perbualan serentak
- 📋 **Corak Repository**: Pengurusan alat dan keupayaan yang teratur

## 🎯 Manfaat Seni Bina Khusus .NET

### Ciri Perusahaan

- **Penaipan Kuat**: Pengesahan masa kompilasi dan sokongan IntelliSense
- **Suntikan Kebergantungan**: Integrasi bekas DI terbina dalam
- **Pengurusan Konfigurasi**: Corak IConfiguration dan Options
- **Async/Await**: Sokongan pengaturcaraan tak segerak kelas pertama

### Corak Sedia untuk Pengeluaran

- **Integrasi Pengelogan**: Sokongan ILogger dan pengelogan berstruktur
- **Semakan Kesihatan**: Pemantauan dan diagnostik terbina dalam
- **Pengesahan Konfigurasi**: Penaipan kuat dengan anotasi data
- **Pengendalian Ralat**: Pengurusan pengecualian berstruktur

## 🔧 Seni Bina Teknikal

### Komponen Teras .NET

- **Microsoft.Extensions.AI**: Abstraksi perkhidmatan AI bersatu
- **Microsoft.Agents.AI**: Rangka kerja orkestrasi ejen perusahaan
- **Microsoft Foundry (Responses API)**: Corak klien API berprestasi tinggi
- **Sistem Konfigurasi**: appsettings.json dan integrasi persekitaran

### Pelaksanaan Corak Reka Bentuk

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ Corak Perusahaan yang Ditunjukkan

### 1. **Corak Penciptaan**

- **Factory Ejen**: Penciptaan ejen berpusat dengan konfigurasi yang konsisten
- **Corak Builder**: API berantai untuk konfigurasi ejen yang kompleks
- **Corak Singleton**: Sumber dikongsi dan pengurusan konfigurasi
- **Suntikan Kebergantungan**: Gandingan longgar dan kebolehujian

### 2. **Corak Tingkah Laku**

- **Corak Strategy**: Strategi pelaksanaan alat yang boleh saling ditukar
- **Corak Command**: Operasi ejen terkapsul dengan fungsi buat asal/buat semula
- **Corak Observer**: Pengurusan kitar hayat ejen dipacu peristiwa
- **Kaedah Template**: Aliran kerja pelaksanaan ejen piawai

### 3. **Corak Struktur**

- **Corak Adapter**: Microsoft Foundry (Responses API) lapisan integrasi
- **Corak Decorator**: Penambahbaikan keupayaan ejen
- **Corak Facade**: Antara muka interaksi ejen yang dipermudah
- **Corak Proxy**: Pemuatan malas dan caching untuk prestasi

## 📚 Prinsip Reka Bentuk .NET

### Prinsip SOLID

- **Tanggungjawab Tunggal**: Setiap komponen mempunyai satu tujuan yang jelas
- **Terbuka/Tertutup**: Boleh diperluas tanpa pengubahsuaian
- **Penggantian Liskov**: Pelaksanaan alat berasaskan antara muka
- **Pengasingan Antara Muka**: Antara muka yang terfokus dan koheren
- **Penyongsangan Kebergantungan**: Bergantung pada abstraksi, bukan konkrit

### Seni Bina Bersih

- **Lapisan Domain**: Abstraksi teras ejen dan alat
- **Lapisan Aplikasi**: Orkestrasi dan aliran kerja ejen
- **Lapisan Infrastruktur**: Microsoft Foundry (Responses API) integrasi dan perkhidmatan luaran
- **Lapisan Persembahan**: Interaksi pengguna dan pemformatan respons

## 🔒 Pertimbangan Perusahaan

### Keselamatan

- **Pengurusan Kredensial**: Pengendalian kunci API yang selamat dengan IConfiguration
- **Pengesahan Input**: Penaipan kuat dan pengesahan anotasi data
- **Pensanitasian Output**: Pemprosesan dan penapisan respons yang selamat
- **Pengelogan Audit**: Penjejakan operasi yang menyeluruh

### Prestasi

- **Corak Async**: Tidak menyekat I/O operasi
- **Pengumpulan Sambungan**: Pengurusan klien HTTP yang cekap
- **Caching**: Caching respons untuk meningkatkan prestasi
- **Pengurusan Sumber**: Corak pelupusan dan pembersihan yang betul

### Kebolehskalaan

- **Keselamatan Benang**: Sokongan pelaksanaan ejen serentak
- **Pengumpulan Sumber**: Penggunaan sumber yang cekap
- **Pengurusan Beban**: Pengendalian had kadar dan tekanan balik
- **Pemantauan**: Metrik prestasi dan semakan kesihatan

## 🚀 Penggunaan Pengeluaran

- **Pengurusan Konfigurasi**: Tetapan khusus persekitaran
- **Strategi Pengelogan**: Pengelogan berstruktur dengan ID korelasi
- **Pengendalian Ralat**: Pengendalian pengecualian global dengan pemulihan yang betul
- **Pemantauan**: Application Insights dan pembilang prestasi
- **Pengujian**: Ujian unit, ujian integrasi dan corak ujian beban

Bersedia untuk membina ejen pintar gred perusahaan dengan .NET? Mari reka bentuk seni bina yang teguh! 🏢✨

## 🚀 Bermula

Ejen dalam sampel ini berjalan dalam proses. Ejen tersebut memanggil Responses API projek untuk inferens model; ejen ini bukan versi ejen berdaftar dalam Foundry. Pakej SDK yang dipinkan menandakan sesetengah jenis Responses dan alat sebagai eksperimen; contoh-contoh ini memilih masuk kepada diagnostik tersebut secara jelas.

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

### Kod Contoh

Untuk menjalankan contoh kod,

```bash
# zsh/bash
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

Atau menggunakan dotnet CLI:

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

Lihat [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) untuk kod lengkap.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->