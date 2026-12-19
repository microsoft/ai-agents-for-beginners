# Catatan Perubahan

Semua perubahan penting pada **AI Agents for Beginners** kursus didokumentasikan dalam file ini.

## [Released] — 2026-12-07

### Ditambahkan

- **Panduan masuk Azure dengan akun pribadi** di [Penyiapan Kursus](./00-course-setup/README.md), termasuk pemilihan tenant, penetapan tenant opsional, akses proyek Foundry, verifikasi penyiapan, dan pemecahan masalah autentikasi.
- **Contoh harness agen prompt Foundry dan Copilot yang dapat dijalankan** di Pelajaran 02, beserta panduan yang membandingkan jenis agen prompt, hosted, dan jenis agen Microsoft lainnya.
- **Dependensi A2A jarak jauh opsional** di [Pelajaran 11](./11-agentic-protocols/README.md), dipisahkan dari instalasi kursus default karena notebook alur kerjanya menunjukkan kolaborasi dalam proses.
- **Contoh perjalanan konkuren di Pelajaran 08 telah diperbaiki** agar perencana bekerja secara independen, setiap jawaban yang dialirkan diberi label dengan ID eksekutornya, dan panduan sesuai dengan graf fan-out notebook serta menjelaskan kapan dependensi berurutan perlu digunakan.

### Diubah

