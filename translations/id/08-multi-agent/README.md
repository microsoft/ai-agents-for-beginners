[![Desain Multi-Agen](../../../translated_images/id/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Klik gambar di atas untuk melihat video pelajaran ini)_

# Pola desain multi-agen

Begitu Anda mulai mengerjakan proyek yang melibatkan banyak agen, Anda perlu mempertimbangkan pola desain multi-agen. Namun, mungkin tidak langsung jelas kapan harus beralih ke multi-agen dan apa saja kelebihannya.

## Pendahuluan

[Notebook multi-agen](./code_samples/08-python-agent-framework.ipynb) menggunakan satu deployment Foundry untuk semua agen. Selesaikan [penyiapan kursus](../00-course-setup/README.md#verify-your-setup); koneksi Bing tidak diperlukan untuk notebook ini.

Dalam pelajaran ini, kita akan menjawab pertanyaan-pertanyaan berikut:

- Dalam skenario apa multi-agen dapat diterapkan?
- Apa kelebihan menggunakan multi-agen dibandingkan satu agen tunggal yang melakukan beberapa tugas?
- Apa saja blok pembangun untuk menerapkan pola desain multi-agen?
- Bagaimana kita dapat melihat interaksi antaragen?

## Tujuan Pembelajaran

Setelah pelajaran ini, Anda seharusnya mampu:

- Mengidentifikasi skenario yang dapat menerapkan multi-agen
- Mengenali kelebihan menggunakan multi-agen dibandingkan satu agen tunggal.
- Memahami blok pembangun untuk menerapkan pola desain multi-agen.

Apa gambaran besarnya?

*Multi-agen adalah pola desain yang memungkinkan banyak agen bekerja sama untuk mencapai tujuan bersama*.

Pola ini banyak digunakan di berbagai bidang, termasuk robotika, sistem otonom, dan komputasi terdistribusi.

## Skenario yang Dapat Menerapkan Multi-Agen

Jadi, skenario apa yang cocok untuk penggunaan multi-agen? Jawabannya, ada banyak skenario yang diuntungkan dengan penggunaan beberapa agen, terutama dalam kasus berikut:

- **Beban kerja besar**: Beban kerja besar dapat dibagi menjadi tugas-tugas yang lebih kecil dan ditugaskan kepada agen yang berbeda, sehingga memungkinkan pemrosesan paralel dan penyelesaian yang lebih cepat. Salah satu contohnya adalah tugas pemrosesan data yang besar.
- **Tugas kompleks**: Tugas kompleks, seperti beban kerja besar, dapat dipecah menjadi subtugas yang lebih kecil dan ditugaskan kepada agen yang berbeda, yang masing-masing memiliki spesialisasi dalam aspek tugas tertentu. Contoh yang baik adalah kendaraan otonom, di mana agen yang berbeda mengelola navigasi, deteksi rintangan, dan komunikasi dengan kendaraan lain.
- **Keahlian yang beragam**: Agen yang berbeda dapat memiliki keahlian yang beragam, sehingga dapat menangani berbagai aspek tugas dengan lebih efektif daripada satu agen. Contoh yang baik untuk kasus ini adalah bidang layanan kesehatan, di mana agen dapat mengelola diagnosis, rencana perawatan, dan pemantauan pasien.

## Kelebihan Menggunakan Multi-Agen Dibandingkan Satu Agen Tunggal

Sistem dengan satu agen dapat bekerja dengan baik untuk tugas-tugas sederhana, tetapi untuk tugas yang lebih kompleks, penggunaan beberapa agen dapat memberikan beberapa kelebihan:

- **Spesialisasi**: Setiap agen dapat memiliki spesialisasi untuk tugas tertentu. Kurangnya spesialisasi pada satu agen berarti Anda memiliki agen yang dapat melakukan segalanya, tetapi mungkin bingung harus melakukan apa saat menghadapi tugas yang kompleks. Misalnya, agen tersebut mungkin akhirnya melakukan tugas yang tidak paling sesuai untuknya.
- **Skalabilitas**: Sistem lebih mudah diskalakan dengan menambahkan lebih banyak agen daripada membebani satu agen.
- **Toleransi Kesalahan**: Jika satu agen gagal, agen lainnya dapat terus berfungsi, sehingga memastikan keandalan sistem.

Mari kita ambil contoh pemesanan perjalanan untuk seorang pengguna. Sistem dengan satu agen harus menangani semua aspek proses pemesanan perjalanan, mulai dari mencari penerbangan hingga memesan hotel dan mobil sewaan. Untuk melakukannya dengan satu agen, agen tersebut perlu memiliki alat untuk menangani semua tugas ini. Hal ini dapat menghasilkan sistem yang kompleks dan monolitik, yang sulit dipelihara dan diskalakan. Sebaliknya, sistem multi-agen dapat memiliki agen yang berbeda dengan spesialisasi dalam mencari penerbangan, memesan hotel, dan memesan mobil sewaan. Ini akan membuat sistem lebih modular, lebih mudah dipelihara, dan skalabel.

Bandingkan ini dengan biro perjalanan yang dijalankan sebagai toko keluarga kecil versus biro perjalanan yang dijalankan sebagai waralaba. Toko keluarga kecil akan memiliki satu agen yang menangani semua aspek proses pemesanan perjalanan, sedangkan waralaba akan memiliki agen yang berbeda untuk menangani berbagai aspek proses pemesanan perjalanan.

## Blok Pembangun untuk Menerapkan Pola Desain Multi-Agen

Sebelum dapat menerapkan pola desain multi-agen, Anda perlu memahami blok pembangun yang menyusun pola ini.

Mari kita perjelas hal ini dengan melihat kembali contoh pemesanan perjalanan untuk seorang pengguna. Dalam kasus ini, blok pembangunnya mencakup:

- **Komunikasi Agen**: Agen untuk mencari penerbangan, memesan hotel, dan mobil sewaan perlu berkomunikasi dan berbagi informasi tentang preferensi dan batasan pengguna. Anda perlu menentukan protokol dan metode untuk komunikasi ini. Secara konkret, ini berarti agen pencari penerbangan perlu berkomunikasi dengan agen pemesan hotel untuk memastikan bahwa hotel dipesan untuk tanggal yang sama dengan penerbangan. Artinya, agen-agen tersebut perlu berbagi informasi tentang tanggal perjalanan pengguna, sehingga Anda perlu menentukan *agen mana yang berbagi informasi dan bagaimana mereka berbagi informasi*.
- **Mekanisme Koordinasi**: Agen perlu mengoordinasikan tindakan mereka untuk memastikan bahwa preferensi dan batasan pengguna terpenuhi. Preferensi pengguna mungkin berupa keinginan untuk menginap di hotel dekat bandara, sementara batasannya mungkin berupa ketersediaan mobil sewaan yang hanya ada di bandara. Artinya, agen pemesan hotel perlu berkoordinasi dengan agen pemesan mobil sewaan untuk memastikan bahwa preferensi dan batasan pengguna terpenuhi. Artinya, Anda perlu menentukan *bagaimana agen mengoordinasikan tindakan mereka*.
- **Arsitektur Agen**: Agen perlu memiliki struktur internal untuk mengambil keputusan dan belajar dari interaksi mereka dengan pengguna. Artinya, agen pencari penerbangan perlu memiliki struktur internal untuk memutuskan penerbangan mana yang akan direkomendasikan kepada pengguna. Artinya, Anda perlu menentukan *bagaimana agen mengambil keputusan dan belajar dari interaksi mereka dengan pengguna*. Contoh cara agen belajar dan berkembang adalah agen pencari penerbangan dapat menggunakan model pembelajaran mesin untuk merekomendasikan penerbangan kepada pengguna berdasarkan preferensi sebelumnya.
- **Visibilitas Interaksi Multi-Agen**: Anda perlu dapat melihat interaksi antaragen. Artinya, Anda perlu memiliki alat dan teknik untuk melacak aktivitas dan interaksi agen. Ini dapat berupa alat pencatatan log dan pemantauan, alat visualisasi, serta metrik kinerja.
- **Pola Multi-Agen**: Ada berbagai pola untuk menerapkan sistem multi-agen, seperti arsitektur terpusat, terdesentralisasi, dan hibrida. Anda perlu menentukan pola yang paling sesuai dengan kasus penggunaan Anda.
- **Keterlibatan manusia**: Dalam kebanyakan kasus, manusia akan tetap terlibat dan Anda perlu memberi tahu agen kapan harus meminta campur tangan manusia. Ini dapat berupa permintaan pengguna untuk hotel atau penerbangan tertentu yang belum direkomendasikan agen, atau permintaan konfirmasi sebelum memesan penerbangan atau hotel.

## Visibilitas Interaksi Multi-Agen

Penting untuk dapat melihat interaksi antaragen. Visibilitas ini sangat penting untuk men-debug, mengoptimalkan, dan memastikan efektivitas sistem secara keseluruhan. Untuk melakukannya, Anda perlu memiliki alat dan teknik untuk melacak aktivitas dan interaksi agen. Ini dapat berupa alat pencatatan log dan pemantauan, alat visualisasi, serta metrik kinerja.

Misalnya, dalam kasus pemesanan perjalanan untuk seorang pengguna, Anda dapat memiliki dasbor yang menampilkan status setiap agen, preferensi dan batasan pengguna, serta interaksi antaragen. Dasbor ini dapat menampilkan tanggal perjalanan pengguna, penerbangan yang direkomendasikan oleh agen penerbangan, hotel yang direkomendasikan oleh agen hotel, dan mobil sewaan yang direkomendasikan oleh agen mobil sewaan. Ini akan memberikan gambaran yang jelas tentang interaksi antaragen dan apakah preferensi serta batasan pengguna terpenuhi.

Mari kita bahas setiap aspek ini lebih terperinci.

- **Alat Pencatatan Log dan Pemantauan**: Anda sebaiknya mencatat setiap tindakan yang dilakukan agen. Entri log dapat menyimpan informasi tentang agen yang melakukan tindakan, tindakan yang dilakukan, waktu tindakan dilakukan, dan hasil tindakan tersebut. Informasi ini kemudian dapat digunakan untuk men-debug, mengoptimalkan, dan keperluan lainnya.

- **Alat Visualisasi**: Alat visualisasi dapat membantu Anda melihat interaksi antaragen dengan cara yang lebih intuitif. Misalnya, Anda dapat memiliki grafik yang menunjukkan alur informasi di antara agen. Ini dapat membantu Anda mengidentifikasi hambatan, inefisiensi, dan masalah lain dalam sistem.

- **Metrik Kinerja**: Metrik kinerja dapat membantu Anda melacak efektivitas sistem multi-agen. Misalnya, Anda dapat melacak waktu yang dibutuhkan untuk menyelesaikan tugas, jumlah tugas yang diselesaikan per satuan waktu, dan akurasi rekomendasi yang dibuat agen. Informasi ini dapat membantu Anda mengidentifikasi area yang perlu ditingkatkan dan mengoptimalkan sistem.

## Pola Multi-Agen

Mari kita bahas beberapa pola konkret yang dapat digunakan untuk membuat aplikasi multi-agen. Berikut beberapa pola menarik yang patut dipertimbangkan:

### Obrolan grup

Pola ini berguna ketika Anda ingin membuat aplikasi obrolan grup yang memungkinkan banyak agen berkomunikasi satu sama lain. Kasus penggunaan umum untuk pola ini meliputi kolaborasi tim, dukungan pelanggan, dan jejaring sosial.

Dalam pola ini, setiap agen mewakili seorang pengguna dalam obrolan grup, dan pesan dipertukarkan antaragen menggunakan protokol perpesanan. Agen dapat mengirim pesan ke obrolan grup, menerima pesan dari obrolan grup, dan membalas pesan dari agen lain.

Pola ini dapat diterapkan menggunakan arsitektur terpusat, di mana semua pesan dirutekan melalui server pusat, atau arsitektur terdesentralisasi, di mana pesan dipertukarkan secara langsung.

![Obrolan grup](../../../translated_images/id/multi-agent-group-chat.ec10f4cde556babd.webp)

### Serah terima

Pola ini berguna ketika Anda ingin membuat aplikasi yang memungkinkan banyak agen menyerahkan tugas satu sama lain.

Kasus penggunaan umum untuk pola ini meliputi dukungan pelanggan, manajemen tugas, dan otomatisasi alur kerja.

Dalam pola ini, setiap agen mewakili tugas atau langkah dalam alur kerja, dan agen dapat menyerahkan tugas kepada agen lain berdasarkan aturan yang telah ditentukan.

![Serah terima](../../../translated_images/id/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Penyaringan kolaboratif

Pola ini berguna ketika Anda ingin membuat aplikasi yang memungkinkan banyak agen berkolaborasi untuk memberikan rekomendasi kepada pengguna.

Alasan Anda ingin beberapa agen berkolaborasi adalah karena setiap agen dapat memiliki keahlian yang berbeda dan berkontribusi dalam proses pemberian rekomendasi dengan cara yang berbeda.

Mari kita ambil contoh ketika seorang pengguna menginginkan rekomendasi saham terbaik untuk dibeli di pasar saham.

- **Pakar industri**:. Salah satu agen dapat menjadi pakar di industri tertentu.
- **Analisis teknis**: Agen lain dapat menjadi pakar dalam analisis teknis.
- **Analisis fundamental**: dan agen lainnya dapat menjadi pakar dalam analisis fundamental. Dengan berkolaborasi, agen-agen ini dapat memberikan rekomendasi yang lebih menyeluruh kepada pengguna.

![Rekomendasi](../../../translated_images/id/multi-agent-filtering.d959cb129dc9f608.webp)

## Skenario: Proses pengembalian dana

Pertimbangkan skenario ketika pelanggan mencoba mendapatkan pengembalian dana untuk suatu produk. Proses ini dapat melibatkan beberapa agen, tetapi mari kita membaginya menjadi agen khusus untuk proses ini dan agen umum yang dapat digunakan dalam proses lainnya.

**Agen khusus untuk proses pengembalian dana**:

Berikut beberapa agen yang dapat terlibat dalam proses pengembalian dana:

- **Agen pelanggan**: Agen ini mewakili pelanggan dan bertanggung jawab untuk memulai proses pengembalian dana.
- **Agen penjual**: Agen ini mewakili penjual dan bertanggung jawab untuk memproses pengembalian dana.
- **Agen pembayaran**: Agen ini mewakili proses pembayaran dan bertanggung jawab untuk mengembalikan pembayaran pelanggan.
- **Agen penyelesaian**: Agen ini mewakili proses penyelesaian dan bertanggung jawab untuk menyelesaikan masalah apa pun yang muncul selama proses pengembalian dana.
- **Agen kepatuhan**: Agen ini mewakili proses kepatuhan dan bertanggung jawab untuk memastikan bahwa proses pengembalian dana mematuhi peraturan dan kebijakan.

**Agen umum**:

Agen-agen ini dapat digunakan oleh bagian lain dari bisnis Anda.

- **Agen pengiriman**: Agen ini mewakili proses pengiriman dan bertanggung jawab untuk mengirimkan produk kembali kepada penjual. Agen ini dapat digunakan untuk proses pengembalian dana maupun pengiriman produk secara umum setelah pembelian, misalnya.
- **Agen umpan balik**: Agen ini mewakili proses umpan balik dan bertanggung jawab untuk mengumpulkan umpan balik dari pelanggan. Umpan balik dapat diberikan kapan saja, tidak hanya selama proses pengembalian dana.
- **Agen eskalasi**: Agen ini mewakili proses eskalasi dan bertanggung jawab untuk meneruskan masalah ke tingkat dukungan yang lebih tinggi. Anda dapat menggunakan jenis agen ini untuk proses apa pun yang memerlukan eskalasi masalah.
- **Agen notifikasi**: Agen ini mewakili proses notifikasi dan bertanggung jawab untuk mengirimkan notifikasi kepada pelanggan pada berbagai tahap proses pengembalian dana.
- **Agen analitik**: Agen ini mewakili proses analitik dan bertanggung jawab untuk menganalisis data yang terkait dengan proses pengembalian dana.
- **Agen audit**: Agen ini mewakili proses audit dan bertanggung jawab untuk mengaudit proses pengembalian dana guna memastikan proses tersebut dijalankan dengan benar.
- **Agen pelaporan**: Agen ini mewakili proses pelaporan dan bertanggung jawab untuk membuat laporan tentang proses pengembalian dana.
- **Agen pengetahuan**: Agen ini mewakili proses pengelolaan pengetahuan dan bertanggung jawab untuk memelihara basis pengetahuan berisi informasi terkait proses pengembalian dana. Agen ini dapat memiliki pengetahuan tentang pengembalian dana maupun bagian lain dari bisnis Anda.
- **Agen keamanan**: Agen ini mewakili proses keamanan dan bertanggung jawab untuk memastikan keamanan proses pengembalian dana.
- **Agen kualitas**: Agen ini mewakili proses kualitas dan bertanggung jawab untuk memastikan kualitas proses pengembalian dana.

Ada cukup banyak agen yang telah disebutkan sebelumnya, baik untuk proses pengembalian dana secara khusus maupun agen umum yang dapat digunakan di bagian lain bisnis Anda. Semoga ini memberi Anda gambaran tentang cara menentukan agen mana yang akan digunakan dalam sistem multi-agen Anda.

## Tugas

Rancang sistem multiagen untuk proses dukungan pelanggan. Identifikasi agen yang terlibat dalam proses tersebut, peran dan tanggung jawab mereka, serta cara mereka berinteraksi satu sama lain. Pertimbangkan agen yang khusus untuk proses dukungan pelanggan maupun agen umum yang dapat digunakan di bagian lain bisnis Anda.

> Pikirkan terlebih dahulu sebelum membaca solusi berikut; Anda mungkin membutuhkan lebih banyak agen daripada yang Anda kira.

> KIAT: Pikirkan berbagai tahapan proses dukungan pelanggan dan pertimbangkan juga agen yang dibutuhkan oleh sistem apa pun.

## Solusi

[Solusi](./solution/solution.md)

## Uji pemahaman

### Pertanyaan 1

Skenario mana yang paling sesuai untuk sistem multiagen?

- [ ] A1: Bot dukungan menjawab pertanyaan umum menggunakan satu basis pengetahuan dan sejumlah kecil alat.
- [ ] A2: Alur kerja pengembalian dana memerlukan peran terpisah untuk penipuan, pembayaran, dan kepatuhan, masing-masing dengan alatnya sendiri, dan hasilnya harus dikoordinasikan.
- [ ] A3: Permintaan klasifikasi sederhana yang sama diterima ribuan kali per jam.

### Pertanyaan 2

Kapan agen tunggal biasanya menjadi pilihan yang lebih baik?

- [ ] A1: Tugas dapat ditangani dengan satu rangkaian instruksi dan alat, tanpa serah terima kepada spesialis.
- [ ] A2: Agen memiliki akses ke lebih dari satu alat.
- [ ] A3: Alur kerja memerlukan peran terpisah dengan izin berbeda dan jejak audit independen.

[Kuis solusi](./solution/solution-quiz.md)

## Ringkasan

Dalam pelajaran ini, kita telah membahas pola desain multiagen, termasuk skenario yang sesuai untuk multiagen, keunggulan penggunaan multiagen dibandingkan agen tunggal, blok penyusun untuk menerapkan pola desain multiagen, serta cara memperoleh visibilitas tentang interaksi antaragen.

### Punya Pertanyaan Lain tentang Pola Desain Multiagen?

Bergabunglah dengan [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) untuk bertemu dengan peserta lain, mengikuti jam konsultasi, dan mendapatkan jawaban atas pertanyaan Anda tentang Agen AI.

## Sumber daya tambahan

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Dokumentasi Microsoft Agent Framework</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Pola desain agentik</a>


## Pelajaran sebelumnya

[Desain perencanaan](../07-planning-design/README.md)

## Pelajaran berikutnya

[Metakognisi dalam Agen AI](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->