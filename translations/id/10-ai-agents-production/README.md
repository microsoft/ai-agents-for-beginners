# Agen AI dalam Produksi: Observabilitas & Evaluasi

[![Agen AI dalam Produksi](../../../translated_images/id/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Seiring agen AI beralih dari prototipe eksperimental ke aplikasi dunia nyata, kemampuan untuk memahami perilakunya, memantau kinerjanya, dan mengevaluasi keluarannya secara sistematis menjadi penting.

## Tujuan Pembelajaran

Setelah menyelesaikan pelajaran ini, Anda akan mengetahui/memahami:
- Konsep inti observabilitas dan evaluasi agen
- Teknik untuk meningkatkan kinerja, biaya, dan efektivitas agen
- Apa yang perlu dievaluasi dan cara mengevaluasi agen AI Anda secara sistematis
- Cara mengendalikan biaya saat menerapkan agen AI ke produksi
- Cara menginstrumentasi agen yang dibuat dengan Microsoft Agent Framework

Tujuannya adalah membekali Anda dengan pengetahuan untuk mengubah agen "kotak hitam" menjadi sistem yang transparan, mudah dikelola, dan dapat diandalkan.

_**Catatan:** Penting untuk menerapkan Agen AI yang aman dan tepercaya. Simak juga pelajaran [Membangun Agen AI yang Tepercaya](../06-building-trustworthy-agents/README.md)._

## Trace dan Span

Alat observabilitas seperti [Langfuse](https://langfuse.com/) atau [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) biasanya merepresentasikan proses agen sebagai trace dan span.

- **Trace** merepresentasikan tugas agen secara lengkap dari awal hingga akhir (seperti menangani kueri pengguna).
- **Span** adalah langkah individual dalam trace (seperti memanggil model bahasa atau mengambil data).

![Pohon trace di Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Tanpa observabilitas, agen AI bisa terasa seperti "kotak hitam"—keadaan internal dan penalarannya tidak transparan, sehingga sulit mendiagnosis masalah atau mengoptimalkan kinerja. Dengan observabilitas, agen menjadi "kotak kaca" yang menawarkan transparansi, hal penting untuk membangun kepercayaan dan memastikan agen beroperasi sebagaimana mestinya.

## Alasan Observabilitas Penting di Lingkungan Produksi

Peralihan agen AI ke lingkungan produksi menghadirkan serangkaian tantangan dan persyaratan baru. Observabilitas bukan lagi sekadar "hal yang bagus untuk dimiliki", melainkan kemampuan yang sangat penting:

*   **Debugging dan Analisis Akar Masalah**: Saat agen gagal atau menghasilkan keluaran yang tidak diharapkan, alat observabilitas menyediakan trace yang diperlukan untuk menemukan sumber kesalahan. Hal ini sangat penting pada agen kompleks yang mungkin melibatkan beberapa panggilan LLM, interaksi dengan alat, dan logika kondisional.
*   **Pengelolaan Latensi dan Biaya**: Agen AI sering mengandalkan LLM dan API eksternal lainnya yang ditagih per token atau per panggilan. Observabilitas memungkinkan pelacakan panggilan tersebut secara akurat, sehingga membantu mengidentifikasi operasi yang sangat lambat atau mahal. Dengan demikian, tim dapat mengoptimalkan prompt, memilih model yang lebih efisien, atau merancang ulang alur kerja untuk mengelola biaya operasional dan memastikan pengalaman pengguna yang baik.
*   **Kepercayaan, Keamanan, dan Kepatuhan**: Dalam banyak aplikasi, penting untuk memastikan bahwa agen berperilaku dengan aman dan etis. Observabilitas menyediakan jejak audit tindakan dan keputusan agen. Jejak ini dapat digunakan untuk mendeteksi dan mengurangi masalah seperti injeksi prompt, pembuatan konten berbahaya, atau penanganan informasi identitas pribadi (PII) yang keliru. Misalnya, Anda dapat meninjau trace untuk memahami alasan agen memberikan respons tertentu atau menggunakan alat tertentu.
*   **Siklus Peningkatan Berkelanjutan**: Data observabilitas merupakan landasan proses pengembangan iteratif. Dengan memantau kinerja agen di dunia nyata, tim dapat mengidentifikasi area yang perlu ditingkatkan, mengumpulkan data untuk penyempurnaan model, dan memvalidasi dampak perubahan. Hal ini menciptakan siklus umpan balik ketika wawasan dari produksi melalui evaluasi online menginformasikan eksperimen dan penyempurnaan offline, sehingga kinerja agen terus meningkat.

## Metrik Utama yang Perlu Dilacak

Untuk memantau dan memahami perilaku agen, berbagai metrik dan sinyal perlu dilacak. Meskipun metrik spesifik dapat bervariasi berdasarkan tujuan agen, beberapa metrik penting secara universal.

Berikut beberapa metrik paling umum yang dipantau oleh alat observabilitas:

**Latensi:** Seberapa cepat agen merespons? Waktu tunggu yang lama berdampak negatif pada pengalaman pengguna. Anda sebaiknya mengukur latensi tugas dan setiap langkah dengan melacak proses agen. Misalnya, agen yang membutuhkan 20 detik untuk semua panggilan model dapat dipercepat dengan menggunakan model yang lebih cepat atau menjalankan panggilan model secara paralel.

**Biaya:** Berapa biaya untuk setiap proses agen? Agen AI mengandalkan panggilan LLM yang ditagih per token atau API eksternal. Penggunaan alat yang sering atau banyak prompt dapat meningkatkan biaya dengan cepat. Misalnya, jika agen memanggil LLM lima kali untuk peningkatan kualitas yang kecil, Anda harus menilai apakah biayanya sepadan atau apakah jumlah panggilan dapat dikurangi atau model yang lebih murah dapat digunakan. Pemantauan waktu nyata juga dapat membantu mengidentifikasi lonjakan yang tidak terduga (misalnya, bug yang menyebabkan perulangan API secara berlebihan).

**Kesalahan Permintaan:** Berapa banyak permintaan yang gagal diproses oleh agen? Ini dapat mencakup kesalahan API atau panggilan alat yang gagal. Untuk membuat agen Anda lebih tangguh terhadap hal-hal ini di lingkungan produksi, Anda dapat menyiapkan mekanisme fallback atau percobaan ulang. Misalnya, jika penyedia LLM A tidak berfungsi, Anda beralih ke penyedia LLM B sebagai cadangan.

**Umpan Balik Pengguna:** Penerapan evaluasi langsung oleh pengguna memberikan wawasan berharga. Ini dapat mencakup penilaian eksplisit (👍suka/👎tidak suka, ⭐1-5 bintang) atau komentar tertulis. Umpan balik negatif yang konsisten seharusnya menjadi peringatan karena menandakan bahwa agen tidak berfungsi sebagaimana mestinya.

**Umpan Balik Implisit Pengguna:** Perilaku pengguna memberikan umpan balik tidak langsung meski tanpa penilaian eksplisit. Ini dapat mencakup merumuskan ulang pertanyaan dengan segera, mengajukan pertanyaan berulang kali, atau mengeklik tombol coba lagi. Misalnya, jika Anda melihat pengguna berulang kali mengajukan pertanyaan yang sama, ini menandakan bahwa agen tidak berfungsi sebagaimana mestinya.

**Akurasi:** Seberapa sering agen menghasilkan keluaran yang benar atau diinginkan? Definisi akurasi bervariasi (misalnya, ketepatan pemecahan masalah, akurasi pengambilan informasi, kepuasan pengguna). Langkah pertama adalah menentukan seperti apa keberhasilan agen Anda. Anda dapat melacak akurasi melalui pemeriksaan otomatis, skor evaluasi, atau label penyelesaian tugas. Misalnya, menandai trace sebagai "berhasil" atau "gagal".

**Metrik Evaluasi Otomatis:** Anda juga dapat menyiapkan evaluasi otomatis. Misalnya, Anda dapat menggunakan LLM untuk memberi skor pada keluaran agen, seperti menilai apakah keluaran tersebut bermanfaat, akurat, atau tidak. Ada pula beberapa pustaka sumber terbuka yang membantu Anda menilai berbagai aspek agen. Misalnya, [RAGAS](https://docs.ragas.io/) untuk agen RAG atau [LLM Guard](https://github.com/protectai/llm-guard) untuk mendeteksi bahasa berbahaya atau injeksi prompt.

Dalam praktiknya, kombinasi metrik ini memberikan cakupan terbaik tentang kondisi agen AI. Dalam [notebook contoh](./code_samples/10-expense_claim-demo.ipynb) bab ini, kami akan menunjukkan seperti apa metrik ini dalam contoh nyata, tetapi terlebih dahulu, kita akan mempelajari seperti apa alur kerja evaluasi pada umumnya.

## Instrumentasikan Agen Anda

Untuk mengumpulkan data pelacakan, Anda perlu menginstrumentasi kode. Tujuannya adalah menginstrumentasi kode agen agar menghasilkan trace dan metrik yang dapat ditangkap, diproses, dan divisualisasikan oleh platform observabilitas.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) telah muncul sebagai standar industri untuk observabilitas LLM. OpenTelemetry menyediakan sekumpulan API, SDK, dan alat untuk menghasilkan, mengumpulkan, dan mengekspor data telemetri.

Ada banyak pustaka instrumentasi yang membungkus kerangka kerja agen yang sudah ada dan memudahkan ekspor span OpenTelemetry ke alat observabilitas. Microsoft Agent Framework terintegrasi secara bawaan dengan OpenTelemetry. Berikut adalah contoh instrumentasi agen MAF:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

[Notebook contoh](./code_samples/10-expense_claim-demo.ipynb) dalam bab ini akan mendemonstrasikan cara menginstrumentasi agen MAF Anda.

**Pembuatan Span Manual:** Meskipun pustaka instrumentasi menyediakan landasan yang baik, sering kali diperlukan informasi yang lebih terperinci atau khusus. Anda dapat membuat span secara manual untuk menambahkan logika aplikasi khusus. Lebih penting lagi, span tersebut dapat memperkaya span yang dibuat secara otomatis maupun manual dengan atribut khusus (juga dikenal sebagai tag atau metadata). Atribut ini dapat mencakup data khusus bisnis, komputasi perantara, atau konteks apa pun yang berguna untuk debugging atau analisis, seperti `user_id`, `session_id`, atau `model_version`.

Contoh pembuatan trace dan span secara manual dengan [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3):

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Evaluasi Agen

Observabilitas memberikan metrik, tetapi evaluasi adalah proses menganalisis data tersebut (dan melakukan pengujian) untuk menentukan kinerja agen AI dan cara meningkatkannya. Dengan kata lain, setelah memiliki trace dan metrik tersebut, bagaimana Anda menggunakannya untuk menilai agen dan mengambil keputusan?

Evaluasi rutin penting karena agen AI sering kali bersifat nondeterministik dan dapat berubah (melalui pembaruan atau pergeseran perilaku model)—tanpa evaluasi, Anda tidak akan tahu apakah "agen cerdas" Anda benar-benar menjalankan tugasnya dengan baik atau justru mengalami penurunan kinerja.

Ada dua kategori evaluasi untuk agen AI: **evaluasi online** dan **evaluasi offline**. Keduanya bermanfaat dan saling melengkapi. Biasanya, kita memulai dengan evaluasi offline karena ini adalah langkah minimum yang diperlukan sebelum menerapkan agen apa pun.

### Evaluasi Offline

![Item set data di Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Evaluasi ini dilakukan terhadap agen dalam lingkungan terkendali, biasanya menggunakan set data pengujian, bukan kueri pengguna langsung. Anda menggunakan set data terkurasi yang hasil keluaran atau perilaku benarnya sudah diketahui, lalu menjalankan agen dengan data tersebut.

Misalnya, jika Anda membuat agen untuk soal cerita matematika, Anda mungkin memiliki [set data pengujian](https://huggingface.co/datasets/openai/gsm8k) berisi 100 soal dengan jawaban yang sudah diketahui. Evaluasi offline sering dilakukan selama pengembangan (dan dapat menjadi bagian dari pipeline CI/CD) untuk memeriksa peningkatan atau mencegah regresi. Manfaatnya adalah **evaluasi ini dapat diulang dan menghasilkan metrik akurasi yang jelas karena Anda memiliki kebenaran dasar**. Anda juga dapat menyimulasikan kueri pengguna dan mengukur respons agen berdasarkan jawaban ideal atau menggunakan metrik otomatis seperti yang dijelaskan di atas.

Tantangan utama evaluasi offline adalah memastikan set data pengujian Anda lengkap dan tetap relevan—agen mungkin berkinerja baik pada set pengujian tetap, tetapi menghadapi kueri yang sangat berbeda di lingkungan produksi. Oleh karena itu, Anda sebaiknya memperbarui set pengujian dengan kasus tepi dan contoh baru yang mencerminkan skenario dunia nyata​. Gabungan kasus “uji asap” berukuran kecil dan set evaluasi yang lebih besar akan bermanfaat: set kecil untuk pemeriksaan cepat dan set yang lebih besar untuk metrik kinerja yang lebih luas​.

### Evaluasi Online

![Ikhtisar metrik observabilitas](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Evaluasi ini mengacu pada evaluasi agen di lingkungan langsung dan dunia nyata, yaitu selama penggunaan sebenarnya di lingkungan produksi. Evaluasi online mencakup pemantauan kinerja agen dalam interaksi pengguna nyata dan analisis hasil secara berkelanjutan.

Misalnya, Anda dapat melacak tingkat keberhasilan, skor kepuasan pengguna, atau metrik lainnya pada lalu lintas langsung. Keunggulan evaluasi online adalah **mampu menangkap hal-hal yang mungkin tidak Anda antisipasi dalam lingkungan laboratorium**—Anda dapat mengamati pergeseran model dari waktu ke waktu (jika efektivitas agen menurun seiring perubahan pola input) dan menemukan kueri atau situasi tak terduga yang tidak ada dalam data pengujian​. Evaluasi ini memberikan gambaran nyata tentang perilaku agen di dunia nyata.

Evaluasi online sering kali mencakup pengumpulan umpan balik implisit dan eksplisit dari pengguna, seperti yang telah dibahas, dan mungkin juga menjalankan pengujian bayangan atau pengujian A/B (ketika versi agen baru berjalan secara paralel untuk dibandingkan dengan versi lama). Tantangannya adalah mendapatkan label atau skor yang andal untuk interaksi langsung bisa jadi sulit—Anda mungkin mengandalkan umpan balik pengguna atau metrik hilir (misalnya, apakah pengguna mengeklik hasil).

### Menggabungkan Keduanya

Evaluasi online dan offline tidak saling meniadakan; keduanya sangat saling melengkapi. Wawasan dari pemantauan online (misalnya, jenis kueri pengguna baru yang membuat kinerja agen buruk) dapat digunakan untuk melengkapi dan meningkatkan set data pengujian offline. Sebaliknya, agen yang berkinerja baik dalam pengujian offline dapat diterapkan dengan lebih yakin dan dipantau secara online.

Bahkan, banyak tim menerapkan siklus berikut:

_evaluasi offline -> terapkan -> pantau online -> kumpulkan kasus kegagalan baru -> tambahkan ke set data offline -> sempurnakan agen -> ulangi_.

## Masalah Umum

Saat menerapkan agen AI ke produksi, Anda mungkin menghadapi berbagai tantangan. Berikut beberapa masalah umum dan solusi yang mungkin:

| **Masalah**    | **Solusi yang Mungkin**   |
| ------------- | ------------------ |
| Agen AI tidak menjalankan tugas secara konsisten | - Sempurnakan prompt yang diberikan kepada Agen AI; jelaskan tujuan dengan gamblang.<br>- Identifikasi apakah membagi tugas menjadi subtugas dan menanganinya dengan beberapa agen dapat membantu. |
| Agen AI terus-menerus terjebak dalam perulangan  | - Pastikan Anda memiliki ketentuan dan kondisi penghentian yang jelas agar Agen mengetahui kapan harus menghentikan proses.<br>- Untuk tugas kompleks yang memerlukan penalaran dan perencanaan, gunakan model yang lebih besar dan dikhususkan untuk tugas penalaran. |
| Panggilan alat oleh Agen AI tidak berfungsi dengan baik   | - Uji dan validasi keluaran alat di luar sistem agen.<br>- Sempurnakan parameter, prompt, dan penamaan alat yang telah ditentukan.  |
| Sistem Multi-Agen tidak berkinerja secara konsisten | - Sempurnakan prompt yang diberikan kepada setiap agen untuk memastikan prompt tersebut spesifik dan berbeda satu sama lain.<br>- Bangun sistem hierarkis menggunakan agen "perutean" atau pengendali untuk menentukan agen mana yang tepat. |

Banyak masalah ini dapat diidentifikasi dengan lebih efektif jika observabilitas diterapkan. Trace dan metrik yang telah kita bahas sebelumnya membantu menemukan secara tepat bagian alur kerja agen tempat masalah terjadi, sehingga debugging dan pengoptimalan jauh lebih efisien.

## Mengelola Biaya

Berikut beberapa strategi untuk mengelola biaya penerapan agen AI ke produksi:

**Menggunakan Model yang Lebih Kecil:** Model Bahasa Kecil (SLM) dapat bekerja dengan baik pada kasus penggunaan agenik tertentu dan akan mengurangi biaya secara signifikan. Seperti yang disebutkan sebelumnya, membangun sistem evaluasi untuk menentukan dan membandingkan kinerja dengan model yang lebih besar adalah cara terbaik untuk memahami seberapa baik SLM akan bekerja untuk kasus penggunaan Anda. Pertimbangkan untuk menggunakan SLM untuk tugas yang lebih sederhana seperti klasifikasi intent atau ekstraksi parameter, sementara model yang lebih besar digunakan untuk penalaran kompleks.

**Menggunakan Model Router:** Strategi serupa adalah menggunakan beragam model dengan berbagai ukuran. Anda dapat menggunakan LLM/SLM atau fungsi tanpa server untuk merutekan permintaan berdasarkan kompleksitas ke model yang paling sesuai. Ini juga akan membantu mengurangi biaya sekaligus memastikan kinerja pada tugas yang tepat. Misalnya, rutekan kueri sederhana ke model yang lebih kecil dan lebih cepat, dan gunakan model besar yang mahal hanya untuk tugas penalaran kompleks.

**Melakukan Cache Respons:** Mengidentifikasi permintaan dan tugas yang umum, lalu menyediakan responsnya sebelum diproses oleh sistem agenik Anda merupakan cara yang baik untuk mengurangi volume permintaan serupa. Anda bahkan dapat menerapkan alur untuk mengidentifikasi seberapa mirip suatu permintaan dengan permintaan yang tersimpan dalam cache menggunakan model AI yang lebih sederhana. Strategi ini dapat mengurangi biaya secara signifikan untuk pertanyaan yang sering diajukan atau alur kerja umum.

## Mari kita lihat cara kerjanya dalam praktik

Untuk menjalankan [notebook evaluasi Foundry](./code_samples/10-python-agent-framework.ipynb), selesaikan [penyiapan kursus](../00-course-setup/README.md#verify-your-setup). Evaluatornya menggunakan deployment model yang sama dan tidak memerlukan layanan telemetri eksternal.

Dalam [contoh notebook bagian ini](./code_samples/10-expense_claim-demo.ipynb), kita akan melihat contoh cara menggunakan alat observabilitas untuk memantau dan mengevaluasi agen kita.


### Punya Pertanyaan Lain tentang Agen AI dalam Produksi?

Bergabunglah dengan [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) untuk bertemu dengan peserta lain, mengikuti jam konsultasi, dan mendapatkan jawaban atas pertanyaan Anda tentang Agen AI.

## Pelajaran Sebelumnya

[Pola Desain Metakognisi](../09-metacognition/README.md)

## Pelajaran Berikutnya

[Protokol Agenik](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->