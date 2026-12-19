# Panduan Belajar AI Agents untuk Pemula

Gunakan panduan ini sebagai pendamping praktis saat Anda mengikuti kursus. Panduan ini
tidak dimaksudkan untuk menggantikan pelajaran. Panduan ini membantu Anda menentukan dari mana harus mulai, apa yang perlu
dicermati di setiap pelajaran, dan cara menghubungkan berbagai gagasan menjadi demo agen kecil yang berfungsi
.

Jika ini pertama kalinya Anda mengikuti kursus ini, mulailah dengan sederhana:

1. Baca [Penyiapan Kursus](./00-course-setup/README.md).
2. Selesaikan Pelajaran 01–06 secara berurutan.
3. Ingat satu ide demo kecil saat Anda belajar.
4. Setelah setiap pelajaran, tanyakan: "Apa yang kini dapat dilakukan agen saya yang sebelumnya tidak dapat
   dilakukannya?"

## Demo Sederhana untuk Diingat

Cara yang baik untuk mempelajari agen adalah mengikuti satu ide demo sepanjang kursus.

Contoh demo: **agen asisten kursus**.

Pengguna bertanya:

> "Saya ingin mempelajari cara agen menggunakan alat. Temukan pelajaran yang tepat, rangkum apa yang
> sebaiknya saya baca terlebih dahulu, dan berikan tugas latihan singkat."

Chatbot biasa dapat menjawab berdasarkan pengetahuan yang sudah dimilikinya. Agen dapat melakukan lebih banyak hal:

1. **Membaca atau menelusuri berkas kursus** untuk menemukan pelajaran yang tepat.
2. **Menggunakan alat** untuk mengambil tautan pelajaran, contoh, atau materi pendukung.
3. **Menyusun rencana** jalur belajar singkat alih-alih memberikan satu jawaban panjang.
4. **Menggunakan konteks** dari percakapan saat ini agar tetap berfokus pada
   tujuan pembelajar.
5. **Mengingat preferensi yang berguna** jika aplikasi mendukung memori.
6. **Menampilkan jejak, kutipan, atau log** agar pengguna memahami apa yang terjadi.
7. **Menerapkan pagar pengaman** sebelum melakukan tindakan berisiko atau menggunakan data sensitif.

Saat mempelajari setiap pelajaran, kembali ke demo ini dan tanyakan: kemampuan baru apa
yang akan ditambahkan oleh pelajaran ini?

## Tujuan yang Sedang Anda Bangun

Di akhir kursus, Anda seharusnya mampu menjelaskan dan membangun sistem agen
yang menggabungkan bagian-bagian berikut:

| Bagian | Makna dalam bahasa sederhana | Dalam demo |
|------|------------------------|-------------|
| Model | Mesin penalaran yang menafsirkan permintaan pengguna | Memahami bahwa pembelajar menginginkan pelajaran tentang penggunaan alat |
| Alat | Fungsi, API, berkas, browser, atau layanan yang dapat digunakan agen | Menelusuri repo atau mengambil konten pelajaran |
| Pengetahuan | Dokumen atau data yang digunakan sebagai landasan jawaban | Berkas README kursus dan materi pelajaran |
| Konteks | Informasi yang disertakan dalam pemanggilan model berikutnya | Tujuan pengguna dan hasil penggunaan alat |
| Memori | Informasi yang disimpan untuk digunakan nanti | Pembelajar menyukai contoh Python yang praktis |
| Perencanaan | Memecah tujuan yang lebih besar menjadi langkah-langkah yang lebih kecil | Menemukan pelajaran, merangkumnya, menyarankan latihan |
| Orkestrasi | Mengarahkan pekerjaan di antara alat, langkah, atau agen | Perencana memanggil alat pencarian, lalu peringkas |
| Kepercayaan | Keselamatan, keamanan, evaluasi, dan observabilitas | Mencatat pemanggilan alat dan meminta persetujuan sebelum tindakan berdampak besar |

## Model, Penyedia, dan Masuk

