# 🎨 Pola Desain Agentik dengan Microsoft Foundry (Responses API) (.NET)

## 📋 Tujuan Pembelajaran

Contoh ini mendemonstrasikan pola desain berstandar perusahaan untuk membangun agen cerdas menggunakan Microsoft Agent Framework di .NET dengan integrasi Microsoft Foundry (Responses API). Anda akan mempelajari pola profesional dan pendekatan arsitektur yang menjadikan agen siap produksi, mudah dipelihara, dan dapat diskalakan.

### Pola Desain Perusahaan

- 🏭 **Pola Factory**: Pembuatan agen terstandar dengan injeksi dependensi
- 🔧 **Pola Builder**: Konfigurasi dan penyiapan agen yang lancar
- 🧵 **Pola Aman untuk Thread**: Pengelolaan percakapan konkuren
- 📋 **Pola Repository**: Pengelolaan alat dan kapabilitas yang terorganisasi

## 🎯 Manfaat Arsitektur Khusus .NET

### Fitur Perusahaan

- **Pengetikan Kuat**: Validasi saat kompilasi dan dukungan IntelliSense
- **Injeksi Dependensi**: Integrasi kontainer DI bawaan
- **Manajemen Konfigurasi**: Pola IConfiguration dan Options
- **Async/Await**: Dukungan pemrograman asinkron kelas satu

### Pola Siap Produksi

- **Integrasi Logging**: Dukungan ILogger dan logging terstruktur
- **Pemeriksaan Kesehatan**: Pemantauan dan diagnostik bawaan
- **Validasi Konfigurasi**: Pengetikan kuat dengan anotasi data
- **Penanganan Kesalahan**: Pengelolaan pengecualian terstruktur

## 🔧 Arsitektur Teknis

### Komponen Inti .NET

- **Microsoft.Extensions.AI**: Abstraksi layanan AI terpadu
- **Microsoft.Agents.AI**: Kerangka kerja orkestrasi agen untuk perusahaan
- **Microsoft Foundry (Responses API)**: Pola klien API berkinerja tinggi
- **Sistem Konfigurasi**: Integrasi appsettings.json dan lingkungan

### Implementasi Pola Desain

```mermaid
graph LR
    A[IServiceCollection] --> B[Agent Builder]
    B --> C[Configuration]
    C --> D[Tool Registry]
    D --> E[AI Agent]
```

## 🏗️ Pola Perusahaan yang Didemonstrasikan

### 1. **Pola Kreasi**

- **Agent Factory**: Pembuatan agen terpusat dengan konfigurasi yang konsisten
- **Pola Builder**: API lancar untuk konfigurasi agen yang kompleks
- **Pola Singleton**: Sumber daya bersama dan manajemen konfigurasi
- **Injeksi Dependensi**: Keterikatan longgar dan kemudahan pengujian

### 2. **Pola Perilaku**

- **Pola Strategy**: Strategi eksekusi alat yang dapat dipertukarkan
- **Pola Command**: Operasi agen yang dienkapsulasi dengan urungkan/ulangi
- **Pola Observer**: Manajemen siklus hidup agen berbasis peristiwa
- **Template Method**: Alur kerja eksekusi agen yang terstandar

### 3. **Pola Struktural**

- **Pola Adapter**: Lapisan integrasi Microsoft Foundry (Responses API)
- **Pola Decorator**: Peningkatan kapabilitas agen
- **Pola Facade**: Antarmuka interaksi agen yang disederhanakan
- **Pola Proxy**: Pemuatan malas dan caching untuk meningkatkan kinerja

## 📚 Prinsip Desain .NET

### Prinsip SOLID

- **Tanggung Jawab Tunggal**: Setiap komponen memiliki satu tujuan yang jelas
- **Terbuka/Tertutup**: Dapat diperluas tanpa modifikasi
- **Substitusi Liskov**: Implementasi alat berbasis antarmuka
- **Segregasi Antarmuka**: Antarmuka yang terfokus dan kohesif
- **Inversi Dependensi**: Bergantung pada abstraksi, bukan implementasi konkret

### Arsitektur Bersih

- **Lapisan Domain**: Abstraksi inti agen dan alat
- **Lapisan Aplikasi**: Orkestrasi dan alur kerja agen
- **Lapisan Infrastruktur**: Integrasi Microsoft Foundry (Responses API) dan layanan eksternal
- **Lapisan Presentasi**: Interaksi pengguna dan pemformatan respons

## 🔒 Pertimbangan Perusahaan

### Keamanan

- **Manajemen Kredensial**: Penanganan kunci API yang aman dengan IConfiguration
- **Validasi Input**: Pengetikan kuat dan validasi anotasi data
- **Sanitasi Output**: Pemrosesan dan pemfilteran respons yang aman
- **Audit Logging**: Pelacakan operasi yang menyeluruh

### Kinerja

- **Pola Asinkron**: Operasi I/O yang tidak memblokir
- **Pengumpulan Koneksi**: Manajemen klien HTTP yang efisien
- **Caching**: Caching respons untuk meningkatkan kinerja
- **Manajemen Sumber Daya**: Pola pembuangan dan pembersihan yang tepat

### Skalabilitas

- **Keamanan Thread**: Dukungan eksekusi agen konkuren
- **Pengumpulan Sumber Daya**: Pemanfaatan sumber daya yang efisien
- **Manajemen Beban**: Pembatasan laju dan penanganan tekanan balik
- **Pemantauan**: Metrik kinerja dan pemeriksaan kesehatan

## 🚀 Penerapan Produksi

- **Manajemen Konfigurasi**: Pengaturan khusus lingkungan
- **Strategi Logging**: Logging terstruktur dengan ID korelasi
- **Penanganan Kesalahan**: Penanganan pengecualian global dengan pemulihan yang tepat
- **Pemantauan**: Application Insights dan penghitung kinerja
- **Pengujian**: Pola pengujian unit, pengujian integrasi, dan pengujian beban

Siap membangun agen cerdas berstandar perusahaan dengan .NET? Mari rancang sesuatu yang tangguh! 🏢✨

## 🚀 Memulai

Agen dalam sampel ini berjalan dalam proses. Agen memanggil Responses API proyek untuk inferensi model; agen ini bukan versi agen terdaftar di Foundry. Paket SDK yang dipatok menandai beberapa tipe Responses dan alat sebagai eksperimental; contoh-contoh ini secara eksplisit mengaktifkan diagnostik tersebut.

### Prasyarat

- [SDK .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) atau lebih tinggi
- [Langganan Azure](https://azure.microsoft.com/free/) dengan proyek Microsoft Foundry dan penerapan model yang mendukung Responses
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

### Kode Contoh

Untuk menjalankan contoh kode,

```bash
# zsh/bash
chmod +x ./03-dotnet-agent-framework.cs
./03-dotnet-agent-framework.cs
```

Atau menggunakan dotnet CLI:

```bash
dotnet run ./03-dotnet-agent-framework.cs
```

Lihat [`03-dotnet-agent-framework.cs`](../../../../03-agentic-design-patterns/code_samples/03-dotnet-agent-framework.cs) untuk kode lengkap.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->