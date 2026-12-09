# Ujian Asap Ejen

Folder ini menyimpan **katalog ujian asap** untuk ejen yang anda bina dalam kursus ini.
Ujian asap ialah pemeriksaan yang murah dan pantas untuk memastikan **ejen Microsoft Foundry
yang dihoskan dan telah digunakan** boleh dicapai, memberikan respons dan mengikuti jangkaan
asas gesaan. Ini ialah tapisan pertama — bukan pengganti untuk saluran paip penilaian penuh
yang anda pelajari dalam [Pelajaran 10](../10-ai-agents-production/README.md) dan
[Pelajaran 16](../16-deploying-scalable-agents/README.md).

Katalog digunakan oleh [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action melalui aliran kerja [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
.

## Cara menjalankan

1. **Gunakan ejen pelajaran** di Microsoft Foundry sebagai ejen yang dihoskan (lihat
   Pelajaran 16 untuk aliran kerja penggunaan). Catat **nama ejen** dan
   **titik akhir projek Foundry** anda.
2. Tambahkan rahsia repositori ini (Settings → Secrets and variables → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. Identiti bersekutu
   hanya memanggil ejen yang telah digunakan; berikan **Foundry Agent Consumer**
   pada skop ejen, atau pada skop projek jika ia menguji beberapa ejen. Identiti ini tidak
   memerlukan peranan **Foundry User** pembangun. Lihat [RBAC Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Daripada tab **Actions**, jalankan **Smoke-test hosted agents** dan pilih
   `tests_file` untuk pelajaran tersebut, kemudian berikan `agent_name` dan
   `project_endpoint` yang sepadan.

## Katalog → pelajaran → nama ejen

| Katalog | Pelajaran | Gunakan ejen sebagai |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Pengenalan kepada Ejen AI](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Penggunaan Alat](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – RAG Agentik](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Menggunakan Ejen Boleh Skala](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Pelajaran manakah yang mempunyai ujian asap?

Ujian asap digunakan pada pelajaran yang **menggunakan ejen** yang balasan teksnya boleh
disahkan berdasarkan kandungan yang diketahui. Pelajaran yang bersifat konseptual, hanya dijalankan secara setempat,
atau menghasilkan output kreatif yang tidak deterministik sengaja dikecualikan:

- **Pelajaran 17 (Mencipta Ejen AI Setempat)** dijalankan sepenuhnya pada stesen kerja anda dengan
  Foundry Local dan **tidak** mendedahkan titik akhir Foundry Responses, jadi tindakan ini
  tidak terpakai. Sahkan dengan menjalankan buku nota secara setempat.
- Pelajaran corak reka bentuk dan teori (02, 03, 06, 07, 09, 12) tidak menyediakan satu ejen
  yang boleh digunakan untuk ujian asap.

## Skema katalog (rujukan ringkas)

Setiap katalog ialah dokumen JSON dengan tatasusunan `tests` peringkat atas. Setiap entri menghantar POST
satu gesaan dan mengesahkan balasannya:

| Medan | Maksud |
|-------|---------|
| `id` | Pengecam langkah unik yang dicetak dalam log. |
| `description` | Tujuan yang boleh dibaca manusia. |
| `prompt` | Mesej yang dihantar kepada ejen. |
| `assertions.status` | Status HTTP yang dijangka (lalai 200). |
| `assertions.contains_any` | Lulus jika balasan mengandungi mana-mana subrentetan ini. |
| `assertions.contains_all` | Lulus jika balasan mengandungi setiap subrentetan. |
| `assertions.contains_none` | Lulus jika balasan tidak mengandungi mana-mana subrentetan ini. |
| `save_response_id_as` | Simpan id balasan untuk langkah berbilang giliran yang kemudian. |
| `use_previous_response_id` | Hantar giliran ini yang dirantaikan kepada id balasan yang disimpan. |

Pengesahan ialah pemeriksaan subrentetan yang tidak membezakan huruf besar dan kecil. Lihat
[dokumentasi tindakan](https://github.com/marketplace/actions/ai-smoke-test) untuk
skema penuh, termasuk sumber perbualan yang diuruskan Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->