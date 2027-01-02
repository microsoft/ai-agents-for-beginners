# Ujian Asap Ejen

## Semakan regresi pelaksana Notebook

Jalankan `python -m unittest discover -s tests -p test_validate_notebooks.py` dengan
PowerShell (`pwsh`) pada PATH. Semakan luar talian ini menggunakan penterjemah stub dan
notebook sementara; semakan ini tidak menjalankan sel notebook, menggunakan kelayakan Azure,
atau memerlukan kebergantungan kursus. Semakan ini mengesahkan bahawa pelaksanaan memerlukan kepercayaan
dan pemilihan yang jelas, sementara `-List` tidak pernah memulakan Python. Pelaksanaan notebook langsung
adalah berasingan dan memerlukan semakan terhadap pelaksana dan notebook yang dipilih terlebih dahulu; lihat
panduan [pengesahan](../.agents/skills/testing-course-samples/SKILL.md).

## Ujian asap ejen dihoskan

Folder ini mengandungi **katalog ujian asap** untuk ejen yang anda bina dalam kursus ini.
Ujian asap ialah semakan ringkas dan pantas untuk memastikan **ejen dihoskan Microsoft Foundry yang telah digunakan
boleh** dicapai, memberikan respons dan mematuhi jangkaan asas terhadap gesaan
yang paling asas. Ini ialah pintu saringan pertama — bukan pengganti saluran paip penilaian penuh
yang anda pelajari dalam [Pelajaran 10](../10-ai-agents-production/README.md) dan
[Pelajaran 16](../16-deploying-scalable-agents/README.md).

Katalog ini digunakan oleh [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action melalui [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
aliran kerja.

## Cara menjalankan

1. **Gunakan ejen dalam pelajaran** ke Microsoft Foundry sebagai ejen dihoskan (lihat
   Pelajaran 16 untuk aliran kerja penggunaan). Catat **nama ejen** dan titik akhir projek
   **Foundry anda**.
2. Tambah rahsia repositori ini (Settings → Secrets and variables → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`. Identiti bersekutu hanya memanggil ejen yang telah digunakan; berikan peranan
   pada skop ejen, atau pada skop projek jika ujian melibatkan beberapa ejen. Identiti ini tidak **Foundry Agent Consumer**
   memerlukan peranan
   pembangun **Foundry User** . Lihat [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. Daripada tab **Actions** jalankan **Smoke-test hosted agents** dan pilih
   `tests_file` untuk pelajaran itu, kemudian berikan padanan `agent_name` dan
   `project_endpoint`.

## Katalog → pelajaran → nama ejen

| Katalog | Pelajaran | Gunakan ejen sebagai |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – Pengenalan kepada Ejen AI](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Penggunaan Alat](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – RAG Agentik](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – Penggunaan Ejen Berskala](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## Pelajaran manakah yang mempunyai ujian asap?

Ujian asap digunakan untuk pelajaran yang **menggunakan ejen** yang balasan teksnya boleh
disemak berdasarkan kandungan yang diketahui. Pelajaran yang bersifat konseptual, hanya dijalankan secara setempat,
atau menghasilkan output kreatif yang tidak tentu adalah dikecualikan dengan sengaja:

- **Pelajaran 17 (Mencipta Ejen AI Setempat)** berjalan sepenuhnya pada stesen kerja anda dengan
  Foundry Local dan tidak **mendedahkan** titik akhir Foundry Responses, jadi tindakan ini
  tidak terpakai. Sahkan dengan menjalankan notebook secara setempat.
- Pelajaran tentang corak reka bentuk dan teori (02, 03, 06, 07, 09, 12) tidak menyertakan satu ejen
  yang boleh digunakan untuk ujian asap.

## Skema katalog (rujukan ringkas)

Setiap katalog ialah dokumen JSON dengan `tests` tatasusunan peringkat teratas. Setiap entri membuat POST
satu gesaan dan menyemak balasan:

| Medan | Maksud |
|-------|---------|
| `id` | Pengecam langkah unik yang dicetak dalam log. |
| `description` | Tujuan yang mudah difahami. |
| `prompt` | Mesej yang dihantar kepada ejen. |
| `assertions.status` | Status HTTP yang dijangka (lalai 200). |
| `assertions.contains_any` | Lulus jika balasan mengandungi mana-mana subrentetan ini. |
| `assertions.contains_all` | Lulus jika balasan mengandungi setiap subrentetan. |
| `assertions.contains_none` | Lulus jika balasan tidak mengandungi mana-mana subrentetan ini. |
| `save_response_id_as` | Simpan ID balasan untuk langkah berbilang giliran yang berikutnya. |
| `use_previous_response_id` | Hantar giliran ini dengan merantaikannya kepada ID balasan yang disimpan. |

Semakan subrentetan tidak membezakan huruf besar dan kecil. Lihat
[dokumentasi tindakan](https://github.com/marketplace/actions/ai-smoke-test) untuk
skema penuh, termasuk sumber perbualan yang diuruskan Foundry.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->