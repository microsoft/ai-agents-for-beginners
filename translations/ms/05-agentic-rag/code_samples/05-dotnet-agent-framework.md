# 🔍 RAG Perusahaan dengan Microsoft Foundry (.NET)

## 📋 Objektif Pembelajaran

Gunakan Microsoft Agent Framework dan ejen Microsoft Foundry berversi untuk menjawab soalan insurans perjalanan daripada `document.md` yang dibekalkan.

- Muat naik dokumen dan tunggu sehingga pengindeksannya selesai dalam stor vektor.
- Berikan ejen alat File Search yang dikhususkan kepada stor tersebut.
- Minta jawapan berserta petikan. Cuba soalan yang tidak berkaitan untuk melihat sama ada ejen mematuhi arahannya untuk menolak.
- Alih keluar fail, stor dan versi ejen yang dimuat naik selepas latihan ini.

## 🎯 Seni Bina RAG Perusahaan

### Komponen Teras Perusahaan
- **Microsoft Foundry**: Platform AI perusahaan terurus dengan keselamatan dan pematuhan
- **Ejen berversi**: Takrif ejen Foundry deklaratif mengikat File Search pada stor vektor larian ini
- **Pengurusan Stor Vektor**: Pengindeksan dan pengambilan dokumen bertaraf perusahaan
- **Integrasi Identiti**: Pengesahan Microsoft Entra ID dan kawalan akses berasaskan peranan

### Kelebihan .NET untuk Perusahaan
- **Keselamatan Jenis**: Pengesahan pada masa kompilasi untuk operasi RAG dan struktur data
- **Prestasi Asinkron**: Pemprosesan dokumen dan operasi carian tanpa sekatan
- **Pengurusan Memori**: Penggunaan sumber yang cekap untuk koleksi dokumen yang besar
- **Corak Integrasi**: Integrasi asli perkhidmatan Azure dengan suntikan kebergantungan

## 🏗️ Seni Bina Teknikal

### Saluran Paip RAG Perusahaan
```
Upload document → Index in vector store → Bind store to agent version
User question → Project Responses API → File Search → Grounded answer
```

### Komponen Teras .NET
- **Azure.AI.Projects**: Cipta ejen berversi dan dapatkan klien fail, stor vektor dan Responses yang terlingkup pada projek.
- **Azure.Identity**: Gunakan `AzureCliCredential` selepas `az login`.
- **Microsoft Agent Framework**: Sesuaikan klien Responses yang terikat pada versi menjadi `AIAgent` dan ajukan soalan dalam `AgentSession`.

## 🔧 Ciri & Kelebihan Perusahaan

Bahagian tentang keselamatan, penskalaan dan penggunaan menerangkan pertimbangan untuk mengembangkan sampel ini, bukannya kawalan yang dilaksanakan oleh demo.

### Keselamatan & Pematuhan
- **Integrasi Microsoft Entra ID**: Pengurusan identiti dan pengesahan perusahaan
- **Akses Berasaskan Peranan**: Kebenaran terperinci untuk akses dan operasi dokumen
- **Perlindungan Data**: Penyulitan semasa rehat dan dalam transit untuk dokumen sensitif
- **Pengelogan Audit**: Penjejakan aktiviti menyeluruh untuk keperluan pematuhan

### Prestasi & Kebolehskalaan
- **Pengumpulan Sambungan**: Pengurusan sambungan perkhidmatan Azure yang cekap
- **Pemprosesan Asinkron**: Operasi tanpa sekatan untuk senario daya pemprosesan tinggi
- **Strategi Pengecachingan**: Pengecachingan pintar untuk dokumen yang kerap diakses
- **Pengimbangan Beban**: Pemprosesan teragih untuk penggunaan berskala besar

### Pengurusan & Pemantauan
- **Pemeriksaan Kesihatan**: Pemantauan terbina dalam untuk komponen sistem RAG
- **Metrik Prestasi**: Analitik terperinci tentang kualiti carian dan masa tindak balas
- **Pengendalian Ralat**: Pengurusan pengecualian menyeluruh dengan dasar percubaan semula
- **Pengurusan Konfigurasi**: Tetapan khusus persekitaran dengan pengesahan

## ⚙️ Prasyarat & Persediaan

