[![Intro to AI Agents](../../../translated_images/id/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Klik gambar di atas untuk menonton video untuk pelajaran ini)_

# Pengantar Agen AI dan Kasus Penggunaan Agen

Selamat datang di kursus **Agen AI untuk Pemula**! Kursus ini memberikan pengetahuan dasar — dan kode kerja nyata — untuk mulai membangun Agen AI dari nol.

Ayo sapa di <a href="https://discord.gg/kzRShWzttr" target="_blank">Komunitas Discord Azure AI</a> — komunitas penuh dengan pembelajar dan pembangun AI yang senang menjawab pertanyaan.

Sebelum mulai membangun, mari kita pastikan kita benar-benar memahami apa itu Agen AI dan kapan masuk akal untuk menggunakannya.

---

## Pendahuluan

Pelajaran ini membahas:

- Apa itu Agen AI, dan berbagai jenis yang ada
- Jenis tugas apa yang paling cocok untuk Agen AI
- Blok bangunan inti yang akan Anda gunakan saat merancang solusi Agenik

## Tujuan Pembelajaran

Pada akhir pelajaran ini, Anda harus bisa:

- Menjelaskan apa itu Agen AI dan bagaimana bedanya dengan solusi AI biasa
- Mengetahui kapan harus menggunakan Agen AI (dan kapan tidak)
- Menggambarkan desain solusi Agenik dasar untuk masalah dunia nyata

---

## Mendefinisikan Agen AI dan Jenis-jenis Agen AI

### Apa itu Agen AI?

Berikut cara sederhana untuk memahaminya:

> **Agen AI adalah sistem yang memungkinkan Large Language Models (LLM) benar-benar *melakukan sesuatu* — dengan memberikan mereka alat dan pengetahuan untuk bertindak pada dunia, bukan hanya merespons perintah.**

Mari kita uraikan sedikit:

- **Sistem** — Agen AI bukan hanya satu hal. Ini adalah kumpulan bagian yang bekerja bersama. Di intinya, setiap agen memiliki tiga bagian:
  - **Lingkungan** — Ruang tempat agen bekerja. Untuk agen pemesanan perjalanan, ini adalah platform pemesanan itu sendiri.
  - **Sensor** — Cara agen membaca kondisi lingkungan saat ini. Agen perjalanan kita mungkin memeriksa ketersediaan hotel atau harga penerbangan.
  - **Aktuator** — Cara agen mengambil tindakan. Agen perjalanan mungkin memesan kamar, mengirim konfirmasi, atau membatalkan reservasi.

![What Are AI Agents?](../../../translated_images/id/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Large Language Models** — Agen sudah ada sebelum LLM, tetapi LLMlah yang membuat agen modern begitu kuat. Mereka dapat memahami bahasa alami, menalar konteks, dan mengubah permintaan pengguna yang samar menjadi rencana tindakan yang konkret.

- **Melakukan Tindakan** — Tanpa sistem agen, sebuah LLM hanya menghasilkan teks. Di dalam sistem agen, LLM benar-benar dapat *menjalankan* langkah-langkah — mencari di database, memanggil API, mengirim pesan.

- **Akses ke Alat** — Alat apa yang bisa digunakan agen tergantung pada (1) lingkungan tempat berjalan dan (2) apa yang dipilih pengembang untuk diberikan. Agen perjalanan mungkin bisa mencari penerbangan tapi tidak bisa mengedit data pelanggan — semua tergantung pengaturan.

- **Memori + Pengetahuan** — Agen dapat memiliki memori jangka pendek (percakapan saat ini) dan memori jangka panjang (database pelanggan, interaksi sebelumnya). Agen perjalanan mungkin "mengingat" bahwa Anda lebih suka kursi dekat jendela.

---

### Jenis-jenis Agen AI

Tidak semua agen dibuat sama. Berikut adalah rincian tipe utama, menggunakan agen pemesanan perjalanan sebagai contoh:

| **Jenis Agen** | **Apa yang Dilakukan** | **Contoh Agen Perjalanan** |
|---|---|---|
| **Simple Reflex Agents** | Mengikuti aturan yang keras — tanpa memori, tanpa perencanaan. | Melihat email keluhan → meneruskannya ke layanan pelanggan. Hanya itu saja. |
| **Model-Based Reflex Agents** | Memiliki model internal dunia dan memperbaruinya seiring perubahan. | Melacak harga penerbangan historis dan menandai rute yang tiba-tiba mahal. |
| **Goal-Based Agents** | Memiliki tujuan dan menentukan cara mencapainya langkah demi langkah. | Memesan perjalanan lengkap (penerbangan, mobil, hotel) dari lokasi Anda saat ini hingga tujuan Anda. |
| **Utility-Based Agents** | Tidak hanya mencari *sebuah* solusi — tapi mencari yang *terbaik* dengan menimbang pertukaran. | Menyeimbangkan biaya vs. kenyamanan untuk menemukan perjalanan yang paling sesuai dengan preferensi Anda. |
| **Learning Agents** | Menjadi lebih baik dari waktu ke waktu dengan belajar dari umpan balik. | Menyesuaikan rekomendasi pemesanan masa depan berdasarkan hasil survei pasca-perjalanan. |
| **Hierarchical Agents** | Agen tingkat tinggi membagi pekerjaan ke subtugas dan mendelegasikan ke agen tingkat bawah. | Permintaan "batalkan perjalanan" dibagi menjadi: batalkan penerbangan, batalkan hotel, batalkan sewa mobil — masing-masing ditangani oleh sub-agen. |
| **Multi-Agent Systems (MAS)** | Beberapa agen independen bekerja sama (atau bersaing). | Kooperatif: agen terpisah menangani hotel, penerbangan, dan hiburan. Kompetitif: beberapa agen bersaing mengisi kamar hotel dengan harga terbaik. |

Platform Microsoft juga mengklasifikasikan agen berdasarkan siapa yang menjalankan orkestrasi — logika yang menentukan langkah mana yang terjadi berikutnya. Pilihan platform ini terpisah dari tipe berbasis perilaku di atas: asisten perjalanan Anda bisa menggunakan orkestrasi Microsoft atau kode Anda sendiri. Bandingkan opsi di [Jenis agen Microsoft secara singkat di Pelajaran 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Kapan Menggunakan Agen AI

Hanya karena Anda *bisa* menggunakan Agen AI tidak berarti Anda selalu *harus*. Berikut situasi di mana agen benar-benar unggul:

![When to use AI Agents?](../../../translated_images/id/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Masalah Terbuka** — Ketika langkah-langkah untuk menyelesaikan masalah tidak bisa diprogram sebelumnya. Anda perlu LLM untuk menentukan jalannya secara dinamis.
- **Proses Multi Langkah** — Tugas yang memerlukan penggunaan alat dalam beberapa putaran, bukan hanya pencarian atau pembuatan tunggal.
- **Perbaikan Seiring Waktu** — Ketika Anda ingin sistem menjadi lebih pintar berdasarkan umpan balik pengguna atau sinyal lingkungan.

Kita akan membahas lebih dalam kapan (dan kapan *tidak*) menggunakan Agen AI di pelajaran **Membangun Agen AI yang Dapat Dipercaya** nanti di kursus ini.

---

## Dasar-Dasar Solusi Agenik

### Pengembangan Agen

Hal pertama yang Anda lakukan saat membangun agen adalah mendefinisikan *apa yang bisa dilakukan* — alat, tindakan, dan perilakunya.

Dalam kursus ini, kita menggunakan **Microsoft Foundry Agent Service** sebagai platform utama. Ini mendukung:

- Model dari penyedia seperti OpenAI, Mistral, dan Meta (Llama)
- Data berlisensi dari penyedia seperti Tripadvisor
- Definisi alat OpenAPI 3.0 yang distandarisasi

### Pola Agenik

Anda berkomunikasi dengan LLM melalui prompt. Dengan agen, Anda tidak selalu bisa membuat setiap prompt secara manual — agen perlu bertindak melalui banyak langkah. Di sinilah **Pola Agenik** berguna. Mereka adalah strategi yang dapat digunakan ulang untuk prompting dan mengorkestrasi LLM dengan cara yang lebih skalabel dan andal.

Kursus ini disusun berdasarkan pola agenik yang paling umum dan berguna.

### Kerangka Agenik

Kerangka Agenik memberikan pengembang template siap pakai, alat, dan infrastruktur untuk membangun agen. Mereka memudahkan:

- Menyambungkan alat dan kapabilitas
- Mengamati apa yang dilakukan agen (dan debugging saat terjadi kesalahan)
- Bekerja sama antar banyak agen

Dalam kursus ini, kita fokus pada **Microsoft Agent Framework (MAF)** untuk membangun agen siap produksi.

---

## Contoh Kode

Siap melihatnya beraksi? Berikut contoh kode untuk pelajaran ini:

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Ada Pertanyaan?

Bergabunglah dengan [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) untuk terhubung dengan pembelajar lain, menghadiri jam kantor, dan mendapatkan jawaban soal Agen AI dari komunitas.


---

## Uji Coba Cepat Agen Ini (Opsional)

Setelah Anda belajar cara menyebarkan agen di [Pelajaran 16](../16-deploying-scalable-agents/README.md), Anda bisa menambahkan pemeriksaan kesehatan pasca-penerapan cepat untuk `TravelAgent` pelajaran ini menggunakan katalog siap pakai [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Lihat [`tests/README.md`](../tests/README.md) untuk cara menjalankannya.

---

## Pelajaran Sebelumnya

[Setup Kursus](../00-course-setup/README.md)

## Pelajaran Berikutnya

[Mengeksplorasi Kerangka Agenik](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->