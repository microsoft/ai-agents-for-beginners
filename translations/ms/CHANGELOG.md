# Log Perubahan

Semua perubahan penting pada kursus **AI Agents for Beginners** didokumenkan dalam fail ini.

## [Dikeluarkan] — 2026-12-07

### Ditambah

- **Panduan log masuk Azure menggunakan akaun peribadi** dalam [Persediaan Kursus](./00-course-setup/README.md), termasuk pemilihan tenant, penetapan tenant secara pilihan, akses projek Foundry, pengesahan persediaan dan penyelesaian masalah pengesahan.
- **Contoh ejen gesaan Foundry dan harness Copilot yang boleh dijalankan** dalam Pelajaran 02, bersama panduan yang membandingkan ejen gesaan, ejen dihoskan dan jenis ejen Microsoft yang lain.
- **Kebergantungan A2A jauh pilihan** dalam [Pelajaran 11](./11-agentic-protocols/README.md), diasingkan daripada pemasangan kursus lalai kerana buku nota aliran kerjanya menunjukkan kerjasama dalam proses.
- **Contoh perjalanan serentak Pelajaran 08 yang diperbetulkan** supaya perancang berfungsi secara berasingan, setiap jawapan yang distrim dilabelkan dengan ID pelaksananya, dan panduan sepadan dengan graf fan-out buku nota serta menerangkan bila kebergantungan berjujukan patut digunakan.

### Diubah

