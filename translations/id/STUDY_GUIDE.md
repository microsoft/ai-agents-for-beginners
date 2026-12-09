# Agen AI untuk Pemula - Panduan Belajar

Gunakan panduan ini sebagai pendamping praktis selama Anda mengikuti kursus.
Panduan ini tidak dimaksudkan untuk menggantikan pelajaran. Panduan ini membantu Anda menentukan dari mana harus memulai, apa yang perlu
diperhatikan dalam setiap pelajaran, dan bagaimana menghubungkan ide-idenya menjadi demo agen
sederhana yang berfungsi.

Jika ini pertama kalinya Anda di sini, mulailah dengan sederhana:

1. Baca [Penyiapan Kursus](./00-course-setup/README.md).
2. Selesaikan Pelajaran 01-06 secara berurutan.
3. Ingatlah satu ide demo sederhana saat Anda belajar.
4. Setelah setiap pelajaran, tanyakan: "Apa yang sekarang dapat dilakukan agen saya yang tidak dapat dilakukannya
   sebelumnya?"

## Demo Sederhana untuk Diingat

Cara yang baik untuk mempelajari agen adalah mengikuti satu ide demo sepanjang kursus.

Contoh demo: **agen pembantu kursus**.

Pengguna bertanya:

> "Saya ingin mempelajari cara agen menggunakan alat. Temukan pelajaran yang tepat, rangkum apa
> yang harus saya baca terlebih dahulu, dan berikan tugas latihan singkat."

Chatbot biasa dapat menjawab berdasarkan apa yang sudah diketahuinya. Agen dapat melakukan lebih dari itu:

1. **Membaca atau mencari file kursus** untuk menemukan pelajaran yang tepat.
2. **Menggunakan alat** untuk mengambil tautan pelajaran, contoh, atau materi pendukung.
3. **Merencanakan** jalur belajar singkat alih-alih memberikan satu jawaban panjang.
4. **Menggunakan konteks** dari percakapan saat ini agar tetap fokus pada
   tujuan pelajar.
5. **Mengingat preferensi yang berguna** jika aplikasi mendukung memori.
6. **Menampilkan jejak, kutipan, atau log** agar pengguna dapat memahami apa yang terjadi.
7. **Menerapkan pengaman** sebelum mengambil tindakan berisiko atau menggunakan data sensitif.

Saat mempelajari setiap pelajaran, kembali ke demo ini dan tanyakan: kemampuan baru apa
yang akan ditambahkan oleh pelajaran ini?

## Apa yang Akan Anda Bangun

Pada akhir kursus, Anda diharapkan mampu menjelaskan dan membangun sistem agen
yang menggabungkan bagian-bagian berikut:

| Bagian | Arti dalam bahasa sederhana | Dalam demo |
|------|------------------------|-------------|
| Model | Mesin penalaran yang menafsirkan permintaan pengguna | Memahami bahwa pelajar menginginkan pelajaran tentang penggunaan alat |
| Alat | Fungsi, API, file, browser, atau layanan yang dapat digunakan agen | Mencari di repo atau mengambil konten pelajaran |
| Pengetahuan | Dokumen atau data yang digunakan sebagai dasar jawaban | File README kursus dan materi pelajaran |
| Konteks | Informasi yang disertakan dalam pemanggilan model berikutnya | Tujuan pengguna dan hasil alat |
| Memori | Informasi yang disimpan untuk digunakan nanti | Pelajar lebih menyukai contoh Python yang praktis |
| Perencanaan | Memecah tujuan yang lebih besar menjadi langkah-langkah kecil | Menemukan pelajaran, merangkumnya, menyarankan latihan |
| Orkestrasi | Mengarahkan pekerjaan ke berbagai alat, langkah, atau agen | Perencana memanggil alat pencarian, lalu peringkas |
| Kepercayaan | Keselamatan, keamanan, evaluasi, dan observabilitas | Mencatat pemanggilan alat dan meminta izin sebelum tindakan berdampak besar |

