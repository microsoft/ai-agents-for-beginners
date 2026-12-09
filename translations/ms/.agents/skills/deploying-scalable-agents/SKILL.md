---
name: deploying-scalable-agents
license: MIT
---
# Menggunakan Microsoft Foundry untuk Menyebarkan Ejen Berskala

> Kemahiran pelengkap untuk [Pelajaran 16 – Menyebarkan Ejen Berskala](../../../16-deploying-scalable-agents/README.md).
> Gunakannya untuk membantu pelajar memindahkan ejen daripada prototaip kepada
> penggunaan pengeluaran yang boleh diskalakan dan diperhatikan. Asaskan setiap saranan pada kandungan
> pelajaran dan buku nota yang boleh dijalankan; jangan reka API Foundry.

## Pencetus

Aktifkan kemahiran ini apabila pelajar ingin:
- Menyebarkan ejen ke Microsoft Foundry sebagai **ejen dihoskan** dan menjadikannya berversi/boleh diperhatikan.
- Memilih antara corak penyebaran **dihoskan klien, ejen dihoskan dan aliran kerja ejen**.
- Menambah **penghalaan model**, **caching respons** atau **keserentakan terkawal** untuk mengawal kependaman dan kos.
- Menambah **gerbang penilaian** supaya versi ejen yang buruk tidak boleh dilancarkan.
- Menambah langkah **kelulusan manusia dalam gelung** untuk tindakan berisiko tinggi.
- Melengkapkan ejen dengan penjejakan **OpenTelemetry** demi kebolehcerapan pengeluaran.
- **Menguji pantas** ejen yang disebarkan sebagai gerbang pantas selepas penyebaran.

## Model mental teras

Ejen pengeluaran kebanyakannya terdiri daripada rangka operasi *di sekeliling* model (~80%),
bukannya model itu sendiri. Petakan setiap saranan kepada salah satu perkara berikut:

| Perkara | Prototaip → Pengeluaran |
|---------|------------------------|
| Pengehosan | buku nota → perkhidmatan dihoskan berversi |
| Identiti | `az login` anda → identiti terurus + RBAC berskop |
| Keadaan | dalam memori → stor utas/memori luaran |
| Kegagalan | traceback → percubaan semula, sandaran, amaran |
| Kos | "beberapa sen" → dijejak, dihalakan, dicache, dianggarkan |
| Kualiti | menilai dengan mata → gerbang penilaian automatik |
| Kepercayaan | anda meluluskan → dasar + manusia dalam gelung |

## Corak penyebaran (pilih satu atau gabungkan)

1. **Dihoskan klien** — gelung penaakulan berjalan dalam proses anda. Kawalan maksimum; anda mengurus penskalaan/keadaan.
2. **Ejen dihoskan (Foundry Agent Service)** — Foundry mengehoskan gelung, menyimpan utas, menguatkuasakan RBAC/keselamatan kandungan dan memaparkan ejen dalam portal. Kurang kawalan, jauh kurang beban operasi.
3. **Aliran kerja ejen** — berbilang ejen/alat digabungkan menjadi graf dengan percabangan, nod kelulusan dan pusat pemeriksaan tahan lama.

## Kitar hayat (gelung yang melancarkan ejen)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Penilaian luar talian ialah gerbang, bukan perkara yang difikirkan kemudian** — sesuatu versi tidak dilancarkan
melainkan ia melepasi ambang. Kebolehcerapan dalam talian menyalurkan kegagalan sebenar kembali
ke dalam set ujian luar talian.

## Pengungkit penskalaan dan kos (mengikut keutamaan)

1. **Pilih saiz model yang tepat** — gunakan model terkecil yang melepasi gerbang penilaian.
2. **Halakan mengikut kerumitan** — model kecil/pantas untuk permintaan mudah, model besar untuk penaakulan sebenar (pengelas DIY atau Foundry Model Router).
3. **Cache** — kendalikan permintaan yang hampir serupa tanpa memanggil model.
4. **Reka bentuk tanpa keadaan + keserentakan terkawal** — pindahkan keadaan ke stor luaran; cuba semula dengan sela masa yang semakin panjang.

## Corak utama untuk diterapkan semula

Tunjukkan pelajar corak berikut dalam buku nota
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Pengendali permintaan**: cache → halakan mengikut kerumitan → rentang surihan → jalankan → cache.
- **Gerbang penilaian**: beri skor pada set ujian luar talian; pulangkan `pass_rate >= threshold` dan hanya sebarkan jika nilainya benar.
- **Kelulusan manusia**: `@tool(approval_mode="always_require")` untuk tindakan seperti bayaran balik yang besar.
- **Penjejakan**: balut setiap permintaan dalam `tracer.start_as_current_span(...)` dan tetapkan atribut seperti `routed.model`, `customer.id`.

## Menguji ejen yang disebarkan secara pantas

Selepas penyebaran, sahkan bahawa titik akhir benar-benar memberikan respons (penyebaran yang berjaya masih boleh
senyap). Gunakan tindakan [Ujian Pantas AI](https://github.com/marketplace/actions/ai-smoke-test)
melalui [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
dengan katalog dalam [`tests/`](../../../tests/README.md). Pelaksana menghantar POST setiap
gesaan ke `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
dan mengesahkan teks balasan. Gunakan **Foundry Agent Consumer** pada ejen, atau
pada projek untuk berbilang ejen. Minta token untuk audiens Foundry.

Susun gerbang secara berlapis: **ujian pantas** (boleh dicapai/memberi respons, setiap penyebaran) → **penilaian
luar talian** (cukup baik untuk dilancarkan, sebelum promosi) → **penilaian dalam talian** (prestasinya
di dunia sebenar, berterusan).

## Kawalan perusahaan

- **RBAC**: berikan setiap ejen dihoskan identiti terurus dengan keistimewaan minimum.
- **MCP dalam pengeluaran**: anggap setiap pelayan MCP sebagai sempadan yang tidak dipercayai — kunci versinya, skopkan identitinya, sahkan output, hadkan kadar, jangan dedahkan rahsia.

## Garis panduan keselamatan untuk pembantu

- Utamakan corak kanonik `FoundryChatClient(...)` + `provider.as_agent(...)` yang digunakan di seluruh kursus.
- Jangan janjikan hasil Azure langsung yang belum anda sahkan; sarankan aliran kerja ujian pantas untuk mengesahkan penyebaran.
- Pastikan saranan penilaian dan kos saling berkait: penilaian menetapkan tahap minimum kualiti, penghalaan/caching memastikan kos hampir pada tahap minimum itu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->