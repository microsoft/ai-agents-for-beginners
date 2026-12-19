---
name: deploying-scalable-agents
license: MIT
description: 'Bawa prototaip ejen yang berfungsi ke penggunaan produksi yang boleh
  diskalakan dan diperhatikan di Microsoft Foundry. Merangkumi corak penggunaan (dihoskan
  oleh klien, ejen yang dihoskan, aliran kerja ejen), kitar hayat ejen, penghalaan
  model, cache respons, gerbang penilaian, kelulusan penglibatan manusia, kebolehcerapan
  dengan OpenTelemetry, pengoptimuman kos dan ujian asap ejen yang digunakan dengan
  tindakan AI Smoke Test. Berdasarkan Lesson 16 AI Agents for Beginners. GUNAKAN UNTUK:
  menggunakan ejen dalam produksi, menskalakan ejen, ejen dihoskan Microsoft Foundry,
  Foundry Agent Service, penghalaan model, cache respons, gerbang penilaian, gerbang
  keluaran, aliran kerja kelulusan manusia, kebolehcerapan ejen, penjejakan ejen,
  pengoptimuman kos ejen, menguji asap ejen yang dihoskan, ejen sokongan pelanggan
  produksi. JANGAN GUNAKAN UNTUK: membina ejen pertama anda (mulakan dengan Lesson
  01), menjalankan ejen secara setempat pada peranti (gunakan local-ai-agents / Lesson
  17), penyediaan infrastruktur Azure yang tidak berkaitan dengan ejen, sasaran penggunaan
  selain Foundry.'
---
# Melaksanakan Ejen Berskala dengan Microsoft Foundry

> Kemahiran pengiring untuk [Pelajaran 16 – Melaksanakan Ejen Berskala](../../../16-deploying-scalable-agents/README.md).
> Gunakannya untuk membantu pelajar memindahkan ejen daripada prototaip kepada penggunaan produksi yang boleh diskalakan dan boleh diperhatikan
> Gunakan kandungan pelajaran dan
> notebook boleh jalan sebagai asas bagi setiap saranan; jangan reka API Foundry.

## Pencetus

Aktifkan kemahiran ini apabila pelajar ingin:
- Melaksanakan ejen ke Microsoft Foundry sebagai **ejen dihoskan** dan menjadikannya berversi serta/boleh diperhatikan.
- Memilih antara corak pelaksanaan **di hos klien, ejen dihoskan dan aliran kerja ejen** .
- Menambahkan **penghalaan model**, **cache respons**, atau **keserentakan terkawal** untuk mengawal kependaman dan kos.
- Menambahkan **gerbang penilaian** supaya versi ejen yang buruk tidak boleh dihantar.
- Menambahkan langkah **kelulusan manusia dalam gelung** untuk tindakan berisiko tinggi.
- Melengkapkan ejen dengan instrumentasi **OpenTelemetry** untuk penjejakan bagi pemerhatian produksi.
- **Menguji** ejen yang telah dilaksanakan sebagai gerbang pantas selepas pelaksanaan.

## Model mental teras

Ejen produksi kebanyakannya terdiri daripada rangka operasi *di sekeliling* model (~80%),
bukan model itu sendiri. Petakan setiap saranan kepada salah satu perkara berikut:

| Perkara | Prototaip → Produksi |
|---------|------------------------|
| Pengehosan | notebook → perkhidmatan dihoskan berversi |
| Identiti | identiti anda `az login` → identiti terurus + RBAC berskop |
| Keadaan | dalam memori → stor memori/utas luaran |
| Kegagalan | jejak tindanan → percubaan semula, sandaran, amaran |
| Kos | "beberapa sen" → dijejak, dihalakan, dicache, dibajetkan |
| Kualiti | penilaian secara kasual → gerbang penilaian automatik |
| Kepercayaan | anda meluluskan → dasar + manusia dalam gelung |

## Corak pelaksanaan (pilih satu atau gabungkan)