Jalankan dari `05-agentic-rag/code_samples` supaya `document.md` dapat diselesaikan. Gunakan kernel C# (.NET Interactive) untuk buku nota. Pakej SDK yang dipinkan menandakan beberapa jenis Responses dan alat sebagai eksperimen; contoh ini memilih masuk secara jelas untuk diagnostik tersebut.

**Persekitaran Pembangunan:**
- .NET 10 SDK atau lebih tinggi
- Visual Studio dengan sokongan .NET 10 atau VS Code dengan sambungan C#
- Langganan Azure dengan akses Microsoft Foundry

**Pakej NuGet yang Diperlukan:**
```xml
<PackageReference Include="Azure.AI.Projects" Version="3.0.0" />
<PackageReference Include="Azure.Identity" Version="1.21.0" />
<PackageReference Include="Microsoft.Extensions.AI.OpenAI" Version="10.11.0" />
<PackageReference Include="Microsoft.Agents.AI" Version="1.28.0" />
<PackageReference Include="DotNetEnv" Version="3.2.0" />
```

**Persekitaran dan kebenaran:** Log masuk dengan `az login`. Identiti anda memerlukan peranan **Foundry User** pada projek untuk mencipta versi ejen dan menggunakan File Search. Ikuti [Persediaan Kursus](../../00-course-setup/README.md) untuk mengesahkan akses projek. Tetapkan pemboleh ubah shell ini atau letakkannya dalam `.env` yang tidak dijejaki:

```env
AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
```

Penggunaan mesti menyokong Responses dan File Search. Aplikasi ini hanya memuat naik `document.md` yang dibekalkan, menunggu pengindeksan, kemudian membuat pertanyaan kepada versi yang diciptanya. Aplikasi ini cuba memadam versi tersebut, stor vektor dan fail yang dimuat naik dalam `finally`. Jika larian terganggu, periksa projek untuk mencari item yang tertinggal.

## 📊 Corak RAG Perusahaan

### Corak Pengurusan Dokumen
- **Muat Naik Pukal**: Pemprosesan koleksi dokumen yang besar dengan cekap
- **Kemas Kini Berperingkat**: Penambahan dan pengubahsuaian dokumen masa nyata
- **Kawalan Versi**: Pemberian versi dokumen dan penjejakan perubahan
- **Pengurusan Metadata**: Atribut dan taksonomi dokumen yang kaya

### Corak Carian & Pengambilan
- **Carian Hibrid**: Menggabungkan carian semantik dan kata kunci untuk hasil yang optimum
- **Carian Berfaset**: Penapisan dan pengkategorian berbilang dimensi
- **Penalaan Relevansi**: Algoritma pemarkahan tersuai untuk keperluan khusus domain
- **Pemeringkatan Hasil**: Pemeringkatan lanjutan dengan integrasi logik perniagaan

### Corak Keselamatan
- **Keselamatan Peringkat Dokumen**: Kawalan akses terperinci bagi setiap dokumen
- **Pengelasan Data**: Pelabelan dan perlindungan sensitiviti secara automatik
- **Jejak Audit**: Pengelogan menyeluruh bagi semua operasi RAG
- **Perlindungan Privasi**: Keupayaan pengesanan dan penyuntingan PII

## 🔒 Ciri Keselamatan Perusahaan

### Pengesahan & Kebenaran
`AIProjectClient` menggunakan identiti Azure CLI anda. Penetapan peranan projek, bukannya arahan dalam gesaan, menentukan siapa yang boleh mencipta ejen atau membaca fail yang dimuat naik.

### Perlindungan Data
- **Penyulitan**: Penyulitan hujung ke hujung untuk dokumen dan indeks carian
- **Kawalan Akses**: Integrasi dengan Microsoft Entra ID untuk kebenaran pengguna dan kumpulan
- **Kediaman Data**: Kawalan lokasi data geografi untuk pematuhan
- **Sandaran & Pemulihan**: Keupayaan sandaran automatik dan pemulihan bencana

## 📈 Pengoptimuman Prestasi

### Corak Pemprosesan Asinkron
```csharp
// Efficient async document processing
await foreach (var document in documentStream.AsAsyncEnumerable())
{
    await ProcessDocumentAsync(document, cancellationToken);
}
```

