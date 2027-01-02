# Kejuruteraan Konteks untuk Ejen AI

[![Kejuruteraan Konteks](../../../translated_images/ms/lesson-12-thumbnail.ed19c94463e774d4.webp)](https://youtu.be/F5zqRV7gEag)

> _(Klik imej di atas untuk menonton video pelajaran ini)_

Memahami kerumitan aplikasi yang akan dibina ejen AI anda adalah penting untuk menghasilkan ejen yang boleh dipercayai. Kita perlu membina Ejen AI yang mengurus maklumat dengan berkesan untuk menangani keperluan kompleks yang melangkaui kejuruteraan prompt.

Dalam pelajaran ini, kita akan melihat maksud kejuruteraan konteks dan peranannya dalam membina ejen AI.

## Pengenalan

Pelajaran ini akan membincangkan:

• **Maksud Kejuruteraan Konteks** dan perbezaannya daripada kejuruteraan prompt.

• **Strategi untuk Kejuruteraan Konteks yang berkesan**, termasuk cara menulis, memilih, memampatkan dan mengasingkan maklumat.

• **Kegagalan Konteks yang Lazim** yang boleh menggagalkan ejen AI anda serta cara mengatasinya.

## Matlamat Pembelajaran

Selepas melengkapkan pelajaran ini, anda akan memahami cara untuk:

• **Mentakrifkan kejuruteraan konteks** dan membezakannya daripada kejuruteraan prompt.

• **Mengenal pasti komponen utama konteks** dalam aplikasi Model Bahasa Besar (LLM) .

• **Menggunakan strategi untuk menulis, memilih, memampatkan dan mengasingkan konteks** bagi meningkatkan prestasi ejen.

• **Mengenali kegagalan konteks yang lazim** seperti keracunan, gangguan, kekeliruan dan percanggahan, serta melaksanakan teknik mitigasi.

## Apakah itu Kejuruteraan Konteks?

Bagi Ejen AI, kontekslah yang mendorong perancangan Ejen AI untuk mengambil tindakan tertentu. Kejuruteraan Konteks ialah amalan memastikan Ejen AI mempunyai maklumat yang tepat untuk melengkapkan langkah seterusnya dalam tugasan. Saiz tetingkap konteks adalah terhad, jadi sebagai pembina ejen, kita perlu membina sistem dan proses untuk mengurus penambahan, pembuangan dan pemadatan maklumat dalam tetingkap konteks.

### Kejuruteraan Prompt berbanding Kejuruteraan Konteks

Kejuruteraan prompt tertumpu pada satu set arahan statik untuk membimbing Ejen AI dengan berkesan menggunakan satu set peraturan. Kejuruteraan konteks pula ialah cara mengurus set maklumat yang dinamik, termasuk prompt awal, bagi memastikan Ejen AI mempunyai perkara yang diperlukan dari semasa ke semasa. Idea utama kejuruteraan konteks adalah untuk menjadikan proses ini boleh diulang dan boleh dipercayai.

### Jenis Konteks

[![Jenis Konteks](../../../translated_images/ms/context-types.fc10b8927ee43f06.webp)](https://youtu.be/F5zqRV7gEag)

Penting untuk diingat bahawa konteks bukan hanya satu perkara. Maklumat yang diperlukan oleh Ejen AI boleh datang daripada pelbagai sumber, dan kita perlu memastikan ejen mempunyai akses kepada sumber-sumber ini:

Jenis konteks yang mungkin perlu diurus oleh ejen AI termasuk:

• **Arahan:** Ini seperti “peraturan” ejen – prompt, mesej sistem, contoh few-shot (yang menunjukkan kepada AI cara melakukan sesuatu), dan perihalan alat yang boleh digunakannya. Di sinilah tumpuan kejuruteraan prompt bergabung dengan kejuruteraan konteks.

• **Pengetahuan:** Ini merangkumi fakta, maklumat yang diperoleh daripada pangkalan data atau memori jangka panjang yang telah dikumpulkan oleh ejen. Ini termasuk penyepaduan sistem Retrieval Augmented Generation (RAG) jika ejen memerlukan akses kepada pelbagai gedung pengetahuan dan pangkalan data.

• **Alat:** Ini ialah takrifan fungsi luaran, API dan Pelayan MCP yang boleh dipanggil oleh ejen, bersama maklum balas (hasil) yang diperoleh daripada penggunaannya.

• **Sejarah Perbualan:** Dialog berterusan dengan pengguna. Apabila masa berlalu, perbualan ini menjadi lebih panjang dan kompleks, yang bermaksud ia menggunakan ruang dalam tetingkap konteks.

• **Keutamaan Pengguna:** Maklumat yang dipelajari tentang perkara yang disukai atau tidak disukai pengguna dari semasa ke semasa. Maklumat ini boleh disimpan dan digunakan semasa membuat keputusan penting untuk membantu pengguna.

## Strategi untuk Kejuruteraan Konteks yang Berkesan

### Strategi Perancangan

[![Amalan Terbaik Kejuruteraan Konteks](../../../translated_images/ms/best-practices.f4170873dc554f58.webp)](https://youtu.be/F5zqRV7gEag)

Kejuruteraan konteks yang baik bermula dengan perancangan yang baik. Berikut ialah pendekatan yang akan membantu anda mula memikirkan cara menerapkan konsep kejuruteraan konteks:

1. **Tentukan Hasil yang Jelas** - Hasil tugasan yang akan diberikan kepada Ejen AI harus ditakrifkan dengan jelas. Jawab soalan ini: “Apakah keadaan yang akan dicapai apabila Ejen AI selesai menjalankan tugasnya?” Dalam erti kata lain, apakah perubahan, maklumat atau respons yang patut diperoleh pengguna selepas berinteraksi dengan Ejen AI.
2. **Petakan Konteks** - Setelah anda mentakrifkan hasil Ejen AI, anda perlu menjawab soalan: “Apakah maklumat yang diperlukan oleh Ejen AI untuk menyelesaikan tugasan ini?” Dengan cara ini, anda boleh mula memetakan lokasi maklumat tersebut.
3. **Bina Saluran Paip Konteks** - Kini setelah anda mengetahui lokasi maklumat itu, anda perlu menjawab soalan: “Bagaimanakah Ejen akan mendapatkan maklumat ini?” Hal ini boleh dilakukan dengan pelbagai cara, termasuk RAG, penggunaan pelayan MCP dan alat lain.

### Strategi Praktikal

Perancangan itu penting, tetapi apabila maklumat mula mengalir ke dalam tetingkap konteks ejen kita, kita perlu mempunyai strategi praktikal untuk menguruskannya:

#### Mengurus Konteks

Walaupun sesetengah maklumat akan ditambahkan secara automatik ke dalam tetingkap konteks, kejuruteraan konteks melibatkan peranan yang lebih aktif dalam mengurus maklumat ini, yang boleh dilakukan melalui beberapa strategi:

 1. **Pad Nota Ejen**
 Ini membolehkan Ejen AI mencatat maklumat yang berkaitan tentang tugasan semasa dan interaksi pengguna dalam satu sesi. Catatan ini hendaklah disimpan di luar tetingkap konteks dalam fail atau objek masa jalan yang boleh diperoleh semula oleh ejen kemudian dalam sesi itu jika perlu.

 2. **Memori**
 Pad nota sesuai untuk mengurus maklumat di luar tetingkap konteks bagi satu sesi. Memori membolehkan ejen menyimpan dan mendapatkan semula maklumat berkaitan merentas beberapa sesi. Ini boleh merangkumi ringkasan, keutamaan pengguna dan maklum balas untuk penambahbaikan pada masa hadapan.

 3. **Memampatkan Konteks**
  Apabila tetingkap konteks semakin besar dan hampir mencapai hadnya, teknik seperti peringkasan dan pemangkasan boleh digunakan. Ini termasuk mengekalkan hanya maklumat yang paling berkaitan atau membuang mesej yang lebih lama.
  
 4. **Sistem Berbilang Ejen**
  Membangunkan sistem berbilang ejen ialah satu bentuk kejuruteraan konteks kerana setiap ejen mempunyai tetingkap konteks sendiri. Cara konteks itu dikongsi dan disampaikan kepada ejen yang berbeza merupakan satu lagi perkara yang perlu dirancang semasa membina sistem ini.
  
 5. **Persekitaran Kotak Pasir**
  Jika ejen perlu menjalankan kod atau memproses sejumlah besar maklumat dalam dokumen, pemprosesan hasilnya boleh menggunakan banyak token. Daripada menyimpan semua ini dalam tetingkap konteks, ejen boleh menggunakan persekitaran kotak pasir yang mampu menjalankan kod tersebut dan hanya membaca hasil serta maklumat lain yang berkaitan.
  
 6. **Objek Keadaan Masa Jalan**
   Hal ini dilakukan dengan mencipta bekas maklumat untuk mengurus situasi apabila Ejen perlu mengakses maklumat tertentu. Bagi tugasan yang kompleks, ini membolehkan Ejen menyimpan hasil setiap langkah subtugasan satu demi satu, supaya konteks kekal tertumpu pada subtugasan tertentu itu sahaja.

#### Memeriksa Konteks

Selepas menggunakan salah satu strategi ini, elok juga menyemak perkara yang benar-benar diterima oleh panggilan model seterusnya. Soalan penyahpepijatan yang berguna ialah:

> Adakah ejen memuatkan terlalu banyak konteks, konteks yang salah atau terlepas konteks yang diperlukan?

Anda tidak perlu merekodkan prompt mentah, output alat atau kandungan memori untuk menjawab soalan itu. Dalam persekitaran produksi, utamakan rekod pemeriksaan konteks yang ringkas, yang merekodkan bilangan, ID, cincangan dan label dasar:

- **Pemilihan:** Jejaki bilangan cebisan, alat atau memori calon yang dipertimbangkan, bilangan yang dipilih, serta peraturan atau skor yang menyebabkan yang lain ditapis.
- **Pemampatan:** Rekodkan julat sumber atau ID surih, ID ringkasan, anggaran bilangan token sebelum dan selepas pemampatan, serta sama ada kandungan mentah dikecualikan daripada panggilan seterusnya.
- **Pengasingan:** Catat subtugasan yang dijalankan dalam ejen, sesi atau kotak pasir yang berasingan, ringkasan terhad yang dikembalikan, dan sama ada output alat yang besar kekal di luar konteks ejen induk.
- **Memori dan RAG:** Simpan ID dokumen dapatan semula, ID memori, skor, ID terpilih dan status penyamaran, bukannya teks penuh yang diperoleh.
- **Keselamatan dan privasi:** Utamakan cincangan, ID, kelompok token dan label dasar berbanding teks prompt, argumen alat, hasil alat atau kandungan memori pengguna yang sensitif.

Matlamatnya bukan untuk menyimpan lebih banyak konteks. Matlamatnya adalah untuk meninggalkan bukti yang mencukupi supaya pembangun dapat mengetahui strategi konteks yang digunakan dan sama ada strategi itu mengubah panggilan model seterusnya seperti yang dimaksudkan.

### Contoh Kejuruteraan Konteks

Katakanlah kita mahu ejen AI **"Tempahkan perjalanan ke Paris untuk saya."**

• Ejen ringkas yang hanya menggunakan kejuruteraan prompt mungkin sekadar menjawab: **"Baik, bilakah anda ingin pergi ke Paris?**". Ejen itu hanya memproses soalan langsung anda ketika pengguna bertanya.

• Ejen yang menggunakan strategi kejuruteraan konteks yang dibincangkan akan melakukan lebih banyak perkara. Sebelum menjawab pun, sistemnya mungkin:

  ◦ **Menyemak kalendar anda** untuk mencari tarikh yang tersedia (dan mendapatkan data masa nyata).

 ◦ **Mengingati keutamaan perjalanan terdahulu** (daripada memori jangka panjang) seperti syarikat penerbangan pilihan anda, bajet atau sama ada anda lebih suka penerbangan terus.

 ◦ **Mengenal pasti alat yang tersedia** untuk tempahan penerbangan dan hotel.

- Kemudian, contoh responsnya mungkin: “Hai [Your Name]! Saya nampak anda lapang pada minggu pertama bulan Oktober. Mahukah saya mencari penerbangan terus ke Paris pada [Preferred Airline] dalam lingkungan bajet biasa anda, iaitu [Budget]?” Respons yang lebih kaya dan peka konteks ini menunjukkan kehebatan kejuruteraan konteks.

## Kegagalan Konteks yang Lazim

### Keracunan Konteks

**Maksudnya:** Apabila halusinasi (maklumat palsu yang dijana oleh LLM) atau ralat memasuki konteks dan dirujuk berulang kali, menyebabkan ejen mengejar matlamat yang mustahil atau membentuk strategi yang tidak masuk akal.

**Tindakan:** Laksanakan **pengesahan konteks** dan **pengkuarantinan**. Sahkan maklumat sebelum ditambahkan ke dalam memori jangka panjang. Jika kemungkinan keracunan dikesan, mulakan rangkaian konteks baharu untuk menghalang penyebaran maklumat buruk itu.

**Contoh Tempahan Perjalanan:** Ejen anda berhalusinasi tentang **penerbangan terus dari lapangan terbang tempatan yang kecil ke bandar antarabangsa yang jauh** yang sebenarnya tidak menawarkan penerbangan antarabangsa. Maklumat penerbangan yang tidak wujud ini disimpan dalam konteks. Kemudian, apabila anda meminta ejen membuat tempahan, ejen terus cuba mencari tiket untuk laluan yang mustahil ini, lalu menyebabkan ralat berulang.

**Penyelesaian:** Laksanakan langkah yang **mengesahkan kewujudan penerbangan dan laluan menggunakan API masa nyata** _sebelum_ menambahkan butiran penerbangan itu ke dalam konteks kerja ejen. Jika pengesahan gagal, maklumat yang salah itu “dikuarantin” dan tidak digunakan lagi.

### Gangguan Konteks

**Maksudnya:** Apabila konteks menjadi begitu besar sehingga model terlalu menumpukan perhatian pada sejarah terkumpul, dan bukannya menggunakan perkara yang dipelajarinya semasa latihan, lalu menyebabkan tindakan berulang atau tidak membantu. Model mungkin mula melakukan kesilapan walaupun sebelum tetingkap konteks penuh.

**Tindakan:** Gunakan **peringkasan konteks**. Mampatkan maklumat terkumpul secara berkala menjadi ringkasan yang lebih pendek, dengan mengekalkan butiran penting sambil membuang sejarah yang berulang. Ini membantu “menetapkan semula” tumpuan.

**Contoh Tempahan Perjalanan:** Anda telah lama berbincang tentang pelbagai destinasi impian untuk perjalanan, termasuk menceritakan dengan terperinci tentang perjalanan ransel anda dua tahun lalu. Apabila akhirnya anda meminta **"carikan saya penerbangan murah untuk** **bulan depan****,"** ejen itu terbeban dengan butiran lama yang tidak berkaitan lalu terus bertanya tentang kelengkapan ransel atau jadual perjalanan anda yang lalu, sambil mengabaikan permintaan semasa anda.

**Penyelesaian:** Selepas bilangan giliran tertentu atau apabila konteks menjadi terlalu besar, ejen sepatutnya **meringkaskan bahagian perbualan yang paling terkini dan berkaitan** – dengan menumpukan pada tarikh perjalanan dan destinasi semasa anda – lalu menggunakan ringkasan padat itu untuk panggilan LLM seterusnya, sambil membuang perbualan sejarah yang kurang berkaitan.

### Kekeliruan Konteks

**Maksudnya:** Apabila konteks yang tidak diperlukan, selalunya dalam bentuk terlalu banyak alat yang tersedia, menyebabkan model menghasilkan respons yang buruk atau memanggil alat yang tidak berkaitan. Model yang lebih kecil amat mudah terjejas oleh perkara ini.

**Tindakan:** Laksanakan **pengurusan set alat** menggunakan teknik RAG. Simpan perihalan alat dalam pangkalan data vektor dan pilih _sahaja_ alat yang paling berkaitan untuk setiap tugasan tertentu. Kajian menunjukkan bahawa pemilihan alat perlu dihadkan kepada kurang daripada 30.

**Contoh Tempahan Perjalanan:** Ejen anda mempunyai akses kepada berpuluh-puluh alat: `book_flight`, `book_hotel`, `rent_car`, `find_tours`, `currency_converter`, `weather_forecast`, `restaurant_reservations`, dan sebagainya. Anda bertanya, **"Apakah cara terbaik untuk bergerak di sekitar Paris?"** Disebabkan jumlah alat yang begitu banyak, ejen itu menjadi keliru dan cuba memanggil `book_flight` _di_ Paris, atau `rent_car` walaupun anda lebih suka pengangkutan awam, kerana perihalan alat mungkin bertindih atau ejen itu semata-mata tidak dapat menentukan alat yang terbaik.

**Penyelesaian:** Gunakan **RAG pada perihalan alat**. Apabila anda bertanya tentang cara bergerak di sekitar Paris, sistem memperoleh _sahaja_ alat yang paling berkaitan seperti `rent_car` atau `public_transport_info` berdasarkan pertanyaan anda, lalu memberikan “set alat” yang berfokus kepada LLM.

### Percanggahan Konteks

**Maksudnya:** Apabila terdapat maklumat yang bercanggah dalam konteks, lalu menyebabkan penaakulan yang tidak konsisten atau respons akhir yang buruk. Hal ini sering berlaku apabila maklumat tiba secara berperingkat dan andaian awal yang salah kekal dalam konteks.

**Tindakan:** Gunakan **pemangkasan konteks** dan **pemindahan**. Pemangkasan bermaksud membuang maklumat lapuk atau bercanggah apabila butiran baharu tiba. Pemindahan memberikan model ruang kerja “pad nota” yang berasingan untuk memproses maklumat tanpa menyemakkan konteks utama.

**Contoh Tempahan Perjalanan:** Pada mulanya, anda memberitahu ejen anda, **"Saya mahu terbang dalam kelas ekonomi."** Kemudian dalam perbualan, anda mengubah fikiran dan berkata, **"Sebenarnya, untuk perjalanan ini, mari kita pilih kelas perniagaan."** Jika kedua-dua arahan kekal dalam konteks, ejen mungkin menerima hasil carian yang bercanggah atau keliru tentang keutamaan yang perlu didahulukan.

**Penyelesaian:** Laksanakan **pemangkasan konteks**. Apabila arahan baharu bercanggah dengan arahan lama, arahan yang lebih lama dialih keluar atau digantikan secara jelas dalam konteks. Sebagai alternatif, ejen boleh menggunakan **scratchpad** untuk menyelaraskan keutamaan yang bercanggah sebelum membuat keputusan, bagi memastikan hanya arahan akhir yang konsisten membimbing tindakannya.

## Ada Lagi Soalan tentang Kejuruteraan Konteks?

Sertai [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) untuk bertemu pelajar lain, menghadiri sesi waktu pejabat dan mendapatkan jawapan bagi soalan anda tentang Ejen AI.
## Pelajaran Sebelumnya

[Protokol Agentik](../11-agentic-protocols/README.md)

## Pelajaran Seterusnya

[Memori untuk Ejen AI](../13-agent-memory/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->