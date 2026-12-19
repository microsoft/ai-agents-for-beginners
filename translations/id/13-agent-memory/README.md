# Memori untuk Agen AI 
[![Memori Agen](../../../translated_images/id/lesson-13-thumbnail.959e3bc52d210c64.webp)](https://youtu.be/QrYbHesIxpw?si=qNYW6PL3fb3lTPMk)

Saat membahas manfaat unik dalam membuat Agen AI, ada dua hal yang terutama dibicarakan: kemampuan memanggil alat untuk menyelesaikan tugas dan kemampuan untuk berkembang seiring waktu. Memori merupakan fondasi untuk membuat agen yang mampu meningkatkan dirinya sendiri dan menghadirkan pengalaman yang lebih baik bagi pengguna.

Dalam pelajaran ini, kita akan membahas apa itu memori bagi Agen AI, serta cara mengelola dan memanfaatkannya untuk mendukung aplikasi kita.

## Pendahuluan

Pelajaran ini akan membahas:

• **Memahami Memori Agen AI**: Apa itu memori dan mengapa memori penting bagi agen.

• **Menerapkan dan Menyimpan Memori**: Metode praktis untuk menambahkan kemampuan memori ke agen AI Anda, dengan fokus pada memori jangka pendek dan jangka panjang.

• **Membuat Agen AI Mampu Meningkatkan Diri**: Cara memori memungkinkan agen belajar dari interaksi sebelumnya dan berkembang seiring waktu.

## Implementasi yang Tersedia

Pelajaran ini mencakup dua tutorial notebook lengkap:

• **[13-agent-memory.ipynb](./13-agent-memory.ipynb)**: Menerapkan memori menggunakan Mem0 dan Azure AI Search dengan Microsoft Agent Framework

• **[13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)**: Menerapkan memori terstruktur menggunakan Cognee, membangun grafik pengetahuan yang didukung embeddings secara otomatis, memvisualisasikan grafik, dan melakukan pengambilan cerdas

## Tujuan Pembelajaran

Setelah menyelesaikan pelajaran ini, Anda akan mengetahui cara:

• **Membedakan berbagai jenis memori agen AI**, termasuk memori kerja, jangka pendek, dan jangka panjang, serta bentuk khusus seperti memori persona dan episodik.

• **Menerapkan dan mengelola memori jangka pendek dan jangka panjang untuk agen AI** menggunakan Microsoft Agent Framework, memanfaatkan alat seperti Mem0, Cognee, memori Whiteboard, dan integrasi dengan Azure AI Search.

• **Memahami prinsip di balik agen AI yang mampu meningkatkan diri** serta cara sistem pengelolaan memori yang andal mendukung pembelajaran dan adaptasi berkelanjutan.

## Memahami Memori Agen AI

Pada dasarnya, **memori bagi agen AI mengacu pada mekanisme yang memungkinkan agen menyimpan dan mengingat informasi**. Informasi ini dapat berupa detail spesifik tentang percakapan, preferensi pengguna, tindakan sebelumnya, atau bahkan pola yang telah dipelajari.

Tanpa memori, aplikasi AI sering kali tidak memiliki status, artinya setiap interaksi dimulai dari awal. Hal ini menghasilkan pengalaman pengguna yang berulang dan membuat frustrasi, karena agen "melupakan" konteks atau preferensi sebelumnya.

### Mengapa Memori Penting?

kecerdasan agen sangat berkaitan dengan kemampuannya mengingat dan memanfaatkan informasi sebelumnya. Memori memungkinkan agen menjadi:

• **Reflektif**: Belajar dari tindakan dan hasil sebelumnya.

• **Interaktif**: Mempertahankan konteks selama percakapan berlangsung.

• **Proaktif dan Reaktif**: Mengantisipasi kebutuhan atau merespons dengan tepat berdasarkan data historis.

• **Otonom**: Beroperasi lebih mandiri dengan memanfaatkan pengetahuan yang tersimpan.

Tujuan penerapan memori adalah membuat agen lebih **andal dan cakap**.

### Jenis-Jenis Memori

#### Memori Kerja

Bayangkan ini sebagai secarik kertas buram yang digunakan agen selama satu tugas atau proses berpikir yang sedang berlangsung. Memori ini menyimpan informasi langsung yang diperlukan untuk menghitung langkah berikutnya.

Bagi agen AI, memori kerja sering kali menangkap informasi paling relevan dari sebuah percakapan, sekalipun riwayat obrolan lengkapnya panjang atau terpotong. Memori ini berfokus pada penggalian unsur penting seperti persyaratan, usulan, keputusan, dan tindakan.

**Contoh Memori Kerja**

Pada agen pemesanan perjalanan, memori kerja dapat menangkap permintaan pengguna saat ini, misalnya "Saya ingin memesan perjalanan ke Paris". Persyaratan spesifik ini disimpan dalam konteks langsung agen untuk memandu interaksi saat ini.

#### Memori Jangka Pendek

Jenis memori ini menyimpan informasi selama satu percakapan atau sesi. Memori ini merupakan konteks obrolan saat ini, sehingga agen dapat merujuk kembali ke giliran percakapan sebelumnya.

Dalam [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) sampel Python SDK, ini dipetakan ke `AgentSession`, yang dibuat dengan `agent.create_session()`. Sesi adalah memori jangka pendek bawaan framework: sesi menjaga konteks percakapan tetap tersedia selama sesi yang sama digunakan kembali, tetapi konteks tersebut tidak disimpan secara persisten setelah sesi berakhir atau aplikasi dimulai ulang. Gunakan memori jangka panjang untuk fakta dan preferensi yang perlu dipertahankan lintas sesi, biasanya melalui basis data, indeks vektor, atau penyimpanan persisten lainnya.

**Contoh Memori Jangka Pendek**

Jika pengguna bertanya, "Berapa biaya penerbangan ke Paris?" lalu menindaklanjutinya dengan "Bagaimana dengan penginapan di sana?", memori jangka pendek memastikan agen mengetahui bahwa "sana" merujuk ke "Paris" dalam percakapan yang sama.

#### Memori Jangka Panjang

Ini adalah informasi yang tetap tersimpan di berbagai percakapan atau sesi. Memori ini memungkinkan agen mengingat preferensi pengguna, interaksi historis, atau pengetahuan umum dalam jangka waktu panjang. Hal ini penting untuk personalisasi.

**Contoh Memori Jangka Panjang**

Memori jangka panjang dapat menyimpan bahwa "Ben suka bermain ski dan melakukan aktivitas luar ruangan, menyukai kopi dengan pemandangan pegunungan, dan ingin menghindari lereng ski tingkat lanjut karena pernah mengalami cedera". Informasi yang dipelajari dari interaksi sebelumnya ini memengaruhi rekomendasi dalam sesi perencanaan perjalanan berikutnya, sehingga hasilnya sangat personal.

#### Memori Persona

Jenis memori khusus ini membantu agen mengembangkan "kepribadian" atau "persona" yang konsisten. Memori ini memungkinkan agen mengingat detail tentang dirinya sendiri atau peran yang dimaksudkan, sehingga interaksi menjadi lebih lancar dan terarah.

**Contoh Memori Persona**
Jika agen perjalanan dirancang sebagai "pakar perencanaan ski", memori persona dapat memperkuat peran ini dan memengaruhi responsnya agar sesuai dengan nada bicara serta pengetahuan seorang pakar.

#### Alur Kerja/Memori Episodik

Memori ini menyimpan urutan langkah yang diambil agen saat mengerjakan tugas kompleks, termasuk keberhasilan dan kegagalan. Ibarat mengingat "episode" atau pengalaman masa lalu tertentu untuk dipelajari.

**Contoh Memori Episodik**

Jika agen mencoba memesan penerbangan tertentu tetapi gagal karena tidak tersedia, memori episodik dapat mencatat kegagalan ini. Dengan demikian, agen dapat mencoba penerbangan alternatif atau memberi tahu pengguna tentang masalah tersebut dengan lebih memahami situasinya pada percobaan berikutnya.

#### Memori Entitas

Ini mencakup penggalian dan pengingatan entitas tertentu (seperti orang, tempat, atau benda) serta peristiwa dari percakapan. Hal ini memungkinkan agen membangun pemahaman terstruktur tentang unsur-unsur penting yang dibahas.

**Contoh Memori Entitas**

Dari percakapan tentang perjalanan sebelumnya, agen dapat menggali "Paris", "Menara Eiffel", dan "makan malam di restoran Le Chat Noir" sebagai entitas. Dalam interaksi mendatang, agen dapat mengingat "Le Chat Noir" dan menawarkan untuk membuat reservasi baru di sana.

#### RAG Terstruktur (Retrieval Augmented Generation)

Meskipun RAG merupakan teknik yang lebih luas, "RAG Terstruktur" ditonjolkan sebagai teknologi memori yang ampuh. Teknologi ini menggali informasi padat dan terstruktur dari berbagai sumber (percakapan, email, gambar) dan menggunakannya untuk meningkatkan ketepatan, daya ingat, dan kecepatan respons. Tidak seperti RAG klasik yang hanya mengandalkan kemiripan semantik, RAG Terstruktur bekerja dengan struktur bawaan informasi.

**Contoh RAG Terstruktur**

Alih-alih hanya mencocokkan kata kunci, RAG Terstruktur dapat mengurai detail penerbangan (tujuan, tanggal, waktu, maskapai) dari email dan menyimpannya secara terstruktur. Hal ini memungkinkan kueri yang presisi seperti "Penerbangan apa yang saya pesan ke Paris pada hari Selasa?"

## Menerapkan dan Menyimpan Memori

Penerapan memori untuk agen AI melibatkan proses sistematis **pengelolaan memori**, yang mencakup pembuatan, penyimpanan, pengambilan, integrasi, pembaruan, bahkan "melupakan" (atau menghapus) informasi. Pengambilan informasi merupakan aspek yang sangat penting.

### Alat Memori Khusus

#### Mem0

Salah satu cara untuk menyimpan dan mengelola memori agen adalah menggunakan alat khusus seperti Mem0. Mem0 berfungsi sebagai lapisan memori persisten yang memungkinkan agen mengingat interaksi yang relevan, menyimpan preferensi pengguna dan konteks faktual, serta belajar dari keberhasilan dan kegagalan seiring waktu. Gagasannya adalah mengubah agen tanpa status menjadi agen dengan status.

Cara kerjanya menggunakan **alur memori dua fase: ekstraksi dan pembaruan**. Pertama, pesan yang ditambahkan ke rangkaian percakapan agen dikirim ke layanan Mem0, yang menggunakan Model Bahasa Besar (LLM) untuk merangkum riwayat percakapan dan menggali memori baru. Selanjutnya, fase pembaruan yang digerakkan oleh LLM menentukan apakah memori tersebut perlu ditambahkan, diubah, atau dihapus, lalu menyimpannya di penyimpanan data hibrida yang dapat mencakup basis data vektor, graf, dan nilai kunci. Sistem ini juga mendukung berbagai jenis memori dan dapat menyertakan memori graf untuk mengelola hubungan antarentitas.

#### Cognee

Pendekatan ampuh lainnya adalah menggunakan **Cognee**, memori semantik sumber terbuka untuk agen AI yang mengubah data terstruktur dan tidak terstruktur menjadi graf pengetahuan yang dapat dikueri dan didukung oleh embeddings. Cognee menyediakan **arsitektur penyimpanan ganda** yang menggabungkan pencarian kemiripan vektor dengan hubungan graf, sehingga agen dapat memahami bukan hanya informasi apa yang serupa, tetapi juga bagaimana konsep saling berkaitan.

Keunggulannya adalah **pengambilan hibrida** yang memadukan kemiripan vektor, struktur graf, dan penalaran LLM—mulai dari pencarian potongan mentah hingga tanya jawab yang memahami graf. Sistem ini memelihara **memori dinamis** yang terus berkembang dan bertambah sekaligus tetap dapat dikueri sebagai satu graf terhubung, serta mendukung konteks sesi jangka pendek dan memori persisten jangka panjang.

Tutorial notebook Cognee ([13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)) menunjukkan cara membangun lapisan memori terpadu ini, dengan contoh praktis untuk memasukkan beragam sumber data, memvisualisasikan graf pengetahuan, dan melakukan kueri menggunakan berbagai strategi pencarian yang disesuaikan dengan kebutuhan agen tertentu.

### Menyimpan Memori dengan RAG

Selain alat memori khusus seperti Mem0, Anda dapat memanfaatkan layanan pencarian andal seperti **Azure AI Search sebagai backend untuk menyimpan dan mengambil memori**, terutama untuk RAG terstruktur.

Dengan demikian, respons agen dapat didasarkan pada data Anda sendiri, sehingga jawaban lebih relevan dan akurat. Azure AI Search dapat digunakan untuk menyimpan memori perjalanan khusus pengguna, katalog produk, atau pengetahuan khusus domain lainnya.

Azure AI Search mendukung kemampuan seperti **RAG Terstruktur**, yang unggul dalam menggali dan mengambil informasi padat dan terstruktur dari kumpulan data besar seperti riwayat percakapan, email, atau bahkan gambar. Dibandingkan pendekatan pemotongan teks dan embedding tradisional, cara ini memberikan "ketepatan dan daya ingat tingkat manusia super".

## Membuat Agen AI Mampu Meningkatkan Diri

Pola umum untuk agen yang mampu meningkatkan diri adalah dengan memperkenalkan sebuah **"agen pengetahuan"**. Agen terpisah ini mengamati percakapan utama antara pengguna dan agen utama. Perannya adalah untuk:

1. **Mengidentifikasi informasi bernilai**: Menentukan apakah ada bagian percakapan yang layak disimpan sebagai pengetahuan umum atau preferensi pengguna tertentu.

2. **Menggali dan merangkum**: Menyaring pembelajaran atau preferensi penting dari percakapan.

3. **Menyimpan dalam basis pengetahuan**: Menyimpan informasi yang telah digali ini secara persisten, sering kali dalam basis data vektor, agar dapat diambil nanti.

4. **Memperkaya kueri mendatang**: Saat pengguna mengajukan kueri baru, agen pengetahuan mengambil informasi relevan yang tersimpan dan menambahkannya ke prompt pengguna, sehingga agen utama memperoleh konteks penting (serupa dengan RAG).

### Pengoptimalan Memori

• **Pengelolaan Latensi**: Agar interaksi pengguna tidak melambat, model yang lebih murah dan cepat dapat digunakan terlebih dahulu untuk memeriksa dengan cepat apakah suatu informasi layak disimpan atau diambil, dan proses ekstraksi yang lebih kompleks hanya dijalankan/saat diperlukan.

• **Pemeliharaan Basis Pengetahuan**: Untuk basis pengetahuan yang terus berkembang, informasi yang lebih jarang digunakan dapat dipindahkan ke "penyimpanan dingin" untuk mengelola biaya.

## Punya Pertanyaan Lain tentang Memori Agen?

Bergabunglah dengan [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) untuk bertemu peserta lain, mengikuti jam konsultasi, dan mendapatkan jawaban atas pertanyaan Anda tentang Agen AI.
## Pelajaran Sebelumnya

[Rekayasa Konteks untuk Agen AI](../12-context-engineering/README.md)

## Pelajaran Berikutnya

[Menjelajahi Microsoft Agent Framework](../14-microsoft-agent-framework/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->