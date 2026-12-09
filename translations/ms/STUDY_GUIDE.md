# Ejen AI untuk Pemula - Panduan Pembelajaran

Gunakan panduan ini sebagai pendamping praktikal semasa anda mengikuti kursus ini. Panduan ini
tidak bertujuan menggantikan pelajaran. Panduan ini membantu anda menentukan tempat untuk bermula, perkara yang perlu
dicari dalam setiap pelajaran, dan cara menghubungkan idea menjadi demo ejen kecil
yang berfungsi.

Jika ini kali pertama anda di sini, mulakan dengan langkah mudah:

1. Baca [Persediaan Kursus](./00-course-setup/README.md).
2. Lengkapkan Pelajaran 01-06 mengikut urutan.
3. Fikirkan satu idea demo kecil semasa anda belajar.
4. Selepas setiap pelajaran, tanya: "Apakah yang boleh dilakukan oleh ejen saya sekarang yang tidak dapat dilakukannya
   sebelum ini?"

## Demo Mudah untuk Dijadikan Rujukan

Cara yang baik untuk mempelajari ejen ialah mengikuti satu idea demo sepanjang kursus.

Contoh demo: **ejen pembantu kursus**.

Pengguna bertanya:

> "Saya mahu belajar cara ejen menggunakan alat. Cari pelajaran yang sesuai, ringkaskan perkara
> yang patut saya baca dahulu, dan berikan saya satu tugasan latihan ringkas."

Chatbot biasa boleh menjawab berdasarkan apa yang sudah diketahuinya. Ejen boleh melakukan lebih banyak perkara:

1. **Membaca atau mencari fail kursus** untuk mencari pelajaran yang sesuai.
2. **Menggunakan alat** untuk mendapatkan pautan pelajaran, contoh atau bahan sokongan.
3. **Merancang** laluan pembelajaran ringkas dan bukannya memberikan satu jawapan yang panjang.
4. **Menggunakan konteks** daripada perbualan semasa untuk terus menumpukan perhatian pada
   matlamat pelajar.
5. **Mengingati keutamaan yang berguna** jika aplikasi menyokong memori.
6. **Menunjukkan jejak, petikan sumber atau log** supaya pengguna dapat memahami apa yang berlaku.
7. **Menggunakan langkah perlindungan** sebelum mengambil tindakan berisiko atau menggunakan data sensitif.

Semasa anda mempelajari setiap pelajaran, rujuk semula demo ini dan tanya: apakah keupayaan baharu
yang akan ditambah oleh pelajaran ini?

## Apa yang Anda Akan Bina

Pada akhir kursus, anda sepatutnya dapat menerangkan dan membina sistem ejen
yang menggabungkan komponen berikut:

| Komponen | Maksud dalam bahasa mudah | Dalam demo |
|------|------------------------|-------------|
| Model | Enjin penaakulan yang mentafsir permintaan pengguna | Memahami bahawa pelajar mahukan pelajaran tentang penggunaan alat |
| Alat | Fungsi, API, fail, pelayar atau perkhidmatan yang boleh digunakan oleh ejen | Mencari dalam repo atau mendapatkan kandungan pelajaran |
| Pengetahuan | Dokumen atau data yang digunakan sebagai asas jawapan | Fail README kursus dan bahan pelajaran |
| Konteks | Maklumat yang disertakan dalam panggilan model seterusnya | Matlamat pengguna dan hasil alat |
| Memori | Maklumat yang disimpan untuk kegunaan kemudian | Pelajar lebih suka contoh Python secara praktikal |
| Perancangan | Memecahkan matlamat yang lebih besar kepada langkah yang lebih kecil | Cari pelajaran, ringkaskannya, cadangkan latihan |
| Orkestrasi | Mengagihkan kerja antara alat, langkah atau ejen | Perancang memanggil alat carian, kemudian alat peringkas |
| Kepercayaan | Keselamatan, sekuriti, penilaian dan kebolehcerapan | Merekodkan panggilan alat dan bertanya sebelum tindakan berimpak tinggi |