- **Ikhtisar kursus dan panduan pembelajaran diperbarui** di README utama dan [Panduan Belajar](./STUDY_GUIDE.md), memperjelas jalur Foundry, Azure OpenAI langsung, dan penyedia lokal serta menautkan prasyarat pelajaran.
- **Autentikasi untuk notebook Python Agent Framework yang menggunakan Foundry distandardisasi** ke kredensial Azure CLI dengan penargetan tenant opsional dan pemeriksaan prapeluncuran yang dapat ditindaklanjuti. Tidak ada pengaturan atau kredensial Azure aktif yang disertakan.
- **Pin dependensi SDK default diperbarui** dan adapter serta SDK A2A opsional didokumentasikan secara terpisah di `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Server MCP Pelajaran 11 dimigrasikan ke MCP SDK 2.x `MCPServer` API**, dan klien langsungnya diperbarui untuk `streamable_http_client`, serta kumpulan dependensi MCP 1.x untuk demo Chainlit diisolasi. Contoh protokol menunjukkan notifikasi progres dan elisitasi tanpa sampling atau notifikasi pencatatan yang dimulai server dan sudah tidak digunakan lagi.
- **Panduan otorisasi pengujian smoke diperbaiki** agar menggunakan Foundry Agent Consumer untuk identitas beban kerja, bukan peran Foundry User milik pengembang.

### Validasi dan batasan

- Kumpulan dependensi root dan Chainlit yang terisolasi saat ini berhasil dipecahkan dengan `pip install --dry-run`; indeks paket yang diterbitkan mengonfirmasi bahwa versi Agent Framework, Azure, dan MCP yang dipatok adalah versi terkini.
- Enam pengujian penyimpanan peristiwa MCP berhasil. Pengujian integrasi loopback pada MCP SDK 2.3.0 mencantumkan alat, menerima elisitasi, menjalankan ketiga alat server, dan menerima callback progres; graf perjalanan konkuren juga berhasil diuji pada Agent Framework Core 1.26.0 dengan agen pengujian lokal.
- Validasi langsung sebelumnya mencakup sepuluh notebook inti Python Agent Framework serta contoh agen prompt dan harness Pelajaran 02, dengan lima pengujian autentikasi terfokus yang berhasil. Validasi tersebut mendahului pembaruan dependensi saat ini dan tidak membuktikan bahwa semua notebook berhasil dengan versi yang dipatok saat ini.
- Pasangan paket A2A opsional lolos pemeriksaan dependensi dan konstruksi klien lokal. Interoperabilitas A2A jarak jauh tidak diuji.
- Masuk dengan akun pribadi, eksekusi Foundry hosted, proses notebook yang didukung Azure, alur kerja koneksi Bing Pelajaran 08, dan deployment agen hosted tidak diuji secara langsung; alur kerja Pelajaran 08 diuji dengan agen pengujian lokal.
- Tidak ada pengaturan atau kredensial proyek aktif yang ditambahkan, dan file terjemahan tidak diubah.

## [Released] — 2026-12-02

### Ditambahkan

- **Ikhtisar jenis agen Microsoft** di [Pelajaran 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): tabel perbandingan agen deklaratif Microsoft 365 Copilot/agen mesin kustom dan agen prompt, prompt berbasis suara, serta agen hosted Microsoft Foundry; runtime pratinjau Microsoft Copilot harness (pratinjau) ; panduan pemilihan dan tiga pertanyaan pemeriksaan pemahaman.
- **Tautan silang** dari [Pelajaran 01](./01-intro-to-ai-agents/README.md), [Pelajaran 14](./14-microsoft-agent-framework/README.md), dan [Pelajaran 16](./16-deploying-scalable-agents/README.md), serta tautan ke rekayasa konteks dan memori di Pelajaran 12 dan 13.

### Diubah

- **Panduan layanan Pelajaran 02** kini menggunakan Microsoft Foundry Agent Service (sebelumnya Azure AI Agent Service), menghapus pernyataan pratinjau publik yang menyeluruh, membedakan tumpukan V2 kursus dari contoh SDK thread/run lama, serta menautkan dokumentasi terkini.
- **Panduan hosting Pelajaran 16** kini membedakan orkestrasi yang dikelola sendiri dalam agen hosted dari orkestrasi yang dikelola Foundry dalam agen prompt. Pratinjau Microsoft Copilot harness tidak direkomendasikan untuk beban kerja produksi.
- **Koreksi sumber terkini** mencakup Work IQ Dev Tools sebagai jalur pro-code yang direkomendasikan untuk skenario agen deklaratif Microsoft 365 yang didukung, serta opsi Copilot Studio untuk membuat agen yang didukung harness dari agen standard-harness.

### Catatan dan batasan yang diketahui

- Alur kerja deklaratif Foundry (pratinjau) dihentikan pada **1 Desember 2026**; ikhtisar mengarahkan pembaca ke orkestrasi berbasis kode Microsoft Agent Framework dan panduan migrasi.
- Sumber diperiksa pada **2 Desember 2026**. Contoh kode, notebook, dependensi, dan CI tidak berubah. Terjemahan dan gambar terjemahan diserahkan kepada Co-op Translator setelah penggabungan.

## [Released] — 2026-07-14

Rilis ini memindahkan kursus dari dua model yang baru saja dinyatakan tidak digunakan lagi, memigrasikan notebook Pelajaran yang tersisa ke API stabil Microsoft Agent Framework, dan memvalidasi notebook Python terhadap deployment Microsoft Foundry aktif.

### Diubah

- **Beralih dari model yang tidak digunakan lagi (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Baik `gpt-4.1` maupun `gpt-4.1-mini` kini tidak digunakan lagi (tanggal penghentian yang diumumkan **14 Oktober 2026**). Mengganti semua referensi kursus (dokumentasi, `.env.example`, notebook dan contoh Python/.NET) dengan yang tidak ditandai usang `gpt-5-mini`. Contoh perutean model Pelajaran 16 mempertahankan kontras kecil/besar dengan menggunakan `gpt-5-nano` (kecil) dan `gpt-5-mini` (besar). File pihak ketiga yang disertakan ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), teks GitHub Models historis, dan `azure-openai-to-responses` catatan kemampuan skill sengaja tidak diubah.
- **Notebook serah terima Pelajaran 14 dimigrasikan ke API stabil.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) kini menggunakan `agent_framework.orchestrations.HandoffBuilder` dengan streaming berbasis `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`, dan `FoundryChatClient` (menggantikan `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` simbol pra-1.0 yang telah dihapus).
- **Notebook human-in-the-loop Pelajaran 14 dimigrasikan ke API stabil.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) kini menjeda melalui `ctx.request_info(...)` + `@response_handler` (menggantikan `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), membangun dengan `WorkflowBuilder(start_executor=..., output_executors=[...])`, mengalirkan output terstruktur melalui `default_options={"response_format": ...}`, dan menggunakan jawaban skrip agar notebook berjalan tanpa pengawasan (tanpa pemblokiran `input()`).
- **Konfigurasi lingkungan** ([.env.example](../../.env.example)): nama deployment model dialihkan ke `gpt-5-mini`; ditambahkan `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (perutean Pelajaran 16) dan yang sebelumnya belum ada `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (penggunaan browser Pelajaran 15).
- **Dependensi** ([requirements.txt](../../requirements.txt)): mematok `agent-framework`, `agent-framework-foundry`, dan `agent-framework-openai` ke `~=1.10.0` untuk kumpulan yang konsisten dan tervalidasi (1.11.0 menghadirkan perubahan eksperimental yang merusak pada antarmuka yang digunakan pelajaran ini).

