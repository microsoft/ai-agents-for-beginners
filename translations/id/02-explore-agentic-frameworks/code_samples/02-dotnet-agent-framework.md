# 🔍 Menjelajahi Microsoft Agent Framework - Agen Dasar (.NET)

## 📋 Tujuan Pembelajaran

Contoh ini mengeksplorasi konsep-konsep dasar Microsoft Agent Framework melalui implementasi agen dasar di .NET. Anda akan mempelajari pola-pola inti agen cerdas dan memahami cara kerja agen cerdas di balik layar menggunakan C# dan ekosistem .NET.

### Hal yang Akan Anda Temukan

- 🏗️ **Arsitektur Agen**: Memahami struktur dasar agen AI di .NET
- 🛠️ **Integrasi Alat**: Cara agen menggunakan fungsi eksternal untuk memperluas kemampuan  
- 💬 **Alur Percakapan**: Mengelola percakapan multi-giliran dan konteks dengan manajemen sesi
- 🔧 **Pola Konfigurasi**: Praktik terbaik untuk penyiapan dan pengelolaan agen di .NET

## 🎯 Konsep Utama yang Dibahas

### Prinsip Kerangka Kerja Agen Cerdas

- **Otonomi**: Cara agen membuat keputusan secara mandiri menggunakan abstraksi AI .NET
- **Reaktivitas**: Merespons perubahan lingkungan dan masukan pengguna
- **Proaktivitas**: Mengambil inisiatif berdasarkan tujuan dan konteks
- **Kemampuan Sosial**: Berinteraksi melalui bahasa alami dengan sesi agen

### Komponen Teknis

- **AIAgent**: Orkestrasi agen inti dan pengelolaan percakapan (.NET)
- **Fungsi Alat**: Memperluas kemampuan agen dengan metode dan atribut C#
- **Integrasi Microsoft Foundry**: Memanfaatkan model bahasa melalui Responses API Microsoft Foundry
- **Konfigurasi Aman**: Pengelolaan endpoint berbasis lingkungan

## 🔧 Tumpukan Teknologi

### Teknologi Inti

- Microsoft Agent Framework (.NET)
- Integrasi Microsoft Foundry (Responses API)
- Pola klien Azure.AI.Projects
- Konfigurasi berbasis lingkungan dari lingkungan proses

### Kemampuan Agen

- Pemahaman dan pembuatan bahasa alami
- Pemanggilan fungsi dan penggunaan alat dengan atribut C#
- Respons yang peka konteks dengan sesi percakapan
- Arsitektur yang dapat diperluas dengan pola injeksi dependensi

## 📚 Perbandingan Kerangka Kerja

Contoh ini menunjukkan pendekatan Microsoft Agent Framework dibandingkan dengan kerangka kerja agen cerdas lainnya:

| Fitur | Microsoft Agent Framework | Kerangka Kerja Lain |
|---------|-------------------------|------------------|
| **Integrasi** | Ekosistem Microsoft bawaan | Kompatibilitas beragam |
| **Kesederhanaan** | API yang bersih dan intuitif | Penyiapan sering kali rumit |
| **Ekstensibilitas** | Integrasi alat yang mudah | Bergantung pada kerangka kerja |
| **Siap untuk Perusahaan** | Dibuat untuk produksi | Bervariasi menurut kerangka kerja |

## 🚀 Memulai

Agen dalam sampel ini berjalan dalam proses. Agen tersebut memanggil Responses API proyek untuk inferensi model; agen tersebut bukan versi agen terdaftar di Foundry. Paket SDK yang versinya dikunci menandai beberapa tipe Responses dan alat sebagai eksperimental; contoh-contoh ini secara eksplisit ikut serta dalam diagnostik tersebut.

### Prasyarat

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) atau yang lebih baru
- [Langganan Azure](https://azure.microsoft.com/free/) dengan proyek Microsoft Foundry dan deployment model yang mendukung Responses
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
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

Atau menggunakan dotnet CLI:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

Lihat [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) untuk kode lengkapnya.

## 🎓 Poin Utama

1. **Arsitektur Agen**: Microsoft Agent Framework menyediakan pendekatan yang bersih dan aman dari segi tipe untuk membangun agen AI di .NET
2. **Integrasi Alat**: Fungsi yang diberi dekorasi atribut `[Description]` tersedia sebagai alat bagi agen
3. **Konteks Percakapan**: Manajemen sesi memungkinkan percakapan multi-giliran dengan kesadaran konteks penuh
4. **Manajemen Konfigurasi**: Variabel lingkungan dan penanganan kredensial yang aman mengikuti praktik terbaik .NET
5. **Microsoft Foundry Responses API**: Agen menggunakan Microsoft Foundry Responses API melalui SDK Azure.AI.Projects

## 🔗 Sumber Daya Tambahan

- [Dokumentasi Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [SDK Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [Aplikasi Satu File .NET](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->