## Model, Penyedia, dan Masuk

Sebagian besar contoh Python berbasis cloud menggunakan **Microsoft Agent Framework (MAF)** dengan
`FoundryChatClient` dan deployment model dalam proyek **Microsoft Foundry** tersebut.
Kode agen dan alat berjalan di aplikasi atau kernel notebook Anda; pemanggilan
`as_agent()` tidak membuat agen Foundry yang tersimpan. Beberapa pelajaran memanggil Azure
OpenAI secara langsung melalui Responses API, sedangkan Pelajaran 17 berjalan secara lokal dengan
Foundry Local. Ikuti prasyarat setiap pelajaran dan [Penyiapan Kursus](./00-course-setup/README.md).

Untuk Foundry, masuk menggunakan `az login` di lingkungan yang sama dengan kernel Jupyter
Anda. Akun Microsoft pribadi dengan langganan Azure didukung;
Anda tidak memerlukan akun kerja atau sekolah maupun tenant baru. Proyek Foundry
harus berada di tenant dan langganan yang dipilih, dan pengguna yang masuk memerlukan
peran **Foundry User** pada proyek (sebelumnya **Azure AI User**) atau izin data-plane
yang setara. Penyiapan Kursus menjelaskan pemilihan tenant,
`AZURE_TENANT_ID`opsional, penetapan peran, dan verifikasi penyiapan.

