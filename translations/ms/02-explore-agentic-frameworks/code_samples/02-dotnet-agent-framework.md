# 🔍 Meneroka Microsoft Agent Framework - Ejen Asas (.NET)

## 📋 Objektif Pembelajaran

Contoh ini meneroka konsep asas Microsoft Agent Framework melalui pelaksanaan ejen asas dalam .NET. Anda akan mempelajari corak teras ejen dan memahami cara ejen pintar berfungsi di sebalik tabir menggunakan C# dan ekosistem .NET.

### Perkara yang Akan Anda Temui

- 🏗️ **Seni Bina Ejen**: Memahami struktur asas ejen AI dalam .NET
- 🛠️ **Penyepaduan Alat**: Cara ejen menggunakan fungsi luaran untuk memperluas keupayaan  
- 💬 **Aliran Perbualan**: Mengurus perbualan berbilang giliran dan konteks dengan pengurusan sesi
- 🔧 **Corak Konfigurasi**: Amalan terbaik untuk persediaan dan pengurusan ejen dalam .NET

## 🎯 Konsep Utama yang Dibincangkan

### Prinsip Kerangka Agenik

- **Autonomi**: Cara ejen membuat keputusan secara bebas menggunakan abstraksi AI .NET
- **Reaktiviti**: Memberikan respons kepada perubahan persekitaran dan input pengguna
- **Proaktiviti**: Mengambil inisiatif berdasarkan matlamat dan konteks
- **Keupayaan Sosial**: Berinteraksi melalui bahasa semula jadi dengan sesi ejen

### Komponen Teknikal

- **AIAgent**: Orkestrasi ejen teras dan pengurusan perbualan (.NET)
- **Fungsi Alat**: Memperluas keupayaan ejen dengan kaedah dan# atribut
- **Penyepaduan Microsoft Foundry**: Memanfaatkan model bahasa melalui Responses API Microsoft Foundry
- **Konfigurasi Selamat**: Pengurusan titik akhir berasaskan persekitaran

## 🔧 Tindanan Teknikal

### Teknologi Teras

- Microsoft Agent Framework (.NET)
- Microsoft Foundry (Responses API) penyepaduan
- Corak klien Azure.AI.Projects
- Konfigurasi berasaskan persekitaran daripada persekitaran proses

### Keupayaan Ejen

- Pemahaman dan penjanaan bahasa semula jadi
- Pemanggilan fungsi dan penggunaan alat dengan C# atribut
- Respons yang peka konteks dengan sesi perbualan
- Seni bina yang boleh diperluas dengan corak suntikan kebergantungan

## 📚 Perbandingan Kerangka

Contoh ini menunjukkan pendekatan Microsoft Agent Framework berbanding kerangka agenik yang lain:

| Ciri | Microsoft Agent Framework | Kerangka Lain |
|---------|-------------------------|------------------|
| **Penyepaduan** | Ekosistem Microsoft asli | Keserasian yang berbeza-beza |
| **Kesederhanaan** | API yang kemas dan intuitif | Persediaan yang sering rumit |
| **Kebolehlanjutan** | Penyepaduan alat yang mudah | Bergantung pada kerangka |
| **Sedia untuk Perusahaan** | Dibina untuk pengeluaran | Berbeza-beza mengikut kerangka |

## 🚀 Bermula

Ejen dalam sampel ini berjalan dalam proses. Ejen tersebut memanggil Responses API projek untuk inferens model; ejen tersebut bukan versi ejen berdaftar dalam Foundry. Pakej SDK yang dipinkan menandakan beberapa jenis Responses dan alat sebagai percubaan; contoh-contoh ini memilih untuk mengaktifkan diagnostik tersebut secara jelas.

### Prasyarat

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) atau lebih tinggi
- Langganan [Azure](https://azure.microsoft.com/free/) dengan projek Microsoft Foundry dan penggunaan model yang menyokong Responses
- Azure CLI [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — log masuk dengan `az login`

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
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

Atau menggunakan CLI dotnet:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

Lihat [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) untuk kod lengkap.

## 🎓 Rumusan Utama

1. **Seni Bina Ejen**: Microsoft Agent Framework menyediakan pendekatan yang kemas dan selamat dari segi jenis untuk membina ejen AI dalam .NET
2. **Penyepaduan Alat**: Fungsi yang dihiasi dengan `[Description]` atribut tersedia sebagai alat untuk ejen
3. **Konteks Perbualan**: Pengurusan sesi membolehkan perbualan berbilang giliran dengan kesedaran konteks yang menyeluruh
4. **Pengurusan Konfigurasi**: Pemboleh ubah persekitaran dan pengendalian kelayakan yang selamat mengikuti amalan terbaik .NET
5. **Microsoft Foundry Responses API**: Ejen menggunakan Microsoft Foundry Responses API melalui Azure.AI.Projects SDK

## 🔗 Sumber Tambahan

- [Dokumentasi Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [Microsoft Foundry SDK](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [.NET Single File Apps](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->