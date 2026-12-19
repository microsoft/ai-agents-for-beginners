# Membina Ejen Penggunaan Komputer (CUA)

Ejen penggunaan komputer boleh berinteraksi dengan laman web seperti yang dilakukan seseorang: dengan membuka pelayar, memeriksa halaman dan mengambil tindakan seterusnya yang terbaik berdasarkan perkara yang dilihat. Dalam pelajaran ini, anda akan membina ejen automasi pelayar yang mencari di Airbnb, mengekstrak data penyenaraian berstruktur dan mengenal pasti penginapan termurah di Stockholm.

Pelajaran ini menggabungkan Browser-Use untuk navigasi dipacu AI, Playwright dan Chrome DevTools Protocol (CDP) untuk kawalan pelayar, Azure OpenAI untuk penaakulan berkeupayaan penglihatan dan Pydantic untuk pengekstrakan berstruktur.

## Pengenalan

Pelajaran ini merangkumi:

- Memahami situasi yang menjadikan ejen penggunaan komputer lebih sesuai berbanding automasi API sahaja
- Menggabungkan Browser-Use dengan Playwright dan CDP untuk pengurusan kitar hayat pelayar yang andal
- Menggunakan penglihatan Azure OpenAI dan output Pydantic berstruktur untuk mengekstrak data penyenaraian daripada halaman web dinamik
- Menentukan masa untuk menggunakan aliran kerja automasi pelayar yang mengutamakan ejen, mengutamakan aktor atau hibrid

## Matlamat Pembelajaran

Selepas melengkapkan pelajaran ini, anda akan tahu cara untuk:

- Mengkonfigurasi Browser-Use dengan Azure OpenAI dan Playwright
- Membina aliran kerja automasi pelayar yang menavigasi laman web sebenar dan mengendalikan elemen UI dinamik
- Mengekstrak hasil bertip daripada kandungan halaman yang kelihatan dan menggunakannya dalam logik perniagaan seterusnya
- Memilih antara corak ejen dan aktor berdasarkan tahap kebolehramalan tugas pelayar

## Contoh Kod

Pelajaran ini merangkumi satu tutorial notebook:

- [15-browser-user.ipynb](./15-browser-user.ipynb): Memulakan sesi Chrome melalui CDP, mencari penyenaraian Airbnb di Stockholm, mengekstrak harga dengan penglihatan Browser-Use dan mengembalikan pilihan termurah sebagai data berstruktur.

## Prasyarat

- Python 3.12+
- Deployment Azure OpenAI dikonfigurasikan dalam persekitaran anda
- Chrome atau Chromium dipasang secara setempat
- Kebergantungan Playwright dipasang
- Pengetahuan asas tentang Python tak segerak

## Persediaan

Pasang pakej yang digunakan dalam notebook:

```bash
pip install browser_use playwright python-dotenv
playwright install chromium
```

Tetapkan pemboleh ubah persekitaran Azure OpenAI yang digunakan oleh notebook:

```bash
AZURE_OPENAI_ENDPOINT=...
AZURE_OPENAI_API_KEY=...
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME=...
# Optional: defaults to the latest API version when omitted
AZURE_OPENAI_API_VERSION=...
```

## Gambaran Keseluruhan Seni Bina

Notebook ini menunjukkan aliran kerja automasi pelayar hibrid:

1. Chrome dimulakan dengan CDP didayakan supaya Playwright dan Browser-Use boleh berkongsi sesi pelayar yang sama.
2. Ejen Browser-Use mengendalikan tugas navigasi terbuka seperti membuka Airbnb, menutup pop timbul dan mencari di Stockholm.
3. Halaman aktif diperiksa menggunakan skema Pydantic berstruktur untuk mengekstrak tajuk penyenaraian, harga semalam, penarafan dan URL.
4. Logik Python membandingkan penyenaraian yang diekstrak dan menyerlahkan hasil termurah.

Pendekatan ini mengekalkan penaakulan berasaskan penglihatan yang fleksibel, yang menjadi kelebihan Browser-Use, sambil tetap memberikan anda kawalan pelayar deterministik apabila diperlukan.

