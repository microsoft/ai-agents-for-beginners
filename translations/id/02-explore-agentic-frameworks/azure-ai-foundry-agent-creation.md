# Membuat agen di Microsoft Foundry

Dalam latihan ini, Anda membuat agen prompt di proyek Microsoft Foundry dan mengujinya dengan informasi penerbangan fiktif. Foundry menyimpan versi model, instruksi, dan alat, lalu menjalankan loop agen prompt saat Anda memanggilnya. Latihan ini tidak terhubung ke maskapai sungguhan atau memesan penerbangan.

## Prasyarat

- Langganan Azure dan proyek Microsoft Foundry dengan model obrolan yang telah di-deploy.
- Peran **Foundry User** pada proyek. Ikuti [Penyiapan Kursus](../00-course-setup/README.md) untuk masuk dan memverifikasi akses.
- Deployment model yang tersedia di wilayah proyek Anda. Pemanggilan model dapat menimbulkan biaya.

## Membuat agen prompt

1. Buka [Microsoft Foundry](https://ai.azure.com) dan pilih proyek Anda.
2. Di halaman beranda proyek, di bawah **Build an agent**, pilih **Create an agent**.
3. Masukkan nama agen yang unik, seperti `flight-assistant-demo`.
4. Pilih model yang telah di-deploy.
5. Tambahkan instruksi seperti:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Pilih **Create** untuk membuka playground agen. Tinjau dan simpan definisi agen jika diminta.

## Menguji percakapan multi-giliran

1. Tanyakan: `What time does Northstar 204 depart?`
2. Ajukan pertanyaan lanjutan: `Which cities does it connect?`
3. Pastikan agen menjawab berdasarkan instruksi fiktif dan memahami pertanyaan lanjutan dalam percakapan yang sama.

Agen tidak memiliki data penerbangan waktu nyata. Jawabannya menunjukkan cara kerja agen prompt yang didukung instruksi; jawaban tersebut bukan informasi perjalanan.

## Mencoba pratinjau Microsoft Copilot harness

Microsoft Copilot harness adalah runtime opsional untuk **agen prompt baru**, bukan jenis agen yang terpisah. Untuk mencobanya di portal, buat agen prompt lain dan pilih **Use the Microsoft Copilot harness** selama pembuatan. Anda tidak dapat mengalihkan agen yang sudah ada ke runtime ini dalam pratinjau saat ini.

Proyek harus berada di wilayah yang didukung dan memiliki model yang mendukung penalaran serta pemanggilan alat. Secara default, pratinjau ini mengaktifkan alat ruang kerja terisolasi, dengan tunduk pada kebijakan layanan dan organisasi. Uji dengan data fiktif, periksa batasan pratinjau dalam [panduan Copilot harness](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness), dan jangan gunakan pratinjau ini untuk beban kerja produksi.

Untuk jalur SDK, lihat [sampel harness agen prompt yang dapat dijalankan](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). Sampel tersebut membuat agen dengan nama unik, memanggilnya melalui endpoint Responses yang tercakup untuk agen, serta menghapus percakapan dan agen.

## Memilih agen yang di-host saat Anda memerlukan kode sendiri

Agen yang di-host menggunakan jalur deployment yang berbeda: Anda menyediakan kode aplikasi dan kerangka kerja, lalu Foundry menjalankan layanan yang dihasilkan. Deployment memerlukan izin proyek dan penyiapan layanan tambahan; definisi agen prompt atau `ResponsesHostServer` lokal saja tidak men-deploy kode.

Ikuti [panduan mulai cepat agen yang di-host](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) terkini dan [sampel Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Dokumentasi ini menjelaskan izin proyek, prasyarat model dan pelacakan, deployment, pemanggilan, serta pembersihan. Untuk mengetahui perbedaan antara agen kerangka kerja lokal dan agen yang di-deploy, lihat [Pelajaran 16](../16-deploying-scalable-agents/README.md).

## Membersihkan

Hapus hanya agen demo yang Anda buat jika sudah tidak diperlukan. Pertahankan proyek bersama dan deployment model jika digunakan oleh pelajaran atau peserta lain. Sampel SDK harness secara otomatis menghapus versi dan percakapan yang dibuatnya.

## Bacaan lanjutan

- [Membuat agen prompt](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Agen prompt di Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [Menggunakan Microsoft Copilot harness dengan agen prompt (pratinjau)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Men-deploy agen yang di-host](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Kontrol akses berbasis peran Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->