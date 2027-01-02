# Menggunakan Protokol Agentik (MCP, A2A dan NLWeb)

[![Protokol Agentik](../../../translated_images/ms/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Klik imej di atas untuk menonton video pelajaran ini)_

Apabila penggunaan ejen AI semakin meluas, keperluan terhadap protokol yang memastikan penyeragaman, keselamatan dan menyokong inovasi terbuka juga meningkat. Dalam pelajaran ini, kita akan membincangkan 3 protokol yang berusaha memenuhi keperluan ini - Model Context Protocol (MCP), Agent to Agent (A2A) dan Natural Language Web (NLWeb).

## Pengenalan

Dalam pelajaran ini, kita akan membincangkan:

• Bagaimana **MCP** membolehkan Ejen AI mengakses alatan dan data luaran untuk menyelesaikan tugasan pengguna.

• Bagaimana **A2A** membolehkan komunikasi dan kerjasama antara ejen AI yang berbeza.

• Bagaimana **NLWeb** membawa antara muka bahasa semula jadi ke mana-mana laman web, sekali gus membolehkan Ejen AI menemui dan berinteraksi dengan kandungannya.

## Matlamat Pembelajaran

• **Kenal pasti** tujuan teras dan manfaat MCP, A2A dan NLWeb dalam konteks ejen AI.

• **Terangkan** cara setiap protokol memudahkan komunikasi dan interaksi antara LLM, alatan dan ejen lain.

• **Kenal pasti** peranan berbeza yang dimainkan oleh setiap protokol dalam membina sistem agentik yang kompleks.

## Model Context Protocol

The **Model Context Protocol (MCP)** ialah piawaian terbuka yang menyediakan cara piawai untuk aplikasi membekalkan konteks dan alatan kepada LLM. Ini membolehkan “penyesuai universal” kepada pelbagai sumber data dan alatan yang boleh disambungkan oleh Ejen AI dengan cara yang konsisten.

Mari kita lihat komponen MCP, manfaatnya berbanding penggunaan API secara langsung dan contoh cara ejen AI mungkin menggunakan pelayan MCP.

### Komponen Teras MCP

MCP beroperasi menggunakan **seni bina klien-pelayan** dan komponen terasnya ialah:

• **Hos** ialah aplikasi LLM (contohnya editor kod seperti VSCode) yang memulakan sambungan kepada Pelayan MCP.

• **Klien** ialah komponen dalam aplikasi hos yang mengekalkan sambungan satu dengan satu kepada pelayan.

• **Pelayan** ialah program ringan yang mendedahkan keupayaan tertentu.

Protokol ini merangkumi tiga primitif teras yang mewakili keupayaan Pelayan MCP:

• **Alatan**: Ini ialah tindakan atau fungsi tersendiri yang boleh dipanggil oleh ejen AI untuk melaksanakan sesuatu tindakan. Contohnya, perkhidmatan cuaca mungkin menyediakan alatan “dapatkan cuaca”, atau pelayan e-dagang mungkin menyediakan alatan “beli produk”. Pelayan MCP mengiklankan nama, perihalan dan skema input/output bagi setiap alatan dalam senarai keupayaannya.

• **Sumber**: Ini ialah item data atau dokumen baca sahaja yang boleh disediakan oleh pelayan MCP, dan klien boleh mendapatkannya apabila diperlukan. Contohnya termasuk kandungan fail, rekod pangkalan data atau fail log. Sumber boleh berupa teks (seperti kod atau JSON) atau binari (seperti imej atau PDF).

• **Prom**: Ini ialah templat pratakrif yang menyediakan prom yang dicadangkan, sekali gus membolehkan aliran kerja yang lebih kompleks.

### Manfaat MCP

MCP menawarkan kelebihan yang ketara untuk Ejen AI:

• **Penemuan Alatan Dinamik**: Ejen boleh menerima senarai alatan yang tersedia daripada pelayan secara dinamik, berserta perihalan fungsi setiap alatan. Ini berbeza daripada API tradisional, yang selalunya memerlukan pengekodan statik untuk penyepaduan; ini bermakna sebarang perubahan API memerlukan kemas kini kod. MCP menawarkan pendekatan “sepadu sekali”, yang menjadikannya lebih mudah disesuaikan.

• **Saling Kendali antara LLM**: MCP berfungsi merentas LLM yang berbeza, memberikan fleksibiliti untuk menukar model teras bagi menilai prestasi yang lebih baik.

• **Keselamatan Terpiawai**: MCP menyertakan kaedah pengesahan piawai, sekali gus meningkatkan kebolehskalaan apabila menambah akses kepada Pelayan MCP tambahan. Kaedah ini lebih mudah berbanding mengurus kunci dan jenis pengesahan yang berbeza untuk pelbagai API tradisional.

### Contoh MCP

![Rajah MCP](../../../translated_images/ms/mcp-diagram.e4ca1cbd551444a1.webp)

Bayangkan seorang pengguna ingin menempah penerbangan menggunakan pembantu AI yang dikuasakan oleh MCP.

1. **Sambungan**: Pembantu AI (klien MCP) bersambung kepada pelayan MCP yang disediakan oleh syarikat penerbangan.

2. **Penemuan Alatan**: Klien bertanya kepada pelayan MCP syarikat penerbangan itu, “Apakah alatan yang tersedia?” Pelayan membalas dengan alatan seperti “cari penerbangan” dan “tempah penerbangan”.

3. **Pemanggilan Alatan**: Kemudian, anda meminta pembantu AI, “Sila cari penerbangan dari Portland ke Honolulu.” Pembantu AI menggunakan LLMnya untuk mengenal pasti bahawa ia perlu memanggil alatan “cari penerbangan” dan menghantar parameter yang berkaitan (tempat berlepas, destinasi) kepada pelayan MCP.

4. **Pelaksanaan dan Respons**: Pelayan MCP, yang bertindak sebagai pembalut, membuat panggilan sebenar kepada API tempahan dalaman syarikat penerbangan itu. Kemudian, pelayan menerima maklumat penerbangan (cth., data JSON) dan menghantarnya kembali kepada pembantu AI.

5. **Interaksi Lanjutan**: Pembantu AI memaparkan pilihan penerbangan. Setelah anda memilih penerbangan, pembantu itu mungkin memanggil alatan “tempah penerbangan” pada pelayan MCP yang sama untuk melengkapkan tempahan.

## Protokol Ejen-ke-Ejen (A2A)

Walaupun MCP memfokuskan pada penyambungan LLM kepada alatan, protokol **Ejen-ke-Ejen (A2A) ini** melangkah lebih jauh dengan membolehkan komunikasi dan kerjasama antara ejen AI yang berbeza. A2A menghubungkan ejen AI merentasi organisasi, persekitaran dan susunan teknologi yang berbeza untuk menyelesaikan tugasan bersama.

Kita akan meneliti komponen dan manfaat A2A, berserta contoh cara protokol ini boleh digunakan dalam aplikasi perjalanan kita.

Buku nota [travel-agent notebook](./code_samples/11-a2a-agent-framework.ipynb) menyampaikan mesej antara ejen dalam satu proses Python. Ia menggunakan [persediaan kursus standard](../00-course-setup/README.md), bukannya klien atau pelayan A2A.

Untuk menyambung kepada ejen A2A jauh, pasang [keperluan A2A pilihan](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) dalam persekitaran yang sama. Dari akar repositori, jalankan `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. Ini memasang pratonton Microsoft `agent-framework-a2a` penyesuai dan pustaka protokol yang serasi. Lihat `a2a-sdk` untuk [Sambung kepada ejen A2A](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) contoh klien.

### Komponen Teras A2A

A2A memfokuskan pada membolehkan komunikasi antara ejen dan membantu mereka bekerjasama untuk menyelesaikan subtugasan pengguna. Setiap komponen protokol ini menyumbang kepada perkara tersebut:

#### Kad Ejen

Seperti cara pelayan MCP berkongsi senarai alatan, Kad Ejen mengandungi:
- Nama Ejen.
- Perihalan **tentang tugasan umum** yang diselesaikannya.
- Senarai **kemahiran khusus** berserta perihalan untuk membantu ejen lain (atau pengguna manusia) memahami bila dan sebab mereka mahu memanggil ejen tersebut.
- URL Titik Akhir **semasa** ejen
- Versi **serta** keupayaan **ejen** seperti respons penstriman dan pemberitahuan tolak.

#### Pelaksana Ejen

Pelaksana Ejen bertanggungjawab untuk **menyampaikan konteks sembang pengguna kepada ejen jauh**, ejen jauh memerlukannya untuk memahami tugasan yang perlu diselesaikan. Dalam pelayan A2A, ejen menggunakan Model Bahasa Besar (LLM) sendiri untuk menghuraikan permintaan masuk dan melaksanakan tugasan menggunakan alatan dalamannya sendiri.

#### Artifak

Setelah ejen jauh menyelesaikan tugasan yang diminta, hasil kerjanya dihasilkan sebagai artifak. Artifak **mengandungi hasil kerja ejen**, perihalan **tentang perkara yang telah diselesaikan**, dan **konteks teks** yang dihantar melalui protokol. Selepas artifak dihantar, sambungan dengan ejen jauh ditutup sehingga diperlukan semula.

#### Baris Gilir Peristiwa

Komponen ini digunakan untuk **mengendalikan kemas kini dan menyampaikan mesej**. Komponen ini amat penting dalam sistem agentik pengeluaran untuk mengelakkan sambungan antara ejen ditutup sebelum tugasan selesai, terutamanya apabila tugasan mengambil masa yang lama untuk diselesaikan.

### Manfaat A2A

• **Kerjasama yang Dipertingkat**: Ia membolehkan ejen daripada vendor dan platform yang berbeza berinteraksi, berkongsi konteks dan bekerjasama, sekali gus memudahkan automasi lancar merentas sistem yang sebelum ini tidak bersambung.

• **Fleksibiliti Pemilihan Model**: Setiap ejen A2A boleh menentukan LLM yang digunakan untuk mengendalikan permintaannya, sekali gus membolehkan model dioptimumkan atau diperhalus bagi setiap ejen. Ini berbeza daripada satu sambungan LLM dalam sesetengah senario MCP.

• **Pengesahan Terbina Dalam**: Pengesahan disepadukan terus ke dalam protokol A2A, lalu menyediakan rangka kerja keselamatan yang teguh untuk interaksi ejen.

### Contoh A2A

![Rajah A2A](../../../translated_images/ms/A2A-Diagram.8666928d648acc26.webp)

Mari kita kembangkan senario tempahan perjalanan kita, tetapi kali ini dengan menggunakan A2A.

1. **Permintaan Pengguna kepada Berbilang Ejen**: Seorang pengguna berinteraksi dengan klien A2A “Ejen Perjalanan”/yang mungkin berkata, “Sila tempah seluruh perjalanan ke Honolulu untuk minggu depan, termasuk penerbangan, hotel dan kereta sewa.”

2. **Penyelarasan oleh Ejen Perjalanan**: Ejen Perjalanan menerima permintaan yang kompleks ini. Ia menggunakan LLMnya untuk meneliti tugasan dan menentukan bahawa ia perlu berinteraksi dengan ejen khusus yang lain.

3. **Komunikasi antara Ejen**: Ejen Perjalanan kemudian menggunakan protokol A2A untuk menyambung kepada ejen hiliran, seperti “Ejen Syarikat Penerbangan”, “Ejen Hotel” dan “Ejen Kereta Sewa” yang dicipta oleh syarikat yang berbeza.

4. **Pelaksanaan Tugasan yang Diwakilkan**: Ejen Perjalanan menghantar tugasan khusus kepada ejen-ejen khusus ini (cth., “Cari penerbangan ke Honolulu”, “Tempah hotel”, “Sewa kereta”). Setiap ejen khusus ini, yang menjalankan LLMnya sendiri dan menggunakan alatannya sendiri (yang mungkin juga merupakan pelayan MCP), melaksanakan bahagian khusus dalam tempahan tersebut.

5. **Respons yang Disatukan**: Setelah semua ejen hiliran menyelesaikan tugasan mereka, Ejen Perjalanan mengumpulkan hasilnya (butiran penerbangan, pengesahan hotel, tempahan kereta sewa) dan menghantar respons menyeluruh berbentuk sembang kembali kepada pengguna.

## Web Bahasa Semula Jadi (NLWeb)

Laman web telah lama menjadi cara utama pengguna mengakses maklumat dan data di seluruh internet.

Mari kita lihat komponen NLWeb, manfaat NLWeb dan contoh cara NLWeb kita berfungsi dengan meneliti aplikasi perjalanan kita.

### Komponen NLWeb

- **Aplikasi NLWeb (Kod Perkhidmatan Teras)**: Sistem yang memproses soalan bahasa semula jadi. Sistem ini menghubungkan bahagian-bahagian platform yang berbeza untuk menghasilkan respons. Anda boleh menganggapnya sebagai **enjin yang menggerakkan ciri bahasa semula jadi** sesebuah laman web.

- **Protokol NLWeb**: Ini ialah **set peraturan asas untuk interaksi bahasa semula jadi** dengan laman web. Protokol ini menghantar respons dalam format JSON (selalunya menggunakan Schema.org). Tujuannya adalah untuk mewujudkan asas yang ringkas bagi “Web AI”, seperti HTML membolehkan perkongsian dokumen dalam talian.

- **Pelayan MCP (Titik Akhir Model Context Protocol)**: Setiap persediaan NLWeb juga berfungsi sebagai **pelayan MCP**. Ini bermakna ia boleh **berkongsi alatan (seperti kaedah “tanya”) dan data** dengan sistem AI yang lain. Dalam amalan, ini membolehkan ejen AI menggunakan kandungan dan keupayaan laman web, sekali gus menjadikan laman tersebut sebahagian daripada “ekosistem ejen” yang lebih luas.

- **Model Pembenaman**: Model ini digunakan untuk **menukar kandungan laman web kepada perwakilan berangka yang dipanggil vektor** (pembenaman). Vektor ini menangkap makna dengan cara yang boleh dibandingkan dan dicari oleh komputer. Vektor tersebut disimpan dalam pangkalan data khas, dan pengguna boleh memilih model pembenaman yang ingin digunakan.

- **Pangkalan Data Vektor (Mekanisme Pengambilan)**: Pangkalan data ini **menyimpan pembenaman kandungan laman web**. Apabila seseorang mengemukakan soalan, NLWeb menyemak pangkalan data vektor untuk mencari maklumat paling relevan dengan pantas. NLWeb menyediakan senarai kemungkinan jawapan dengan cepat, disusun mengikut keserupaan. NLWeb berfungsi dengan pelbagai sistem storan vektor seperti Qdrant, Snowflake, Milvus, Azure AI Search dan Elasticsearch.

### NLWeb melalui Contoh

![NLWeb](../../../translated_images/ms/nlweb-diagram.c1e2390b310e5fe4.webp)

Pertimbangkan semula laman web tempahan perjalanan kita, tetapi kali ini laman tersebut dikuasakan oleh NLWeb.

1. **Pengingesan Data**: Katalog produk sedia ada laman web perjalanan (cth., senarai penerbangan, perihalan hotel, pakej lawatan) diformat menggunakan Schema.org atau dimuatkan melalui suapan RSS. Alatan NLWeb menyerap data berstruktur ini, mencipta pembenaman dan menyimpannya dalam pangkalan data vektor setempat atau jauh.

2. **Pertanyaan Bahasa Semula Jadi (Manusia)**: Pengguna melawat laman web itu dan, daripada menelusuri menu, menaip dalam antara muka sembang: “Cari hotel mesra keluarga di Honolulu yang mempunyai kolam renang untuk minggu depan.”

3. **Pemprosesan NLWeb**: Aplikasi NLWeb menerima pertanyaan ini. Aplikasi tersebut menghantar pertanyaan itu kepada LLM untuk difahami dan pada masa yang sama mencari senarai hotel yang berkaitan dalam pangkalan data vektornya.

4. **Hasil yang Tepat**: LLM membantu mentafsir hasil carian daripada pangkalan data, mengenal pasti padanan terbaik berdasarkan kriteria “mesra keluarga”, “kolam renang” dan “Honolulu”, kemudian memformatkan respons dalam bahasa semula jadi. Yang penting, respons tersebut merujuk kepada hotel sebenar dalam katalog laman web, sekali gus mengelakkan maklumat rekaan.

5. **Interaksi Ejen AI**: Oleh sebab NLWeb berfungsi sebagai pelayan MCP, ejen perjalanan AI luaran juga boleh menyambung kepada tika NLWeb laman web ini. Ejen AI tersebut kemudian boleh menggunakan `ask` kaedah MCP untuk membuat pertanyaan terus kepada laman web: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. Tika NLWeb akan memprosesnya dengan menggunakan pangkalan data maklumat restorannya (jika dimuatkan), dan memulangkan respons JSON berstruktur.

### Ada Lagi Soalan tentang MCP/A2A/NLWeb?

Sertai [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) untuk bertemu pelajar lain, menghadiri sesi waktu pejabat dan mendapatkan jawapan kepada soalan anda tentang Ejen AI.

## Sumber

- [MCP untuk Pemula](https://aka.ms/mcp-for-beginners)  
- [Alat MCP Agent Framework](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Migrasi ke MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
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