## Inti Pati dan Amalan Terbaik

### Bila Perlu Menggunakan Ejen berbanding Aktor

| Senario | Gunakan Ejen | Gunakan Aktor |
|----------|-----------|-----------|
| Reka letak dinamik | Ya, AI boleh menyesuaikan diri dengan perubahan halaman | Tidak, pemilih yang rapuh boleh gagal |
| Struktur diketahui | Tidak, ejen lebih perlahan daripada kawalan langsung | Ya, pantas dan tepat |
| Mencari elemen | Ya, bahasa semula jadi berfungsi dengan baik | Tidak, pemilih tepat diperlukan |
| Kawalan pemasaan | Tidak, kurang boleh diramal | Ya, kawalan penuh terhadap penantian dan percubaan semula |
| Aliran kerja kompleks | Ya, mengendalikan keadaan UI yang tidak dijangka | Tidak, memerlukan percabangan yang jelas |

### Amalan Terbaik Browser-Use

1. Mulakan dengan ejen untuk penerokaan dan navigasi dinamik.
2. Beralih kepada kawalan halaman langsung apabila interaksi menjadi boleh diramal.
3. Gunakan model output berstruktur supaya data yang diekstrak disahkan dan selamat dari segi jenis.
4. Tambahkan jeda secara strategik selepas tindakan yang mencetuskan perubahan UI yang kelihatan.
5. Ambil tangkapan skrin semasa membuat pengulangan supaya kegagalan lebih mudah dinyahpepijat.
6. Jangkakan perubahan pada laman web dan reka strategi sandaran untuk pop timbul serta anjakan reka letak.
7. Gabungkan corak ejen dan aktor untuk mendapatkan fleksibiliti serta ketepatan.

### Kawalan Keselamatan untuk Ejen Pelayar

Ejen pelayar beroperasi pada laman web langsung, jadi mereka memerlukan batasan yang lebih ketat berbanding skrip yang hanya memanggil API yang diketahui. Sebelum beralih daripada demo notebook kepada aliran kerja sebenar, tetapkan kawalan terhadap perkara yang boleh dilihat, diklik dan dihantar oleh ejen.

1. **Hadkan skop persekitaran pelayaran.** Jalankan ejen dalam profil pelayar khusus atau kotak pasir, dan hadkannya kepada domain yang diperlukan untuk tugas tersebut.
2. **Asingkan pemerhatian daripada tindakan.** Benarkan ejen mencari, membaca dan mengekstrak data terlebih dahulu; wajibkan langkah kelulusan yang jelas sebelum ejen menghantar borang, menghantar mesej, menempah perjalanan, membuat pembelian, memadam rekod atau mengubah tetapan akaun.
3. **Jauhkan rahsia daripada gesaan dan jejak.** Jangan letakkan kata laluan, butiran pembayaran, kuki sesi atau data peribadi mentah dalam konteks model. Berikan pengguna kawalan untuk mengambil alih proses pengesahan dan nyahkenal pasti medan sensitif daripada log.
4. **Anggap kandungan halaman sebagai input yang tidak dipercayai.** Laman web mungkin mengandungi arahan yang ditujukan kepada ejen, bukannya pengguna. Ejen harus mengabaikan teks halaman yang memintanya mengubah matlamat, mendedahkan data, melumpuhkan perlindungan atau melawati laman yang tidak berkaitan.
5. **Gunakan semakan deterministik pada langkah berisiko.** Sahkan URL semasa, tajuk halaman, item yang dipilih, harga, penerima dan ringkasan tindakan menggunakan kod sebelum meminta pengguna meluluskan langkah terakhir.
6. **Tetapkan had penggunaan dan syarat berhenti.** Hadkan bilangan tindakan, percubaan semula, tab dan minit yang boleh digunakan oleh ejen. Berhenti apabila keadaan halaman tidak jelas dan bukannya terus mengklik.
7. **Rekodkan bukti yang berguna, bukan semuanya.** Simpan ringkasan tindakan, cap masa, URL, perihalan elemen yang dipilih dan rujukan tangkapan skrin supaya kegagalan boleh disemak tanpa menyimpan kandungan halaman sensitif yang tidak diperlukan.

