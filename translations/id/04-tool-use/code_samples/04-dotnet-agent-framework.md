# 🛠️ Penggunaan Tool Tingkat Lanjut dengan Microsoft Foundry (Responses API) (.NET)

## 📋 Tujuan Pembelajaran

Notebook ini mendemonstrasikan pola integrasi tool tingkat perusahaan menggunakan Microsoft Agent Framework di .NET dengan Microsoft Foundry (Responses API). Anda akan belajar membangun agen canggih dengan beberapa tool khusus, memanfaatkan sistem tipe C# yang kuat dan fitur .NET untuk perusahaan.

### Kemampuan Tool Tingkat Lanjut yang Akan Anda Kuasai

- 🔧 **Arsitektur Multi-Tool**: Membangun agen dengan berbagai kemampuan khusus
- 🎯 **Eksekusi Tool yang Aman terhadap Tipe**: Memanfaatkan validasi waktu kompilasi C#
- 📊 **Pola Tool untuk Perusahaan**: Desain tool siap produksi dan penanganan kesalahan
- 🔗 **Komposisi Tool**: Menggabungkan tool untuk alur kerja bisnis yang kompleks

## 🎯 Manfaat Arsitektur Tool .NET

### Fitur Tool untuk Perusahaan

- **Validasi Waktu Kompilasi**: Sistem tipe yang kuat memastikan parameter tool sudah benar
- **Injeksi Dependensi**: Integrasi kontainer IoC untuk pengelolaan tool
- **Pola Async/Await**: Eksekusi tool nonblokir dengan pengelolaan sumber daya yang tepat
- **Pencatatan Terstruktur**: Integrasi pencatatan bawaan untuk pemantauan eksekusi tool

### Pola Siap Produksi

- **Penanganan Pengecualian**: Pengelolaan kesalahan menyeluruh dengan pengecualian bertipe
- **Pengelolaan Sumber Daya**: Pola pembuangan dan pengelolaan memori yang tepat
- **Pemantauan Performa**: Metrik dan penghitung performa bawaan
- **Pengelolaan Konfigurasi**: Konfigurasi aman terhadap tipe dengan validasi

## 🔧 Arsitektur Teknis

### Komponen Tool Inti .NET

- **Microsoft.Extensions.AI**: Lapisan abstraksi tool terpadu
- **Microsoft.Agents.AI**: Orkestrasi tool tingkat perusahaan
- **Microsoft Foundry (Responses API)**: Klien API berkinerja tinggi dengan pengumpulan koneksi

### Alur Eksekusi Tool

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

## 🛠️ Kategori & Pola Tool

### 1. **Tool Pemrosesan Data**

- **Validasi Input**: Sistem tipe yang kuat dengan anotasi data
- **Operasi Transformasi**: Konversi dan pemformatan data yang aman terhadap tipe
- **Logika Bisnis**: Tool kalkulasi dan analisis khusus domain
- **Pemformatan Output**: Pembuatan respons terstruktur

### 2. **Tool Integrasi** 

- **Konektor API**: Integrasi layanan RESTful dengan HttpClient
- **Tool Basis Data**: Integrasi Entity Framework untuk akses data
- **Operasi File**: Operasi sistem file yang aman dengan validasi
- **Layanan Eksternal**: Pola integrasi layanan pihak ketiga

### 3. **Tool Utilitas**

- **Pemrosesan Teks**: Utilitas manipulasi dan pemformatan string
- **Operasi Tanggal/Waktu**: Kalkulasi tanggal/waktu yang peka terhadap kultur
- **Tool Matematika**: Kalkulasi presisi dan operasi statistik
- **Tool Validasi**: Validasi aturan bisnis dan verifikasi data

Siap membangun agen tingkat perusahaan dengan kemampuan tool yang andal dan aman terhadap tipe di .NET? Mari rancang beberapa solusi kelas profesional! 🏢⚡

## 🚀 Memulai

Agen dalam sampel ini berjalan dalam proses. Agen memanggil project Responses API untuk inferensi model; agen tersebut bukan versi agen terdaftar di Foundry. Paket SDK yang dipatok menandai beberapa tipe Responses dan tool sebagai eksperimental; contoh-contoh ini secara eksplisit mengaktifkan diagnostik tersebut.

### Prasyarat

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) atau yang lebih baru
- Sebuah [langganan Azure](https://azure.microsoft.com/free/) dengan project Microsoft Foundry dan deployment model yang mendukung Responses
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — masuk dengan `az login`

### Variabel Lingkungan yang Diperlukan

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

### Kode Sampel

Untuk menjalankan contoh kode,

```bash
# zsh/bash
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

Atau menggunakan dotnet CLI:

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

Lihat [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs) untuk kode lengkap.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->