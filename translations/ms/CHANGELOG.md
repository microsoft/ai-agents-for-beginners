# Log Perubahan

Semua perubahan penting pada **AI Agents for Beginners** kursus didokumenkan dalam fail ini.

## [Released] — 2026-12-07

### Ditambah

- **Panduan log masuk Azure dengan akaun peribadi** dalam [Persediaan Kursus](./00-course-setup/README.md), termasuk pemilihan tenant, penetapan tenant secara pilihan, akses projek Foundry, pengesahan persediaan dan penyelesaian masalah pengesahan.
- **Contoh ejen prompt Foundry dan harness Copilot yang boleh dijalankan** dalam Lesson 02, bersama panduan yang membandingkan jenis ejen prompt, hosted dan Microsoft yang lain.
- **Kebergantungan A2A jauh pilihan** dalam [Lesson 11](./11-agentic-protocols/README.md), diasingkan daripada pemasangan kursus lalai kerana buku nota aliran kerjanya menunjukkan kerjasama dalam proses.
- **Contoh perjalanan serentak dalam Lesson 08 telah dibetulkan** supaya perancang berfungsi secara bebas, setiap jawapan strim dilabel dengan ID pelaksananya, dan panduan sepadan dengan graf fan-out buku nota serta menerangkan bila kebergantungan berjujukan perlu digunakan.

### Diubah

