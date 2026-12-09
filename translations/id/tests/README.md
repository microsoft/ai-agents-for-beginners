# Uji Asap Agen

Folder ini berisi **katalog uji asap** untuk agen yang Anda bangun dalam kursus.
Uji asap adalah pemeriksaan murah dan cepat untuk memastikan **agen Microsoft Foundry
yang di-host dan di-deploy** dapat dijangkau, merespons, dan mengikuti ekspektasi
prompt paling dasar. Ini adalah pemeriksaan awal — bukan pengganti pipeline evaluasi
lengkap yang Anda pelajari di [Pelajaran 10](../10-ai-agents-production/README.md) dan
[Pelajaran 16](../16-deploying-scalable-agents/README.md).

Katalog digunakan oleh GitHub Action [Uji Asap AI](https://github.com/marketplace/actions/ai-smoke-test)
melalui alur kerja [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml).


## Cara menjalankan

1. **Deploy agen pelajaran** ke Microsoft Foundry sebagai agen yang di-host (lihat
   Pelajaran 16 untuk alur kerja deployment). Catat **nama agen** dan
   **endpoint proyek Foundry** Anda.
2. Tambahkan rahasia repositori ini (Settings → Secrets and variables → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. Identitas
   terfederasi hanya memanggil agen yang di-deploy; tetapkan **Foundry Agent Consumer**
   di cakupan agen, atau di cakupan proyek jika menguji beberapa agen. Identitas ini tidak
   memerlukan peran **Foundry User** milik developer. Lihat [RBAC Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Dari tab **Actions**, jalankan **Uji asap agen yang di-host** dan pilih
   `tests_file` untuk pelajaran tersebut, lalu masukkan `agent_name` dan
   `project_endpoint` yang sesuai.

## Katalog → pelajaran → nama agen

| Katalog | Pelajaran | Deploy agen sebagai |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Pengantar Agen AI](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Penggunaan Alat](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – RAG Agentik](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Men-deploy Agen yang Skalabel](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Pelajaran mana yang memiliki uji asap?

Uji asap berlaku untuk pelajaran tempat Anda **men-deploy agen** yang balasan teksnya
dapat diperiksa terhadap konten yang diketahui. Pelajaran yang bersifat konseptual, hanya dijalankan secara lokal,
atau menghasilkan keluaran kreatif yang tidak deterministik sengaja dikecualikan:

- **Pelajaran 17 (Membuat Agen AI Lokal)** sepenuhnya berjalan di workstation Anda dengan
  Foundry Local dan **tidak** mengekspos endpoint Foundry Responses, jadi tindakan ini
  tidak berlaku. Validasi dengan menjalankan notebook secara lokal.
- Pelajaran pola desain dan teori (02, 03, 06, 07, 09, 12) tidak menyediakan satu
  agen yang dapat di-deploy untuk diuji asap.

## Skema katalog (referensi singkat)

Setiap katalog adalah dokumen JSON dengan array tingkat teratas `tests`. Setiap entri mengirim POST
untuk satu prompt dan memeriksa balasannya:

| Kolom | Arti |
|-------|---------|
| `id` | Pengenal langkah unik yang dicetak di log. |
| `description` | Tujuan yang dapat dibaca manusia. |
| `prompt` | Pesan yang dikirim ke agen. |
| `assertions.status` | Status HTTP yang diharapkan (default 200). |
| `assertions.contains_any` | Lulus jika balasan memuat salah satu substring ini. |
| `assertions.contains_all` | Lulus jika balasan memuat setiap substring. |
| `assertions.contains_none` | Lulus jika balasan tidak memuat satu pun substring ini. |
| `save_response_id_as` | Simpan ID balasan untuk langkah multi-giliran berikutnya. |
| `use_previous_response_id` | Kirim giliran ini dengan mengaitkannya ke ID balasan yang tersimpan. |

Pemeriksaan substring tidak peka huruf besar-kecil. Lihat
[dokumentasi tindakan](https://github.com/marketplace/actions/ai-smoke-test) untuk
skema lengkap, termasuk sumber daya percakapan yang dikelola Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->