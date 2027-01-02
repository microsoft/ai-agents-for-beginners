# Ejen AI untuk Pemula - Panduan Pembelajaran

Gunakan panduan ini sebagai teman praktikal semasa anda mengikuti kursus. Panduan ini
bukan bertujuan menggantikan pelajaran. Panduan ini membantu anda menentukan tempat untuk bermula, perkara yang perlu
dicari dalam setiap pelajaran dan cara menghubungkan idea-idea itu menjadi demo ejen kecil
yang berfungsi.

Jika ini kali pertama anda di sini, mulakan dengan ringkas:

1. Baca [Persediaan Kursus](./00-course-setup/README.md).
2. Selesaikan Pelajaran 01-06 mengikut urutan.
3. Fikirkan satu idea demo kecil semasa anda belajar.
4. Selepas setiap pelajaran, tanya: "Apakah yang boleh dilakukan oleh ejen saya sekarang yang sebelum ini tidak
   boleh dilakukannya?"

## Demo Ringkas untuk Dijadikan Panduan

Cara yang baik untuk mempelajari ejen adalah dengan mengikuti satu idea demo sepanjang kursus.

Contoh demo: **ejen pembantu kursus**.

Pengguna bertanya:

> "Saya ingin mengetahui cara ejen menggunakan alat. Cari pelajaran yang sesuai, ringkaskan perkara yang
> patut saya baca dahulu dan berikan tugasan latihan ringkas."

Chatbot biasa boleh menjawab berdasarkan perkara yang sudah diketahuinya. Ejen boleh melakukan lebih banyak perkara:

1. **Membaca atau mencari fail kursus** untuk mencari pelajaran yang sesuai.
2. **Menggunakan alat** untuk mendapatkan pautan pelajaran, contoh atau bahan sokongan.
3. **Merancang** laluan pembelajaran ringkas dan bukannya memberikan satu jawapan yang panjang.
4. **Menggunakan konteks** daripada perbualan semasa supaya kekal fokus pada
   matlamat pelajar.
5. **Mengingati keutamaan yang berguna** jika aplikasi menyokong memori.
6. **Memaparkan jejak, petikan atau log** supaya pengguna dapat memahami perkara yang berlaku.
7. **Menggunakan kawalan keselamatan** sebelum mengambil tindakan berisiko atau menggunakan data sensitif.

Semasa mempelajari setiap pelajaran, kembali kepada demo ini dan tanya: apakah keupayaan baharu
yang akan ditambahkan oleh pelajaran ini?

## Perkara yang Sedang Anda Bina

Menjelang akhir kursus, anda sepatutnya boleh menerangkan dan membina sistem ejen
yang menggabungkan bahagian-bahagian ini:

| Bahagian | Maksud dalam bahasa mudah | Dalam demo |
|------|------------------------|-------------|
| Model | Enjin penaakulan yang mentafsir permintaan pengguna | Memahami bahawa pelajar mahukan pelajaran tentang penggunaan alat |
| Alat | Fungsi, API, fail, pelayar atau perkhidmatan yang boleh digunakan oleh ejen | Mencari dalam repositori atau mendapatkan kandungan pelajaran |
| Pengetahuan | Dokumen atau data yang digunakan untuk menyokong jawapan | Fail README kursus dan bahan pelajaran |
| Konteks | Maklumat yang disertakan dalam panggilan model seterusnya | Matlamat pengguna dan hasil alat |
| Memori | Maklumat yang disimpan untuk digunakan kemudian | Pelajar lebih suka contoh Python yang praktikal |
| Perancangan | Memecahkan matlamat yang lebih besar kepada langkah-langkah yang lebih kecil | Mencari pelajaran, meringkaskannya dan mencadangkan latihan |
| Orkestrasi | Menghalakan kerja merentasi alat, langkah atau ejen | Perancang memanggil alat carian, kemudian alat peringkas |
| Kepercayaan | Keselamatan, sekuriti, penilaian dan kebolehcerapan | Merekod panggilan alat dan meminta pengesahan sebelum tindakan berimpak tinggi |

