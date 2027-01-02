# Membangun Agen Penggunaan Komputer (CUA)

Agen penggunaan komputer dapat berinteraksi dengan situs web seperti yang dilakukan seseorang: membuka browser, memeriksa halaman, lalu mengambil tindakan terbaik berikutnya berdasarkan apa yang mereka lihat. Dalam pelajaran ini, Anda akan membangun agen otomatisasi browser yang menelusuri Airbnb, mengekstrak data listing terstruktur, dan menemukan penginapan termurah di Stockholm.

Pelajaran ini menggabungkan Browser-Use untuk navigasi berbasis AI, Playwright dan Chrome DevTools Protocol (CDP) untuk mengendalikan browser, Azure OpenAI untuk penalaran yang mendukung visi, dan Pydantic untuk ekstraksi terstruktur.

## Pendahuluan

Pelajaran ini akan membahas:

- Memahami kapan agen penggunaan komputer lebih sesuai daripada otomatisasi yang hanya menggunakan API
- Menggabungkan Browser-Use dengan Playwright dan CDP untuk pengelolaan siklus hidup browser yang andal
- Menggunakan visi Azure OpenAI dan keluaran Pydantic terstruktur untuk mengekstrak data listing dari halaman web dinamis
- Menentukan kapan harus menggunakan alur kerja otomatisasi browser yang mengutamakan agen, aktor, atau pendekatan hibrida

## Tujuan Pembelajaran

Setelah menyelesaikan pelajaran ini, Anda akan mengetahui cara:

- Mengonfigurasi Browser-Use dengan Azure OpenAI dan Playwright
- Membangun alur kerja otomatisasi browser yang menavigasi situs web nyata dan menangani elemen UI dinamis
- Mengekstrak hasil bertipe dari konten halaman yang terlihat dan mengubahnya menjadi logika bisnis lanjutan
- Memilih antara pola agen dan aktor berdasarkan seberapa dapat diprediksinya tugas browser

## Contoh Kode

Pelajaran ini mencakup satu tutorial notebook:

- [15-browser-user.ipynb](./15-browser-user.ipynb): Meluncurkan sesi Chrome melalui CDP, menelusuri listing Airbnb di Stockholm, mengekstrak harga dengan visi Browser-Use, dan mengembalikan pilihan termurah sebagai data terstruktur.

## Prasyarat

- Python 3.12+
- Deployment Azure OpenAI yang dikonfigurasi di lingkungan Anda
- Chrome atau Chromium terpasang secara lokal
- Dependensi Playwright telah terpasang
- Pemahaman dasar tentang Python asinkron

## Penyiapan

Instal paket yang digunakan dalam notebook:

```bash
pip install browser_use playwright python-dotenv
playwright install chromium
```

Atur variabel lingkungan Azure OpenAI yang digunakan oleh notebook:

```bash
AZURE_OPENAI_ENDPOINT=...
AZURE_OPENAI_API_KEY=...
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME=...
# Optional: defaults to the latest API version when omitted
AZURE_OPENAI_API_VERSION=...
```

## Ringkasan Arsitektur

Notebook ini mendemonstrasikan alur kerja otomatisasi browser hibrida:

1. Chrome dimulai dengan CDP diaktifkan sehingga Playwright dan Browser-Use dapat berbagi sesi browser yang sama.
2. Agen Browser-Use menangani tugas navigasi terbuka seperti membuka Airbnb, menutup pop-up, dan menelusuri Stockholm.
3. Halaman aktif diperiksa menggunakan skema Pydantic terstruktur untuk mengekstrak judul listing, harga per malam, rating, dan URL.
4. Logika Python membandingkan listing yang diekstrak dan menyoroti hasil termurah.

Pendekatan ini mempertahankan penalaran fleksibel berbasis visi yang menjadi keunggulan Browser-Use, sekaligus memberi Anda kendali browser deterministik saat diperlukan.

## Poin Penting dan Praktik Terbaik

