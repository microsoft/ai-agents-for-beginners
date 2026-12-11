# Agen AI dalam Produksi: Observabilitas & Evaluasi

[![Agen AI dalam Produksi](../../../translated_images/id/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Saat agen AI beralih dari prototipe eksperimental ke aplikasi dunia nyata, kemampuan untuk memahami perilakunya, memantau kinerjanya, dan mengevaluasi keluarannya secara sistematis menjadi penting.

## Tujuan Pembelajaran

Setelah menyelesaikan pelajaran ini, Anda akan mengetahui cara/memahami:
- Konsep inti observabilitas dan evaluasi agen
- Teknik untuk meningkatkan kinerja, biaya, dan efektivitas agen
- Hal yang perlu dievaluasi dari agen AI Anda dan cara mengevaluasinya secara sistematis
- Cara mengendalikan biaya saat menerapkan agen AI ke produksi
- Cara menginstrumentasi agen yang dibuat dengan Microsoft Agent Framework

Tujuannya adalah membekali Anda dengan pengetahuan untuk mengubah agen "kotak hitam" menjadi sistem transparan, mudah dikelola, dan andal.

_**Catatan:** Penting untuk menerapkan Agen AI yang aman dan tepercaya. Lihat juga pelajaran [Membangun Agen AI yang Tepercaya](../06-building-trustworthy-agents/README.md) ini._

## Trace dan Span

Alat observabilitas seperti [Langfuse](https://langfuse.com/) atau [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) biasanya merepresentasikan proses agen sebagai trace dan span.

- **Trace** merepresentasikan tugas agen secara menyeluruh dari awal hingga akhir (seperti menangani kueri pengguna).
- **Span** adalah langkah-langkah individual dalam trace (seperti memanggil model bahasa atau mengambil data).

![Pohon trace di Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Tanpa observabilitas, agen AI bisa terasa seperti "kotak hitam"—keadaan internal dan penalarannya tidak transparan, sehingga masalah sulit didiagnosis dan kinerja sulit dioptimalkan. Dengan observabilitas, agen menjadi "kotak kaca" yang menawarkan transparansi penting untuk membangun kepercayaan dan memastikan agen beroperasi sebagaimana mestinya. 

## Mengapa Observabilitas Penting di Lingkungan Produksi

Peralihan agen AI ke lingkungan produksi menghadirkan serangkaian tantangan dan persyaratan baru. Observabilitas bukan lagi sekadar "nilai tambah", melainkan kemampuan penting:

*   **Debugging dan Analisis Akar Penyebab**: Saat agen gagal atau menghasilkan keluaran yang tidak diharapkan, alat observabilitas menyediakan trace yang diperlukan untuk menemukan sumber kesalahan. Hal ini sangat penting untuk agen kompleks yang mungkin melibatkan beberapa panggilan LLM, interaksi dengan alat, dan logika kondisional.
*   **Pengelolaan Latensi dan Biaya**: Agen AI sering mengandalkan LLM dan API eksternal lain yang ditagih per token atau per panggilan. Observabilitas memungkinkan pelacakan panggilan ini secara akurat, sehingga operasi yang terlalu lambat atau mahal dapat diketahui. Dengan begitu, tim dapat mengoptimalkan prompt, memilih model yang lebih efisien, atau merancang ulang alur kerja untuk mengelola biaya operasional dan memastikan pengalaman pengguna yang baik.
*   **Kepercayaan, Keamanan, dan Kepatuhan**: Dalam banyak aplikasi, penting untuk memastikan bahwa agen berperilaku aman dan etis. Observabilitas menyediakan jejak audit atas tindakan dan keputusan agen. Jejak ini dapat digunakan untuk mendeteksi dan mengurangi masalah seperti prompt injection, pembuatan konten berbahaya, atau penanganan informasi identitas pribadi yang keliru (PII). Misalnya, Anda dapat meninjau trace untuk memahami alasan agen memberikan respons tertentu atau menggunakan alat tertentu.
*   **Siklus Peningkatan Berkelanjutan**: Data observabilitas merupakan dasar proses pengembangan yang iteratif. Dengan memantau kinerja agen di dunia nyata, tim dapat mengidentifikasi area yang perlu ditingkatkan, mengumpulkan data untuk penyempurnaan model, dan memvalidasi dampak perubahan. Hal ini menciptakan siklus umpan balik: wawasan dari evaluasi online di produksi menjadi masukan bagi eksperimen dan penyempurnaan offline, sehingga kinerja agen terus meningkat.

## Metrik Utama yang Perlu Dilacak

Untuk memantau dan memahami perilaku agen, beragam metrik dan sinyal perlu dilacak. Metrik spesifik mungkin berbeda bergantung pada tujuan agen, tetapi beberapa metrik penting untuk semua agen.

Berikut beberapa metrik paling umum yang dipantau oleh alat observabilitas:

**Latensi:** Seberapa cepat agen merespons? Waktu tunggu yang lama berdampak negatif pada pengalaman pengguna. Ukur latensi tugas dan langkah individual dengan melakukan tracing pada proses agen. Misalnya, agen yang membutuhkan waktu 20 detik untuk semua panggilan model dapat dipercepat dengan menggunakan model yang lebih cepat atau menjalankan panggilan model secara paralel.

**Biaya:** Berapa biaya untuk setiap proses agen? Agen AI mengandalkan panggilan LLM yang ditagih per token atau API eksternal. Penggunaan alat yang sering atau banyak prompt dapat meningkatkan biaya dengan cepat. Misalnya, jika agen memanggil LLM lima kali demi peningkatan kualitas yang kecil, Anda perlu menilai apakah biayanya sepadan atau apakah jumlah panggilan dapat dikurangi atau model yang lebih murah dapat digunakan. Pemantauan waktu nyata juga dapat membantu mengidentifikasi lonjakan tak terduga (misalnya bug yang menyebabkan perulangan API berlebihan).

**Kesalahan Permintaan:** Berapa banyak permintaan yang gagal ditangani agen? Ini dapat mencakup kesalahan API atau kegagalan pemanggilan alat. Agar agen lebih tangguh terhadap masalah ini di lingkungan produksi, Anda dapat menyiapkan mekanisme fallback atau percobaan ulang. Misalnya, jika penyedia LLM A tidak tersedia, Anda beralih ke penyedia LLM B sebagai cadangan.

**Umpan Balik Pengguna:** Menerapkan evaluasi langsung dari pengguna memberikan wawasan berharga. Ini dapat mencakup penilaian eksplisit (👍suka/👎tidak suka, ⭐1–5 bintang) atau komentar tertulis. Umpan balik negatif yang konsisten seharusnya menjadi peringatan karena menandakan agen tidak berfungsi sebagaimana mestinya. 

**Umpan Balik Implisit Pengguna:** Perilaku pengguna memberikan umpan balik tidak langsung meskipun tanpa penilaian eksplisit. Ini dapat mencakup pengguna yang langsung mengubah pertanyaan, mengajukan pertanyaan berulang kali, atau mengeklik tombol coba lagi. Misalnya, jika pengguna terus-menerus mengajukan pertanyaan yang sama, itu menandakan agen tidak berfungsi sebagaimana mestinya.

**Akurasi:** Seberapa sering agen menghasilkan keluaran yang benar atau sesuai harapan? Definisi akurasi bervariasi (misalnya, ketepatan pemecahan masalah, akurasi pengambilan informasi, kepuasan pengguna). Langkah pertama adalah menentukan seperti apa keberhasilan agen Anda. Anda dapat melacak akurasi melalui pemeriksaan otomatis, skor evaluasi, atau label penyelesaian tugas. Misalnya, tandai trace sebagai "berhasil" atau "gagal". 

**Metrik Evaluasi Otomatis:** Anda juga dapat menyiapkan evaluasi otomatis. Misalnya, Anda dapat menggunakan LLM untuk menilai keluaran agen, seperti apakah keluaran tersebut membantu, akurat, atau tidak. Ada pula beberapa pustaka sumber terbuka yang membantu menilai berbagai aspek agen. Misalnya, [RAGAS](https://docs.ragas.io/) untuk agen RAG atau [LLM Guard](https://github.com/protectai/llm-guard) untuk mendeteksi bahasa berbahaya atau prompt injection. 

Dalam praktiknya, kombinasi metrik ini memberikan cakupan terbaik untuk mengetahui kondisi agen AI. Dalam [notebook contoh](./code_samples/10-expense_claim-demo.ipynb)di bab ini, kami akan menunjukkan seperti apa metrik ini dalam contoh nyata. Namun, sebelumnya kita akan mempelajari alur kerja evaluasi yang umum.

## Instrumentasikan Agen Anda

Untuk mengumpulkan data tracing, Anda perlu menginstrumentasi kode. Tujuannya adalah menginstrumentasi kode agen agar menghasilkan trace dan metrik yang dapat ditangkap, diproses, dan divisualisasikan oleh platform observabilitas.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) telah menjadi standar industri untuk observabilitas LLM. OpenTelemetry menyediakan serangkaian API, SDK, dan alat untuk menghasilkan, mengumpulkan, dan mengekspor data telemetri. 

Ada banyak pustaka instrumentasi yang membungkus framework agen yang sudah ada dan memudahkan ekspor span OpenTelemetry ke alat observabilitas. Microsoft Agent Framework terintegrasi dengan OpenTelemetry secara bawaan. Berikut contoh instrumentasi agen MAF:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Buku [notebook contoh](./code_samples/10-expense_claim-demo.ipynb) di bab ini akan menunjukkan cara menginstrumentasi agen MAF Anda.

**Pembuatan Span Manual:** Pustaka instrumentasi menyediakan dasar yang baik, tetapi sering kali dibutuhkan informasi yang lebih terperinci atau khusus. Anda dapat membuat span secara manual untuk menambahkan logika aplikasi khusus. Yang lebih penting, span tersebut dapat memperkaya span yang dibuat secara otomatis atau manual dengan atribut khusus (yang juga dikenal sebagai tag atau metadata). Atribut ini dapat mencakup data khusus bisnis, komputasi perantara, atau konteks apa pun yang mungkin berguna untuk debugging atau analisis, seperti `user_id`, `session_id`, atau `model_version`.

Contoh pembuatan trace dan span secara manual dengan [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Evaluasi Agen

Observabilitas memberi kita metrik, sedangkan evaluasi adalah proses menganalisis data tersebut (dan menjalankan pengujian) untuk menentukan seberapa baik kinerja agen AI dan cara meningkatkannya. Dengan kata lain, setelah memiliki trace dan metrik tersebut, bagaimana Anda menggunakannya untuk menilai agen dan mengambil keputusan? 

Evaluasi berkala penting karena agen AI sering kali bersifat nondeterministik dan dapat berubah (akibat pembaruan atau pergeseran perilaku model) — tanpa evaluasi, Anda tidak akan tahu apakah "agen cerdas" Anda benar-benar menjalankan tugasnya dengan baik atau justru mengalami penurunan kinerja.

Ada dua kategori evaluasi untuk agen AI: **evaluasi online** dan **evaluasi offline**. Keduanya bermanfaat dan saling melengkapi. Biasanya kita memulai dengan evaluasi offline, karena ini adalah langkah minimum yang diperlukan sebelum menerapkan agen apa pun.

### Evaluasi Offline

![Item himpunan data di Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Evaluasi ini dilakukan dalam lingkungan terkendali, biasanya menggunakan himpunan data pengujian, bukan kueri pengguna langsung. Anda menggunakan himpunan data yang telah dikurasi dengan keluaran yang diharapkan atau perilaku yang benar, lalu menjalankan agen pada data tersebut. 

Misalnya, jika Anda membuat agen untuk soal cerita matematika, Anda mungkin memiliki [himpunan data pengujian](https://huggingface.co/datasets/openai/gsm8k) berisi 100 soal dengan jawaban yang sudah diketahui. Evaluasi offline biasanya dilakukan selama pengembangan (dan dapat menjadi bagian dari pipeline CI/CD) untuk memeriksa peningkatan atau mencegah regresi. Keuntungannya adalah evaluasi ini **dapat diulang dan menghasilkan metrik akurasi yang jelas karena Anda memiliki data acuan**. Anda juga dapat menyimulasikan kueri pengguna dan mengukur respons agen berdasarkan jawaban ideal atau menggunakan metrik otomatis seperti yang dijelaskan di atas. 

Tantangan utama evaluasi offline adalah memastikan himpunan data pengujian Anda menyeluruh dan tetap relevan—agen mungkin berkinerja baik pada himpunan pengujian tetap, tetapi menghadapi kueri yang sangat berbeda di lingkungan produksi. Karena itu, Anda perlu memperbarui himpunan pengujian dengan kasus tepi dan contoh baru yang mencerminkan situasi dunia nyata. Kombinasi kasus "smoke test" kecil dan himpunan evaluasi yang lebih besar akan bermanfaat: himpunan kecil untuk pemeriksaan cepat dan himpunan besar untuk metrik kinerja yang lebih menyeluruh.

### Evaluasi Online 

![Ringkasan metrik observabilitas](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Evaluasi ini mengacu pada penilaian agen di lingkungan nyata, yaitu selama penggunaan aktual di lingkungan produksi. Evaluasi online mencakup pemantauan kinerja agen dalam interaksi nyata dengan pengguna dan analisis hasil secara berkelanjutan. 

Misalnya, Anda dapat melacak tingkat keberhasilan, skor kepuasan pengguna, atau metrik lain pada lalu lintas langsung. Keunggulan evaluasi online adalah evaluasi ini **menangkap hal-hal yang mungkin tidak Anda perkirakan dalam lingkungan pengujian** — Anda dapat mengamati pergeseran model seiring waktu (jika efektivitas agen menurun karena pola masukan berubah) dan mendeteksi kueri atau situasi tak terduga yang tidak ada dalam data pengujian Anda. Evaluasi online memberikan gambaran nyata tentang perilaku agen di dunia nyata. 

Evaluasi online sering kali mencakup pengumpulan umpan balik pengguna implisit dan eksplisit, seperti yang telah dibahas, serta kemungkinan menjalankan pengujian shadow atau pengujian A/B (saat versi baru agen berjalan secara paralel untuk dibandingkan dengan versi lama). Tantangannya adalah memperoleh label atau skor yang andal untuk interaksi langsung bisa sulit—Anda mungkin harus mengandalkan umpan balik pengguna atau metrik lanjutan (seperti apakah pengguna mengeklik hasilnya). 

### Menggabungkan Keduanya

Evaluasi online dan offline tidak saling meniadakan; keduanya sangat saling melengkapi. Wawasan dari pemantauan online (misalnya jenis kueri pengguna baru yang sulit ditangani agen) dapat digunakan untuk melengkapi dan meningkatkan himpunan data pengujian offline. Sebaliknya, agen yang berkinerja baik dalam pengujian offline dapat diterapkan dan dipantau secara online dengan lebih yakin. 

Bahkan, banyak tim menerapkan siklus berikut: 

_evaluasi offline -> terapkan -> pantau secara online -> kumpulkan kasus kegagalan baru -> tambahkan ke himpunan data offline -> sempurnakan agen -> ulangi_.

## Masalah Umum

Saat menerapkan agen AI ke produksi, Anda mungkin menghadapi berbagai tantangan. Berikut beberapa masalah umum dan solusi yang mungkin dilakukan:

| **Masalah**    | **Solusi yang Mungkin**   |
| ------------- | ------------------ |
| Agen AI tidak menjalankan tugas secara konsisten | - Sempurnakan prompt yang diberikan kepada Agen AI; jelaskan tujuannya dengan gamblang.<br>- Tentukan apakah pembagian tugas menjadi subtugas dan penanganannya oleh beberapa agen dapat membantu. |
| Agen AI terus mengalami perulangan  | - Pastikan syarat dan ketentuan penghentian proses sudah jelas agar Agen mengetahui kapan harus berhenti.<br>- Untuk tugas kompleks yang memerlukan penalaran dan perencanaan, gunakan model yang lebih besar dan dikhususkan untuk tugas penalaran. |
| Pemanggilan alat oleh Agen AI tidak berjalan dengan baik   | - Uji dan validasi keluaran alat di luar sistem agen.<br>- Sempurnakan parameter, prompt, dan penamaan alat yang telah ditentukan.  |
| Sistem Multi-Agent tidak bekerja secara konsisten | - Sempurnakan prompt untuk setiap agen agar spesifik dan berbeda satu sama lain.<br>- Bangun sistem hierarkis dengan agen "perutean" atau pengontrol untuk menentukan agen yang tepat. |

Banyak masalah ini dapat diidentifikasi dengan lebih efektif jika observabilitas diterapkan. Trace dan metrik yang telah dibahas membantu menemukan secara tepat bagian alur kerja agen tempat masalah terjadi, sehingga debugging dan pengoptimalan menjadi jauh lebih efisien.

## Mengelola Biaya

Berikut beberapa strategi untuk mengelola biaya penerapan agen AI ke produksi:

**Menggunakan Model yang Lebih Kecil:** Model Bahasa Kecil (SLM) dapat bekerja dengan baik untuk kasus penggunaan agentik tertentu dan akan mengurangi biaya secara signifikan. Seperti disebutkan sebelumnya, membangun sistem evaluasi untuk menentukan dan membandingkan kinerjanya dengan model yang lebih besar adalah cara terbaik untuk memahami seberapa baik SLM akan bekerja untuk kasus penggunaan Anda. Pertimbangkan untuk menggunakan SLM untuk tugas yang lebih sederhana seperti klasifikasi intent atau ekstraksi parameter, sambil menggunakan model yang lebih besar untuk penalaran kompleks.

**Menggunakan Model Router:** Strategi serupa adalah menggunakan beragam model dengan berbagai ukuran. Anda dapat menggunakan LLM/SLM atau fungsi tanpa server untuk merutekan permintaan berdasarkan kompleksitas ke model yang paling sesuai. Ini juga akan membantu mengurangi biaya sekaligus memastikan kinerja yang baik pada tugas yang tepat. Misalnya, rutekan kueri sederhana ke model yang lebih kecil dan lebih cepat, dan gunakan model besar yang mahal hanya untuk tugas penalaran kompleks.

**Menyimpan Respons dalam Cache:** Mengidentifikasi permintaan dan tugas yang umum, lalu memberikan respons sebelum permintaan tersebut diproses oleh sistem agentik Anda, adalah cara yang baik untuk mengurangi jumlah permintaan serupa. Anda bahkan dapat menerapkan alur untuk mengidentifikasi seberapa mirip suatu permintaan dengan permintaan yang tersimpan dalam cache menggunakan model AI yang lebih sederhana. Strategi ini dapat mengurangi biaya secara signifikan untuk pertanyaan yang sering diajukan atau alur kerja umum.

## Mari kita lihat cara kerjanya dalam praktik

Untuk menjalankan [notebook evaluasi Foundry](./code_samples/10-python-agent-framework.ipynb), selesaikan [penyiapan kursus](../00-course-setup/README.md#verify-your-setup). Evaluatornya menggunakan deployment model yang sama dan tidak memerlukan layanan telemetri eksternal.

Di [notebook contoh di bagian ini](./code_samples/10-expense_claim-demo.ipynb), kita akan melihat contoh cara menggunakan alat observabilitas untuk memantau dan mengevaluasi agen kita.


### Masih Punya Pertanyaan tentang AI Agents di Lingkungan Produksi?

Bergabunglah dengan [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) untuk bertemu dengan peserta lain, mengikuti sesi konsultasi, dan mendapatkan jawaban atas pertanyaan Anda tentang AI Agents.

## Siap meluncurkan?

Kini Anda tahu cara mengamati agen menggunakan trace, span, dan metrik, serta cara mengevaluasinya secara offline dan online. Gagasan-gagasan ini akan dikembangkan dalam pelajaran selanjutnya, termasuk Pelajaran 16 tentang deployment dalam skala besar. Untuk kursus terpisah dari awal hingga akhir yang menggabungkan praktik produksi dalam satu agen, lihat:

**[Membangun AI Agents dari Nol hingga Produksi](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** dirancang untuk diikuti secara berurutan, dengan menggunakan satu contoh: agen **Developer Onboarding**. Kursus ini memandu agen tersebut melalui seluruh siklus hidupnya:

- **Rancang**, lalu **bangun** dengan Microsoft Agent Framework.
- **Evaluasi** di Microsoft Foundry, dengan menerapkan gagasan evaluasi offline dan online dari pelajaran ini.
- **Deploy** sebagai agen yang di-hosting dan siapkan untuk produksi: tata kelola, memori, perangkat bantu melalui MCP, dan A2A.

Kursus ini memperkenalkan konsep produksi dalam beberapa pelajaran, sedangkan Zero To Production menyatukannya dalam perjalanan menyeluruh dengan satu agen.

## Pelajaran Sebelumnya

[Pola Desain Metakognisi](../09-metacognition/README.md)

## Pelajaran Berikutnya

[Protokol Agentik](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->