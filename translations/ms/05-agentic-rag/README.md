[![RAG Agentik](../../../translated_images/ms/lesson-5-thumbnail.20ba9d0c0ae64fae.webp)](https://youtu.be/WcjAARvdL7I?si=BCgwjwFb2yCkEhR9)

> _(Klik imej di atas untuk menonton video pelajaran ini)_

# RAG Agentik

Pelajaran ini memberikan gambaran menyeluruh tentang Penjanaan Dipertingkatkan Pengambilan Agentik (RAG Agentik), suatu paradigma AI baharu yang membolehkan model bahasa besar (LLM) merancang langkah seterusnya secara autonomi sambil mendapatkan maklumat daripada sumber luaran. Tidak seperti corak statik mendapatkan maklumat kemudian membacanya, RAG Agentik melibatkan panggilan berulang kepada LLM, berselang-seli dengan panggilan alat atau fungsi dan output berstruktur. Sistem ini menilai hasil, memperhalus pertanyaan, menggunakan alat tambahan jika perlu dan meneruskan kitaran ini sehingga penyelesaian yang memuaskan dicapai.

## Pengenalan

Untuk [notebook Python](./code_samples/05-python-agent-framework.ipynb), lengkapkan [persediaan notebook Foundry](../00-course-setup/README.md#verify-your-setup). Pangkalan pengetahuannya berada dalam memori: perkhidmatan, indeks atau kunci Azure AI Search tidak diperlukan.

Pelajaran ini akan merangkumi

- **Memahami RAG Agentik:** Ketahui tentang paradigma AI baharu yang membolehkan model bahasa besar (LLM) merancang langkah seterusnya secara autonomi sambil mendapatkan maklumat daripada sumber data luaran.
- **Memahami Gaya Pembuat-Pemeriksa Berulang:** Fahami gelung panggilan berulang kepada LLM, berselang-seli dengan panggilan alat atau fungsi dan output berstruktur, yang direka untuk meningkatkan ketepatan dan menangani pertanyaan yang cacat.
- **Meneroka Aplikasi Praktikal:** Kenal pasti senario yang sesuai untuk RAG Agentik, seperti persekitaran yang mengutamakan ketepatan, interaksi pangkalan data yang kompleks dan aliran kerja yang berpanjangan.

## Matlamat Pembelajaran

Selepas melengkapkan pelajaran ini, anda akan mengetahui cara untuk/memahami:

- **Memahami RAG Agentik:** Ketahui tentang paradigma AI baharu yang membolehkan model bahasa besar (LLM) merancang langkah seterusnya secara autonomi sambil mendapatkan maklumat daripada sumber data luaran.
- **Gaya Pembuat-Pemeriksa Berulang:** Fahami konsep gelung panggilan berulang kepada LLM, berselang-seli dengan panggilan alat atau fungsi dan output berstruktur, yang direka untuk meningkatkan ketepatan dan menangani pertanyaan yang cacat.
- **Menguasai Proses Penaakulan:** Fahami keupayaan sistem untuk menguasai proses penaakulannya sendiri, dengan membuat keputusan tentang cara menangani masalah tanpa bergantung pada laluan yang telah ditetapkan.
- **Aliran Kerja:** Fahami cara model agentik membuat keputusan secara bebas untuk mendapatkan laporan trend pasaran, mengenal pasti data pesaing, mengaitkan metrik jualan dalaman, mensintesis dapatan dan menilai strategi.
- **Gelung Berulang, Penyepaduan Alat dan Memori:** Ketahui tentang pergantungan sistem pada corak interaksi berulang, dengan mengekalkan keadaan dan memori merentas langkah untuk mengelakkan gelung berulang dan membuat keputusan yang termaklum.
- **Mengendalikan Mod Kegagalan dan Pembetulan Kendiri:** Terokai mekanisme pembetulan kendiri sistem yang teguh, termasuk mengulang dan membuat pertanyaan semula, menggunakan alat diagnostik dan mendapatkan bantuan manusia.
- **Batasan Keagenan:** Fahami batasan RAG Agentik, dengan tumpuan pada autonomi khusus domain, kebergantungan pada infrastruktur dan pematuhan kepada garis panduan.
- **Kes Penggunaan Praktikal dan Nilai:** Kenal pasti senario yang sesuai untuk RAG Agentik, seperti persekitaran yang mengutamakan ketepatan, interaksi pangkalan data yang kompleks dan aliran kerja yang berpanjangan.
- **Tadbir Urus, Ketelusan dan Kepercayaan:** Ketahui tentang kepentingan tadbir urus dan ketelusan, termasuk penaakulan yang boleh dijelaskan, kawalan berat sebelah dan pengawasan manusia.

## Apakah itu RAG Agentik?

Penjanaan Dipertingkatkan Pengambilan Agentik (RAG Agentik) ialah paradigma AI baharu yang membolehkan model bahasa besar (LLM) merancang langkah seterusnya secara autonomi sambil mendapatkan maklumat daripada sumber luaran. Tidak seperti corak statik mendapatkan maklumat kemudian membacanya, RAG Agentik melibatkan panggilan berulang kepada LLM, berselang-seli dengan panggilan alat atau fungsi dan output berstruktur. Sistem ini menilai hasil, memperhalus pertanyaan, menggunakan alat tambahan jika perlu dan meneruskan kitaran ini sehingga penyelesaian yang memuaskan dicapai. Gaya “pembuat-pemeriksa” berulang ini meningkatkan ketepatan, menangani pertanyaan yang cacat dan memastikan hasil berkualiti tinggi.

Sistem ini secara aktif menguasai proses penaakulannya sendiri, menulis semula pertanyaan yang gagal, memilih kaedah mendapatkan maklumat yang berbeza dan menyepadukan berbilang alat—seperti carian vektor dalam Azure AI Search, pangkalan data SQL atau API tersuai—sebelum memuktamadkan jawapannya. Ciri yang membezakan sistem agentik ialah keupayaannya untuk menguasai proses penaakulannya sendiri. Pelaksanaan RAG tradisional bergantung pada laluan yang telah ditetapkan, tetapi sistem agentik menentukan urutan langkah secara autonomi berdasarkan kualiti maklumat yang ditemuinya.

## Mentakrifkan Penjanaan Dipertingkatkan Pengambilan Agentik (RAG Agentik)

Penjanaan Dipertingkatkan Pengambilan Agentik (RAG Agentik) ialah paradigma baharu dalam pembangunan AI yang membolehkan LLM bukan sahaja mendapatkan maklumat daripada sumber data luaran, tetapi juga merancang langkah seterusnya secara autonomi. Tidak seperti corak statik mendapatkan maklumat kemudian membacanya atau urutan gesaan yang ditulis dengan teliti, RAG Agentik melibatkan gelung panggilan berulang kepada LLM, berselang-seli dengan panggilan alat atau fungsi dan output berstruktur. Pada setiap giliran, sistem menilai hasil yang diperoleh, memutuskan sama ada pertanyaannya perlu diperhalus, menggunakan alat tambahan jika perlu dan meneruskan kitaran ini sehingga mencapai penyelesaian yang memuaskan.

Gaya operasi “pembuat-pemeriksa” berulang ini direka untuk meningkatkan ketepatan, menangani pertanyaan yang cacat kepada pangkalan data berstruktur (cth. NL2SQL) dan memastikan hasil yang seimbang serta berkualiti tinggi. Daripada bergantung semata-mata pada rantaian gesaan yang direka dengan teliti, sistem ini secara aktif menguasai proses penaakulannya sendiri. Sistem boleh menulis semula pertanyaan yang gagal, memilih kaedah mendapatkan maklumat yang berbeza dan menyepadukan berbilang alat—seperti carian vektor dalam Azure AI Search, pangkalan data SQL atau API tersuai—sebelum memuktamadkan jawapannya. Ini menghapuskan keperluan untuk rangka kerja pengorkestrasian yang terlalu kompleks. Sebaliknya, gelung yang agak ringkas, “panggilan LLM → penggunaan alat → panggilan LLM → …”, boleh menghasilkan output yang canggih dan berlandaskan maklumat.

![Gelung Teras RAG Agentik](../../../translated_images/ms/agentic-rag-core-loop.c8f4b85c26920f71.webp)

## Menguasai Proses Penaakulan

Ciri pembeza yang menjadikan sistem “agentik” ialah keupayaannya untuk menguasai proses penaakulannya sendiri. Pelaksanaan RAG tradisional sering bergantung pada manusia untuk menentukan laluan bagi model: rantaian pemikiran yang menggariskan perkara yang perlu diperoleh dan bila perlu mendapatkannya.
Namun, apabila sistem benar-benar agentik, sistem itu membuat keputusan sendiri tentang cara menangani masalah. Sistem itu bukan sekadar melaksanakan skrip; sistem itu menentukan urutan langkah secara autonomi berdasarkan kualiti maklumat yang ditemuinya.
Sebagai contoh, jika diminta menghasilkan strategi pelancaran produk, sistem itu tidak bergantung semata-mata pada gesaan yang memperincikan keseluruhan aliran kerja penyelidikan dan pembuatan keputusan. Sebaliknya, model agentik membuat keputusan sendiri untuk:

1. Mendapatkan laporan trend pasaran terkini menggunakan Bing Web Grounding
2. Mengenal pasti data pesaing yang berkaitan menggunakan Azure AI Search.
3.	Mengaitkan metrik jualan dalaman yang bersejarah menggunakan Azure SQL Database.
4. Mensintesis dapatan menjadi strategi yang padu, diorkestrasikan melalui Azure OpenAI Service.
5.	Menilai strategi untuk mengenal pasti jurang atau ketidakselarasan, lalu mencetuskan satu lagi pusingan mendapatkan maklumat jika perlu.
Semua langkah ini—memperhalus pertanyaan, memilih sumber dan mengulang sehingga “berpuas hati” dengan jawapan—ditentukan oleh model, bukannya diprasipkan oleh manusia.

## Gelung Berulang, Penyepaduan Alat dan Memori

![Seni Bina Penyepaduan Alat](../../../translated_images/ms/tool-integration.0f569710b5c17c10.webp)

Sistem agentik bergantung pada corak interaksi berulang:

- **Panggilan Awal:** Matlamat pengguna (iaitu gesaan pengguna) diberikan kepada LLM.
- **Penggunaan Alat:** Jika model mengenal pasti maklumat yang tiada atau arahan yang samar-samar, model memilih alat atau kaedah mendapatkan maklumat—seperti pertanyaan pangkalan data vektor (cth. carian Hibrid Azure AI Search terhadap data peribadi) atau panggilan SQL berstruktur—untuk mengumpulkan lebih banyak konteks.
- **Penilaian & Pemurnian:** Selepas menyemak data yang dikembalikan, model memutuskan sama ada maklumat itu mencukupi. Jika tidak, model memperhalus pertanyaan, mencuba alat lain atau melaraskan pendekatannya.
- **Ulang Sehingga Berpuas Hati:** Kitaran ini berterusan sehingga model menentukan bahawa maklumat dan bukti yang mencukupi telah diperoleh untuk memberikan jawapan akhir yang bernas.
- **Memori & Keadaan:** Oleh sebab sistem mengekalkan keadaan dan memori merentas langkah, sistem boleh mengingati percubaan terdahulu serta hasilnya, mengelakkan gelung berulang dan membuat keputusan yang lebih termaklum sepanjang proses.

Lama-kelamaan, hal ini mewujudkan pemahaman yang berkembang, membolehkan model menavigasi tugasan kompleks yang melibatkan berbilang langkah tanpa memerlukan manusia campur tangan atau mengubah suai gesaan secara berterusan.

## Mengendalikan Mod Kegagalan dan Pembetulan Kendiri

Autonomi RAG Agentik turut merangkumi mekanisme pembetulan kendiri yang teguh. Apabila sistem menemui jalan buntu—seperti mendapatkan dokumen yang tidak berkaitan atau menemui pertanyaan yang cacat—sistem boleh:

- **Mengulang dan Membuat Pertanyaan Semula:** Daripada memberikan respons yang kurang bernilai, model mencuba strategi carian baharu, menulis semula pertanyaan pangkalan data atau melihat set data alternatif.
- **Menggunakan Alat Diagnostik:** Sistem mungkin menggunakan fungsi tambahan yang direka untuk membantu menyahpepijat langkah penaakulannya atau mengesahkan ketepatan data yang diperoleh. Alat seperti Azure AI Tracing akan menjadi penting untuk membolehkan kebolehcerapan dan pemantauan yang teguh.
- **Mendapatkan Pengawasan Manusia:** Untuk senario berisiko tinggi atau kegagalan berulang, model mungkin menandakan ketidakpastian dan meminta panduan manusia. Setelah manusia memberikan maklum balas pembetulan, model boleh menerapkan pengajaran itu pada masa hadapan.

Pendekatan berulang dan dinamik ini membolehkan model terus bertambah baik, memastikan sistem bukan sekadar sistem sekali guna, tetapi sistem yang belajar daripada kesilapannya sepanjang sesi.

![Mekanisme Pembetulan Kendiri](../../../translated_images/ms/self-correction.da87f3783b7f174b.webp)

## Batasan Keagenan

Walaupun bersifat autonomi dalam sesuatu tugasan, RAG Agentik tidak setara dengan Kecerdasan Am Buatan. Keupayaan “agentik”nya terhad kepada alat, sumber data dan dasar yang disediakan oleh pembangun manusia. Sistem ini tidak boleh mencipta alat sendiri atau melangkaui sempadan domain yang telah ditetapkan. Sebaliknya, sistem ini cemerlang dalam mengorkestrasikan sumber yang tersedia secara dinamik.
Perbezaan utama berbanding bentuk AI yang lebih maju termasuk:

1. **Autonomi Khusus Domain:** Sistem RAG Agentik tertumpu pada pencapaian matlamat yang ditentukan pengguna dalam domain yang diketahui, dengan menggunakan strategi seperti penulisan semula pertanyaan atau pemilihan alat untuk meningkatkan hasil.
2. **Bergantung pada Infrastruktur:** Keupayaan sistem bergantung pada alat dan data yang disepadukan oleh pembangun. Sistem tidak boleh melangkaui batasan ini tanpa campur tangan manusia.
3. **Pematuhan kepada Garis Panduan:** Garis panduan etika, peraturan pematuhan dan dasar perniagaan kekal sangat penting. Kebebasan agen sentiasa dikekang oleh langkah keselamatan dan mekanisme pengawasan (harap-harap?)

## Kes Penggunaan Praktikal dan Nilai

RAG Agentik cemerlang dalam senario yang memerlukan pemurnian berulang dan ketepatan:

1. **Persekitaran yang Mengutamakan Ketepatan:** Dalam semakan pematuhan, analisis kawal selia atau penyelidikan undang-undang, model agentik boleh mengesahkan fakta berulang kali, merujuk berbilang sumber dan menulis semula pertanyaan sehingga menghasilkan jawapan yang disemak dengan teliti.
2. **Interaksi Pangkalan Data yang Kompleks:** Apabila berurusan dengan data berstruktur yang pertanyaannya kerap gagal atau perlu dilaraskan, sistem boleh memperhalus pertanyaannya secara autonomi menggunakan Azure SQL atau Microsoft Fabric OneLake, bagi memastikan hasil perolehan akhir selaras dengan hasrat pengguna.
3. **Aliran Kerja yang Berpanjangan:** Sesi yang berjalan lebih lama mungkin berubah apabila maklumat baharu muncul. RAG Agentik boleh terus menggabungkan data baharu dan mengubah strategi apabila sistem mempelajari lebih banyak perkara tentang ruang masalah.

## Tadbir Urus, Ketelusan dan Kepercayaan

Apabila sistem ini menjadi lebih autonomi dalam penaakulannya, tadbir urus dan ketelusan amat penting:

- **Penaakulan yang Boleh Dijelaskan:** Model boleh menyediakan jejak audit tentang pertanyaan yang dibuat, sumber yang dirujuk dan langkah penaakulan yang diambil untuk mencapai kesimpulan. Alat seperti Azure AI Content Safety dan Azure AI Tracing / GenAIOps boleh membantu mengekalkan ketelusan dan mengurangkan risiko.
- **Kawalan Berat Sebelah dan Perolehan Seimbang:** Pembangun boleh melaraskan strategi mendapatkan maklumat bagi memastikan sumber data yang seimbang dan mewakili dipertimbangkan, serta mengaudit output secara berkala untuk mengesan berat sebelah atau corak yang menyimpang menggunakan model tersuai bagi organisasi sains data lanjutan yang menggunakan Azure Machine Learning.
- **Pengawasan Manusia dan Pematuhan:** Untuk tugasan sensitif, semakan manusia kekal penting. RAG Agentik tidak menggantikan pertimbangan manusia dalam keputusan berisiko tinggi—sebaliknya, RAG Agentik mempertingkatkannya dengan menyediakan pilihan yang disemak dengan lebih teliti.

Alat yang memberikan rekod tindakan yang jelas amat penting. Tanpanya, penyahpepijatan proses berbilang langkah boleh menjadi sangat sukar. Lihat contoh berikut daripada Literal AI (syarikat di sebalik Chainlit) bagi satu proses Agent:

![Contoh Proses Agen](../../../translated_images/ms/AgentRunExample.471a94bc40cbdc0c.webp)

## Kesimpulan

RAG Agentik merupakan evolusi semula jadi dalam cara sistem AI mengendalikan tugasan kompleks yang melibatkan banyak data. Dengan menggunakan corak interaksi berulang, memilih alat secara autonomi dan memperhalus pertanyaan sehingga mencapai hasil berkualiti tinggi, sistem ini melangkaui pematuhan gesaan statik menjadi pembuat keputusan yang lebih adaptif dan peka terhadap konteks. Walaupun masih dibatasi oleh infrastruktur yang ditentukan manusia dan garis panduan etika, keupayaan agentik ini membolehkan interaksi AI yang lebih kaya, dinamik dan akhirnya lebih berguna untuk perusahaan serta pengguna akhir.

### Ada Lagi Soalan tentang RAG Agentik?

Sertai [Discord Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) untuk berkenalan dengan pelajar lain, menghadiri waktu konsultasi dan mendapatkan jawapan kepada soalan anda tentang Ejen AI.

## Sumber Tambahan

- <a href="https://learn.microsoft.com/training/modules/use-own-data-azure-openai" target="_blank">Laksanakan Penjanaan Dipertingkatkan Pengambilan (RAG) dengan Azure OpenAI Service: Ketahui cara menggunakan data anda sendiri dengan Azure OpenAI Service. Modul Microsoft Learn ini menyediakan panduan menyeluruh tentang pelaksanaan RAG</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Penilaian dan kebolehcerapan dalam Microsoft Foundry</a>
- <a href="https://weaviate.io/blog/what-is-agentic-rag" target="_blank">Apakah itu RAG Agentik | Weaviate</a>
- <a href="https://ragaboutit.com/agentic-rag-a-complete-guide-to-agent-based-retrieval-augmented-generation/" target="_blank">RAG Agentik: Panduan Lengkap kepada Penjanaan Dipertingkatkan Pengambilan Berasaskan Agen – Berita daripada generation RAG</a>
- <a href="https://huggingface.co/learn/cookbook/agent_rag" target="_blank">RAG Agentik: tingkatkan prestasi RAG anda dengan perumusan semula pertanyaan dan pertanyaan kendiri! Buku Masakan AI Sumber Terbuka Hugging Face</a>
- <a href="https://youtu.be/aQ4yQXeB1Ss?si=2HUqBzHoeB5tR04U" target="_blank">Menambahkan Lapisan Agentik pada RAG</a>
- <a href="https://www.youtube.com/watch?v=zeAyuLc_f3Q&t=244s" target="_blank">Masa Depan Pembantu Pengetahuan: Jerry Liu</a>
- <a href="https://www.youtube.com/watch?v=AOSjiXP1jmQ" target="_blank">Cara Membina Sistem RAG Agentik</a>
- <a href="https://ignite.microsoft.com/sessions/BRK102?source=sessions" target="_blank">Menggunakan Perkhidmatan Ejen Microsoft Foundry untuk menskalakan ejen AI anda</a>

### Kertas Akademik

- <a href="https://arxiv.org/abs/2303.17651" target="_blank">2303.17651 Self-Refine: Penambahbaikan Berulang dengan Maklum Balas Kendiri</a>
- <a href="https://arxiv.org/abs/2303.11366" target="_blank">2303.11366 Reflexion: Ejen Bahasa dengan Pembelajaran Pengukuhan Verbal</a>
- <a href="https://arxiv.org/abs/2305.11738" target="_blank">2305.11738 CRITIC: Model Bahasa Besar Boleh Membetulkan Kendiri dengan Kritikan Interaktif Alat</a>
- <a href="https://arxiv.org/abs/2501.09136" target="_blank">2501.09136 Penjanaan Dipertingkatkan Pengambilan Agentik: Tinjauan tentang RAG Agentik</a>

## Menguji Ejen Ini Secara Ringkas (Pilihan)

Selepas anda mempelajari cara menggunakan ejen dalam [Pelajaran 16](../16-deploying-scalable-agents/README.md), anda boleh menguji `TravelRAGAgent` pelajaran ini secara ringkas — dengan menyemak bahawa jawapannya kekal berpandukan pangkalan pengetahuan — menggunakan [`tests/lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json). Lihat [`tests/README.md`](../tests/README.md) untuk mengetahui cara menjalankannya.

## Pelajaran Sebelumnya

[Corak Reka Bentuk Penggunaan Alat](../04-tool-use/README.md)

## Pelajaran Seterusnya

[Membina Ejen AI yang Boleh Dipercayai](../06-building-trustworthy-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->