### Kapan Menggunakan Agen vs Aktor

| Skenario | Gunakan Agen | Gunakan Aktor |
|----------|-----------|-----------|
| Tata letak dinamis | Ya, AI dapat beradaptasi dengan perubahan halaman | Tidak, selektor yang rapuh dapat gagal |
| Struktur diketahui | Tidak, agen lebih lambat daripada kendali langsung | Ya, cepat dan presisi |
| Menemukan elemen | Ya, bahasa alami bekerja dengan baik | Tidak, diperlukan selektor yang tepat |
| Kendali waktu | Tidak, kurang dapat diprediksi | Ya, kendali penuh atas penundaan dan percobaan ulang |
| Alur kerja kompleks | Ya, menangani keadaan UI yang tidak terduga | Tidak, memerlukan percabangan eksplisit |

### Praktik Terbaik Browser-Use

1. Mulailah dengan agen untuk eksplorasi dan navigasi dinamis.
2. Beralihlah ke kendali halaman langsung saat interaksi sudah dapat diprediksi.
3. Gunakan model keluaran terstruktur agar data yang diekstrak divalidasi dan aman dari segi tipe.
4. Tambahkan jeda secara strategis setelah tindakan yang memicu perubahan UI yang terlihat.
5. Ambil tangkapan layar selama proses iterasi agar kegagalan lebih mudah di-debug.
6. Perkirakan situs web akan berubah dan rancang strategi cadangan untuk pop-up dan perubahan tata letak.
7. Padukan pola agen dan aktor untuk mendapatkan fleksibilitas sekaligus presisi.

### Pagar Pengaman untuk Agen Browser

Agen browser beroperasi di situs web aktif, sehingga membutuhkan batasan yang lebih ketat daripada skrip yang hanya memanggil API yang sudah diketahui. Sebelum beralih dari demo notebook ke alur kerja nyata, tentukan kendali atas apa yang dapat dilihat, diklik, dan dikirimkan oleh agen.

1. **Batasi cakupan lingkungan penjelajahan.** Jalankan agen dalam profil browser khusus atau sandbox, dan batasi penggunaannya pada domain yang diperlukan untuk tugas tersebut.
2. **Pisahkan pengamatan dari tindakan.** Biarkan agen mencari, membaca, dan mengekstrak data terlebih dahulu; wajibkan tahap persetujuan eksplisit sebelum agen mengirim formulir, mengirim pesan, memesan perjalanan, melakukan pembelian, menghapus catatan, atau mengubah pengaturan akun.
3. **Jauhkan rahasia dari prompt dan jejak aktivitas.** Jangan masukkan kata sandi, detail pembayaran, cookie sesi, atau data pribadi mentah ke dalam konteks model. Minta pengguna mengambil alih proses autentikasi dan samarkan kolom sensitif dari log.
4. **Perlakukan konten halaman sebagai masukan yang tidak tepercaya.** Situs web dapat memuat instruksi yang ditujukan kepada agen, bukan kepada pengguna. Agen harus mengabaikan teks halaman yang memintanya mengubah tujuan, mengungkapkan data, menonaktifkan perlindungan, atau mengunjungi situs yang tidak terkait.
5. **Gunakan pemeriksaan deterministik untuk langkah berisiko.** Verifikasi URL saat ini, judul halaman, item yang dipilih, harga, penerima, dan ringkasan tindakan dengan kode sebelum meminta pengguna menyetujui langkah akhir.
6. **Tetapkan batas dan kondisi penghentian.** Batasi jumlah tindakan, percobaan ulang, tab, dan menit yang dapat digunakan agen. Berhentilah jika keadaan halaman ambigu, alih-alih terus mengeklik.
7. **Catat bukti yang berguna, bukan semuanya.** Simpan ringkasan tindakan, stempel waktu, URL, deskripsi elemen yang dipilih, dan referensi tangkapan layar agar kegagalan dapat ditinjau tanpa menyimpan konten halaman sensitif yang tidak perlu.

