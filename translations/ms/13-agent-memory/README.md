# Memori untuk Ejen AI 
[![Memori Ejen](../../../translated_images/ms/lesson-13-thumbnail.959e3bc52d210c64.webp)](https://youtu.be/QrYbHesIxpw?si=qNYW6PL3fb3lTPMk)

Apabila membincangkan manfaat unik dalam mencipta Ejen AI, dua perkara yang sering dibincangkan ialah keupayaan memanggil alat untuk menyelesaikan tugasan dan keupayaan untuk bertambah baik dari semasa ke semasa. Memori ialah asas untuk mencipta ejen yang memperbaik dirinya sendiri dan dapat memberikan pengalaman yang lebih baik kepada pengguna kita.

Dalam pelajaran ini, kita akan melihat fungsi memori untuk Ejen AI, serta cara mengurus dan menggunakannya demi manfaat aplikasi kita.

## Pengenalan

Pelajaran ini akan membincangkan:

• **Memahami Memori Ejen AI**: Apakah itu memori dan sebab memori penting untuk ejen.

• **Melaksanakan dan Menyimpan Memori**: Kaedah praktikal untuk menambah keupayaan memori pada Ejen AI anda, dengan tumpuan pada memori jangka pendek dan jangka panjang.

• **Menjadikan Ejen AI Memperbaik Diri**: Cara memori membolehkan ejen belajar daripada interaksi terdahulu dan bertambah baik dari semasa ke semasa.

## Pelaksanaan yang Tersedia

Pelajaran ini merangkumi dua tutorial buku nota yang menyeluruh:

• **[13-agent-memory.ipynb](./13-agent-memory.ipynb)**: Melaksanakan memori menggunakan Mem0 dan Azure AI Search dengan Microsoft Agent Framework

• **[13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)**: Melaksanakan memori berstruktur menggunakan Cognee, membina graf pengetahuan bersandarkan embedding secara automatik, menggambarkan graf dan mendapatkan semula maklumat secara pintar

## Matlamat Pembelajaran

Selepas melengkapkan pelajaran ini, anda akan tahu cara untuk:

• **Membezakan pelbagai jenis memori ejen AI**, termasuk memori kerja, jangka pendek dan jangka panjang, serta bentuk khusus seperti memori persona dan episodik.

• **Melaksanakan dan mengurus memori jangka pendek dan jangka panjang untuk Ejen AI** menggunakan Microsoft Agent Framework, memanfaatkan alat seperti Mem0, Cognee dan memori Whiteboard, serta mengintegrasikannya dengan Azure AI Search.

• **Memahami prinsip di sebalik Ejen AI yang memperbaik diri** dan cara sistem pengurusan memori yang mantap menyumbang kepada pembelajaran dan penyesuaian berterusan.

## Memahami Memori Ejen AI

Pada asasnya, **memori untuk ejen AI merujuk kepada mekanisme yang membolehkan mereka menyimpan dan mengingati semula maklumat**. Maklumat ini boleh berupa butiran khusus tentang perbualan, pilihan pengguna, tindakan terdahulu atau corak yang telah dipelajari.

Tanpa memori, aplikasi AI selalunya tidak menyimpan keadaan, bermakna setiap interaksi bermula dari awal. Ini menyebabkan pengalaman pengguna yang berulang-ulang dan mengecewakan, apabila ejen “melupakan” konteks atau pilihan terdahulu.

### Mengapakah Memori Penting?

Kecerdasan ejen berkait rapat dengan keupayaannya mengingati dan menggunakan maklumat terdahulu. Memori membolehkan ejen menjadi:

• **Reflektif**: Belajar daripada tindakan dan hasil terdahulu.

• **Interaktif**: Mengekalkan konteks sepanjang perbualan yang sedang berlangsung.

• **Proaktif dan Reaktif**: Menjangka keperluan atau memberikan respons yang sesuai berdasarkan data sejarah.

• **Autonomi**: Beroperasi dengan lebih berdikari dengan memanfaatkan pengetahuan yang disimpan.

Matlamat pelaksanaan memori adalah untuk menjadikan ejen lebih **boleh dipercayai dan berkebolehan**.

### Jenis Memori

#### Memori Kerja

Anggaplah memori ini seperti helaian kertas conteng yang digunakan oleh ejen semasa satu tugasan atau proses pemikiran yang sedang berlangsung. Memori ini menyimpan maklumat segera yang diperlukan untuk mengira langkah seterusnya.

Bagi ejen AI, memori kerja selalunya menangkap maklumat paling relevan daripada perbualan, walaupun keseluruhan sejarah sembang panjang atau dipendekkan. Memori ini menumpukan pada pengekstrakan unsur penting seperti keperluan, cadangan, keputusan dan tindakan.

**Contoh Memori Kerja**

Dalam ejen tempahan perjalanan, memori kerja mungkin menangkap permintaan semasa pengguna, seperti “Saya mahu menempah perjalanan ke Paris”. Keperluan khusus ini disimpan dalam konteks segera ejen untuk membimbing interaksi semasa.

#### Memori Jangka Pendek

Jenis memori ini mengekalkan maklumat sepanjang satu perbualan atau sesi. Inilah konteks sembang semasa, yang membolehkan ejen merujuk semula giliran terdahulu dalam dialog.

Dalam [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) sampel Python SDK, ini dipetakan kepada `AgentSession`, dicipta menggunakan `agent.create_session()`. Sesi ialah memori jangka pendek terbina dalam rangka kerja: sesi ini memastikan konteks perbualan tersedia selagi sesi yang sama digunakan semula, tetapi konteks itu tidak dikekalkan apabila sesi berakhir atau aplikasi dimulakan semula. Gunakan memori jangka panjang untuk fakta dan pilihan yang perlu kekal merentas sesi, biasanya melalui pangkalan data, indeks vektor atau storan berterusan yang lain.

**Contoh Memori Jangka Pendek**

Jika pengguna bertanya, “Berapakah kos penerbangan ke Paris?” kemudian menyusul dengan “Bagaimana pula dengan penginapan di sana?”, memori jangka pendek memastikan ejen tahu bahawa “sana” merujuk kepada “Paris” dalam perbualan yang sama.

#### Memori Jangka Panjang

Maklumat ini kekal merentas beberapa perbualan atau sesi. Memori ini membolehkan ejen mengingati pilihan pengguna, interaksi terdahulu atau pengetahuan umum dalam tempoh yang panjang. Hal ini penting untuk pemperibadian.

**Contoh Memori Jangka Panjang**

Memori jangka panjang mungkin menyimpan maklumat bahawa “Ben gemar bermain ski dan melakukan aktiviti luar, suka minum kopi sambil menikmati pemandangan gunung, dan mahu mengelakkan cerun ski lanjutan kerana pernah mengalami kecederaan”. Maklumat yang dipelajari daripada interaksi terdahulu ini mempengaruhi cadangan dalam sesi perancangan perjalanan pada masa hadapan, lalu menjadikannya sangat diperibadikan.

#### Memori Persona

Jenis memori khusus ini membantu ejen membentuk “personaliti” atau “persona” yang konsisten. Memori ini membolehkan ejen mengingati butiran tentang dirinya atau peranan yang dimaksudkan, lalu menjadikan interaksi lebih lancar dan terarah.

**Contoh Memori Persona**
Jika ejen perjalanan direka sebagai “pakar perancang ski”, memori persona boleh mengukuhkan peranan ini dan mempengaruhi responsnya supaya sepadan dengan nada serta pengetahuan seorang pakar.

#### Aliran Kerja/Memori Episodik

Memori ini menyimpan urutan langkah yang diambil oleh ejen semasa melaksanakan tugasan kompleks, termasuk kejayaan dan kegagalan. Ibarat mengingati “episod” atau pengalaman lalu yang khusus untuk dipelajari.

**Contoh Memori Episodik**

Jika ejen cuba menempah penerbangan tertentu tetapi gagal kerana tiada kekosongan, memori episodik boleh merekodkan kegagalan ini. Ejen boleh mencuba penerbangan alternatif atau memaklumkan pengguna tentang masalah tersebut dengan lebih arif apabila mencuba lagi.

#### Memori Entiti

Memori ini melibatkan pengekstrakan dan pengingatan entiti tertentu (seperti orang, tempat atau benda) serta peristiwa daripada perbualan. Memori ini membolehkan ejen membina pemahaman berstruktur tentang unsur penting yang dibincangkan.

**Contoh Memori Entiti**

Daripada perbualan tentang perjalanan terdahulu, ejen mungkin mengekstrak “Paris”, “Menara Eiffel” dan “makan malam di restoran Le Chat Noir” sebagai entiti. Dalam interaksi pada masa hadapan, ejen boleh mengingati “Le Chat Noir” dan menawarkan untuk membuat tempahan baharu di sana.

#### RAG Berstruktur (Penjanaan Terkembang Dapatan)

Walaupun RAG ialah teknik yang lebih luas, “RAG Berstruktur” diketengahkan sebagai teknologi memori yang berkuasa. Teknik ini mengekstrak maklumat padat dan berstruktur daripada pelbagai sumber (perbualan, e-mel, imej) dan menggunakannya untuk meningkatkan ketepatan, daya ingat semula dan kelajuan respons. Tidak seperti RAG klasik yang hanya bergantung pada persamaan semantik, RAG Berstruktur memanfaatkan struktur sedia ada dalam maklumat.

**Contoh RAG Berstruktur**

Daripada sekadar memadankan kata kunci, RAG Berstruktur boleh menghuraikan butiran penerbangan (destinasi, tarikh, waktu, syarikat penerbangan) daripada e-mel dan menyimpannya secara berstruktur. Ini membolehkan pertanyaan yang tepat seperti “Penerbangan apakah yang saya tempah ke Paris pada hari Selasa?”

## Melaksanakan dan Menyimpan Memori

Pelaksanaan memori untuk ejen AI melibatkan proses yang sistematik dalam **pengurusan memori**, yang merangkumi penjanaan, penyimpanan, pencarian semula, penyepaduan, pengemaskinian dan juga “melupakan” (atau pemadaman) maklumat. Pencarian semula ialah aspek yang amat penting.

### Alat Memori Khusus

#### Mem0

Salah satu cara menyimpan dan mengurus memori ejen adalah dengan menggunakan alat khusus seperti Mem0. Mem0 berfungsi sebagai lapisan memori berterusan yang membolehkan ejen mengingati semula interaksi yang relevan, menyimpan pilihan pengguna dan konteks fakta, serta belajar daripada kejayaan dan kegagalan dari semasa ke semasa. Idea di sini ialah ejen yang tidak menyimpan keadaan berubah menjadi ejen yang menyimpan keadaan.

Alat ini berfungsi melalui **saluran paip memori dua fasa: pengekstrakan dan pengemaskinian**. Mula-mula, mesej yang ditambahkan pada rangkaian ejen dihantar kepada perkhidmatan Mem0, yang menggunakan Model Bahasa Besar (LLM) untuk meringkaskan sejarah perbualan dan mengekstrak memori baharu. Selepas itu, fasa pengemaskinian berpandukan LLM menentukan sama ada memori ini perlu ditambah, diubah suai atau dipadam, lalu menyimpannya dalam stor data hibrid yang boleh merangkumi pangkalan data vektor, graf dan nilai-kunci. Sistem ini turut menyokong pelbagai jenis memori dan boleh menggabungkan memori graf untuk mengurus hubungan antara entiti.

#### Cognee

Satu lagi pendekatan berkuasa ialah menggunakan **Cognee**, memori semantik sumber terbuka untuk ejen AI yang menukarkan data berstruktur dan tidak berstruktur menjadi graf pengetahuan boleh pertanyaan yang disokong oleh embedding. Cognee menyediakan **seni bina dua stor** yang menggabungkan carian persamaan vektor dengan hubungan graf, membolehkan ejen memahami bukan sahaja maklumat yang serupa, tetapi juga hubungan antara konsep.

Keistimewaannya ialah **pencarian semula hibrid** yang menggabungkan persamaan vektor, struktur graf dan penaakulan LLM — daripada carian bahagian teks mentah hinggalah kepada soal jawab yang memahami graf. Sistem ini mengekalkan **memori hidup** yang berkembang dan bertambah sambil kekal boleh ditanya sebagai satu graf yang saling terhubung, serta menyokong konteks sesi jangka pendek dan memori berterusan jangka panjang.

Tutorial buku nota Cognee ([13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)) menunjukkan cara membina lapisan memori bersatu ini, dengan contoh praktikal untuk menyerap pelbagai sumber data, menggambarkan graf pengetahuan dan membuat pertanyaan menggunakan strategi carian berbeza yang disesuaikan dengan keperluan ejen tertentu.

### Menyimpan Memori dengan RAG

Selain alat memori khusus seperti Mem0, anda boleh memanfaatkan perkhidmatan carian yang mantap seperti **Azure AI Search sebagai bahagian belakang untuk menyimpan dan mendapatkan semula memori**, terutamanya untuk RAG berstruktur.

Ini membolehkan anda mendasarkan respons ejen pada data anda sendiri, sekali gus memastikan jawapan yang lebih relevan dan tepat. Azure AI Search boleh digunakan untuk menyimpan memori perjalanan khusus pengguna, katalog produk atau sebarang pengetahuan khusus domain yang lain.

Azure AI Search menyokong keupayaan seperti **RAG Berstruktur**, yang sangat baik dalam mengekstrak dan mendapatkan semula maklumat padat dan berstruktur daripada set data besar seperti sejarah perbualan, e-mel atau imej. Ini memberikan “ketepatan dan daya ingat semula yang melangkaui kemampuan manusia” berbanding pendekatan pembahagian teks dan embedding tradisional.

## Menjadikan Ejen AI Memperbaik Diri

Corak lazim untuk ejen yang memperbaik diri melibatkan pengenalan **"ejen pengetahuan"**. Ejen berasingan ini memerhatikan perbualan utama antara pengguna dengan ejen utama. Peranannya adalah untuk:

1. **Mengenal pasti maklumat bernilai**: Menentukan sama ada mana-mana bahagian perbualan wajar disimpan sebagai pengetahuan umum atau pilihan khusus pengguna.

2. **Mengekstrak dan meringkaskan**: Merumuskan pembelajaran atau pilihan penting daripada perbualan.

3. **Menyimpan dalam pangkalan pengetahuan**: Mengekalkan maklumat yang diekstrak ini, selalunya dalam pangkalan data vektor, supaya maklumat tersebut boleh didapatkan semula kemudian.

4. **Memperkaya pertanyaan masa hadapan**: Apabila pengguna memulakan pertanyaan baharu, ejen pengetahuan mendapatkan semula maklumat tersimpan yang relevan dan menambahkannya pada gesaan pengguna, lalu memberikan konteks penting kepada ejen utama (seperti RAG).

### Pengoptimuman untuk Memori

• **Pengurusan Latensi**: Untuk mengelakkan interaksi pengguna menjadi perlahan, model yang lebih murah dan pantas boleh digunakan pada mulanya bagi menyemak dengan cepat sama ada sesuatu maklumat bernilai untuk disimpan atau didapatkan semula. Pengekstrakan yang lebih kompleks hanya digunakan/apabila proses pencarian semula diperlukan.

• **Penyelenggaraan Pangkalan Pengetahuan**: Bagi pangkalan pengetahuan yang semakin berkembang, maklumat yang kurang kerap digunakan boleh dipindahkan ke “storan sejuk” untuk mengurus kos.

## Ada Lagi Soalan tentang Memori Ejen?

Sertai [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) untuk berkenalan dengan pelajar lain, menghadiri sesi waktu pejabat dan mendapatkan jawapan bagi soalan anda tentang Ejen AI.
## Pelajaran Sebelumnya

[Kejuruteraan Konteks untuk Ejen AI](../12-context-engineering/README.md)

## Pelajaran Seterusnya

[Meneroka Microsoft Agent Framework](../14-microsoft-agent-framework/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->