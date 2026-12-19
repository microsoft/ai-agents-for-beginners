[![Desain Multi-Agen](../../../translated_images/id/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Klik gambar di atas untuk melihat video pelajaran ini)_

# Pola desain multiagen

Begitu Anda mulai mengerjakan proyek yang melibatkan beberapa agen, Anda perlu mempertimbangkan pola desain multiagen. Namun, mungkin tidak langsung jelas kapan harus beralih ke beberapa agen dan apa saja kelebihannya.

## Pendahuluan

Buku catatan [multiagen](./code_samples/08-python-agent-framework.ipynb) menggunakan satu deployment Foundry untuk semua agen. Selesaikan [penyiapan kursus](../00-course-setup/README.md#verify-your-setup); buku catatan ini tidak memerlukan koneksi Bing.

Dalam pelajaran ini, kita akan menjawab pertanyaan-pertanyaan berikut:

- Dalam skenario apa saja multiagen dapat diterapkan?
- Apa kelebihan menggunakan beberapa agen dibandingkan satu agen saja untuk mengerjakan beberapa tugas?
- Apa saja komponen dasar untuk menerapkan pola desain multiagen?
- Bagaimana kita dapat melihat interaksi antaragen?

## Tujuan Pembelajaran

Setelah pelajaran ini, Anda diharapkan mampu:

- Mengidentifikasi skenario yang dapat menerapkan multiagen
- Mengenali kelebihan menggunakan beberapa agen dibandingkan satu agen.
- Memahami komponen dasar untuk menerapkan pola desain multiagen.

Apa gambaran besarnya?

*Multiagen adalah pola desain yang memungkinkan beberapa agen bekerja sama untuk mencapai tujuan bersama*.

Pola ini banyak digunakan di berbagai bidang, termasuk robotika, sistem otonom, dan komputasi terdistribusi.

## Skenario yang Cocok untuk Multiagen

Jadi, skenario apa yang cocok menggunakan multiagen? Ada banyak skenario yang akan mendapat manfaat dari penggunaan beberapa agen, terutama dalam kasus-kasus berikut:

- **Beban kerja besar**: Beban kerja besar dapat dibagi menjadi tugas-tugas yang lebih kecil dan diberikan kepada agen yang berbeda, sehingga pemrosesan dapat dilakukan secara paralel dan diselesaikan lebih cepat. Contohnya adalah tugas pemrosesan data berukuran besar.
- **Tugas kompleks**: Tugas kompleks, seperti beban kerja besar, dapat diuraikan menjadi subtugas yang lebih kecil dan diberikan kepada agen yang berbeda, yang masing-masing memiliki spesialisasi dalam aspek tertentu dari tugas tersebut. Contoh yang baik adalah kendaraan otonom, yang menggunakan agen berbeda untuk menangani navigasi, deteksi rintangan, dan komunikasi dengan kendaraan lain.
- **Keahlian yang beragam**: Agen yang berbeda dapat memiliki keahlian beragam, sehingga mereka dapat menangani berbagai aspek tugas dengan lebih efektif daripada satu agen. Contoh yang baik untuk kasus ini adalah bidang layanan kesehatan, tempat agen dapat menangani diagnosis, rencana perawatan, dan pemantauan pasien.

## Kelebihan Menggunakan Multiagen Dibandingkan Satu Agen

Sistem dengan satu agen dapat bekerja dengan baik untuk tugas sederhana, tetapi untuk tugas yang lebih kompleks, penggunaan beberapa agen dapat memberikan sejumlah kelebihan:

- **Spesialisasi**: Setiap agen dapat dikhususkan untuk tugas tertentu. Jika satu agen tidak memiliki spesialisasi, agen tersebut mungkin mampu melakukan segala hal, tetapi bisa bingung harus berbuat apa saat menghadapi tugas yang kompleks. Misalnya, agen itu akhirnya dapat mengerjakan tugas yang sebenarnya kurang sesuai untuknya.
- **Skalabilitas**: Sistem lebih mudah ditingkatkan skalanya dengan menambahkan agen daripada membebani satu agen saja.
- **Toleransi Kesalahan**: Jika satu agen gagal, agen lainnya dapat terus berfungsi sehingga keandalan sistem tetap terjaga.

Mari kita lihat contohnya: memesan perjalanan untuk pengguna. Sistem dengan satu agen harus menangani semua aspek proses pemesanan perjalanan, mulai dari mencari penerbangan hingga memesan hotel dan mobil sewaan. Untuk melakukannya dengan satu agen, agen tersebut perlu memiliki alat untuk menangani semua tugas ini. Hal ini dapat menghasilkan sistem yang kompleks dan monolitik, serta sulit dipelihara dan ditingkatkan skalanya. Sebaliknya, sistem multiagen dapat memiliki agen berbeda yang dikhususkan untuk mencari penerbangan, memesan hotel, dan memesan mobil sewaan. Dengan begitu, sistem menjadi lebih modular, lebih mudah dipelihara, dan skalabel.

Bandingkan hal ini dengan biro perjalanan yang dikelola toko keluarga kecil dan biro perjalanan yang dikelola sebagai waralaba. Toko keluarga kecil akan memiliki satu agen yang menangani semua aspek proses pemesanan perjalanan, sedangkan waralaba akan memiliki agen berbeda untuk menangani berbagai aspek proses pemesanan perjalanan.

## Komponen Dasar untuk Menerapkan Pola Desain Multiagen

Sebelum dapat menerapkan pola desain multiagen, Anda perlu memahami komponen dasar yang membentuk pola ini.

Mari kita perjelas dengan kembali melihat contoh pemesanan perjalanan untuk pengguna. Dalam kasus ini, komponen dasarnya meliputi:

- **Komunikasi Agen**: Agen pencari penerbangan, pemesan hotel, dan pemesan mobil sewaan perlu berkomunikasi dan berbagi informasi tentang preferensi dan batasan pengguna. Anda perlu menentukan protokol dan metode untuk komunikasi ini. Secara konkret, agen pencari penerbangan perlu berkomunikasi dengan agen pemesan hotel untuk memastikan hotel dipesan pada tanggal yang sama dengan penerbangan. Artinya, para agen perlu berbagi informasi tentang tanggal perjalanan pengguna, sehingga Anda perlu menentukan *agen mana yang berbagi informasi dan bagaimana cara mereka berbagi informasi*.
- **Mekanisme Koordinasi**: Agen perlu mengoordinasikan tindakan mereka untuk memastikan preferensi dan batasan pengguna terpenuhi. Preferensi pengguna mungkin berupa keinginan untuk menginap di hotel yang dekat dengan bandara, sedangkan batasannya mungkin berupa ketersediaan mobil sewaan hanya di bandara. Artinya, agen pemesan hotel perlu berkoordinasi dengan agen pemesan mobil sewaan untuk memastikan preferensi dan batasan pengguna terpenuhi. Ini berarti Anda perlu menentukan *bagaimana para agen mengoordinasikan tindakan mereka*.
- **Arsitektur Agen**: Agen perlu memiliki struktur internal untuk mengambil keputusan dan belajar dari interaksi dengan pengguna. Artinya, agen pencari penerbangan perlu memiliki struktur internal untuk memutuskan penerbangan mana yang akan direkomendasikan kepada pengguna. Ini berarti Anda perlu menentukan *bagaimana agen mengambil keputusan dan belajar dari interaksi mereka dengan pengguna*. Contoh cara agen belajar dan berkembang adalah agen pencari penerbangan dapat menggunakan model pembelajaran mesin untuk merekomendasikan penerbangan kepada pengguna berdasarkan preferensi mereka sebelumnya.
- **Visibilitas Interaksi Multiagen**: Anda perlu dapat melihat interaksi antaragen. Artinya, Anda perlu memiliki alat dan teknik untuk melacak aktivitas dan interaksi agen. Ini dapat dilakukan dengan alat pencatatan log dan pemantauan, alat visualisasi, serta metrik kinerja.
- **Pola Multiagen**: Ada berbagai pola untuk menerapkan sistem multiagen, seperti arsitektur terpusat, terdesentralisasi, dan hibrida. Anda perlu menentukan pola yang paling sesuai dengan kasus penggunaan Anda.
- **Keterlibatan manusia**: Dalam kebanyakan kasus, manusia akan tetap terlibat, dan Anda perlu menginstruksikan agen kapan harus meminta campur tangan manusia. Misalnya, pengguna dapat meminta hotel atau penerbangan tertentu yang tidak direkomendasikan agen, atau meminta konfirmasi sebelum memesan penerbangan atau hotel.

## Visibilitas Interaksi Multiagen

Penting bagi Anda untuk dapat melihat interaksi antaragen. Visibilitas ini sangat penting untuk melakukan debug dan optimasi, serta memastikan efektivitas sistem secara keseluruhan. Untuk mencapainya, Anda perlu memiliki alat dan teknik untuk melacak aktivitas dan interaksi agen. Ini dapat dilakukan dengan alat pencatatan log dan pemantauan, alat visualisasi, serta metrik kinerja.

Misalnya, dalam kasus pemesanan perjalanan untuk pengguna, Anda dapat memiliki dasbor yang menampilkan status setiap agen, preferensi dan batasan pengguna, serta interaksi antaragen. Dasbor ini dapat menampilkan tanggal perjalanan pengguna, penerbangan yang direkomendasikan agen penerbangan, hotel yang direkomendasikan agen hotel, dan mobil sewaan yang direkomendasikan agen mobil sewaan. Dengan demikian, Anda dapat melihat dengan jelas interaksi antaragen dan mengetahui apakah preferensi serta batasan pengguna terpenuhi.

Mari kita bahas setiap aspek ini dengan lebih terperinci.

- **Alat Pencatatan Log dan Pemantauan**: Anda perlu mencatat setiap tindakan yang dilakukan agen. Entri log dapat menyimpan informasi tentang agen yang melakukan tindakan, tindakan yang dilakukan, waktu tindakan dilakukan, dan hasilnya. Informasi ini kemudian dapat digunakan untuk melakukan debug, optimasi, dan keperluan lainnya.

- **Alat Visualisasi**: Alat visualisasi dapat membantu Anda melihat interaksi antaragen dengan cara yang lebih intuitif. Misalnya, Anda dapat menggunakan grafik yang menampilkan alur informasi antaragen. Ini dapat membantu Anda mengidentifikasi hambatan, inefisiensi, dan masalah lain dalam sistem.

- **Metrik Kinerja**: Metrik kinerja dapat membantu Anda melacak efektivitas sistem multiagen. Misalnya, Anda dapat melacak waktu yang dibutuhkan untuk menyelesaikan tugas, jumlah tugas yang diselesaikan per satuan waktu, dan akurasi rekomendasi yang dibuat oleh agen. Informasi ini dapat membantu Anda mengidentifikasi area yang perlu ditingkatkan dan mengoptimalkan sistem.

## Pola Multiagen

Mari kita bahas beberapa pola konkret yang dapat digunakan untuk membuat aplikasi multiagen. Berikut beberapa pola menarik yang patut dipertimbangkan:

### Obrolan grup

Pola ini berguna saat Anda ingin membuat aplikasi obrolan grup tempat beberapa agen dapat berkomunikasi satu sama lain. Contoh penggunaan umum pola ini mencakup kolaborasi tim, dukungan pelanggan, dan jejaring sosial.

Dalam pola ini, setiap agen mewakili seorang pengguna dalam obrolan grup, dan pesan dipertukarkan antaragen menggunakan protokol perpesanan. Agen dapat mengirim pesan ke obrolan grup, menerima pesan dari obrolan grup, dan menanggapi pesan dari agen lain.

Pola ini dapat diterapkan menggunakan arsitektur terpusat, yang merutekan semua pesan melalui server pusat, atau arsitektur terdesentralisasi, yang memungkinkan pesan dipertukarkan secara langsung.

![Obrolan grup](../../../translated_images/id/multi-agent-group-chat.ec10f4cde556babd.webp)

### Pengalihan tugas

Pola ini berguna saat Anda ingin membuat aplikasi tempat beberapa agen dapat mengalihkan tugas satu sama lain.

Contoh penggunaan umum pola ini mencakup dukungan pelanggan, manajemen tugas, dan otomatisasi alur kerja.

Dalam pola ini, setiap agen mewakili tugas atau langkah dalam alur kerja, dan agen dapat mengalihkan tugas ke agen lain berdasarkan aturan yang telah ditentukan.

![Pengalihan tugas](../../../translated_images/id/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Pemfilteran kolaboratif

Pola ini berguna saat Anda ingin membuat aplikasi tempat beberapa agen dapat bekerja sama untuk memberikan rekomendasi kepada pengguna.

Beberapa agen perlu bekerja sama karena setiap agen dapat memiliki keahlian berbeda dan berkontribusi pada proses rekomendasi dengan cara yang berbeda.

Mari kita lihat contoh ketika pengguna ingin mendapatkan rekomendasi saham terbaik untuk dibeli di pasar saham.

- **Pakar industri**:. Salah satu agen dapat menjadi pakar di industri tertentu.
- **Analisis teknikal**: Agen lain dapat menjadi pakar analisis teknikal.
- **Analisis fundamental**: dan agen lainnya dapat menjadi pakar analisis fundamental. Dengan bekerja sama, para agen ini dapat memberikan rekomendasi yang lebih menyeluruh kepada pengguna.

![Rekomendasi](../../../translated_images/id/multi-agent-filtering.d959cb129dc9f608.webp)

## Skenario: Proses pengembalian dana

Bayangkan skenario ketika pelanggan ingin mendapatkan pengembalian dana untuk suatu produk. Proses ini dapat melibatkan beberapa agen, tetapi mari kita kelompokkan menjadi agen yang khusus menangani proses ini dan agen umum yang dapat digunakan dalam proses lain.

**Agen khusus untuk proses pengembalian dana**:

Berikut beberapa agen yang dapat terlibat dalam proses pengembalian dana:

- **Agen pelanggan**: Agen ini mewakili pelanggan dan bertanggung jawab untuk memulai proses pengembalian dana.
- **Agen penjual**: Agen ini mewakili penjual dan bertanggung jawab untuk memproses pengembalian dana.
- **Agen pembayaran**: Agen ini mewakili proses pembayaran dan bertanggung jawab untuk mengembalikan pembayaran pelanggan.
- **Agen penyelesaian**: Agen ini mewakili proses penyelesaian dan bertanggung jawab untuk menyelesaikan masalah yang muncul selama proses pengembalian dana.
- **Agen kepatuhan**: Agen ini mewakili proses kepatuhan dan bertanggung jawab untuk memastikan proses pengembalian dana mematuhi peraturan dan kebijakan.

**Agen umum**:

Agen-agen ini dapat digunakan oleh bagian lain dalam bisnis Anda.

- **Agen pengiriman**: Agen ini mewakili proses pengiriman dan bertanggung jawab untuk mengirimkan produk kembali kepada penjual. Agen ini dapat digunakan baik untuk proses pengembalian dana maupun untuk pengiriman produk secara umum, misalnya melalui pembelian.
- **Agen umpan balik**: Agen ini mewakili proses pengumpulan umpan balik dan bertanggung jawab untuk mengumpulkan umpan balik dari pelanggan. Umpan balik dapat dikumpulkan kapan saja, tidak hanya selama proses pengembalian dana.
- **Agen eskalasi**: Agen ini mewakili proses eskalasi dan bertanggung jawab untuk meneruskan masalah ke tingkat dukungan yang lebih tinggi. Anda dapat menggunakan jenis agen ini untuk proses apa pun yang memerlukan eskalasi masalah.
- **Agen notifikasi**: Agen ini mewakili proses pemberitahuan dan bertanggung jawab untuk mengirimkan notifikasi kepada pelanggan pada berbagai tahap proses pengembalian dana.
- **Agen analitik**: Agen ini mewakili proses analitik dan bertanggung jawab untuk menganalisis data terkait proses pengembalian dana.
- **Agen audit**: Agen ini mewakili proses audit dan bertanggung jawab untuk mengaudit proses pengembalian dana guna memastikan proses tersebut dilaksanakan dengan benar.
- **Agen pelaporan**: Agen ini mewakili proses pelaporan dan bertanggung jawab untuk membuat laporan tentang proses pengembalian dana.
- **Agen pengetahuan**: Agen ini mewakili proses pengelolaan pengetahuan dan bertanggung jawab untuk memelihara basis pengetahuan berisi informasi terkait proses pengembalian dana. Agen ini dapat memiliki pengetahuan tentang pengembalian dana maupun bagian lain dari bisnis Anda.
- **Agen keamanan**: Agen ini mewakili proses keamanan dan bertanggung jawab untuk memastikan keamanan proses pengembalian dana.
- **Agen kualitas**: Agen ini mewakili proses kualitas dan bertanggung jawab untuk memastikan kualitas proses pengembalian dana.

Sebelumnya telah disebutkan cukup banyak agen, baik yang khusus menangani proses pengembalian dana maupun agen umum yang dapat digunakan di bagian lain bisnis Anda. Semoga ini memberi Anda gambaran tentang cara menentukan agen yang akan digunakan dalam sistem multiagen Anda.

## Tugas

Rancang sistem multiagen untuk proses dukungan pelanggan. Identifikasi agen yang terlibat dalam proses tersebut, peran dan tanggung jawab mereka, serta cara mereka berinteraksi satu sama lain. Pertimbangkan agen yang khusus untuk proses dukungan pelanggan maupun agen umum yang dapat digunakan di bagian lain bisnis Anda.

> Pikirkan terlebih dahulu sebelum membaca solusi berikut; Anda mungkin membutuhkan lebih banyak agen daripada yang Anda kira.

> TIPS: Pikirkan berbagai tahapan proses dukungan pelanggan dan pertimbangkan juga agen yang dibutuhkan untuk sistem apa pun.

## Solusi

[Solusi](./solution/solution.md)

## Uji pemahaman

### Pertanyaan 1

Skenario mana yang paling cocok untuk sistem multiagen?

- [ ] A1: Bot dukungan menjawab pertanyaan umum menggunakan satu basis pengetahuan dan sejumlah kecil alat.
- [ ] A2: Alur kerja pengembalian dana membutuhkan peran terpisah untuk penipuan, pembayaran, dan kepatuhan, masing-masing dengan alatnya sendiri, dan hasilnya harus dikoordinasikan.
- [ ] A3: Permintaan klasifikasi sederhana yang sama masuk ribuan kali per jam.

### Pertanyaan 2

Kapan satu agen biasanya menjadi pilihan yang lebih baik?

- [ ] A1: Tugas dapat ditangani dengan satu rangkaian instruksi dan alat, tanpa serah terima kepada spesialis.
- [ ] A2: Agen memiliki akses ke lebih dari satu alat.
- [ ] A3: Alur kerja memerlukan peran terpisah dengan izin yang berbeda dan jejak audit independen.

[Solusi kuis](./solution/solution-quiz.md)

## Ringkasan

Dalam pelajaran ini, kita telah membahas pola desain multiagen, termasuk skenario yang sesuai untuk multiagen, keuntungan menggunakan multiagen dibandingkan satu agen, komponen dasar untuk menerapkan pola desain multiagen, serta cara memantau interaksi antaragen.

### Punya Pertanyaan Lain tentang Pola Desain Multiagen?

Bergabunglah dengan [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) untuk bertemu dengan pembelajar lain, mengikuti jam konsultasi, dan mendapatkan jawaban atas pertanyaan Anda tentang Agen AI.

## Sumber daya tambahan

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Dokumentasi Microsoft Agent Framework</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Pola desain agentik</a>


## Pelajaran Sebelumnya

[Desain Perencanaan](../07-planning-design/README.md)

## Pelajaran Berikutnya

[Metakognisi dalam Agen AI](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->