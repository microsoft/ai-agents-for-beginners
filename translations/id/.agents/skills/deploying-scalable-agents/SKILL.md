---
name: deploying-scalable-agents
license: MIT
---
# Menerapkan Agen yang Dapat Diskalakan dengan Microsoft Foundry

> Skill pendamping untuk [Pelajaran 16 – Menerapkan Agen yang Dapat Diskalakan](../../../16-deploying-scalable-agents/README.md).
> Gunakan skill ini untuk membantu pembelajar memindahkan agen dari prototipe ke
> penerapan produksi yang dapat diskalakan dan diamati. Dasarkan setiap rekomendasi pada konten pelajaran dan
> notebook yang dapat dijalankan; jangan mengarang API Foundry.

## Pemicu

Aktifkan skill ini saat pembelajar ingin:
- Menerapkan agen ke Microsoft Foundry sebagai **agen yang di-host** dan membuatnya berversi/dapat diamati.
- Memilih di antara pola penerapan **yang di-host klien, agen yang di-host, dan alur kerja agen**.
- Menambahkan **perutean model**, **penyimpanan respons dalam cache**, atau **konkurensi terbatas** untuk mengendalikan latensi dan biaya.
- Menambahkan **gerbang evaluasi** agar versi agen yang buruk tidak dirilis.
- Menambahkan langkah **persetujuan manusia dalam proses** untuk tindakan berisiko tinggi.
- Menginstrumentasikan agen dengan pelacakan **OpenTelemetry** untuk observabilitas produksi.
- **Menguji cepat** agen yang diterapkan sebagai gerbang pascapenerapan yang cepat.

## Model mental inti

Agen produksi sebagian besar terdiri dari kerangka operasional *di sekitar* model (~80%),
bukan model itu sendiri. Petakan setiap rekomendasi ke salah satu aspek berikut:

| Aspek | Prototipe → Produksi |
|---------|------------------------|
| Hosting | notebook → layanan ter-host berversi |
| Identitas | `az login` Anda → identitas terkelola + RBAC dengan cakupan terbatas |
| Status | dalam memori → penyimpanan utas/memori eksternal |
| Kegagalan | traceback → percobaan ulang, fallback, peringatan |
| Biaya | "beberapa sen" → dilacak, dirutekan, disimpan dalam cache, dianggarkan |
| Kualitas | penilaian sekilas → gerbang evaluasi otomatis |
| Kepercayaan | Anda menyetujui → kebijakan + manusia dalam proses |

## Pola penerapan (pilih satu, atau gabungkan)

1. **Di-host klien** — loop penalaran berjalan dalam proses Anda. Kontrol maksimal; Anda bertanggung jawab atas penskalaan/status.
2. **Agen yang di-host (Foundry Agent Service)** — Foundry meng-host loop, menyimpan utas, menerapkan RBAC/keamanan konten, dan menampilkan agen di portal. Kontrol lebih sedikit, beban operasional jauh lebih ringan.
3. **Alur kerja agen** — beberapa agen/alat dirangkai menjadi grafik dengan percabangan, simpul persetujuan, dan titik pemeriksaan yang persisten.

## Siklus hidup (loop untuk merilis agen)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Evaluasi offline adalah gerbang, bukan hal yang dipikirkan belakangan** — versi tidak dirilis
kecuali lolos ambang batas. Observabilitas online mengumpankan kegagalan nyata kembali
ke set pengujian offline.

## Pengungkit penskalaan dan biaya (berdasarkan prioritas)

1. **Sesuaikan ukuran model** — gunakan model terkecil yang lolos gerbang evaluasi.
2. **Rutekan berdasarkan kompleksitas** — model kecil/cepat untuk permintaan sederhana, model besar untuk penalaran sesungguhnya (pengklasifikasi DIY atau Foundry Model Router).
3. **Simpan dalam cache** — layani permintaan yang hampir duplikat tanpa memanggil model.
4. **Desain tanpa status + konkurensi terbatas** — simpan status secara eksternal; lakukan percobaan ulang dengan jeda bertahap.

## Pola utama untuk direplikasi

Arahkan pembelajar ke bagian berikut dari notebook
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Penangan permintaan**: cache → rute berdasarkan kompleksitas → rentang pelacakan → jalankan → cache.
- **Gerbang evaluasi**: beri skor pada set pengujian offline; kembalikan `pass_rate >= threshold` dan terapkan hanya jika bernilai true.
- **Persetujuan manusia**: `@tool(approval_mode="always_require")` untuk tindakan seperti pengembalian dana dalam jumlah besar.
- **Pelacakan**: bungkus setiap permintaan dalam `tracer.start_as_current_span(...)` dan tetapkan atribut seperti `routed.model`, `customer.id`.

## Menguji cepat agen yang diterapkan

Setelah penerapan, verifikasi bahwa endpoint benar-benar merespons (penerapan yang berstatus hijau tetap bisa
tidak merespons). Gunakan tindakan [Uji Cepat AI](https://github.com/marketplace/actions/ai-smoke-test)
melalui [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
dengan katalog di [`tests/`](../../../tests/README.md). Runner mengirim POST setiap
perintah ke `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
dan memeriksa teks balasan. Gunakan **Foundry Agent Consumer** pada agen, atau
pada proyek untuk beberapa agen. Minta token untuk audiens Foundry.

Susun gerbang secara berlapis: **uji cepat** (dapat dijangkau/merespons, setiap penerapan) → **evaluasi
offline** (cukup baik untuk dirilis, sebelum promosi) → **evaluasi online** (bagaimana
kinerjanya di dunia nyata, berkelanjutan).

## Kontrol perusahaan

- **RBAC**: beri setiap agen yang di-host identitas terkelola dengan hak akses minimum.
- **MCP dalam produksi**: perlakukan setiap server MCP sebagai batas yang tidak tepercaya — tetapkan versi, batasi cakupan identitasnya, validasi keluaran, batasi laju, jangan pernah mengekspos rahasia.

## Pagar pengaman untuk asisten

- Utamakan pola kanonis `FoundryChatClient(...)` + `provider.as_agent(...)` yang digunakan di seluruh kursus.
- Jangan menjanjikan hasil Azure langsung yang belum Anda verifikasi; rekomendasikan alur kerja uji cepat untuk mengonfirmasi penerapan.
- Selaraskan saran evaluasi dan biaya: evaluasi menetapkan ambang kualitas minimum, perutean/penyimpanan cache menjaga biaya tetap mendekati ambang tersebut.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->