Kursus ini menetapkan versi dependensi SDK intinya dalam [`requirements.txt`](../../requirements.txt).
Beberapa pelajaran memiliki prasyarat tersendiri. Misalnya, alur kerja Pelajaran 11
menunjukkan kolaborasi dalam proses dan tidak memerlukan A2A SDK; instal
dependensi yang ditetapkan versinya secara terpisah, yaitu [persyaratan A2A opsional](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
hanya saat terhubung ke agen A2A jarak jauh.

Pilih penyedia berdasarkan pelajaran dan lingkungan Anda:

- **Microsoft Foundry** — jalur cloud utama untuk notebook agent-framework.
- **Azure OpenAI** — digunakan secara langsung oleh contoh tertentu; pengaturan endpoint dan deployment-nya
  terpisah dari pengaturan proyek Foundry.
- **Foundry Local** — menjalankan model pada perangkat melalui API yang kompatibel dengan OpenAI,
  tanpa proyek cloud. Lihat [Penyiapan Kursus](./00-course-setup/README.md).
- **MiniMax** — penyedia opsional yang kompatibel dengan OpenAI untuk contoh tertentu.

Contoh kursus tidak lagi menggunakan GitHub Models, yang dihentikan pada Juli 2026 dan
tidak mendukung Responses API. Catatan rilis lama mungkin masih menyebutkan
migrasi tersebut.

Untuk membandingkan **agen prompt Foundry**, **agen yang dihosting**, dan runtime
**Microsoft Copilot harness** opsional, mulailah dengan [ikhtisar jenis agen
di Pelajaran 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
Harness adalah pilihan runtime untuk agen prompt, bukan jenis agen yang terpisah;
fitur ini masih dalam tahap pratinjau dan tidak direkomendasikan untuk beban kerja produksi.

## Pilih Jalur Belajar Anda

Anda dapat mengikuti seluruh kursus secara berurutan atau langsung memilih jalur berdasarkan apa yang ingin
Anda bangun.

| Jika tujuan Anda adalah... | Mulai dengan | Lalu pelajari |
|-----------------------|------------|------------|
| Memahami apa itu agen | 01, 02, 03 | 04, 05, 06 |
| Membangun agen yang menggunakan alat | 04 | 05, 07, 14 |
| Membangun agen berbasis RAG | 05 | 04, 06, 12 |
| Merancang alur kerja multilangkah | 07 | 08, 09, 14 |
| Memahami sistem multiagen | 08 | 07, 09, 11 |
| Menyiapkan agen untuk produksi | 06, 10 | 12, 13, 16, 18 |
| Men-deploy dan menskalakan agen di Foundry | 10, 16 | 06, 13, 18 |
| Membangun agen lokal / yang mengutamakan operasi offline | 17 | 04, 05, 11 |
| Menjelajahi protokol dan otomatisasi browser | 11, 15 | 10, 18 |

Kiat: jika Anda baru mengenal agen, jangan lewatkan Pelajaran 01-06. Pelajaran ini memberikan
kosakata yang Anda perlukan untuk mengikuti sisa kursus.

## Panduan Setiap Pelajaran

| Pelajaran | Yang Anda pelajari | Coba ini setelah pelajaran |
|--------|----------------|---------------------------|
| [01 - Pengantar Agen AI](./01-intro-to-ai-agents/README.md) | Apa yang membedakan agen dari chatbot dasar. | Jelaskan ide demo Anda sebagai agen, bukan sekadar aplikasi chat. |
| [02 - Framework Agentik](./02-explore-agentic-frameworks/README.md) | Bagaimana framework membantu menangani model, alat, state, alur kerja, serta perbedaan antara jenis agen Microsoft. | Pilih apakah demo Anda memerlukan agen dalam proses, agen prompt yang tersimpan, runtime harness pratinjau, atau agen yang dihosting. |
| [03 - Pola Desain Agentik](./03-agentic-design-patterns/README.md) | Pola umum untuk merancang perilaku agen. | Buat sketsa perjalanan pengguna sebelum menulis kode. |
| [04 - Penggunaan Alat](./04-tool-use/README.md) | Bagaimana agen memanggil alat untuk mendapatkan data atau melakukan tindakan. | Tentukan satu alat yang dibutuhkan agen demo Anda. |
| [05 - RAG Agentik](./05-agentic-rag/README.md) | Bagaimana pengambilan informasi menjadikan dokumen atau data sebagai dasar jawaban agen. | Tentukan sumber pengetahuan yang harus dicari oleh demo Anda. |
| [06 - Agen Tepercaya](./06-building-trustworthy-agents/README.md) | Cara menambahkan pengaman, pengawasan, dan perilaku yang lebih aman. | Tambahkan satu aturan tentang kapan agen harus bertanya kepada pengguna terlebih dahulu. |
| [07 - Desain Perencanaan](./07-planning-design/README.md) | Bagaimana agen memecah tujuan yang lebih besar menjadi langkah-langkah kecil. | Tulis rencana tiga langkah untuk permintaan demo Anda. |
| [08 - Desain Multiagen](./08-multi-agent/README.md) | Bagaimana dependensi berurutan dan alur kerja fan-out/fan-in secara bersamaan mengoordinasikan agen khusus. | Tentukan apakah agen dapat bekerja secara mandiri atau satu agen harus menerima keluaran agen lain. |
| [09 - Metakognisi](./09-metacognition/README.md) | Bagaimana agen dapat meninjau dan meningkatkan keluarannya sendiri. | Tambahkan pemeriksaan mandiri terakhir sebelum agen merespons. |
| [10 - Agen AI dalam Produksi](./10-ai-agents-production/README.md) | Apa yang berubah ketika agen beralih dari demo ke produksi. | Buat daftar hal yang akan Anda pantau: kualitas, biaya, latensi, kegagalan. |
| [11 - Protokol Agentik](./11-agentic-protocols/README.md) | Bagaimana MCP, A2A, dan NLWeb menghubungkan agen ke alat, data, dan agen lain. Contoh MCP menggunakan Python SDK 2.x terkini; alur kerja notebook berjalan dalam proses, dan dependensi A2A jarak jauh bersifat opsional. | Identifikasi bagian yang dapat disederhanakan integrasinya dengan protokol standar, dan bedakan kolaborasi lokal dari komunikasi A2A jarak jauh. |
| [12 - Rekayasa Konteks](./12-context-engineering/README.md) | Cara memilih, memangkas, mengisolasi, dan mengelola konteks. | Tentukan apa yang perlu dimasukkan ke dalam prompt dan apa yang sebaiknya tidak dimasukkan. |
| [13 - Memori Agen](./13-agent-memory/README.md) | Bagaimana agen dapat menyimpan informasi yang berguna di antara interaksi. | Pilih satu preferensi aman yang dapat diingat oleh demo Anda. |
| [14 - Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Komponen khusus framework untuk agen dan alur kerja, serta hosting agen LangChain/LangGraph di Microsoft Foundry. | Petakan langkah-langkah demo Anda ke konsep framework. |
| [15 - Agen Pengguna Komputer](./15-browser-use/README.md) | Bagaimana agen dapat berinteraksi dengan browser atau antarmuka UI, termasuk contoh nyata seperti Microsoft Project Opal. | Pilih satu tugas browser yang tetap memerlukan konfirmasi pengguna. |
| [16 - Men-deploy Agen yang Dapat Diskalakan](./16-deploying-scalable-agents/README.md) | Cara membawa agen dari prototipe ke deployment produksi yang dapat diskalakan dan diamati di Microsoft Foundry (agen yang dihosting, perutean model, caching, gerbang evaluasi, smoke test). | Buat daftar kebutuhan produksi yang masih diperlukan demo Anda: hosting, perutean, biaya, evaluasi. |
| [17 - Membuat Agen AI Lokal](./17-creating-local-ai-agents/README.md) | Cara membangun agen yang mengutamakan operasi lokal dan berjalan sepenuhnya di mesin Anda dengan Foundry Local dan Qwen (alat lokal, RAG lokal, MCP lokal). | Tentukan bagian demo Anda yang harus tetap privat dan berjalan secara lokal. |
| [18 - Mengamankan Agen AI](./18-securing-ai-agents/README.md) | Cara membuat tindakan agen lebih mudah diaudit dan menunjukkan bukti perubahan. | Tentukan tindakan dalam demo Anda yang harus dicatat atau diberi bukti. |

## Memvalidasi Agen yang Di-deploy dengan Smoke Test

Saat Anda men-deploy agen (Pelajaran 16), **smoke test** adalah pemeriksaan awal paling murah
untuk memastikan deployment benar-benar menjawab. Repo ini menyediakan katalog
siap pakai di [tests/](./tests/README.md) untuk agen yang dapat di-deploy dalam Pelajaran
01, 04, 05, dan 16, yang terhubung ke GitHub Action
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) tersebut.
Jalankan dari tab **Actions** setelah men-deploy agen pelajaran tersebut.
Smoke test adalah tahap pemeriksaan awal — evaluasi offline dan online (Pelajaran 10 dan 16)
memberi tahu Anda seberapa *baik* agen tersebut.

## Konsep Utama dalam Istilah yang Mudah Dipahami Pemula

### Alat

Alat adalah sesuatu yang dapat dipanggil agen untuk melakukan pekerjaan di luar model. Alat yang baik
memiliki nama yang jelas, tugas yang spesifik, input bertipe, output yang dapat diprediksi, dan cara yang aman
untuk menangani kegagalan.

Untuk demo pembantu kursus, alatnya dapat berupa:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG dan Pengetahuan

RAG membantu agen menjawab berdasarkan materi sumber alih-alih menebak. Dalam
kursus ini, materi sumber tersebut dapat berupa README pelajaran, contoh kode, atau sumber
eksternal yang ditautkan dari pelajaran.

Gunakan RAG ketika jawaban harus didasarkan pada dokumen, data, atau file
proyek terkini.

### Perencanaan

Perencanaan berguna ketika permintaan memiliki lebih dari satu langkah. Buat rencana yang singkat dan
cukup terlihat agar dapat diperiksa oleh pengembang atau pengguna.

Untuk demo, rencananya dapat berupa:

1. Temukan pelajaran yang berkaitan dengan penggunaan alat.
2. Rangkum pelajaran yang paling relevan.
3. Rekomendasikan satu tugas latihan.

### Konteks

Konteks adalah apa yang dilihat model saat ini. Konteks yang terlalu sedikit dapat membuat agen
melewatkan detail penting. Konteks yang terlalu banyak dapat membuat agen lebih lambat, lebih mahal,
atau lebih mudah bingung.

Rekayasa konteks yang baik berarti memilih informasi yang tepat untuk pemanggilan model
berikutnya.

### Memori

Memori adalah informasi yang disimpan untuk nanti. Jangan simpan semuanya. Simpan informasi
hanya jika berguna, aman, dan mudah diperbarui atau dihapus.

Misalnya, mengingat bahwa "pelajar lebih menyukai contoh Python" dapat berguna.
Mengingat data pribadi sensitif biasanya bukan hal yang perlu dilakukan.

### Evaluasi dan Observabilitas

Evaluasi menanyakan: apakah agen melakukan hal yang benar?

Observabilitas menanyakan: dapatkah kita melihat bagaimana hal itu terjadi?

Untuk agen produksi, lacak panggilan model, panggilan alat, konteks yang diambil,
latensi, biaya, kegagalan, dan umpan balik pengguna.

### Kepercayaan dan Keamanan

Agen tepercaya membutuhkan lebih dari sekadar prompt yang membantu. Gunakan alat dengan hak akses minimum,
persetujuan manusia untuk tindakan berdampak tinggi, penyamaran data jika diperlukan, serta log atau
bukti tindakan yang harus diaudit.

## Rutinitas Tinjauan 15 Menit

Gunakan rutinitas ini setelah setiap pelajaran:

1. **Ringkas pelajaran dalam satu kalimat.**
2. **Sebutkan kemampuan agen yang baru.** Contohnya: penggunaan alat, pengambilan informasi,
   perencanaan, memori, observabilitas, atau keamanan.
3. **Tambahkan ke demo asisten kursus.** Apa yang kini berubah dalam demo?
4. **Temukan risikonya.** Apa yang bisa salah jika kemampuan ini disalahgunakan?
5. **Tulis satu pertanyaan pengujian.** Bagaimana Anda memeriksa apakah perilaku agen sudah baik?

## Pemeriksaan Mandiri Singkat

Sebelum melanjutkan, cobalah menjawab pertanyaan berikut:

1. Apa yang dapat dilakukan agen yang tidak dapat dilakukan chatbot biasa dengan sendirinya?
2. Alat apa yang pertama-tama dibutuhkan agen Anda, dan mengapa?
3. Sumber pengetahuan apa yang seharusnya menjadi landasan jawaban agen?
4. Konteks apa yang seharusnya disertakan dalam panggilan model berikutnya?
5. Apa yang seharusnya diingat agen, dan apa yang sebaiknya tidak disimpan?
6. Kapan agen seharusnya meminta persetujuan manusia?
7. Log, jejak, atau bukti apa yang akan membantu Anda men-debug atau mengaudit agen nanti?

## Latihan Proyek Akhir yang Disarankan

Di akhir kursus, buat agen kecil yang membantu peserta belajar menjelajahi
repositori ini.

Versi minimum:

- Menerima topik dari pengguna.
- Menemukan pelajaran yang paling relevan.
- Merangkum bacaan yang sebaiknya dibaca terlebih dahulu.
- Menyarankan satu tugas praktik langsung.
- Menampilkan berkas pelajaran atau tautan yang digunakan.

Versi pengembangan:

- Mengingat bahasa pemrograman pilihan peserta belajar.
- Menggunakan rencana sederhana sebelum menjawab.
- Menambahkan langkah pemeriksaan mandiri sebelum respons akhir.
- Mencatat panggilan alat dan sumber yang diambil.
- Meminta konfirmasi sebelum membuka tugas otomatisasi browser atau UI.

Ini memberi Anda cara sederhana tetapi realistis untuk berlatih menggunakan alat, RAG, perencanaan,
konteks, memori, observabilitas, dan kepercayaan dalam satu proyek.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->