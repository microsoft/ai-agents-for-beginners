[![Pengenalan kepada Ejen AI](../../../translated_images/ms/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Klik imej di atas untuk menonton video untuk pelajaran ini)_

# Pengenalan kepada Ejen AI dan Kes Penggunaan Ejen

Selamat datang ke kursus **Ejen AI untuk Pemula**! Kursus ini memberi anda pengetahuan asas — dan kod kerja sebenar — untuk mula membina Ejen AI dari awal.

Mari sapa kami di <a href="https://discord.gg/kzRShWzttr" target="_blank">Komuniti Discord Azure AI</a> — penuh dengan pelajar dan pembina AI yang bersedia menjawab soalan.

Sebelum kita mula membina, mari pastikan kita betul-betul faham apa itu Ejen AI *dan* bila masuk akal untuk menggunakannya.

---

## Pengenalan

Pelajaran ini merangkumi:

- Apakah Ejen AI, dan jenis-jenis yang wujud
- Jenis tugasan mana yang paling sesuai untuk Ejen AI
- Blok binaan teras yang akan anda gunakan ketika mereka bentuk penyelesaian Agentik

## Matlamat Pembelajaran

Pada akhir pelajaran ini, anda sepatutnya boleh:

- Terangkan apa itu Ejen AI dan bagaimana ia berbeza dari penyelesaian AI biasa
- Tahu bila perlu menggunakan Ejen AI (dan bila tidak)
- Reka bentuk kasar penyelesaian Agentik untuk masalah dunia sebenar

---

## Mendefinisikan Ejen AI dan Jenis-jenis Ejen AI

### Apakah Ejen AI?

Ini cara mudah untuk memikirkannya:

> **Ejen AI adalah sistem yang membolehkan Model Bahasa Besar (LLMs) sebenarnya *melakukan sesuatu* — dengan memberi mereka alat dan pengetahuan untuk bertindak ke atas dunia, bukan sekadar menjawab arahan.**

Mari kita terangkan sedikit:

- **Sistem** — Ejen AI bukan hanya satu benda. Ia adalah gabungan bahagian yang bekerjasama. Setiap ejen mempunyai tiga bahagian utama:
  - **Persekitaran** — Ruang tempat ejen bekerja. Untuk ejen tempahan perjalanan, ini adalah platform tempahan itu sendiri.
  - **Sensor** — Cara ejen membaca keadaan semasa persekitarannya. Ejen perjalanan kita mungkin memeriksa ketersediaan hotel atau harga penerbangan.
  - **Penggerak** — Cara ejen mengambil tindakan. Ejen perjalanan mungkin menempah bilik, menghantar pengesahan, atau membatalkan tempahan.

![Apakah Ejen AI?](../../../translated_images/ms/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Model Bahasa Besar** — Ejen wujud sebelum LLM, tetapi LLM adalah yang menjadikan ejen moden begitu berkuasa. Mereka boleh faham bahasa semula jadi, beri alasan tentang konteks, dan mengubah permintaan pengguna yang kabur menjadi pelan tindakan konkrit.

- **Melaksanakan Tindakan** — Tanpa sistem ejen, LLM hanya menjana teks. Dalam sistem ejen, LLM boleh *melaksanakan* langkah — mencari dalam pangkalan data, memanggil API, menghantar mesej.

- **Akses kepada Alat** — Alat yang boleh digunakan oleh ejen bergantung pada (1) persekitaran di mana ia berjalan dan (2) apa yang dibenarkan oleh pembangun. Ejen perjalanan mungkin boleh mencari penerbangan tetapi tidak boleh mengubah rekod pelanggan — semua bergantung pada apa yang anda sambungkan.

- **Memori + Pengetahuan** — Ejen boleh mempunyai memori jangka pendek (perbualan semasa) dan memori jangka panjang (pangkalan data pelanggan, interaksi lalu). Ejen perjalanan mungkin "ingat" bahawa anda lebih suka tempat duduk tepi tingkap.

---

### Jenis-Jenis Berbeza Ejen AI

Tidak semua ejen dibina sama. Berikut adalah pecahan jenis utama, menggunakan ejen tempahan perjalanan sebagai contoh:

| **Jenis Ejen** | **Apa Yang Dilakukannya** | **Contoh Ejen Perjalanan** |
|---|---|---|
| **Ejen Refleks Mudah** | Mengikut peraturan keras — tiada memori, tiada perancangan. | Melihat email aduan → hantar ke khidmat pelanggan. Itu sahaja. |
| **Ejen Refleks Berasaskan Model** | Simpan model dalaman dunia dan kemaskini apabila perkara berubah. | Menjejaki harga penerbangan sejarah dan menandakan laluan yang tiba-tiba mahal. |
| **Ejen Berasaskan Matlamat** | Ada matlamat dan cari cara untuk mencapainya langkah demi langkah. | Tempah perjalanan penuh (penerbangan, kereta, hotel) dari lokasi anda sekarang ke destinasi. |
| **Ejen Berasaskan Utiliti** | Tidak hanya mencari *satu* penyelesaian — mencari yang *terbaik* dengan menilai pertukaran. | Mengimbangkan kos vs. keselesaan untuk cari perjalanan yang paling sesuai dengan pilihan anda. |
| **Ejen Pembelajaran** | Menjadi lebih baik dari masa ke masa melalui pembelajaran dari maklum balas. | Menyelaraskan cadangan tempahan berdasarkan keputusan tinjauan selepas perjalanan. |
| **Ejen Hierarki** | Ejen tahap tinggi pecahkan kerja kepada subtugas dan beri kepada ejen tahap rendah. | Permintaan "batalkan perjalanan" dibahagi kepada: batalkan penerbangan, batalkan hotel, batalkan sewa kereta — setiap satu diurus oleh sub-ejen. |
| **Sistem Multi-Ejen (MAS)** | Banyak ejen bebas bekerja bersama (atau bersaing). | Kerjasama: ejen berasingan urus hotel, penerbangan, dan hiburan. Persaingan: ejen berlainan bersaing untuk isi bilik hotel dengan harga terbaik. |

Platform Microsoft juga mengklasifikasikan ejen berdasarkan siapa yang mengendalikan orkestrasinya — logik yang memutuskan langkah seterusnya. Pilihan platform ini berasingan daripada jenis berdasarkan tingkah laku di atas: pembantu perjalanan anda boleh menggunakan orkestra Microsoft atau kod anda sendiri. Bandingkan pilihan dalam [Jenis ejen Microsoft secara ringkas dalam Pelajaran 02](../../../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Bila Menggunakan Ejen AI

Hanya kerana anda *boleh* menggunakan Ejen AI tidak bermakna anda selalu *perlu*. Berikut adalah situasi di mana ejen sangat cemerlang:

![Bila menggunakan Ejen AI?](../../../translated_images/ms/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Masalah Tidak Terhad** — Bila langkah untuk menyelesaikan masalah tidak boleh diprogramkan dahulu. Anda perlukan LLM untuk tentukan laluan secara dinamik.
- **Proses Berbilang Langkah** — Tugasan yang memerlukan menggunakan alat dalam beberapa giliran, bukan hanya satu carian atau penjanaan.
- **Penambahbaikan dari Masa ke Masa** — Bila anda mahu sistem menjadi lebih pintar berdasarkan maklum balas pengguna atau isyarat persekitaran.

Kita akan terokai lebih dalam bila (dan bila *tidak*) untuk guna Ejen AI dalam pelajaran **Membina Ejen AI yang Boleh Dipercayai** kemudian dalam kursus ini.

---

## Asas Penyelesaian Agentik

### Pembangunan Ejen

Perkara pertama apabila membina ejen ialah tentukan *apa yang ia boleh buat* — alat, tindakan, dan tingkah lakunya.

Dalam kursus ini, kita memakai **Perkhidmatan Ejen Foundry Microsoft** sebagai platform utama. Ia menyokong:

- Model dari pembekal seperti OpenAI, Mistral, dan Meta (Llama)
- Data berlesen dari pembekal seperti Tripadvisor
- Definisi alat OpenAPI 3.0 yang distandardkan

### Corak Agentik

Anda berkomunikasi dengan LLM melalui arahan. Dengan ejen, anda tidak boleh sentiasa reka setiap arahan secara manual — ejen perlu mengambil tindakan dalam banyak langkah. Di sinilah **Corak Agentik** masuk. Mereka adalah strategi boleh guna semula untuk mengarahkan dan menggunakan LLM secara lebih berskala dan boleh dipercayai.

Kursus ini disusun mengikut corak-agentik yang paling biasa dan berguna.

### Rangka Agentik

Rangka Agentik memberi pembangun templat siap pakai, alat, dan infrastruktur untuk membina ejen. Ia memudahkan untuk:

- Sambungkan alat dan keupayaan
- Memerhati apa yang ejen buat (dan debug bila berlaku kesilapan)
- Bekerjasama dengan pelbagai ejen

Dalam kursus ini, kita fokus pada **Rangka Ejen Microsoft (MAF)** untuk membina ejen yang sedia untuk produksi.

---

## Contoh Kod

Sedia nak lihat ia beraksi? Berikut adalah contoh kod untuk pelajaran ini:

- 🐍 Python: [Rangka Ejen](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Rangka Ejen](./code_samples/01-dotnet-agent-framework.md)

---

## Ada Soalan?

Sertai [Discord Foundry Microsoft](https://discord.com/invite/ATgtXmAS5D) untuk berhubung dengan pelajar lain, hadiri waktu pejabat, dan dapatkan jawapan soalan Ejen AI anda daripada komuniti.


---

## Ujian Asas Pada Ejen Ini (Pilihan)

Setelah anda belajar cara guna ejen dalam [Pelajaran 16](../16-deploying-scalable-agents/README.md), anda boleh tambah pemeriksaan kesihatan cepat selepas pengunaan untuk `TravelAgent` pelajaran ini menggunakan katalog siap pakai [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Lihat [`tests/README.md`](../tests/README.md) untuk cara menjalankannya.

---

## Pelajaran Sebelumnya

[Persediaan Kursus](../00-course-setup/README.md)

## Pelajaran Seterusnya

[Meneroka Rangka Agentik](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->