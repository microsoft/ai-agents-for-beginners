---
name: deploying-scalable-agents
license: MIT
---
# Menerapkan Agen yang Dapat Diskalakan dengan Microsoft Foundry

> Keterampilan pendamping untuk [Pelajaran 16 – Menerapkan Agen yang Dapat Diskalakan](../../../16-deploying-scalable-agents/README.md).
> Gunakan ini untuk membantu peserta memindahkan agen dari prototipe ke penerapan produksi yang dapat diskalakan dan teramati.
> Dasarkan setiap rekomendasi pada materi pelajaran dan
> notebook yang dapat dijalankan; jangan mengada-adakan API Foundry.

## Pemicu

Aktifkan keterampilan ini saat peserta ingin:
- Menerapkan agen ke Microsoft Foundry sebagai **agen ter-host** dan menjadikannya berversi/serta dapat diamati.
- Memilih antara pola penerapan **yang di-host oleh klien, agen ter-host, dan alur kerja agen.** Memilih pola penerapan.
- Menambahkan **perutean model**, **cache respons**, atau **konkurensi terbatas** untuk mengendalikan latensi dan biaya.
- Menambahkan **gerbang evaluasi** agar versi agen yang buruk tidak dapat dirilis.
- Menambahkan langkah **persetujuan manusia dalam proses** untuk tindakan berisiko tinggi.
- Melengkapi agen dengan instrumentasi **pelacakan OpenTelemetry** untuk keteramatan produksi.
- **Menguji** agen yang telah diterapkan dengan uji asap sebagai gerbang cepat pascapenerapan.

## Model mental inti

Sebagian besar agen produksi adalah kerangka operasional *di sekitar* model (~80%),
bukan model itu sendiri. Petakan setiap rekomendasi ke salah satu aspek berikut:

| Aspek | Prototipe → Produksi |
|---------|------------------------|
| Hosting | notebook → layanan ter-host berversi |
| Identitas | identitas Anda `az login` → identitas terkelola + RBAC dengan cakupan terbatas |
| Status | memori thread dalam memori → eksternal/penyimpanan memori |
| Kegagalan | pelacakan tumpukan → percobaan ulang, mekanisme cadangan, peringatan |
| Biaya | "beberapa sen" → dilacak, dirutekan, di-cache, dianggarkan |
| Kualitas | penilaian sekilas → gerbang evaluasi otomatis |
| Kepercayaan | Anda menyetujui → kebijakan + keterlibatan manusia |

## Pola penerapan (pilih satu, atau gabungkan)

1. **Di-host oleh klien** — loop penalaran berjalan di proses Anda. Kendali maksimal; Anda yang mengelola penskalaan/dan status.
2. **Agen ter-host (Foundry Agent Service)** — Foundry meng-host loop, menyimpan thread, menerapkan RBAC/dan keamanan konten, serta menampilkan agen di portal. Kendali lebih kecil, tetapi beban operasional jauh lebih ringan.
3. **Alur kerja agen** — beberapa agen/dan alat yang dirangkai menjadi graf dengan percabangan, simpul persetujuan, dan checkpoint persisten.

## Siklus hidup (siklus untuk merilis agen)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**Evaluasi offline adalah gerbang, bukan sesuatu yang dipikirkan belakangan** — versi tidak dirilis
kecuali melewati ambang batas. Keteramatan online mengirimkan kegagalan nyata kembali
ke kumpulan pengujian offline.

## Faktor penskalaan dan biaya (berdasarkan urutan prioritas)

1. **Sesuaikan ukuran model** — gunakan model terkecil yang lolos gerbang evaluasi.
2. **Rutekan berdasarkan kompleksitas** — model kecil/dan cepat untuk permintaan sederhana, model besar untuk penalaran sungguhan (pengklasifikasi buatan sendiri atau Foundry Model Router).
3. **Cache** — layani permintaan yang hampir duplikat tanpa memanggil model.
4. **Desain tanpa status + konkurensi terbatas** — pindahkan status ke penyimpanan eksternal; coba lagi dengan jeda yang makin lama.

## Pola utama untuk direplikasi

Arahkan peserta ke bagian-bagian ini di notebook
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Penangan permintaan**: cache → rutekan berdasarkan kompleksitas → rentang pelacakan → jalankan → cache.
- **Gerbang evaluasi**: beri skor pada kumpulan pengujian offline; kembalikan `pass_rate >= threshold` dan terapkan hanya jika nilainya true.
- **Persetujuan manusia**: `@tool(approval_mode="always_require")` untuk tindakan seperti pengembalian dana dalam jumlah besar.
- **Pelacakan**: bungkus setiap permintaan dengan `tracer.start_as_current_span(...)` dan tetapkan atribut seperti `routed.model`, `customer.id`.

## Menguji dengan uji asap agen yang telah diterapkan

Setelah penerapan, pastikan endpoint benar-benar merespons (penerapan yang tampak berhasil tetap bisa
tidak merespons). Gunakan [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
tindakan melalui [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
dengan katalog di [`tests/`](../../../tests/README.md). Runner mengirim POST setiap
prompt ke `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
dan memeriksa teks balasannya. Gunakan **Foundry Agent Consumer** pada agen, atau
pada proyek untuk beberapa agen. Minta token untuk audiens Foundry.

Susun gerbang secara berlapis: **uji asap** (endpoint dapat dijangkau/dan merespons, setiap penerapan) → **evaluasi
offline** (cukup baik untuk dirilis, sebelum promosi) → **evaluasi online** (bagaimana
kinerjanya di lingkungan nyata, secara berkelanjutan).

## Kontrol perusahaan

- **RBAC**: berikan setiap agen ter-host identitas terkelola dengan hak istimewa minimum.
- **MCP di produksi**: perlakukan setiap server MCP sebagai batas yang tidak tepercaya — kunci versinya, batasi cakupan identitasnya, validasi keluarannya, batasi lajunya, dan jangan pernah mengekspos rahasia.

## Pedoman pengamanan untuk asisten

- Utamakan `FoundryChatClient(...)` + `provider.as_agent(...)` pola kanonis yang digunakan di seluruh kursus.
- Jangan menjanjikan hasil langsung dari Azure yang belum Anda verifikasi; rekomendasikan alur kerja uji asap untuk mengonfirmasi penerapan.
- Kaitkan saran evaluasi dan biaya: evaluasi menetapkan batas minimum kualitas, sedangkan perutean/dan cache menjaga biaya tetap mendekati batas minimum itu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->