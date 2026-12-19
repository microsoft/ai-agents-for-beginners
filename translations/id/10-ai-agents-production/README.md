# Agen AI dalam Produksi: Observabilitas & Evaluasi

[![Agen AI dalam Produksi](../../../translated_images/id/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Saat agen AI beralih dari prototipe eksperimental ke aplikasi dunia nyata, kemampuan untuk memahami perilakunya, memantau kinerjanya, dan mengevaluasi keluarannya secara sistematis menjadi penting.

## Tujuan Pembelajaran

Setelah menyelesaikan pelajaran ini, Anda akan mengetahui cara/memahami:
- Konsep inti observabilitas dan evaluasi agen
- Teknik untuk meningkatkan kinerja, biaya, dan efektivitas agen
- Apa yang harus dievaluasi dan bagaimana mengevaluasi agen AI Anda secara sistematis
- Cara mengendalikan biaya saat menerapkan agen AI ke produksi
- Cara menginstrumentasikan agen yang dibuat dengan Microsoft Agent Framework

Tujuannya adalah membekali Anda dengan pengetahuan untuk mengubah agen "kotak hitam" menjadi sistem yang transparan, mudah dikelola, dan dapat diandalkan.

_**Catatan:** Penting untuk menerapkan Agen AI yang aman dan tepercaya. Lihat juga pelajaran [Membangun Agen AI yang Tepercaya](../06-building-trustworthy-agents/README.md) ini._

## Trace dan Span

Alat observabilitas seperti [Langfuse](https://langfuse.com/) atau [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) biasanya merepresentasikan proses agen sebagai trace dan span.

- **Trace** merepresentasikan seluruh tugas agen dari awal hingga akhir (seperti menangani kueri pengguna).
- **Span** adalah langkah-langkah individual di dalam trace (seperti memanggil model bahasa atau mengambil data).

![Pohon trace di Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Tanpa observabilitas, agen AI dapat terasa seperti "kotak hitam"—keadaan internal dan penalarannya tidak terlihat sehingga masalah sulit didiagnosis atau kinerja sulit dioptimalkan. Dengan observabilitas, agen menjadi "kotak kaca" yang transparan, sesuatu yang sangat penting untuk membangun kepercayaan dan memastikan agen beroperasi sesuai harapan. 

## Mengapa Observabilitas Penting di Lingkungan Produksi

Peralihan agen AI ke lingkungan produksi menghadirkan serangkaian tantangan dan persyaratan baru. Observabilitas bukan lagi sekadar "nilai tambah", melainkan kemampuan yang sangat penting:

*   **Debugging dan Analisis Akar Masalah**: Saat agen gagal atau menghasilkan keluaran yang tidak terduga, alat observabilitas menyediakan trace yang diperlukan untuk menemukan sumber kesalahan. Hal ini sangat penting pada agen kompleks yang mungkin melibatkan beberapa pemanggilan LLM, interaksi alat, dan logika kondisional.
*   **Pengelolaan Latensi dan Biaya**: Agen AI sering mengandalkan LLM dan API eksternal lain yang ditagih per token atau per pemanggilan. Observabilitas memungkinkan pelacakan pemanggilan ini secara akurat, sehingga operasi yang terlalu lambat atau mahal dapat diidentifikasi. Dengan begitu, tim dapat mengoptimalkan prompt, memilih model yang lebih efisien, atau merancang ulang alur kerja untuk mengelola biaya operasional dan memastikan pengalaman pengguna yang baik.
*   **Kepercayaan, Keamanan, dan Kepatuhan**: Dalam banyak aplikasi, penting untuk memastikan agen berperilaku dengan aman dan etis. Observabilitas menyediakan jejak audit atas tindakan dan keputusan agen. Jejak ini dapat digunakan untuk mendeteksi dan mengatasi masalah seperti injeksi prompt, pembuatan konten berbahaya, atau penanganan informasi pengenal pribadi yang keliru (PII). Sebagai contoh, Anda dapat meninjau trace untuk memahami alasan agen memberikan respons tertentu atau menggunakan alat tertentu.
*   **Siklus Peningkatan Berkelanjutan**: Data observabilitas merupakan fondasi proses pengembangan iteratif. Dengan memantau kinerja agen di dunia nyata, tim dapat mengidentifikasi area yang perlu ditingkatkan, mengumpulkan data untuk penyempurnaan model, dan memvalidasi dampak perubahan. Ini menciptakan siklus umpan balik: wawasan dari produksi yang diperoleh melalui evaluasi online menjadi masukan bagi eksperimen dan penyempurnaan offline, sehingga kinerja agen terus meningkat.

## Metrik Utama yang Perlu Dilacak

Untuk memantau dan memahami perilaku agen, beragam metrik dan sinyal perlu dilacak. Metrik spesifiknya mungkin berbeda-beda tergantung tujuan agen, tetapi beberapa di antaranya penting secara universal.

Berikut beberapa metrik paling umum yang dipantau alat observabilitas:

**Latensi:** Seberapa cepat agen merespons? Waktu tunggu yang lama berdampak negatif pada pengalaman pengguna. Anda perlu mengukur latensi untuk tugas dan langkah individual dengan melacak proses agen. Misalnya, agen yang memerlukan 20 detik untuk semua pemanggilan model dapat dipercepat dengan menggunakan model yang lebih cepat atau menjalankan pemanggilan model secara paralel.

**Biaya:** Berapa biaya untuk setiap proses agen? Agen AI mengandalkan pemanggilan LLM yang ditagih per token atau API eksternal. Penggunaan alat yang sering atau banyak prompt dapat meningkatkan biaya dengan cepat. Misalnya, jika agen memanggil LLM lima kali hanya untuk sedikit peningkatan kualitas, Anda harus menilai apakah biayanya sepadan atau apakah jumlah pemanggilan dapat dikurangi atau model yang lebih murah dapat digunakan. Pemantauan waktu nyata juga dapat membantu mengidentifikasi lonjakan yang tidak terduga (misalnya, bug yang menyebabkan perulangan API berlebihan).

**Kesalahan Permintaan:** Berapa banyak permintaan yang gagal diproses oleh agen? Ini dapat mencakup kesalahan API atau pemanggilan alat yang gagal. Agar agen lebih tangguh menghadapi masalah ini di lingkungan produksi, Anda dapat menyiapkan mekanisme fallback atau percobaan ulang. Misalnya, jika penyedia LLM A mengalami gangguan, Anda beralih ke penyedia LLM B sebagai cadangan.

**Umpan Balik Pengguna:** Penerapan evaluasi langsung oleh pengguna memberikan wawasan berharga. Ini dapat mencakup penilaian eksplisit (👍suka/👎tidak suka, ⭐1–5 bintang) atau komentar tertulis. Umpan balik negatif yang konsisten seharusnya menjadi peringatan karena menandakan bahwa agen tidak berfungsi sesuai harapan. 

**Umpan Balik Implisit Pengguna:** Perilaku pengguna memberikan umpan balik tidak langsung meski tanpa penilaian eksplisit. Ini dapat mencakup langsung mengubah susunan pertanyaan, mengajukan pertanyaan berulang kali, atau mengeklik tombol coba lagi. Misalnya, jika pengguna berulang kali menanyakan hal yang sama, ini menandakan bahwa agen tidak berfungsi sesuai harapan.

**Akurasi:** Seberapa sering agen menghasilkan keluaran yang benar atau diinginkan? Definisi akurasi beragam (misalnya, ketepatan pemecahan masalah, akurasi pengambilan informasi, kepuasan pengguna). Langkah pertama adalah menentukan seperti apa keberhasilan agen Anda. Anda dapat melacak akurasi melalui pemeriksaan otomatis, skor evaluasi, atau label penyelesaian tugas. Misalnya, menandai trace sebagai "berhasil" atau "gagal". 

**Metrik Evaluasi Otomatis:** Anda juga dapat menyiapkan evaluasi otomatis. Misalnya, Anda dapat menggunakan LLM untuk menilai keluaran agen, seperti apakah keluaran itu bermanfaat, akurat, atau tidak. Ada pula beberapa pustaka sumber terbuka yang membantu menilai berbagai aspek agen. Misalnya, [RAGAS](https://docs.ragas.io/) untuk agen RAG atau [LLM Guard](https://github.com/protectai/llm-guard) untuk mendeteksi bahasa berbahaya atau injeksi prompt. 

Dalam praktiknya, kombinasi metrik ini memberikan cakupan terbaik untuk memantau kesehatan agen AI. Dalam bab ini, [notebook contoh](./code_samples/10-expense_claim-demo.ipynb), kami akan menunjukkan seperti apa metrik ini dalam contoh nyata, tetapi pertama-tama kita akan mempelajari alur kerja evaluasi yang umum.

## Instrumentasikan Agen Anda

Untuk mengumpulkan data pelacakan, Anda perlu menginstrumentasikan kode. Tujuannya adalah menginstrumentasikan kode agen agar menghasilkan trace dan metrik yang dapat ditangkap, diproses, dan divisualisasikan oleh platform observabilitas.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) telah menjadi standar industri untuk observabilitas LLM. OpenTelemetry menyediakan serangkaian API, SDK, dan alat untuk menghasilkan, mengumpulkan, dan mengekspor data telemetri. 

Ada banyak pustaka instrumentasi yang membungkus kerangka kerja agen yang sudah ada dan memudahkan ekspor span OpenTelemetry ke alat observabilitas. Microsoft Agent Framework terintegrasi secara bawaan dengan OpenTelemetry. Berikut contoh instrumentasi agen MAF:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Buku [notebook contoh](./code_samples/10-expense_claim-demo.ipynb) dalam bab ini akan menunjukkan cara menginstrumentasikan agen MAF Anda.

**Pembuatan Span Manual:** Pustaka instrumentasi memberikan fondasi yang baik, tetapi sering kali diperlukan informasi yang lebih terperinci atau khusus. Anda dapat membuat span secara manual untuk menambahkan logika aplikasi khusus. Lebih penting lagi, atribut khusus dapat memperkaya span yang dibuat secara otomatis maupun manual (juga dikenal sebagai tag atau metadata). Atribut ini dapat mencakup data khusus bisnis, komputasi perantara, atau konteks apa pun yang berguna untuk debugging atau analisis, seperti `user_id`, `session_id`, atau `model_version`.

Contoh pembuatan trace dan span secara manual dengan [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Evaluasi Agen

Observabilitas memberi kita metrik, sedangkan evaluasi adalah proses menganalisis data tersebut (dan melakukan pengujian) untuk menentukan seberapa baik kinerja agen AI dan bagaimana cara meningkatkannya. Dengan kata lain, setelah memiliki trace dan metrik tersebut, bagaimana Anda menggunakannya untuk menilai agen dan mengambil keputusan? 

Evaluasi rutin penting karena agen AI sering kali bersifat nondeterministik dan dapat berubah (akibat pembaruan atau perubahan perilaku model) – tanpa evaluasi, Anda tidak akan tahu apakah "agen cerdas" Anda benar-benar menjalankan tugasnya dengan baik atau justru mengalami penurunan kinerja.

Ada dua kategori evaluasi untuk agen AI: **evaluasi online** dan **evaluasi offline**. Keduanya bermanfaat dan saling melengkapi. Biasanya kita mulai dengan evaluasi offline karena ini merupakan langkah minimum yang diperlukan sebelum menerapkan agen apa pun.

### Evaluasi Offline

![Item dataset di Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Evaluasi ini dilakukan pada agen dalam lingkungan terkendali, biasanya menggunakan dataset pengujian, bukan kueri pengguna langsung. Anda menggunakan dataset terkurasi yang keluaran yang diharapkan atau perilaku benarnya sudah diketahui, lalu menjalankan agen pada data tersebut. 

Misalnya, jika Anda membuat agen untuk soal cerita matematika, Anda mungkin memiliki [dataset pengujian](https://huggingface.co/datasets/openai/gsm8k) berisi 100 soal dengan jawaban yang diketahui. Evaluasi offline sering dilakukan selama pengembangan (dan dapat menjadi bagian dari alur CI/CD) untuk memeriksa peningkatan atau mencegah kemunduran. Keuntungannya adalah evaluasi ini **dapat diulang dan menghasilkan metrik akurasi yang jelas karena Anda memiliki data acuan**. Anda juga dapat menyimulasikan kueri pengguna dan membandingkan respons agen dengan jawaban ideal atau menggunakan metrik otomatis seperti yang dijelaskan di atas. 

Tantangan utama evaluasi offline adalah memastikan dataset pengujian Anda menyeluruh dan tetap relevan—agen mungkin berkinerja baik pada kumpulan pengujian tetap, tetapi menghadapi kueri yang sangat berbeda di lingkungan produksi. Karena itu, Anda harus terus memperbarui kumpulan pengujian dengan kasus tepi dan contoh baru yang mencerminkan situasi dunia nyata. Kombinasi kasus "uji asap" berukuran kecil dan kumpulan evaluasi yang lebih besar akan bermanfaat: kumpulan kecil untuk pemeriksaan cepat dan kumpulan besar untuk metrik kinerja yang lebih luas.

### Evaluasi Online 

![Ikhtisar metrik observabilitas](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Evaluasi ini dilakukan terhadap agen di lingkungan langsung dunia nyata, yaitu saat benar-benar digunakan di lingkungan produksi. Evaluasi online mencakup pemantauan kinerja agen dalam interaksi nyata dengan pengguna dan analisis hasil secara berkelanjutan. 

Misalnya, Anda dapat melacak tingkat keberhasilan, skor kepuasan pengguna, atau metrik lain pada lalu lintas langsung. Keuntungan evaluasi online adalah evaluasi ini **menangkap hal-hal yang mungkin tidak Anda perkirakan di lingkungan uji** – Anda dapat mengamati pergeseran model seiring waktu (jika efektivitas agen menurun saat pola masukan berubah) dan mendeteksi kueri atau situasi tak terduga yang tidak ada dalam data pengujian Anda. Evaluasi ini memberikan gambaran nyata tentang perilaku agen di lapangan. 

Evaluasi online sering mencakup pengumpulan umpan balik implisit dan eksplisit dari pengguna, sebagaimana telah dibahas, dan mungkin juga menjalankan pengujian bayangan atau pengujian A/B (saat versi baru agen berjalan secara paralel untuk dibandingkan dengan versi lama). Tantangannya adalah memperoleh label atau skor yang andal untuk interaksi langsung bisa sulit—Anda mungkin harus mengandalkan umpan balik pengguna atau metrik hilir (seperti apakah pengguna mengeklik hasil). 

### Menggabungkan Keduanya

Evaluasi online dan offline tidak saling meniadakan; keduanya sangat saling melengkapi. Wawasan dari pemantauan online (misalnya, jenis kueri pengguna baru yang sulit ditangani agen) dapat digunakan untuk melengkapi dan meningkatkan dataset pengujian offline. Sebaliknya, agen yang berkinerja baik dalam pengujian offline dapat diterapkan dengan lebih yakin dan dipantau secara online. 

Bahkan, banyak tim menerapkan siklus berikut: 

_evaluasi offline -> terapkan -> pantau secara online -> kumpulkan kasus kegagalan baru -> tambahkan ke dataset offline -> sempurnakan agen -> ulangi_.

## Masalah Umum

Saat menerapkan agen AI ke produksi, Anda mungkin menghadapi berbagai tantangan. Berikut beberapa masalah umum dan kemungkinan solusinya:

| **Masalah**    | **Solusi yang Mungkin**   |
| ------------- | ------------------ |
| Agen AI tidak menjalankan tugas secara konsisten | - Sempurnakan prompt yang diberikan kepada Agen AI; jelaskan tujuan dengan gamblang.<br>- Identifikasi bagian yang dapat dibantu dengan membagi tugas menjadi subtugas dan menanganinya menggunakan beberapa agen. |
| Agen AI terus mengalami perulangan  | - Pastikan syarat dan ketentuan penghentian sudah jelas agar Agen mengetahui kapan proses harus dihentikan.<br>- Untuk tugas kompleks yang memerlukan penalaran dan perencanaan, gunakan model yang lebih besar dan dikhususkan untuk tugas penalaran. |
| Pemanggilan alat oleh Agen AI tidak berjalan dengan baik   | - Uji dan validasi keluaran alat di luar sistem agen.<br>- Sempurnakan parameter, prompt, dan penamaan alat yang telah ditentukan.  |
| Sistem Multi-Agen tidak bekerja secara konsisten | - Sempurnakan prompt yang diberikan kepada setiap agen agar spesifik dan berbeda satu sama lain.<br>- Bangun sistem hierarkis dengan agen "perutean" atau agen pengendali untuk menentukan agen yang tepat. |

Banyak masalah ini dapat diidentifikasi dengan lebih efektif jika observabilitas telah diterapkan. Trace dan metrik yang telah dibahas membantu menentukan dengan tepat di bagian mana dalam alur kerja agen masalah terjadi, sehingga debugging dan optimasi menjadi jauh lebih efisien.

## Mengelola Biaya

Berikut beberapa strategi untuk mengelola biaya penerapan agen AI ke produksi:

**Menggunakan Model yang Lebih Kecil:** Model Bahasa Kecil (SLM) dapat bekerja dengan baik untuk kasus penggunaan agentik tertentu dan sangat mengurangi biaya. Seperti disebutkan sebelumnya, membangun sistem evaluasi untuk menentukan dan membandingkan kinerja dengan model yang lebih besar adalah cara terbaik untuk memahami seberapa baik SLM akan bekerja untuk kasus penggunaan Anda. Pertimbangkan untuk menggunakan SLM untuk tugas yang lebih sederhana seperti klasifikasi intent atau ekstraksi parameter, sambil menggunakan model yang lebih besar untuk penalaran kompleks.

**Menggunakan Model Router:** Strategi serupa adalah menggunakan beragam model dengan berbagai ukuran. Anda dapat menggunakan LLM/SLM atau fungsi serverless untuk merutekan permintaan berdasarkan kompleksitasnya ke model yang paling sesuai. Ini juga akan membantu mengurangi biaya sekaligus memastikan kinerja untuk tugas yang tepat. Misalnya, rutekan kueri sederhana ke model yang lebih kecil dan lebih cepat, dan gunakan model besar yang mahal hanya untuk tugas penalaran kompleks.

**Menyimpan Respons dalam Cache:** Mengidentifikasi permintaan dan tugas yang umum, lalu memberikan respons sebelum permintaan tersebut masuk ke sistem agentik Anda, adalah cara yang baik untuk mengurangi jumlah permintaan serupa. Anda bahkan dapat menerapkan alur untuk mengidentifikasi tingkat kemiripan suatu permintaan dengan permintaan yang tersimpan dalam cache menggunakan model AI yang lebih sederhana. Strategi ini dapat mengurangi biaya secara signifikan untuk pertanyaan umum atau alur kerja yang sering digunakan.

## Mari kita lihat cara kerjanya dalam praktik

Untuk menjalankan [notebook evaluasi Foundry](./code_samples/10-python-agent-framework.ipynb), selesaikan [penyiapan kursus](../00-course-setup/README.md#verify-your-setup). Evaluatornya menggunakan deployment model yang sama dan tidak memerlukan layanan telemetri eksternal.

Di [notebook contoh bagian ini](./code_samples/10-expense_claim-demo.ipynb), kita akan melihat contoh cara menggunakan alat observabilitas untuk memantau dan mengevaluasi agen kita.


### Masih Punya Pertanyaan tentang Agen AI di Lingkungan Produksi?

Bergabunglah dengan [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) untuk bertemu dengan peserta lain, mengikuti sesi konsultasi, dan mendapatkan jawaban atas pertanyaan Anda tentang Agen AI.

## Siap untuk meluncurkannya?

Kini Anda tahu cara mengamati agen dengan trace, span, dan metrik, serta cara mengevaluasinya secara offline dan online. Gagasan ini dikembangkan lebih lanjut dalam pelajaran berikutnya, termasuk Pelajaran 16 tentang deployment dalam skala besar. Untuk kursus terpisah yang mencakup praktik produksi secara menyeluruh pada satu agen, lihat:

**[Membangun Agen AI dari Nol hingga Produksi](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** dirancang untuk diikuti secara berurutan dengan menggunakan satu contoh: agen **Orientasi Developer**. Kursus ini membimbing agen tersebut melalui seluruh siklus hidupnya:

- **Merancang**, lalu **membangun** dengan Microsoft Agent Framework.
- **Mengevaluasi** di Microsoft Foundry, dengan menerapkan gagasan evaluasi offline dan online dari pelajaran ini.
- **Men-deploy** sebagai agen ter-host dan menyiapkannya untuk produksi: tata kelola, memori, kotak alat melalui MCP, dan A2A.

Meskipun kursus ini memperkenalkan konsep produksi dalam beberapa pelajaran, Zero To Production menyatukannya dalam perjalanan menyeluruh dengan satu agen.

## Pelajaran Sebelumnya

[Pola Desain Metakognisi](../09-metacognition/README.md)

## Pelajaran Berikutnya

[Protokol Agentik](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->