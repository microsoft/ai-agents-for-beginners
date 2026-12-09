[![Reka Bentuk Berbilang Ejen](../../../translated_images/ms/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Klik imej di atas untuk menonton video pelajaran ini)_

# Corak reka bentuk berbilang ejen

Sebaik sahaja anda mula mengerjakan projek yang melibatkan berbilang ejen, anda perlu mempertimbangkan corak reka bentuk berbilang ejen. Walau bagaimanapun, mungkin tidak jelas serta-merta bila perlu beralih kepada berbilang ejen dan apakah kelebihannya.

## Pengenalan

[Buku nota berbilang ejen](./code_samples/08-python-agent-framework.ipynb) menggunakan satu penggunaan Foundry untuk semua ejen. Lengkapkan [persediaan kursus](../00-course-setup/README.md#verify-your-setup); sambungan Bing tidak diperlukan untuk buku nota ini.

Dalam pelajaran ini, kita ingin menjawab soalan berikut:

- Apakah senario yang sesuai untuk penggunaan berbilang ejen?
- Apakah kelebihan menggunakan berbilang ejen berbanding hanya satu ejen tunggal yang melakukan berbilang tugas?
- Apakah komponen asas untuk melaksanakan corak reka bentuk berbilang ejen?
- Bagaimanakah kita dapat melihat cara berbilang ejen berinteraksi antara satu sama lain?

## Matlamat Pembelajaran

Selepas pelajaran ini, anda sepatutnya dapat:

- Mengenal pasti senario yang sesuai untuk penggunaan berbilang ejen
- Memahami kelebihan menggunakan berbilang ejen berbanding ejen tunggal.
- Memahami komponen asas untuk melaksanakan corak reka bentuk berbilang ejen.

Apakah gambaran yang lebih besar?

*Berbilang ejen ialah corak reka bentuk yang membolehkan berbilang ejen bekerjasama untuk mencapai matlamat bersama*.

Corak ini digunakan secara meluas dalam pelbagai bidang, termasuk robotik, sistem autonomi dan pengkomputeran teragih.

## Senario yang Sesuai untuk Berbilang Ejen

Jadi, senario apakah yang sesuai untuk penggunaan berbilang ejen? Jawapannya ialah terdapat banyak senario yang mendapat manfaat daripada penggunaan berbilang ejen, terutamanya dalam kes berikut:

- **Beban kerja yang besar**: Beban kerja yang besar boleh dibahagikan kepada tugas-tugas yang lebih kecil dan diberikan kepada ejen yang berbeza, sekali gus membolehkan pemprosesan selari dan penyelesaian yang lebih pantas. Contohnya ialah tugas pemprosesan data yang besar.
- **Tugas yang kompleks**: Tugas yang kompleks, seperti beban kerja yang besar, boleh dipecahkan kepada subtugas yang lebih kecil dan diberikan kepada ejen yang berbeza, yang masing-masing mengkhusus dalam aspek tertentu tugas tersebut. Contoh yang baik ialah kenderaan autonomi, yang ejen berlainan mengendalikan navigasi, pengesanan halangan dan komunikasi dengan kenderaan lain.
- **Kepakaran yang pelbagai**: Ejen yang berbeza boleh memiliki kepakaran yang pelbagai, lalu membolehkan mereka mengendalikan aspek tugas yang berlainan dengan lebih berkesan berbanding ejen tunggal. Contoh yang baik bagi kes ini ialah bidang penjagaan kesihatan, yang ejen boleh mengendalikan diagnosis, pelan rawatan dan pemantauan pesakit.

## Kelebihan Menggunakan Berbilang Ejen Berbanding Ejen Tunggal

Sistem ejen tunggal mungkin berfungsi dengan baik untuk tugas yang mudah, tetapi bagi tugas yang lebih kompleks, penggunaan berbilang ejen boleh memberikan beberapa kelebihan:

- **Pengkhususan**: Setiap ejen boleh dikhususkan untuk tugas tertentu. Kekurangan pengkhususan dalam ejen tunggal bermakna anda mempunyai ejen yang boleh melakukan segala-galanya, tetapi mungkin keliru tentang perkara yang perlu dilakukan apabila berhadapan dengan tugas yang kompleks. Contohnya, ejen itu mungkin akhirnya melakukan tugas yang sebenarnya tidak paling sesuai untuknya.
- **Kebolehskalaan**: Sistem lebih mudah diskalakan dengan menambah lebih banyak ejen berbanding membebankan satu ejen tunggal.
- **Toleransi Ralat**: Jika satu ejen gagal, ejen lain boleh terus berfungsi, sekali gus memastikan kebolehpercayaan sistem.

Mari kita ambil contoh menempah perjalanan untuk seorang pengguna. Sistem ejen tunggal perlu mengendalikan semua aspek proses tempahan perjalanan, daripada mencari penerbangan hinggalah menempah hotel dan kereta sewa. Untuk melakukannya dengan ejen tunggal, ejen itu perlu mempunyai alat untuk mengendalikan semua tugas ini. Hal ini boleh menghasilkan sistem yang kompleks dan monolitik, yang sukar diselenggara dan diskalakan. Sebaliknya, sistem berbilang ejen boleh mempunyai ejen berlainan yang masing-masing mengkhusus dalam mencari penerbangan, menempah hotel dan menempah kereta sewa. Ini akan menjadikan sistem lebih modular, lebih mudah diselenggara dan boleh diskalakan.

Bandingkan hal ini dengan agensi pelancongan yang dikendalikan oleh kedai keluarga kecil berbanding agensi pelancongan yang dikendalikan sebagai francais. Kedai keluarga kecil itu akan mempunyai satu ejen yang mengendalikan semua aspek proses tempahan perjalanan, manakala francais itu akan mempunyai ejen berlainan yang mengendalikan aspek proses tempahan perjalanan yang berbeza.

## Komponen Asas Pelaksanaan Corak Reka Bentuk Berbilang Ejen

Sebelum anda boleh melaksanakan corak reka bentuk berbilang ejen, anda perlu memahami komponen asas yang membentuk corak tersebut.

Mari kita jelaskan perkara ini dengan lebih konkrit dengan melihat sekali lagi contoh menempah perjalanan untuk seorang pengguna. Dalam kes ini, komponen asasnya termasuk:

- **Komunikasi Ejen**: Ejen untuk mencari penerbangan, menempah hotel dan menempah kereta sewa perlu berkomunikasi dan berkongsi maklumat tentang pilihan dan kekangan pengguna. Anda perlu menentukan protokol dan kaedah untuk komunikasi ini. Secara konkrit, ini bermaksud ejen yang mencari penerbangan perlu berkomunikasi dengan ejen yang menempah hotel untuk memastikan hotel ditempah bagi tarikh yang sama dengan penerbangan. Ini bermakna ejen perlu berkongsi maklumat tentang tarikh perjalanan pengguna, jadi anda perlu menentukan *ejen yang berkongsi maklumat dan cara mereka berkongsi maklumat*.
- **Mekanisme Penyelarasan**: Ejen perlu menyelaraskan tindakan mereka bagi memastikan pilihan dan kekangan pengguna dipenuhi. Pilihan pengguna mungkin ialah mereka mahukan hotel yang berdekatan dengan lapangan terbang, manakala kekangannya mungkin kereta sewa hanya tersedia di lapangan terbang. Ini bermakna ejen yang menempah hotel perlu menyelaraskan tindakan dengan ejen yang menempah kereta sewa untuk memastikan pilihan dan kekangan pengguna dipenuhi. Ini bermakna anda perlu menentukan *cara ejen menyelaraskan tindakan mereka*.
- **Seni Bina Ejen**: Ejen perlu mempunyai struktur dalaman untuk membuat keputusan dan belajar daripada interaksi dengan pengguna. Ini bermakna ejen yang mencari penerbangan perlu mempunyai struktur dalaman untuk membuat keputusan tentang penerbangan yang hendak disyorkan kepada pengguna. Ini bermakna anda perlu menentukan *cara ejen membuat keputusan dan belajar daripada interaksi dengan pengguna*. Contoh cara ejen belajar dan bertambah baik ialah ejen yang mencari penerbangan boleh menggunakan model pembelajaran mesin untuk mengesyorkan penerbangan kepada pengguna berdasarkan pilihan mereka pada masa lalu.
- **Keterlihatan terhadap Interaksi Berbilang Ejen**: Anda perlu dapat melihat cara berbilang ejen berinteraksi antara satu sama lain. Ini bermakna anda perlu mempunyai alat dan teknik untuk menjejak aktiviti dan interaksi ejen. Ini boleh dilakukan melalui alat pengelogan dan pemantauan, alat visualisasi dan metrik prestasi.
- **Corak Berbilang Ejen**: Terdapat corak yang berbeza untuk melaksanakan sistem berbilang ejen, seperti seni bina berpusat, terdesentralisasi dan hibrid. Anda perlu menentukan corak yang paling sesuai dengan kes penggunaan anda.
- **Manusia dalam gelung**: Dalam kebanyakan kes, anda akan mempunyai manusia dalam gelung dan perlu mengarahkan ejen tentang masa untuk meminta campur tangan manusia. Ini boleh berlaku apabila pengguna meminta hotel atau penerbangan tertentu yang tidak disyorkan oleh ejen, atau meminta pengesahan sebelum menempah penerbangan atau hotel.

## Keterlihatan terhadap Interaksi Berbilang Ejen

Penting untuk anda dapat melihat cara berbilang ejen berinteraksi antara satu sama lain. Keterlihatan ini penting untuk menyahpepijat, mengoptimumkan dan memastikan keberkesanan keseluruhan sistem. Untuk mencapainya, anda perlu mempunyai alat dan teknik untuk menjejak aktiviti dan interaksi ejen. Ini boleh dilakukan melalui alat pengelogan dan pemantauan, alat visualisasi dan metrik prestasi.

Contohnya, bagi kes tempahan perjalanan untuk seorang pengguna, anda boleh mempunyai papan pemuka yang menunjukkan status setiap ejen, pilihan dan kekangan pengguna serta interaksi antara ejen. Papan pemuka ini boleh menunjukkan tarikh perjalanan pengguna, penerbangan yang disyorkan oleh ejen penerbangan, hotel yang disyorkan oleh ejen hotel dan kereta sewa yang disyorkan oleh ejen kereta sewa. Ini akan memberikan gambaran yang jelas tentang cara ejen berinteraksi antara satu sama lain dan sama ada pilihan serta kekangan pengguna dipenuhi.

Mari kita teliti setiap aspek ini dengan lebih terperinci.

- **Alat Pengelogan dan Pemantauan**: Anda perlu membuat pengelogan bagi setiap tindakan yang diambil oleh ejen. Entri log boleh menyimpan maklumat tentang ejen yang mengambil tindakan, tindakan yang diambil, masa tindakan itu diambil dan hasil tindakan tersebut. Maklumat ini kemudiannya boleh digunakan untuk menyahpepijat, mengoptimumkan dan sebagainya.

- **Alat Visualisasi**: Alat visualisasi boleh membantu anda melihat interaksi antara ejen dengan cara yang lebih intuitif. Contohnya, anda boleh mempunyai graf yang menunjukkan aliran maklumat antara ejen. Ini dapat membantu anda mengenal pasti kesesakan, ketidakcekapan dan masalah lain dalam sistem.

- **Metrik Prestasi**: Metrik prestasi boleh membantu anda menjejak keberkesanan sistem berbilang ejen. Contohnya, anda boleh menjejak masa yang diambil untuk menyelesaikan tugas, bilangan tugas yang diselesaikan bagi setiap unit masa dan ketepatan cadangan yang dibuat oleh ejen. Maklumat ini boleh membantu anda mengenal pasti ruang untuk penambahbaikan dan mengoptimumkan sistem.

## Corak Berbilang Ejen

Mari kita teliti beberapa corak konkrit yang boleh digunakan untuk mencipta aplikasi berbilang ejen. Berikut ialah beberapa corak menarik yang wajar dipertimbangkan:

### Sembang kumpulan

Corak ini berguna apabila anda ingin mencipta aplikasi sembang kumpulan yang membolehkan berbilang ejen berkomunikasi antara satu sama lain. Kes penggunaan lazim bagi corak ini termasuk kerjasama pasukan, sokongan pelanggan dan rangkaian sosial.

Dalam corak ini, setiap ejen mewakili pengguna dalam sembang kumpulan dan mesej ditukar antara ejen menggunakan protokol pemesejan. Ejen boleh menghantar mesej kepada sembang kumpulan, menerima mesej daripada sembang kumpulan dan membalas mesej daripada ejen lain.

Corak ini boleh dilaksanakan menggunakan seni bina berpusat, yang semua mesej disalurkan melalui pelayan pusat, atau seni bina terdesentralisasi, yang mesej ditukar secara langsung.

![Sembang kumpulan](../../../translated_images/ms/multi-agent-group-chat.ec10f4cde556babd.webp)

### Serah tugas

Corak ini berguna apabila anda ingin mencipta aplikasi yang membolehkan berbilang ejen menyerahkan tugas antara satu sama lain.

Kes penggunaan lazim bagi corak ini termasuk sokongan pelanggan, pengurusan tugas dan automasi aliran kerja.

Dalam corak ini, setiap ejen mewakili tugas atau langkah dalam aliran kerja, dan ejen boleh menyerahkan tugas kepada ejen lain berdasarkan peraturan yang telah ditetapkan.

![Serah tugas](../../../translated_images/ms/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Penapisan kolaboratif

Corak ini berguna apabila anda ingin mencipta aplikasi yang membolehkan berbilang ejen bekerjasama untuk memberikan cadangan kepada pengguna.

Sebab anda mahu berbilang ejen bekerjasama adalah kerana setiap ejen boleh mempunyai kepakaran yang berbeza dan menyumbang kepada proses pemberian cadangan dengan cara yang berlainan.

Mari kita ambil contoh seorang pengguna yang mahukan cadangan tentang saham terbaik untuk dibeli di pasaran saham.

- **Pakar industri**:. Satu ejen boleh menjadi pakar dalam industri tertentu.
- **Analisis teknikal**: Ejen lain boleh menjadi pakar dalam analisis teknikal.
- **Analisis fundamental**: Dan ejen yang lain boleh menjadi pakar dalam analisis fundamental. Dengan bekerjasama, ejen-ejen ini boleh memberikan cadangan yang lebih menyeluruh kepada pengguna.

![Cadangan](../../../translated_images/ms/multi-agent-filtering.d959cb129dc9f608.webp)

## Senario: Proses bayaran balik

Bayangkan senario seorang pelanggan cuba mendapatkan bayaran balik untuk sesuatu produk. Proses ini mungkin melibatkan beberapa ejen, tetapi mari kita bahagikannya kepada ejen khusus untuk proses ini dan ejen umum yang boleh digunakan dalam proses lain.

**Ejen khusus untuk proses bayaran balik**:

Berikut ialah beberapa ejen yang mungkin terlibat dalam proses bayaran balik:

- **Ejen pelanggan**: Ejen ini mewakili pelanggan dan bertanggungjawab untuk memulakan proses bayaran balik.
- **Ejen penjual**: Ejen ini mewakili penjual dan bertanggungjawab untuk memproses bayaran balik.
- **Ejen pembayaran**: Ejen ini mewakili proses pembayaran dan bertanggungjawab untuk memulangkan pembayaran pelanggan.
- **Ejen penyelesaian**: Ejen ini mewakili proses penyelesaian dan bertanggungjawab untuk menyelesaikan sebarang masalah yang timbul semasa proses bayaran balik.
- **Ejen pematuhan**: Ejen ini mewakili proses pematuhan dan bertanggungjawab untuk memastikan proses bayaran balik mematuhi peraturan dan dasar.

**Ejen umum**:

Ejen-ejen ini boleh digunakan oleh bahagian lain dalam perniagaan anda.

- **Ejen penghantaran**: Ejen ini mewakili proses penghantaran dan bertanggungjawab untuk menghantar produk kembali kepada penjual. Ejen ini boleh digunakan untuk proses bayaran balik dan juga untuk penghantaran umum sesuatu produk melalui pembelian, contohnya.
- **Ejen maklum balas**: Ejen ini mewakili proses maklum balas dan bertanggungjawab untuk mengumpulkan maklum balas daripada pelanggan. Maklum balas boleh dikumpulkan pada bila-bila masa dan bukan hanya semasa proses bayaran balik.
- **Ejen eskalasi**: Ejen ini mewakili proses eskalasi dan bertanggungjawab untuk mengeskalasi masalah ke tahap sokongan yang lebih tinggi. Anda boleh menggunakan jenis ejen ini untuk sebarang proses yang memerlukan anda mengeskalasi sesuatu masalah.
- **Ejen pemberitahuan**: Ejen ini mewakili proses pemberitahuan dan bertanggungjawab untuk menghantar pemberitahuan kepada pelanggan pada pelbagai peringkat proses bayaran balik.
- **Ejen analitik**: Ejen ini mewakili proses analitik dan bertanggungjawab untuk menganalisis data yang berkaitan dengan proses bayaran balik.
- **Ejen audit**: Ejen ini mewakili proses audit dan bertanggungjawab untuk mengaudit proses bayaran balik bagi memastikan proses itu dilaksanakan dengan betul.
- **Ejen pelaporan**: Ejen ini mewakili proses pelaporan dan bertanggungjawab untuk menjana laporan tentang proses bayaran balik.
- **Ejen pengetahuan**: Ejen ini mewakili proses pengurusan pengetahuan dan bertanggungjawab untuk menyelenggara pangkalan pengetahuan yang mengandungi maklumat berkaitan proses bayaran balik. Ejen ini boleh mempunyai pengetahuan tentang bayaran balik serta bahagian lain dalam perniagaan anda.
- **Ejen keselamatan**: Ejen ini mewakili proses keselamatan dan bertanggungjawab untuk memastikan keselamatan proses bayaran balik.
- **Ejen kualiti**: Ejen ini mewakili proses kualiti dan bertanggungjawab untuk memastikan kualiti proses bayaran balik.

Terdapat beberapa ejen yang disenaraikan sebelum ini, sama ada untuk proses bayaran balik yang khusus mahupun ejen umum yang boleh digunakan di bahagian lain dalam perniagaan anda. Semoga ini memberikan anda idea tentang cara menentukan ejen yang hendak digunakan dalam sistem berbilang ejen anda.

## Tugasan

Reka bentuk sistem berbilang ejen untuk proses sokongan pelanggan. Kenal pasti ejen yang terlibat dalam proses tersebut, peranan dan tanggungjawab mereka, serta cara mereka berinteraksi antara satu sama lain. Pertimbangkan kedua-dua ejen yang khusus untuk proses sokongan pelanggan dan ejen umum yang boleh digunakan dalam bahagian lain perniagaan anda.

> Fikirkan dahulu sebelum membaca penyelesaian berikut, anda mungkin memerlukan lebih banyak ejen daripada yang anda sangka.

> Petua: Fikirkan tentang peringkat yang berbeza dalam proses sokongan pelanggan dan pertimbangkan juga ejen yang diperlukan untuk mana-mana sistem.

## Penyelesaian

[Penyelesaian](./solution/solution.md)

## Semakan pengetahuan

### Soalan 1

Senario manakah yang paling sesuai untuk sistem berbilang ejen?

- [ ] A1: Bot sokongan menjawab soalan lazim menggunakan satu pangkalan pengetahuan dan sekumpulan kecil alat.
- [ ] A2: Aliran kerja bayaran balik memerlukan peranan berasingan untuk penipuan, pembayaran dan pematuhan, setiap satunya dengan alat tersendiri, dan hasilnya perlu diselaraskan.
- [ ] A3: Permintaan pengelasan mudah yang sama diterima beribu-ribu kali sejam.

### Soalan 2

Bilakah ejen tunggal biasanya menjadi pilihan yang lebih baik?

- [ ] A1: Tugas itu boleh dikendalikan dengan satu set arahan dan alat, tanpa perlu menyerahkan tugas kepada pakar.
- [ ] A2: Ejen itu mempunyai akses kepada lebih daripada satu alat.
- [ ] A3: Aliran kerja memerlukan peranan berasingan dengan kebenaran yang berbeza dan jejak audit bebas.

[Kuiz penyelesaian](./solution/solution-quiz.md)

## Ringkasan

Dalam pelajaran ini, kita telah meneliti corak reka bentuk berbilang ejen, termasuk senario yang sesuai menggunakan berbilang ejen, kelebihan menggunakan berbilang ejen berbanding ejen tunggal, blok binaan untuk melaksanakan corak reka bentuk berbilang ejen dan cara mendapatkan keterlihatan tentang interaksi antara berbilang ejen.

### Ada Lagi Soalan tentang Corak Reka Bentuk Berbilang Ejen?

Sertai [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) untuk bertemu pelajar lain, menghadiri waktu konsultasi dan mendapatkan jawapan kepada soalan anda tentang Ejen AI.

## Sumber tambahan

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Dokumentasi Microsoft Agent Framework</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Corak reka bentuk agentik</a>


## Pelajaran sebelumnya

[Reka Bentuk Perancangan](../07-planning-design/README.md)

## Pelajaran seterusnya

[Metakognisi dalam Ejen AI](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->