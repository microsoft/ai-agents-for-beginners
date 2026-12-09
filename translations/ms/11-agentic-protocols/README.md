# Menggunakan Protokol Agentik (MCP, A2A dan NLWeb)

[![Protokol Agentik](../../../translated_images/ms/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Klik imej di atas untuk menonton video pelajaran ini)_

Apabila penggunaan ejen AI semakin berkembang, keperluan terhadap protokol yang memastikan penyeragaman, keselamatan dan sokongan untuk inovasi terbuka juga semakin meningkat. Dalam pelajaran ini, kita akan membincangkan 3 protokol yang berusaha memenuhi keperluan ini - Model Context Protocol (MCP), Agent to Agent (A2A) dan Natural Language Web (NLWeb).

## Pengenalan

Dalam pelajaran ini, kita akan membincangkan:

• Cara **MCP** membolehkan Ejen AI mengakses alat dan data luaran untuk menyelesaikan tugasan pengguna.

•  Cara **A2A** membolehkan komunikasi dan kerjasama antara ejen AI yang berbeza.

• Cara **NLWeb** membawa antara muka bahasa semula jadi ke mana-mana laman web, sekali gus membolehkan Ejen AI menemui dan berinteraksi dengan kandungannya.

## Matlamat Pembelajaran

• **Kenal pasti** tujuan teras dan manfaat MCP, A2A dan NLWeb dalam konteks ejen AI.

• **Terangkan** cara setiap protokol memudahkan komunikasi dan interaksi antara LLM, alat dan ejen lain.

• **Kenali** peranan tersendiri yang dimainkan oleh setiap protokol dalam membina sistem agentik yang kompleks.

## Model Context Protocol

**Model Context Protocol (MCP)** ialah standard terbuka yang menyediakan cara piawai untuk aplikasi membekalkan konteks dan alat kepada LLM. Ini membolehkan "penyesuai universal" kepada pelbagai sumber data dan alat yang boleh disambungkan oleh Ejen AI dengan cara yang konsisten.

Mari kita lihat komponen MCP, manfaatnya berbanding penggunaan API secara langsung dan contoh cara ejen AI mungkin menggunakan pelayan MCP.

### Komponen Teras MCP

MCP beroperasi menggunakan **seni bina klien-pelayan** dan komponen terasnya ialah:

• **Hos** ialah aplikasi LLM (contohnya, editor kod seperti VSCode) yang memulakan sambungan kepada Pelayan MCP.

• **Klien** ialah komponen dalam aplikasi hos yang mengekalkan sambungan satu-ke-satu dengan pelayan.

• **Pelayan** ialah program ringan yang mendedahkan keupayaan tertentu.

Protokol ini merangkumi tiga primitif teras, iaitu keupayaan Pelayan MCP:

• **Alat**: Ini ialah tindakan atau fungsi khusus yang boleh dipanggil oleh ejen AI untuk melaksanakan sesuatu tindakan. Contohnya, perkhidmatan cuaca mungkin mendedahkan alat "dapatkan cuaca", atau pelayan e-dagang mungkin mendedahkan alat "beli produk". Pelayan MCP mengiklankan nama, perihalan dan skema input/output setiap alat dalam senarai keupayaannya.

• **Sumber**: Ini ialah item data atau dokumen baca sahaja yang boleh disediakan oleh pelayan MCP dan boleh diperoleh oleh klien apabila diperlukan. Contohnya termasuk kandungan fail, rekod pangkalan data atau fail log. Sumber boleh berupa teks (seperti kod atau JSON) atau binari (seperti imej atau PDF).

• **Gesaan**: Ini ialah templat yang telah ditetapkan yang menyediakan gesaan yang disyorkan, sekali gus membolehkan aliran kerja yang lebih kompleks.

### Manfaat MCP

MCP menawarkan kelebihan yang ketara untuk Ejen AI:

• **Penemuan Alat Dinamik**: Ejen boleh menerima senarai alat yang tersedia daripada pelayan secara dinamik, berserta perihalan tentang fungsinya. Ini berbeza daripada API tradisional, yang selalunya memerlukan pengekodan statik untuk penyepaduan, yang bermakna sebarang perubahan API memerlukan kemas kini kod. MCP menawarkan pendekatan "sepadu sekali", yang menghasilkan kebolehsuaian yang lebih tinggi.

• **Saling Kendali Merentas LLM**: MCP berfungsi merentas LLM yang berbeza, memberikan fleksibiliti untuk menukar model teras bagi menilai prestasi yang lebih baik.

• **Keselamatan Terpiawai**: MCP merangkumi kaedah pengesahan standard, sekali gus meningkatkan kebolehskalaan apabila menambah akses kepada pelayan MCP tambahan. Ini lebih mudah berbanding mengurus kunci dan jenis pengesahan yang berbeza untuk pelbagai API tradisional.

### Contoh MCP

![Rajah MCP](../../../translated_images/ms/mcp-diagram.e4ca1cbd551444a1.webp)

Bayangkan seorang pengguna mahu menempah penerbangan menggunakan pembantu AI yang dikuasakan oleh MCP.

1. **Sambungan**: Pembantu AI (klien MCP) bersambung kepada pelayan MCP yang disediakan oleh syarikat penerbangan.

2. **Penemuan Alat**: Klien bertanya kepada pelayan MCP syarikat penerbangan, "Apakah alat yang tersedia?" Pelayan membalas dengan alat seperti "cari penerbangan" dan "tempah penerbangan".

3. **Penggunaan Alat**: Kemudian, anda meminta pembantu AI, "Sila cari penerbangan dari Portland ke Honolulu." Pembantu AI, dengan menggunakan LLMnya, mengenal pasti bahawa ia perlu memanggil alat "cari penerbangan" dan menghantar parameter yang berkaitan (tempat asal, destinasi) kepada pelayan MCP.

4. **Pelaksanaan dan Respons**: Pelayan MCP, yang bertindak sebagai pembalut, membuat panggilan sebenar kepada API tempahan dalaman syarikat penerbangan. Pelayan kemudian menerima maklumat penerbangan (contohnya, data JSON) dan menghantarnya kembali kepada pembantu AI.

5. **Interaksi Lanjutan**: Pembantu AI memaparkan pilihan penerbangan. Setelah anda memilih penerbangan, pembantu itu mungkin memanggil alat "tempah penerbangan" pada pelayan MCP yang sama untuk melengkapkan tempahan.

## Agent-to-Agent Protocol (A2A)

MCP memfokuskan pada penyambungan LLM kepada alat, manakala **protokol Agent-to-Agent (A2A)** melangkah lebih jauh dengan membolehkan komunikasi dan kerjasama antara ejen AI yang berbeza. A2A menyambungkan ejen AI merentas organisasi, persekitaran dan susunan teknologi yang berbeza untuk menyelesaikan tugasan bersama.

Kita akan meneliti komponen dan manfaat A2A, serta contoh cara protokol ini boleh digunakan dalam aplikasi pelancongan kita.

[Buku nota ejen pelancongan](./code_samples/11-a2a-agent-framework.ipynb) menghantar mesej antara ejen dalam satu proses Python. Buku nota ini menggunakan [persediaan kursus standard](../00-course-setup/README.md), bukan klien atau pelayan A2A.

Untuk menyambung kepada ejen A2A jauh, pasang [keperluan A2A pilihan](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) dalam persekitaran yang sama. Dari akar repositori, jalankan `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. Ini memasang penyesuai pratonton Microsoft `agent-framework-a2a` dan pustaka protokol `a2a-sdk` yang serasi. Lihat [Sambung kepada ejen A2A](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) untuk contoh klien.

### Komponen Teras A2A

A2A memfokuskan pada membolehkan komunikasi antara ejen dan membolehkan mereka bekerjasama untuk menyelesaikan subtugasan pengguna. Setiap komponen protokol menyumbang kepada perkara ini:

#### Kad Ejen

Sama seperti pelayan MCP berkongsi senarai alat, Kad Ejen mengandungi:
- Nama Ejen.
- **Perihalan tugasan umum** yang dilaksanakannya.
- **Senarai kemahiran khusus** berserta perihalan untuk membantu ejen lain (atau pengguna manusia) memahami masa dan sebab mereka mungkin mahu memanggil ejen tersebut.
- **URL Titik Akhir semasa** ejen tersebut
- **Versi** dan **keupayaan** ejen seperti respons penstriman dan pemberitahuan tolak.

#### Pelaksana Ejen

Pelaksana Ejen bertanggungjawab untuk **menyampaikan konteks sembang pengguna kepada ejen jauh**; ejen jauh memerlukan konteks ini untuk memahami tugasan yang perlu diselesaikan. Dalam pelayan A2A, ejen menggunakan Large Language Model (LLM) sendiri untuk menghuraikan permintaan masuk dan melaksanakan tugasan menggunakan alat dalamannya sendiri.

#### Artifak

Setelah ejen jauh menyelesaikan tugasan yang diminta, hasil kerjanya dihasilkan sebagai artifak. Artifak **mengandungi hasil kerja ejen**, **perihalan perkara yang telah diselesaikan**, dan **konteks teks** yang dihantar melalui protokol. Selepas artifak dihantar, sambungan dengan ejen jauh ditutup sehingga diperlukan semula.

#### Baris Gilir Peristiwa

Komponen ini digunakan untuk **mengendalikan kemas kini dan menghantar mesej**. Komponen ini amat penting dalam sistem agentik pengeluaran untuk mengelakkan sambungan antara ejen ditutup sebelum tugasan selesai, terutamanya apabila tugasan mengambil masa yang lebih lama untuk diselesaikan.

### Manfaat A2A

• **Kerjasama yang Dipertingkat**: A2A membolehkan ejen daripada vendor dan platform yang berbeza berinteraksi, berkongsi konteks dan bekerjasama, sekali gus memudahkan automasi yang lancar merentas sistem yang secara tradisinya tidak saling bersambung.

• **Fleksibiliti Pemilihan Model**: Setiap ejen A2A boleh menentukan LLM yang digunakan untuk mengendalikan permintaannya, sekali gus membolehkan penggunaan model yang dioptimumkan atau ditala halus bagi setiap ejen, berbeza daripada satu sambungan LLM dalam sesetengah senario MCP.

• **Pengesahan Terbina Dalam**: Pengesahan disepadukan terus ke dalam protokol A2A, menyediakan rangka kerja keselamatan yang teguh untuk interaksi antara ejen.

### Contoh A2A

![Rajah A2A](../../../translated_images/ms/A2A-Diagram.8666928d648acc26.webp)

Mari kita kembangkan senario tempahan perjalanan kita, tetapi kali ini dengan menggunakan A2A.

1. **Permintaan Pengguna kepada Berbilang Ejen**: Seorang pengguna berinteraksi dengan klien/ejen A2A "Ejen Pelancongan", mungkin dengan berkata, "Sila tempah seluruh perjalanan ke Honolulu untuk minggu depan, termasuk penerbangan, hotel dan kereta sewa".

2. **Penyelarasan oleh Ejen Pelancongan**: Ejen Pelancongan menerima permintaan kompleks ini. Ejen tersebut menggunakan LLMnya untuk menaakul tentang tugasan dan menentukan bahawa ia perlu berinteraksi dengan ejen khusus yang lain.

3. **Komunikasi Antara Ejen**: Ejen Pelancongan kemudian menggunakan protokol A2A untuk menyambung kepada ejen hiliran, seperti "Ejen Syarikat Penerbangan", "Ejen Hotel" dan "Ejen Kereta Sewa" yang dicipta oleh syarikat yang berbeza.

4. **Pelaksanaan Tugasan yang Diwakilkan**: Ejen Pelancongan menghantar tugasan khusus kepada ejen khusus ini (contohnya, "Cari penerbangan ke Honolulu", "Tempah hotel", "Sewa kereta"). Setiap ejen khusus ini, yang menjalankan LLM sendiri dan menggunakan alatnya sendiri (yang mungkin merupakan pelayan MCP), melaksanakan bahagian tempahan khusus masing-masing.

5. **Respons yang Disatukan**: Setelah semua ejen hiliran menyelesaikan tugasan mereka, Ejen Pelancongan menyusun hasilnya (butiran penerbangan, pengesahan hotel, tempahan kereta sewa) dan menghantar respons gaya sembang yang menyeluruh kepada pengguna.

## Natural Language Web (NLWeb)

Laman web telah lama menjadi cara utama pengguna mengakses maklumat dan data di seluruh internet.

Mari kita lihat komponen NLWeb yang berbeza, manfaat NLWeb dan contoh cara NLWeb kita berfungsi dengan melihat aplikasi pelancongan kita.

### Komponen NLWeb

- **Aplikasi NLWeb (Kod Perkhidmatan Teras)**: Sistem yang memproses soalan dalam bahasa semula jadi. Sistem ini menyambungkan pelbagai bahagian platform untuk menghasilkan respons. Anda boleh menganggapnya sebagai **enjin yang menggerakkan ciri bahasa semula jadi** pada laman web.

- **Protokol NLWeb**: Ini ialah **set peraturan asas untuk interaksi bahasa semula jadi** dengan laman web. Protokol ini menghantar respons dalam format JSON (selalunya menggunakan Schema.org). Tujuannya adalah untuk mewujudkan asas yang ringkas bagi “Web AI”, sama seperti HTML membolehkan perkongsian dokumen dalam talian.

- **Pelayan MCP (Titik Akhir Model Context Protocol)**: Setiap persediaan NLWeb juga berfungsi sebagai **pelayan MCP**. Ini bermakna ia boleh **berkongsi alat (seperti kaedah “tanya”) dan data** dengan sistem AI lain. Dalam amalan, ini menjadikan kandungan dan keupayaan laman web boleh digunakan oleh ejen AI, sekali gus membolehkan laman tersebut menjadi sebahagian daripada “ekosistem ejen” yang lebih luas.

- **Model Pembenaman**: Model ini digunakan untuk **menukar kandungan laman web kepada perwakilan berangka yang dipanggil vektor** (pembenaman). Vektor ini menangkap makna dengan cara yang boleh dibandingkan dan dicari oleh komputer. Vektor tersebut disimpan dalam pangkalan data khas, dan pengguna boleh memilih model pembenaman yang ingin digunakan.

- **Pangkalan Data Vektor (Mekanisme Dapatan Semula)**: Pangkalan data ini **menyimpan pembenaman kandungan laman web**. Apabila seseorang mengemukakan soalan, NLWeb menyemak pangkalan data vektor untuk mencari maklumat yang paling relevan dengan cepat. Pangkalan data ini memberikan senarai kemungkinan jawapan dengan pantas, disusun mengikut keserupaan. NLWeb berfungsi dengan pelbagai sistem storan vektor seperti Qdrant, Snowflake, Milvus, Azure AI Search dan Elasticsearch.

### NLWeb melalui Contoh

![NLWeb](../../../translated_images/ms/nlweb-diagram.c1e2390b310e5fe4.webp)

Mari kita pertimbangkan semula laman web tempahan perjalanan kita, tetapi kali ini dikuasakan oleh NLWeb.

1. **Pemasukan Data**: Katalog produk sedia ada laman web pelancongan (contohnya, senarai penerbangan, perihalan hotel, pakej lawatan) diformatkan menggunakan Schema.org atau dimuatkan melalui suapan RSS. Alat NLWeb memasukkan data berstruktur ini, mencipta pembenaman dan menyimpannya dalam pangkalan data vektor setempat atau jauh.

2. **Pertanyaan Bahasa Semula Jadi (Manusia)**: Seorang pengguna melawati laman web dan, daripada melayari menu, menaip pada antara muka sembang: "Carikan hotel mesra keluarga di Honolulu dengan kolam renang untuk minggu depan".

3. **Pemprosesan NLWeb**: Aplikasi NLWeb menerima pertanyaan ini. Aplikasi tersebut menghantar pertanyaan kepada LLM untuk difahami dan pada masa yang sama mencari senarai hotel yang relevan dalam pangkalan data vektornya.

4. **Hasil yang Tepat**: LLM membantu mentafsir hasil carian daripada pangkalan data, mengenal pasti padanan terbaik berdasarkan kriteria "mesra keluarga", "kolam renang" dan "Honolulu", lalu memformatkan respons dalam bahasa semula jadi. Yang penting, respons tersebut merujuk kepada hotel sebenar daripada katalog laman web, sekali gus mengelakkan maklumat yang direka-reka.

5. **Interaksi Ejen AI**: Oleh sebab NLWeb berfungsi sebagai pelayan MCP, ejen pelancongan AI luaran juga boleh menyambung kepada tika NLWeb laman web ini. Ejen AI itu kemudiannya boleh menggunakan kaedah MCP `ask` untuk membuat pertanyaan terus kepada laman web: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. Tika NLWeb akan memprosesnya dengan menggunakan pangkalan data maklumat restoran (jika dimuatkan), lalu mengembalikan respons JSON berstruktur.

### Ada Lagi Soalan tentang MCP/A2A/NLWeb?

Sertai [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) untuk berkenalan dengan pelajar lain, menghadiri waktu konsultasi dan mendapatkan jawapan kepada soalan anda tentang Ejen AI.

## Sumber

- [MCP untuk Pemula](https://aka.ms/mcp-for-beginners)  
- [Alat MCP Agent Framework](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Beralih kepada MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [Repositori NLWeb](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## Pelajaran Sebelumnya

[Ejen AI dalam Pengeluaran](../10-ai-agents-production/README.md)

## Pelajaran Seterusnya

[Kejuruteraan Konteks untuk Ejen AI](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->