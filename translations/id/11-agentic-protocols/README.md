# Menggunakan Protokol Agentik (MCP, A2A, dan NLWeb)

[![Protokol Agentik](../../../translated_images/id/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Klik gambar di atas untuk melihat video pelajaran ini)_

Seiring meningkatnya penggunaan agen AI, kebutuhan akan protokol yang memastikan standardisasi, keamanan, dan mendukung inovasi terbuka juga meningkat. Dalam pelajaran ini, kita akan membahas 3 protokol yang berupaya memenuhi kebutuhan ini - Model Context Protocol (MCP), Agent to Agent (A2A) dan Natural Language Web (NLWeb).

## Pendahuluan

Dalam pelajaran ini, kita akan membahas:

• Bagaimana **MCP** memungkinkan Agen AI mengakses alat dan data eksternal untuk menyelesaikan tugas pengguna.

• Bagaimana **A2A** memungkinkan komunikasi dan kolaborasi antara berbagai agen AI.

• Bagaimana **NLWeb** menghadirkan antarmuka bahasa alami ke situs web mana pun sehingga Agen AI dapat menemukan dan berinteraksi dengan kontennya.

## Tujuan Pembelajaran

• **Mengidentifikasi** tujuan inti dan manfaat MCP, A2A, dan NLWeb dalam konteks agen AI.

• **Menjelaskan** cara setiap protokol memfasilitasi komunikasi dan interaksi antara LLM, alat, dan agen lainnya.

• **Mengenali** peran berbeda yang dimainkan setiap protokol dalam membangun sistem agentik yang kompleks.

## Model Context Protocol

Protokol **Model Context Protocol (MCP)** adalah standar terbuka yang menyediakan cara terstandarisasi bagi aplikasi untuk memberikan konteks dan alat kepada LLM. Ini memungkinkan adanya "adaptor universal" ke berbagai sumber data dan alat yang dapat dihubungkan oleh Agen AI dengan cara yang konsisten.

Mari kita lihat komponen MCP, manfaatnya dibandingkan penggunaan API secara langsung, dan contoh cara agen AI menggunakan server MCP.

### Komponen Inti MCP

MCP beroperasi dengan **arsitektur klien-server** dan komponen intinya adalah:

• **Host** adalah aplikasi LLM (misalnya editor kode seperti VSCode) yang memulai koneksi ke Server MCP.

• **Klien** adalah komponen di dalam aplikasi host yang mempertahankan koneksi satu-ke-satu dengan server.

• **Server** adalah program ringan yang mengekspos kemampuan tertentu.

Protokol ini mencakup tiga primitif inti yang merupakan kemampuan Server MCP:

• **Alat**: Ini adalah tindakan atau fungsi terpisah yang dapat dipanggil agen AI untuk melakukan suatu tindakan. Misalnya, layanan cuaca dapat mengekspos alat "get weather", atau server e-commerce dapat mengekspos alat "purchase product". Server MCP mengiklankan nama, deskripsi, dan skema masukan/keluaran setiap alat dalam daftar kemampuannya.

• **Sumber daya**: Ini adalah item data atau dokumen hanya-baca yang dapat disediakan oleh server MCP, dan klien dapat mengambilnya sesuai kebutuhan. Contohnya mencakup isi file, catatan basis data, atau file log. Sumber daya dapat berupa teks (seperti kode atau JSON) atau biner (seperti gambar atau PDF).

• **Prompt**: Ini adalah templat yang telah ditentukan sebelumnya yang menyediakan saran prompt, sehingga memungkinkan alur kerja yang lebih kompleks.

### Manfaat MCP

MCP menawarkan keuntungan signifikan bagi Agen AI:

• **Penemuan Alat Dinamis**: Agen dapat secara dinamis menerima daftar alat yang tersedia dari server beserta deskripsi fungsinya. Ini berbeda dengan API tradisional, yang sering kali memerlukan pengodean integrasi secara statis, sehingga setiap perubahan API mengharuskan pembaruan kode. MCP menawarkan pendekatan "integrasikan sekali", yang menghasilkan kemampuan adaptasi lebih baik.

• **Interoperabilitas di Berbagai LLM**: MCP berfungsi di berbagai LLM, sehingga memberikan fleksibilitas untuk mengganti model inti guna mengevaluasi kinerja yang lebih baik.

• **Keamanan Terstandarisasi**: MCP menyertakan metode autentikasi standar, sehingga meningkatkan skalabilitas saat menambahkan akses ke server MCP tambahan. Ini lebih sederhana daripada mengelola berbagai kunci dan jenis autentikasi untuk beragam API tradisional.

### Contoh MCP

![Diagram MCP](../../../translated_images/id/mcp-diagram.e4ca1cbd551444a1.webp)

Bayangkan pengguna ingin memesan penerbangan menggunakan asisten AI yang didukung MCP.

1. **Koneksi**: Asisten AI (klien MCP) terhubung ke server MCP yang disediakan oleh maskapai.

2. **Penemuan Alat**: Klien bertanya kepada server MCP maskapai, "Alat apa saja yang tersedia?" Server merespons dengan alat seperti "search flights" dan "book flights".

3. **Pemanggilan Alat**: Lalu Anda meminta asisten AI, "Tolong cari penerbangan dari Portland ke Honolulu." Asisten AI, dengan menggunakan LLM-nya, mengidentifikasi bahwa ia perlu memanggil alat "search flights" dan meneruskan parameter yang relevan (asal, tujuan) ke server MCP.

4. **Eksekusi dan Respons**: Server MCP, yang bertindak sebagai pembungkus, melakukan panggilan sebenarnya ke API pemesanan internal maskapai. Server kemudian menerima informasi penerbangan (misalnya, data JSON) dan mengirimkannya kembali ke asisten AI.

5. **Interaksi Lanjutan**: Asisten AI menampilkan pilihan penerbangan. Setelah Anda memilih penerbangan, asisten mungkin memanggil alat "book flight" di server MCP yang sama untuk menyelesaikan pemesanan.

## Protokol Agen-ke-Agen (A2A)

Meskipun MCP berfokus pada menghubungkan LLM ke alat, **Agent-to-Agent (A2A) protocol** melangkah lebih jauh dengan memungkinkan komunikasi dan kolaborasi antara berbagai agen AI. A2A menghubungkan agen AI dari berbagai organisasi, lingkungan, dan tumpukan teknologi untuk menyelesaikan tugas bersama.

Kita akan memeriksa komponen dan manfaat A2A, beserta contoh penerapannya dalam aplikasi perjalanan kita.

Notebook [travel-agent](./code_samples/11-a2a-agent-framework.ipynb) meneruskan pesan antaragen dalam satu proses Python. Notebook ini menggunakan [penyiapan kursus standar](../00-course-setup/README.md), bukan klien atau server A2A.

Untuk terhubung ke agen A2A jarak jauh, instal [dependensi A2A opsional](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) di lingkungan yang sama. Dari direktori root repositori, jalankan `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. Ini menginstal pratinjau Microsoft `agent-framework-a2a` adapter dan pustaka protokol `a2a-sdk` yang kompatibel. Lihat [Hubungkan ke agen A2A](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) untuk contoh klien.

### Komponen Inti A2A

A2A berfokus pada memungkinkan komunikasi antaragen dan membantu mereka bekerja sama untuk menyelesaikan subtugas pengguna. Setiap komponen protokol berkontribusi pada hal ini:

#### Kartu Agen

Mirip dengan cara server MCP membagikan daftar alat, Kartu Agen memuat:
- Nama Agen.
- Deskripsi **tentang tugas-tugas umum** yang diselesaikannya.
- Daftar **keterampilan tertentu** beserta deskripsi untuk membantu agen lain (atau bahkan pengguna manusia) memahami kapan dan mengapa mereka perlu memanggil agen tersebut.
- URL Endpoint **saat ini** milik agen
- Versi **serta** kemampuan **agen, seperti respons streaming dan notifikasi push.** agen.

#### Eksekutor Agen

Eksekutor Agen bertanggung jawab untuk **meneruskan konteks obrolan pengguna ke agen jarak jauh**, agen jarak jauh memerlukan ini untuk memahami tugas yang harus diselesaikan. Dalam server A2A, agen menggunakan Large Language Model-nya sendiri (LLM) untuk mengurai permintaan masuk dan menjalankan tugas menggunakan alat internalnya sendiri.

#### Artefak

Setelah agen jarak jauh menyelesaikan tugas yang diminta, hasil kerjanya dibuat sebagai artefak. Artefak **berisi hasil pekerjaan agen**, deskripsi **tentang hal yang telah diselesaikan**, serta **konteks teks** yang dikirim melalui protokol. Setelah artefak dikirim, koneksi dengan agen jarak jauh ditutup hingga dibutuhkan kembali.

#### Antrean Peristiwa

Komponen ini digunakan untuk **menangani pembaruan dan meneruskan pesan**. Komponen ini sangat penting dalam sistem agentik produksi untuk mencegah koneksi antaragen terputus sebelum tugas selesai, terutama ketika penyelesaian tugas memerlukan waktu lebih lama.

### Manfaat A2A

• **Kolaborasi yang Ditingkatkan**: A2A memungkinkan agen dari vendor dan platform berbeda untuk berinteraksi, berbagi konteks, dan bekerja sama, sehingga memfasilitasi otomatisasi yang lancar di berbagai sistem yang sebelumnya tidak terhubung.

• **Fleksibilitas Pemilihan Model**: Setiap agen A2A dapat menentukan LLM yang digunakannya untuk menangani permintaan, sehingga memungkinkan penggunaan model yang dioptimalkan atau disetel khusus untuk tiap agen, berbeda dengan satu koneksi LLM dalam beberapa skenario MCP.

• **Autentikasi Bawaan**: Autentikasi terintegrasi langsung ke dalam protokol A2A, sehingga menyediakan kerangka keamanan yang kuat untuk interaksi antaragen.

### Contoh A2A

![Diagram A2A](../../../translated_images/id/A2A-Diagram.8666928d648acc26.webp)

Mari kita kembangkan skenario pemesanan perjalanan kita, kali ini menggunakan A2A.

1. **Permintaan Pengguna kepada Banyak Agen**: Pengguna berinteraksi dengan klien A2A "Agen Perjalanan"/agen, misalnya dengan mengatakan, "Tolong pesan seluruh perjalanan ke Honolulu untuk minggu depan, termasuk penerbangan, hotel, dan mobil sewaan".

2. **Orkestrasi oleh Agen Perjalanan**: Agen Perjalanan menerima permintaan kompleks ini. Agen tersebut menggunakan LLM-nya untuk menalar tugas dan menentukan bahwa ia perlu berinteraksi dengan agen khusus lainnya.

3. **Komunikasi Antaragen**: Agen Perjalanan kemudian menggunakan protokol A2A untuk terhubung ke agen hilir, seperti "Agen Maskapai," "Agen Hotel," dan "Agen Penyewaan Mobil" yang dibuat oleh perusahaan berbeda.

4. **Pelaksanaan Tugas yang Didelegasikan**: Agen Perjalanan mengirimkan tugas tertentu kepada agen khusus tersebut (misalnya, "Cari penerbangan ke Honolulu," "Pesan hotel," "Sewa mobil"). Masing-masing agen khusus ini menjalankan LLM-nya sendiri dan menggunakan alatnya sendiri (yang dapat berupa server MCP), lalu mengerjakan bagian spesifiknya dalam proses pemesanan.

5. **Respons Terpadu**: Setelah semua agen hilir menyelesaikan tugasnya, Agen Perjalanan merangkum hasil (detail penerbangan, konfirmasi hotel, pemesanan mobil sewaan) dan mengirimkan respons menyeluruh bergaya obrolan kepada pengguna.

## Web Bahasa Alami (NLWeb)

Situs web telah lama menjadi cara utama bagi pengguna untuk mengakses informasi dan data di seluruh internet.

Mari kita lihat berbagai komponen NLWeb, manfaat NLWeb, dan contoh cara kerja NLWeb dengan meninjau aplikasi perjalanan kita.

### Komponen NLWeb

- **Aplikasi NLWeb (Kode Layanan Inti)**: Sistem yang memproses pertanyaan dalam bahasa alami. Sistem ini menghubungkan berbagai bagian platform untuk menghasilkan respons. Anda dapat menganggapnya sebagai **mesin yang mendukung fitur bahasa alami** di sebuah situs web.

- **Protokol NLWeb**: Ini adalah **seperangkat aturan dasar untuk interaksi bahasa alami** dengan situs web. Protokol ini mengirimkan respons dalam format JSON (sering kali menggunakan Schema.org). Tujuannya adalah menciptakan fondasi sederhana bagi “Web AI”, seperti halnya HTML memungkinkan dokumen dibagikan secara daring.

- **Server MCP (Endpoint Model Context Protocol)**: Setiap konfigurasi NLWeb juga berfungsi sebagai **server MCP**. Artinya, NLWeb dapat **membagikan alat (seperti metode “ask”) serta data** kepada sistem AI lainnya. Dalam praktiknya, ini membuat konten dan kemampuan situs web dapat digunakan oleh agen AI, sehingga situs tersebut menjadi bagian dari “ekosistem agen” yang lebih luas.

- **Model Embedding**: Model ini digunakan untuk **mengubah konten situs web menjadi representasi numerik yang disebut vektor** (embedding). Vektor ini menangkap makna dengan cara yang memungkinkan komputer membandingkan dan menelusurinya. Vektor disimpan dalam basis data khusus, dan pengguna dapat memilih model embedding yang ingin digunakan.

- **Basis Data Vektor (Mekanisme Pengambilan)**: Basis data ini **menyimpan embedding konten situs web**. Saat seseorang mengajukan pertanyaan, NLWeb memeriksa basis data vektor untuk menemukan informasi paling relevan dengan cepat. NLWeb memberikan daftar kemungkinan jawaban dengan cepat, diurutkan berdasarkan kemiripan. NLWeb bekerja dengan berbagai sistem penyimpanan vektor seperti Qdrant, Snowflake, Milvus, Azure AI Search, dan Elasticsearch.

### Contoh NLWeb

![NLWeb](../../../translated_images/id/nlweb-diagram.c1e2390b310e5fe4.webp)

Pertimbangkan kembali situs web pemesanan perjalanan kita, tetapi kali ini didukung oleh NLWeb.

1. **Penyerapan Data**: Katalog produk yang sudah ada di situs web perjalanan (misalnya, daftar penerbangan, deskripsi hotel, paket wisata) diformat menggunakan Schema.org atau dimuat melalui umpan RSS. Alat NLWeb menyerap data terstruktur ini, membuat embedding, dan menyimpannya dalam basis data vektor lokal atau jarak jauh.

2. **Kueri Bahasa Alami (Manusia)**: Pengguna mengunjungi situs web dan, alih-alih menelusuri menu, mengetik di antarmuka obrolan: "Carikan hotel ramah keluarga di Honolulu dengan kolam renang untuk minggu depan".

3. **Pemrosesan NLWeb**: Aplikasi NLWeb menerima kueri ini. Aplikasi mengirimkan kueri ke LLM untuk dipahami dan secara bersamaan menelusuri basis data vektornya untuk mencari daftar hotel yang relevan.

4. **Hasil Akurat**: LLM membantu menafsirkan hasil pencarian dari basis data, mengidentifikasi kecocokan terbaik berdasarkan kriteria "ramah keluarga", "kolam renang", dan "Honolulu", lalu menyusun respons dalam bahasa alami. Yang terpenting, respons mengacu pada hotel sungguhan dari katalog situs web, sehingga menghindari informasi yang dibuat-buat.

5. **Interaksi Agen AI**: Karena NLWeb berfungsi sebagai server MCP, agen perjalanan AI eksternal juga dapat terhubung ke instans NLWeb situs web ini. Agen AI kemudian dapat menggunakan `ask` metode MCP untuk mengueri situs web secara langsung: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. Instans NLWeb akan memprosesnya dengan memanfaatkan basis data informasi restoran (jika dimuat), dan mengembalikan respons JSON terstruktur.

### Punya Pertanyaan Lain tentang MCP/A2A/NLWeb?

Bergabunglah dengan [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) untuk bertemu peserta lainnya, mengikuti jam konsultasi, dan mendapatkan jawaban atas pertanyaan Anda tentang Agen AI.

## Sumber Daya

- [MCP untuk Pemula](https://aka.ms/mcp-for-beginners)  
- [Alat MCP Agent Framework](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Migrasikan ke MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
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