## Model, Penyedia dan Log Masuk

Kebanyakan contoh Python awan menggunakan **Microsoft Agent Framework (MAF)** bersama
`FoundryChatClient` dan penggunaan model dalam projek **Microsoft Foundry** .
Kod dan alat ejen berjalan dalam aplikasi atau kernel buku nota anda; membuat panggilan kepada
`as_agent()` tidak menghasilkan ejen Foundry yang disimpan. Beberapa pelajaran memanggil Azure
OpenAI secara langsung melalui Responses API, manakala Pelajaran 17 berjalan secara setempat dengan
Foundry Local. Ikuti prasyarat setiap pelajaran dan [Persediaan Kursus](./00-course-setup/README.md).

Untuk Foundry, log masuk menggunakan `az login` dalam persekitaran yang sama dengan kernel Jupyter anda.
Akaun Microsoft peribadi dengan langganan Azure disokong;
anda tidak memerlukan akaun kerja atau sekolah ataupun penyewa baharu. Projek Foundry
mestilah berada dalam penyewa dan langganan yang dipilih, dan pengguna yang log masuk memerlukan
peranan **Foundry User** yang (dahulunya dikenali sebagai **Azure AI User**) atau kebenaran satah data yang setara
pada projek tersebut. Persediaan Kursus menerangkan pemilihan penyewa, pilihan
`AZURE_TENANT_ID`, penetapan peranan dan pengesahan persediaan.