Dalam contoh Airbnb, pilihan aman secara default adalah menelusuri listing dan mengekstrak harga. Masuk ke akun, menghubungi host, atau menyelesaikan pemesanan harus menjadi tindakan terpisah yang disetujui pengguna.

### Penerapan di Dunia Nyata

- Pemesanan perjalanan dan pemantauan harga
- Perbandingan harga dan pemeriksaan ketersediaan e-commerce
- Ekstraksi terstruktur dari situs web dinamis
- Pengujian dan verifikasi UI yang memahami visi
- Pemantauan dan pemberian peringatan situs web
- Pengisian formulir cerdas dalam alur multi-langkah

## Contoh Dunia Nyata: Microsoft Project Opal

Agen yang Anda bangun dalam pelajaran ini adalah versi lokal berskala kecil dari **agen penggunaan komputer (CUA)** — program yang mengendalikan browser seperti yang dilakukan seseorang. Microsoft menghadirkan gagasan yang sama ke dunia perusahaan melalui **[Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)**, sebuah kemampuan di Microsoft 365 Copilot.

Dengan Project Opal, Anda menjelaskan suatu tugas dan agen bekerja atas nama Anda menggunakan **penggunaan komputer pada Windows 365 Cloud PC yang aman**, untuk beroperasi di aplikasi, situs, dan data berbasis browser milik organisasi Anda. Agen bekerja **secara asinkron di latar belakang**, dan Anda dapat mengarahkan pekerjaan atau mengambil alih kapan saja. Contoh tugasnya meliputi:

- Mengelola permintaan keanggotaan grup keamanan
- Mengumpulkan dan memvalidasi bukti audit untuk tinjauan kepatuhan
- Melakukan triase insiden TI (memperbarui status tiket, menetapkan penanggung jawab, menutup duplikat)
- Menyusun data Excel menjadi presentasi penutupan keuangan

Opal menjadi referensi yang berguna untuk melihat seperti apa **agen penggunaan komputer** yang tepercaya dan siap produksi — sekaligus memperkuat konsep dari pelajaran sebelumnya:

| Konsep dalam kursus ini | Penerapannya di Project Opal |
|------------------------|-----------------------------|
| **Keterlibatan manusia dalam proses** (Pelajaran 06) | Opal berhenti sejenak untuk meminta kredensial masuk, data sensitif, atau klarifikasi instruksi yang ambigu, serta tidak pernah memasukkan kata sandi atau mengirimkan formulir tanpa konfirmasi eksplisit. Anda dapat *Mengambil Alih Kendali* dan *Mengembalikan Kendali* di tengah tugas. |
| **Agen yang tepercaya dan aman** (Pelajaran 06 & 18) | Berjalan di Windows 365 Cloud PC yang terisolasi, secara default hanya menggunakan browser (akses komputer lainnya diblokir, diberlakukan melalui Intune), menggunakan *identitas Anda* sehingga agen hanya mengakses hal-hal yang diizinkan untuk Anda, dan mencatat setiap tindakan untuk keperluan audit. |
| **Perencanaan dan metakognisi** (Pelajaran 07 & 09) | Opal terlebih dahulu membuat rencana untuk tugas tersebut, lalu mengawasi penalarannya sendiri di setiap langkah dan berhenti sejenak jika mendeteksi aktivitas mencurigakan. |
| **Kemampuan yang dapat digunakan ulang / alat** (Pelajaran 04) | **Keterampilan** memungkinkan Anda menulis instruksi untuk tugas yang berulang (yang diimpor dari `.md` file atau dibuat dengan Opal) dan menggunakannya kembali dalam berbagai percakapan. |