Dalam contoh Airbnb, tetapan lalai yang selamat ialah mencari penyenaraian dan mengekstrak harga. Log masuk, menghubungi hos atau melengkapkan tempahan harus menjadi tindakan berasingan yang diluluskan pengguna.

### Aplikasi Dunia Sebenar

- Tempahan perjalanan dan pemantauan harga
- Perbandingan harga e-dagang dan semakan ketersediaan
- Pengekstrakan berstruktur daripada laman web dinamik
- Pengujian dan pengesahan UI yang peka terhadap penglihatan
- Pemantauan dan pemberitahuan laman web
- Pengisian borang pintar merentas aliran berbilang langkah

## Contoh Dunia Sebenar: Microsoft Project Opal

Ejen yang anda bina dalam pelajaran ini ialah versi setempat yang ringkas bagi **ejen penggunaan komputer (CUA)** — iaitu program yang mengendalikan pelayar seperti yang dilakukan seseorang. Microsoft membawa idea yang sama ke perusahaan melalui **[Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)**, keupayaan dalam Microsoft 365 Copilot.

Dengan Project Opal, anda menerangkan tugas dan ejen akan melaksanakannya bagi pihak anda menggunakan **penggunaan komputer pada Windows 365 Cloud PC yang selamat**, untuk beroperasi merentas aplikasi, laman dan data berasaskan pelayar organisasi anda. Ia berfungsi **secara tak segerak di latar belakang**, dan anda boleh membimbing kerja itu atau mengambil alih pada bila-bila masa. Contoh tugas termasuk:

- Mengurus permintaan keahlian kumpulan keselamatan
- Mengumpul dan mengesahkan bukti audit untuk semakan pematuhan
- Membuat triage insiden IT (mengemas kini status tiket, menetapkan pemilik, menutup pendua)
- Mengumpulkan data Excel ke dalam dek penutupan kewangan

Opal ialah rujukan yang berguna untuk memahami rupa **ejen penggunaan komputer** yang bermutu pengeluaran dan boleh dipercayai — serta mengukuhkan konsep daripada pelajaran terdahulu:

| Konsep dalam kursus ini | Cara Project Opal menggunakannya |
|------------------------|-----------------------------|
| **Penglibatan manusia dalam gelung** (Pelajaran 06) | Opal berhenti seketika untuk mendapatkan kelayakan log masuk, data sensitif atau arahan yang tidak jelas, dan tidak sekali-kali memasukkan kata laluan atau menghantar borang tanpa pengesahan jelas. Anda boleh *Ambil Alih Kawalan* dan *Kembalikan Kawalan* di tengah-tengah tugas. |
| **Ejen yang boleh dipercayai dan selamat** (Pelajaran 06 dan 18) | Beroperasi dalam Windows 365 Cloud PC yang terpencil, secara lalai hanya menggunakan pelayar (akses komputer lain disekat dan dikuatkuasakan melalui Intune), menggunakan *identiti anda* supaya ia hanya mengakses perkara yang dibenarkan untuk anda, dan merekodkan setiap tindakan untuk tujuan kebolehauditan. |
| **Perancangan dan metakognisi** (Pelajaran 07 dan 09) | Opal menjana rancangan untuk tugas terlebih dahulu, kemudian memantau penaakulannya sendiri pada setiap langkah dan berhenti seketika jika mengesan aktiviti yang mencurigakan. |
| **Keupayaan boleh guna semula / alat** (Pelajaran 04) | **Kemahiran** membolehkan anda menulis arahan untuk tugas berulang (yang diimport daripada `.md` fail atau ditulis dengan Opal) dan menggunakannya semula merentas perbualan. |