- **Gambaran keseluruhan kursus dan panduan pembelajaran yang dikemas kini** dalam README utama dan [Panduan Belajar](./STUDY_GUIDE.md), dengan penjelasan tentang laluan Foundry, Azure OpenAI secara langsung dan penyedia setempat, serta pautan ke prasyarat pelajaran.
- **Pengesahan diseragamkan untuk buku nota Python Agent Framework berasaskan Foundry** dengan kelayakan Azure CLI, penyasaran tenant pilihan dan pemeriksaan pra-penerbangan yang boleh diambil tindakan. Tiada tetapan Azure aktif atau kelayakan disertakan.
- **Pin kebergantungan SDK lalai dikemas kini** dan penyesuai A2A pilihan serta SDK didokumenkan secara berasingan dalam `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Pelayan MCP Pelajaran 11 dipindahkan kepada API MCP SDK 2.x `MCPServer`**, klien langsungnya dikemas kini untuk `streamable_http_client`, dan set kebergantungan MCP 1.x untuk demo Chainlit diasingkan. Contoh protokol menunjukkan kemajuan dan pengumpulan maklumat tanpa pemberitahuan pensampelan atau pengelogan yang dimulakan oleh pelayan dan tidak lagi digunakan.
- **Panduan kebenaran ujian asap diperbetulkan** supaya menggunakan Foundry Agent Consumer untuk identiti beban kerja, bukannya peranan Foundry User pembangun.

### Pengesahan dan batasan

- Set kebergantungan root dan Chainlit yang diasingkan semasa berjaya diselesaikan dengan `pip install --dry-run`; indeks pakej yang diterbitkan mengesahkan versi Agent Framework, Azure dan MCP yang dipinkan ialah versi terkini.
- Enam ujian gedung peristiwa MCP lulus. Larian integrasi gelung balik pada MCP SDK 2.3.0 menyenaraikan alat, menerima pengumpulan maklumat, menjalankan ketiga-tiga alat pelayan dan menerima panggilan balik kemajuan; graf perjalanan serentak juga lulus pada Agent Framework Core 1.26.0 menggunakan ejen ujian setempat.
- Pengesahan aktif sebelum ini meliputi sepuluh buku nota teras Python Agent Framework serta contoh ejen gesaan dan harness Pelajaran 02, dengan lima ujian pengesahan terfokus yang lulus. Pengesahan itu mendahului kemas kini kebergantungan semasa dan tidak membuktikan bahawa setiap buku nota lulus dengan versi pin semasa.
- Pasangan pakej A2A pilihan lulus semakan kebergantungan dan pembinaan klien setempat. Saling kendali A2A jauh tidak diuji.
- Log masuk menggunakan akaun peribadi, pelaksanaan Foundry yang dihoskan, larian buku nota berasaskan Azure, aliran kerja sambungan Bing Pelajaran 08 dan penggunaan ejen dihoskan tidak diuji secara langsung; aliran kerja Pelajaran 08 diuji menggunakan ejen ujian setempat.
- Tiada tetapan projek aktif atau kelayakan ditambah, dan fail terjemahan tidak diubah.

## [Dikeluarkan] — 2026-12-02

### Ditambah

- **Gambaran keseluruhan jenis ejen Microsoft** dalam [Pelajaran 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): jadual perbandingan untuk ejen Microsoft 365 Copilot deklaratif/enjin tersuai dan ejen gesaan, gesaan berasaskan suara serta ejen dihoskan Microsoft Foundry; panduan masa jalan harness Microsoft Copilot (pratonton); panduan pemilihan dan tiga soalan semakan pengetahuan.
- **Pautan silang** daripada [Pelajaran 01](./01-intro-to-ai-agents/README.md), [Pelajaran 14](./14-microsoft-agent-framework/README.md) dan [Pelajaran 16](./16-deploying-scalable-agents/README.md), serta pautan ke kejuruteraan konteks dan memori dalam Pelajaran 12 dan 13.

### Diubah

- **Panduan perkhidmatan Pelajaran 02** kini menggunakan Microsoft Foundry Agent Service (dahulunya Azure AI Agent Service), membuang kenyataan umum bahawa perkhidmatan itu berada dalam pratonton awam, membezakan tindanan V2 kursus daripada contoh SDK thread/run legasi dan memautkan dokumentasi semasa.
- **Panduan pengehosan Pelajaran 16** kini membezakan pemilikan orkestrasi dalam ejen dihoskan daripada orkestrasi yang diurus Foundry dalam ejen gesaan. Pratonton harness Microsoft Copilot tidak disyorkan untuk beban kerja pengeluaran.
- **Pembetulan berdasarkan sumber semasa** termasuk Work IQ Dev Tools sebagai laluan pro-code yang disyorkan untuk senario ejen deklaratif Microsoft 365 yang disokong dan pilihan Copilot Studio untuk mencipta ejen berkuasa harness daripada ejen harness standard.

### Nota dan batasan yang diketahui

- Aliran kerja deklaratif Foundry (pratonton) ditamatkan pada **1 Disember 2026**; gambaran keseluruhan mengarahkan pembaca kepada orkestrasi berasaskan kod Microsoft Agent Framework dan panduan migrasi.
- Sumber disemak pada **2 Disember 2026**. Contoh kod, buku nota, kebergantungan dan CI tidak berubah. Terjemahan dan imej terjemahan diserahkan kepada Co-op Translator selepas gabungan.

## [Dikeluarkan] — 2026-07-14

Keluaran ini memindahkan kursus daripada dua model yang baru ditamatkan, memigrasikan baki buku nota Pelajaran kepada API Microsoft Agent Framework yang stabil dan mengesahkan buku nota Python terhadap penggunaan Microsoft Foundry secara langsung.

### Diubah

- **Beralih daripada model yang ditamatkan (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Kedua-dua `gpt-4.1` dan `gpt-4.1-mini` kini ditamatkan (tarikh penamatan yang diterbitkan ialah **14 Oktober 2026**). Semua rujukan kursus (dokumen, `.env.example`, buku nota dan contoh Python/.NET) digantikan dengan `gpt-5-mini` yang tidak ditamatkan. Contoh penghalaan model Pelajaran 16 mengekalkan perbandingan model kecil/besar menggunakan `gpt-5-nano` (kecil) dan `gpt-5-mini` (besar). Fail pihak ketiga yang dibekalkan ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), teks GitHub Models bersejarah dan nota keupayaan kemahiran `azure-openai-to-responses` sengaja dibiarkan tanpa perubahan.
- **Buku nota serahan Pelajaran 14 dimigrasikan kepada API stabil.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) kini menggunakan `agent_framework.orchestrations.HandoffBuilder` dengan `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, penstriman berasaskan `event.type` dan `FoundryChatClient` (menggantikan simbol `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` yang dibuang sebelum versi 1.0).
- **Buku nota human-in-the-loop Pelajaran 14 dimigrasikan kepada API stabil.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) kini menjeda melalui `ctx.request_info(...)` + `@response_handler` (menggantikan `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse` yang dibuang), dibina dengan `WorkflowBuilder(start_executor=..., output_executors=[...])`, mengendalikan output berstruktur melalui `default_options={"response_format": ...}` dan menggunakan jawapan berskrip supaya buku nota berjalan tanpa pengawasan (tiada `input()` yang menyekat).
- **Konfigurasi persekitaran** ([.env.example](../../.env.example)): nama penggunaan model ditukar kepada `gpt-5-mini`; `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (penghalaan Pelajaran 16) dan `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` yang sebelum ini tiada (penggunaan browser Pelajaran 15) ditambah.
- **Kebergantungan** ([requirements.txt](../../requirements.txt)): `agent-framework`, `agent-framework-foundry` dan `agent-framework-openai` dipinkan kepada `~=1.10.0` untuk set yang konsisten dan disahkan (versi 1.11.0 mengandungi perubahan pemecah keserasian eksperimen pada antara muka yang digunakan oleh pelajaran ini).

### Nota dan batasan yang diketahui

- **Disahkan terhadap Microsoft Foundry secara langsung.** Buku nota Python dilaksanakan tanpa kepala dengan `nbconvert` terhadap projek Microsoft Foundry yang menggunakan `gpt-5-mini` (dan `gpt-5-nano` untuk penghalaan Pelajaran 16). Gunakan model setara yang tidak ditamatkan dalam projek anda sendiri; buku nota membaca nama penggunaan daripada `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Sesetengah pelajaran masih memerlukan sumber tambahan.** Pelajaran 05 memerlukan Azure AI Search; aliran kerja Bing-grounding Pelajaran 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) memerlukan sambungan Bing dan alat dihoskan Microsoft Foundry Agent Service; Pelajaran 13 (Cognee) dan Pelajaran 17 (Foundry Local) memerlukan masa jalan masing-masing.

