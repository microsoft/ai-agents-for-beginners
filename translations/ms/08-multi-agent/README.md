[![Reka Bentuk Berbilang Ejen](../../../translated_images/ms/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Klik imej di atas untuk menonton video pelajaran ini)_

# Corak reka bentuk berbilang ejen

Sebaik sahaja anda mula mengusahakan projek yang melibatkan berbilang ejen, anda perlu mempertimbangkan corak reka bentuk berbilang ejen. Namun, mungkin tidak jelas dengan serta-merta bila perlu beralih kepada berbilang ejen dan apakah kelebihannya.

## Pengenalan

Buku nota [berbilang ejen](./code_samples/08-python-agent-framework.ipynb) menggunakan satu pelaksanaan Foundry untuk semua ejen. Lengkapkan [persediaan kursus](../00-course-setup/README.md#verify-your-setup); sambungan Bing tidak diperlukan untuk buku nota ini.

Dalam pelajaran ini, kita akan menjawab soalan-soalan berikut:

- Apakah senario yang sesuai untuk penggunaan berbilang ejen?
- Apakah kelebihan menggunakan berbilang ejen berbanding hanya satu ejen yang melakukan pelbagai tugas?
- Apakah blok binaan untuk melaksanakan corak reka bentuk berbilang ejen?
- Bagaimanakah kita dapat melihat interaksi antara berbilang ejen?

## Matlamat Pembelajaran

Selepas pelajaran ini, anda sepatutnya dapat:

- Mengenal pasti senario yang sesuai untuk penggunaan berbilang ejen
- Mengenali kelebihan penggunaan berbilang ejen berbanding satu ejen.
- Memahami blok binaan untuk melaksanakan corak reka bentuk berbilang ejen.

Apakah gambaran yang lebih besar?

*Berbilang ejen ialah corak reka bentuk yang membolehkan beberapa ejen bekerjasama untuk mencapai matlamat bersama*.

Corak ini digunakan secara meluas dalam pelbagai bidang, termasuk robotik, sistem autonomi dan pengkomputeran teragih.

## Senario yang Sesuai untuk Berbilang Ejen

Jadi, apakah senario yang sesuai untuk penggunaan berbilang ejen? Terdapat banyak senario yang mendapat manfaat daripada penggunaan beberapa ejen, terutamanya dalam kes berikut:

- **Beban kerja yang besar**: Beban kerja yang besar boleh dibahagikan kepada tugasan yang lebih kecil dan diberikan kepada ejen yang berbeza, membolehkan pemprosesan selari dan penyiapan yang lebih pantas. Contohnya ialah tugasan pemprosesan data yang besar.
- **Tugasan yang kompleks**: Tugasan yang kompleks, seperti beban kerja yang besar, boleh dipecahkan kepada subtugasan yang lebih kecil dan diberikan kepada ejen yang berbeza, dengan setiap ejen mengkhusus dalam aspek tugasan tertentu. Contoh yang baik ialah kenderaan autonomi, yang menggunakan ejen berbeza untuk mengurus navigasi, pengesanan halangan dan komunikasi dengan kenderaan lain.
- **Kepakaran yang pelbagai**: Ejen yang berbeza boleh mempunyai kepakaran yang pelbagai, membolehkan mereka mengendalikan aspek tugasan yang berlainan dengan lebih berkesan berbanding satu ejen sahaja. Contoh yang baik ialah bidang penjagaan kesihatan, yang menggunakan ejen untuk mengurus diagnosis, pelan rawatan dan pemantauan pesakit.

## Kelebihan Menggunakan Berbilang Ejen Berbanding Satu Ejen

Sistem dengan satu ejen mungkin berfungsi dengan baik untuk tugasan mudah, tetapi bagi tugasan yang lebih kompleks, penggunaan beberapa ejen boleh memberikan beberapa kelebihan:

- **Pengkhususan**: Setiap ejen boleh dikhususkan untuk tugasan tertentu. Jika satu ejen tidak mempunyai pengkhususan, ia mungkin boleh melakukan segala-galanya tetapi keliru tentang perkara yang perlu dilakukan apabila berdepan dengan tugasan yang kompleks. Contohnya, ejen itu mungkin akhirnya melakukan tugasan yang sebenarnya tidak paling sesuai untuknya.
- **Kebolehskalaan**: Sistem lebih mudah diskalakan dengan menambah ejen berbanding membebankan satu ejen sahaja.
- **Toleransi Ralat**: Jika satu ejen gagal, ejen lain boleh terus berfungsi, sekali gus memastikan kebolehpercayaan sistem.

Mari kita lihat contoh tempahan perjalanan untuk pengguna. Sistem dengan satu ejen perlu mengendalikan semua aspek proses tempahan perjalanan, daripada mencari penerbangan hinggalah menempah hotel dan kereta sewa. Untuk melaksanakan semua ini dengan satu ejen, ejen tersebut perlu mempunyai alat untuk mengendalikan setiap tugasan. Hal ini boleh menghasilkan sistem yang kompleks dan monolitik, yang sukar diselenggara dan diskalakan. Sebaliknya, sistem berbilang ejen boleh mempunyai ejen berbeza yang dikhususkan untuk mencari penerbangan, menempah hotel dan menempah kereta sewa. Ini menjadikan sistem lebih modular, lebih mudah diselenggara dan lebih mudah diskalakan.

Bandingkan keadaan ini dengan agensi pelancongan yang dikendalikan sebagai kedai keluarga kecil berbanding agensi pelancongan yang dikendalikan sebagai francais. Kedai keluarga kecil itu akan mempunyai satu ejen yang mengendalikan semua aspek proses tempahan perjalanan, manakala francais mempunyai ejen berbeza yang mengendalikan aspek proses tempahan yang berlainan.

## Blok Binaan untuk Melaksanakan Corak Reka Bentuk Berbilang Ejen

Sebelum melaksanakan corak reka bentuk berbilang ejen, anda perlu memahami blok binaan yang membentuk corak ini.

Mari kita jadikan perkara ini lebih konkrit dengan melihat semula contoh tempahan perjalanan untuk pengguna. Dalam kes ini, blok binaannya termasuk:

- **Komunikasi Ejen**: Ejen yang mencari penerbangan, menempah hotel dan menempah kereta sewa perlu berkomunikasi dan berkongsi maklumat tentang keutamaan serta kekangan pengguna. Anda perlu menentukan protokol dan kaedah komunikasi ini. Secara konkrit, ini bermakna ejen yang mencari penerbangan perlu berkomunikasi dengan ejen yang menempah hotel untuk memastikan hotel ditempah pada tarikh yang sama dengan penerbangan. Ini bermakna ejen perlu berkongsi maklumat tentang tarikh perjalanan pengguna, jadi anda perlu menentukan *ejen yang berkongsi maklumat dan cara mereka berkongsi maklumat*.
- **Mekanisme Penyelarasan**: Ejen perlu menyelaraskan tindakan mereka untuk memastikan keutamaan dan kekangan pengguna dipenuhi. Pengguna mungkin mengutamakan hotel yang berdekatan dengan lapangan terbang, manakala kekangannya mungkin kereta sewa hanya tersedia di lapangan terbang. Ini bermakna ejen yang menempah hotel perlu menyelaraskan tindakannya dengan ejen yang menempah kereta sewa untuk memastikan keutamaan dan kekangan pengguna dipenuhi. Ini bermakna anda perlu menentukan *cara ejen menyelaraskan tindakan mereka*.
- **Seni Bina Ejen**: Ejen perlu mempunyai struktur dalaman untuk membuat keputusan dan belajar daripada interaksi mereka dengan pengguna. Ini bermakna ejen yang mencari penerbangan perlu mempunyai struktur dalaman untuk membuat keputusan tentang penerbangan yang hendak disyorkan kepada pengguna. Ini bermakna anda perlu menentukan *cara ejen membuat keputusan dan belajar daripada interaksi mereka dengan pengguna*. Contoh cara ejen belajar dan bertambah baik termasuk penggunaan model pembelajaran mesin oleh ejen pencari penerbangan untuk mengesyorkan penerbangan kepada pengguna berdasarkan keutamaan terdahulu mereka.
- **Keterlihatan Interaksi Berbilang Ejen**: Anda perlu dapat melihat interaksi antara berbilang ejen. Ini bermakna anda memerlukan alat dan teknik untuk menjejak aktiviti dan interaksi ejen. Ini boleh dilakukan menggunakan alat pengelogan dan pemantauan, alat visualisasi serta metrik prestasi.
- **Corak Berbilang Ejen**: Terdapat pelbagai corak untuk melaksanakan sistem berbilang ejen, seperti seni bina berpusat, teragih dan hibrid. Anda perlu memilih corak yang paling sesuai dengan kes penggunaan anda.
- **Penglibatan manusia**: Dalam kebanyakan kes, manusia akan terlibat dalam proses dan anda perlu mengarahkan ejen bila perlu meminta campur tangan manusia. Contohnya, pengguna mungkin meminta hotel atau penerbangan tertentu yang tidak disyorkan oleh ejen, atau meminta pengesahan sebelum penerbangan atau hotel ditempah.

## Keterlihatan Interaksi Berbilang Ejen

Penting untuk anda dapat melihat interaksi antara berbilang ejen. Keterlihatan ini penting untuk menyahpepijat, mengoptimumkan dan memastikan keberkesanan keseluruhan sistem. Untuk mencapainya, anda memerlukan alat dan teknik untuk menjejak aktiviti dan interaksi ejen. Ini boleh dilakukan menggunakan alat pengelogan dan pemantauan, alat visualisasi serta metrik prestasi.

Contohnya, untuk tempahan perjalanan bagi pengguna, anda boleh menyediakan papan pemuka yang memaparkan status setiap ejen, keutamaan dan kekangan pengguna serta interaksi antara ejen. Papan pemuka ini boleh memaparkan tarikh perjalanan pengguna, penerbangan yang disyorkan oleh ejen penerbangan, hotel yang disyorkan oleh ejen hotel dan kereta sewa yang disyorkan oleh ejen kereta sewa. Ini memberikan gambaran yang jelas tentang interaksi antara ejen dan sama ada keutamaan serta kekangan pengguna dipenuhi.

Mari kita teliti setiap aspek ini dengan lebih terperinci.

- **Alat Pengelogan dan Pemantauan**: Anda perlu merekodkan setiap tindakan yang diambil oleh ejen. Entri log boleh menyimpan maklumat tentang ejen yang mengambil tindakan, tindakan yang diambil, masa tindakan itu dilakukan dan hasilnya. Maklumat ini kemudiannya boleh digunakan untuk menyahpepijat, mengoptimumkan dan banyak lagi.

- **Alat Visualisasi**: Alat visualisasi boleh membantu anda melihat interaksi antara ejen dengan cara yang lebih intuitif. Contohnya, anda boleh menggunakan graf yang menunjukkan aliran maklumat antara ejen. Ini boleh membantu anda mengenal pasti kesesakan, ketidakcekapan dan masalah lain dalam sistem.

- **Metrik Prestasi**: Metrik prestasi boleh membantu anda menjejak keberkesanan sistem berbilang ejen. Contohnya, anda boleh menjejak masa yang diambil untuk menyelesaikan tugasan, bilangan tugasan yang diselesaikan bagi setiap unit masa dan ketepatan cadangan yang dibuat oleh ejen. Maklumat ini boleh membantu anda mengenal pasti ruang untuk penambahbaikan dan mengoptimumkan sistem.

## Corak Berbilang Ejen

Mari kita teliti beberapa corak konkrit yang boleh digunakan untuk mencipta aplikasi berbilang ejen. Berikut ialah beberapa corak menarik yang wajar dipertimbangkan:

### Sembang kumpulan

Corak ini berguna apabila anda ingin mencipta aplikasi sembang kumpulan yang membolehkan beberapa ejen berkomunikasi antara satu sama lain. Kes penggunaan lazim bagi corak ini termasuk kerjasama pasukan, sokongan pelanggan dan rangkaian sosial.

Dalam corak ini, setiap ejen mewakili seorang pengguna dalam sembang kumpulan, dan mesej dihantar antara ejen menggunakan protokol pemesejan. Ejen boleh menghantar mesej kepada sembang kumpulan, menerima mesej daripadanya dan membalas mesej daripada ejen lain.

Corak ini boleh dilaksanakan menggunakan seni bina berpusat, yang menghalakan semua mesej melalui pelayan pusat, atau seni bina teragih, yang membolehkan mesej dihantar secara langsung.

![Sembang kumpulan](../../../translated_images/ms/multi-agent-group-chat.ec10f4cde556babd.webp)

### Penyerahan tugas

Corak ini berguna apabila anda ingin mencipta aplikasi yang membolehkan beberapa ejen menyerahkan tugasan antara satu sama lain.

Kes penggunaan lazim bagi corak ini termasuk sokongan pelanggan, pengurusan tugasan dan pengautomatan aliran kerja.

Dalam corak ini, setiap ejen mewakili tugasan atau langkah dalam aliran kerja, dan ejen boleh menyerahkan tugasan kepada ejen lain berdasarkan peraturan yang telah ditetapkan.

![Serahan tugas](../../../translated_images/ms/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Penapisan kolaboratif

Corak ini berguna apabila anda ingin mencipta aplikasi yang membolehkan beberapa ejen bekerjasama untuk memberikan cadangan kepada pengguna.

Kerjasama antara beberapa ejen berguna kerana setiap ejen boleh mempunyai kepakaran yang berbeza dan menyumbang kepada proses pemberian cadangan dengan cara yang berlainan.

Mari kita lihat contoh pengguna yang mahukan cadangan tentang saham terbaik untuk dibeli di pasaran saham.

- **Pakar industri**:. Satu ejen boleh menjadi pakar dalam industri tertentu.
- **Analisis teknikal**: Ejen lain boleh menjadi pakar dalam analisis teknikal.
- **Analisis fundamental**: dan satu lagi ejen boleh menjadi pakar dalam analisis fundamental. Dengan bekerjasama, ejen-ejen ini boleh memberikan cadangan yang lebih menyeluruh kepada pengguna.

![Cadangan](../../../translated_images/ms/multi-agent-filtering.d959cb129dc9f608.webp)

## Senario: Proses bayaran balik

Pertimbangkan senario apabila pelanggan cuba mendapatkan bayaran balik untuk sesuatu produk. Beberapa ejen mungkin terlibat dalam proses ini, tetapi mari kita bahagikannya kepada ejen khusus untuk proses ini dan ejen umum yang boleh digunakan dalam proses lain.

**Ejen khusus untuk proses bayaran balik**:

Berikut ialah beberapa ejen yang mungkin terlibat dalam proses bayaran balik:

- **Ejen pelanggan**: Ejen ini mewakili pelanggan dan bertanggungjawab memulakan proses bayaran balik.
- **Ejen penjual**: Ejen ini mewakili penjual dan bertanggungjawab memproses bayaran balik.
- **Ejen pembayaran**: Ejen ini mewakili proses pembayaran dan bertanggungjawab memulangkan bayaran pelanggan.
- **Ejen penyelesaian**: Ejen ini mewakili proses penyelesaian dan bertanggungjawab menyelesaikan sebarang masalah yang timbul semasa proses bayaran balik.
- **Ejen pematuhan**: Ejen ini mewakili proses pematuhan dan bertanggungjawab memastikan proses bayaran balik mematuhi peraturan dan dasar.

**Ejen umum**:

Ejen-ejen ini boleh digunakan oleh bahagian lain dalam perniagaan anda.

- **Ejen penghantaran**: Ejen ini mewakili proses penghantaran dan bertanggungjawab menghantar produk kembali kepada penjual. Ejen ini boleh digunakan untuk proses bayaran balik dan juga penghantaran umum sesuatu produk, contohnya produk yang dibeli.
- **Ejen maklum balas**: Ejen ini mewakili proses maklum balas dan bertanggungjawab mengumpulkan maklum balas daripada pelanggan. Maklum balas boleh dikumpulkan pada bila-bila masa, bukan hanya semasa proses bayaran balik.
- **Ejen eskalasi**: Ejen ini mewakili proses eskalasi dan bertanggungjawab meningkatkan isu kepada tahap sokongan yang lebih tinggi. Anda boleh menggunakan ejen jenis ini untuk sebarang proses yang memerlukan peningkatan isu.
- **Ejen pemberitahuan**: Ejen ini mewakili proses pemberitahuan dan bertanggungjawab menghantar pemberitahuan kepada pelanggan pada pelbagai peringkat proses bayaran balik.
- **Ejen analitik**: Ejen ini mewakili proses analitik dan bertanggungjawab menganalisis data yang berkaitan dengan proses bayaran balik.
- **Ejen audit**: Ejen ini mewakili proses audit dan bertanggungjawab mengaudit proses bayaran balik untuk memastikan proses itu dijalankan dengan betul.
- **Ejen pelaporan**: Ejen ini mewakili proses pelaporan dan bertanggungjawab menjana laporan tentang proses bayaran balik.
- **Ejen pengetahuan**: Ejen ini mewakili proses pengurusan pengetahuan dan bertanggungjawab menyelenggara pangkalan pengetahuan tentang proses bayaran balik. Ejen ini boleh mempunyai pengetahuan tentang bayaran balik serta bahagian lain dalam perniagaan anda.
- **Ejen keselamatan**: Ejen ini mewakili proses keselamatan dan bertanggungjawab memastikan keselamatan proses bayaran balik.
- **Ejen kualiti**: Ejen ini mewakili proses kualiti dan bertanggungjawab memastikan kualiti proses bayaran balik.

Terdapat agak banyak ejen yang disenaraikan sebelum ini, termasuk ejen khusus untuk proses bayaran balik dan ejen umum yang boleh digunakan di bahagian lain dalam perniagaan anda. Semoga ini memberi anda gambaran tentang cara menentukan ejen yang hendak digunakan dalam sistem berbilang ejen anda.

## Tugasan

Reka bentuk sistem berbilang ejen untuk proses sokongan pelanggan. Kenal pasti ejen yang terlibat dalam proses tersebut, peranan dan tanggungjawab mereka, serta cara mereka berinteraksi antara satu sama lain. Pertimbangkan ejen khusus untuk proses sokongan pelanggan dan juga ejen umum yang boleh digunakan dalam bahagian lain perniagaan anda.

> Fikirkan dahulu sebelum membaca penyelesaian berikut; anda mungkin memerlukan lebih banyak ejen daripada yang anda sangka.

> PETUA: Fikirkan tentang peringkat-peringkat proses sokongan pelanggan yang berbeza dan pertimbangkan juga ejen yang diperlukan untuk mana-mana sistem.

## Penyelesaian

[Penyelesaian](./solution/solution.md)

## Semakan pengetahuan

### Soalan 1

Senario yang manakah paling sesuai untuk sistem berbilang ejen?

- [ ] A1: Bot sokongan menjawab soalan lazim menggunakan satu pangkalan pengetahuan dan sebilangan kecil alat.
- [ ] A2: Aliran kerja bayaran balik memerlukan peranan berasingan untuk penipuan, pembayaran dan pematuhan, setiap satunya dengan alat tersendiri, dan hasilnya perlu diselaraskan.
- [ ] A3: Permintaan pengelasan mudah yang sama diterima beribu-ribu kali sejam.

### Soalan 2

Bilakah ejen tunggal biasanya pilihan yang lebih baik?

- [ ] A1: Tugas itu boleh diselesaikan dengan satu set arahan dan alat, tanpa penyerahan kepada pakar.
- [ ] A2: Ejen itu mempunyai akses kepada lebih daripada satu alat.
- [ ] A3: Aliran kerja itu memerlukan peranan berasingan dengan kebenaran yang berbeza dan jejak audit yang bebas.

[Kuiz penyelesaian](./solution/solution-quiz.md)

## Ringkasan

Dalam pelajaran ini, kita telah meneliti corak reka bentuk berbilang ejen, termasuk senario yang sesuai untuk berbilang ejen, kelebihan menggunakan berbilang ejen berbanding ejen tunggal, blok binaan untuk melaksanakan corak reka bentuk berbilang ejen dan cara mendapatkan gambaran tentang interaksi antara beberapa ejen.

### Ada Lagi Soalan tentang Corak Reka Bentuk Berbilang Ejen?

Sertai [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) untuk bertemu dengan pelajar lain, menghadiri sesi waktu pejabat dan mendapatkan jawapan kepada soalan anda tentang Ejen AI.

## Sumber tambahan

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Dokumentasi Microsoft Agent Framework</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Corak reka bentuk agenik</a>


## Pelajaran Sebelumnya

[Reka Bentuk Perancangan](../07-planning-design/README.md)

## Pelajaran Seterusnya

[Metakognisi dalam Ejen AI](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->