Sebagian besar contoh Python cloud menggunakan **Microsoft Agent Framework (MAF)** dengan
`FoundryChatClient` serta deployment model di sebuah proyek **Microsoft Foundry** .
Kode agen dan alat berjalan di aplikasi atau kernel notebook Anda; pemanggilan
`as_agent()` tidak membuat agen Foundry tersimpan. Beberapa pelajaran memanggil Azure
OpenAI secara langsung melalui Responses API, sedangkan Pelajaran 17 berjalan secara lokal dengan
Foundry Local. Ikuti prasyarat setiap pelajaran dan [Penyiapan Kursus](./00-course-setup/README.md).

Untuk Foundry, masuk menggunakan `az login` di lingkungan yang sama dengan kernel
Jupyter Anda. Akun Microsoft pribadi dengan langganan Azure didukung;
Anda tidak memerlukan akun kantor atau sekolah maupun tenant baru. Proyek Foundry
harus berada di tenant dan langganan yang dipilih, dan pengguna yang masuk memerlukan
peran **Foundry User** di proyek (yang sebelumnya bernama **Azure AI User**) atau izin bidang data setara
pada proyek. Penyiapan Kursus menjelaskan pemilihan tenant, opsional
`AZURE_TENANT_ID`, penetapan peran, dan verifikasi penyiapan.

