# Menggunakan Protokol Agentik (MCP, A2A, dan NLWeb)

[![Protokol Agentik](../../../translated_images/id/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Klik gambar di atas untuk menonton video pelajaran ini)_

Seiring meningkatnya penggunaan agen AI, kebutuhan akan protokol yang memastikan standardisasi, keamanan, dan mendukung inovasi terbuka juga meningkat. Dalam pelajaran ini, kita akan membahas 3 protokol yang berupaya memenuhi kebutuhan ini - Model Context Protocol (MCP), Agent to Agent (A2A), dan Natural Language Web (NLWeb).

## Pendahuluan

Dalam pelajaran ini, kita akan membahas:

• Bagaimana **MCP** memungkinkan Agen AI mengakses alat dan data eksternal untuk menyelesaikan tugas pengguna.

•  Bagaimana **A2A** memungkinkan komunikasi dan kolaborasi antara berbagai agen AI.

• Bagaimana **NLWeb** menghadirkan antarmuka bahasa alami ke situs web mana pun, sehingga Agen AI dapat menemukan dan berinteraksi dengan kontennya.

## Tujuan Pembelajaran

• **Mengidentifikasi** tujuan inti dan manfaat MCP, A2A, dan NLWeb dalam konteks agen AI.

• **Menjelaskan** bagaimana setiap protokol memfasilitasi komunikasi dan interaksi antara LLM, alat, dan agen lainnya.

• **Mengenali** peran berbeda yang dimainkan setiap protokol dalam membangun sistem agentik yang kompleks.

## Model Context Protocol

**Model Context Protocol (MCP)** adalah standar terbuka yang menyediakan cara terstandarisasi bagi aplikasi untuk memberikan konteks dan alat kepada LLM. Ini memungkinkan adanya "adaptor universal" ke berbagai sumber data dan alat yang dapat dihubungkan oleh Agen AI dengan cara yang konsisten.

Mari kita lihat komponen MCP, manfaatnya dibandingkan penggunaan API secara langsung, dan contoh bagaimana agen AI dapat menggunakan server MCP.

### Komponen Inti MCP

MCP beroperasi dengan **arsitektur klien-server** dan komponen intinya adalah:

• **Host** adalah aplikasi LLM (misalnya editor kode seperti VSCode) yang memulai koneksi ke Server MCP.

• **Klien** adalah komponen di dalam aplikasi host yang memelihara koneksi satu-ke-satu dengan server.

• **Server** adalah program ringan yang mengekspos kemampuan tertentu.

Protokol ini mencakup tiga primitif inti yang merupakan kemampuan Server MCP:

• **Alat**: Ini adalah tindakan atau fungsi terpisah yang dapat dipanggil oleh agen AI untuk melakukan suatu tindakan. Misalnya, layanan cuaca mungkin mengekspos alat "get weather", atau server e-commerce mungkin mengekspos alat "purchase product". Server MCP mengiklankan nama, deskripsi, serta skema input/output setiap alat dalam daftar kemampuannya.

• **Sumber daya**: Ini adalah item data atau dokumen hanya-baca yang dapat disediakan oleh server MCP dan dapat diambil oleh klien sesuai permintaan. Contohnya mencakup konten berkas, rekaman basis data, atau berkas log. Sumber daya dapat berupa teks (seperti kode atau JSON) atau biner (seperti gambar atau PDF).

• **Prompt**: Ini adalah templat yang telah ditentukan sebelumnya yang memberikan saran prompt, sehingga memungkinkan alur kerja yang lebih kompleks.

### Manfaat MCP

MCP menawarkan keunggulan signifikan bagi Agen AI:

• **Penemuan Alat Dinamis**: Agen dapat secara dinamis menerima daftar alat yang tersedia dari server, beserta deskripsi fungsinya. Hal ini berbeda dengan API tradisional, yang sering kali memerlukan pengodean statis untuk integrasi, sehingga setiap perubahan API memerlukan pembaruan kode. MCP menawarkan pendekatan "integrasikan sekali", yang menghasilkan kemampuan beradaptasi lebih tinggi.

• **Interoperabilitas Antar-LLM**: MCP berfungsi dengan berbagai LLM, sehingga memberikan fleksibilitas untuk mengganti model inti guna mengevaluasi kinerja yang lebih baik.

• **Keamanan Terstandarisasi**: MCP menyertakan metode autentikasi standar, sehingga meningkatkan skalabilitas saat menambahkan akses ke server MCP tambahan. Ini lebih sederhana daripada mengelola berbagai kunci dan jenis autentikasi untuk beragam API tradisional.

### Contoh MCP

![Diagram MCP](../../../translated_images/id/mcp-diagram.e4ca1cbd551444a1.webp)

Bayangkan seorang pengguna ingin memesan penerbangan menggunakan asisten AI yang didukung MCP.

1. **Koneksi**: Asisten AI (klien MCP) terhubung ke server MCP yang disediakan oleh maskapai.

2. **Penemuan Alat**: Klien bertanya kepada server MCP maskapai, "Alat apa saja yang tersedia?" Server menjawab dengan alat seperti "search flights" dan "book flights".

3. **Pemanggilan Alat**: Kemudian Anda meminta asisten AI, "Tolong cari penerbangan dari Portland ke Honolulu." Asisten AI, dengan menggunakan LLM-nya, mengidentifikasi bahwa ia perlu memanggil alat "search flights" dan meneruskan parameter yang relevan (asal, tujuan) ke server MCP.

4. **Eksekusi dan Respons**: Server MCP, yang bertindak sebagai pembungkus, melakukan panggilan sebenarnya ke API pemesanan internal maskapai. Server kemudian menerima informasi penerbangan (misalnya, data JSON) dan mengirimkannya kembali ke asisten AI.

5. **Interaksi Lanjutan**: Asisten AI menyajikan pilihan penerbangan. Setelah Anda memilih penerbangan, asisten mungkin memanggil alat "book flight" pada server MCP yang sama untuk menyelesaikan pemesanan.

## Agent-to-Agent Protocol (A2A)

MCP berfokus pada menghubungkan LLM ke alat, sedangkan **protokol Agent-to-Agent (A2A)** melangkah lebih jauh dengan memungkinkan komunikasi dan kolaborasi antara berbagai agen AI.  A2A menghubungkan agen AI di berbagai organisasi, lingkungan, dan tumpukan teknologi untuk menyelesaikan tugas bersama.

Kita akan mengkaji komponen dan manfaat A2A, beserta contoh penerapannya dalam aplikasi perjalanan kita.

[Notebook agen perjalanan](./code_samples/11-a2a-agent-framework.ipynb) meneruskan pesan antaragen dalam satu proses Python. Notebook ini menggunakan [penyiapan kursus standar](../00-course-setup/README.md), bukan klien atau server A2A.

Untuk terhubung ke agen A2A jarak jauh, instal [persyaratan A2A opsional](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) di lingkungan yang sama. Dari akar repositori, jalankan `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. Ini menginstal adaptor pratinjau Microsoft `agent-framework-a2a` dan pustaka protokol `a2a-sdk` yang kompatibel. Lihat [Hubungkan ke agen A2A](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) untuk contoh klien.

### Komponen Inti A2A

A2A berfokus pada memungkinkan komunikasi antaragen dan membuat mereka bekerja sama untuk menyelesaikan subtugas pengguna. Setiap komponen protokol berkontribusi pada hal ini:

#### Kartu Agen

Serupa dengan cara server MCP membagikan daftar alat, Kartu Agen memiliki:
- Nama Agen .
- **Deskripsi tugas umum** yang diselesaikannya.
- **Daftar keterampilan khusus** beserta deskripsi untuk membantu agen lain (atau bahkan pengguna manusia) memahami kapan dan mengapa mereka ingin memanggil agen tersebut.
- **URL Endpoint saat ini** dari agen
- **Versi** dan **kemampuan** agen, seperti respons streaming dan notifikasi push.

#### Eksekutor Agen

Eksekutor Agen bertanggung jawab untuk **meneruskan konteks obrolan pengguna ke agen jarak jauh**; agen jarak jauh memerlukan konteks ini untuk memahami tugas yang perlu diselesaikan. Di server A2A, agen menggunakan Large Language Model (LLM)-nya sendiri untuk mengurai permintaan masuk dan menjalankan tugas menggunakan alat internalnya sendiri.

#### Artefak

Setelah agen jarak jauh menyelesaikan tugas yang diminta, hasil kerjanya dibuat sebagai artefak.  Artefak **berisi hasil kerja agen**, **deskripsi tentang hal yang telah diselesaikan**, dan **konteks teks** yang dikirim melalui protokol. Setelah artefak dikirim, koneksi dengan agen jarak jauh ditutup hingga dibutuhkan kembali.

#### Antrean Peristiwa

Komponen ini digunakan untuk **menangani pembaruan dan meneruskan pesan**. Komponen ini sangat penting dalam produksi sistem agentik untuk mencegah koneksi antaragen ditutup sebelum tugas selesai, terutama ketika penyelesaian tugas dapat memerlukan waktu lebih lama.

### Manfaat A2A

• **Kolaborasi yang Ditingkatkan**: A2A memungkinkan agen dari vendor dan platform berbeda untuk berinteraksi, berbagi konteks, dan bekerja sama, sehingga memfasilitasi otomatisasi yang lancar di berbagai sistem yang biasanya tidak terhubung.

• **Fleksibilitas Pemilihan Model**: Setiap agen A2A dapat menentukan LLM yang digunakannya untuk menangani permintaan, sehingga memungkinkan penggunaan model yang dioptimalkan atau disesuaikan untuk setiap agen, berbeda dengan koneksi LLM tunggal dalam beberapa skenario MCP.

• **Autentikasi Bawaan**: Autentikasi terintegrasi langsung ke dalam protokol A2A, menyediakan kerangka keamanan yang tangguh untuk interaksi agen.

### Contoh A2A

![Diagram A2A](../../../translated_images/id/A2A-Diagram.8666928d648acc26.webp)

Mari kita kembangkan skenario pemesanan perjalanan kita, tetapi kali ini menggunakan A2A.

1. **Permintaan Pengguna ke Multi-Agen**: Seorang pengguna berinteraksi dengan klien/agen A2A "Agen Perjalanan", mungkin dengan berkata, "Tolong pesan seluruh perjalanan ke Honolulu untuk minggu depan, termasuk penerbangan, hotel, dan mobil sewaan".

2. **Orkestrasi oleh Agen Perjalanan**: Agen Perjalanan menerima permintaan kompleks ini. Agen menggunakan LLM-nya untuk menalar tugas tersebut dan menentukan bahwa ia perlu berinteraksi dengan agen khusus lainnya.

3. **Komunikasi Antaragen**: Agen Perjalanan kemudian menggunakan protokol A2A untuk terhubung ke agen lanjutan, seperti "Agen Maskapai", "Agen Hotel", dan "Agen Penyewaan Mobil" yang dibuat oleh perusahaan berbeda.

4. **Pelaksanaan Tugas yang Didelegasikan**: Agen Perjalanan mengirimkan tugas tertentu kepada agen-agen khusus ini (misalnya, "Cari penerbangan ke Honolulu", "Pesan hotel", "Sewa mobil"). Masing-masing agen khusus ini, yang menjalankan LLM sendiri dan menggunakan alatnya sendiri (yang bisa saja berupa server MCP), mengerjakan bagian tertentu dari pemesanan.

5. **Respons Gabungan**: Setelah semua agen lanjutan menyelesaikan tugasnya, Agen Perjalanan mengumpulkan hasilnya (detail penerbangan, konfirmasi hotel, pemesanan mobil sewaan) dan mengirimkan respons menyeluruh bergaya obrolan kepada pengguna.

## Natural Language Web (NLWeb)

Situs web telah lama menjadi cara utama bagi pengguna untuk mengakses informasi dan data di seluruh internet.

Mari kita lihat berbagai komponen NLWeb, manfaat NLWeb, serta contoh cara kerja NLWeb dengan melihat aplikasi perjalanan kita.

### Komponen NLWeb

- **Aplikasi NLWeb (Kode Layanan Inti)**: Sistem yang memproses pertanyaan dalam bahasa alami. Sistem ini menghubungkan berbagai bagian platform untuk membuat respons. Anggaplah sebagai **mesin yang mendukung fitur bahasa alami** sebuah situs web.

- **Protokol NLWeb**: Ini adalah **sekumpulan aturan dasar untuk interaksi bahasa alami** dengan situs web. Protokol ini mengirimkan respons dalam format JSON (sering kali menggunakan Schema.org). Tujuannya adalah menciptakan landasan sederhana untuk “Web AI”, sama seperti HTML memungkinkan dokumen dibagikan secara daring.

- **Server MCP (Endpoint Model Context Protocol)**: Setiap penyiapan NLWeb juga berfungsi sebagai **server MCP**. Artinya, server ini dapat **membagikan alat (seperti metode “ask”) dan data** dengan sistem AI lainnya. Dalam praktiknya, hal ini membuat konten dan kemampuan situs web dapat digunakan oleh agen AI, sehingga situs tersebut dapat menjadi bagian dari “ekosistem agen” yang lebih luas.

- **Model Embedding**: Model ini digunakan untuk **mengubah konten situs web menjadi representasi numerik yang disebut vektor** (embedding). Vektor ini menangkap makna dengan cara yang dapat dibandingkan dan ditelusuri oleh komputer. Vektor disimpan dalam basis data khusus, dan pengguna dapat memilih model embedding yang ingin digunakan.

- **Basis Data Vektor (Mekanisme Pengambilan)**: Basis data ini **menyimpan embedding konten situs web**. Ketika seseorang mengajukan pertanyaan, NLWeb memeriksa basis data vektor untuk menemukan informasi yang paling relevan dengan cepat. Basis data ini memberikan daftar kemungkinan jawaban dengan cepat, yang diurutkan berdasarkan kemiripan. NLWeb berfungsi dengan berbagai sistem penyimpanan vektor seperti Qdrant, Snowflake, Milvus, Azure AI Search, dan Elasticsearch.

### NLWeb sebagai Contoh

![NLWeb](../../../translated_images/id/nlweb-diagram.c1e2390b310e5fe4.webp)

Pertimbangkan kembali situs web pemesanan perjalanan kita, tetapi kali ini didukung oleh NLWeb.

1. **Penyerapan Data**: Katalog produk yang sudah ada di situs web perjalanan (misalnya, daftar penerbangan, deskripsi hotel, paket tur) diformat menggunakan Schema.org atau dimuat melalui umpan RSS. Alat NLWeb menyerap data terstruktur ini, membuat embedding, dan menyimpannya dalam basis data vektor lokal atau jarak jauh.

2. **Kueri Bahasa Alami (Manusia)**: Seorang pengguna mengunjungi situs web dan, alih-alih menavigasi menu, mengetikkan kueri ke antarmuka obrolan: "Carikan hotel ramah keluarga di Honolulu dengan kolam renang untuk minggu depan".

3. **Pemrosesan NLWeb**: Aplikasi NLWeb menerima kueri ini. Aplikasi mengirimkan kueri ke LLM untuk dipahami dan secara bersamaan mencari daftar hotel yang relevan di basis data vektornya.

4. **Hasil Akurat**: LLM membantu menafsirkan hasil pencarian dari basis data, mengidentifikasi kecocokan terbaik berdasarkan kriteria "ramah keluarga", "kolam renang", dan "Honolulu", lalu menyusun respons dalam bahasa alami. Yang terpenting, respons merujuk pada hotel sungguhan dari katalog situs web, sehingga menghindari informasi yang dibuat-buat.

5. **Interaksi Agen AI**: Karena NLWeb berfungsi sebagai server MCP, agen perjalanan AI eksternal juga dapat terhubung ke instans NLWeb situs web ini. Agen AI kemudian dapat menggunakan metode MCP `ask` untuk mengajukan kueri langsung ke situs web: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. Instans NLWeb akan memprosesnya, memanfaatkan basis data informasi restoran (jika dimuat), dan mengembalikan respons JSON terstruktur.

### Punya Pertanyaan Lain tentang MCP/A2A/NLWeb?

Bergabunglah dengan [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) untuk bertemu pelajar lain, menghadiri jam konsultasi, dan mendapatkan jawaban atas pertanyaan Anda tentang Agen AI.

## Sumber Daya

- [MCP untuk Pemula](https://aka.ms/mcp-for-beginners)  
- [Alat MCP Agent Framework](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Migrasi ke MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [Repositori NLWeb](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## Pelajaran Sebelumnya

[Agen AI dalam Produksi](../10-ai-agents-production/README.md)

## Pelajaran Berikutnya

[Rekayasa Konteks untuk Agen AI](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->