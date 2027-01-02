# Cipta ejen dalam Microsoft Foundry

Dalam latihan ini, anda akan mencipta ejen gesaan dalam projek Microsoft Foundry dan mengujinya dengan maklumat penerbangan rekaan. Foundry menyimpan versi model, arahan dan alat, kemudian menjalankan gelung ejen gesaan apabila anda memanggilnya. Latihan ini tidak bersambung dengan syarikat penerbangan sebenar atau menempah penerbangan.

## Prasyarat

- Langganan Azure dan projek Microsoft Foundry dengan model sembang yang telah digunakan.
- Peranan **Foundry User** pada projek. Ikuti [Persediaan Kursus](../00-course-setup/README.md) untuk log masuk dan mengesahkan akses.
- Penggunaan model tersedia di rantau projek anda. Panggilan model mungkin dikenakan caj.

## Cipta ejen gesaan

1. Buka [Microsoft Foundry](https://ai.azure.com) dan pilih projek anda.
2. Pada halaman utama projek, di bawah **Bina ejen**, pilih **Cipta ejen**.
3. Masukkan nama ejen yang unik, seperti `flight-assistant-demo`.
4. Pilih model yang telah digunakan.
5. Tambahkan arahan seperti:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Pilih **Cipta** untuk membuka taman permainan ejen. Semak dan simpan takrif ejen jika diminta.

## Uji perbualan berbilang giliran

1. Tanya: `What time does Northstar 204 depart?`
2. Tanya soalan susulan: `Which cities does it connect?`
3. Sahkan bahawa ejen menjawab berdasarkan arahan rekaan dan memahami soalan susulan dalam perbualan yang sama.

Ejen ini tidak mempunyai data penerbangan masa nyata. Jawapannya menunjukkan cara ejen gesaan berasaskan arahan berfungsi; jawapan tersebut bukan maklumat perjalanan.

## Cuba pratonton harness Microsoft Copilot

Harness Microsoft Copilot ialah runtime pilihan untuk **ejen gesaan baharu**, bukan jenis ejen yang berasingan. Untuk mencubanya dalam portal, cipta satu lagi ejen gesaan dan pilih **Gunakan harness Microsoft Copilot** semasa penciptaan. Dalam pratonton semasa, anda tidak boleh menukar ejen sedia ada kepada runtime ini.

Projek mestilah berada di rantau yang disokong dan menggunakan model yang menyokong penaakulan serta panggilan alat. Pratonton ini mendayakan alat ruang kerja terpencil secara lalai, tertakluk pada dasar perkhidmatan dan organisasi. Uji dengan data rekaan, semak batasan pratonton dalam [Panduan harness Copilot](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness), dan jangan gunakan pratonton ini untuk beban kerja produksi.

Untuk laluan SDK, lihat [sampel harness ejen gesaan](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). Sampel ini mencipta ejen dengan nama unik, memanggilnya melalui titik akhir Responses yang khusus untuk ejen, serta mengalih keluar perbualan dan ejen.

## Pilih ejen terhos apabila anda memerlukan kod anda sendiri

Ejen terhos ialah laluan penggunaan yang berbeza: anda menyediakan kod aplikasi dan rangka kerja, kemudian Foundry menjalankan perkhidmatan yang terhasil. Penggunaan memerlukan kebenaran projek tambahan dan persediaan perkhidmatan; takrif ejen gesaan atau ejen rangka kerja setempat `ResponsesHostServer` sahaja tidak menggunakan kod.

Ikuti [panduan permulaan pantas ejen terhos](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) dan [sampel Responses Microsoft Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Panduan ini mendokumenkan kebenaran projek, prasyarat model dan pengesanan, penggunaan, pemanggilan dan pembersihan. Untuk mengetahui perbezaan antara ejen rangka kerja setempat dan ejen yang digunakan, lihat [Pelajaran 16](../16-deploying-scalable-agents/README.md).

## Pembersihan

Padamkan demo ejen yang anda cipta sahaja jika anda tidak lagi memerlukannya. Kekalkan projek kongsi dan penggunaan model jika digunakan oleh pelajaran atau pelajar lain. Sampel harness SDK mengalih keluar versi dan perbualan yang diciptanya secara automatik.

## Bacaan lanjut

- [Cipta ejen gesaan](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Ejen gesaan dalam Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [Gunakan harness Microsoft Copilot dengan ejen gesaan (pratonton)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Gunakan ejen terhos](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Kawalan akses berasaskan peranan Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->