Kursus ini menetapkan dependensi SDK inti di [`requirements.txt`](../../requirements.txt).
Beberapa pelajaran memiliki prasyarat tersendiri. Misalnya, alur kerja Pelajaran 11
mendemonstrasikan kolaborasi dalam proses dan tidak memerlukan A2A SDK; instal
dependensi A2A opsional yang ditetapkan secara terpisah [persyaratan A2A opsional](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
hanya saat terhubung ke agen A2A jarak jauh.

Pilih penyedia berdasarkan pelajaran dan lingkungan Anda:

- **Microsoft Foundry** — jalur cloud utama untuk notebook agent-framework.
- **Azure OpenAI** — digunakan secara langsung oleh sampel tertentu; endpoint dan pengaturan
  deployment-nya terpisah dari pengaturan proyek Foundry.
- **Foundry Local** — menjalankan model di perangkat melalui API yang kompatibel dengan OpenAI,
  tanpa proyek cloud. Lihat [Penyiapan Kursus](./00-course-setup/README.md).
- **MiniMax** — penyedia opsional yang kompatibel dengan OpenAI untuk sampel tertentu.

Sampel kursus tidak lagi menggunakan GitHub Models, yang dihentikan pada Juli 2026 dan
tidak mendukung Responses API. Catatan rilis lama mungkin masih menyebutkan
migrasi tersebut.

Untuk membandingkan **agen prompt Foundry**, **agen yang di-host**, dan runtime opsional
**Microsoft Copilot harness** , mulailah dengan [gambaran umum jenis agen
di Pelajaran 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
Harness tersebut merupakan pilihan runtime untuk agen prompt, bukan jenis agen terpisah;
fitur ini masih dalam pratinjau dan tidak disarankan untuk beban kerja produksi.

## Pilih Jalur Belajar Anda

Anda dapat mengikuti seluruh kursus secara berurutan, atau langsung menuju jalur berdasarkan hal yang ingin Anda
bangun.

| Jika tujuan Anda adalah... | Mulai dengan | Lalu pelajari |
|-----------------------|------------|------------|
| Memahami apa itu agen | 01, 02, 03 | 04, 05, 06 |
| Membangun agen yang menggunakan alat | 04 | 05, 07, 14 |
| Membangun agen berbasis RAG | 05 | 04, 06, 12 |
| Merancang alur kerja multi-langkah | 07 | 08, 09, 14 |
| Memahami sistem multi-agen | 08 | 07, 09, 11 |
| Menyiapkan agen untuk produksi | 06, 10 | 12, 13, 16, 18 |
| Men-deploy dan menskalakan agen di Foundry | 10, 16 | 06, 13, 18 |
| Membangun agen lokal / yang mengutamakan penggunaan offline | 17 | 04, 05, 11 |
| Mempelajari protokol dan otomatisasi browser | 11, 15 | 10, 18 |

Saran: jika Anda baru mengenal agen, jangan lewati Pelajaran 01–06. Pelajaran ini memberi Anda
kosakata yang akan diperlukan untuk bagian kursus selanjutnya.

## Panduan Tiap Pelajaran

| Pelajaran | Yang dipelajari | Coba ini setelah pelajaran |
|--------|----------------|---------------------------|
| [01 - Pengantar AI Agents](./01-intro-to-ai-agents/README.md) | Hal yang membedakan agen dari chatbot dasar. | Jelaskan ide demo Anda sebagai agen, bukan sekadar aplikasi obrolan. |
| [02 - Kerangka Kerja Agentic](./02-explore-agentic-frameworks/README.md) | Cara kerangka kerja membantu menangani model, alat, status, alur kerja, serta perbedaan antarjenis agen Microsoft. | Tentukan apakah demo Anda memerlukan agen dalam proses, agen prompt tersimpan, runtime harness pratinjau, atau agen yang di-host. |
| [03 - Pola Desain Agentic](./03-agentic-design-patterns/README.md) | Pola umum untuk merancang perilaku agen. | Buat sketsa perjalanan pengguna sebelum menulis kode. |
| [04 - Penggunaan Alat](./04-tool-use/README.md) | Cara agen memanggil alat untuk memperoleh data atau melakukan tindakan. | Tentukan satu alat yang diperlukan agen demo Anda. |
| [05 - RAG Agentic](./05-agentic-rag/README.md) | Cara pengambilan informasi menjadikan dokumen atau data sebagai landasan jawaban agen. | Tentukan sumber pengetahuan yang perlu ditelusuri oleh demo Anda. |
| [06 - Agen Tepercaya](./06-building-trustworthy-agents/README.md) | Cara menambahkan pagar pengaman, pengawasan, dan perilaku yang lebih aman. | Tambahkan satu aturan tentang kapan agen harus bertanya terlebih dahulu kepada pengguna. |
| [07 - Perancangan Perencanaan](./07-planning-design/README.md) | Cara agen memecah tujuan yang lebih besar menjadi langkah-langkah yang lebih kecil. | Tuliskan rencana tiga langkah untuk permintaan demo Anda. |
| [08 - Desain Multi-Agen](./08-multi-agent/README.md) | Cara dependensi berurutan dan alur kerja fan-out/lalu fan-in secara bersamaan mengoordinasikan agen-agen khusus. | Tentukan apakah agen dapat bekerja secara mandiri atau apakah satu agen harus menerima keluaran agen lain. |
| [09 - Metakognisi](./09-metacognition/README.md) | Cara agen meninjau dan meningkatkan keluarannya sendiri. | Tambahkan pemeriksaan mandiri terakhir sebelum agen menjawab. |
| [10 - AI Agents dalam Produksi](./10-ai-agents-production/README.md) | Perubahan yang terjadi saat agen beralih dari demo ke produksi. | Daftarkan hal-hal yang akan Anda pantau: kualitas, biaya, latensi, dan kegagalan. |
| [11 - Protokol Agentic](./11-agentic-protocols/README.md) | Cara MCP, A2A, dan NLWeb menghubungkan agen dengan alat, data, dan agen lain. Contoh MCP menggunakan Python SDK 2.x terkini; alur kerja notebook berjalan dalam proses, dan dependensi A2A jarak jauh bersifat opsional. | Identifikasi bagian yang integrasinya dapat disederhanakan dengan protokol standar, dan bedakan kolaborasi lokal dari komunikasi A2A jarak jauh. |
| [12 - Rekayasa Konteks](./12-context-engineering/README.md) | Cara memilih, memangkas, mengisolasi, dan mengelola konteks. | Tentukan hal yang perlu disertakan dalam prompt dan hal yang sebaiknya tidak disertakan. |
| [13 - Memori Agen](./13-agent-memory/README.md) | Cara agen menyimpan informasi berguna di berbagai interaksi. | Pilih satu preferensi aman yang dapat diingat oleh demo Anda. |
| [14 - Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Komponen pembangun khusus kerangka kerja untuk agen dan alur kerja, serta cara meng-host agen LangChain/dan LangGraph di Microsoft Foundry. | Petakan langkah-langkah demo Anda ke konsep kerangka kerja. |
| [15 - Agen Penggunaan Komputer](./15-browser-use/README.md) | Cara agen berinteraksi dengan antarmuka browser atau UI, termasuk contoh di dunia nyata seperti Microsoft Project Opal. | Pilih satu tugas browser yang tetap memerlukan konfirmasi pengguna. |
| [16 - Men-deploy Agen yang Dapat Diskalakan](./16-deploying-scalable-agents/README.md) | Cara membawa agen dari prototipe ke deployment produksi yang dapat diskalakan dan diobservasi di Microsoft Foundry (agen yang di-host, perutean model, caching, gerbang evaluasi, pengujian asap). | Daftarkan hal-hal produksi yang masih diperlukan demo Anda: hosting, perutean, biaya, evaluasi. |
| [17 - Membuat Agen AI Lokal](./17-creating-local-ai-agents/README.md) | Cara membangun agen yang mengutamakan penggunaan lokal dan berjalan sepenuhnya di komputer Anda dengan Foundry Local dan Qwen (alat lokal, RAG lokal, MCP lokal). | Tentukan bagian demo Anda yang harus tetap privat dan dijalankan secara lokal. |
| [18 - Mengamankan AI Agents](./18-securing-ai-agents/README.md) | Cara membuat tindakan agen lebih mudah diaudit dan tahan terhadap manipulasi. | Tentukan tindakan dalam demo Anda yang perlu dicatat dalam log atau diberi tanda terima. |

## Memvalidasi Agen yang Di-deploy dengan Pengujian Asap

Saat Anda men-deploy agen (Pelajaran 16), sebuah **pengujian asap** adalah pemeriksaan awal yang paling murah untuk
memastikan deployment benar-benar memberikan jawaban. Repo ini menyediakan katalog siap jalan
di bawah [tests/](./tests/README.md) untuk agen yang dapat di-deploy dalam Pelajaran
01, 04, 05, dan 16, yang terhubung ke
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub
Action. Jalankan dari tab **Actions** setelah men-deploy agen pada pelajaran tersebut.
Pengujian asap adalah gerbang awal — evaluasi offline dan online di (Pelajaran 10 dan 16)
memberi tahu Anda seberapa *baik* kinerja agen tersebut.

## Gagasan Utama dengan Bahasa Sederhana

### Alat

Alat adalah sesuatu yang dapat dipanggil agen untuk melakukan pekerjaan di luar model. Alat yang baik
memiliki nama yang jelas, fungsi yang spesifik, input bertipe, keluaran yang dapat diprediksi, dan cara yang aman
untuk menangani kegagalan.

Untuk demo asisten kursus, alatnya dapat berupa:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG dan Pengetahuan

RAG membantu agen menjawab berdasarkan materi sumber, bukan menebak. Dalam
kursus ini, materi sumber tersebut dapat berupa README pelajaran, sampel kode, atau sumber
eksternal yang ditautkan dari pelajaran.

Gunakan RAG jika jawaban perlu berlandaskan dokumen, data, atau berkas proyek
terkini.

### Perencanaan

Perencanaan berguna ketika permintaan memiliki lebih dari satu langkah. Buat rencana tetap singkat dan
cukup jelas agar dapat diperiksa oleh pengembang atau pengguna.

Untuk demo, rencana dapat berupa:

1. Temukan pelajaran yang berkaitan dengan penggunaan alat.
2. Rangkum pelajaran yang paling relevan.
3. Sarankan satu tugas latihan.

### Konteks

Konteks adalah hal yang dilihat model saat ini. Konteks yang terlalu sedikit dapat membuat agen
melewatkan detail penting. Konteks yang terlalu banyak dapat membuat agen lebih lambat, lebih mahal,
atau lebih mudah kebingungan.

Rekayasa konteks yang baik berarti memilih informasi yang tepat untuk pemanggilan model
berikutnya.

### Memori

Memori adalah informasi yang disimpan untuk digunakan nanti. Jangan menyimpan semuanya. Simpan informasi
hanya jika berguna, aman, serta mudah diperbarui atau dihapus.

Misalnya, mengingat "pembelajar menyukai contoh Python" mungkin berguna.
Biasanya, data pribadi yang sensitif tidak perlu diingat.

### Evaluasi dan Observabilitas

Evaluasi menanyakan: apakah agen melakukan hal yang benar?

Observabilitas menanyakan: apakah kita bisa melihat bagaimana hal itu terjadi?

Untuk agen produksi, lacak panggilan model, panggilan alat, konteks yang diambil,
latensi, biaya, kegagalan, dan umpan balik pengguna.

### Kepercayaan dan Keamanan

Agen yang tepercaya membutuhkan lebih dari sekadar prompt yang membantu. Gunakan alat dengan hak akses minimum,
persetujuan manusia untuk tindakan berdampak tinggi, penyamaran data bila diperlukan, serta log atau
bukti untuk tindakan yang harus diaudit.

## Rutinitas Tinjauan 15 Menit

Gunakan rutinitas ini setelah setiap pelajaran:

1. **Ringkas pelajaran dalam satu kalimat.**
2. **Sebutkan kemampuan agen yang baru dipelajari.** Contohnya: penggunaan alat, pengambilan informasi,
   perencanaan, memori, observabilitas, atau keamanan.
3. **Tambahkan kemampuan itu ke demo asisten kursus.** Apa yang berubah pada demo sekarang?
4. **Temukan risikonya.** Apa yang bisa salah jika kemampuan ini disalahgunakan?
5. **Tulis satu pertanyaan pengujian.** Bagaimana cara memeriksa apakah agen berperilaku dengan baik?

## Pemeriksaan Mandiri Singkat

Sebelum melanjutkan, cobalah menjawab pertanyaan-pertanyaan ini:

1. Apa yang dapat dilakukan agen sendiri, tetapi tidak dapat dilakukan chatbot biasa?
2. Alat apa yang paling dahulu dibutuhkan agen Anda, dan mengapa?
3. Sumber pengetahuan apa yang seharusnya menjadi landasan jawaban agen?
4. Konteks apa yang seharusnya disertakan dalam panggilan model berikutnya?
5. Apa yang seharusnya diingat agen, dan apa yang sebaiknya tidak disimpan?
6. Kapan agen harus meminta persetujuan manusia?
7. Log, jejak, atau bukti apa yang akan membantu Anda men-debug atau mengaudit agen nanti?

## Latihan Proyek Akhir yang Disarankan

Di akhir kursus, buat agen kecil yang membantu pembelajar menjelajahi
repositori ini.

Versi minimum:

- Terima topik dari pengguna.
- Temukan pelajaran yang paling relevan.
- Ringkas materi yang sebaiknya dibaca terlebih dahulu.
- Sarankan satu tugas praktik langsung.
- Tampilkan file pelajaran atau tautan yang digunakan.

Versi lanjutan:

- Ingat bahasa pemrograman pilihan pembelajar.
- Gunakan rencana sederhana sebelum menjawab.
- Tambahkan langkah pemeriksaan mandiri sebelum jawaban akhir.
- Catat panggilan alat dan sumber yang diambil.
- Minta konfirmasi sebelum menjalankan tugas otomatisasi browser atau UI.

Ini memberi Anda cara sederhana tetapi realistis untuk berlatih menggunakan alat, RAG, perencanaan,
konteks, memori, observabilitas, dan kepercayaan dalam satu proyek.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->