Kursus ini menetapkan versi kebergantungan SDK terasnya dalam [`requirements.txt`](../../requirements.txt).
Sesetengah pelajaran mempunyai prasyarat tersendiri. Contohnya, aliran kerja Pelajaran 11
menunjukkan kerjasama dalam proses dan tidak memerlukan SDK A2A; pasang
keperluan A2A pilihan yang ditetapkan versinya secara berasingan [hanya apabila menyambung kepada ejen A2A jauh.](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
Pilih penyedia berdasarkan pelajaran dan persekitaran anda:

Pilih penyedia berdasarkan pelajaran dan persekitaran anda:

- **Microsoft Foundry** — laluan awan utama untuk buku nota agent-framework.
- **Azure OpenAI** — digunakan secara langsung oleh sampel tertentu; tetapan titik akhir dan penggunaan modelnya
  berasingan daripada tetapan projek Foundry.
- **Foundry Local** — menjalankan model pada peranti melalui API yang serasi dengan OpenAI,
  tanpa projek awan. Lihat [Persediaan Kursus](./00-course-setup/README.md).
- **MiniMax** — penyedia serasi OpenAI pilihan untuk sampel terpilih.

Sampel kursus tidak lagi menggunakan GitHub Models, yang ditamatkan pada Julai 2026 dan
tidak menyokong Responses API. Nota keluaran terdahulu mungkin masih menyebut
pemindahan tersebut.

Untuk membandingkan **ejen prompt Foundry**, **ejen terhos**, dan pilihan
**masa jalan Microsoft Copilot harness** mulakan dengan [gambaran keseluruhan jenis ejen dalam Pelajaran 02
jenis ejen](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
Harness ialah pilihan masa jalan untuk ejen prompt, bukannya jenis ejen yang berasingan;
ia masih dalam pratonton dan tidak disyorkan untuk beban kerja produksi.

## Pilih Laluan Pembelajaran Anda

Anda boleh mengikuti keseluruhan kursus mengikut urutan atau terus ke laluan berdasarkan perkara yang ingin
anda bina.

| Jika matlamat anda ialah... | Mulakan dengan | Kemudian pelajari |
|-----------------------|------------|------------|
| Memahami maksud ejen | 01, 02, 03 | 04, 05, 06 |
| Membina ejen yang menggunakan alat | 04 | 05, 07, 14 |
| Membina ejen berasaskan RAG | 05 | 04, 06, 12 |
| Mereka bentuk aliran kerja berbilang langkah | 07 | 08, 09, 14 |
| Memahami sistem berbilang ejen | 08 | 07, 09, 11 |
| Menyediakan ejen untuk produksi | 06, 10 | 12, 13, 16, 18 |
| Menggunakan dan menskalakan ejen di Foundry | 10, 16 | 06, 13, 18 |
| Membina ejen setempat / yang mengutamakan operasi luar talian | 17 | 04, 05, 11 |
| Meneroka protokol dan automasi pelayar | 11, 15 | 10, 18 |

Petua: jika anda baru mengenali ejen, jangan langkau Pelajaran 01-06. Pelajaran ini memberikan
istilah yang anda perlukan untuk bahagian kursus yang seterusnya.

## Panduan Mengikut Pelajaran

| Pelajaran | Perkara yang dipelajari | Cuba ini selepas pelajaran |
|--------|----------------|---------------------------|
| [01 - Pengenalan kepada Ejen AI](./01-intro-to-ai-agents/README.md) | Perkara yang membezakan ejen daripada chatbot asas. | Terangkan idea demo anda sebagai ejen, bukan sekadar aplikasi sembang. |
| [02 - Rangka Kerja Agentik](./02-explore-agentic-frameworks/README.md) | Cara rangka kerja membantu mengendalikan model, alat, keadaan dan aliran kerja, serta perbezaan antara jenis ejen Microsoft. | Pilih sama ada demo anda memerlukan ejen dalam proses, ejen prompt tersimpan, masa jalan harness pratonton atau ejen terhos. |
| [03 - Corak Reka Bentuk Agentik](./03-agentic-design-patterns/README.md) | Corak umum untuk mereka bentuk tingkah laku ejen. | Lakarkan perjalanan pengguna sebelum menulis kod. |
| [04 - Penggunaan Alat](./04-tool-use/README.md) | Cara ejen memanggil alat untuk mendapatkan data atau melakukan tindakan. | Tentukan satu alat yang diperlukan oleh ejen demo anda. |
| [05 - RAG Agentik](./05-agentic-rag/README.md) | Cara pengambilan maklumat menyokong jawapan ejen dengan dokumen atau data. | Tentukan sumber pengetahuan yang patut dicari oleh demo anda. |
| [06 - Ejen yang Boleh Dipercayai](./06-building-trustworthy-agents/README.md) | Cara menambahkan kawalan keselamatan, pengawasan dan tingkah laku yang lebih selamat. | Tambahkan satu peraturan tentang bila ejen patut bertanya kepada pengguna dahulu. |
| [07 - Reka Bentuk Perancangan](./07-planning-design/README.md) | Cara ejen memecahkan matlamat yang lebih besar kepada langkah-langkah yang lebih kecil. | Tulis rancangan tiga langkah untuk permintaan demo anda. |
| [08 - Reka Bentuk Berbilang Ejen](./08-multi-agent/README.md) | Cara kebergantungan berjujukan dan pengembangan serentak/aliran kerja pengumpulan hasil menyelaraskan ejen khusus. | Tentukan sama ada ejen boleh bekerja secara berdikari atau sama ada satu ejen perlu menerima output ejen lain. |
| [09 - Metakognisi](./09-metacognition/README.md) | Cara ejen boleh menyemak dan menambah baik output mereka sendiri. | Tambahkan semakan kendiri terakhir sebelum ejen menjawab. |
| [10 - Ejen AI dalam Produksi](./10-ai-agents-production/README.md) | Perkara yang berubah apabila ejen beralih daripada demo ke produksi. | Senaraikan perkara yang akan dipantau: kualiti, kos, kependaman dan kegagalan. |
| [11 - Protokol Agentik](./11-agentic-protocols/README.md) | Cara MCP, A2A dan NLWeb menghubungkan ejen kepada alat, data dan ejen lain. Contoh MCP menggunakan SDK Python 2.x semasa; aliran kerja buku nota berjalan dalam proses dan kebergantungan A2A jauh adalah pilihan. | Kenal pasti tempat protokol standard boleh memudahkan penyepaduan, dan bezakan kerjasama setempat daripada komunikasi A2A jauh. |
| [12 - Kejuruteraan Konteks](./12-context-engineering/README.md) | Cara memilih, meringkaskan, mengasingkan dan mengurus konteks. | Tentukan perkara yang patut dimasukkan dalam prompt dan perkara yang patut diketepikan. |
| [13 - Memori Ejen](./13-agent-memory/README.md) | Cara ejen menyimpan maklumat berguna merentasi interaksi. | Pilih satu keutamaan selamat yang boleh diingati oleh demo anda. |
| [14 - Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Blok binaan khusus rangka kerja untuk ejen dan aliran kerja, serta pengehosan ejen LangChain/dan LangGraph di Microsoft Foundry. | Petakan langkah demo anda kepada konsep rangka kerja. |
| [15 - Ejen Penggunaan Komputer](./15-browser-use/README.md) | Cara ejen berinteraksi dengan antara muka pelayar atau UI, termasuk contoh dunia sebenar seperti Microsoft Project Opal. | Pilih satu tugas pelayar yang masih memerlukan pengesahan pengguna. |
| [16 - Menggunakan Ejen Berskala](./16-deploying-scalable-agents/README.md) | Cara membawa ejen daripada prototaip kepada penggunaan produksi yang berskala dan boleh diperhatikan di Microsoft Foundry (ejen terhos, penghalaan model, caching, gerbang penilaian, ujian asap). | Senaraikan perkara produksi yang masih diperlukan oleh demo anda: pengehosan, penghalaan, kos dan penilaian. |
| [17 - Mencipta Ejen AI Setempat](./17-creating-local-ai-agents/README.md) | Cara membina ejen yang mengutamakan operasi setempat dan berjalan sepenuhnya pada mesin anda dengan Foundry Local dan Qwen (alat setempat, RAG setempat, MCP setempat). | Tentukan bahagian demo anda yang patut kekal sulit dan dijalankan secara setempat. |
| [18 - Melindungi Ejen AI](./18-securing-ai-agents/README.md) | Cara menjadikan tindakan ejen lebih mudah diaudit dan dikesan jika diusik. | Tentukan tindakan dalam demo anda yang patut direkodkan atau diberikan resit. |

## Mengesahkan Ejen yang Digunakan dengan Ujian Asap

Apabila anda menggunakan ejen (Pelajaran 16), satu **ujian asap** ialah semakan awal yang paling murah
untuk memastikan penggunaan itu benar-benar memberikan jawapan. Repositori ini menyediakan katalog sedia untuk dijalankan
di bawah [tests/](./tests/README.md) untuk ejen yang boleh digunakan dalam Pelajaran
01, 04, 05 dan 16, yang disambungkan kepada
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) GitHub
Action. Jalankannya daripada tab **Actions** selepas menggunakan ejen dalam pelajaran tersebut.
Ujian asap ialah gerbang pertama — penilaian luar talian dan dalam talian dalam (Pelajaran 10 dan 16)
memberitahu anda sejauh mana *baik* ejen itu.

## Idea Utama dalam Istilah Mesra Pemula

### Alat

Alat ialah sesuatu yang boleh dipanggil oleh ejen untuk melakukan kerja di luar model. Alat yang baik
mempunyai nama yang jelas, tugas yang khusus, input bertip, output yang boleh dijangka dan cara yang selamat
untuk gagal.

Untuk demo pembantu kursus, alatnya mungkin:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG dan Pengetahuan

RAG membantu ejen menjawab berdasarkan bahan sumber dan bukannya meneka. Dalam
kursus ini, bahan sumber itu boleh berupa README pelajaran, sampel kod atau sumber luaran
yang dipautkan daripada pelajaran.

Gunakan RAG apabila jawapan perlu disokong oleh dokumen, data atau fail projek
semasa.

### Perancangan

Perancangan berguna apabila permintaan mempunyai lebih daripada satu langkah. Pastikan rancangan ringkas dan
cukup jelas supaya pembangun atau pengguna boleh menyemaknya.

Untuk demo itu, rancangan mungkin seperti berikut:

1. Cari pelajaran yang berkaitan dengan penggunaan alat.
2. Ringkaskan pelajaran yang paling berkaitan.
3. Cadangkan satu tugasan latihan.

### Konteks

Konteks ialah perkara yang dilihat oleh model pada masa ini. Konteks yang terlalu sedikit boleh menyebabkan ejen
terlepas pandang butiran penting. Konteks yang terlalu banyak boleh menjadikan ejen lebih perlahan, lebih mahal,
atau lebih mudah keliru.

Kejuruteraan konteks yang baik bermaksud memilih maklumat yang sesuai untuk panggilan model
seterusnya.

### Memori

Memori ialah maklumat yang disimpan untuk digunakan kemudian. Jangan simpan semuanya. Simpan maklumat
hanya apabila maklumat itu berguna, selamat dan mudah dikemas kini atau dipadamkan.

Contohnya, mengingati "pelajar lebih suka contoh Python" mungkin berguna.
Mengingati data peribadi sensitif biasanya tidak diperlukan.

### Penilaian dan Kebolehcerapan

Penilaian bertanya: adakah agen melakukan perkara yang betul?

Kebolehcerapan bertanya: bolehkah kita melihat cara ia berlaku?

Untuk agen produksi, jejak panggilan model, panggilan alat, konteks yang diperoleh,
kependaman, kos, kegagalan dan maklum balas pengguna.

### Kepercayaan dan Keselamatan

Agen yang boleh dipercayai memerlukan lebih daripada prompt yang membantu. Gunakan alat dengan keistimewaan minimum,
kelulusan manusia untuk tindakan berimpak tinggi, penyamaran data apabila perlu, serta log atau
resit untuk tindakan yang perlu diaudit.

## Rutin Semakan 15 Minit

Gunakan rutin ini selepas setiap pelajaran:

1. **Ringkaskan pelajaran dalam satu ayat.**
2. **Namakan keupayaan agen yang baharu.** Contohnya: penggunaan alat, perolehan maklumat,
   perancangan, memori, kebolehcerapan atau keselamatan.
3. **Tambahkan ke dalam demo pembantu kursus.** Apakah yang berubah dalam demo sekarang?
4. **Kenal pasti risikonya.** Apakah yang boleh berlaku jika keupayaan ini disalahgunakan?
5. **Tulis satu soalan ujian.** Bagaimanakah anda akan menyemak sama ada agen berkelakuan dengan baik?

## Semakan Kendiri Pantas

Sebelum meneruskan, cuba jawab soalan-soalan ini:

1. Apakah yang boleh dilakukan oleh agen sendiri, tetapi tidak boleh dilakukan oleh chatbot biasa?
2. Alat apakah yang diperlukan oleh agen anda terlebih dahulu, dan mengapa?
3. Sumber pengetahuan apakah yang patut dijadikan asas bagi jawapan agen?
4. Konteks apakah yang patut disertakan dalam panggilan model seterusnya?
5. Apakah yang patut diingati oleh agen, dan apakah yang patut dielakkan daripada disimpan?
6. Bilakah agen patut meminta kelulusan manusia?
7. Log, jejak atau resit apakah yang dapat membantu anda menyahpepijat atau mengaudit agen itu kemudian?

## Latihan Projek Akhir yang Dicadangkan

Pada akhir kursus, bina agen kecil yang membantu pelajar menavigasi
repositori ini.

Versi minimum:

- Terima topik daripada pengguna.
- Cari pelajaran yang paling berkaitan.
- Ringkaskan perkara yang perlu dibaca terlebih dahulu.
- Cadangkan satu tugasan latihan amali.
- Tunjukkan fail pelajaran atau pautan yang digunakan.

Versi lanjutan:

- Ingat bahasa pengaturcaraan pilihan pelajar.
- Gunakan pelan ringkas sebelum menjawab.
- Tambahkan langkah semakan kendiri sebelum jawapan akhir.
- Log panggilan alat dan sumber yang diperoleh.
- Minta pengesahan sebelum membuka tugas automasi pelayar atau UI.

Ini memberikan anda cara yang kecil tetapi realistik untuk berlatih menggunakan alat, RAG, perancangan,
konteks, memori, kebolehcerapan dan kepercayaan dalam satu projek.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->