# 🔍 RAG tingkat perusahaan dengan Microsoft Foundry (.NET)

## Tujuan Pembelajaran

Gunakan Microsoft Agent Framework dan agen Microsoft Foundry berversi untuk menjawab pertanyaan tentang asuransi perjalanan dari dokumen yang disediakan `document.md`.

- Unggah dokumen dan tunggu hingga selesai diindeks di penyimpanan vektor.
- Berikan agen alat File Search yang dibatasi ke penyimpanan tersebut.
- Minta jawaban yang disertai kutipan. Ajukan pertanyaan yang tidak terkait untuk melihat apakah agen mengikuti instruksinya untuk menolak.
- Hapus file yang diunggah, penyimpanan, dan versi agen setelah latihan.

## 🎯 Arsitektur RAG Perusahaan

### Komponen Inti Perusahaan
- **Microsoft Foundry**: Platform AI perusahaan terkelola dengan keamanan dan kepatuhan
- **Agen berversi**: Definisi agen Foundry deklaratif mengikat File Search ke penyimpanan vektor yang digunakan dalam proses ini
- **Pengelolaan Penyimpanan Vektor**: Pengindeksan dan pengambilan dokumen tingkat perusahaan
- **Integrasi Identitas**: Autentikasi Microsoft Entra ID dan kontrol akses berbasis peran

### Manfaat .NET untuk Perusahaan
- **Keamanan Tipe**: Validasi saat kompilasi untuk operasi RAG dan struktur data
- **Performa Asinkron**: Pemrosesan dokumen dan operasi pencarian yang tidak memblokir
- **Pengelolaan Memori**: Pemanfaatan sumber daya yang efisien untuk koleksi dokumen berukuran besar
- **Pola Integrasi**: Integrasi layanan Azure native dengan injeksi dependensi

## 🏗️ Arsitektur Teknis

### Alur Pipeline RAG Perusahaan
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Komponen Inti .NET
- **Azure.AI.Projects**: Buat agen berversi dan dapatkan klien file, penyimpanan vektor, dan Responses yang cakupannya terbatas pada proyek.
- **Azure.Identity**: Gunakan `AzureCliCredential` setelah `az login`.
- **Microsoft Agent Framework**: Adaptasikan klien Responses yang terikat pada versi ke dalam `AIAgent` dan ajukan pertanyaan dalam sebuah `AgentSession`.

## 🔧 Fitur & Manfaat untuk Perusahaan

Bagian tentang keamanan, penskalaan, dan penerapan menjelaskan pertimbangan untuk mengembangkan contoh ini, bukan kontrol yang diterapkan oleh demo.

### Keamanan & Kepatuhan
- **Integrasi Microsoft Entra ID**: Pengelolaan identitas dan autentikasi perusahaan
- **Akses Berbasis Peran**: Izin terperinci untuk akses dan operasi dokumen
- **Perlindungan Data**: Enkripsi saat disimpan dan dalam transit untuk dokumen sensitif
- **Pencatatan Audit**: Pelacakan aktivitas menyeluruh untuk memenuhi persyaratan kepatuhan

### Performa & Skalabilitas
- **Pengumpulan Koneksi**: Pengelolaan koneksi layanan Azure yang efisien
- **Pemrosesan Asinkron**: Operasi tanpa pemblokiran untuk skenario dengan throughput tinggi
- **Strategi Caching**: Caching cerdas untuk dokumen yang sering diakses
- **Penyeimbangan Beban**: Pemrosesan terdistribusi untuk penerapan berskala besar

### Pengelolaan & Pemantauan
- **Pemeriksaan Kesehatan**: Pemantauan bawaan untuk komponen sistem RAG
- **Metrik Performa**: Analitik terperinci tentang kualitas pencarian dan waktu respons
- **Penanganan Kesalahan**: Pengelolaan pengecualian menyeluruh dengan kebijakan percobaan ulang
- **Pengelolaan Konfigurasi**: Pengaturan khusus lingkungan dengan validasi