- **Gambaran keseluruhan kursus dan panduan pembelajaran dikemas kini** dalam README utama dan [Study Guide](./STUDY_GUIDE.md), dengan memperjelas laluan Foundry, Azure OpenAI langsung dan penyedia setempat serta pautan kepada prasyarat pelajaran.
- **Pengesahan untuk buku nota Python Agent Framework berasaskan Foundry diseragamkan** kepada kelayakan Azure CLI dengan penentuan tenant pilihan dan pemeriksaan prapenerbangan yang boleh diambil tindakan. Tetapan Azure langsung atau kelayakan tidak disertakan.
- **Pin kebergantungan SDK lalai dikemas kini** dan penyesuai A2A serta SDK pilihan didokumenkan secara berasingan dalam `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Pelayan MCP Lesson 11 dipindahkan kepada MCP SDK 2.x `MCPServer` API**, menyegarkan klien langsungnya untuk `streamable_http_client`, dan mengasingkan set kebergantungan MCP 1.x bagi demo Chainlit. Contoh protokol menunjukkan kemajuan dan elisitasi tanpa pemberitahuan pensampelan atau pengelogan yang dimulakan pelayan dan telah ditamatkan.
- **Panduan kebenaran ujian asap dibetulkan** supaya menggunakan Foundry Agent Consumer untuk identiti beban kerja, bukannya peranan Foundry User pembangun.

### Pengesahan dan batasan

- Set kebergantungan root semasa dan Chainlit terpencil berjaya diselesaikan dengan `pip install --dry-run`; indeks pakej yang diterbitkan mengesahkan bahawa versi Agent Framework, Azure dan MCP yang dipinkan ialah versi semasa.
- Enam ujian stor peristiwa MCP lulus. Ujian penyepaduan loopback pada MCP SDK 2.3.0 menyenaraikan alatan, menerima elisitasi, menjalankan ketiga-tiga alatan pelayan dan menerima panggilan balik kemajuan; graf perjalanan serentak juga lulus pada Agent Framework Core 1.26.0 menggunakan ejen ujian setempat.
- Pengesahan langsung terdahulu meliputi sepuluh buku nota teras Python Agent Framework serta contoh ejen prompt dan harness Lesson 02, dengan lima ujian pengesahan terfokus yang lulus. Pengesahan ini mendahului penyegaran kebergantungan semasa dan tidak membuktikan bahawa setiap buku nota lulus dengan pin semasa.
- Pasangan pakej A2A pilihan lulus pemeriksaan kebergantungan dan pembinaan klien setempat. Saling kendali A2A jauh tidak diuji.
- Log masuk akaun peribadi, pelaksanaan Foundry hosted, pelaksanaan buku nota berasaskan Azure, aliran kerja sambungan Bing Lesson 08 dan penggunaan ejen hosted tidak diuji secara langsung; aliran kerja Lesson 08 diuji menggunakan ejen ujian setempat.
- Tiada tetapan projek langsung atau kelayakan ditambah, dan fail terjemahan tidak diubah.

## [Released] — 2026-12-02

### Ditambah

- **Gambaran keseluruhan jenis ejen Microsoft** dalam [Lesson 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): jadual perbandingan untuk ejen deklaratif Microsoft 365 Copilot/ejen enjin tersuai dan ejen prompt, prompt berasaskan suara serta hosted Microsoft Foundry; harness Microsoft Copilot (pratonton) panduan masa jalan; panduan pemilihan dan tiga soalan semakan pengetahuan.
- **Pautan silang** daripada [Lesson 01](./01-intro-to-ai-agents/README.md), [Lesson 14](./14-microsoft-agent-framework/README.md), dan [Lesson 16](./16-deploying-scalable-agents/README.md), serta pautan ke kejuruteraan konteks dan memori dalam Lessons 12 dan 13.

### Diubah

- **Panduan perkhidmatan Lesson 02** kini menggunakan Microsoft Foundry Agent Service (dahulunya Azure AI Agent Service), membuang kenyataan pratonton awam menyeluruh, membezakan tindanan V2 kursus daripada contoh SDK thread/run legasi, dan memaut ke dokumentasi semasa.
- **Panduan pengehosan Lesson 16** kini membezakan pengaturan sendiri dalam ejen hosted daripada pengaturan yang diurus Foundry dalam ejen prompt. Pratonton harness Microsoft Copilot tidak disyorkan untuk beban kerja produksi.
- **Pembetulan sumber semasa** termasuk Work IQ Dev Tools sebagai laluan pro-code yang disyorkan untuk senario ejen deklaratif Microsoft 365 yang disokong serta pilihan Copilot Studio untuk mencipta ejen berkuasa harness daripada ejen standard-harness.

### Nota dan batasan yang diketahui

- Aliran kerja deklaratif Foundry (pratonton) ditamatkan pada **1 Disember 2026**; gambaran keseluruhan menghala kepada pengaturan berasaskan kod dengan Microsoft Agent Framework dan panduan migrasi.
- Sumber disemak pada **2 Disember 2026**. Sampel kod, buku nota, kebergantungan dan CI tidak berubah. Terjemahan dan imej terjemahan diserahkan kepada Co-op Translator selepas penggabungan.

## [Released] — 2026-07-14

Keluaran ini memindahkan kursus daripada dua model yang baru ditamatkan, memigrasikan buku nota Lesson yang selebihnya kepada API Microsoft Agent Framework yang stabil, dan mengesahkan buku nota Python terhadap penggunaan Microsoft Foundry langsung.

### Diubah

- **Beralih daripada model yang ditamatkan (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Kedua-duanya `gpt-4.1` dan `gpt-4.1-mini` kini ditamatkan (tarikh penamatan yang diterbitkan **14 Oktober 2026**). Semua rujukan kursus digantikan (dokumen, `.env.example`, buku nota Python/dan sampel .NET) dengan yang tidak ditamatkan `gpt-5-mini`. Contoh penghalaan model Lesson 16 mengekalkan perbandingan kecil/besar menggunakan `gpt-5-nano` (kecil) dan `gpt-5-mini` (besar). Fail pihak ketiga yang disertakan ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), teks GitHub Models bersejarah dan `azure-openai-to-responses` nota keupayaan kemahiran sengaja dibiarkan tanpa perubahan.
- **Buku nota serahan Lesson 14 dimigrasikan kepada API stabil.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) kini menggunakan `agent_framework.orchestrations.HandoffBuilder` dengan penstriman berasaskan `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`dan `FoundryChatClient` (menggantikan simbol pra-1.0 yang telah dibuang `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` simbol).
- **Buku nota human-in-the-loop Lesson 14 dimigrasikan kepada API stabil.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) kini berhenti seketika melalui `ctx.request_info(...)` + `@response_handler` (menggantikan yang telah dibuang `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), dibina dengan `WorkflowBuilder(start_executor=..., output_executors=[...])`, memacu output berstruktur melalui `default_options={"response_format": ...}`, dan menggunakan jawapan berskrip supaya buku nota berjalan tanpa pengawasan (tanpa menyekat `input()`).
- **Konfigurasi persekitaran** ([.env.example](../../.env.example)): nama penggunaan model ditukar kepada `gpt-5-mini`; ditambah `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (penghalaan Lesson 16) dan yang sebelum ini tiada `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (Lesson 15 browser-use).
- **Kebergantungan** ([requirements.txt](../../requirements.txt)): dipinkan `agent-framework`, `agent-framework-foundry`, dan `agent-framework-openai` kepada `~=1.10.0` untuk set yang konsisten dan disahkan sendiri (1.11.0 membawa perubahan pemecah keserasian eksperimen kepada permukaan API yang digunakan oleh pelajaran ini).