## Model, Penyedia dan Log Masuk

Kebanyakan contoh Python awan menggunakan **Microsoft Agent Framework (MAF)** bersama
`FoundryChatClient` dan penempatan model dalam projek **Microsoft Foundry** berkenaan.
Kod ejen dan alat dijalankan dalam aplikasi atau kernel notebook anda; panggilan
`as_agent()` tidak mewujudkan ejen Foundry yang disimpan. Beberapa pelajaran memanggil Azure
OpenAI secara langsung melalui Responses API, manakala Pelajaran 17 dijalankan secara setempat dengan
Foundry Local. Ikuti prasyarat setiap pelajaran dan [Persediaan Kursus](./00-course-setup/README.md).

Untuk Foundry, log masuk dengan `az login` dalam persekitaran yang sama seperti kernel Jupyter
anda. Akaun Microsoft peribadi dengan langganan Azure disokong;
anda tidak memerlukan akaun kerja atau sekolah atau tenant baharu. Projek Foundry
mesti berada dalam tenant dan langganan yang dipilih, dan pengguna yang log masuk memerlukan
peranan **Foundry User** tersebut (dahulunya **Azure AI User**) atau kebenaran data-plane yang setara
pada projek tersebut. Persediaan Kursus menerangkan pemilihan tenant,
`AZURE_TENANT_ID`pilihan, penetapan peranan dan pengesahan persediaan.

