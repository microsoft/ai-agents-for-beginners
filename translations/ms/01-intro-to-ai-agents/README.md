[![Pengenalan kepada Ejen AI](../../../translated_images/ms/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Klik imej di atas untuk menonton video bagi pelajaran ini)_

# Pengenalan kepada Ejen AI dan Kes Penggunaan Ejen

Selamat datang ke **AI Agents for Beginners** kursus! Kursus ini memberikan pengetahuan asas — dan kod yang benar-benar berfungsi — untuk mula membina Ejen AI dari awal.

Jom bertegur sapa di <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord Community</a> — komuniti ini dipenuhi pelajar dan pembina AI yang sedia menjawab soalan.

Sebelum kita mula membina, mari pastikan kita benar-benar memahami Ejen AI *itu* dan bila sesuai untuk menggunakannya.

---

## Pengenalan

Pelajaran ini merangkumi:

- Apakah Ejen AI dan jenis-jenis yang wujud
- Jenis tugas yang paling sesuai untuk Ejen AI
- Komponen asas yang akan anda gunakan semasa mereka bentuk penyelesaian berasaskan ejen

## Matlamat Pembelajaran

Pada akhir pelajaran ini, anda sepatutnya dapat:

- Menerangkan maksud Ejen AI dan perbezaannya daripada penyelesaian AI biasa
- Mengetahui bila hendak menggunakan Ejen AI (dan bila tidak)
- Melakar reka bentuk asas penyelesaian berasaskan ejen untuk masalah dunia sebenar

---

## Mentakrifkan Ejen AI dan Jenis-jenis Ejen AI

### Apakah Ejen AI?

Begini cara mudah untuk memahaminya:

> **Ejen AI ialah sistem yang membolehkan Model Bahasa Besar (LLM) benar-benar *melakukan sesuatu* — dengan memberikan alat dan pengetahuan untuk bertindak di dunia, bukan sekadar menjawab gesaan.**

Mari kita huraikan dengan lebih lanjut:

- **Sistem** — Ejen AI bukan sekadar satu perkara. Ia merupakan himpunan komponen yang bekerjasama. Pada asasnya, setiap ejen mempunyai tiga bahagian:
  - **Persekitaran** — Ruang tempat ejen berfungsi. Bagi ejen tempahan perjalanan, ini ialah platform tempahan itu sendiri.
  - **Penderia** — Cara ejen membaca keadaan semasa persekitarannya. Ejen perjalanan kita mungkin menyemak ketersediaan hotel atau harga penerbangan.
  - **Penggerak** — Cara ejen mengambil tindakan. Ejen perjalanan mungkin menempah bilik, menghantar pengesahan atau membatalkan tempahan.

![Apakah Ejen AI?](../../../translated_images/ms/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Model Bahasa Besar** — Ejen sudah wujud sebelum LLM, tetapi LLM menjadikan ejen moden begitu berkuasa. LLM boleh memahami bahasa semula jadi, menaakul berdasarkan konteks dan menukarkan permintaan pengguna yang samar-samar menjadi pelan tindakan yang konkrit.

- **Melakukan Tindakan** — Tanpa sistem ejen, LLM hanya menjana teks. Dalam sistem ejen, LLM benar-benar boleh *melaksanakan* langkah — mencari dalam pangkalan data, memanggil API, menghantar mesej.

- **Akses kepada Alat** — Alat yang boleh digunakan oleh ejen bergantung pada (1) persekitaran tempat ia dijalankan dan (2) perkara yang dipilih oleh pembangun untuk diberikan kepadanya. Ejen perjalanan mungkin boleh mencari penerbangan tetapi tidak mengedit rekod pelanggan — semuanya bergantung pada perkara yang anda sambungkan.

- **Memori + Pengetahuan** — Ejen boleh mempunyai memori jangka pendek (perbualan semasa) dan memori jangka panjang (pangkalan data pelanggan, interaksi terdahulu). Ejen perjalanan mungkin "mengingati" bahawa anda lebih suka tempat duduk tepi tingkap.

---

### Jenis-jenis Ejen AI

Tidak semua ejen dibina dengan cara yang sama. Berikut ialah pecahan jenis-jenis utama, dengan ejen tempahan perjalanan sebagai contoh:

| **Jenis Ejen** | **Fungsinya** | **Contoh Ejen Perjalanan** |
|---|---|---|
| **Ejen Refleks Mudah** | Mengikut peraturan berkod keras — tiada memori atau perancangan. | Menerima e-mel aduan → menghantarnya kepada khidmat pelanggan. Itu sahaja. |
| **Ejen Refleks Berasaskan Model** | Menyimpan model dalaman tentang dunia dan mengemas kini model itu apabila keadaan berubah. | Menjejak harga penerbangan terdahulu dan menandakan laluan yang harganya tiba-tiba mahal. |
| **Ejen Berasaskan Matlamat** | Mempunyai matlamat dan menentukan cara mencapainya langkah demi langkah. | Menempah keseluruhan perjalanan (penerbangan, kereta, hotel) bermula dari lokasi semasa anda untuk membawa anda ke destinasi. |
| **Ejen Berasaskan Utiliti** | Bukan sekadar mencari *satu* penyelesaian — tetapi mencari penyelesaian yang *terbaik* dengan mempertimbangkan kompromi. | Mengimbangi kos dengan kemudahan untuk mencari perjalanan yang mendapat skor tertinggi mengikut keutamaan anda. |
| **Ejen Pembelajaran** | Semakin baik dari semasa ke semasa dengan belajar daripada maklum balas. | Melaraskan cadangan tempahan akan datang berdasarkan hasil tinjauan selepas perjalanan. |
| **Ejen Hierarki** | Ejen peringkat tinggi membahagikan kerja kepada subtugas dan mewakilkan tugas kepada ejen peringkat rendah. | Permintaan "batalkan perjalanan" dipecahkan kepada: batalkan penerbangan, batalkan hotel, batalkan sewaan kereta — setiap satunya diuruskan oleh subejen. |
| **Sistem Berbilang Ejen (MAS)** | Beberapa ejen bebas yang bekerjasama (atau bersaing). | Kerjasama: ejen berasingan mengurus hotel, penerbangan dan hiburan. Persaingan: beberapa ejen bersaing untuk mendapatkan bilik hotel pada harga terbaik. |

Platform Microsoft turut mengelaskan ejen berdasarkan pihak yang menjalankan orkestrasi — logik yang menentukan langkah seterusnya. Pilihan platform ini berbeza daripada jenis berdasarkan tingkah laku di atas: pembantu perjalanan anda boleh menggunakan orkestrasi Microsoft atau kod anda sendiri. Bandingkan pilihan tersebut dalam [Jenis ejen Microsoft sepintas lalu dalam Pelajaran 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Bila Hendak Menggunakan Ejen AI

Hanya kerana anda *boleh* menggunakan Ejen AI tidak bermakna anda sentiasa *patut*. Berikut ialah keadaan yang benar-benar sesuai untuk ejen:

![Bila hendak menggunakan Ejen AI?](../../../translated_images/ms/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Masalah Terbuka** — Apabila langkah untuk menyelesaikan masalah tidak dapat diprogramkan terlebih dahulu. Anda memerlukan LLM untuk menentukan laluan secara dinamik.
- **Proses Berbilang Langkah** — Tugas yang memerlukan penggunaan alat merentas beberapa giliran, bukan sekadar satu carian atau penjanaan.
- **Penambahbaikan dari Semasa ke Semasa** — Apabila anda mahu sistem menjadi lebih pintar berdasarkan maklum balas pengguna atau isyarat persekitaran.

Kita akan mengupas dengan lebih lanjut bila (dan bila *tidak*) hendak menggunakan Ejen AI dalam pelajaran **Membina Ejen AI yang Boleh Dipercayai** kemudian dalam kursus ini.

---

## Asas Penyelesaian Berasaskan Ejen

### Pembangunan Ejen

Perkara pertama yang perlu dilakukan semasa membina ejen ialah menentukan *perkara yang boleh dilakukannya* — alat, tindakan dan tingkah lakunya.

Dalam kursus ini, kami menggunakan **Microsoft Foundry Agent Service** sebagai platform utama. Platform ini menyokong:

- Model daripada penyedia seperti OpenAI, Mistral dan Meta (Llama)
- Data berlesen daripada penyedia seperti Tripadvisor
- Takrif alat OpenAPI 3.0 yang piawai

### Corak Berasaskan Ejen

Anda berkomunikasi dengan LLM melalui gesaan. Dengan ejen, anda tidak semestinya boleh mereka setiap gesaan secara manual — ejen perlu mengambil tindakan merentasi banyak langkah. Di sinilah **Corak Berasaskan Ejen** digunakan. Corak ini ialah strategi yang boleh digunakan semula untuk menggesa dan mengorkestrasi LLM dengan cara yang lebih berskala dan boleh dipercayai.

Kursus ini disusun berdasarkan corak berasaskan ejen yang paling lazim dan berguna.

### Rangka Kerja Berasaskan Ejen

Rangka Kerja Berasaskan Ejen menyediakan templat, alat dan infrastruktur sedia guna kepada pembangun untuk membina ejen. Rangka kerja ini memudahkan anda untuk:

- Menyambungkan alat dan keupayaan
- Memerhatikan tindakan ejen (dan menyahpepijat apabila berlaku masalah)
- Bekerjasama merentas berbilang ejen

Dalam kursus ini, kami memfokuskan pada **Microsoft Agent Framework (MAF)** untuk membina ejen yang sedia untuk pengeluaran.

---

## Contoh Kod

Sebelum menjalankan buku nota Python, lengkapkan [persediaan kursus dan semakan log masuk](../00-course-setup/README.md#verify-your-setup). Akaun Microsoft peribadi yang mempunyai akses kepada projek Foundry sudah memadai.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Ada Soalan?

Sertai [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) untuk berhubung dengan pelajar lain, menghadiri waktu konsultasi dan mendapatkan jawapan daripada komuniti untuk soalan anda tentang Ejen AI.


---

## Ujian Asap Ejen Ini (Pilihan)

Setelah anda belajar menggunakan ejen dalam [Pelajaran 16](../16-deploying-scalable-agents/README.md), anda boleh menambah pemeriksaan kesihatan pantas selepas penggunaan untuk pelajaran ini `TravelAgent` dengan katalog sedia guna [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Lihat [`tests/README.md`](../tests/README.md) untuk mengetahui cara menjalankannya.

---

## Pelajaran Sebelumnya

[Persediaan Kursus](../00-course-setup/README.md)

## Pelajaran Seterusnya

[Meneroka Rangka Kerja Berasaskan Ejen](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->