## ⚙️ Prasyarat & Penyiapan

Jalankan dari `05-agentic-rag/code_samples` agar `document.md` dapat diresolusikan. Gunakan kernel C# (.NET Interactive) untuk notebook. Paket SDK yang dipatok versinya menandai beberapa tipe Responses dan alat sebagai eksperimental; contoh-contoh ini secara eksplisit mengaktifkan diagnostik tersebut.

**Lingkungan Pengembangan:**
- .NET 10 SDK atau yang lebih baru
- Visual Studio dengan dukungan .NET 10 atau VS Code dengan ekstensi C# extension
- Langganan Azure dengan akses ke Microsoft Foundry

**Paket NuGet yang Diperlukan:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Lingkungan dan izin:** Masuk dengan `az login`. Identitas Anda memerlukan peran **Foundry User** pada proyek untuk membuat versi agen dan menggunakan File Search. Ikuti [Penyiapan Kursus](../../00-course-setup/README.md) untuk memverifikasi akses proyek. Atur variabel shell ini atau masukkan ke dalam file `.env`:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

Penerapan harus mendukung Responses dan File Search. Aplikasi hanya mengunggah `document.md`, menunggu pengindeksan, lalu mengajukan kueri ke versi yang dibuatnya. Aplikasi mencoba menghapus versi tersebut, penyimpanan vektor, dan file yang diunggah di `finally`. Jika proses terhenti, periksa apakah masih ada sisa di proyek.

## 📊 Pola RAG Perusahaan

### Pola Pengelolaan Dokumen
- **Unggah Massal**: Pemrosesan koleksi dokumen berukuran besar secara efisien
- **Pembaruan Bertahap**: Penambahan dan modifikasi dokumen secara waktu nyata
- **Kontrol Versi**: Pembuatan versi dokumen dan pelacakan perubahan
- **Pengelolaan Metadata**: Atribut dan taksonomi dokumen yang kaya

### Pola Pencarian & Pengambilan
- **Pencarian Hibrida**: Menggabungkan pencarian semantik dan kata kunci untuk hasil optimal
- **Pencarian Berfaset**: Pemfilteran dan pengategorian multidimensi
- **Penyetelan Relevansi**: Algoritme penilaian khusus untuk kebutuhan spesifik domain
- **Pemeringkatan Hasil**: Pemeringkatan tingkat lanjut dengan integrasi logika bisnis

### Pola Keamanan
- **Keamanan Tingkat Dokumen**: Kontrol akses terperinci untuk setiap dokumen
- **Klasifikasi Data**: Pelabelan dan perlindungan sensitivitas otomatis
- **Jejak Audit**: Pencatatan menyeluruh atas semua operasi RAG
- **Perlindungan Privasi**: Kemampuan mendeteksi dan menyamarkan PII

## 🔒 Fitur Keamanan Perusahaan

### Autentikasi & Otorisasi
`AIProjectClient` menggunakan identitas Azure CLI Anda. Penetapan peran proyek, bukan instruksi di dalam prompt, menentukan siapa yang dapat membuat agen atau membaca file yang diunggah.

### Perlindungan Data
- **Enkripsi**: Enkripsi menyeluruh untuk dokumen dan indeks pencarian
- **Kontrol Akses**: Integrasi dengan Microsoft Entra ID untuk izin pengguna dan grup
- **Residensi Data**: Kontrol lokasi geografis data untuk kepatuhan
- **Pencadangan & Pemulihan**: Kemampuan pencadangan otomatis dan pemulihan bencana

## 📈 Optimalisasi Performa

### Pola Pemrosesan Asinkron
```csharp
// Efficient async document processing
await foreach (var document in documentStream.AsAsyncEnumerable())
{
    await ProcessDocumentAsync(document, cancellationToken);
}
```

### Pengelolaan Memori
- **Pemrosesan Aliran**: Tangani dokumen besar tanpa masalah memori
- **Pengumpulan Sumber Daya**: Penggunaan ulang sumber daya mahal secara efisien
- **Pengumpulan Sampah**: Pola alokasi memori yang dioptimalkan
- **Pengelolaan Koneksi**: Siklus hidup koneksi layanan Azure yang tepat

