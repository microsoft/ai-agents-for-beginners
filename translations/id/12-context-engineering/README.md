# Rekayasa Konteks untuk Agen AI

[![Rekayasa Konteks](../../../translated_images/id/lesson-12-thumbnail.ed19c94463e774d4.webp)](https://youtu.be/F5zqRV7gEag)

> _(Klik gambar di atas untuk melihat video pelajaran ini)_

Memahami kompleksitas aplikasi yang akan menggunakan agen AI penting untuk membangun agen yang andal. Kita perlu membangun Agen AI yang mampu mengelola informasi secara efektif untuk memenuhi kebutuhan kompleks yang melampaui rekayasa prompt.

Dalam pelajaran ini, kita akan membahas apa itu rekayasa konteks dan perannya dalam membangun agen AI.

## Pendahuluan

Pelajaran ini akan membahas:

• **Apa itu Rekayasa Konteks** dan perbedaannya dari rekayasa prompt.

• **Strategi untuk Rekayasa Konteks yang efektif**, termasuk cara menulis, memilih, memadatkan, dan mengisolasi informasi.

• **Kegagalan Konteks yang Umum** yang dapat menggagalkan agen AI Anda dan cara mengatasinya.

## Tujuan Pembelajaran

Setelah menyelesaikan pelajaran ini, Anda akan memahami cara:

• **Mendefinisikan rekayasa konteks** dan membedakannya dari rekayasa prompt.

• **Mengidentifikasi komponen utama konteks** dalam aplikasi Model Bahasa Besar (LLM) .

• **Menerapkan strategi untuk menulis, memilih, memadatkan, dan mengisolasi konteks** guna meningkatkan kinerja agen.

• **Mengenali kegagalan konteks yang umum** seperti peracunan, distraksi, kebingungan, dan konflik, serta menerapkan teknik mitigasi.

## Apa itu Rekayasa Konteks?

Bagi Agen AI, kontekslah yang mendorong perencanaan tindakan tertentu oleh Agen AI. Rekayasa Konteks adalah praktik memastikan Agen AI memiliki informasi yang tepat untuk menyelesaikan langkah tugas berikutnya. Jendela konteks memiliki kapasitas terbatas, jadi sebagai pembangun agen, kita perlu membangun sistem dan proses untuk mengelola penambahan, penghapusan, dan pemadatan informasi di dalam jendela konteks.

### Rekayasa Prompt vs Rekayasa Konteks

Rekayasa prompt berfokus pada satu set instruksi statis untuk memandu Agen AI secara efektif dengan seperangkat aturan. Rekayasa konteks adalah cara mengelola kumpulan informasi dinamis, termasuk prompt awal, untuk memastikan Agen AI memiliki apa yang dibutuhkannya seiring waktu. Gagasan utama rekayasa konteks adalah membuat proses ini dapat diulang dan diandalkan.

### Jenis-Jenis Konteks

[![Jenis-Jenis Konteks](../../../translated_images/id/context-types.fc10b8927ee43f06.webp)](https://youtu.be/F5zqRV7gEag)

Penting untuk diingat bahwa konteks bukan hanya satu hal. Informasi yang dibutuhkan Agen AI dapat berasal dari berbagai sumber, dan kita bertanggung jawab memastikan agen memiliki akses ke sumber-sumber tersebut:

Jenis konteks yang mungkin perlu dikelola oleh agen AI meliputi:

• **Instruksi:** Ini seperti “aturan” agen—prompt, pesan sistem, contoh few-shot (yang menunjukkan kepada AI cara melakukan sesuatu), serta deskripsi alat yang dapat digunakannya. Di sinilah fokus rekayasa prompt berpadu dengan rekayasa konteks.

• **Pengetahuan:** Ini mencakup fakta, informasi yang diambil dari basis data, atau memori jangka panjang yang telah dikumpulkan agen. Ini termasuk integrasi sistem Retrieval Augmented Generation (RAG) jika agen memerlukan akses ke berbagai penyimpanan pengetahuan dan basis data.

• **Alat:** Ini adalah definisi fungsi eksternal, API, dan MCP Server yang dapat dipanggil agen, beserta umpan balik (berupa hasil) yang diperoleh dari penggunaannya.

• **Riwayat Percakapan:** Dialog berkelanjutan dengan pengguna. Seiring waktu, percakapan ini menjadi lebih panjang dan kompleks sehingga menggunakan ruang di jendela konteks.

• **Preferensi Pengguna:** Informasi yang dipelajari tentang hal-hal yang disukai atau tidak disukai pengguna dari waktu ke waktu. Informasi ini dapat disimpan dan digunakan saat mengambil keputusan penting untuk membantu pengguna.

## Strategi untuk Rekayasa Konteks yang Efektif

### Strategi Perencanaan

[![Praktik Terbaik Rekayasa Konteks](../../../translated_images/id/best-practices.f4170873dc554f58.webp)](https://youtu.be/F5zqRV7gEag)

Rekayasa konteks yang baik dimulai dengan perencanaan yang baik. Berikut pendekatan yang dapat membantu Anda mulai memikirkan cara menerapkan konsep rekayasa konteks:

1. **Tentukan Hasil yang Jelas** - Hasil tugas yang akan diberikan kepada Agen AI harus didefinisikan dengan jelas. Jawablah pertanyaan: “Seperti apa keadaan setelah Agen AI menyelesaikan tugasnya?” Dengan kata lain, perubahan, informasi, atau respons apa yang seharusnya diperoleh pengguna setelah berinteraksi dengan Agen AI.
2. **Petakan Konteks** - Setelah mendefinisikan hasil yang diharapkan dari Agen AI, Anda perlu menjawab pertanyaan: “Informasi apa yang dibutuhkan Agen AI untuk menyelesaikan tugas ini?” Dengan begitu, Anda dapat mulai memetakan lokasi informasi tersebut.
3. **Buat Alur Konteks** - Setelah mengetahui lokasi informasinya, Anda perlu menjawab pertanyaan: “Bagaimana Agen akan mendapatkan informasi ini?” Hal ini dapat dilakukan dengan berbagai cara, termasuk RAG, penggunaan MCP server, dan alat lainnya.

### Strategi Praktis

Perencanaan itu penting, tetapi setelah informasi mulai mengalir ke jendela konteks agen kita, kita perlu strategi praktis untuk mengelolanya:

#### Mengelola Konteks

Meskipun sebagian informasi akan ditambahkan ke jendela konteks secara otomatis, rekayasa konteks berarti mengambil peran yang lebih aktif dalam mengelola informasi ini, yang dapat dilakukan dengan beberapa strategi:

 1. **Catatan Kerja Agen**
 Ini memungkinkan Agen AI mencatat informasi yang relevan tentang tugas saat ini dan interaksi pengguna selama satu sesi. Catatan ini sebaiknya berada di luar jendela konteks, dalam file atau objek runtime yang dapat diambil kembali oleh agen selama sesi jika diperlukan.

 2. **Memori**
 Catatan kerja berguna untuk mengelola informasi di luar jendela konteks dalam satu sesi. Memori memungkinkan agen menyimpan dan mengambil informasi relevan di berbagai sesi. Ini dapat mencakup ringkasan, preferensi pengguna, dan umpan balik untuk peningkatan di masa mendatang.

 3. **Memadatkan Konteks**
  Saat jendela konteks membesar dan mendekati batasnya, teknik seperti peringkasan dan pemangkasan dapat digunakan. Ini mencakup mempertahankan hanya informasi yang paling relevan atau menghapus pesan lama.
  
 4. **Sistem Multi-Agen**
  Mengembangkan sistem multi-agen merupakan salah satu bentuk rekayasa konteks karena setiap agen memiliki jendela konteksnya sendiri. Cara konteks itu dibagikan dan diteruskan ke agen lain perlu direncanakan saat membangun sistem ini.
  
 5. **Lingkungan Sandbox**
  Jika agen perlu menjalankan kode atau memproses banyak informasi dalam dokumen, pemrosesan hasilnya dapat menggunakan banyak token. Alih-alih menyimpan semuanya di jendela konteks, agen dapat menggunakan lingkungan sandbox untuk menjalankan kode tersebut dan hanya membaca hasil serta informasi relevan lainnya.
  
 6. **Objek Status Runtime**
   Caranya adalah dengan membuat wadah informasi untuk mengelola situasi ketika Agen perlu mengakses informasi tertentu. Untuk tugas yang kompleks, cara ini memungkinkan Agen menyimpan hasil setiap subtugas secara bertahap, sehingga konteks tetap terhubung hanya dengan subtugas tersebut.

#### Memeriksa Konteks

Setelah menerapkan salah satu strategi ini, ada baiknya memeriksa apa yang sebenarnya diterima model pada pemanggilan berikutnya. Pertanyaan yang berguna untuk proses debug adalah:

> Apakah agen memuat terlalu banyak konteks, konteks yang keliru, atau melewatkan konteks yang dibutuhkannya?

Anda tidak perlu mencatat prompt mentah, keluaran alat, atau isi memori untuk menjawab pertanyaan itu. Dalam produksi, utamakan catatan pemeriksaan konteks berukuran kecil yang mencatat jumlah, id, hash, dan label kebijakan:

- **Pemilihan:** Catat berapa banyak potongan, alat, atau memori kandidat yang dipertimbangkan, berapa yang dipilih, serta aturan atau skor yang menyebabkan sisanya disaring.
- **Pemadatan:** Catat rentang sumber atau id jejak, id ringkasan, perkiraan jumlah token sebelum dan sesudah pemadatan, serta apakah konten mentah dikecualikan dari pemanggilan berikutnya.
- **Isolasi:** Catat subtugas mana yang dijalankan dalam agen, sesi, atau sandbox terpisah; ringkasan terbatas apa yang dikembalikan; dan apakah keluaran alat yang besar tetap berada di luar konteks agen induk.
- **Memori dan RAG:** Simpan id dokumen hasil pengambilan, id memori, skor, id yang dipilih, dan status penyamaran, bukan teks lengkap yang diambil.
- **Keamanan dan privasi:** Utamakan hash, id, kelompok token, dan label kebijakan daripada teks prompt sensitif, argumen alat, hasil alat, atau isi memori pengguna.

Tujuannya bukan menyimpan lebih banyak konteks. Tujuannya adalah menyisakan cukup bukti agar pengembang dapat mengetahui strategi konteks mana yang dijalankan dan apakah strategi itu mengubah pemanggilan model berikutnya sesuai harapan.

### Contoh Rekayasa Konteks

Misalkan kita ingin agen AI **"Pesankan perjalanan ke Paris untuk saya."**

• Agen sederhana yang hanya menggunakan rekayasa prompt mungkin hanya akan menjawab: **"Baik, kapan Anda ingin pergi ke Paris?**". Agen itu hanya memproses pertanyaan langsung Anda saat pengguna mengajukannya.

• Agen yang menggunakan strategi rekayasa konteks yang telah dibahas akan melakukan lebih banyak hal. Bahkan sebelum menjawab, sistemnya mungkin akan:

  ◦ **Memeriksa kalender Anda** untuk mencari tanggal yang tersedia (dengan mengambil data waktu nyata).

 ◦ **Mengingat preferensi perjalanan sebelumnya** (dari memori jangka panjang) seperti maskapai pilihan, anggaran, atau apakah Anda lebih menyukai penerbangan langsung.

 ◦ **Mengidentifikasi alat yang tersedia** untuk pemesanan penerbangan dan hotel.

- Lalu, contoh responsnya bisa seperti ini: “Hai [Your Name]! Saya lihat Anda senggang pada minggu pertama bulan Oktober. Apakah saya perlu mencari penerbangan langsung ke Paris dengan [Preferred Airline] anggaran Anda yang biasanya sebesar [Budget]?” Respons yang lebih kaya dan peka terhadap konteks ini menunjukkan kekuatan rekayasa konteks.

## Kegagalan Konteks yang Umum

### Peracunan Konteks

**Apa itu:** Ketika halusinasi (informasi keliru yang dihasilkan oleh LLM) atau kesalahan masuk ke dalam konteks dan berulang kali dirujuk, sehingga agen mengejar tujuan yang mustahil atau menyusun strategi yang tidak masuk akal.

**Yang perlu dilakukan:** Terapkan **validasi konteks** dan **karantina**. Validasi informasi sebelum ditambahkan ke memori jangka panjang. Jika terdeteksi kemungkinan peracunan, mulai utas konteks baru untuk mencegah penyebaran informasi yang keliru.

**Contoh Pemesanan Perjalanan:** Agen Anda berhalusinasi tentang **penerbangan langsung dari bandara lokal kecil ke kota internasional yang jauh** padahal bandara tersebut sebenarnya tidak melayani penerbangan internasional. Detail penerbangan yang tidak ada ini tersimpan dalam konteks. Kemudian, saat Anda meminta agen memesan, agen terus mencoba mencari tiket untuk rute yang mustahil ini, sehingga berulang kali terjadi kesalahan.

**Solusi:** Terapkan langkah yang **memvalidasi keberadaan penerbangan dan rute melalui API waktu nyata** _sebelum_ menambahkan detail penerbangan ke konteks kerja agen. Jika validasi gagal, informasi yang keliru tersebut “dikarantina” dan tidak digunakan lagi.

### Distraksi Konteks

**Apa itu:** Ketika konteks menjadi begitu besar sehingga model terlalu berfokus pada riwayat yang terkumpul alih-alih menggunakan apa yang dipelajarinya selama pelatihan, sehingga menghasilkan tindakan yang berulang atau tidak membantu. Model dapat mulai membuat kesalahan bahkan sebelum jendela konteks penuh.

**Yang perlu dilakukan:** Gunakan **peringkasan konteks**. Padatkan informasi yang terkumpul secara berkala menjadi ringkasan yang lebih singkat, dengan mempertahankan detail penting dan menghapus riwayat yang berulang. Ini membantu “mengatur ulang” fokus.

**Contoh Pemesanan Perjalanan:** Anda sudah lama membicarakan berbagai destinasi impian, termasuk menceritakan secara terperinci perjalanan backpacking dua tahun lalu. Ketika akhirnya Anda meminta **"carikan saya penerbangan murah untuk** **bulan depan****,"** agen malah tersendat oleh detail lama yang tidak relevan dan terus bertanya tentang perlengkapan backpacking atau rencana perjalanan Anda sebelumnya, sehingga mengabaikan permintaan Anda saat ini.

**Solusi:** Setelah sejumlah giliran tertentu atau ketika konteks menjadi terlalu besar, agen sebaiknya **merangkum bagian percakapan terbaru dan paling relevan** —dengan berfokus pada tanggal perjalanan dan tujuan Anda saat ini—lalu menggunakan ringkasan yang dipadatkan itu untuk pemanggilan LLM berikutnya dan membuang obrolan lama yang kurang relevan.

### Kebingungan Konteks

**Apa itu:** Ketika konteks yang tidak diperlukan, sering kali berupa terlalu banyak alat yang tersedia, menyebabkan model menghasilkan respons buruk atau memanggil alat yang tidak relevan. Model yang lebih kecil sangat rentan terhadap hal ini.

**Yang perlu dilakukan:** Terapkan **pengelolaan kumpulan alat** dengan teknik RAG. Simpan deskripsi alat dalam basis data vektor dan pilih _hanya_ alat yang paling relevan untuk setiap tugas tertentu. Penelitian menunjukkan bahwa pilihan alat sebaiknya dibatasi hingga kurang dari 30.

**Contoh Pemesanan Perjalanan:** Agen Anda memiliki akses ke puluhan alat: `book_flight`, `book_hotel`, `rent_car`, `find_tours`, `currency_converter`, `weather_forecast`, `restaurant_reservations`, dan sebagainya. Anda bertanya, **"Apa cara terbaik untuk bepergian di Paris?"** Karena jumlah alat yang sangat banyak, agen menjadi bingung dan mencoba memanggil `book_flight` _di_ Paris, atau `rent_car` meskipun Anda lebih menyukai transportasi umum, karena deskripsi alat mungkin saling tumpang tindih atau agen tidak mampu menentukan alat yang paling sesuai.

**Solusi:** Gunakan **RAG pada deskripsi alat**. Saat Anda bertanya tentang cara bepergian di Paris, sistem secara dinamis mengambil _hanya_ alat yang paling relevan seperti `rent_car` atau `public_transport_info` berdasarkan kueri Anda, lalu menyajikan “kumpulan” alat yang terfokus kepada LLM.

### Konflik Konteks

**Apa itu:** Ketika terdapat informasi yang saling bertentangan dalam konteks, sehingga penalaran tidak konsisten atau respons akhir buruk. Hal ini sering terjadi saat informasi datang secara bertahap dan asumsi awal yang keliru tetap tersimpan dalam konteks.

**Yang perlu dilakukan:** Gunakan **pemangkasan konteks** dan **pengalihan**. Pemangkasan berarti menghapus informasi yang sudah usang atau bertentangan saat detail baru tiba. Pengalihan memberi model ruang kerja “catatan kerja” terpisah untuk memproses informasi tanpa memenuhi konteks utama.

**Contoh Pemesanan Perjalanan:** Awalnya, Anda memberi tahu agen Anda, **"Saya ingin terbang dengan kelas ekonomi."** Kemudian, dalam percakapan, Anda berubah pikiran dan berkata, **"Sebenarnya, untuk perjalanan ini, mari kita pilih kelas bisnis."** Jika kedua instruksi tetap ada dalam konteks, agen mungkin menerima hasil pencarian yang bertentangan atau bingung menentukan preferensi mana yang harus diprioritaskan.

**Solusi:** Terapkan **pemangkasan konteks**. Ketika instruksi baru bertentangan dengan instruksi lama, instruksi lama dihapus atau secara eksplisit digantikan dalam konteks. Sebagai alternatif, agen dapat menggunakan **catatan sementara** untuk menyelaraskan preferensi yang bertentangan sebelum mengambil keputusan, sehingga hanya instruksi akhir yang konsisten yang memandu tindakannya.

## Punya Pertanyaan Lain tentang Rekayasa Konteks?

Bergabunglah dengan [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) untuk bertemu pelajar lain, mengikuti sesi konsultasi, dan mendapatkan jawaban atas pertanyaan Anda tentang Agen AI.
## Pelajaran Sebelumnya

[Protokol Agentik](../11-agentic-protocols/README.md)

## Pelajaran Berikutnya

[Memori untuk Agen AI](../13-agent-memory/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->