### Nota dan batasan yang diketahui

- **Disahkan terhadap Microsoft Foundry langsung.** Buku nota Python dilaksanakan tanpa paparan menggunakan `nbconvert` terhadap projek Microsoft Foundry menggunakan `gpt-5-mini` (dan `gpt-5-nano` untuk penghalaan Lesson 16). Gunakan model setara yang tidak ditamatkan dalam projek anda sendiri; buku nota membaca nama penggunaan daripada `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Masih memerlukan sumber tambahan untuk beberapa pelajaran.** Lesson 05 memerlukan Azure AI Search; aliran kerja Bing-grounding Lesson 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) memerlukan sambungan Bing dan alatan hosted Microsoft Foundry Agent Service; Lesson 13 (Cognee) dan Lesson 17 (Foundry Local) memerlukan masa jalannya sendiri.

## [Released] — 2026-07-13

Keluaran ini menambah dua pelajaran baharu yang melengkapkan rangkaian penggunaan — meningkatkan skala ejen kepada Microsoft Foundry dan mengecilkannya kepada satu stesen kerja — serta saluran paip ujian asap, navigasi kursus yang disegarkan, kemahiran pelajar baharu dan penjenamaan yang dikemas kini.

### Ditambah

- **Lesson 16 — Menggunakan Ejen Berskala dengan Microsoft Foundry.** Pelajaran baharu [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) dan buku nota boleh dijalankan [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) membina ejen sokongan pelanggan untuk produksi (alatan, RAG, memori, penghalaan model, cache respons, kelulusan manusia, gerbang penilaian dan pengesanan OpenTelemetry), dengan rajah Mermaid masa jalan/penggunaan/pembangunan, semakan pengetahuan, tugasan dan cabaran.
- **Lesson 17 — Mencipta Ejen AI Setempat dengan Foundry Local dan Qwen.** Pelajaran baharu [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) dan buku nota [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) membina pembantu kejuruteraan yang berfungsi sepenuhnya pada peranti (panggilan fungsi Qwen melalui Foundry Local, alatan fail berkotak pasir, RAG setempat dengan Chroma, MCP setempat pilihan), dengan rajah / RAG setempat / panggilan alatan setempat sahaja, semakan pengetahuan, tugasan dan cabaran.
- **Saluran paip ujian asap.** Baharu [Ujian Asap AI](https://github.com/marketplace/actions/ai-smoke-test) aliran kerja [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) serta katalog bagi setiap pelajaran di bawah [tests/](./tests/README.md) untuk ejen yang boleh digunakan dalam Lessons 01, 04, 05 dan 16, dengan README indeks yang memetakan setiap katalog kepada pelajaran dan nama ejen hosted. Lesson 16 mendapat bahagian "Mengesahkan Ejen yang Digunakan dengan Ujian Asap"; Lessons 01/04/dan 05 mendapat rujukan ujian asap pilihan.
- **Kemahiran pelajar.** Kemahiran Ejen baharu di bawah `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (merangkum panduan Lesson 16 dan 17), dan [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (cara mengesahkan sampel buku nota terhadap Microsoft Foundry langsung / persediaan Azure OpenAI).
- **Pelaksana pengesahan buku nota.** Baharu [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) yang melaksanakan setiap buku nota Python tanpa paparan menggunakan `nbconvert` dan mencetak matriks LULUS/GAGAL (serta `results.json`). Ia mengesan root repositori dan Python secara automatik, mengecualikan buku nota bukan kursus (`.venv`, `site-packages`, `translations`, aset templat kemahiran) dan `.NET` buku nota secara lalai, serta menyokong `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, dan `-Python`.
- **Navigasi kursus.** Menambah pautan Pelajaran Sebelumnya/dan Pelajaran Seterusnya kepada Lessons 11–15 (yang sebelum ini tiada) supaya seluruh kursus bersambung 00 → 18 dalam kedua-dua arah.
- **Imej kecil baharu.** Imej kecil pelajaran untuk Lessons 16 dan 17, serta imej sosial repositori yang disegarkan [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (kini mempromosikan dua pelajaran baharu dan `aka.ms/ai-agents-beginners` URL).
- **Kebergantungan** ([requirements.txt](../../requirements.txt)): ditambah `foundry-local-sdk` dan `chromadb` untuk Lesson 17.

### Diubah

- **Utama [README.md](./README.md)** jadual pelajaran: Lessons 16 dan 17 kini memaut kepada kandungannya (sebelum ini "Akan Datang"); imej repositori dinaik taraf kepada `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: menambah Lessons 16 dan 17 kepada panduan mengikut pelajaran dan laluan pembelajaran, serta bahagian "Mengesahkan Ejen yang Digunakan dengan Ujian Asap".
- **[AGENTS.md](./AGENTS.md)**: mengemas kini bilangan pelajaran/perihalan (00–18), menambah bahagian pengesahan ujian asap, serta menambah contoh penamaan sampel Lesson 16/dan 17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "Pelajaran Sebelumnya" kini merujuk kepada Lesson 17 (sebelum ini Lesson 15), melengkapkan rantaian.
- **Rujukan model diseragamkan kepada model yang tidak ditamatkan sokongannya.** Menggantikan semua `gpt-4o` / `gpt-4o-mini` rujukan merentas kursus (dokumen, `.env.example`, buku nota dan sampel Python/.NET) dengan `gpt-4.1-mini` — `gpt-4o` (semua versi) akan ditamatkan pada 2026. Contoh penghalaan model dalam Lesson 16 mengekalkan perbezaan kecil-besar/menggunakan `gpt-4.1-mini` (kecil) dan `gpt-4.1` (besar). Buku nota Python kini memilih model daripada pemboleh ubah persekitaran (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) dan bukannya menetapkan nama model secara terus.

### Nota dan batasan yang diketahui

- **Uji kebenaran secara ringkas.** Konfigurasikan rahsia Azure OIDC (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) dan berikan identiti beban kerja **Foundry Agent Consumer** pada setiap ejen sasaran, atau pada skop projek apabila menguji berbilang ejen. Identiti aliran kerja tidak memerlukan peranan **Foundry User** . Lihat [README/.md untuk ujian](./tests/README.md).
- **Lesson 17 hanya berjalan secara setempat.** Ia tidak mempunyai titik akhir Foundry Responses, jadi tindakan ujian ringkas tidak terpakai; sahkannya dengan menjalankan buku nota pada stesen kerja anda.

## [Released] — 2026-07-06

Keluaran ini memindahkan kursus kepada **Azure OpenAI Responses API**, menyeragamkan penamaan produk kepada **Microsoft Foundry** dan **Microsoft Agent Framework (MAF)**, menamatkan sokongan GitHub Models, mengemas kini versi SDK dan menambah kandungan baharu tentang model setempat serta pengehosan rangka kerja lain pada Foundry.

### Ditambah

- **Kemahiran migrasi** — Memasang [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (daripada [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) di bawah `.agents/skills/`, termasuk rujukan dan skrip pengimbasnya.
- **Foundry Local (menjalankan model pada peranti)** — Bahagian baharu "Penyedia Alternatif: Foundry Local" dalam [00-course-setup/README.md](./00-course-setup/README.md) merangkumi pemasangan (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`serta penyambungan `FoundryLocalManager` kepada Microsoft Agent Framework melalui `OpenAIChatClient`.
- **Mengehos ejen LangChain / dan LangGraph pada Microsoft Foundry** — Bahagian baharu dalam [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) serta sampel yang boleh dijalankan [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) menggunakan `langchain-azure-ai[hosting]` dan `ResponsesHostServer` (protokol `/responses` tersebut), berdasarkan [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Bahagian baharu "Contoh Dunia Sebenar: Microsoft Project Opal" dalam [15-browser-use/README.md](./15-browser-use/README.md) menggambarkan Opal sebagai ejen penggunaan komputer perusahaan dan memetakannya kepada konsep kursus (manusia dalam gelung, kepercayaan/keselamatan, perancangan, Skills).
- **Sampel Python kedua untuk Lesson 02** — Ditambah [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (lihat "Diubah" — dipindahkan daripada buku nota Semantic Kernel terdahulu) dan dipautkan dalam README pelajaran.
- **Model dan Penyedia** bahagian ditambah pada [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Diubah

- **Chat Completions → Responses API (Python).** Sampel yang memanggil model secara terus telah dipindahkan daripada Chat Completions kepada Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), menggunakan `OpenAI` klien dengan titik akhir Azure OpenAI yang stabil `/openai/v1/` versi (tanpa `api_version`). Sampel yang terjejas termasuk:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — panduan lengkap penggunaan panggilan fungsi (skema alat diratakan kepada format Responses, hasil alat dikembalikan sebagai `function_call_output`, `max_output_tokens`, dan sebagainya.).
- **GitHub Models → Azure OpenAI.** GitHub Models telah ditamatkan (sokongannya pada **Julai 2026**) dan tidak menyokong Responses API. Semua laluan kod GitHub Models telah ditukar kepada Azure OpenAI / Microsoft Foundry merentas sampel Python dan .NET:
  - Python: buku nota aliran kerja Lesson 08 (`01`–`03`), Lesson 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + dokumen `.md` pendamping dan buku nota aliran kerja dotNET Lesson 08/`.md` (`01`–`03`) kini menggunakan `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` dengan `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Yang terdahulu `02-semantic-kernel.ipynb` ditulis semula untuk menggunakan Microsoft Agent Framework dengan Azure OpenAI (Responses API) dan dinamakan semula kepada `02-python-agent-framework-azure-openai.ipynb`.
- **Diseragamkan kepada `FoundryChatClient` + `as_agent`.** Kod README dan buku nota yang merujuk kepada `AzureAIProjectAgentProvider` telah diseragamkan kepada corak kanonik yang digunakan oleh Lesson 01 dan sampel rangka kerja itu sendiri: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` dengan `provider.as_agent(...)`. Dikemas kini merentas README dan buku nota Lesson 02–14 (contohnya, memori Lesson 13, semua buku nota Lesson 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Penamaan produk.** Dinamakan semula di seluruh kandungan bahasa Inggeris:
  - "Azure AI Foundry" / "Azure AI Studio" → **Microsoft Foundry**
  - "Azure AI Agent Service" → **Microsoft Foundry Agent Service**
  - (Tidak berubah: "Azure OpenAI", "Azure AI Search", "Azure AI Inference" dan nama pemboleh ubah persekitaran.)
- **Kebergantungan** ([requirements.txt](../../requirements.txt)):
  - Versi dipinkan `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Versi dipinkan `openai>=1.108.1` (minimum untuk Responses API).
  - Dibuang `azure-ai-inference` (hanya digunakan oleh sampel GitHub Models yang telah dipindahkan).
- **Konfigurasi persekitaran** ([.env.example](../../.env.example)): pemboleh ubah GitHub Models dibuang (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); ditambah `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`dan pilihan `AZURE_OPENAI_API_KEY`; penamaan dikemas kini kepada Microsoft Foundry.
- **Dokumen** — Dikemas kini [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)dan [STUDY_GUIDE.md](./STUDY_GUIDE.md) untuk perkara di atas (pemboleh ubah persekitaran persediaan, cebisan pengesahan, panduan penyedia dan penamaan).

### Dibuang

- Langkah pendaftaran GitHub Models dan pemboleh ubah persekitaran daripada dokumen persediaan (digantikan oleh Azure OpenAI / Microsoft Foundry).

### Keselamatan / Privasi (pembersihan perkongsian awam)

- Output pelaksanaan buku nota Jupyter yang membocorkan ID langganan **Azure sebenar**, nama kumpulan sumber / nama sumber dan ID sambungan Bing, serta **laluan fail setempat dan nama pengguna pembangun**, daripada:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Disahkan bahawa tiada kunci API, token, ID langganan atau laluan peribadi yang masih terdapat dalam kandungan bahasa Inggeris yang dijejak (satu-satunya `GITHUB_TOKEN` rujukan yang masih ada ialah token GitHub Actions dalam aliran kerja dan PAT pelayan GitHub MCP dalam persediaan Lesson 11 — kedua-duanya sah dan tidak berkaitan dengan GitHub Models).

### Nota dan batasan yang diketahui

- **Tidak dijalankan/atau dikompil.** Ini ialah sampel pendidikan yang dikemas kini untuk ketepatan penamaan API/; sampel ini tidak dijalankan terhadap sumber Azure langsung dan sampel .NET tidak dikompil dalam persekitaran ini. Sahkan dengan penggunaan Microsoft Foundry anda sendiri / Azure OpenAI.
- **Penggunaan model mesti menyokong Responses API.** Gunakan penggunaan seperti `gpt-4.1-mini`, `gpt-4.1`, atau `gpt-5.x` model. Model lama menyokong fungsi teras Responses tetapi bukan semua ciri.
- **Versi rangka kerja ejen.** Sampel menggunakan MAF terkini (`>=1.10.0`). Panggilan kanonik untuk mencipta ejen ialah `client.as_agent(...)`; API disahkan berdasarkan dokumentasi rangka kerja yang diterbitkan dan binaan yang dipasang. Jika anda menetapkan versi lain, pastikan kaedah tersedia (`as_agent` berbanding `create_agent`).
- **Buku nota aliran kerja 04 Lesson 08** sengaja mengekalkan `AzureAIAgentClient` (daripada `agent-framework-azure-ai`) kerana ia menggunakan alat dihoskan Microsoft Foundry Agent Service (pembumian Bing, penterjemah kod); ia sudah berasaskan Responses.
- **.Penggunaan lalai .NET.** Dua sampel aliran kerja dotNET Lesson 08 sebelum ini menetapkan model tertentu secara terus; kini sampel tersebut menggunakan `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Jika sampel bergantung pada input/penglihatan multimodal, tetapkan `AZURE_OPENAI_DEPLOYMENT` kepada model yang sesuai.
- **Foundry Local** menyediakan titik akhir yang serasi dengan OpenAI **Chat Completions** dan bertujuan untuk pembangunan setempat; gunakan Azure OpenAI / Microsoft Foundry untuk set ciri Responses API yang lengkap.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->