### Strategi Caching
- **Caching Kueri**: Cache pencarian yang sering dijalankan
- **Caching Dokumen**: Caching dalam memori untuk dokumen yang sering digunakan
- **Caching Indeks**: Caching indeks vektor yang dioptimalkan
- **Caching Hasil**: Caching cerdas untuk respons yang dihasilkan

## 📊 Kasus Penggunaan Perusahaan

### Pengelolaan Pengetahuan
- **Wiki Perusahaan**: Pencarian cerdas di seluruh basis pengetahuan perusahaan
- **Kebijakan & Prosedur**: Panduan kepatuhan dan prosedur otomatis
- **Materi Pelatihan**: Bantuan cerdas untuk pembelajaran dan pengembangan
- **Basis Data Riset**: Sistem analisis makalah akademis dan riset

### Dukungan Pelanggan
- **Basis Pengetahuan Dukungan**: Respons layanan pelanggan otomatis
- **Dokumentasi Produk**: Pengambilan informasi produk secara cerdas
- **Panduan Pemecahan Masalah**: Bantuan pemecahan masalah yang kontekstual
- **Sistem FAQ**: Pembuatan FAQ dinamis dari koleksi dokumen

### Kepatuhan Regulasi
- **Analisis Dokumen Hukum**: Kecerdasan dokumen kontrak dan hukum
- **Pemantauan Kepatuhan**: Pemeriksaan kepatuhan regulasi otomatis
- **Penilaian Risiko**: Analisis dan pelaporan risiko berbasis dokumen
- **Dukungan Audit**: Penemuan dokumen cerdas untuk audit

## 🚀 Penerapan Produksi

### Pemantauan & Observabilitas
- **Application Insights**: Telemetri terperinci dan pemantauan performa
- **Metrik Kustom**: Pelacakan dan pemberian peringatan untuk KPI khusus bisnis
- **Pelacakan Terdistribusi**: Pelacakan permintaan menyeluruh di seluruh layanan
- **Dasbor Kesehatan**: Visualisasi kesehatan dan performa sistem secara waktu nyata

### Skalabilitas & Keandalan
- **Penskalaan Otomatis**: Penskalaan otomatis berdasarkan beban dan metrik performa
- **Ketersediaan Tinggi**: Penerapan multiwilayah dengan kemampuan failover
- **Pengujian Beban**: Validasi performa dalam kondisi beban perusahaan
- **Pemulihan Bencana**: Prosedur pencadangan dan pemulihan otomatis

Siap membangun sistem RAG tingkat perusahaan yang mampu menangani dokumen sensitif dalam skala besar? Mari rancang sistem pengetahuan cerdas untuk perusahaan! 🏢📖✨

## Implementasi Kode

[Edisi notebook](./05-dotnet-agent-framework.ipynb) · [Aplikasi berbasis file](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

Untuk menjalankan contoh:

```bash
# Make the script executable (Linux/macOS)
chmod +x 05-dotnet-agent-framework.cs

# Run the .NET Single File App
./05-dotnet-agent-framework.cs
```

Atau gunakan `dotnet run` secara langsung:

```bash
dotnet run 05-dotnet-agent-framework.cs
```

Kode ini menunjukkan:

1. **Instalasi Paket**: Menginstal paket NuGet yang diperlukan untuk Azure AI Agents
2. **Konfigurasi Lingkungan**: Memuat pengaturan endpoint dan model Microsoft Foundry
3. **Unggah Dokumen**: Mengunggah dokumen untuk pemrosesan RAG
4. **Pembuatan Penyimpanan Vektor**: Membuat penyimpanan vektor untuk pencarian semantik
5. **Konfigurasi Agen**: Menyiapkan agen AI dengan kemampuan pencarian file
6. **Eksekusi Kueri**: Menjalankan kueri terhadap dokumen yang diunggah

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->