# 🌍 Agen Perjalanan AI dengan Microsoft Agent Framework (.NET)

## 📋 Ikhtisar Skenario

Contoh ini menunjukkan cara membangun agen perencanaan perjalanan cerdas menggunakan Microsoft Agent Framework untuk .NET. Agen ini dapat secara otomatis membuat rencana perjalanan sehari yang dipersonalisasi untuk destinasi acak di seluruh dunia.

### Kemampuan Utama:

- 🎲 **Pemilihan Destinasi Acak**: Menggunakan alat khusus untuk memilih tempat liburan
- 🗺️ **Perencanaan Perjalanan Cerdas**: Membuat rencana perjalanan terperinci untuk setiap hari
- 🔄 **Streaming Real-Time**: Mendukung respons langsung maupun streaming
- 🛠️ **Integrasi Alat Kustom**: Menunjukkan cara memperluas kemampuan agen

## 🔧 Arsitektur Teknis

### Teknologi Inti

- **Microsoft Agent Framework**: Implementasi .NET terbaru untuk pengembangan agen AI
- **Microsoft Foundry (Responses API)**: Menggunakan Microsoft Foundry Responses API untuk inferensi model
- **Azure Identity**: Masuk dengan aman melalui `AzureCliCredential` (`az login`)
- **Konfigurasi Aman**: Pengelolaan endpoint berbasis lingkungan

### Komponen Utama

1. **AIAgent**: Orkestrator agen utama yang menangani alur percakapan
2. **Alat Kustom**: `GetRandomDestination()` fungsi yang tersedia bagi agen
3. **Klien Responses**: Antarmuka percakapan berbasis Microsoft Foundry Responses
4. **Dukungan Streaming**: Kemampuan menghasilkan respons secara real-time

### Pola Integrasi

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 Memulai

Agen dalam contoh ini berjalan dalam proses. Agen tersebut memanggil Responses API proyek untuk inferensi model; agen tersebut bukan versi agen yang terdaftar di Foundry. Paket SDK yang dikunci versinya menandai beberapa tipe Responses dan alat sebagai eksperimental; contoh-contoh ini secara eksplisit mengaktifkan diagnostik tersebut.

### Prasyarat

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) atau lebih baru
- Sebuah [langganan Azure](https://azure.microsoft.com/free/) dengan proyek Microsoft Foundry dan deployment model yang mendukung Responses
- Gunakan [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — masuk menggunakan `az login`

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
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

Atau menggunakan dotnet CLI:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

Lihat [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) untuk kode lengkapnya.

## 🎓 Poin Utama

1. **Arsitektur Agen**: Microsoft Agent Framework menyediakan pendekatan yang jelas dan aman tipe untuk membangun agen AI di .NET
2. **Integrasi Alat**: Fungsi yang didekorasi dengan `[Description]` atribut tersedia sebagai alat bagi agen
3. **Pengelolaan Konfigurasi**: Variabel lingkungan dan penanganan kredensial yang aman mengikuti praktik terbaik .NET
4. **Microsoft Foundry Responses API**: Agen menggunakan Microsoft Foundry Responses API melalui SDK Azure.AI.Projects

## 🔗 Sumber Daya Tambahan

- [Dokumentasi Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [SDK Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [Aplikasi File Tunggal .NET](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->