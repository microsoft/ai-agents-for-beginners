# Ejen AI dalam Pengeluaran: Kebolehcerapan & Penilaian

[![Ejen AI dalam Pengeluaran](../../../translated_images/ms/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Apabila ejen AI beralih daripada prototaip eksperimen kepada aplikasi dunia sebenar, keupayaan untuk memahami tingkah laku mereka, memantau prestasi mereka dan menilai output mereka secara sistematik menjadi penting.

## Matlamat Pembelajaran

Selepas melengkapkan pelajaran ini, anda akan tahu cara/memahami:
- Konsep teras kebolehcerapan dan penilaian ejen
- Teknik untuk meningkatkan prestasi, kos dan keberkesanan ejen
- Perkara yang perlu dinilai dan cara menilai ejen AI anda secara sistematik
- Cara mengawal kos apabila menggunakan ejen AI dalam pengeluaran
- Cara menginstrumentasikan ejen yang dibina dengan Microsoft Agent Framework

Matlamatnya adalah untuk memberikan pengetahuan yang membolehkan anda mengubah ejen “kotak hitam” menjadi sistem yang telus, boleh diurus dan boleh diharap.

_**Nota:** Penting untuk menggunakan Ejen AI yang selamat dan boleh dipercayai. Lihat juga pelajaran [Membina Ejen AI yang Boleh Dipercayai](../06-building-trustworthy-agents/README.md) ini._

## Jejak dan Rentang

Alat kebolehcerapan seperti [Langfuse](https://langfuse.com/) atau [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) biasanya mewakili pelaksanaan ejen sebagai jejak dan rentang.

- **Jejak** mewakili tugas ejen yang lengkap dari mula hingga selesai (seperti mengendalikan pertanyaan pengguna).
- **Rentang** ialah langkah individu dalam jejak (seperti memanggil model bahasa atau mendapatkan data).

![Pepohon jejak dalam Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Tanpa kebolehcerapan, ejen AI boleh terasa seperti “kotak hitam” — keadaan dalaman dan penaakulannya tidak jelas, lalu menyukarkan diagnosis masalah atau pengoptimuman prestasi. Dengan kebolehcerapan, ejen menjadi “kotak kaca” yang telus, sesuatu yang penting untuk membina kepercayaan dan memastikan ejen beroperasi seperti yang dimaksudkan. 

## Sebab Kebolehcerapan Penting dalam Persekitaran Pengeluaran

Peralihan ejen AI ke persekitaran pengeluaran memperkenalkan serangkaian cabaran dan keperluan baharu. Kebolehcerapan bukan lagi sekadar “tambahan yang baik”, sebaliknya keupayaan yang kritikal:

*   **Penyahpepijatan dan Analisis Punca**: Apabila ejen gagal atau menghasilkan output yang tidak dijangka, alat kebolehcerapan menyediakan jejak yang diperlukan untuk mengenal pasti punca ralat. Hal ini amat penting bagi ejen kompleks yang mungkin melibatkan berbilang panggilan LLM, interaksi alat dan logik bersyarat.
*   **Pengurusan Kependaman dan Kos**: Ejen AI sering bergantung pada LLM dan API luaran lain yang dicaj berdasarkan token atau setiap panggilan. Kebolehcerapan membolehkan panggilan ini dijejak dengan tepat, sekali gus membantu mengenal pasti operasi yang terlalu lambat atau mahal. Ini membolehkan pasukan mengoptimumkan gesaan, memilih model yang lebih cekap atau mereka bentuk semula aliran kerja untuk mengurus kos operasi dan memastikan pengalaman pengguna yang baik.
*   **Kepercayaan, Keselamatan dan Pematuhan**: Dalam banyak aplikasi, penting untuk memastikan ejen berkelakuan dengan selamat dan beretika. Kebolehcerapan menyediakan jejak audit bagi tindakan dan keputusan ejen. Jejak ini boleh digunakan untuk mengesan dan mengurangkan masalah seperti suntikan gesaan, penjanaan kandungan berbahaya atau pengendalian maklumat pengenalan peribadi yang salah (PII). Contohnya, anda boleh menyemak jejak untuk memahami sebab ejen memberikan respons tertentu atau menggunakan alat tertentu.
*   **Gelung Penambahbaikan Berterusan**: Data kebolehcerapan ialah asas proses pembangunan berulang. Dengan memantau prestasi ejen dalam dunia sebenar, pasukan dapat mengenal pasti ruang untuk penambahbaikan, mengumpulkan data untuk penalaan halus model dan mengesahkan kesan perubahan. Ini mewujudkan gelung maklum balas yang menggunakan dapatan pengeluaran daripada penilaian dalam talian untuk memaklumkan eksperimen dan penambahbaikan luar talian, lalu meningkatkan prestasi ejen secara beransur-ansur.

## Metrik Utama untuk Dijejak

Untuk memantau dan memahami tingkah laku ejen, pelbagai metrik dan isyarat perlu dijejak. Metrik khusus mungkin berbeza bergantung pada tujuan ejen, tetapi sesetengahnya penting secara universal.

Berikut ialah antara metrik paling lazim yang dipantau oleh alat kebolehcerapan:

**Kependaman:** Seberapa pantaskah ejen memberikan respons? Masa menunggu yang lama menjejaskan pengalaman pengguna. Anda patut mengukur kependaman bagi tugas dan langkah individu dengan menjejak pelaksanaan ejen. Contohnya, ejen yang mengambil masa 20 saat untuk semua panggilan model boleh dipercepat dengan menggunakan model yang lebih pantas atau menjalankan panggilan model secara selari.

**Kos:** Berapakah kos bagi setiap pelaksanaan ejen? Ejen AI bergantung pada panggilan LLM yang dicaj berdasarkan token atau API luaran. Penggunaan alat yang kerap atau berbilang gesaan boleh meningkatkan kos dengan cepat. Contohnya, jika ejen memanggil LLM lima kali untuk peningkatan kualiti yang sedikit, anda perlu menilai sama ada kos itu berbaloi atau sama ada bilangan panggilan boleh dikurangkan atau model yang lebih murah boleh digunakan. Pemantauan masa nyata juga boleh membantu mengenal pasti lonjakan yang tidak dijangka (contohnya, pepijat yang menyebabkan gelung API berlebihan).

**Ralat Permintaan:** Berapa banyakkah permintaan yang gagal diproses oleh ejen? Ini boleh merangkumi ralat API atau panggilan alat yang gagal. Untuk menjadikan ejen anda lebih teguh terhadap masalah ini dalam pengeluaran, anda boleh menyediakan pilihan sandaran atau percubaan semula. Contohnya, jika penyedia LLM A tergendala, anda beralih kepada penyedia LLM B sebagai sandaran.

**Maklum Balas Pengguna:** Penilaian langsung daripada pengguna memberikan cerapan yang bernilai. Ini boleh merangkumi penarafan eksplisit (👍 suka/👎 tidak suka, ⭐ 1–5 bintang) atau komen bertulis. Maklum balas negatif yang konsisten patut diberi perhatian kerana ini menandakan ejen tidak berfungsi seperti yang dijangkakan. 

**Maklum Balas Pengguna Tidak Langsung:** Tingkah laku pengguna memberikan maklum balas tidak langsung walaupun tanpa penarafan eksplisit. Ini boleh merangkumi penggubalan semula soalan dengan segera, pertanyaan berulang atau klik pada butang cuba semula. Contohnya, jika anda melihat pengguna berulang kali bertanya soalan yang sama, ini menandakan ejen tidak berfungsi seperti yang dijangkakan.

**Ketepatan:** Berapa kerapkah ejen menghasilkan output yang betul atau diingini? Takrif ketepatan berbeza-beza (contohnya, ketepatan penyelesaian masalah, ketepatan mendapatkan maklumat, kepuasan pengguna). Langkah pertama ialah menentukan rupa kejayaan bagi ejen anda. Anda boleh menjejak ketepatan melalui semakan automatik, skor penilaian atau label penyelesaian tugas. Contohnya, menandakan jejak sebagai “berjaya” atau “gagal”. 

**Metrik Penilaian Automatik:** Anda juga boleh menyediakan penilaian automatik. Contohnya, anda boleh menggunakan LLM untuk memberikan skor kepada output ejen, misalnya sama ada output itu berguna, tepat atau sebaliknya. Terdapat juga beberapa pustaka sumber terbuka yang membantu memberikan skor bagi pelbagai aspek ejen. Contohnya, [RAGAS](https://docs.ragas.io/) untuk ejen RAG atau [LLM Guard](https://github.com/protectai/llm-guard) untuk mengesan bahasa berbahaya atau suntikan gesaan. 

Dalam amalan, gabungan metrik ini memberikan liputan terbaik tentang keadaan ejen AI. Dalam bab ini [buku nota contoh](./code_samples/10-expense_claim-demo.ipynb), kami akan menunjukkan rupa metrik ini dalam contoh sebenar, tetapi terlebih dahulu, kita akan mempelajari rupa aliran kerja penilaian yang lazim.

## Instrumentasikan Ejen Anda

Untuk mengumpulkan data penjejakan, anda perlu menginstrumentasikan kod anda. Matlamatnya adalah untuk menginstrumentasikan kod ejen supaya mengeluarkan jejak dan metrik yang boleh ditangkap, diproses dan dipaparkan secara visual oleh platform kebolehcerapan.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) telah muncul sebagai piawaian industri untuk kebolehcerapan LLM. Ia menyediakan set API, SDK dan alat untuk menjana, mengumpulkan dan mengeksport data telemetri. 

Terdapat banyak pustaka instrumentasi yang membalut rangka kerja ejen sedia ada dan memudahkan pengeksportan rentang OpenTelemetry ke alat kebolehcerapan. Microsoft Agent Framework disepadukan secara natif dengan OpenTelemetry. Berikut ialah contoh instrumentasi ejen MAF:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Buku [nota contoh](./code_samples/10-expense_claim-demo.ipynb) dalam bab ini akan menunjukkan cara menginstrumentasikan ejen MAF anda.

**Penciptaan Rentang Manual:** Walaupun pustaka instrumentasi menyediakan asas yang baik, kadangkala maklumat yang lebih terperinci atau tersuai diperlukan. Anda boleh mencipta rentang secara manual untuk menambah logik aplikasi tersuai. Lebih penting lagi, rentang ini boleh memperkaya rentang yang dicipta secara automatik atau manual dengan atribut tersuai (juga dikenali sebagai tag atau metadata). Atribut ini boleh merangkumi data khusus perniagaan, pengiraan perantaraan atau sebarang konteks yang mungkin berguna untuk penyahpepijatan atau analisis, seperti `user_id`, `session_id`, atau `model_version`.

Contoh penciptaan jejak dan rentang secara manual dengan [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Penilaian Ejen

Kebolehcerapan memberikan kita metrik, tetapi penilaian ialah proses menganalisis data tersebut (dan menjalankan ujian) untuk menentukan sejauh mana prestasi ejen AI dan cara menambah baiknya. Dalam erti kata lain, setelah anda mempunyai jejak dan metrik tersebut, bagaimana anda menggunakannya untuk menilai ejen dan membuat keputusan? 

Penilaian berkala penting kerana ejen AI sering bersifat tidak deterministik dan boleh berubah (melalui kemas kini atau perubahan tingkah laku model) – tanpa penilaian, anda tidak akan tahu sama ada “ejen pintar” anda benar-benar menjalankan tugas dengan baik atau prestasinya telah merosot.

Terdapat dua kategori penilaian untuk ejen AI: **penilaian dalam talian** dan **penilaian luar talian**. Kedua-duanya bernilai dan saling melengkapi. Biasanya kita bermula dengan penilaian luar talian, kerana ini ialah langkah minimum yang diperlukan sebelum menggunakan mana-mana ejen.

### Penilaian Luar Talian

![Item set data dalam Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Ini melibatkan penilaian ejen dalam persekitaran terkawal, biasanya menggunakan set data ujian dan bukannya pertanyaan pengguna langsung. Anda menggunakan set data terpilih yang output jangkaan atau tingkah laku betulnya diketahui, kemudian menjalankan ejen anda menggunakan set data tersebut. 

Contohnya, jika anda membina ejen untuk menyelesaikan soalan matematik berbentuk cerita, anda mungkin mempunyai [set data ujian](https://huggingface.co/datasets/openai/gsm8k) yang mengandungi 100 soalan dengan jawapan yang diketahui. Penilaian luar talian sering dilakukan semasa pembangunan (dan boleh menjadi sebahagian daripada/saluran paip CI/CD) untuk menyemak penambahbaikan atau mencegah kemerosotan prestasi. Manfaatnya ialah penilaian ini **boleh diulang dan memberikan metrik ketepatan yang jelas kerana anda mempunyai data asas yang benar**. Anda juga boleh mensimulasikan pertanyaan pengguna dan mengukur respons ejen berbanding jawapan ideal atau menggunakan metrik automatik seperti yang diterangkan di atas. 

Cabaran utama penilaian luar talian ialah memastikan set data ujian anda menyeluruh dan kekal relevan – ejen mungkin menunjukkan prestasi baik pada set ujian tetap tetapi menemui pertanyaan yang sangat berbeza dalam pengeluaran. Oleh itu, anda patut mengemas kini set ujian dengan kes pinggiran dan contoh baharu yang mencerminkan senario dunia sebenar. Gabungan kes “ujian pantas” yang kecil dan set penilaian yang lebih besar berguna: set kecil untuk semakan pantas dan set lebih besar untuk metrik prestasi yang lebih menyeluruh.

### Penilaian Dalam Talian 

![Gambaran keseluruhan metrik kebolehcerapan](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

Ini merujuk kepada penilaian ejen dalam persekitaran langsung dunia sebenar, iaitu semasa penggunaan sebenar dalam pengeluaran. Penilaian dalam talian melibatkan pemantauan prestasi ejen dalam interaksi pengguna sebenar dan analisis hasil secara berterusan. 

Contohnya, anda mungkin menjejak kadar kejayaan, skor kepuasan pengguna atau metrik lain pada trafik langsung. Kelebihan penilaian dalam talian ialah penilaian ini **menangkap perkara yang mungkin tidak anda jangkakan dalam persekitaran makmal** – anda boleh memerhatikan hanyutan model dari semasa ke semasa (jika keberkesanan ejen merosot apabila corak input berubah) serta mengesan pertanyaan atau situasi tidak dijangka yang tiada dalam data ujian anda. Penilaian ini memberikan gambaran sebenar tentang tingkah laku ejen di dunia nyata. 

Penilaian dalam talian selalunya melibatkan pengumpulan maklum balas pengguna secara tersirat dan eksplisit, seperti yang dibincangkan, dan mungkin menjalankan ujian bayangan atau ujian/A/B (yang menjalankan versi baharu ejen secara selari untuk membandingkannya dengan versi lama). Cabarannya ialah mendapatkan label atau skor yang boleh dipercayai bagi interaksi langsung mungkin sukar – anda mungkin bergantung pada maklum balas pengguna atau metrik hiliran (seperti sama ada pengguna mengklik hasil). 

### Menggabungkan Kedua-duanya

Penilaian dalam talian dan luar talian tidak saling mengecualikan; kedua-duanya sangat saling melengkapi. Cerapan daripada pemantauan dalam talian (contohnya, jenis pertanyaan pengguna baharu yang sukar dikendalikan oleh ejen) boleh digunakan untuk menambah baik dan memperluas set data ujian luar talian. Sebaliknya, ejen yang berprestasi baik dalam ujian luar talian boleh digunakan dengan lebih yakin dan dipantau dalam talian. 

Malah, banyak pasukan mengamalkan satu kitaran: 

_nilai di luar talian -> gunakan -> pantau dalam talian -> kumpulkan kes kegagalan baharu -> tambahkan pada set data luar talian -> perhalus ejen -> ulang_.

## Isu Lazim

Semasa menggunakan ejen AI dalam pengeluaran, anda mungkin menghadapi pelbagai cabaran. Berikut ialah beberapa isu lazim dan penyelesaian yang berpotensi:

| **Isu**    | **Penyelesaian Berpotensi**   |
| ------------- | ------------------ |
| Ejen AI tidak melaksanakan tugas secara konsisten | - Perhalus gesaan yang diberikan kepada Ejen AI; jelaskan objektif dengan terang.<br>- Kenal pasti cara membahagikan tugas kepada subtugas dan mengendalikannya menggunakan berbilang ejen dapat membantu. |
| Ejen AI terperangkap dalam gelung berterusan  | - Pastikan syarat dan ketentuan penamatan dinyatakan dengan jelas supaya Ejen tahu bila proses perlu dihentikan.<br>- Untuk tugas kompleks yang memerlukan penaakulan dan perancangan, gunakan model lebih besar yang dikhususkan untuk tugas penaakulan. |
| Panggilan alat Ejen AI tidak berfungsi dengan baik   | - Uji dan sahkan output alat di luar sistem ejen.<br>- Perhalus parameter, gesaan dan penamaan alat yang ditakrifkan.  |
| Sistem berbilang ejen tidak berfungsi secara konsisten | - Perhalus gesaan yang diberikan kepada setiap ejen untuk memastikan gesaan tersebut khusus dan berbeza antara satu sama lain.<br>- Bina sistem hierarki menggunakan ejen “penghalaan” atau pengawal untuk menentukan ejen yang sesuai. |

Kebanyakan isu ini dapat dikenal pasti dengan lebih berkesan apabila kebolehcerapan tersedia. Jejak dan metrik yang dibincangkan sebelum ini membantu menentukan dengan tepat lokasi masalah dalam aliran kerja ejen, sekali gus menjadikan penyahpepijatan dan pengoptimuman jauh lebih cekap.

## Pengurusan Kos

Berikut ialah beberapa strategi untuk mengurus kos penggunaan ejen AI dalam pengeluaran:

**Menggunakan Model yang Lebih Kecil:** Model Bahasa Kecil (SLM) boleh berprestasi baik dalam kes penggunaan agenik tertentu dan mengurangkan kos dengan ketara. Seperti yang dinyatakan sebelum ini, membina sistem penilaian untuk menentukan dan membandingkan prestasi dengan model yang lebih besar ialah cara terbaik untuk memahami sejauh mana prestasi SLM bagi kes penggunaan anda. Pertimbangkan untuk menggunakan SLM bagi tugas yang lebih mudah seperti pengelasan niat atau pengekstrakan parameter, sambil menggunakan model yang lebih besar untuk penaakulan yang kompleks.

**Menggunakan Model Penghala:** Strategi yang serupa ialah menggunakan pelbagai model dengan saiz yang berbeza. Anda boleh menggunakan LLM/SLM atau fungsi tanpa pelayan untuk menghalakan permintaan berdasarkan kerumitan kepada model yang paling sesuai. Ini juga akan membantu mengurangkan kos sambil memastikan prestasi bagi tugas yang betul. Contohnya, halakan pertanyaan mudah kepada model yang lebih kecil dan pantas, dan gunakan model besar yang mahal hanya untuk tugas penaakulan yang kompleks.

**Respons Caching:** Mengenal pasti permintaan dan tugas yang lazim serta memberikan respons sebelum permintaan tersebut melalui sistem agenik anda ialah cara yang baik untuk mengurangkan jumlah permintaan serupa. Anda juga boleh melaksanakan aliran untuk mengenal pasti keserupaan sesuatu permintaan dengan permintaan yang dicache menggunakan model AI yang lebih asas. Strategi ini boleh mengurangkan kos dengan ketara bagi soalan lazim atau aliran kerja umum.

## Mari lihat cara ini berfungsi dalam amalan

Untuk menjalankan [buku nota penilaian Foundry](./code_samples/10-python-agent-framework.ipynb), lengkapkan [persediaan kursus](../00-course-setup/README.md#verify-your-setup). Penilainya menggunakan penggunaan model yang sama dan tidak memerlukan perkhidmatan telemetri luaran.

Dalam [buku nota contoh untuk bahagian ini](./code_samples/10-expense_claim-demo.ipynb), kita akan melihat contoh cara menggunakan alat kebolehcerapan untuk memantau dan menilai ejen kita.


### Ada Lagi Soalan tentang Ejen AI dalam Pengeluaran?

Sertai [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) untuk bertemu pelajar lain, menghadiri waktu konsultasi dan mendapatkan jawapan bagi soalan anda tentang Ejen AI.

## Bersedia untuk melancarkan?

Kini anda tahu cara memerhatikan ejen menggunakan jejak, rentang dan metrik, serta cara menilainya secara luar talian dan dalam talian. Idea ini saling melengkapi dalam pelajaran seterusnya, termasuk Pelajaran 16 tentang penggunaan pada skala besar. Untuk kursus berasingan yang menyeluruh dari hujung ke hujung dan menghimpunkan amalan pengeluaran pada satu ejen, terokai:

**[Membina Ejen AI dari Sifar hingga Pengeluaran](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** direka untuk diikuti mengikut turutan dengan menggunakan satu contoh: ejen **Onboarding Pembangun**. Kursus ini membimbing ejen tersebut melalui seluruh kitar hayatnya:

- **Reka bentuk**, kemudian **bina** dengan Microsoft Agent Framework.
- **Nilai** dalam Microsoft Foundry, dengan menerapkan idea penilaian luar talian dan dalam talian daripada pelajaran ini.
- **Gunakan** sebagai ejen terhos dan sediakannya untuk pengeluaran: tadbir urus, memori, set alat melalui MCP dan A2A.

Walaupun kursus ini memperkenalkan konsep pengeluaran dalam beberapa pelajaran, Zero To Production menghimpunkan semuanya dalam perjalanan hujung ke hujung dengan satu ejen.

## Pelajaran Sebelumnya

[Corak Reka Bentuk Metakognisi](../09-metacognition/README.md)

## Pelajaran Seterusnya

[Protokol Agenik](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->