# Uji Asap Agen

## Pemeriksaan Regresi Runner Notebook

Jalankan `python -m unittest discover -s tests -p test_validate_notebooks.py` dengan
PowerShell (`pwsh`) yang ada di PATH. Pemeriksaan luring ini menggunakan interpreter tiruan dan
notebook sementara; pemeriksaan ini tidak menjalankan sel notebook, menggunakan kredensial Azure,
atau memerlukan dependensi kursus. Pemeriksaan ini memverifikasi bahwa eksekusi memerlukan
kepercayaan dan pemilihan eksplisit, sementara `-List` tidak pernah memulai Python. Eksekusi notebook langsung
terpisah dan mengharuskan peninjauan runner serta notebook yang dipilih terlebih dahulu; lihat
panduan [validasi](../.agents/skills/testing-course-samples/SKILL.md).

## Uji Asap Agen yang Di-host

Folder ini berisi **katalog uji asap** untuk agen yang Anda buat dalam kursus.
Uji asap adalah pemeriksaan murah dan cepat untuk memastikan bahwa **agen Microsoft Foundry yang di-host dan telah di-deploy
dapat** dijangkau, merespons, dan mengikuti ekspektasi prompt paling dasar
yang ditetapkan. Ini merupakan gerbang awal — bukan pengganti pipeline evaluasi lengkap
yang Anda pelajari di [Pelajaran 10](../10-ai-agents-production/README.md) dan
[Pelajaran 16](../16-deploying-scalable-agents/README.md).

Katalog ini digunakan oleh [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action melalui [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
alur kerja.

## Cara menjalankan

1. **Deploy agen dalam pelajaran** ke Microsoft Foundry sebagai agen yang di-host (lihat
   Pelajaran 16 untuk alur kerja deployment). Catat **nama agen** dan
   **endpoint proyek Foundry Anda**.
2. Tambahkan secret repositori ini (Settings → Secrets and variables → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. Identitas terfederasi hanya memanggil agen yang telah di-deploy; tetapkan peran
   identitas tersebut hanya memanggil agen yang telah di-deploy; tetapkan **Foundry Agent Consumer**
   pada cakupan agen, atau pada cakupan proyek jika menguji beberapa agen. Identitas tersebut tidak
   memerlukan peran **Foundry User** . Lihat [RBAC Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Dari tab **Actions** jalankan **Uji asap agen yang di-host** dan pilih
   `tests_file` untuk pelajaran tersebut, lalu berikan nilai yang cocok `agent_name` dan
   `project_endpoint`.

## Katalog → pelajaran → nama agen

| Katalog | Pelajaran | Deploy agen sebagai |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Pengantar Agen AI](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Penggunaan Alat](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – RAG Agentik](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Men-deploy Agen yang Dapat Diskalakan](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Pelajaran mana yang memiliki uji asap?

Uji asap berlaku untuk pelajaran tempat Anda **men-deploy agen** yang balasan teksnya dapat
dicocokkan dengan konten yang diketahui. Pelajaran yang bersifat konseptual, hanya dijalankan secara lokal,
atau menghasilkan keluaran kreatif yang tidak deterministik sengaja tidak disertakan:

- **Pelajaran 17 (Membuat Agen AI Lokal)** berjalan sepenuhnya di workstation Anda dengan
  Foundry Local dan tidak **mengekspos** endpoint Foundry Responses, sehingga tindakan ini
  tidak berlaku. Validasi dengan menjalankan notebook secara lokal.
- Pelajaran tentang pola desain dan teori (02, 03, 06, 07, 09, 12) tidak menyediakan satu agen yang dapat di-deploy
  untuk diuji dengan uji asap.

## Skema katalog (referensi singkat)

Setiap katalog adalah dokumen JSON dengan `tests` array tingkat teratas. Setiap entri mengirim POST
satu prompt dan memeriksa balasannya:

| Kolom | Arti |
|-------|---------|
| `id` | Pengenal langkah unik yang dicetak di log. |
| `description` | Tujuan yang mudah dipahami. |
| `prompt` | Pesan yang dikirim ke agen. |
| `assertions.status` | Status HTTP yang diharapkan (default 200). |
| `assertions.contains_any` | Lulus jika balasan memuat salah satu substring berikut. |
| `assertions.contains_all` | Lulus jika balasan memuat setiap substring. |
| `assertions.contains_none` | Lulus jika balasan tidak memuat satu pun substring berikut. |
| `save_response_id_as` | Simpan ID balasan untuk langkah multi-giliran berikutnya. |
| `use_previous_response_id` | Kirim giliran ini dengan merangkai ke ID balasan yang tersimpan. |

Pemeriksaan substring tidak membedakan huruf besar dan kecil. Lihat
[dokumentasi tindakan](https://github.com/marketplace/actions/ai-smoke-test) untuk
skema lengkap, termasuk sumber daya percakapan yang dikelola Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->