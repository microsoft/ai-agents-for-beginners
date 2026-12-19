# 🛠️ Penggunaan Alat Tingkat Lanjut dengan Microsoft Foundry (Responses API) (.NET)

## 📋 Tujuan Pembelajaran

Notebook ini mendemonstrasikan pola integrasi alat tingkat perusahaan menggunakan Microsoft Agent Framework di .NET dengan Microsoft Foundry (Responses API). Anda akan belajar membangun agen canggih dengan beberapa alat khusus, dengan memanfaatkan C#dengan sistem tipe yang kuat dan fitur tingkat perusahaan .NET.

### Kemampuan Alat Tingkat Lanjut yang Akan Anda Kuasai

- 🔧 **Arsitektur Multi-Alat**: Membangun agen dengan beberapa kemampuan khusus
- 🎯 **Eksekusi Alat Bertipe Aman**: Memanfaatkan C#dengan validasi saat kompilasi
- 📊 **Pola Alat untuk Perusahaan**: Desain alat dan penanganan kesalahan yang siap produksi
- 🔗 **Komposisi Alat**: Menggabungkan alat untuk alur kerja bisnis yang kompleks

## 🎯 Keunggulan Arsitektur Alat .NET

### Fitur Alat untuk Perusahaan

- **Validasi Saat Kompilasi**: Sistem tipe kuat memastikan parameter alat sudah benar
- **Injeksi Dependensi**: Integrasi kontainer IoC untuk pengelolaan alat
- **Pola/Asinkron**: Eksekusi alat tanpa pemblokiran dengan pengelolaan sumber daya yang tepat
- **Pencatatan Log Terstruktur**: Integrasi pencatatan log bawaan untuk memantau eksekusi alat

### Pola Siap Produksi

- **Penanganan Pengecualian**: Pengelolaan kesalahan menyeluruh dengan pengecualian bertipe
- **Pengelolaan Sumber Daya**: Pola pelepasan sumber daya dan pengelolaan memori yang tepat
- **Pemantauan Kinerja**: Metrik dan penghitung kinerja bawaan
- **Pengelolaan Konfigurasi**: Konfigurasi bertipe aman dengan validasi

## 🔧 Arsitektur Teknis

### Komponen Inti Alat .NET

- **Microsoft.Extensions.AI**: Lapisan abstraksi alat terpadu
- **Microsoft.Agents.AI**: Orkestrasi alat tingkat perusahaan
- **Microsoft Foundry (Responses API)**: Klien API berkinerja tinggi dengan pengumpulan koneksi

### Alur Eksekusi Alat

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

## 🛠️ Kategori & Pola Alat

### 1. **Alat Pemrosesan Data**

- **Validasi Masukan**: Sistem tipe kuat dengan anotasi data
- **Operasi Transformasi**: Konversi dan pemformatan data bertipe aman
- **Logika Bisnis**: Alat kalkulasi dan analisis khusus domain
- **Pemformatan Keluaran**: Pembuatan respons terstruktur

### 2. **Alat Integrasi** 

- **Konektor API**: Integrasi layanan RESTful dengan HttpClient
- **Alat Basis Data**: Integrasi Entity Framework untuk akses data
- **Operasi Berkas**: Operasi sistem berkas yang aman dengan validasi
- **Layanan Eksternal**: Pola integrasi layanan pihak ketiga

### 3. **Alat Utilitas**

- **Pemrosesan Teks**: Utilitas manipulasi dan pemformatan string
- **Operasi Tanggal/dan Waktu**: perhitungan tanggal yang peka terhadap budaya/dan waktu
- **Alat Matematika**: Kalkulasi presisi dan operasi statistik
- **Alat Validasi**: Validasi aturan bisnis dan verifikasi data

Siap membangun agen tingkat perusahaan dengan kemampuan alat yang andal dan bertipe aman di .NET? Mari rancang solusi berkualitas profesional! 🏢⚡

## 🚀 Memulai

Agen dalam sampel ini berjalan dalam proses. Agen tersebut memanggil Responses API proyek untuk inferensi model; agen ini bukan versi agen terdaftar di Foundry. Paket SDK yang dipatok menandai beberapa tipe Responses dan alat sebagai eksperimental; contoh-contoh ini secara eksplisit mengaktifkan diagnostik tersebut.

### Prasyarat

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) atau yang lebih baru
- Langganan [Azure](https://azure.microsoft.com/free/) dengan proyek Microsoft Foundry dan deployment model yang mendukung Responses
- Azure [CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — masuk dengan `az login`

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

### Kode Contoh

Untuk menjalankan contoh kode,

```bash
# zsh/bash
chmod +x ./04-dotnet-agent-framework.cs
./04-dotnet-agent-framework.cs
```

Atau gunakan dotnet CLI:

```bash
dotnet run ./04-dotnet-agent-framework.cs
```

Lihat [`04-dotnet-agent-framework.cs`](../../../../04-tool-use/code_samples/04-dotnet-agent-framework.cs) untuk kode lengkap.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->