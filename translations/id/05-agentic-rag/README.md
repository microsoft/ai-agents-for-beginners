[![Agentic RAG](../../../translated_images/id/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Klik gambar di atas untuk menonton video pelajaran ini)_

# Agentic RAG

Pelajaran ini memberikan gambaran menyeluruh tentang Retrieval-Augmented Generation Agentik (Agentic RAG), sebuah paradigma AI yang sedang berkembang, tempat model bahasa besar (LLM) secara mandiri merencanakan langkah berikutnya sambil mengambil informasi dari sumber eksternal. Tidak seperti pola statis pengambilan-lalu-pembacaan, Agentic RAG melibatkan panggilan berulang ke LLM, diselingi panggilan alat atau fungsi serta keluaran terstruktur. Sistem mengevaluasi hasil, menyempurnakan kueri, memanggil alat tambahan jika diperlukan, dan melanjutkan siklus ini hingga memperoleh solusi yang memuaskan.

## Pendahuluan

Untuk [notebook Python](./code_samples/05-python-agent-framework.ipynb), selesaikan [penyiapan notebook Foundry](../00-course-setup/README.md#verify-your-setup). Basis pengetahuannya berada di memori: tidak diperlukan layanan, indeks, atau kunci Azure AI Search.

Pelajaran ini akan membahas

- **Memahami Agentic RAG:**  Mempelajari paradigma AI yang sedang berkembang, tempat model bahasa besar (LLM) secara mandiri merencanakan langkah berikutnya sambil mengambil informasi dari sumber data eksternal.
- **Memahami Pola Maker-Checker Iteratif:** Memahami siklus panggilan berulang ke LLM, diselingi panggilan alat atau fungsi serta keluaran terstruktur, yang dirancang untuk meningkatkan ketepatan dan menangani kueri yang formatnya tidak valid.
- **Menjelajahi Penerapan Praktis:** Mengidentifikasi situasi yang cocok untuk Agentic RAG, seperti lingkungan yang mengutamakan ketepatan, interaksi basis data yang kompleks, dan alur kerja yang panjang.

## Tujuan Pembelajaran

Setelah menyelesaikan pelajaran ini, Anda akan mengetahui cara/memahami:

- **Memahami Agentic RAG:** Mempelajari paradigma AI yang sedang berkembang, tempat model bahasa besar (LLM) secara mandiri merencanakan langkah berikutnya sambil mengambil informasi dari sumber data eksternal.
- **Pola Maker-Checker Iteratif:** Memahami konsep siklus panggilan berulang ke LLM, diselingi panggilan alat atau fungsi serta keluaran terstruktur, yang dirancang untuk meningkatkan ketepatan dan menangani kueri yang formatnya tidak valid.
- **Mengelola Proses Penalaran:** Memahami kemampuan sistem untuk mengelola proses penalarannya sendiri dan memutuskan cara menangani masalah tanpa bergantung pada jalur yang telah ditentukan sebelumnya.
- **Alur Kerja:** Memahami cara model agentik secara mandiri memutuskan untuk mengambil laporan tren pasar, mengidentifikasi data pesaing, mengorelasikan metrik penjualan internal, menyintesis temuan, dan mengevaluasi strategi.
- **Perulangan Iteratif, Integrasi Alat, dan Memori:** Mempelajari ketergantungan sistem pada pola interaksi berulang, dengan mempertahankan status dan memori di setiap langkah agar tidak mengulang siklus dan dapat mengambil keputusan berdasarkan informasi yang memadai.
- **Menangani Mode Kegagalan dan Koreksi Mandiri:** Menjelajahi mekanisme koreksi mandiri sistem yang tangguh, termasuk melakukan iterasi dan mengajukan kueri ulang, menggunakan alat diagnostik, serta mengandalkan pengawasan manusia sebagai langkah cadangan.
- **Batas Agensi:** Memahami keterbatasan Agentic RAG, dengan berfokus pada otonomi khusus domain, ketergantungan pada infrastruktur, dan kepatuhan terhadap batasan.
- **Kasus Penggunaan Praktis dan Manfaat:** Mengidentifikasi situasi yang cocok untuk Agentic RAG, seperti lingkungan yang mengutamakan ketepatan, interaksi basis data yang kompleks, dan alur kerja yang panjang.
- **Tata Kelola, Transparansi, dan Kepercayaan:** Mempelajari pentingnya tata kelola dan transparansi, termasuk penalaran yang dapat dijelaskan, pengendalian bias, dan pengawasan manusia.

## Apa itu Agentic RAG?

Retrieval-Augmented Generation Agentik (Agentic RAG) adalah paradigma AI yang sedang berkembang, tempat model bahasa besar (LLM) secara mandiri merencanakan langkah berikutnya sambil mengambil informasi dari sumber eksternal. Tidak seperti pola statis pengambilan-lalu-pembacaan, Agentic RAG melibatkan panggilan berulang ke LLM, diselingi panggilan alat atau fungsi serta keluaran terstruktur. Sistem mengevaluasi hasil, menyempurnakan kueri, memanggil alat tambahan jika diperlukan, dan melanjutkan siklus ini hingga memperoleh solusi yang memuaskan. Pola “maker-checker” iteratif ini meningkatkan ketepatan, menangani kueri yang formatnya tidak valid, dan memastikan hasil berkualitas tinggi.

Sistem secara aktif mengelola proses penalarannya sendiri dengan menulis ulang kueri yang gagal, memilih metode pengambilan yang berbeda, dan mengintegrasikan berbagai alat—seperti pencarian vektor di Azure AI Search, basis data SQL, atau API khusus—sebelum menyelesaikan jawabannya. Ciri khas sistem agentik adalah kemampuannya untuk mengelola proses penalarannya sendiri. Implementasi RAG tradisional bergantung pada jalur yang telah ditentukan sebelumnya, sedangkan sistem agentik secara mandiri menentukan urutan langkah berdasarkan kualitas informasi yang ditemukannya.

## Mendefinisikan Retrieval-Augmented Generation Agentik (Agentic RAG)

Retrieval-Augmented Generation Agentik (Agentic RAG) adalah paradigma yang sedang berkembang dalam pengembangan AI, ketika LLM tidak hanya mengambil informasi dari sumber data eksternal, tetapi juga secara mandiri merencanakan langkah berikutnya. Tidak seperti pola statis pengambilan-lalu-pembacaan atau rangkaian perintah yang disusun dengan cermat, Agentic RAG melibatkan siklus panggilan berulang ke LLM, diselingi panggilan alat atau fungsi serta keluaran terstruktur. Pada setiap giliran, sistem mengevaluasi hasil yang diperoleh, memutuskan apakah perlu menyempurnakan kueri, memanggil alat tambahan jika diperlukan, dan melanjutkan siklus ini hingga mencapai solusi yang memuaskan.

Pola operasi “maker-checker” iteratif ini dirancang untuk meningkatkan ketepatan, menangani kueri yang formatnya tidak valid ke basis data terstruktur (misalnya NL2SQL), serta memastikan hasil yang seimbang dan berkualitas tinggi. Alih-alih hanya mengandalkan rangkaian perintah yang direkayasa dengan cermat, sistem secara aktif mengelola proses penalarannya sendiri. Sistem dapat menulis ulang kueri yang gagal, memilih metode pengambilan yang berbeda, dan mengintegrasikan berbagai alat—seperti pencarian vektor di Azure AI Search, basis data SQL, atau API khusus—sebelum menyelesaikan jawabannya. Hal ini menghilangkan kebutuhan akan kerangka kerja orkestrasi yang terlalu kompleks. Sebagai gantinya, siklus yang relatif sederhana, “panggilan LLM → penggunaan alat → panggilan LLM → …”, dapat menghasilkan keluaran yang canggih dan berlandaskan bukti.

![Siklus Inti Agentic RAG](../../../translated_images/id/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Mengelola Proses Penalaran

Ciri khas yang membuat suatu sistem bersifat “agentik” adalah kemampuannya untuk mengelola proses penalarannya sendiri. Implementasi RAG tradisional sering bergantung pada manusia untuk menentukan jalur bagi model sebelumnya: rangkaian pemikiran yang menguraikan apa yang harus diambil dan kapan melakukannya.
Namun, jika suatu sistem benar-benar agentik, sistem tersebut secara internal memutuskan cara menangani masalah. Sistem tidak sekadar menjalankan skrip; sistem secara mandiri menentukan urutan langkah berdasarkan kualitas informasi yang ditemukannya.
Misalnya, jika diminta menyusun strategi peluncuran produk, model tidak hanya bergantung pada perintah yang menguraikan seluruh alur kerja riset dan pengambilan keputusan. Sebaliknya, model agentik secara mandiri memutuskan untuk:

1. Mengambil laporan tren pasar terkini menggunakan Bing Web Grounding
2. Mengidentifikasi data pesaing yang relevan menggunakan Azure AI Search.
3.	Mengorelasikan metrik penjualan internal historis menggunakan Azure SQL Database.
4. Menyintesis temuan menjadi strategi yang koheren melalui orkestrasi Azure OpenAI Service.
5.	Mengevaluasi strategi untuk menemukan kekurangan atau ketidakkonsistenan, lalu meminta putaran pengambilan informasi berikutnya jika diperlukan.
Semua langkah ini—menyempurnakan kueri, memilih sumber, dan melakukan iterasi hingga “puas” dengan jawaban—ditentukan oleh model, bukan ditulis sebelumnya oleh manusia.

## Perulangan Iteratif, Integrasi Alat, dan Memori

![Arsitektur Integrasi Alat](../../../translated_images/id/tool-integration.0f569710b5c17c10.webp)

Sistem agentik mengandalkan pola interaksi berulang:

- **Panggilan Awal:** Tujuan pengguna (alias perintah pengguna) disampaikan kepada LLM.
- **Pemanggilan Alat:** Jika model mengidentifikasi informasi yang kurang atau instruksi yang ambigu, model memilih alat atau metode pengambilan—seperti kueri basis data vektor (misalnya pencarian Hybrid Azure AI Search atas data privat) atau panggilan SQL terstruktur—untuk mengumpulkan konteks tambahan.
- **Penilaian & Penyempurnaan:** Setelah meninjau data yang dikembalikan, model memutuskan apakah informasi tersebut sudah memadai. Jika belum, model menyempurnakan kueri, mencoba alat lain, atau menyesuaikan pendekatannya.
- **Ulangi hingga Puas:** Siklus ini berlanjut hingga model menentukan bahwa kejelasan dan bukti yang dimiliki sudah cukup untuk memberikan respons akhir yang beralasan dengan baik.
- **Memori & Status:** Karena sistem mempertahankan status dan memori di setiap langkah, sistem dapat mengingat upaya sebelumnya beserta hasilnya, menghindari perulangan yang sama, dan mengambil keputusan yang lebih matang seiring proses berlangsung.

Seiring waktu, hal ini menciptakan kesan pemahaman yang terus berkembang, sehingga model dapat menangani tugas kompleks yang terdiri atas banyak langkah tanpa memerlukan manusia untuk terus-menerus turun tangan atau mengubah perintah.

## Menangani Mode Kegagalan dan Koreksi Mandiri

Otonomi Agentic RAG juga mencakup mekanisme koreksi mandiri yang tangguh. Saat sistem menemui jalan buntu—misalnya mengambil dokumen yang tidak relevan atau menemukan kueri yang formatnya tidak valid—sistem dapat:

- **Melakukan Iterasi dan Mengajukan Kueri Ulang:** Alih-alih memberikan respons yang kurang bermanfaat, model mencoba strategi pencarian baru, menulis ulang kueri basis data, atau memeriksa kumpulan data alternatif.
- **Menggunakan Alat Diagnostik:** Sistem dapat memanggil fungsi tambahan yang dirancang untuk membantu men-debug langkah penalarannya atau memastikan kebenaran data yang diambil. Alat seperti Azure AI Tracing akan penting untuk mendukung observabilitas dan pemantauan yang tangguh.
- **Mengandalkan Pengawasan Manusia:** Untuk situasi berisiko tinggi atau kegagalan yang berulang, model dapat menandai ketidakpastian dan meminta arahan manusia. Setelah manusia memberikan umpan balik korektif, model dapat menerapkan pembelajaran tersebut selanjutnya.

Pendekatan iteratif dan dinamis ini memungkinkan model terus berkembang, sehingga sistem tidak hanya bekerja satu kali, tetapi juga belajar dari kesalahannya selama sesi berlangsung.

![Mekanisme Koreksi Mandiri](../../../translated_images/id/self-correction.da87f3783b7f174b.webp)

## Batas Agensi

Meskipun memiliki otonomi dalam suatu tugas, Agentic RAG tidak sama dengan Kecerdasan Umum Buatan. Kemampuan “agentik”-nya terbatas pada alat, sumber data, dan kebijakan yang disediakan oleh pengembang manusia. Sistem tidak dapat menciptakan alatnya sendiri atau melampaui batas domain yang telah ditetapkan. Sebaliknya, keunggulannya adalah mengorkestrasikan sumber daya yang tersedia secara dinamis.
Perbedaan utama dengan bentuk AI yang lebih canggih mencakup:

1. **Otonomi Khusus Domain:** Sistem Agentic RAG berfokus pada pencapaian tujuan yang ditentukan pengguna dalam domain yang diketahui, dengan menggunakan strategi seperti penulisan ulang kueri atau pemilihan alat untuk meningkatkan hasil.
2. **Bergantung pada Infrastruktur:** Kemampuan sistem bergantung pada alat dan data yang diintegrasikan oleh pengembang. Sistem tidak dapat melampaui batas-batas ini tanpa campur tangan manusia.
3. **Mematuhi Batasan:** Pedoman etika, aturan kepatuhan, dan kebijakan bisnis tetap sangat penting. Kebebasan agen selalu dibatasi oleh langkah-langkah keselamatan dan mekanisme pengawasan (semoga?)

## Kasus Penggunaan Praktis dan Manfaat

Agentic RAG unggul dalam situasi yang membutuhkan penyempurnaan iteratif dan ketepatan:

1. **Lingkungan yang Mengutamakan Ketepatan:** Dalam pemeriksaan kepatuhan, analisis regulasi, atau riset hukum, model agentik dapat berulang kali memverifikasi fakta, memeriksa berbagai sumber, dan menulis ulang kueri hingga menghasilkan jawaban yang telah diperiksa secara menyeluruh.
2. **Interaksi Basis Data yang Kompleks:** Saat menangani data terstruktur yang kuerinya sering gagal atau perlu disesuaikan, sistem dapat secara mandiri menyempurnakan kueri menggunakan Azure SQL atau Microsoft Fabric OneLake, sehingga pengambilan akhir sesuai dengan maksud pengguna.
3. **Alur Kerja yang Panjang:** Sesi yang berlangsung lebih lama dapat berkembang seiring munculnya informasi baru. Agentic RAG dapat terus memasukkan data baru dan mengubah strategi saat mempelajari lebih banyak hal tentang ruang lingkup masalah.

## Tata Kelola, Transparansi, dan Kepercayaan

Seiring sistem ini semakin mandiri dalam penalarannya, tata kelola dan transparansi menjadi sangat penting:

- **Penalaran yang Dapat Dijelaskan:** Model dapat menyediakan jejak audit kueri yang dibuat, sumber yang diperiksa, dan langkah penalaran yang diambil untuk mencapai kesimpulan. Alat seperti Azure AI Content Safety dan Azure AI Tracing / GenAIOps dapat membantu menjaga transparansi dan memitigasi risiko.
- **Pengendalian Bias dan Pengambilan yang Seimbang:** Pengembang dapat menyetel strategi pengambilan untuk memastikan sumber data yang seimbang dan representatif dipertimbangkan, serta mengaudit keluaran secara rutin untuk mendeteksi bias atau pola yang menyimpang menggunakan model khusus bagi organisasi ilmu data tingkat lanjut yang menggunakan Azure Machine Learning.
- **Pengawasan Manusia dan Kepatuhan:** Untuk tugas yang sensitif, tinjauan manusia tetap penting. Agentic RAG tidak menggantikan penilaian manusia dalam keputusan berisiko tinggi—Agentic RAG memperkuatnya dengan memberikan opsi yang telah diperiksa secara lebih menyeluruh.

Memiliki alat yang menyediakan catatan tindakan yang jelas sangatlah penting. Tanpa alat tersebut, men-debug proses dengan banyak langkah bisa sangat sulit. Lihat contoh berikut dari Literal AI (perusahaan di balik Chainlit) untuk proses Agent:

![ContohAgentRun](../../../translated_images/id/AgentRunExample.471a94bc40cbdc0c.webp)

## Kesimpulan

Agentic RAG merupakan evolusi alami dalam cara sistem AI menangani tugas kompleks yang sarat data. Dengan menerapkan pola interaksi berulang, memilih alat secara mandiri, dan menyempurnakan kueri hingga mencapai hasil berkualitas tinggi, sistem bergerak melampaui kepatuhan statis terhadap perintah dan menjadi pengambil keputusan yang lebih adaptif serta peka terhadap konteks. Meskipun tetap dibatasi oleh infrastruktur dan pedoman etika yang ditentukan manusia, kemampuan agentik ini memungkinkan interaksi AI yang lebih kaya, dinamis, dan pada akhirnya lebih bermanfaat bagi perusahaan maupun pengguna akhir.

### Punya Pertanyaan Lain tentang Agentic RAG?

Bergabunglah di [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) untuk bertemu pelajar lain, mengikuti sesi konsultasi, dan mendapatkan jawaban atas pertanyaan Anda tentang AI Agents.

## Sumber Daya Tambahan

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Menerapkan Retrieval Augmented Generation (RAG) dengan Azure OpenAI Service: Pelajari cara menggunakan data Anda sendiri dengan Azure OpenAI Service. Modul Microsoft Learn ini menyediakan panduan menyeluruh untuk menerapkan RAG</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Evaluasi dan observabilitas di Microsoft Foundry</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Apa itu Agentic RAG | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentic RAG: Panduan Lengkap Retrieval Augmented Generation Berbasis Agen – Berita dari Generation RAG</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">RAG Agentik: tingkatkan performa RAG Anda dengan reformulasi kueri dan kueri mandiri! Buku Panduan AI Sumber Terbuka Hugging Face</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Menambahkan Lapisan Agentik ke RAG</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">Masa Depan Asisten Pengetahuan: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Cara Membangun Sistem RAG Agentik</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Menggunakan Microsoft Foundry Agent Service untuk menskalakan agen AI Anda</a>

### Makalah Akademis

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: Penyempurnaan Iteratif dengan Umpan Balik Mandiri</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: Agen Bahasa dengan Pembelajaran Penguatan Verbal</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: Model Bahasa Besar Dapat Mengoreksi Diri dengan Kritik Interaktif-Perangkat</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Generasi yang Diperkaya Pengambilan Informasi Agentik: Survei tentang RAG Agentik</a>

## Uji Asap Agen Ini (Opsional)

Setelah Anda mempelajari cara menerapkan agen di [Pelajaran 16](../16-deploying-scalable-agents/README.md), Anda dapat melakukan uji asap pada `TravelRAGAgent` — untuk memeriksa apakah jawabannya tetap berlandaskan basis pengetahuan — dengan [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Lihat [`tests/README.md`](../tests/README.md) untuk mengetahui cara menjalankannya.

## Pelajaran Sebelumnya

[Pola Desain Penggunaan Alat](../04-tool-use/README.md)

## Pelajaran Berikutnya

[Membangun Agen AI yang Tepercaya](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->