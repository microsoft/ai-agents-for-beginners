# 🔍 RAG Enterprise dengan Microsoft Foundry (.NET)

## 📋 Tujuan Pembelajaran

Gunakan Microsoft Agent Framework dan agen Microsoft Foundry berversi untuk menjawab pertanyaan asuransi perjalanan dari `document.md` yang disediakan.

- Unggah dokumen dan tunggu hingga pengindeksannya selesai di penyimpanan vektor.
- Berikan alat File Search kepada agen yang cakupannya terbatas pada penyimpanan tersebut.
- Minta jawaban yang disertai kutipan. Coba ajukan pertanyaan yang tidak terkait untuk melihat apakah agen mengikuti instruksinya untuk menolak.
- Hapus file yang diunggah, penyimpanan, dan versi agen setelah latihan.

## 🎯 Arsitektur RAG Enterprise

### Komponen Inti Enterprise
- **Microsoft Foundry**: Platform AI enterprise terkelola dengan keamanan dan kepatuhan
- **Agen berversi**: Definisi agen Foundry deklaratif mengikat File Search ke penyimpanan vektor untuk eksekusi ini
- **Pengelolaan Penyimpanan Vektor**: Pengindeksan dan pengambilan dokumen kelas enterprise
- **Integrasi Identitas**: Autentikasi Microsoft Entra ID dan kontrol akses berbasis peran

### Manfaat .NET untuk Enterprise
- **Keamanan Tipe**: Validasi waktu kompilasi untuk operasi RAG dan struktur data
- **Performa Asinkron**: Pemrosesan dokumen dan operasi pencarian yang tidak memblokir
- **Pengelolaan Memori**: Pemanfaatan sumber daya yang efisien untuk koleksi dokumen besar
- **Pola Integrasi**: Integrasi layanan Azure bawaan dengan injeksi dependensi

## 🏗️ Arsitektur Teknis

### Alur RAG Enterprise
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Komponen Inti .NET
- **Azure.AI.Projects**: Buat agen berversi dan dapatkan klien file, penyimpanan vektor, dan Responses yang tercakup pada proyek.
- **Azure.Identity**: Gunakan `AzureCliCredential` setelah `az login`.
- **Microsoft Agent Framework**: Adaptasikan klien Responses yang terikat pada versi menjadi `AIAgent` dan ajukan pertanyaan dalam `AgentSession`.

## 🔧 Fitur & Manfaat Enterprise

Bagian tentang keamanan, penskalaan, dan deployment menjelaskan pertimbangan untuk mengembangkan contoh ini, bukan kontrol yang diterapkan oleh demo.

### Keamanan & Kepatuhan
- **Integrasi Microsoft Entra ID**: Manajemen identitas dan autentikasi enterprise
- **Akses Berbasis Peran**: Izin terperinci untuk akses dokumen dan operasi
- **Perlindungan Data**: Enkripsi saat tidak digunakan dan saat dikirim untuk dokumen sensitif
- **Pencatatan Audit**: Pelacakan aktivitas menyeluruh untuk kebutuhan kepatuhan

### Performa & Skalabilitas
- **Pengumpulan Koneksi**: Pengelolaan koneksi layanan Azure yang efisien
- **Pemrosesan Asinkron**: Operasi yang tidak memblokir untuk skenario dengan throughput tinggi
- **Strategi Caching**: Caching cerdas untuk dokumen yang sering diakses
- **Penyeimbangan Beban**: Pemrosesan terdistribusi untuk deployment skala besar

### Pengelolaan & Pemantauan
- **Pemeriksaan Kesehatan**: Pemantauan bawaan untuk komponen sistem RAG
- **Metrik Performa**: Analitik terperinci tentang kualitas pencarian dan waktu respons
- **Penanganan Kesalahan**: Pengelolaan pengecualian menyeluruh dengan kebijakan percobaan ulang
- **Pengelolaan Konfigurasi**: Pengaturan khusus lingkungan dengan validasi

## ⚙️ Prasyarat & Penyiapan

Jalankan dari `05-agentic-rag/code_samples` agar `document.md` dapat diresolusikan. Gunakan kernel C# (.NET Interactive) untuk notebook. Paket SDK yang dipatok menandai beberapa tipe Responses dan alat sebagai eksperimental; contoh secara eksplisit mengaktifkan diagnostik tersebut.

**Lingkungan Pengembangan:**
- .NET 10 SDK atau yang lebih baru
- Visual Studio dengan dukungan .NET 10 atau VS Code dengan ekstensi C#
- Langganan Azure dengan akses Microsoft Foundry

**Paket NuGet yang Diperlukan:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Lingkungan dan izin:** Masuk dengan `az login`. Identitas Anda memerlukan peran **Foundry User** pada proyek untuk membuat versi agen dan menggunakan File Search. Ikuti [Penyiapan Kursus](../../00-course-setup/README.md) untuk memverifikasi akses proyek. Tetapkan variabel shell ini atau masukkan ke dalam `.env` yang tidak dilacak:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

Deployment harus mendukung Responses dan File Search. Aplikasi hanya mengunggah `document.md` yang disediakan, menunggu pengindeksan, lalu mengajukan kueri ke versi yang dibuatnya. Aplikasi mencoba menghapus versi tersebut, penyimpanan vektor, dan file yang diunggah dalam `finally`. Jika eksekusi terhenti, periksa proyek untuk mencari sisa-sisa yang tertinggal.