Kursus ini menetapkan versi kebergantungan SDK terasnya dalam [`requirements.txt`](../../requirements.txt).
Sesetengah pelajaran mempunyai prasyarat berasingan. Contohnya, aliran kerja Pelajaran 11
menunjukkan kerjasama dalam proses dan tidak memerlukan A2A SDK; pasang
keperluan A2A pilihan [yang versinya ditetapkan secara berasingan](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
hanya apabila menyambung kepada ejen A2A jauh.

Pilih penyedia berdasarkan pelajaran dan persekitaran anda:

- **Microsoft Foundry** — laluan awan utama untuk notebook agent-framework.
- **Azure OpenAI** — digunakan secara langsung oleh sampel tertentu; tetapan endpoint dan deploymentnya
  berasingan daripada tetapan projek Foundry.
- **Foundry Local** — menjalankan model pada peranti melalui API yang serasi dengan OpenAI,
  tanpa projek awan. Lihat [Persediaan Kursus](./00-course-setup/README.md).
- **MiniMax** — penyedia pilihan yang serasi dengan OpenAI untuk sampel terpilih.

Sampel kursus tidak lagi menggunakan GitHub Models, yang ditamatkan pada Julai 2026 dan
tidak menyokong Responses API. Nota keluaran lama mungkin masih menyebut
migrasi tersebut.

Untuk membandingkan **ejen prompt Foundry**, **ejen yang dihoskan**, dan runtime
**Microsoft Copilot harness** pilihan, mulakan dengan [gambaran keseluruhan jenis ejen
dalam Pelajaran 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
Harness ialah pilihan runtime untuk ejen prompt, bukan jenis ejen yang berasingan;
ia masih dalam pratonton dan tidak disyorkan untuk beban kerja produksi.

## Pilih Laluan Pembelajaran Anda

Anda boleh mengikuti kursus penuh mengikut urutan, atau terus memilih laluan berdasarkan apa yang ingin
anda bina.

| Jika matlamat anda ialah untuk... | Mulakan dengan | Kemudian pelajari |
|-----------------------|------------|------------|
| Memahami apa itu ejen | 01, 02, 03 | 04, 05, 06 |
| Membina ejen yang menggunakan alat | 04 | 05, 07, 14 |
| Membina ejen berasaskan RAG | 05 | 04, 06, 12 |
| Mereka bentuk aliran kerja berbilang langkah | 07 | 08, 09, 14 |
| Memahami sistem berbilang ejen | 08 | 07, 09, 11 |
| Menyediakan ejen untuk produksi | 06, 10 | 12, 13, 16, 18 |
| Menggunakan dan menskalakan ejen pada Foundry | 10, 16 | 06, 13, 18 |
| Membina ejen setempat / yang mengutamakan operasi luar talian | 17 | 04, 05, 11 |
| Meneroka protokol dan automasi pelayar | 11, 15 | 10, 18 |

Petua: jika anda baharu mengenali ejen, jangan langkau Pelajaran 01-06. Pelajaran ini memberi anda
istilah yang diperlukan untuk baki kursus ini.

## Panduan Setiap Pelajaran

| Pelajaran | Apa yang anda pelajari | Cuba ini selepas pelajaran |
|--------|----------------|---------------------------|
| [01 - Pengenalan kepada Ejen AI](./01-intro-to-ai-agents/README.md) | Apa yang membezakan ejen daripada chatbot asas. | Terangkan idea demo anda sebagai ejen, bukan sekadar aplikasi sembang. |
| [02 - Rangka Kerja Agenik](./02-explore-agentic-frameworks/README.md) | Cara rangka kerja membantu dengan model, alat, keadaan dan aliran kerja, serta perbezaan antara jenis ejen Microsoft. | Pilih sama ada demo anda memerlukan ejen dalam proses, ejen prompt yang disimpan, runtime harness pratonton atau ejen yang dihoskan. |
| [03 - Corak Reka Bentuk Agenik](./03-agentic-design-patterns/README.md) | Corak lazim untuk mereka bentuk tingkah laku ejen. | Lakarkan perjalanan pengguna sebelum menulis kod. |
| [04 - Penggunaan Alat](./04-tool-use/README.md) | Cara ejen memanggil alat untuk mendapatkan data atau mengambil tindakan. | Takrifkan satu alat yang diperlukan oleh ejen demo anda. |
| [05 - RAG Agenik](./05-agentic-rag/README.md) | Cara pencarian maklumat menjadikan dokumen atau data sebagai asas jawapan ejen. | Tentukan sumber pengetahuan yang patut dicari oleh demo anda. |
| [06 - Ejen yang Boleh Dipercayai](./06-building-trustworthy-agents/README.md) | Cara menambah langkah perlindungan, pengawasan dan tingkah laku yang lebih selamat. | Tambah satu peraturan tentang bila ejen perlu bertanya kepada pengguna terlebih dahulu. |
| [07 - Reka Bentuk Perancangan](./07-planning-design/README.md) | Cara ejen memecahkan matlamat yang lebih besar kepada langkah yang lebih kecil. | Tulis rancangan tiga langkah untuk permintaan demo anda. |
| [08 - Reka Bentuk Berbilang Ejen](./08-multi-agent/README.md) | Cara kebergantungan berurutan dan aliran kerja fan-out/fan-in serentak menyelaraskan ejen khusus. | Tentukan sama ada ejen boleh bekerja secara bebas atau satu ejen mesti menerima output ejen lain. |
| [09 - Metakognisi](./09-metacognition/README.md) | Cara ejen boleh menyemak dan menambah baik output mereka sendiri. | Tambah semakan kendiri terakhir sebelum ejen menjawab. |
| [10 - Ejen AI dalam Produksi](./10-ai-agents-production/README.md) | Apa yang berubah apabila ejen beralih daripada demo kepada produksi. | Senaraikan perkara yang akan anda pantau: kualiti, kos, latensi, kegagalan. |
| [11 - Protokol Agenik](./11-agentic-protocols/README.md) | Cara MCP, A2A dan NLWeb menghubungkan ejen kepada alat, data dan ejen lain. Contoh MCP menggunakan Python SDK 2.x semasa; aliran kerja notebook berjalan dalam proses, dan kebergantungan A2A jauh adalah pilihan. | Kenal pasti tempat protokol standard boleh memudahkan integrasi, dan bezakan kerjasama setempat daripada komunikasi A2A jauh. |
| [12 - Kejuruteraan Konteks](./12-context-engineering/README.md) | Cara memilih, memangkas, mengasingkan dan mengurus konteks. | Tentukan perkara yang patut dimasukkan ke dalam prompt dan yang patut ditinggalkan. |
| [13 - Memori Ejen](./13-agent-memory/README.md) | Cara ejen boleh menyimpan maklumat berguna merentas interaksi. | Pilih satu keutamaan yang selamat untuk diingati oleh demo anda. |
| [14 - Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Komponen binaan khusus rangka kerja untuk ejen dan aliran kerja, serta pengehosan ejen LangChain/LangGraph pada Microsoft Foundry. | Petakan langkah demo anda kepada konsep rangka kerja. |
| [15 - Ejen Penggunaan Komputer](./15-browser-use/README.md) | Cara ejen boleh berinteraksi dengan pelayar atau antara muka pengguna, termasuk contoh dunia sebenar seperti Microsoft Project Opal. | Pilih satu tugas pelayar yang masih perlu mendapat pengesahan pengguna. |
| [16 - Menggunakan Ejen Boleh Skala](./16-deploying-scalable-agents/README.md) | Cara membawa ejen daripada prototaip kepada penggunaan produksi yang boleh diskalakan dan dicerap pada Microsoft Foundry (ejen yang dihoskan, penghalaan model, caching, gerbang penilaian, ujian asap). | Senaraikan perkara berkaitan produksi yang masih diperlukan oleh demo anda: pengehosan, penghalaan, kos, penilaian. |
| [17 - Membina Ejen AI Setempat](./17-creating-local-ai-agents/README.md) | Cara membina ejen yang mengutamakan operasi setempat dan berjalan sepenuhnya pada mesin anda dengan Foundry Local dan Qwen (alat setempat, RAG setempat, MCP setempat). | Tentukan bahagian demo anda yang patut kekal peribadi dan berjalan secara setempat. |
| [18 - Mengamankan Ejen AI](./18-securing-ai-agents/README.md) | Cara menjadikan tindakan ejen lebih mudah diaudit dan menampakkan sebarang pengusikan. | Tentukan tindakan dalam demo anda yang patut direkodkan dalam log atau diberikan resit. |

## Mengesahkan Ejen yang Digunakan dengan Ujian Asap

Apabila anda menggunakan ejen (Pelajaran 16), **ujian asap** ialah pemeriksaan awal paling murah
untuk memastikan deployment benar-benar memberikan jawapan. Repo ini menyediakan
katalog sedia jalan di bawah [tests/](./tests/README.md) untuk ejen yang boleh digunakan dalam Pelajaran
01, 04, 05 dan 16, yang disambungkan kepada GitHub Action
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) tersebut.
Jalankannya daripada tab **Actions** selepas menggunakan ejen pelajaran tersebut.
Ujian asap ialah gerbang pertama — penilaian luar talian dan dalam talian (Pelajaran 10 dan 16)
memberitahu anda *sejauh mana bagusnya* ejen tersebut.

## Idea Utama dalam Istilah Mesra Pemula

### Alat

Alat ialah sesuatu yang boleh dipanggil oleh ejen untuk melakukan kerja di luar model. Alat yang baik
mempunyai nama yang jelas, tugas yang khusus, input bertip, output yang boleh dijangka dan cara yang selamat
untuk gagal.

Untuk demo pembantu kursus, alat mungkin berupa:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG dan Pengetahuan

RAG membantu ejen menjawab berdasarkan bahan sumber dan bukannya meneka. Dalam
kursus ini, bahan sumber tersebut boleh berupa README pelajaran, sampel kod atau sumber luaran
yang dipautkan daripada pelajaran.

Gunakan RAG apabila jawapan perlu berasaskan dokumen, data atau fail projek
semasa.

### Perancangan

Perancangan berguna apabila permintaan mempunyai lebih daripada satu langkah. Pastikan rancangan ringkas dan
cukup jelas untuk diperiksa oleh pembangun atau pengguna.

Untuk demo ini, rancangan mungkin seperti berikut:

1. Cari pelajaran yang berkaitan dengan penggunaan alat.
2. Ringkaskan pelajaran yang paling relevan.
3. Cadangkan satu tugasan latihan.

### Konteks

Konteks ialah perkara yang dilihat oleh model pada masa ini. Konteks yang terlalu sedikit boleh menyebabkan ejen
terlepas butiran penting. Konteks yang terlalu banyak boleh menjadikan ejen lebih perlahan, lebih mahal,
atau lebih mudah keliru.

Kejuruteraan konteks yang baik bermakna memilih maklumat yang sesuai untuk panggilan model
seterusnya.

### Memori

Memori ialah maklumat yang disimpan untuk kegunaan kemudian. Jangan simpan semuanya. Simpan maklumat
hanya apabila ia berguna, selamat dan mudah dikemas kini atau dipadamkan.

Contohnya, mengingati bahawa "pelajar lebih suka contoh Python" mungkin berguna.
Mengingati data peribadi sensitif biasanya tidak.

### Penilaian dan Kebolehcerapan

Penilaian bertanya: adakah ejen melakukan perkara yang betul?

Kebolehcerapan bertanya: bolehkah kita melihat bagaimana perkara itu berlaku?

Untuk ejen produksi, jejak panggilan model, panggilan alat, konteks yang diperoleh,
kependaman, kos, kegagalan dan maklum balas pengguna.

### Kepercayaan dan Keselamatan

Ejen yang boleh dipercayai memerlukan lebih daripada gesaan yang membantu. Gunakan alat dengan keistimewaan minimum,
kelulusan manusia untuk tindakan berimpak tinggi, penyamaran data apabila diperlukan, serta log atau
bukti untuk tindakan yang perlu diaudit.

## Rutin Semakan 15 Minit

Gunakan rutin ini selepas setiap pelajaran:

1. **Ringkaskan pelajaran dalam satu ayat.**
2. **Namakan keupayaan ejen yang baharu.** Contohnya: penggunaan alat, pencarian semula,
   perancangan, ingatan, kebolehcerapan atau keselamatan.
3. **Tambahkan ke dalam demo pembantu kursus.** Apakah perubahan pada demo sekarang?
4. **Kenal pasti risikonya.** Apakah yang boleh berlaku jika keupayaan ini disalahgunakan?
5. **Tulis satu soalan ujian.** Bagaimanakah anda akan memeriksa sama ada ejen berkelakuan dengan baik?

## Semakan Kendiri Pantas

Sebelum meneruskan, cuba jawab soalan-soalan ini:

1. Apakah yang boleh dilakukan oleh ejen yang tidak dapat dilakukan sendiri oleh chatbot biasa?
2. Apakah alat yang diperlukan oleh ejen anda terlebih dahulu, dan mengapa?
3. Apakah sumber pengetahuan yang patut menjadi asas jawapan ejen?
4. Apakah konteks yang patut disertakan dalam panggilan model seterusnya?
5. Apakah yang patut diingati oleh ejen, dan apakah yang patut dielakkan daripada disimpan?
6. Bilakah ejen patut meminta kelulusan manusia?
7. Apakah log, jejak atau bukti yang dapat membantu anda menyahpepijat atau mengaudit ejen kemudian?

## Latihan Projek Akhir yang Dicadangkan

Pada penghujung kursus, bina ejen kecil yang membantu pelajar menavigasi repositori ini.


Versi minimum:

- Terima topik daripada pengguna.
- Cari pelajaran yang paling berkaitan.
- Ringkaskan perkara yang perlu dibaca dahulu.
- Cadangkan satu tugasan amali.
- Tunjukkan fail pelajaran atau pautan yang digunakan.

Versi lanjutan:

- Ingat bahasa pengaturcaraan pilihan pelajar.
- Gunakan pelan ringkas sebelum menjawab.
- Tambahkan langkah semakan kendiri sebelum jawapan akhir.
- Catat panggilan alat dan sumber yang diperoleh.
- Minta pengesahan sebelum membuka tugas automasi pelayar atau UI.

Ini memberi anda cara yang kecil tetapi realistik untuk berlatih menggunakan alat, RAG, perancangan,
konteks, ingatan, kebolehcerapan dan kepercayaan dalam satu projek.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->