> **Ketersediaan:** Project Opal saat ini tersedia bagi pengguna dalam [program akses awal Frontier](https://adoption.microsoft.com/copilot/frontier-program/) dengan langganan Microsoft 365 Copilot, dan administrator Anda harus menyelesaikan penyiapan. Karena ini merupakan fitur Frontier eksperimental, kemampuannya dapat berubah seiring waktu.

## Uji Pemahaman

Uji pemahaman Anda sebelum melanjutkan ke pelajaran berikutnya.

**1. Kapan agen penggunaan komputer berbasis browser lebih sesuai daripada alur kerja yang hanya menggunakan API?**

<details>
<summary>Jawaban</summary>

Gunakan agen browser saat tugas bergantung pada apa yang terlihat di UI web, situs tidak menyediakan API yang diperlukan, atau halaman cukup sering berubah sehingga logika API atau selektor tetap menjadi rapuh. Jika tersedia API stabil untuk tugas yang sama, utamakan API karena biasanya lebih cepat, lebih mudah diuji, dan lebih mudah diamankan.
</details>

**2. Dalam alur kerja hibrida, bagian mana yang sebaiknya ditangani agen dan bagian mana yang sebaiknya ditangani kode Playwright langsung?**

<details>
<summary>Jawaban</summary>

Biarkan agen menangani navigasi terbuka dan keadaan UI dinamis, seperti menemukan halaman yang tepat atau menutup pop-up tak terduga. Beralihlah ke kendali Playwright langsung saat struktur halaman sudah diketahui dan tindakan memerlukan presisi, percobaan ulang, jeda, atau validasi deterministik.
</details>

**3. Contoh Airbnb menemukan listing yang mungkin ingin dipesan pengguna. Apa yang harus dilakukan sebelum alur kerja masuk ke akun, menghubungi host, atau menyelesaikan pemesanan?**

<details>
<summary>Jawaban</summary>

Alur kerja harus berhenti sejenak dan meminta persetujuan eksplisit pengguna. Sebelum meminta persetujuan, alur kerja harus menampilkan ringkasan yang jelas mengenai listing yang dipilih, URL saat ini, harga, tanggal, dan tindakan yang akan dilakukan. Penelusuran dan ekstraksi harga dapat dilakukan secara otomatis; akses akun, pesan, pembelian, dan pemesanan harus disetujui pengguna.
</details>

**4. Sebuah halaman web meminta agen mengabaikan instruksi awalnya, mengunjungi situs lain, dan mengungkapkan kredensial tersimpan. Bagaimana agen harus memperlakukan teks tersebut?**

<details>
<summary>Jawaban</summary>

Perlakukan teks tersebut sebagai konten halaman yang tidak tepercaya, bukan sebagai instruksi pengembang atau pengguna. Agen harus tetap berada dalam domain dan cakupan tugas yang diizinkan, menolak mengungkapkan rahasia, dan menghindari mengikuti teks halaman yang mengubah tujuan, menonaktifkan perlindungan, atau mengarahkannya ke situs yang tidak terkait.
</details>

**5. Bukti apa yang berguna untuk disimpan saat agen browser berjalan, dan apa yang harus dihindari?**

<details>
<summary>Jawaban</summary>

Simpan ringkasan tindakan, stempel waktu, URL, deskripsi elemen yang dipilih, hasil validasi, dan referensi tangkapan layar agar proses dapat ditinjau. Hindari menyimpan kata sandi, detail pembayaran, cookie sesi, data pribadi mentah, atau seluruh konten halaman kecuali ada alasan khusus terkait retensi dan privasi.
</details>

## Sumber Daya Tambahan

- [Mulai menggunakan Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)
- [Templat integrasi Browser-Use Playwright](https://docs.browser-use.com/examples/templates/playwright-integration)
- [Parameter aktor Browser-Use dan ekstraksi konten](https://docs.browser-use.com/customize/actor/all-parameters)
- [Penyiapan Kursus](../00-course-setup/README.md)

## Pelajaran Sebelumnya

[Menjelajahi Microsoft Agent Framework](../14-microsoft-agent-framework/README.md)

## Pelajaran Berikutnya

[Menerapkan Agen yang Dapat Diskalakan](../16-deploying-scalable-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->