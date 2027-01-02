# 🤝 Sistem Alur Kerja Multi-Agen untuk Perusahaan (.NET)

## 📋 Tujuan Pembelajaran

Notebook ini menunjukkan cara membangun sistem multi-agen tingkat perusahaan yang canggih menggunakan Microsoft Agent Framework di .NET dengan Microsoft Foundry (Responses API). Anda akan mempelajari cara mengorkestrasi beberapa agen khusus yang bekerja sama melalui alur kerja terstruktur, dengan memanfaatkan fitur .NET untuk perusahaan demi solusi siap produksi.

**Kemampuan Multi-Agen untuk Perusahaan yang Akan Anda Bangun:**
- 👥 **Kolaborasi Agen**: Koordinasi agen yang aman dari segi tipe dengan validasi saat kompilasi
- 🔄 **Orkestrasi Alur Kerja**: Definisi alur kerja deklaratif dengan pola asinkron .NET
- 🎭 **Spesialisasi Peran**: Kepribadian agen dan bidang keahlian dengan tipe yang kuat
- 🏢 **Integrasi Perusahaan**: Pola siap produksi dengan pemantauan dan penanganan kesalahan

## ⚙️ Prasyarat & Penyiapan

Agen dalam sampel ini berjalan di dalam proses. Agen tersebut memanggil Responses API proyek untuk inferensi model; agen tersebut bukan versi agen yang terdaftar di Foundry. Paket SDK yang dipatok menandai beberapa tipe Responses dan alat sebagai eksperimental; contoh-contoh ini secara eksplisit mengaktifkan diagnostik tersebut.

**Lingkungan Pengembangan:**
- SDK .NET 10 atau yang lebih baru
- Visual Studio dengan dukungan .NET 10 atau VS Code dengan C# ekstensi
- Proyek Microsoft Foundry dengan deployment model yang mendukung Responses; masuk dengan `az login`

**Paket NuGet yang Diperlukan:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Konfigurasi lingkungan** (variabel shell atau file yang tidak dilacak `.env`):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Contoh Kode

Kode lengkap yang berfungsi untuk pelajaran ini tersedia di file C# file: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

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

## Yang Ditunjukkan Sampel Ini

Sistem alur kerja multi-agen ini membuat layanan rekomendasi perjalanan hotel dengan dua agen khusus:

1. **Agen FrontDesk**: Agen perjalanan yang memberikan rekomendasi aktivitas dan lokasi
2. **Agen Concierge**: Meninjau rekomendasi untuk memastikan pengalaman yang autentik dan tidak terlalu turistik

Para agen bekerja sama dalam alur kerja dengan cara berikut:
- Agen FrontDesk menerima permintaan perjalanan awal
- Agen Concierge meninjau dan menyempurnakan rekomendasi
- Alur kerja mengalirkan respons secara waktu nyata

## Konsep Utama

### Koordinasi Agen
Sampel ini menunjukkan koordinasi agen yang aman dari segi tipe menggunakan Microsoft Agent Framework dengan validasi saat kompilasi.

### Orkestrasi Alur Kerja
Menggunakan definisi alur kerja deklaratif dengan pola asinkron .NET untuk menghubungkan beberapa agen dalam satu pipeline.

### Respons Streaming
Menerapkan streaming respons agen secara waktu nyata menggunakan enumerabel asinkron dan arsitektur berbasis peristiwa.

### Integrasi Perusahaan
Menunjukkan pola siap produksi yang mencakup:
- Konfigurasi variabel lingkungan
- Pengelolaan kredensial yang aman
- Penanganan kesalahan
- Pemrosesan peristiwa asinkron

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->