### Pengurusan Memori
- **Pemprosesan Penstriman**: Kendalikan dokumen besar tanpa masalah memori
- **Pengumpulan Sumber**: Penggunaan semula sumber mahal dengan cekap
- **Pengumpulan Sampah**: Corak peruntukan memori yang dioptimumkan
- **Pengurusan Sambungan**: Kitar hayat sambungan perkhidmatan Azure yang betul

### Strategi Pengecachingan
- **Pengecachingan Pertanyaan**: Cache carian yang kerap dilaksanakan
- **Pengecachingan Dokumen**: Pengecachingan dalam memori untuk dokumen yang kerap digunakan
- **Pengecachingan Indeks**: Pengecachingan indeks vektor yang dioptimumkan
- **Pengecachingan Hasil**: Pengecachingan pintar bagi respons yang dijana

## 📊 Kes Penggunaan Perusahaan

### Pengurusan Pengetahuan
- **Wiki Korporat**: Carian pintar merentas pangkalan pengetahuan syarikat
- **Dasar & Prosedur**: Panduan pematuhan dan prosedur automatik
- **Bahan Latihan**: Bantuan pembelajaran dan pembangunan yang pintar
- **Pangkalan Data Penyelidikan**: Sistem analisis kertas akademik dan penyelidikan

### Sokongan Pelanggan
- **Pangkalan Pengetahuan Sokongan**: Respons khidmat pelanggan automatik
- **Dokumentasi Produk**: Pengambilan maklumat produk yang pintar
- **Panduan Penyelesaian Masalah**: Bantuan penyelesaian masalah mengikut konteks
- **Sistem FAQ**: Penjanaan FAQ dinamik daripada koleksi dokumen

### Pematuhan Kawal Selia
- **Analisis Dokumen Undang-undang**: Kecerdasan dokumen kontrak dan undang-undang
- **Pemantauan Pematuhan**: Pemeriksaan pematuhan kawal selia automatik
- **Penilaian Risiko**: Analisis dan pelaporan risiko berasaskan dokumen
- **Sokongan Audit**: Penemuan dokumen pintar untuk audit

## 🚀 Penggunaan Produksi

### Pemantauan & Kebolehcerapan
- **Application Insights**: Telemetri terperinci dan pemantauan prestasi
- **Metrik Tersuai**: Penjejakan dan pemberitahuan KPI khusus perniagaan
- **Penjejakan Teragih**: Penjejakan permintaan hujung ke hujung merentas perkhidmatan
- **Papan Pemuka Kesihatan**: Visualisasi kesihatan dan prestasi sistem masa nyata

### Kebolehskalaan & Kebolehpercayaan
- **Penskalaan Automatik**: Penskalaan automatik berdasarkan beban dan metrik prestasi
- **Ketersediaan Tinggi**: Penggunaan berbilang rantau dengan keupayaan failover
- **Ujian Beban**: Pengesahan prestasi dalam keadaan beban perusahaan
- **Pemulihan Bencana**: Prosedur sandaran dan pemulihan automatik

Sedia untuk membina sistem RAG bertaraf perusahaan yang boleh mengendalikan dokumen sensitif pada skala besar? Mari reka bentuk sistem pengetahuan pintar untuk perusahaan! 🏢📖✨

## Pelaksanaan Kod

[Edisi buku nota](./05-dotnet-agent-framework.ipynb) · [Aplikasi berasaskan fail](../../../../05-agentic-rag/code_samples/05-dotnet-agent-framework.cs)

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

Kod ini menunjukkan:

1. **Pemasangan Pakej**: Memasang pakej NuGet yang diperlukan untuk Azure AI Agents
2. **Konfigurasi Persekitaran**: Memuatkan titik akhir Microsoft Foundry dan tetapan model
3. **Muat Naik Dokumen**: Memuat naik dokumen untuk pemprosesan RAG
4. **Penciptaan Stor Vektor**: Mencipta stor vektor untuk carian semantik
5. **Konfigurasi Ejen**: Menyediakan ejen AI dengan keupayaan carian fail
6. **Pelaksanaan Pertanyaan**: Menjalankan pertanyaan terhadap dokumen yang dimuat naik

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->