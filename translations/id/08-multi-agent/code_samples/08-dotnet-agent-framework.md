# 🤝 Sistem Alur Kerja Multi-Agen Perusahaan (.NET)

## 📋 Tujuan Pembelajaran

Notebook ini mendemonstrasikan cara membangun sistem multi-agen tingkat perusahaan yang canggih menggunakan Microsoft Agent Framework di .NET dengan Microsoft Foundry (Responses API). Anda akan mempelajari cara mengorkestrasi beberapa agen khusus yang bekerja sama melalui alur kerja terstruktur, dengan memanfaatkan fitur perusahaan .NET untuk solusi yang siap produksi.

**Kemampuan Multi-Agen Perusahaan yang Akan Anda Bangun:**
- 👥 **Kolaborasi Agen**: Koordinasi agen yang aman terhadap tipe dengan validasi saat kompilasi
- 🔄 **Orkestrasi Alur Kerja**: Definisi alur kerja deklaratif dengan pola asinkron .NET
- 🎭 **Spesialisasi Peran**: Kepribadian agen dan domain keahlian bertipe kuat
- 🏢 **Integrasi Perusahaan**: Pola siap produksi dengan pemantauan dan penanganan kesalahan

## ⚙️ Prasyarat & Penyiapan

Agen dalam contoh ini berjalan dalam proses. Agen memanggil Responses API proyek untuk inferensi model; agen tersebut bukan versi agen terdaftar di Foundry. Paket SDK yang dipatok menandai beberapa tipe Responses dan alat sebagai eksperimental; contoh-contoh ini secara eksplisit mengaktifkan diagnostik tersebut.

**Lingkungan Pengembangan:**
- .NET 10 SDK atau yang lebih tinggi
- Visual Studio dengan dukungan .NET 10 atau VS Code dengan ekstensi C#
- Proyek Microsoft Foundry dengan deployment model yang mendukung Responses; masuk dengan `az login`

**Paket NuGet yang Diperlukan:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI.Workflows" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Konfigurasi lingkungan** (variabel shell atau `.env` yang tidak dilacak):

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

## Contoh Kode

Kode lengkap yang berfungsi untuk pelajaran ini tersedia di file C# pendamping: [`08-dotnet-agent-framework.cs`](../../../../08-multi-agent/code_samples/08-dotnet-agent-framework.cs)

Untuk menjalankan contoh:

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

## Yang Didemonstrasikan Contoh Ini

Sistem alur kerja multi-agen ini membuat layanan rekomendasi perjalanan hotel dengan dua agen khusus:

1. **Agen FrontDesk**: Agen perjalanan yang memberikan rekomendasi aktivitas dan lokasi
2. **Agen Concierge**: Meninjau rekomendasi untuk memastikan pengalaman yang autentik dan tidak turistik

Para agen bekerja sama dalam alur kerja berikut:
- Agen FrontDesk menerima permintaan perjalanan awal
- Agen Concierge meninjau dan menyempurnakan rekomendasi
- Alur kerja mengalirkan respons secara waktu nyata

## Konsep Utama

### Koordinasi Agen
Contoh ini mendemonstrasikan koordinasi agen yang aman terhadap tipe menggunakan Microsoft Agent Framework dengan validasi saat kompilasi.

### Orkestrasi Alur Kerja
Menggunakan definisi alur kerja deklaratif dengan pola asinkron .NET untuk menghubungkan beberapa agen dalam sebuah pipeline.

### Streaming Respons
Menerapkan streaming respons agen secara waktu nyata menggunakan enumerable asinkron dan arsitektur berbasis peristiwa.

### Integrasi Perusahaan
Menampilkan pola siap produksi yang mencakup:
- Konfigurasi variabel lingkungan
- Pengelolaan kredensial yang aman
- Penanganan kesalahan
- Pemrosesan peristiwa asinkron

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->