[![Pengantar Agen AI](../../../translated_images/id/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Klik gambar di atas untuk menonton video pelajaran ini)_

# Pengantar Agen AI dan Kasus Penggunaan Agen

Selamat datang di **Agen AI untuk Pemula** kursus! Kursus ini memberi Anda pengetahuan dasar — dan kode yang benar-benar bisa dijalankan — untuk mulai membangun Agen AI dari awal.

Sapa kami di <a href="https://discord.gg/kzRShWzttr" target="_blank">Komunitas Discord Azure AI</a> — komunitas ini dipenuhi para pelajar dan pengembang AI yang siap menjawab pertanyaan Anda.

Sebelum mulai membangun, mari pastikan kita benar-benar memahami apa *itu* dan kapan sebaiknya menggunakannya.

---

## Pendahuluan

Pelajaran ini membahas:

- Apa itu Agen AI dan berbagai jenisnya
- Jenis tugas yang paling cocok ditangani Agen AI
- Komponen dasar yang akan Anda gunakan saat merancang solusi Agentic

## Tujuan Pembelajaran

Di akhir pelajaran ini, Anda diharapkan mampu:

- Menjelaskan apa itu Agen AI dan perbedaannya dengan solusi AI biasa
- Mengetahui kapan sebaiknya menggunakan Agen AI (dan kapan tidak)
- Membuat sketsa rancangan solusi Agentic sederhana untuk masalah di dunia nyata

---

## Mendefinisikan Agen AI dan Jenis-Jenis Agen AI

### Apa itu Agen AI?

Berikut cara sederhana untuk memahaminya:

> **Agen AI adalah sistem yang memungkinkan Model Bahasa Besar (LLM) benar-benar *melakukan sesuatu* — dengan memberi mereka alat dan pengetahuan untuk bertindak di dunia, bukan sekadar menanggapi perintah.**

Mari kita uraikan sedikit:

- **Sistem** — Agen AI bukan hanya satu hal. Agen merupakan sekumpulan komponen yang bekerja bersama. Pada intinya, setiap agen memiliki tiga bagian:
  - **Lingkungan** — Ruang tempat agen bekerja. Untuk agen pemesanan perjalanan, ini adalah platform pemesanannya.
  - **Sensor** — Cara agen membaca keadaan lingkungannya saat ini. Agen perjalanan kita mungkin memeriksa ketersediaan hotel atau harga penerbangan.
  - **Aktuator** — Cara agen melakukan tindakan. Agen perjalanan mungkin memesan kamar, mengirim konfirmasi, atau membatalkan reservasi.

![Apa Itu Agen AI?](../../../translated_images/id/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Model Bahasa Besar** — Agen sudah ada sebelum LLM, tetapi LLM-lah yang membuat agen modern begitu andal. LLM dapat memahami bahasa alami, bernalar berdasarkan konteks, dan mengubah permintaan pengguna yang samar menjadi rencana tindakan yang konkret.

- **Melakukan Tindakan** — Tanpa sistem agen, LLM hanya menghasilkan teks. Di dalam sistem agen, LLM benar-benar dapat *menjalankan* langkah-langkah — mencari di basis data, memanggil API, mengirim pesan.

- **Akses ke Alat** — Alat yang dapat digunakan agen bergantung pada (1) lingkungan tempat agen berjalan dan (2) alat yang dipilih pengembang untuk diberikan kepadanya. Agen perjalanan mungkin dapat mencari penerbangan, tetapi tidak mengubah data pelanggan — semuanya bergantung pada apa yang Anda hubungkan.

- **Memori + Pengetahuan** — Agen dapat memiliki memori jangka pendek (percakapan saat ini) dan memori jangka panjang (basis data pelanggan, interaksi sebelumnya). Agen perjalanan mungkin "mengingat" bahwa Anda lebih suka kursi dekat jendela.

---

### Berbagai Jenis Agen AI

Tidak semua agen dibuat dengan cara yang sama. Berikut uraian jenis-jenis utamanya, dengan contoh agen pemesanan perjalanan:

| **Jenis Agen** | **Fungsinya** | **Contoh Agen Perjalanan** |
|---|---|---|
| **Agen Refleks Sederhana** | Mengikuti aturan yang ditetapkan dalam kode — tanpa memori dan tanpa perencanaan. | Melihat email keluhan → meneruskannya ke layanan pelanggan. Itu saja. |
| **Agen Refleks Berbasis Model** | Menyimpan model internal tentang dunia dan memperbaruinya saat keadaan berubah. | Melacak harga penerbangan sebelumnya dan menandai rute yang tiba-tiba mahal. |
| **Agen Berbasis Tujuan** | Memiliki tujuan dan mencari cara untuk mencapainya langkah demi langkah. | Memesan seluruh perjalanan (penerbangan, mobil, hotel) dari lokasi Anda saat ini hingga mencapai tujuan. |
| **Agen Berbasis Utilitas** | Tidak hanya mencari *sebuah* solusi — tetapi mencari solusi yang *terbaik* dengan mempertimbangkan berbagai kompromi. | Menyeimbangkan biaya dan kenyamanan untuk menemukan perjalanan dengan skor tertinggi sesuai preferensi Anda. |
| **Agen Pembelajaran** | Semakin baik seiring waktu dengan belajar dari umpan balik. | Menyesuaikan rekomendasi pemesanan mendatang berdasarkan hasil survei setelah perjalanan. |
| **Agen Hierarkis** | Agen tingkat tinggi membagi pekerjaan menjadi subtugas dan mendelegasikannya kepada agen tingkat lebih rendah. | Permintaan "batalkan perjalanan" dipecah menjadi: batalkan penerbangan, batalkan hotel, batalkan rental mobil — masing-masing ditangani oleh subagen. |
| **Sistem Multi-Agen (MAS)** | Beberapa agen independen yang bekerja sama (atau bersaing). | Kooperatif: agen terpisah menangani hotel, penerbangan, dan hiburan. Kompetitif: beberapa agen bersaing untuk mendapatkan kamar hotel dengan harga terbaik. |

Platform Microsoft juga mengklasifikasikan agen berdasarkan pihak yang menjalankan orkestrasi — logika yang menentukan langkah selanjutnya. Pilihan platform ini berbeda dari jenis-jenis berdasarkan perilaku di atas: asisten perjalanan Anda dapat menggunakan orkestrasi Microsoft atau kode Anda sendiri. Bandingkan pilihannya di [Jenis agen Microsoft sekilas di Pelajaran 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Kapan Menggunakan Agen AI

Hanya karena Anda *bisa* menggunakan Agen AI bukan berarti Anda selalu *harus*. Berikut situasi saat agen benar-benar unggul:

![Kapan menggunakan Agen AI?](../../../translated_images/id/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Masalah Terbuka** — Saat langkah-langkah untuk menyelesaikan masalah tidak dapat diprogram sebelumnya. Anda perlu LLM untuk menentukan jalurnya secara dinamis.
- **Proses Multi-Langkah** — Tugas yang memerlukan penggunaan alat selama beberapa giliran, bukan hanya satu pencarian atau pembuatan konten.
- **Peningkatan Seiring Waktu** — Saat Anda ingin sistem menjadi lebih cerdas berdasarkan umpan balik pengguna atau sinyal dari lingkungan.

Kita akan membahas lebih dalam kapan (dan kapan *tidak*) menggunakan Agen AI dalam pelajaran **Membangun Agen AI yang Tepercaya** nanti di kursus ini.

---

## Dasar-Dasar Solusi Agentic

### Pengembangan Agen

Hal pertama yang dilakukan saat membangun agen adalah menentukan *kemampuannya* — alat, tindakan, dan perilakunya.

Dalam kursus ini, kita menggunakan **Layanan Agen Microsoft Foundry** sebagai platform utama. Layanan ini mendukung:

- Model dari penyedia seperti OpenAI, Mistral, dan Meta (Llama)
- Data berlisensi dari penyedia seperti Tripadvisor
- Definisi alat OpenAPI 3.0 yang terstandarisasi

### Pola Agentic

Anda berkomunikasi dengan LLM melalui prompt. Dengan agen, Anda tidak selalu dapat menyusun setiap prompt secara manual — agen perlu melakukan tindakan dalam banyak langkah. Di sinilah **Pola Agentic** berperan. Pola ini merupakan strategi yang dapat digunakan kembali untuk memberikan prompt dan mengorkestrasi LLM dengan cara yang lebih skalabel dan andal.

Kursus ini disusun berdasarkan pola agentic yang paling umum dan berguna.

### Kerangka Kerja Agentic

Kerangka Kerja Agentic menyediakan templat, alat, dan infrastruktur siap pakai bagi pengembang untuk membangun agen. Kerangka kerja ini memudahkan Anda untuk:

- Menghubungkan alat dan kemampuan
- Mengamati tindakan agen (serta men-debug saat terjadi kesalahan)
- Berkolaborasi dengan beberapa agen

Dalam kursus ini, kita berfokus pada **Kerangka Kerja Agen Microsoft (MAF)** untuk membangun agen siap produksi.

---

## Contoh Kode

Sebelum menjalankan notebook Python, selesaikan [pemeriksaan penyiapan kursus dan masuk](../00-course-setup/README.md#verify-your-setup). Akun Microsoft pribadi yang memiliki akses ke proyek Foundry sudah memadai.

- 🐍 Python: [Kerangka Kerja Agen](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Kerangka Kerja Agen](./code_samples/01-dotnet-agent-framework.md)

---

## Ada Pertanyaan?

Bergabunglah dengan [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) untuk terhubung dengan pelajar lain, mengikuti jam konsultasi, dan mendapatkan jawaban dari komunitas atas pertanyaan Anda tentang Agen AI.


---

## Menguji Agen Ini dengan Smoke Test (Opsional)

Setelah Anda mempelajari cara men-deploy agen di [Pelajaran 16](../16-deploying-scalable-agents/README.md), Anda dapat menambahkan pemeriksaan kesehatan cepat setelah deployment untuk pelajaran ini `TravelAgent` dengan katalog siap pakai [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Lihat [`tests/README.md`](../tests/README.md) untuk mengetahui cara menjalankannya.

---

## Pelajaran Sebelumnya

[Penyiapan Kursus](../00-course-setup/README.md)

## Pelajaran Berikutnya

[Menjelajahi Kerangka Kerja Agentic](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->