### Catatan dan batasan yang diketahui

- **Divalidasi terhadap Microsoft Foundry aktif.** Notebook Python dijalankan tanpa antarmuka grafis dengan `nbconvert` terhadap proyek Microsoft Foundry menggunakan `gpt-5-mini` (dan `gpt-5-nano` untuk perutean Pelajaran 16). Deploy model setara yang tidak ditandai usang di proyek Anda sendiri; notebook membaca nama deployment dari `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Beberapa pelajaran masih memerlukan sumber daya tambahan.** Pelajaran 05 memerlukan Azure AI Search; alur kerja grounding Bing Pelajaran 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) memerlukan koneksi Bing dan alat hosted Microsoft Foundry Agent Service; Pelajaran 13 (Cognee) dan Pelajaran 17 (Foundry Local) memerlukan runtime masing-masing.

## [Released] — 2026-07-13

Rilis ini menambahkan dua pelajaran baru yang melengkapi rangkaian deployment — meningkatkan skala agen hingga Microsoft Foundry dan menurunkannya hingga satu workstation — serta pipeline pengujian smoke, navigasi kursus yang diperbarui, keterampilan baru bagi pelajar, dan branding yang diperbarui.

### Ditambahkan

- **Pelajaran 16 — Mendeploy Agen Berskala dengan Microsoft Foundry.** Pelajaran baru [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) dan notebook yang dapat dijalankan [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) untuk membangun agen dukungan pelanggan produksi (dengan alat, RAG, memori, perutean model, caching respons, persetujuan manusia, gerbang evaluasi, dan pelacakan OpenTelemetry), dengan diagram Mermaid untuk pengembangan/deployment/runtime, pemeriksaan pemahaman, tugas, dan tantangan.
- **Pelajaran 17 — Membuat Agen AI Lokal dengan Foundry Local dan Qwen.** Pelajaran baru [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) dan notebook [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) untuk membangun asisten rekayasa yang sepenuhnya berjalan di perangkat (dengan pemanggilan fungsi Qwen melalui Foundry Local, alat file dalam sandbox, RAG lokal dengan Chroma, MCP lokal opsional), dengan diagram khusus lokal untuk / RAG lokal / pemanggilan alat, pemeriksaan pemahaman, tugas, dan tantangan.
- **Pipeline pengujian smoke.** Baru [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) workflow [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) serta katalog per pelajaran di bawah [tests/](./tests/README.md) untuk agen yang dapat di-deploy di Pelajaran 01, 04, 05, dan 16, dengan README indeks yang memetakan setiap katalog ke pelajaran dan nama agen hosted-nya. Pelajaran 16 mendapat bagian "Memvalidasi Agen yang Di-deploy dengan Pengujian Smoke"; Pelajaran 01/04/dan 05 mendapat tautan opsional ke pengujian smoke.
- **Keterampilan pelajar.** Agent Skills baru di bawah `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (untuk mengemas panduan Pelajaran 16 dan 17), serta [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (tentang cara memvalidasi contoh notebook terhadap Microsoft Foundry aktif / penyiapan Azure OpenAI).
- **Runner validasi notebook.** Baru [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) yang menjalankan setiap notebook Python tanpa antarmuka grafis dengan `nbconvert` dan mencetak matriks LULUS/GAGAL (serta `results.json`). Runner secara otomatis mendeteksi root repositori dan Python, mengecualikan notebook nonkursus (`.venv`, `site-packages`, `translations`, aset templat skill) dan `.NET` notebook secara default, serta mendukung `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, dan `-Python`.
- **Navigasi kursus.** Menambahkan tautan Pelajaran Sebelumnya/Pelajaran Berikutnya ke Pelajaran 11–15 (yang sebelumnya belum ada) sehingga seluruh kursus tersambung dari 00 → 18 dalam kedua arah.
- **Thumbnail baru.** Thumbnail pelajaran untuk Pelajaran 16 dan 17, serta gambar sosial repositori yang diperbarui [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (kini mempromosikan dua pelajaran baru dan `aka.ms/ai-agents-beginners` URL).
- **Dependensi** ([requirements.txt](../../requirements.txt)): ditambahkan `foundry-local-sdk` dan `chromadb` untuk Pelajaran 17.

### Diubah

- **Utama [README.md](./README.md)** tabel pelajaran: Pelajaran 16 dan 17 kini ditautkan ke kontennya (sebelumnya berstatus "Segera Hadir"); gambar repositori diperbarui ke `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: Pelajaran 16 dan 17 ditambahkan ke panduan per pelajaran dan jalur pembelajaran, serta ditambahkan bagian "Memvalidasi Agen yang Di-deploy dengan Pengujian Smoke".
- **[AGENTS.md](./AGENTS.md)**: jumlah pelajaran/deskripsi (00–18)diperbarui, bagian validasi pengujian smoke ditambahkan, dan contoh penamaan sampel Pelajaran 16/dan 17 ditambahkan.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: ""Pelajaran Sebelumnya" kini mengarah ke Pelajaran 17 (sebelumnya Pelajaran 15), sehingga rangkaian pelajaran menjadi lengkap.
- **Menstandarkan referensi model pada model yang tidak ditandai usang.** Mengganti semua `gpt-4o` / `gpt-4o-mini` referensi di seluruh kursus (dokumen, `.env.example`, notebook Python/dan contoh .NET) dengan `gpt-4.1-mini` — `gpt-4o` (semua versi) akan dihentikan pada 2026. Contoh perutean model di Pelajaran 16 mempertahankan perbandingan/besar `gpt-4.1-mini` (kecil) dan `gpt-4.1` (besar). Notebook Python kini memilih model dari variabel lingkungan (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) alih-alih menetapkan nama model secara langsung.

### Catatan dan batasan yang diketahui

- **Uji cepat otorisasi.** Konfigurasikan rahasia OIDC Azure (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) dan tetapkan identitas beban kerja **Foundry Agent Consumer** pada setiap agen target, atau di cakupan proyek saat menguji beberapa agen. Identitas alur kerja tidak memerlukan peran **Foundry User** . Lihat [README.md pengujian/README.md](./tests/README.md).
- **Pelajaran 17 hanya berjalan lokal.** Pelajaran ini tidak memiliki endpoint Foundry Responses, sehingga tindakan uji cepat tidak berlaku; validasi dengan menjalankan notebook di komputer kerja Anda.

## [Released] — 2026-07-06

Rilis ini memigrasikan kursus ke **Azure OpenAI Responses API**, menstandarkan penamaan produk menjadi **Microsoft Foundry** dan **Microsoft Agent Framework (MAF)**, menghentikan GitHub Models, memperbarui versi SDK, dan menambahkan konten baru tentang model lokal serta hosting kerangka kerja lain di Foundry.

### Ditambahkan

- **Keterampilan migrasi** — Memasang [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (dari [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) di `.agents/skills/`, termasuk referensi dan skrip pemindainya.
- **Foundry Local (menjalankan model di perangkat)** — Bagian "Penyedia Alternatif: Foundry Local" baru di [00-course-setup/README.md](./00-course-setup/README.md) yang mencakup instalasi (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`, dan integrasi `FoundryLocalManager` dengan Microsoft Agent Framework melalui `OpenAIChatClient`.
- **Hosting agen LangChain / dan LangGraph di Microsoft Foundry** — Bagian baru di [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) serta contoh yang dapat dijalankan [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) yang menggunakan `langchain-azure-ai[hosting]` dan `ResponsesHostServer` (protokol `/responses` protokol), berdasarkan [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Bagian "Contoh Dunia Nyata: Microsoft Project Opal" baru di [15-browser-use/README.md](./15-browser-use/README.md) yang menjelaskan Opal sebagai agen penggunaan komputer untuk perusahaan dan mengaitkannya dengan konsep kursus (human-in-the-loop, kepercayaan/keamanan, perencanaan, Skills).
- **Contoh Python kedua untuk Pelajaran 02** — Ditambahkan [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (lihat bagian "Diubah" — dimigrasikan dari notebook Semantic Kernel sebelumnya) dan ditautkan di README pelajaran.
- **Model dan Penyedia** bagian ditambahkan ke [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Diubah

- **Chat Completions → Responses API (Python).** Contoh yang memanggil model secara langsung dimigrasikan dari Chat Completions ke Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), menggunakan `OpenAI` klien dengan endpoint Azure OpenAI yang stabil `/openai/v1/` endpoint (tidak `api_version`). Contoh yang terdampak meliputi:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — panduan lengkap pemanggilan fungsi (skema alat diratakan ke format Responses, hasil alat dikembalikan sebagai `function_call_output`, `max_output_tokens`, dan sebagainya.).
- **GitHub Models → Azure OpenAI.** GitHub Models sudah usang (akan dihentikan pada **Juli 2026**) dan tidak mendukung Responses API. Semua jalur kode GitHub Models diubah ke Azure OpenAI / Microsoft Foundry di seluruh contoh Python dan .NET:
  - Python: notebook alur kerja Pelajaran 08 (`01`–`03`), Pelajaran 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + dokumentasi pendamping `.md` serta notebook alur kerja dotNET Pelajaran 08/`.md` (`01`–`03`) kini menggunakan `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` dengan `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** Notebook sebelumnya `02-semantic-kernel.ipynb` ditulis ulang agar menggunakan Microsoft Agent Framework dengan Azure OpenAI (Responses API) dan diubah namanya menjadi `02-python-agent-framework-azure-openai.ipynb`.
- **Distandardisasi pada `FoundryChatClient` + `as_agent`.** Kode README dan notebook yang merujuk pada `AzureAIProjectAgentProvider` distandardisasi mengikuti pola kanonis yang digunakan oleh Pelajaran 01 dan contoh kerangka kerja itu sendiri: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` dengan `provider.as_agent(...)`. Diperbarui di seluruh README dan notebook Pelajaran 02–14 (misalnya, memori Pelajaran 13, semua notebook Pelajaran 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Penamaan produk.** Diubah namanya di seluruh konten berbahasa Inggris:
  - "Azure AI Foundry" / "Azure AI Studio" → **Microsoft Foundry**
  - "Azure AI Agent Service" → **Microsoft Foundry Agent Service**
  - (Tidak diubah: "Azure OpenAI", "Azure AI Search", "Azure AI Inference", dan nama variabel lingkungan.)
- **Dependensi** ([requirements.txt](../../requirements.txt)):
  - Versi dipatok `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Versi dipatok `openai>=1.108.1` (minimum untuk Responses API).
  - Dihapus `azure-ai-inference` (hanya digunakan oleh contoh GitHub Models yang dimigrasikan).
- **Konfigurasi lingkungan** ([.env.example](../../.env.example)): variabel GitHub Models dihapus (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); ditambahkan `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`, serta opsional `AZURE_OPENAI_API_KEY`; penamaan diperbarui menjadi Microsoft Foundry.
- **Dokumentasi** — Diperbarui [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md), dan [STUDY_GUIDE.md](./STUDY_GUIDE.md) untuk hal-hal di atas (variabel lingkungan penyiapan, cuplikan verifikasi, panduan penyedia, penamaan).

### Dihapus

- Langkah orientasi GitHub Models dan variabel lingkungan dari dokumentasi penyiapan (digantikan oleh Azure OpenAI / Microsoft Foundry).

### Keamanan / Privasi (pembersihan berbagi publik)

- Menghapus keluaran eksekusi notebook Jupyter yang membocorkan ID langganan Azure asli **ID langganan Azure**, grup sumber daya / nama sumber daya, dan ID koneksi Bing, serta **jalur file lokal dan nama pengguna pengembang**, di:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Memastikan tidak ada kunci API, token, ID langganan, atau jalur pribadi yang tersisa dalam konten berbahasa Inggris yang dilacak (yang `GITHUB_TOKEN` masih ada adalah token GitHub Actions dalam alur kerja dan PAT server GitHub MCP di penyiapan Pelajaran 11 — keduanya sah dan tidak terkait dengan GitHub Models).

### Catatan dan batasan yang diketahui

- **Tidak dijalankan/dikompilasi.** Ini adalah contoh edukatif yang diperbarui untuk ketepatan penamaan API/; contoh-contoh ini tidak dijalankan terhadap sumber daya Azure aktif, dan contoh .NET tidak dikompilasi di lingkungan ini. Validasi terhadap Microsoft Foundry Anda sendiri / deployment Azure OpenAI.
- **Deployment model harus mendukung Responses API.** Gunakan deployment seperti `gpt-4.1-mini`, `gpt-4.1`, atau `gpt-5.x` model. Model lama mendukung fungsi inti Responses, tetapi tidak semua fiturnya.
- **Versi agent framework.** Contoh-contoh ini menargetkan MAF versi terbaru (`>=1.10.0`). Pemanggilan kanonis untuk membuat agen adalah `client.as_agent(...)`; API divalidasi berdasarkan dokumentasi yang diterbitkan kerangka kerja dan build yang terpasang. Jika Anda menetapkan versi lain, pastikan ketersediaan metode (`as_agent` dibandingkan dengan `create_agent`).
- **Notebook alur kerja 04 Pelajaran 08** sengaja tetap menggunakan `AzureAIAgentClient` (dari `agent-framework-azure-ai`) karena menggunakan alat yang dihosting Microsoft Foundry Agent Service (grounding Bing, interpreter kode); notebook ini sudah berbasis Responses.
- **.Deployment default NET.** Dua contoh alur kerja dotNET Pelajaran 08 sebelumnya menetapkan model tertentu secara langsung; kini keduanya menggunakan default `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Jika contoh bergantung pada/input visual, tetapkan `AZURE_OPENAI_DEPLOYMENT` ke model yang sesuai.
- **Foundry Local** menyediakan endpoint yang kompatibel dengan OpenAI **Chat Completions** dan ditujukan untuk pengembangan lokal; gunakan Azure OpenAI / Microsoft Foundry untuk rangkaian fitur Responses API secara penuh.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->