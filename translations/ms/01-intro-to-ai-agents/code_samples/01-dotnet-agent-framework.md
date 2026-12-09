# 🌍 Ejen Perjalanan AI dengan Microsoft Agent Framework (.NET)

## 📋 Gambaran Keseluruhan Senario

Contoh ini menunjukkan cara membina ejen perancangan perjalanan pintar menggunakan Microsoft Agent Framework untuk .NET. Ejen ini boleh menjana jadual perjalanan sehari yang diperibadikan secara automatik untuk destinasi rawak di seluruh dunia.

### Keupayaan Utama:

- 🎲 **Pemilihan Destinasi Rawak**: Menggunakan alat tersuai untuk memilih tempat percutian
- 🗺️ **Perancangan Perjalanan Pintar**: Menghasilkan jadual perjalanan terperinci hari demi hari
- 🔄 **Penstriman Masa Nyata**: Menyokong respons segera dan respons penstriman
- 🛠️ **Penyepaduan Alat Tersuai**: Menunjukkan cara meluaskan keupayaan ejen

## 🔧 Seni Bina Teknikal

### Teknologi Teras

- **Microsoft Agent Framework**: Pelaksanaan .NET terkini untuk pembangunan ejen AI
- **Microsoft Foundry (Responses API)**: Menggunakan Microsoft Foundry Responses API untuk inferens model
- **Azure Identity**: Log masuk yang selamat melalui `AzureCliCredential` (`az login`)
- **Konfigurasi Selamat**: Pengurusan titik akhir berasaskan persekitaran

### Komponen Utama

1. **AIAgent**: Penyelarasan ejen utama yang mengendalikan aliran perbualan
2. **Alat Tersuai**: Fungsi `GetRandomDestination()` yang tersedia untuk ejen
3. **Klien Responses**: Antara muka perbualan berasaskan Microsoft Foundry Responses
4. **Sokongan Penstriman**: Keupayaan menjana respons masa nyata

### Corak Penyepaduan

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 Bermula

Ejen dalam sampel ini berjalan dalam proses. Ejen memanggil API Responses projek untuk inferens model; ejen ini bukan versi ejen berdaftar dalam Foundry. Pakej SDK yang dipinkan menandakan sesetengah jenis Responses dan alat sebagai eksperimental; contoh ini memilih untuk mengaktifkan diagnostik tersebut secara eksplisit.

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
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

Atau menggunakan dotnet CLI:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

Lihat [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) untuk kod lengkap.

## 🎓 Pengajaran Utama

1. **Seni Bina Ejen**: Microsoft Agent Framework menyediakan pendekatan yang kemas dan selamat dari segi jenis untuk membina ejen AI dalam .NET
2. **Penyepaduan Alat**: Fungsi yang dihiasi dengan atribut `[Description]` tersedia sebagai alat untuk ejen
3. **Pengurusan Konfigurasi**: Pemboleh ubah persekitaran dan pengendalian kelayakan yang selamat mengikut amalan terbaik .NET
4. **Microsoft Foundry Responses API**: Ejen menggunakan Microsoft Foundry Responses API melalui SDK Azure.AI.Projects

## 🔗 Sumber Tambahan

- [Dokumentasi Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [SDK Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [Aplikasi Fail Tunggal .NET](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->