1. **Dihoskan oleh klien** — gelung penaakulan berjalan dalam proses anda. Kawalan maksimum; anda mengurus penskalaan/dan keadaan.
2. **Ejen dihoskan (Foundry Agent Service)** — Foundry mengehoskan gelung, menyimpan utas, menguatkuasakan RBAC/dan keselamatan kandungan, serta memaparkan ejen dalam portal. Kurang kawalan, jauh kurang aspek operasi yang perlu diurus.
3. **Aliran kerja ejen** — berbilang ejen/dan alat digubah menjadi graf dengan percabangan, nod kelulusan dan titik semakan tahan lama.

## Kitar hayat (gelung yang melancarkan ejen)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Penilaian luar talian ialah gerbang, bukannya perkara sampingan** — versi tidak dilancarkan
melainkan melepasi ambang. Pemerhatian dalam talian menyalurkan kegagalan sebenar kembali
ke dalam set ujian luar talian.

## Pengungkit penskalaan dan kos (mengikut keutamaan)

1. **Sesuaikan saiz model** — gunakan model terkecil yang melepasi gerbang penilaian.
2. **Halakan mengikut kerumitan** — model kecil/dan pantas untuk permintaan mudah, model besar untuk penaakulan sebenar (pengelas DIY atau Foundry Model Router).
3. **Cache** — kendalikan permintaan yang hampir serupa tanpa panggilan model.
4. **Reka bentuk tanpa keadaan + keserentakan terkawal** — pindahkan keadaan ke stor luaran; cuba semula dengan sela masa yang semakin panjang.

## Corak utama untuk diterapkan semula

Arahkan pelajar kepada perkara ini dalam notebook
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Pengendali permintaan**: cache → halakan mengikut kerumitan → jejak span → jalankan → cache.
- **Gerbang penilaian**: beri skor pada set ujian luar talian; pulangkan `pass_rate >= threshold` dan laksanakan hanya jika benar.
- **Kelulusan manusia**: `@tool(approval_mode="always_require")` untuk tindakan seperti bayaran balik yang besar.
- **Penjejakan**: bungkus setiap permintaan dalam `tracer.start_as_current_span(...)` dan tetapkan atribut seperti `routed.model`, `customer.id`.

## Menguji ejen yang telah dilaksanakan

Selepas pelaksanaan, sahkan bahawa titik akhir benar-benar memberikan respons (pelaksanaan yang berjaya masih boleh
senyap). Gunakan [Ujian Asap AI](https://github.com/marketplace/actions/ai-smoke-test)
tindakan melalui [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
dengan katalog dalam [`tests/`](../../../tests/README.md). Pelaksana menghantar POST bagi setiap
gesaan kepada `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
dan membuat pengesahan terhadap teks balasan. Gunakan **Foundry Agent Consumer** pada ejen, atau
pada projek untuk berbilang ejen. Minta token untuk khalayak Foundry.

Susun gerbang secara berlapis: **ujian asap** (boleh dicapai/memberi respons, setiap pelaksanaan) → **penilaian
luar talian** (cukup baik untuk dilancarkan, sebelum promosi) → **penilaian dalam talian** (bagaimana
prestasinya di dunia sebenar, secara berterusan).

## Kawalan perusahaan

- **RBAC**: berikan setiap ejen dihoskan identiti terurus dengan keistimewaan minimum.
- **MCP dalam produksi**: anggap setiap pelayan MCP sebagai sempadan yang tidak dipercayai — tetapkan versinya, hadkan skop identitinya, sahkan output, hadkan kadar, dan jangan dedahkan rahsia.

## Pagar pengadang untuk pembantu

- Utamakan corak `FoundryChatClient(...)` + `provider.as_agent(...)` kanonik yang digunakan di seluruh kursus.
- Jangan janjikan hasil Azure langsung yang belum anda sahkan; syorkan aliran kerja ujian asap untuk mengesahkan pelaksanaan.
- Kekalkan nasihat penilaian dan kos agar saling berkait: penilaian menetapkan tahap minimum kualiti, manakala penghalaan/dan cache mengekalkan kos hampir pada tahap minimum itu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->