## [Dikeluarkan] — 2026-07-13

Keluaran ini menambah dua pelajaran baharu yang melengkapkan laluan penggunaan — meningkatkan skala ejen kepada Microsoft Foundry dan mengecilkannya kepada satu stesen kerja — serta saluran paip ujian asap, navigasi kursus yang dikemas kini, kemahiran pelajar baharu dan penjenamaan yang dikemas kini.

### Ditambah

- **Pelajaran 16 — Menggunakan Ejen Boleh Skala dengan Microsoft Foundry.** Pelajaran baharu [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) dan buku nota yang boleh dijalankan [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) yang membina ejen sokongan pelanggan untuk pengeluaran (alat, RAG, memori, penghalaan model, cache respons, kelulusan manusia, gerbang penilaian dan penjejakan OpenTelemetry), dengan rajah Mermaid pembangunan/penggunaan/masa jalan, semakan pengetahuan, tugasan dan cabaran.
- **Pelajaran 17 — Mencipta Ejen AI Setempat dengan Foundry Local dan Qwen.** Pelajaran baharu [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) dan buku nota [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) yang membina pembantu kejuruteraan yang berfungsi sepenuhnya pada peranti (pemanggilan fungsi Qwen melalui Foundry Local, alat fail berkotak pasir, RAG setempat dengan Chroma, MCP setempat pilihan), dengan rajah setempat sahaja/RAG setempat/pemanggilan alat, semakan pengetahuan, tugasan dan cabaran.
- **Saluran paip ujian asap.** Aliran kerja [Ujian Asap AI](https://github.com/marketplace/actions/ai-smoke-test) baharu [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) serta katalog bagi setiap pelajaran di bawah [tests/](./tests/README.md) untuk ejen yang boleh digunakan dalam Pelajaran 01, 04, 05 dan 16, bersama README indeks yang memetakan setiap katalog kepada pelajaran dan nama ejen dihoskan. Pelajaran 16 mendapat bahagian "Mengesahkan Ejen yang Digunakan dengan Ujian Asap"; Pelajaran 01/04/05 mendapat penunjuk ujian asap pilihan.
- **Kemahiran pelajar.** Kemahiran Ejen baharu di bawah `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (menggabungkan panduan Pelajaran 16 dan 17) dan [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (cara mengesahkan contoh buku nota terhadap persediaan Microsoft Foundry / Azure OpenAI secara langsung).
- **Pelaksana pengesahan buku nota.** [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) baharu yang melaksanakan setiap buku nota Python tanpa kepala dengan `nbconvert` dan mencetak matriks LULUS/GAGAL (serta `results.json`). Ia mengesan root repositori dan Python secara automatik, mengecualikan buku nota bukan kursus (`.venv`, `site-packages`, `translations`, aset templat kemahiran) dan buku nota `.NET` secara lalai, serta menyokong `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet` dan `-Python`.
- **Navigasi kursus.** Pautan pelajaran Sebelumnya/Seterusnya ditambah pada Pelajaran 11–15 (yang sebelum ini tiada) supaya keseluruhan kursus bersambung 00 → 18 dalam kedua-dua arah.
- **Imej kecil baharu.** Imej kecil pelajaran untuk Pelajaran 16 dan 17, serta imej sosial repositori yang dikemas kini [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (kini mengiklankan dua pelajaran baharu dan URL `aka.ms/ai-agents-beginners`).
- **Kebergantungan** ([requirements.txt](../../requirements.txt)): `foundry-local-sdk` dan `chromadb` ditambah untuk Pelajaran 17.

### Diubah

- Jadual pelajaran **[README.md](./README.md) utama**: Pelajaran 16 dan 17 kini memaut kepada kandungannya (sebelum ini "Akan Datang"); imej repositori dinaik taraf kepada `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: Pelajaran 16 dan 17 ditambah pada panduan mengikut pelajaran dan laluan pembelajaran, serta bahagian "Mengesahkan Ejen yang Digunakan dengan Ujian Asap".
- **[AGENTS.md](./AGENTS.md)**: bilangan/penerangan pelajaran dikemas kini (00–18), bahagian pengesahan ujian asap ditambah, serta contoh penamaan sampel Pelajaran 16/17 ditambah.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "Pelajaran Sebelumnya" kini menunjuk kepada Pelajaran 17 (sebelum ini Pelajaran 15), melengkapkan rangkaian.
- **Rujukan model piawai pada model yang tidak ditamatkan.** Menggantikan semua rujukan `gpt-4o` / `gpt-4o-mini` di seluruh kursus (dokumen, `.env.example`, buku nota dan sampel Python/.NET) dengan `gpt-4.1-mini` — `gpt-4o` (semua versi) akan ditamatkan pada 2026. Contoh penghalaan model dalam Pelajaran 16 mengekalkan perbandingan model kecil/besar menggunakan `gpt-4.1-mini` (kecil) dan `gpt-4.1` (besar). Buku nota Python kini memilih model daripada pemboleh ubah persekitaran (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) dan bukannya menetapkan nama model secara terus.

### Nota dan batasan yang diketahui

- **Keizinan ujian asap.** Konfigurasikan rahsia Azure OIDC (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) dan tetapkan identiti beban kerja dengan peranan **Foundry Agent Consumer** pada setiap ejen sasaran, atau pada skop projek apabila menguji berbilang ejen. Identiti aliran kerja tidak memerlukan peranan **Foundry User** pembangun. Lihat [tests/README.md](./tests/README.md).
- **Pelajaran 17 hanya berjalan secara setempat.** Pelajaran ini tiada titik akhir Foundry Responses, jadi tindakan ujian asap tidak terpakai; sahkannya dengan menjalankan buku nota pada komputer anda.

## [Dikeluarkan] — 2026-07-06

Keluaran ini memindahkan kursus kepada **Azure OpenAI Responses API**, menyeragamkan penamaan produk kepada **Microsoft Foundry** dan **Microsoft Agent Framework (MAF)**, menamatkan GitHub Models, mengemas kini versi SDK serta menambah kandungan baharu tentang model setempat dan pengehosan rangka kerja lain pada Foundry.

### Ditambah

- **Kemahiran migrasi** — Memasang Agent Skill [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) (daripada [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) di bawah `.agents/skills/`, termasuk rujukan dan skrip pengimbasnya.
- **Foundry Local (jalankan model pada peranti)** — Bahagian "Penyedia Alternatif: Foundry Local" baharu dalam [00-course-setup/README.md](./00-course-setup/README.md) yang merangkumi pemasangan (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`, dan penyambungan `FoundryLocalManager` kepada Microsoft Agent Framework melalui `OpenAIChatClient`.
- **Mengehos ejen LangChain / LangGraph pada Microsoft Foundry** — Bahagian baharu dalam [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) serta sampel boleh jalan [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) yang menggunakan `langchain-azure-ai[hosting]` dan `ResponsesHostServer` (protokol `/responses`), berdasarkan [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Bahagian "Contoh Dunia Sebenar: Microsoft Project Opal" baharu dalam [15-browser-use/README.md](./15-browser-use/README.md) yang menggambarkan Opal sebagai ejen penggunaan komputer perusahaan dan mengaitkannya dengan konsep kursus (penglibatan manusia, kepercayaan/keselamatan, perancangan, Skills).
- **Sampel Python kedua Pelajaran 02** — Menambah [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (lihat "Diubah" — dimigrasikan daripada buku nota Semantic Kernel yang terdahulu) dan memautkannya dalam README pelajaran.
- Bahagian **Model dan Penyedia** ditambah pada [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Diubah

- **Chat Completions → Responses API (Python).** Sampel yang memanggil model secara langsung telah dimigrasikan daripada Chat Completions kepada Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), menggunakan klien `OpenAI` dengan titik akhir Azure OpenAI `/openai/v1/` yang stabil (tanpa `api_version`). Sampel yang terjejas termasuk:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — panduan lengkap panggilan fungsi (skema alat diratakan kepada format Responses, hasil alat dikembalikan sebagai `function_call_output`, `max_output_tokens`, dll.).
- **GitHub Models → Azure OpenAI.** GitHub Models telah ditamatkan (akan dihentikan pada **Julai 2026**) dan tidak menyokong Responses API. Semua laluan kod GitHub Models ditukar kepada Azure OpenAI / Microsoft Foundry merentas sampel Python dan .NET:
  - Python: Buku nota aliran kerja Pelajaran 08 (`01`–`03`), Pelajaran 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + dokumen `.md` yang disertakan, dan buku nota/aliran kerja dotNET Pelajaran 08 `.md` (`01`–`03`) kini menggunakan `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` dengan `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** `02-semantic-kernel.ipynb` yang terdahulu ditulis semula untuk menggunakan Microsoft Agent Framework dengan Azure OpenAI (Responses API) dan dinamakan semula kepada `02-python-agent-framework-azure-openai.ipynb`.
- **Diseragamkan kepada `FoundryChatClient` + `as_agent`.** Kod README dan buku nota yang merujuk kepada `AzureAIProjectAgentProvider` diseragamkan mengikut corak kanonik yang digunakan oleh Pelajaran 01 dan sampel rangka kerja itu sendiri: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` dengan `provider.as_agent(...)`. Dikemas kini merentas README dan buku nota Pelajaran 02–14 (cth., memori Pelajaran 13, semua buku nota Pelajaran 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Penamaan produk.** Dinamakan semula di seluruh kandungan bahasa Inggeris:
  - "Azure AI Foundry" / "Azure AI Studio" → **Microsoft Foundry**
  - "Azure AI Agent Service" → **Microsoft Foundry Agent Service**
  - (Tidak berubah: "Azure OpenAI", "Azure AI Search", "Azure AI Inference" dan nama pemboleh ubah persekitaran.)
- **Kebergantungan** ([requirements.txt](../../requirements.txt)):
  - Menetapkan versi `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Menetapkan versi `openai>=1.108.1` (minimum untuk Responses API).
  - Mengalih keluar `azure-ai-inference` (hanya digunakan oleh sampel GitHub Models yang telah dimigrasikan).
- **Konfigurasi persekitaran** ([.env.example](../../.env.example)): mengalih keluar pemboleh ubah GitHub Models (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); menambah `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT` dan `AZURE_OPENAI_API_KEY` pilihan; mengemas kini penamaan kepada Microsoft Foundry.
- **Dokumen** — Mengemas kini [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md) dan [STUDY_GUIDE.md](./STUDY_GUIDE.md) untuk perkara di atas (pemboleh ubah persekitaran persediaan, petikan pengesahan, panduan penyedia, penamaan).

### Dialih keluar

- Langkah penyertaan GitHub Models dan pemboleh ubah persekitaran daripada dokumen persediaan (digantikan oleh Azure OpenAI / Microsoft Foundry).

### Keselamatan / Privasi (pembersihan perkongsian awam)

- Memadam output pelaksanaan buku nota Jupyter yang mendedahkan **ID langganan Azure** sebenar, nama kumpulan sumber / sumber dan ID sambungan Bing, serta **laluan fail dan nama pengguna setempat** pembangun, dalam:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Mengesahkan bahawa tiada kunci API, token, ID langganan atau laluan peribadi yang tinggal dalam kandungan bahasa Inggeris yang dijejaki (rujukan `GITHUB_TOKEN` yang masih ada ialah token GitHub Actions dalam aliran kerja dan PAT pelayan GitHub MCP dalam persediaan Pelajaran 11 — kedua-duanya sah dan tidak berkaitan dengan GitHub Models).

### Nota dan batasan yang diketahui

- **Tidak dilaksanakan/dikompil.** Ini ialah sampel pendidikan yang dikemas kini untuk ketepatan API/penamaan; sampel ini tidak dijalankan terhadap sumber Azure langsung, dan sampel .NET tidak dikompil dalam persekitaran ini. Sahkan dengan penggunaan Microsoft Foundry / Azure OpenAI anda sendiri.
- **Penggunaan model mesti menyokong Responses API.** Gunakan penggunaan seperti `gpt-4.1-mini`, `gpt-4.1` atau model `gpt-5.x`. Model lama menyokong fungsi teras Responses tetapi bukan setiap ciri.
- **Versi rangka kerja ejen.** Sampel menyasarkan MAF terkini (`>=1.10.0`). Panggilan penciptaan ejen kanonik ialah `client.as_agent(...)`; API disahkan berdasarkan dokumen rangka kerja yang diterbitkan dan binaan yang dipasang. Jika anda menetapkan versi lain, sahkan ketersediaan kaedah (`as_agent` berbanding `create_agent`).
- **Buku nota aliran kerja 04 Pelajaran 08** sengaja mengekalkan `AzureAIAgentClient` (daripada `agent-framework-azure-ai`) kerana ia menggunakan alat yang dihoskan oleh Microsoft Foundry Agent Service (pembumian Bing, pentafsir kod); buku nota ini sudah berasaskan Responses.
- **Penggunaan lalai .NET.** Dua sampel aliran kerja dotNET Pelajaran 08 sebelum ini menetapkan model tertentu secara terus; kini kedua-duanya lalai kepada `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Jika sampel bergantung pada input multimodal/visi, tetapkan `AZURE_OPENAI_DEPLOYMENT` kepada model yang sesuai.
- **Foundry Local** menyediakan titik akhir **Chat Completions** yang serasi dengan OpenAI dan bertujuan untuk pembangunan setempat; gunakan Azure OpenAI / Microsoft Foundry untuk set ciri Responses API yang lengkap.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->