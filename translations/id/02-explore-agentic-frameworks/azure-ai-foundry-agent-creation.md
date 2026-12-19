# Buat agen di Microsoft Foundry

Dalam latihan ini, Anda membuat agen prompt di proyek Microsoft Foundry dan mengujinya dengan informasi penerbangan fiktif. Foundry menyimpan versi model, instruksi, dan alat, lalu menjalankan perulangan agen prompt saat Anda memanggilnya. Latihan ini tidak terhubung ke maskapai sungguhan atau memesan penerbangan.

## Prasyarat

- Langganan Azure dan proyek Microsoft Foundry dengan model obrolan yang telah di-deploy.
- Peran **Foundry User** di proyek. Ikuti [Penyiapan Kursus](../00-course-setup/README.md) untuk masuk dan memverifikasi akses.
- Deployment model yang tersedia di wilayah proyek Anda. Pemanggilan model dapat dikenai biaya.

## Buat agen prompt

1. Buka [Microsoft Foundry](https://ai.azure.com) dan pilih proyek Anda.
2. Di halaman beranda proyek, pada bagian **Bangun agen**, pilih **Buat agen**.
3. Masukkan nama agen unik, seperti `flight-assistant-demo`.
4. Pilih model yang telah di-deploy.
5. Tambahkan instruksi seperti:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Pilih **Buat** untuk membuka playground agen. Tinjau dan simpan definisi agen jika diminta.

## Uji percakapan multi-giliran

1. Tanyakan: `What time does Northstar 204 depart?`
2. Ajukan pertanyaan lanjutan: `Which cities does it connect?`
3. Pastikan agen menjawab berdasarkan instruksi fiktif dan memahami pertanyaan lanjutan dalam percakapan yang sama.

Agen ini tidak memiliki data penerbangan waktu nyata. Jawabannya menunjukkan perilaku agen prompt yang didukung instruksi; jawaban tersebut bukan informasi perjalanan.

## Coba pratinjau harness Microsoft Copilot

Harness Microsoft Copilot adalah runtime opsional untuk **agen prompt baru**, bukan jenis agen terpisah. Untuk mencobanya di portal, buat agen prompt lain dan pilih **Gunakan harness Microsoft Copilot** saat membuatnya. Dalam pratinjau saat ini, Anda tidak dapat mengalihkan agen yang sudah ada ke runtime ini.

Proyek harus berada di wilayah yang didukung dan memiliki model yang mendukung penalaran serta pemanggilan alat. Secara default, pratinjau ini mengaktifkan alat ruang kerja terisolasi, sesuai dengan kebijakan layanan dan organisasi. Uji dengan data fiktif, periksa batasan pratinjau di [Panduan harness Copilot](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness), dan jangan gunakan pratinjau ini untuk beban kerja produksi.

Untuk jalur SDK, lihat contoh runnable [harness agen prompt](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). Contoh ini membuat agen dengan nama unik, memanggilnya melalui endpoint Responses yang dicakup ke agen, lalu menghapus percakapan dan agen.

## Pilih agen yang di-host saat Anda memerlukan kode sendiri

Agen yang di-host menggunakan jalur deployment yang berbeda: Anda menyediakan kode aplikasi dan kerangka kerja, lalu Foundry menjalankan layanan yang dihasilkan. Deployment memerlukan izin proyek tambahan dan penyiapan layanan; definisi agen prompt atau `ResponsesHostServer` saja tidak men-deploy kode.

Ikuti [panduan memulai cepat agen yang di-host](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) dan [contoh Responses Microsoft Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Dokumentasi ini mencakup izin proyek, prasyarat model dan pelacakan, deployment, pemanggilan, serta pembersihan. Untuk mengetahui perbedaan antara agen kerangka kerja lokal dan agen yang di-deploy, lihat [Pelajaran 16](../16-deploying-scalable-agents/README.md).

## Bersihkan

Hapus hanya agen demo yang Anda buat jika tidak lagi memerlukannya. Pertahankan proyek bersama dan deployment model jika digunakan oleh pelajaran atau peserta lain. Contoh harness SDK secara otomatis menghapus versi dan percakapan yang dibuatnya.

## Bacaan lebih lanjut

- [Buat agen prompt](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Agen prompt di Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [Gunakan harness Microsoft Copilot dengan agen prompt (pratinjau)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Deploy agen yang di-host](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Kontrol akses berbasis peran Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->