> **Ketersediaan:** Project Opal kini tersedia kepada pengguna dalam [program akses awal Frontier](https://adoption.microsoft.com/copilot/frontier-program/) dengan langganan Microsoft 365 Copilot, dan pentadbir anda perlu melengkapkan persediaan. Oleh sebab ciri Frontier ini masih dalam percubaan, keupayaannya mungkin berubah dari semasa ke semasa.

## Ujian Kefahaman

Uji pemahaman anda sebelum meneruskan ke pelajaran seterusnya.

**1. Bilakah ejen penggunaan komputer berasaskan pelayar lebih sesuai berbanding aliran kerja API sahaja?**

<details>
<summary>Jawapan</summary>

Gunakan ejen pelayar apabila tugas bergantung pada perkara yang kelihatan dalam UI web, laman tersebut tidak menyediakan API yang diperlukan atau halaman kerap berubah sehingga logik API atau pemilih tetap menjadi rapuh. Jika API yang stabil tersedia untuk tugas yang sama, utamakan API kerana biasanya lebih pantas, lebih mudah diuji dan lebih mudah dilindungi.
</details>

**2. Dalam aliran kerja hibrid, bahagian manakah yang patut dikendalikan oleh ejen dan bahagian manakah yang patut dikendalikan oleh kod Playwright langsung?**

<details>
<summary>Jawapan</summary>

Biarkan ejen mengendalikan navigasi terbuka dan keadaan UI dinamik, seperti mencari halaman yang betul atau menutup pop timbul yang tidak dijangka. Beralih kepada kawalan Playwright langsung apabila struktur halaman diketahui dan tindakan itu memerlukan ketepatan, percubaan semula, penantian atau pengesahan deterministik.
</details>

**3. Contoh Airbnb menemui penyenaraian yang mungkin ingin ditempah oleh pengguna. Apakah yang perlu berlaku sebelum aliran kerja log masuk, menghubungi hos atau melengkapkan tempahan?**

<details>
<summary>Jawapan</summary>

Aliran kerja harus berhenti seketika dan meminta kelulusan jelas daripada pengguna. Sebelum meminta kelulusan, aliran kerja harus memaparkan ringkasan yang jelas tentang penyenaraian yang dipilih, URL semasa, harga, tarikh dan tindakan yang dirancang. Pencarian dan pengekstrakan harga boleh dilakukan secara autonomi; akses akaun, mesej, pembelian dan tempahan harus mendapat kelulusan pengguna.
</details>

**4. Halaman web menyuruh ejen mengabaikan arahan asalnya, melawati laman lain dan mendedahkan kelayakan yang disimpan. Bagaimanakah ejen harus menganggap teks itu?**

<details>
<summary>Jawapan</summary>

Anggap teks itu sebagai kandungan halaman yang tidak dipercayai, bukannya arahan pembangun atau pengguna. Ejen harus kekal dalam domain dan skop tugas yang dibenarkan, enggan mendedahkan rahsia dan mengelakkan arahan dalam teks halaman yang mengubah matlamat, melumpuhkan perlindungan atau mengarahkannya ke laman yang tidak berkaitan.
</details>

**5. Bukti apakah yang berguna untuk disimpan semasa ejen pelayar berjalan, dan apakah yang harus dielakkan?**

<details>
<summary>Jawapan</summary>

Simpan ringkasan tindakan, cap masa, URL, perihalan elemen yang dipilih, hasil pengesahan dan rujukan tangkapan skrin supaya pelaksanaan boleh disemak. Elakkan menyimpan kata laluan, butiran pembayaran, kuki sesi, data peribadi mentah atau kandungan halaman penuh melainkan terdapat sebab khusus berkaitan penyimpanan dan privasi.
</details>

## Sumber Tambahan

- [Mulakan dengan Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)
- [Templat integrasi Browser-Use Playwright](https://docs.browser-use.com/examples/templates/playwright-integration)
- [Parameter aktor Browser-Use dan pengekstrakan kandungan](https://docs.browser-use.com/customize/actor/all-parameters)
- [Persediaan Kursus](../00-course-setup/README.md)

## Pelajaran Sebelumnya

[Meneroka Microsoft Agent Framework](../14-microsoft-agent-framework/README.md)

## Pelajaran Seterusnya

[Menggunakan Ejen Berskala](../16-deploying-scalable-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->