## 📊 Pola RAG Enterprise

### Pola Pengelolaan Dokumen
- **Unggahan Massal**: Pemrosesan koleksi dokumen besar yang efisien
- **Pembaruan Bertahap**: Penambahan dan modifikasi dokumen secara real-time
- **Kontrol Versi**: Pembuatan versi dokumen dan pelacakan perubahan
- **Pengelolaan Metadata**: Atribut dan taksonomi dokumen yang kaya

### Pola Pencarian & Pengambilan
- **Pencarian Hibrida**: Menggabungkan pencarian semantik dan kata kunci untuk hasil optimal
- **Pencarian Berfaset**: Pemfilteran dan kategorisasi multidimensi
- **Penyetelan Relevansi**: Algoritma penilaian khusus untuk kebutuhan spesifik domain
- **Pemeringkatan Hasil**: Pemeringkatan tingkat lanjut dengan integrasi logika bisnis

### Pola Keamanan
- **Keamanan Tingkat Dokumen**: Kontrol akses terperinci untuk setiap dokumen
- **Klasifikasi Data**: Pelabelan sensitivitas dan perlindungan otomatis
- **Jejak Audit**: Pencatatan menyeluruh atas semua operasi RAG
- **Perlindungan Privasi**: Kemampuan deteksi dan penyamaran PII

## 🔒 Fitur Keamanan Enterprise

### Autentikasi & Otorisasi
`AIProjectClient` menggunakan identitas Azure CLI Anda. Penetapan peran proyek, bukan instruksi dalam prompt, menentukan siapa yang dapat membuat agen atau membaca file yang diunggah.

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
- **Pemrosesan Streaming**: Menangani dokumen besar tanpa masalah memori
- **Pengumpulan Sumber Daya**: Penggunaan kembali sumber daya mahal secara efisien
- **Pengumpulan Sampah**: Pola alokasi memori yang dioptimalkan
- **Pengelolaan Koneksi**: Siklus hidup koneksi layanan Azure yang tepat

### Strategi Caching
- **Caching Kueri**: Menyimpan hasil pencarian yang sering dijalankan
- **Caching Dokumen**: Caching dalam memori untuk dokumen yang sering diakses
- **Caching Indeks**: Caching indeks vektor yang dioptimalkan
- **Caching Hasil**: Caching cerdas untuk respons yang dihasilkan

## 📊 Kasus Penggunaan RAG Enterprise

### Manajemen Pengetahuan
- **Wiki Perusahaan**: Pencarian cerdas di seluruh basis pengetahuan perusahaan
- **Kebijakan & Prosedur**: Panduan kepatuhan dan prosedur otomatis
- **Materi Pelatihan**: Bantuan pembelajaran dan pengembangan yang cerdas
- **Basis Data Riset**: Sistem analisis makalah akademis dan riset

### Dukungan Pelanggan
- **Basis Pengetahuan Dukungan**: Respons layanan pelanggan otomatis
- **Dokumentasi Produk**: Pengambilan informasi produk yang cerdas
- **Panduan Pemecahan Masalah**: Bantuan pemecahan masalah kontekstual
- **Sistem FAQ**: Pembuatan FAQ dinamis dari koleksi dokumen

### Kepatuhan Regulasi
- **Analisis Dokumen Hukum**: Kecerdasan dokumen kontrak dan hukum
- **Pemantauan Kepatuhan**: Pemeriksaan kepatuhan regulasi otomatis
- **Penilaian Risiko**: Analisis dan pelaporan risiko berbasis dokumen
- **Dukungan Audit**: Penemuan dokumen cerdas untuk audit

## 🚀 Deployment Produksi

### Pemantauan & Observabilitas
- **Application Insights**: Telemetri terperinci dan pemantauan performa
- **Metrik Kustom**: Pelacakan dan pemberian peringatan KPI khusus bisnis
- **Pelacakan Terdistribusi**: Pelacakan permintaan menyeluruh di seluruh layanan
- **Dasbor Kesehatan**: Visualisasi kesehatan dan performa sistem secara real-time

### Skalabilitas & Keandalan
- **Penskalaan Otomatis**: Penskalaan otomatis berdasarkan beban dan metrik performa
- **Ketersediaan Tinggi**: Deployment multiwilayah dengan kemampuan failover
- **Pengujian Beban**: Validasi performa dalam kondisi beban enterprise
- **Pemulihan Bencana**: Prosedur pencadangan dan pemulihan otomatis

Siap membangun sistem RAG kelas enterprise yang dapat menangani dokumen sensitif dalam skala besar? Mari rancang sistem pengetahuan cerdas untuk enterprise! 🏢📖✨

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
2. **Konfigurasi Lingkungan**: Memuat endpoint Microsoft Foundry dan pengaturan model
3. **Unggah Dokumen**: Mengunggah dokumen untuk pemrosesan RAG
4. **Pembuatan Penyimpanan Vektor**: Membuat penyimpanan vektor untuk pencarian semantik
5. **Konfigurasi Agen**: Menyiapkan agen AI dengan kemampuan pencarian file
6. **Eksekusi Kueri**: Menjalankan kueri terhadap dokumen yang diunggah

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->