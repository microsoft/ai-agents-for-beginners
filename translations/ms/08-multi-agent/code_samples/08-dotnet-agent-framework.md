# 🤝 Sistem Aliran Kerja Berbilang Ejen Perusahaan (.NET)

## 📋 Objektif Pembelajaran

Buku nota ini menunjukkan cara membina sistem berbilang ejen bertaraf perusahaan yang canggih menggunakan Microsoft Agent Framework dalam .NET dengan Microsoft Foundry (Responses API). Anda akan belajar menyelaraskan berbilang ejen khusus yang bekerjasama melalui aliran kerja berstruktur, dengan memanfaatkan ciri perusahaan .NET untuk penyelesaian sedia produksi.

**Keupayaan Berbilang Ejen Perusahaan yang Akan Anda Bina:**
- 👥 **Kerjasama Ejen**: Penyelarasan ejen yang selamat dari segi jenis dengan pengesahan pada masa kompilasi
- 🔄 **Orkestrasi Aliran Kerja**: Takrifan aliran kerja deklaratif dengan corak tak segerak .NET
- 🎭 **Pengkhususan Peranan**: Personaliti ejen dan domain kepakaran yang ditaip dengan kukuh
- 🏢 **Integrasi Perusahaan**: Corak sedia produksi dengan pemantauan dan pengendalian ralat

## ⚙️ Prasyarat & Persediaan

Ejen dalam sampel ini berjalan dalam proses. Ejen tersebut memanggil Responses API projek untuk inferens model; ejen tersebut bukan versi ejen berdaftar dalam Foundry. Pakej SDK yang ditetapkan menandakan sesetengah jenis Responses dan alat sebagai eksperimental; contoh-contoh ini memilih untuk menggunakan diagnostik tersebut secara eksplisit.

**Persekitaran Pembangunan:**
- .NET 10 SDK atau lebih tinggi
- Visual Studio dengan sokongan .NET 10 atau VS Code dengan sambungan C#
- Projek Microsoft Foundry dengan penggunaan model yang menyokong Responses; log masuk dengan `az login`

**Pakej NuGet yang Diperlukan:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Konfigurasi persekitaran** (pemboleh ubah shell atau `.env` yang tidak dijejaki):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Contoh Kod

Kod lengkap yang berfungsi untuk pelajaran ini tersedia dalam fail C# yang disertakan: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

Untuk menjalankan sampel:

```bash
# Make the file executable (Linux/macOS)
chmod +x 08-dotnet-agent-framework.cs

# Run the sample
./08-dotnet-agent-framework.cs
```

Atau menggunakan .NET CLI:

```bash
dotnet run 08-dotnet-agent-framework.cs
```

## Perkara yang Ditunjukkan oleh Sampel Ini

Sistem aliran kerja berbilang ejen ini mewujudkan perkhidmatan cadangan perjalanan hotel dengan dua ejen khusus:

1. **Ejen FrontDesk**: Ejen perjalanan yang memberikan cadangan aktiviti dan lokasi
2. **Ejen Concierge**: Menyemak cadangan untuk memastikan pengalaman yang autentik dan bukan untuk pelancong semata-mata

Ejen-ejen ini bekerjasama dalam aliran kerja yang:
- Ejen FrontDesk menerima permintaan perjalanan awal
- Ejen Concierge menyemak dan memperhalus cadangan
- Aliran kerja menstrim respons dalam masa nyata

## Konsep Utama

### Penyelarasan Ejen
Sampel ini menunjukkan penyelarasan ejen yang selamat dari segi jenis menggunakan Microsoft Agent Framework dengan pengesahan pada masa kompilasi.

### Orkestrasi Aliran Kerja
Menggunakan takrifan aliran kerja deklaratif dengan corak tak segerak .NET untuk menghubungkan berbilang ejen dalam satu saluran paip.

### Respons Penstriman
Melaksanakan penstriman respons ejen masa nyata menggunakan enumerasi tak segerak dan seni bina dipacu peristiwa.

### Integrasi Perusahaan
Menunjukkan corak sedia produksi termasuk:
- Konfigurasi pemboleh ubah persekitaran
- Pengurusan kelayakan yang selamat
- Pengendalian ralat
- Pemprosesan peristiwa tak segerak

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->