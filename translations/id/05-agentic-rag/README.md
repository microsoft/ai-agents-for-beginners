[![Agentic RAG](../../../translated_images/id/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Klik gambar di atas untuk melihat video pelajaran ini)_

# Agentic RAG

Pelajaran ini memberikan gambaran menyeluruh tentang Retrieval-Augmented Generation Agentik (Agentic RAG), paradigma AI yang sedang berkembang, di mana model bahasa besar (LLM) secara mandiri merencanakan langkah berikutnya sambil mengambil informasi dari sumber eksternal. Tidak seperti pola statis pengambilan-lalu-pembacaan, Agentic RAG melibatkan panggilan berulang ke LLM, yang diselingi dengan pemanggilan alat atau fungsi dan keluaran terstruktur. Sistem mengevaluasi hasil, menyempurnakan kueri, memanggil alat tambahan bila diperlukan, dan melanjutkan siklus ini hingga solusi yang memuaskan tercapai.

## Pendahuluan

Untuk [notebook Python](./code_samples/05-python-agent-framework.ipynb), selesaikan [penyiapan notebook Foundry](../00-course-setup/README.md#verify-your-setup). Basis pengetahuannya berada di memori: layanan, indeks, atau kunci Azure AI Search tidak diperlukan.

Pelajaran ini akan membahas

- **Memahami Agentic RAG:** Pelajari paradigma AI yang sedang berkembang, di mana model bahasa besar (LLM) secara mandiri merencanakan langkah berikutnya sambil mengambil informasi dari sumber data eksternal.
- **Memahami Gaya Maker-Checker Iteratif:** Pahami siklus panggilan berulang ke LLM, yang diselingi dengan pemanggilan alat atau fungsi dan keluaran terstruktur, yang dirancang untuk meningkatkan ketepatan dan menangani kueri yang formatnya tidak valid.
- **Menjelajahi Penerapan Praktis:** Identifikasi skenario yang cocok untuk Agentic RAG, seperti lingkungan yang mengutamakan ketepatan, interaksi basis data yang kompleks, dan alur kerja yang panjang.

## Tujuan Pembelajaran

Setelah menyelesaikan pelajaran ini, Anda akan mengetahui cara/memahami:

- **Memahami Agentic RAG:** Pelajari paradigma AI yang sedang berkembang, di mana model bahasa besar (LLM) secara mandiri merencanakan langkah berikutnya sambil mengambil informasi dari sumber data eksternal.
- **Gaya Maker-Checker Iteratif:** Pahami konsep siklus panggilan berulang ke LLM, yang diselingi dengan pemanggilan alat atau fungsi dan keluaran terstruktur, yang dirancang untuk meningkatkan ketepatan dan menangani kueri yang formatnya tidak valid.
- **Menguasai Proses Penalaran:** Pahami kemampuan sistem untuk menguasai proses penalarannya sendiri, dengan mengambil keputusan tentang cara menangani masalah tanpa bergantung pada jalur yang telah ditentukan sebelumnya.
- **Alur Kerja:** Pahami bagaimana model agentik secara mandiri memutuskan untuk mengambil laporan tren pasar, mengidentifikasi data pesaing, mengorelasikan metrik penjualan internal, menyintesis temuan, dan mengevaluasi strategi.
- **Siklus Iteratif, Integrasi Alat, dan Memori:** Pelajari ketergantungan sistem pada pola interaksi berulang, dengan mempertahankan status dan memori di setiap langkah untuk menghindari siklus berulang dan mengambil keputusan berdasarkan informasi yang lebih baik.
- **Menangani Mode Kegagalan dan Koreksi Mandiri:** Jelajahi mekanisme koreksi mandiri sistem yang tangguh, termasuk pengulangan dan pengiriman kueri ulang, penggunaan alat diagnostik, serta beralih ke pengawasan manusia.
- **Batas Agensi:** Pahami keterbatasan Agentic RAG, dengan berfokus pada otonomi khusus domain, ketergantungan pada infrastruktur, dan kepatuhan terhadap batasan pengaman.
- **Kasus Penggunaan Praktis dan Manfaat:** Identifikasi skenario yang cocok untuk Agentic RAG, seperti lingkungan yang mengutamakan ketepatan, interaksi basis data yang kompleks, dan alur kerja yang panjang.
- **Tata Kelola, Transparansi, dan Kepercayaan:** Pelajari pentingnya tata kelola dan transparansi, termasuk penalaran yang dapat dijelaskan, pengendalian bias, dan pengawasan manusia.

## Apa itu Agentic RAG?

Retrieval-Augmented Generation Agentik (Agentic RAG) adalah paradigma AI yang sedang berkembang, di mana model bahasa besar (LLM) secara mandiri merencanakan langkah berikutnya sambil mengambil informasi dari sumber eksternal. Tidak seperti pola statis pengambilan-lalu-pembacaan, Agentic RAG melibatkan panggilan berulang ke LLM, yang diselingi dengan pemanggilan alat atau fungsi dan keluaran terstruktur. Sistem mengevaluasi hasil, menyempurnakan kueri, memanggil alat tambahan bila diperlukan, dan melanjutkan siklus ini hingga solusi yang memuaskan tercapai. Gaya “maker-checker” iteratif ini meningkatkan ketepatan, menangani kueri yang formatnya tidak valid, dan memastikan hasil berkualitas tinggi.

Sistem secara aktif menguasai proses penalarannya sendiri, menulis ulang kueri yang gagal, memilih metode pengambilan yang berbeda, dan mengintegrasikan beberapa alat—seperti pencarian vektor di Azure AI Search, basis data SQL, atau API khusus—sebelum menyelesaikan jawabannya. Kualitas pembeda sistem agentik adalah kemampuannya untuk menguasai proses penalarannya sendiri. Implementasi RAG tradisional bergantung pada jalur yang telah ditentukan sebelumnya, tetapi sistem agentik secara mandiri menentukan urutan langkah berdasarkan kualitas informasi yang ditemukannya.

## Mendefinisikan Retrieval-Augmented Generation Agentik (Agentic RAG)

Retrieval-Augmented Generation Agentik (Agentic RAG) adalah paradigma yang sedang berkembang dalam pengembangan AI, di mana LLM tidak hanya mengambil informasi dari sumber data eksternal, tetapi juga secara mandiri merencanakan langkah berikutnya. Tidak seperti pola statis pengambilan-lalu-pembacaan atau urutan perintah yang disusun secara cermat, Agentic RAG melibatkan siklus panggilan berulang ke LLM, yang diselingi dengan pemanggilan alat atau fungsi dan keluaran terstruktur. Pada setiap giliran, sistem mengevaluasi hasil yang diperolehnya, memutuskan apakah perlu menyempurnakan kueri, memanggil alat tambahan bila diperlukan, dan melanjutkan siklus ini hingga mencapai solusi yang memuaskan.

Gaya operasi “maker-checker” iteratif ini dirancang untuk meningkatkan ketepatan, menangani kueri yang formatnya tidak valid ke basis data terstruktur (misalnya NL2SQL), dan memastikan hasil yang seimbang serta berkualitas tinggi. Alih-alih hanya mengandalkan rangkaian perintah yang direkayasa dengan cermat, sistem secara aktif menguasai proses penalarannya sendiri. Sistem dapat menulis ulang kueri yang gagal, memilih metode pengambilan yang berbeda, dan mengintegrasikan beberapa alat—seperti pencarian vektor di Azure AI Search, basis data SQL, atau API khusus—sebelum menyelesaikan jawabannya. Ini menghilangkan kebutuhan akan kerangka kerja orkestrasi yang terlalu kompleks. Sebaliknya, siklus yang relatif sederhana berupa “panggilan LLM → penggunaan alat → panggilan LLM → …” dapat menghasilkan keluaran yang canggih dan berlandaskan informasi.

![Siklus Inti Agentic RAG](../../../translated_images/id/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Menguasai Proses Penalaran

Kualitas pembeda yang menjadikan suatu sistem “agentik” adalah kemampuannya untuk menguasai proses penalarannya sendiri. Implementasi RAG tradisional sering kali bergantung pada manusia yang menentukan jalur bagi model: rangkaian pemikiran yang menjelaskan apa yang harus diambil dan kapan.
Namun, ketika suatu sistem benar-benar agentik, sistem tersebut secara internal memutuskan cara menangani masalah. Sistem tidak sekadar menjalankan skrip; sistem secara mandiri menentukan urutan langkah berdasarkan kualitas informasi yang ditemukannya.
Misalnya, jika diminta membuat strategi peluncuran produk, sistem tidak hanya mengandalkan perintah yang menjabarkan seluruh alur kerja riset dan pengambilan keputusan. Sebaliknya, model agentik secara mandiri memutuskan untuk:

1. Mengambil laporan tren pasar terkini menggunakan Bing Web Grounding
2. Mengidentifikasi data pesaing yang relevan menggunakan Azure AI Search.
3.	Mengorelasikan metrik penjualan internal historis menggunakan Azure SQL Database.
4. Menyintesis temuan menjadi strategi yang kohesif melalui orkestrasi Azure OpenAI Service.
5.	Mengevaluasi strategi untuk menemukan kesenjangan atau inkonsistensi, lalu memicu pengambilan data ulang jika diperlukan.
Semua langkah ini—menyempurnakan kueri, memilih sumber, mengulang hingga “puas” dengan jawabannya—ditentukan oleh model, bukan ditulis sebelumnya oleh manusia.

## Siklus Iteratif, Integrasi Alat, dan Memori

![Arsitektur Integrasi Alat](../../../translated_images/id/tool-integration.0f569710b5c17c10.webp)

Sistem agentik mengandalkan pola interaksi berulang:

- **Panggilan Awal:** Tujuan pengguna (alias perintah pengguna) diberikan kepada LLM.
- **Pemanggilan Alat:** Jika model mengidentifikasi informasi yang kurang atau instruksi yang ambigu, model memilih alat atau metode pengambilan—seperti kueri basis data vektor (misalnya pencarian hibrida Azure AI Search pada data privat) atau pemanggilan SQL terstruktur—untuk mengumpulkan konteks tambahan.
- **Penilaian & Penyempurnaan:** Setelah meninjau data yang dikembalikan, model memutuskan apakah informasi tersebut sudah memadai. Jika belum, model menyempurnakan kueri, mencoba alat yang berbeda, atau menyesuaikan pendekatannya.
- **Ulangi hingga Puas:** Siklus ini berlanjut hingga model memutuskan bahwa model telah memiliki kejelasan dan bukti yang cukup untuk memberikan jawaban akhir yang beralasan dengan baik.
- **Memori & Status:** Karena sistem mempertahankan status dan memori di setiap langkah, sistem dapat mengingat upaya sebelumnya beserta hasilnya, menghindari siklus berulang, dan mengambil keputusan berdasarkan informasi yang lebih baik seiring proses berlangsung.

Seiring waktu, hal ini menciptakan kesan pemahaman yang terus berkembang, sehingga model dapat menangani tugas kompleks yang terdiri dari beberapa langkah tanpa perlu campur tangan manusia terus-menerus atau mengubah perintah.

## Menangani Mode Kegagalan dan Koreksi Mandiri

Otonomi Agentic RAG juga mencakup mekanisme koreksi mandiri yang tangguh. Ketika sistem menemui jalan buntu—seperti mengambil dokumen yang tidak relevan atau menemukan kueri yang formatnya tidak valid—sistem dapat:

- **Mengulangi dan Mengirim Kueri Ulang:** Alih-alih memberikan respons bernilai rendah, model mencoba strategi pencarian baru, menulis ulang kueri basis data, atau meninjau kumpulan data alternatif.
- **Menggunakan Alat Diagnostik:** Sistem dapat memanggil fungsi tambahan yang dirancang untuk membantu men-debug langkah penalarannya atau mengonfirmasi ketepatan data yang diambil. Alat seperti Azure AI Tracing akan penting untuk memungkinkan observabilitas dan pemantauan yang tangguh.
- **Beralih ke Pengawasan Manusia:** Untuk skenario berisiko tinggi atau yang berulang kali gagal, model dapat menandai ketidakpastian dan meminta panduan manusia. Setelah manusia memberikan umpan balik korektif, model dapat menerapkan pelajaran tersebut pada proses selanjutnya.

Pendekatan iteratif dan dinamis ini memungkinkan model terus meningkat, sehingga sistem bukan hanya sistem sekali jalan, melainkan sistem yang belajar dari kesalahannya selama sesi berlangsung.

![Mekanisme Koreksi Mandiri](../../../translated_images/id/self-correction.da87f3783b7f174b.webp)

## Batas Agensi

Terlepas dari otonominya dalam suatu tugas, Agentic RAG tidak sama dengan Kecerdasan Umum Buatan. Kemampuan “agentik”-nya terbatas pada alat, sumber data, dan kebijakan yang disediakan oleh pengembang manusia. Sistem tidak dapat menciptakan alatnya sendiri atau melampaui batas domain yang telah ditetapkan. Sebaliknya, keunggulannya terletak pada kemampuan mengorkestrasi sumber daya yang tersedia secara dinamis.
Perbedaan utama dari bentuk AI yang lebih canggih meliputi:

1. **Otonomi Khusus Domain:** Sistem Agentic RAG berfokus pada pencapaian tujuan yang ditentukan pengguna dalam domain yang dikenal, dengan menerapkan strategi seperti penulisan ulang kueri atau pemilihan alat untuk meningkatkan hasil.
2. **Bergantung pada Infrastruktur:** Kemampuan sistem bergantung pada alat dan data yang diintegrasikan oleh pengembang. Sistem tidak dapat melampaui batas ini tanpa campur tangan manusia.
3. **Mematuhi Batasan Pengaman:** Pedoman etika, aturan kepatuhan, dan kebijakan bisnis tetap sangat penting. Kebebasan agen selalu dibatasi oleh langkah-langkah keselamatan dan mekanisme pengawasan (semoga?)

## Kasus Penggunaan Praktis dan Manfaat

Agentic RAG unggul dalam skenario yang membutuhkan penyempurnaan iteratif dan presisi:

1. **Lingkungan yang Mengutamakan Ketepatan:** Dalam pemeriksaan kepatuhan, analisis regulasi, atau riset hukum, model agentik dapat berulang kali memverifikasi fakta, memeriksa beberapa sumber, dan menulis ulang kueri hingga menghasilkan jawaban yang telah ditelaah secara menyeluruh.
2. **Interaksi Basis Data yang Kompleks:** Saat menangani data terstruktur yang kuerinya mungkin sering gagal atau perlu disesuaikan, sistem dapat secara mandiri menyempurnakan kueri menggunakan Azure SQL atau Microsoft Fabric OneLake, memastikan pengambilan akhir sesuai dengan maksud pengguna.
3. **Alur Kerja yang Panjang:** Sesi yang berlangsung lebih lama dapat berkembang seiring munculnya informasi baru. Agentic RAG dapat terus memasukkan data baru dan mengubah strategi saat mempelajari lebih banyak tentang ruang masalah.

## Tata Kelola, Transparansi, dan Kepercayaan

Seiring sistem ini semakin otonom dalam penalarannya, tata kelola dan transparansi menjadi sangat penting:

- **Penalaran yang Dapat Dijelaskan:** Model dapat menyediakan jejak audit kueri yang dibuatnya, sumber yang diperiksanya, dan langkah penalaran yang diambilnya untuk mencapai kesimpulan. Alat seperti Azure AI Content Safety dan Azure AI Tracing / GenAIOps dapat membantu menjaga transparansi dan mengurangi risiko.
- **Pengendalian Bias dan Pengambilan yang Seimbang:** Pengembang dapat menyetel strategi pengambilan untuk memastikan sumber data yang seimbang dan representatif dipertimbangkan, serta mengaudit keluaran secara rutin untuk mendeteksi bias atau pola yang menyimpang menggunakan model khusus bagi organisasi ilmu data tingkat lanjut yang menggunakan Azure Machine Learning.
- **Pengawasan Manusia dan Kepatuhan:** Untuk tugas yang sensitif, peninjauan manusia tetap penting. Agentic RAG tidak menggantikan penilaian manusia dalam keputusan berisiko tinggi—Agentic RAG memperkuatnya dengan memberikan opsi yang telah ditelaah secara lebih menyeluruh.

Memiliki alat yang menyediakan catatan tindakan yang jelas sangatlah penting. Tanpanya, men-debug proses yang terdiri dari beberapa langkah bisa sangat sulit. Lihat contoh berikut dari Literal AI (perusahaan di balik Chainlit) untuk proses Agent:

![ContohProsesAgent](../../../translated_images/id/AgentRunExample.471a94bc40cbdc0c.webp)

## Kesimpulan

Agentic RAG merupakan evolusi alami dalam cara sistem AI menangani tugas kompleks yang intensif data. Dengan menerapkan pola interaksi berulang, memilih alat secara mandiri, dan menyempurnakan kueri hingga mencapai hasil berkualitas tinggi, sistem bergerak melampaui sekadar mengikuti perintah statis menjadi pengambil keputusan yang lebih adaptif dan peka konteks. Meskipun tetap dibatasi oleh infrastruktur dan pedoman etika yang ditetapkan manusia, kemampuan agentik ini memungkinkan interaksi AI yang lebih kaya, dinamis, dan pada akhirnya lebih berguna bagi perusahaan maupun pengguna akhir.

### Punya Pertanyaan Lain tentang Agentic RAG?

Bergabunglah dengan [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) untuk bertemu dengan peserta lain, menghadiri jam konsultasi, dan mendapatkan jawaban atas pertanyaan Anda tentang Agen AI.

## Sumber Daya Tambahan

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Implementasikan Retrieval Augmented Generation (RAG) dengan Azure OpenAI Service: Pelajari cara menggunakan data Anda sendiri dengan Azure OpenAI Service. Modul Microsoft Learn ini menyediakan panduan lengkap tentang penerapan RAG</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Evaluasi dan observabilitas di Microsoft Foundry</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Apa itu Agentic RAG | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentic RAG: Panduan Lengkap tentang Retrieval Augmented Generation Berbasis Agen – Berita dari generation RAG</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">RAG Agentik: tingkatkan performa RAG Anda dengan reformulasi kueri dan self-query! Buku Resep AI Sumber Terbuka Hugging Face</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Menambahkan Lapisan Agentik ke RAG</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">Masa Depan Asisten Pengetahuan: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Cara Membangun Sistem RAG Agentik</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Menggunakan Microsoft Foundry Agent Service untuk menskalakan agen AI Anda</a>

### Makalah Akademik

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: Penyempurnaan Iteratif dengan Umpan Balik Mandiri</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: Agen Bahasa dengan Pembelajaran Penguatan Verbal</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: Model Bahasa Besar Dapat Mengoreksi Diri dengan Kritik Interaktif Alat</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Generasi Berbasis Pengambilan Informasi Agentik: Tinjauan tentang RAG Agentik</a>

## Menguji Agen Ini Secara Singkat (Opsional)

Setelah mempelajari cara menerapkan agen di [Pelajaran 16](../16-deploying-scalable-agents/README.md), Anda dapat menguji `TravelRAGAgent` pelajaran ini secara singkat — memeriksa apakah jawabannya tetap berlandaskan basis pengetahuan — dengan [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Lihat [`tests/README.md`](../tests/README.md) untuk mengetahui cara menjalankannya.

## Pelajaran Sebelumnya

[Pola Desain Penggunaan Alat](../04-tool-use/README.md)

## Pelajaran Berikutnya

[Membangun Agen AI yang Tepercaya](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->