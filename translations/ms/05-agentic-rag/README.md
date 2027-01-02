[![Agentic RAG](../../../translated_images/ms/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Klik imej di atas untuk menonton video pelajaran ini)_

# Agentic RAG

Pelajaran ini memberikan gambaran menyeluruh tentang Penjanaan Diperkukuh Capaian Agentik (Agentic RAG), paradigma AI yang sedang berkembang apabila model bahasa besar (LLM) merancang langkah seterusnya secara autonomi sambil mendapatkan maklumat daripada sumber luaran. Tidak seperti corak capaian-kemudian-baca yang statik, Agentic RAG melibatkan panggilan berulang kepada LLM, yang diselang-selikan dengan panggilan alat atau fungsi serta output berstruktur. Sistem menilai hasil, memperhalus pertanyaan, menggunakan alat tambahan jika perlu, dan meneruskan kitaran ini sehingga penyelesaian yang memuaskan dicapai.

## Pengenalan

Untuk [buku nota Python](./code_samples/05-python-agent-framework.ipynb), lengkapkan [persediaan buku nota Foundry](../00-course-setup/README.md#verify-your-setup). Pangkalan pengetahuannya berada dalam memori: tiada perkhidmatan, indeks atau kunci Azure AI Search diperlukan.

Pelajaran ini merangkumi

- **Memahami Agentic RAG:**  Ketahui tentang paradigma AI yang sedang berkembang, iaitu model bahasa besar (LLM) merancang langkah seterusnya secara autonomi sambil mendapatkan maklumat daripada sumber data luaran.
- **Memahami Gaya Pembuat-Penyemak Berulang:** Memahami gelung panggilan berulang kepada LLM, yang diselang-selikan dengan panggilan alat atau fungsi serta output berstruktur, yang direka untuk meningkatkan ketepatan dan mengendalikan pertanyaan yang cacat.
- **Meneroka Aplikasi Praktikal:** Kenal pasti senario yang sesuai untuk Agentic RAG, seperti persekitaran yang mengutamakan ketepatan, interaksi pangkalan data yang kompleks dan aliran kerja yang panjang.

## Matlamat Pembelajaran

Selepas melengkapkan pelajaran ini, anda akan mengetahui cara/memahami:

- **Memahami Agentic RAG:** Ketahui tentang paradigma AI yang sedang berkembang, iaitu model bahasa besar (LLM) merancang langkah seterusnya secara autonomi sambil mendapatkan maklumat daripada sumber data luaran.
- **Gaya Pembuat-Penyemak Berulang:** Memahami konsep gelung panggilan berulang kepada LLM, yang diselang-selikan dengan panggilan alat atau fungsi serta output berstruktur, yang direka untuk meningkatkan ketepatan dan mengendalikan pertanyaan yang cacat.
- **Menguasai Proses Penaakulan:** Memahami keupayaan sistem untuk menguasai proses penaakulannya sendiri, dengan membuat keputusan tentang cara menangani masalah tanpa bergantung pada laluan yang telah ditetapkan.
- **Aliran Kerja:** Memahami cara model agentik secara bebas memutuskan untuk mendapatkan laporan trend pasaran, mengenal pasti data pesaing, mengaitkan metrik jualan dalaman, mensintesis dapatan dan menilai strategi.
- **Gelung Berulang, Integrasi Alat dan Memori:** Ketahui tentang kebergantungan sistem pada corak interaksi berulang, dengan mengekalkan keadaan dan memori merentas langkah bagi mengelakkan gelung berulang dan membuat keputusan yang bermaklumat.
- **Mengendalikan Mod Kegagalan dan Pembetulan Kendiri:** Terokai mekanisme pembetulan kendiri sistem yang mantap, termasuk mengulang dan membuat pertanyaan semula, menggunakan alat diagnostik serta mendapatkan bantuan manusia sebagai pilihan terakhir.
- **Batasan Keagenan:** Memahami batasan Agentic RAG, dengan memberi tumpuan pada autonomi khusus domain, kebergantungan pada infrastruktur dan pematuhan terhadap had keselamatan.
- **Kes Penggunaan Praktikal dan Nilai:** Kenal pasti senario yang sesuai untuk Agentic RAG, seperti persekitaran yang mengutamakan ketepatan, interaksi pangkalan data yang kompleks dan aliran kerja yang panjang.
- **Tadbir Urus, Ketelusan dan Kepercayaan:** Ketahui kepentingan tadbir urus dan ketelusan, termasuk penaakulan yang boleh dijelaskan, kawalan berat sebelah dan pengawasan manusia.

## Apakah itu Agentic RAG?

Penjanaan Diperkukuh Capaian Agentik (Agentic RAG) ialah paradigma AI yang sedang berkembang apabila model bahasa besar (LLM) merancang langkah seterusnya secara autonomi sambil mendapatkan maklumat daripada sumber luaran. Tidak seperti corak capaian-kemudian-baca yang statik, Agentic RAG melibatkan panggilan berulang kepada LLM, yang diselang-selikan dengan panggilan alat atau fungsi serta output berstruktur. Sistem menilai hasil, memperhalus pertanyaan, menggunakan alat tambahan jika perlu, dan meneruskan kitaran ini sehingga penyelesaian yang memuaskan dicapai. Gaya “pembuat-penyemak” berulang ini meningkatkan ketepatan, mengendalikan pertanyaan yang cacat dan memastikan hasil yang berkualiti tinggi.

Sistem menguasai proses penaakulannya secara aktif dengan menulis semula pertanyaan yang gagal, memilih kaedah capaian yang berbeza dan mengintegrasikan berbilang alat—seperti carian vektor dalam Azure AI Search, pangkalan data SQL atau API tersuai—sebelum memuktamadkan jawapannya. Ciri yang membezakan sistem agentik ialah keupayaannya untuk menguasai proses penaakulannya sendiri. Pelaksanaan RAG tradisional bergantung pada laluan yang telah ditetapkan, tetapi sistem agentik menentukan urutan langkah secara autonomi berdasarkan kualiti maklumat yang ditemuinya.

## Takrifan Penjanaan Diperkukuh Capaian Agentik (Agentic RAG)

Penjanaan Diperkukuh Capaian Agentik (Agentic RAG) ialah paradigma yang sedang berkembang dalam pembangunan AI, yang membolehkan LLM bukan sahaja mendapatkan maklumat daripada sumber data luaran, malah merancang langkah seterusnya secara autonomi. Tidak seperti corak capaian-kemudian-baca yang statik atau jujukan gesaan yang ditulis dengan teliti, Agentic RAG melibatkan gelung panggilan berulang kepada LLM, yang diselang-selikan dengan panggilan alat atau fungsi serta output berstruktur. Pada setiap giliran, sistem menilai hasil yang diperoleh, memutuskan sama ada pertanyaannya perlu diperhalus, menggunakan alat tambahan jika perlu, dan meneruskan kitaran ini sehingga penyelesaian yang memuaskan dicapai.

Gaya operasi “pembuat-penyemak” berulang ini direka untuk meningkatkan ketepatan, mengendalikan pertanyaan yang cacat kepada pangkalan data berstruktur (contohnya NL2SQL), serta memastikan hasil yang seimbang dan berkualiti tinggi. Daripada bergantung semata-mata pada rangkaian gesaan yang direka dengan teliti, sistem menguasai proses penaakulannya secara aktif. Sistem boleh menulis semula pertanyaan yang gagal, memilih kaedah capaian yang berbeza dan mengintegrasikan berbilang alat—seperti carian vektor dalam Azure AI Search, pangkalan data SQL atau API tersuai—sebelum memuktamadkan jawapannya. Ini menghapuskan keperluan untuk rangka kerja penyelarasan yang terlalu kompleks. Sebaliknya, gelung yang agak ringkas, “panggilan LLM → penggunaan alat → panggilan LLM → …”, dapat menghasilkan output yang canggih dan berasas kukuh.

![Gelung Teras Agentic RAG](../../../translated_images/ms/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Menguasai Proses Penaakulan

Ciri yang membezakan sistem “agentik” ialah keupayaannya untuk menguasai proses penaakulannya sendiri. Pelaksanaan RAG tradisional sering bergantung pada manusia untuk menentukan laluan bagi model terlebih dahulu: rantaian pemikiran yang menggariskan perkara yang perlu dicapai dan bila.
Namun, apabila sistem benar-benar agentik, sistem itu menentukan sendiri cara menangani masalah. Sistem bukan sekadar melaksanakan skrip; sistem secara autonomi menentukan urutan langkah berdasarkan kualiti maklumat yang ditemuinya.
Contohnya, jika diminta menghasilkan strategi pelancaran produk, sistem tidak bergantung semata-mata pada gesaan yang menerangkan keseluruhan aliran kerja penyelidikan dan pembuatan keputusan. Sebaliknya, model agentik secara bebas memutuskan untuk:

1. Mendapatkan laporan trend pasaran semasa menggunakan Bing Web Grounding
2. Mengenal pasti data pesaing yang berkaitan menggunakan Azure AI Search.
3.	Mengaitkan metrik jualan dalaman bersejarah menggunakan Azure SQL Database.
4. Mensintesis dapatan menjadi strategi yang koheren, yang diselaraskan melalui Azure OpenAI Service.
5.	Menilai strategi untuk mengesan jurang atau ketidakselarasan, lalu mencetuskan satu lagi pusingan capaian jika perlu.
Semua langkah ini—memperhalus pertanyaan, memilih sumber dan mengulang sehingga model “berpuas hati” dengan jawapan—ditentukan oleh model, bukannya ditetapkan terlebih dahulu oleh manusia.

## Gelung Berulang, Integrasi Alat dan Memori

![Seni Bina Integrasi Alat](../../../translated_images/ms/tool-integration.0f569710b5c17c10.webp)

Sistem agentik bergantung pada corak interaksi berulang:

- **Panggilan Awal:** Matlamat pengguna (iaitu gesaan pengguna) dikemukakan kepada LLM.
- **Penggunaan Alat:** Jika model mengenal pasti maklumat yang tiada atau arahan yang samar, model memilih alat atau kaedah capaian—seperti pertanyaan pangkalan data vektor (contohnya Azure AI Search Hybrid Search untuk mencari data peribadi) atau panggilan SQL berstruktur—untuk mengumpulkan lebih banyak konteks.
- **Penilaian dan Penghalusan:** Selepas menyemak data yang dikembalikan, model memutuskan sama ada maklumat itu mencukupi. Jika tidak, model memperhalus pertanyaan, mencuba alat lain atau melaraskan pendekatannya.
- **Ulang Sehingga Berpuas Hati:** Kitaran ini berterusan sehingga model menentukan bahawa model mempunyai kejelasan dan bukti yang mencukupi untuk memberikan respons akhir yang berasas kukuh.
- **Memori dan Keadaan:** Oleh sebab sistem mengekalkan keadaan dan memori merentas langkah, sistem boleh mengingati percubaan terdahulu serta hasilnya, sekali gus mengelakkan gelung berulang dan membolehkan keputusan yang lebih bermaklumat dibuat sepanjang proses.

Lama-kelamaan, hal ini mewujudkan kefahaman yang berkembang, membolehkan model mengendalikan tugas kompleks berbilang langkah tanpa memerlukan manusia campur tangan atau mengubah suai gesaan secara berterusan.

## Mengendalikan Mod Kegagalan dan Pembetulan Kendiri

Autonomi Agentic RAG turut merangkumi mekanisme pembetulan kendiri yang mantap. Apabila sistem menemui jalan buntu—seperti mendapatkan dokumen yang tidak berkaitan atau menemui pertanyaan yang cacat—sistem boleh:

- **Mengulang dan Membuat Pertanyaan Semula:** Daripada memberikan respons yang kurang bernilai, model mencuba strategi carian baharu, menulis semula pertanyaan pangkalan data atau meneliti set data alternatif.
- **Menggunakan Alat Diagnostik:** Sistem mungkin menggunakan fungsi tambahan yang direka untuk membantunya menyahpepijat langkah penaakulan atau mengesahkan ketepatan data yang dicapai. Alat seperti Azure AI Tracing penting untuk membolehkan kebolehcerapan dan pemantauan yang mantap.
- **Mendapatkan Pengawasan Manusia:** Bagi senario berisiko tinggi atau yang berulang kali gagal, model mungkin menandakan ketidakpastian dan meminta panduan manusia. Setelah manusia memberikan maklum balas pembetulan, model boleh menerapkan pengajaran itu pada masa hadapan.

Pendekatan berulang dan dinamik ini membolehkan model terus bertambah baik, memastikan sistem bukan sekadar sistem sekali cuba, tetapi sistem yang belajar daripada kesilapannya dalam sesi tertentu.

![Mekanisme Pembetulan Kendiri](../../../translated_images/ms/self-correction.da87f3783b7f174b.webp)

## Batasan Keagenan

Walaupun mempunyai autonomi dalam sesuatu tugas, Agentic RAG tidak sama dengan Kecerdasan Am Buatan. Keupayaan “agentik”nya terhad kepada alat, sumber data dan dasar yang disediakan oleh pembangun manusia. Sistem tidak boleh mencipta alatnya sendiri atau melangkaui sempadan domain yang telah ditetapkan. Sebaliknya, kelebihan sistem ini ialah keupayaannya menyelaraskan sumber yang tersedia secara dinamik.
Perbezaan utama berbanding bentuk AI yang lebih maju termasuk:

1. **Autonomi Khusus Domain:** Sistem Agentic RAG menumpukan pada pencapaian matlamat yang ditentukan pengguna dalam domain yang diketahui, dengan menggunakan strategi seperti penulisan semula pertanyaan atau pemilihan alat untuk meningkatkan hasil.
2. **Bergantung pada Infrastruktur:** Keupayaan sistem bergantung pada alat dan data yang diintegrasikan oleh pembangun. Sistem tidak boleh melangkaui batasan ini tanpa campur tangan manusia.
3. **Mematuhi Had Keselamatan:** Garis panduan etika, peraturan pematuhan dan dasar perniagaan kekal sangat penting. Kebebasan ejen sentiasa dibatasi oleh langkah keselamatan dan mekanisme pengawasan (harap begitu?)

## Kes Penggunaan Praktikal dan Nilai

Agentic RAG amat sesuai untuk senario yang memerlukan penghalusan berulang dan ketepatan:

1. **Persekitaran yang Mengutamakan Ketepatan:** Dalam semakan pematuhan, analisis kawal selia atau penyelidikan undang-undang, model agentik boleh berulang kali mengesahkan fakta, merujuk berbilang sumber dan menulis semula pertanyaan sehingga menghasilkan jawapan yang disemak dengan teliti.
2. **Interaksi Pangkalan Data yang Kompleks:** Apabila mengendalikan data berstruktur yang pertanyaannya mungkin kerap gagal atau perlu dilaraskan, sistem boleh memperhalus pertanyaan secara autonomi menggunakan Azure SQL atau Microsoft Fabric OneLake, bagi memastikan hasil capaian akhir sepadan dengan maksud pengguna.
3. **Aliran Kerja yang Panjang:** Sesi yang berlangsung lebih lama mungkin berkembang apabila maklumat baharu muncul. Agentic RAG boleh terus memasukkan data baharu dan mengubah strategi sambil mempelajari lebih lanjut tentang ruang masalah.

## Tadbir Urus, Ketelusan dan Kepercayaan

Apabila sistem ini semakin autonomi dalam penaakulannya, tadbir urus dan ketelusan menjadi sangat penting:

- **Penaakulan yang Boleh Dijelaskan:** Model boleh menyediakan jejak audit bagi pertanyaan yang dibuat, sumber yang dirujuk dan langkah penaakulan yang diambil untuk mencapai kesimpulan. Alat seperti Azure AI Content Safety dan Azure AI Tracing / GenAIOps boleh membantu mengekalkan ketelusan dan mengurangkan risiko.
- **Kawalan Berat Sebelah dan Capaian Seimbang:** Pembangun boleh melaraskan strategi capaian bagi memastikan sumber data yang seimbang dan mewakili dipertimbangkan, serta mengaudit output secara berkala untuk mengesan berat sebelah atau corak yang menyimpang menggunakan model tersuai untuk organisasi sains data lanjutan yang menggunakan Azure Machine Learning.
- **Pengawasan Manusia dan Pematuhan:** Bagi tugas yang sensitif, semakan manusia kekal penting. Agentic RAG tidak menggantikan pertimbangan manusia dalam keputusan berisiko tinggi—sebaliknya, ia mempertingkat pertimbangan itu dengan menyediakan pilihan yang disemak dengan lebih teliti.

Alat yang menyediakan rekod tindakan yang jelas amat penting. Tanpanya, menyahpepijat proses berbilang langkah boleh menjadi sangat sukar. Lihat contoh berikut daripada Literal AI (syarikat di sebalik Chainlit) untuk pelaksanaan ejen:

![ContohAgentRun](../../../translated_images/ms/AgentRunExample.471a94bc40cbdc0c.webp)

## Kesimpulan

Agentic RAG merupakan evolusi semula jadi dalam cara sistem AI mengendalikan tugas yang kompleks dan intensif data. Dengan menggunakan corak interaksi berulang, memilih alat secara autonomi dan memperhalus pertanyaan sehingga memperoleh hasil berkualiti tinggi, sistem ini melangkaui kepatuhan terhadap gesaan statik lalu menjadi pembuat keputusan yang lebih adaptif dan peka konteks. Walaupun masih dibatasi oleh infrastruktur dan garis panduan etika yang ditentukan manusia, keupayaan agentik ini membolehkan interaksi AI yang lebih kaya, dinamik dan akhirnya lebih berguna untuk perusahaan serta pengguna akhir.

### Ada Lagi Soalan tentang Agentic RAG?

Sertai [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) untuk berkenalan dengan pelajar lain, menghadiri sesi waktu pejabat dan mendapatkan jawapan kepada soalan anda tentang Ejen AI.

## Sumber Tambahan

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Laksanakan Penjanaan Diperkukuh Capaian (RAG) dengan Azure OpenAI Service: Ketahui cara menggunakan data anda sendiri dengan Azure OpenAI Service. Modul Microsoft Learn ini menyediakan panduan menyeluruh tentang pelaksanaan RAG</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Penilaian dan kebolehcerapan dalam Microsoft Foundry</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Apakah itu Agentic RAG | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">Agentic RAG: Panduan Lengkap tentang Penjanaan Diperkukuh Capaian Berasaskan Ejen – Berita daripada Generation RAG</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">RAG Agentik: tingkatkan keupayaan RAG anda dengan perumusan semula pertanyaan dan pertanyaan kendiri! Buku Masakan AI Sumber Terbuka Hugging Face</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Menambahkan Lapisan Agentik pada RAG</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">Masa Depan Pembantu Pengetahuan: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Cara Membina Sistem RAG Agentik</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Menggunakan Microsoft Foundry Agent Service untuk menskalakan ejen AI anda</a>

### Kertas Akademik

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: Penambahbaikan Berulang dengan Maklum Balas Kendiri</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: Ejen Bahasa dengan Pembelajaran Pengukuhan Verbal</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: Model Bahasa Besar Boleh Membetulkan Kendiri dengan Kritikan Interaktif Alat</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Penjanaan Dipertingkat Pengambilan Agentik: Tinjauan tentang RAG Agentik</a>

## Menguji Ejen Ini Secara Ringkas (Pilihan)

Selepas anda mempelajari cara menggunakan ejen dalam [Pelajaran 16](../16-deploying-scalable-agents/README.md), anda boleh menjalankan ujian ringkas terhadap ejen dalam pelajaran ini `TravelRAGAgent` — dengan memastikan jawapannya kekal berpandukan pangkalan pengetahuan — menggunakan [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Lihat [`tests/README.md`](../tests/README.md) untuk mengetahui cara menjalankannya.

## Pelajaran Sebelumnya

[Corak Reka Bentuk Penggunaan Alat](../04-tool-use/README.md)

## Pelajaran Seterusnya

[Membina Ejen AI yang Boleh Dipercayai](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->