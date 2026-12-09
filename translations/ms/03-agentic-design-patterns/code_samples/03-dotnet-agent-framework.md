# 🎨 Corak Reka Bentuk Agen dengan Microsoft Foundry (Responses API) (.NET)

## 📋 Objektif Pembelajaran

Contoh ini menunjukkan corak reka bentuk bertaraf perusahaan untuk membina ejen pintar menggunakan Microsoft Agent Framework dalam .NET dengan integrasi Microsoft Foundry (Responses API). Anda akan mempelajari corak profesional dan pendekatan seni bina yang menjadikan ejen sedia untuk produksi, mudah diselenggara dan boleh diskalakan.

### Corak Reka Bentuk Perusahaan

- 🏭 **Corak Kilang**: Penciptaan ejen piawai dengan suntikan kebergantungan
- 🔧 **Corak Pembina**: Konfigurasi dan persediaan ejen secara lancar
- 🧵 **Corak Selamat Benang**: Pengurusan perbualan serentak
- 📋 **Corak Repositori**: Pengurusan alat dan keupayaan yang tersusun

## 🎯 Manfaat Seni Bina Khusus .NET

### Ciri Perusahaan

- **Penaipan Kuat**: Pengesahan masa kompilasi dan sokongan IntelliSense
- **Suntikan Kebergantungan**: Integrasi kontena DI terbina dalam
- **Pengurusan Konfigurasi**: Corak IConfiguration dan Options
- **Async/Await**: Sokongan pengaturcaraan tak segerak kelas pertama

### Corak Sedia untuk Produksi

- **Integrasi Pengelogan**: Sokongan ILogger dan pengelogan berstruktur
- **Pemeriksaan Kesihatan**: Pemantauan dan diagnostik terbina dalam
- **Pengesahan Konfigurasi**: Penaipan kuat dengan anotasi data
- **Pengendalian Ralat**: Pengurusan pengecualian berstruktur

## 🔧 Seni Bina Teknikal

### Komponen Teras .NET

- **Microsoft.Extensions.AI**: Abstraksi perkhidmatan AI yang disatukan
- **Microsoft.Agents.AI**: Rangka kerja penyelarasan ejen perusahaan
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

- **Kilang Ejen**: Penciptaan ejen berpusat dengan konfigurasi yang konsisten
- **Corak Pembina**: API lancar untuk konfigurasi ejen yang kompleks
- **Corak Tunggal**: Sumber yang dikongsi dan pengurusan konfigurasi
- **Suntikan Kebergantungan**: Gandingan longgar dan kebolehujian

### 2. **Corak Tingkah Laku**

- **Corak Strategi**: Strategi pelaksanaan alat yang boleh saling ditukar
- **Corak Perintah**: Operasi ejen terkapsul dengan buat asal/buat semula
- **Corak Pemerhati**: Pengurusan kitar hayat ejen berpacukan peristiwa
- **Kaedah Templat**: Aliran kerja pelaksanaan ejen yang piawai

### 3. **Corak Struktur**

- **Corak Penyesuai**: Lapisan integrasi Microsoft Foundry (Responses API)
- **Corak Penghias**: Penambahbaikan keupayaan ejen
- **Corak Fasad**: Antara muka interaksi ejen yang dipermudah
- **Corak Proksi**: Pemuatan malas dan caching untuk prestasi

## 📚 Prinsip Reka Bentuk .NET

### Prinsip SOLID

- **Tanggungjawab Tunggal**: Setiap komponen mempunyai satu tujuan yang jelas
- **Terbuka/Tertutup**: Boleh diperluas tanpa pengubahsuaian
- **Penggantian Liskov**: Pelaksanaan alat berasaskan antara muka
- **Pengasingan Antara Muka**: Antara muka yang fokus dan kohesif
- **Penyongsangan Kebergantungan**: Bergantung pada abstraksi, bukan konkrit

### Seni Bina Bersih

- **Lapisan Domain**: Abstraksi teras ejen dan alat
- **Lapisan Aplikasi**: Penyelarasan ejen dan aliran kerja
- **Lapisan Infrastruktur**: Integrasi Microsoft Foundry (Responses API) dan perkhidmatan luaran
- **Lapisan Persembahan**: Interaksi pengguna dan pemformatan respons

## 🔒 Pertimbangan Perusahaan

### Keselamatan

- **Pengurusan Kelayakan**: Pengendalian kunci API yang selamat dengan IConfiguration
- **Pengesahan Input**: Pengesahan penaipan kuat dan anotasi data
- **Pembersihan Output**: Pemprosesan dan penapisan respons yang selamat
- **Pengelogan Audit**: Penjejakan operasi yang menyeluruh

### Prestasi

- **Corak Asinkron**: Operasi I/O tanpa sekatan
- **Pengumpulan Sambungan**: Pengurusan klien HTTP yang cekap
- **Caching**: Caching respons untuk meningkatkan prestasi
- **Pengurusan Sumber**: Corak pelupusan dan pembersihan yang betul

### Kebolehskalaan

- **Keselamatan Benang**: Sokongan pelaksanaan ejen serentak
- **Pengumpulan Sumber**: Penggunaan sumber yang cekap
- **Pengurusan Beban**: Pengendalian had kadar dan tekanan belakang
- **Pemantauan**: Metrik prestasi dan pemeriksaan kesihatan

## 🚀 Penggunaan Produksi

- **Pengurusan Konfigurasi**: Tetapan khusus persekitaran
- **Strategi Pengelogan**: Pengelogan berstruktur dengan ID korelasi
- **Pengendalian Ralat**: Pengendalian pengecualian global dengan pemulihan yang sewajarnya
- **Pemantauan**: Application Insights dan pembilang prestasi
- **Pengujian**: Ujian unit, ujian integrasi dan corak pengujian beban

Bersedia untuk membina ejen pintar bertaraf perusahaan dengan .NET? Mari kita reka seni bina yang teguh! 🏢✨

## 🚀 Bermula

Ejen dalam sampel ini berjalan dalam proses. Ejen tersebut memanggil Responses API projek untuk inferens model; ejen ini bukan versi ejen yang didaftarkan dalam Foundry. Pakej SDK yang dipinkan menandakan beberapa jenis Responses dan alat sebagai eksperimen; contoh ini memilih untuk mengaktifkan diagnostik tersebut secara jelas.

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