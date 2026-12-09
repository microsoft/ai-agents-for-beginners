[![Pengenalan kepada Ejen AI](../../../translated_images/ms/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Klik imej di atas untuk menonton video bagi pelajaran ini)_

# Pengenalan kepada Ejen AI dan Kes Penggunaan Ejen

Selamat datang ke kursus **Ejen AI untuk Pemula**! Kursus ini memberikan anda pengetahuan asas — serta kod berfungsi sebenar — untuk mula membina Ejen AI dari awal.

Mari sapa kami dalam <a href="https://discord.gg/kzRShWzttr" target="_blank">Komuniti Discord Azure AI</a> — komuniti ini penuh dengan pelajar dan pembangun AI yang sedia menjawab soalan.

Sebelum kita mula membina, mari pastikan kita benar-benar memahami maksud Ejen AI *dan* bila ia sesuai digunakan.

---

## Pengenalan

Pelajaran ini merangkumi:

- Maksud Ejen AI dan pelbagai jenis yang wujud
- Jenis tugas yang paling sesuai untuk Ejen AI
- Blok binaan teras yang akan anda gunakan semasa mereka bentuk penyelesaian agentik

## Matlamat Pembelajaran

Pada akhir pelajaran ini, anda seharusnya dapat:

- Menerangkan maksud Ejen AI dan perbezaannya daripada penyelesaian AI biasa
- Mengetahui bila hendak menggunakan Ejen AI (dan bila tidak)
- Melakar reka bentuk penyelesaian agentik asas untuk masalah dunia sebenar

---

## Mentakrifkan Ejen AI dan Jenis Ejen AI

### Apakah Ejen AI?

Berikut ialah cara mudah untuk memahaminya:

> **Ejen AI ialah sistem yang membolehkan Model Bahasa Besar (LLM) benar-benar *melakukan sesuatu* — dengan memberikannya alat dan pengetahuan untuk bertindak terhadap dunia, bukan sekadar membalas gesaan.**

Mari kita huraikan sedikit:

- **Sistem** — Ejen AI bukan sekadar satu perkara. Ia ialah himpunan bahagian yang berfungsi bersama. Pada asasnya, setiap ejen mempunyai tiga komponen:
  - **Persekitaran** — Ruang tempat ejen berfungsi. Bagi ejen tempahan perjalanan, ini ialah platform tempahan itu sendiri.
  - **Penderia** — Cara ejen membaca keadaan semasa persekitarannya. Ejen perjalanan kita mungkin menyemak ketersediaan hotel atau harga penerbangan.
  - **Penggerak** — Cara ejen mengambil tindakan. Ejen perjalanan mungkin menempah bilik, menghantar pengesahan atau membatalkan tempahan.

![Apakah Ejen AI?](../../../translated_images/ms/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Model Bahasa Besar** — Ejen telah wujud sebelum LLM, tetapi LLMlah yang menjadikan ejen moden begitu berkuasa. LLM boleh memahami bahasa semula jadi, menaakul tentang konteks dan menukar permintaan pengguna yang samar kepada pelan tindakan yang jelas.

- **Melaksanakan Tindakan** — Tanpa sistem ejen, LLM hanya menjana teks. Dalam sistem ejen, LLM benar-benar boleh *melaksanakan* langkah — mencari dalam pangkalan data, memanggil API, menghantar mesej.

- **Akses kepada Alat** — Alat yang boleh digunakan oleh ejen bergantung pada (1) persekitaran tempat ejen dijalankan dan (2) alat yang dipilih oleh pembangun untuk diberikan kepadanya. Ejen perjalanan mungkin boleh mencari penerbangan tetapi tidak mengedit rekod pelanggan — semuanya bergantung pada perkara yang anda sambungkan.

- **Memori + Pengetahuan** — Ejen boleh mempunyai memori jangka pendek (perbualan semasa) dan memori jangka panjang (pangkalan data pelanggan, interaksi terdahulu). Ejen perjalanan mungkin "mengingati" bahawa anda lebih suka tempat duduk tepi tingkap.

---

### Jenis-jenis Ejen AI

Tidak semua ejen dibina dengan cara yang sama. Berikut ialah pecahan jenis utama, menggunakan ejen tempahan perjalanan sebagai contoh:

| **Jenis Ejen** | **Fungsinya** | **Contoh Ejen Perjalanan** |
|---|---|---|
| **Ejen Refleks Mudah** | Mengikut peraturan berkod keras — tiada memori, tiada perancangan. | Menerima e-mel aduan → memajukannya kepada khidmat pelanggan. Itu sahaja. |
| **Ejen Refleks Berasaskan Model** | Mengekalkan model dalaman dunia dan mengemaskinikannya apabila keadaan berubah. | Menjejaki harga penerbangan terdahulu dan menandakan laluan yang tiba-tiba menjadi mahal. |
| **Ejen Berasaskan Matlamat** | Mempunyai matlamat dan menentukan cara mencapainya langkah demi langkah. | Menempah seluruh perjalanan (penerbangan, kereta, hotel) dari lokasi semasa anda untuk membawa anda ke destinasi. |
| **Ejen Berasaskan Utiliti** | Bukan sekadar mencari *satu* penyelesaian — tetapi mencari penyelesaian *terbaik* dengan mempertimbangkan kompromi. | Mengimbangi kos dengan kemudahan untuk mencari perjalanan yang paling menepati keutamaan anda. |
| **Ejen Pembelajaran** | Bertambah baik dari semasa ke semasa dengan belajar daripada maklum balas. | Melaraskan cadangan tempahan akan datang berdasarkan hasil tinjauan selepas perjalanan. |
| **Ejen Hierarki** | Ejen peringkat tinggi memecahkan kerja kepada subtugas dan mewakilkannya kepada ejen peringkat lebih rendah. | Permintaan "batalkan perjalanan" dipecahkan kepada: batalkan penerbangan, batalkan hotel, batalkan kereta sewa — setiap satunya dikendalikan oleh subejen. |
| **Sistem Berbilang Ejen (MAS)** | Beberapa ejen bebas bekerjasama (atau bersaing). | Kerjasama: ejen berasingan mengendalikan hotel, penerbangan dan hiburan. Persaingan: beberapa ejen bersaing untuk mengisi bilik hotel pada harga terbaik. |

Platform Microsoft juga mengelaskan ejen berdasarkan pihak yang menjalankan orkestrasi — logik yang menentukan langkah seterusnya. Pilihan platform ini berbeza daripada jenis berdasarkan tingkah laku di atas: pembantu perjalanan anda boleh menggunakan orkestrasi Microsoft atau kod anda sendiri. Bandingkan pilihan dalam [Jenis ejen Microsoft secara ringkas dalam Pelajaran 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Bila Perlu Menggunakan Ejen AI

Hanya kerana anda *boleh* menggunakan Ejen AI, tidak bermakna anda sentiasa *patut* menggunakannya. Berikut ialah keadaan yang membolehkan ejen benar-benar menyerlah:

![Bila hendak menggunakan Ejen AI?](../../../translated_images/ms/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Masalah Terbuka** — Apabila langkah untuk menyelesaikan masalah tidak boleh diprogramkan terlebih dahulu. Anda memerlukan LLM untuk menentukan laluan secara dinamik.
- **Proses Berbilang Langkah** — Tugas yang memerlukan penggunaan alat merentasi beberapa giliran, bukan sekadar satu carian atau penjanaan.
- **Penambahbaikan dari Semasa ke Semasa** — Apabila anda mahu sistem menjadi lebih pintar berdasarkan maklum balas pengguna atau isyarat persekitaran.

Kita akan mengkaji dengan lebih mendalam bila (dan bila *tidak*) hendak menggunakan Ejen AI dalam pelajaran **Membina Ejen AI yang Boleh Dipercayai** kemudian dalam kursus ini.

---

## Asas Penyelesaian Agentik

### Pembangunan Ejen

Perkara pertama yang anda lakukan semasa membina ejen ialah menentukan *perkara yang boleh dilakukannya* — alat, tindakan dan tingkah lakunya.

Dalam kursus ini, kami menggunakan **Microsoft Foundry Agent Service** sebagai platform utama. Perkhidmatan ini menyokong:

- Model daripada penyedia seperti OpenAI, Mistral dan Meta (Llama)
- Data berlesen daripada penyedia seperti Tripadvisor
- Takrifan alat OpenAPI 3.0 yang piawai

### Corak Agentik

Anda berkomunikasi dengan LLM melalui gesaan. Dengan ejen, anda tidak boleh sentiasa mereka bentuk setiap gesaan secara manual — ejen perlu mengambil tindakan merentasi banyak langkah. Di sinilah **Corak Agentik** digunakan. Corak ini ialah strategi yang boleh digunakan semula untuk menggesa dan mengorkestrasi LLM dengan cara yang lebih berskala dan boleh dipercayai.

Kursus ini disusun berdasarkan corak agentik yang paling lazim dan berguna.

### Rangka Kerja Agentik

Rangka Kerja Agentik menyediakan templat, alat dan infrastruktur sedia guna kepada pembangun untuk membina ejen. Rangka kerja ini memudahkan anda:

- Menyambungkan alat dan keupayaan
- Memerhatikan tindakan ejen (dan menyahpepijat apabila berlaku masalah)
- Bekerjasama merentasi berbilang ejen

Dalam kursus ini, kami menumpukan pada **Microsoft Agent Framework (MAF)** untuk membina ejen sedia produksi.

---

## Contoh Kod

Sebelum menjalankan buku nota Python, lengkapkan [persediaan kursus dan semakan log masuk](../00-course-setup/README.md#verify-your-setup). Akaun Microsoft peribadi yang mempunyai akses kepada projek Foundry sudah mencukupi.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Ada Soalan?

Sertai [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) untuk berhubung dengan pelajar lain, menghadiri waktu konsultasi dan mendapatkan jawapan kepada soalan anda tentang Ejen AI daripada komuniti.


---

## Ujian Asap Ejen Ini (Pilihan)

Setelah anda belajar menggunakan ejen dalam [Pelajaran 16](../16-deploying-scalable-agents/README.md), anda boleh menambah pemeriksaan kesihatan pantas selepas penggunaan untuk `TravelAgent` pelajaran ini dengan katalog sedia guna [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Lihat [`tests/README.md`](../tests/README.md) untuk mengetahui cara menjalankannya.

---

## Pelajaran Sebelumnya

[Persediaan Kursus](../00-course-setup/README.md)

## Pelajaran Seterusnya

[Meneroka Rangka Kerja Agentik](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->