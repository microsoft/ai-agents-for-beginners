# Catatan Perubahan

Semua perubahan penting pada kursus **AI Agents for Beginners** didokumentasikan dalam file ini.

## [Dirilis] — 2026-12-07

### Ditambahkan

- **Panduan masuk Azure dengan akun pribadi** di [Penyiapan Kursus](./00-course-setup/README.md), termasuk pemilihan tenant, penyematan tenant opsional, akses proyek Foundry, verifikasi penyiapan, dan pemecahan masalah autentikasi.
- **Contoh harness agen prompt Foundry dan Copilot yang dapat dijalankan** di Pelajaran 02, beserta panduan yang membandingkan jenis agen prompt, hosted, dan jenis agen Microsoft lainnya.
- **Dependensi A2A jarak jauh opsional** di [Pelajaran 11](./11-agentic-protocols/README.md), dipisahkan dari instalasi kursus default karena notebook alur kerjanya mendemonstrasikan kolaborasi dalam proses.
- **Contoh perjalanan serentak Pelajaran 08 diperbaiki** agar perencana dapat bekerja secara mandiri, setiap jawaban yang dialirkan diberi label dengan ID eksekutornya, dan panduannya sesuai dengan graf fan-out notebook serta menjelaskan kapan dependensi berurutan sebaiknya digunakan.

### Diubah

- **Ikhtisar kursus dan panduan pembelajaran diperbarui** di README utama dan [Panduan Belajar](./STUDY_GUIDE.md), memperjelas jalur Foundry, Azure OpenAI langsung, dan penyedia lokal serta menautkan prasyarat pelajaran.
- **Autentikasi untuk notebook Python Agent Framework yang didukung Foundry distandardisasi** menggunakan kredensial Azure CLI dengan penargetan tenant opsional dan pemeriksaan prapenerbangan yang dapat ditindaklanjuti. Tidak ada pengaturan Azure aktif atau kredensial yang disertakan.
- **Pin dependensi SDK default diperbarui** dan adaptor serta SDK A2A opsional didokumentasikan secara terpisah di `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Server MCP Pelajaran 11 dimigrasikan ke API `MCPServer` MCP SDK 2.x**, klien langsungnya diperbarui untuk `streamable_http_client`, dan kumpulan dependensi MCP 1.x demo Chainlit diisolasi. Contoh protokol mendemonstrasikan kemajuan dan elisitasi tanpa sampling atau notifikasi pencatatan yang dimulai server yang sudah tidak digunakan lagi.
- **Panduan otorisasi uji asap diperbaiki** agar menggunakan Foundry Agent Consumer untuk identitas beban kerja, bukan peran Foundry User milik pengembang.

### Validasi dan batasan

- Kumpulan dependensi root dan Chainlit yang diisolasi saat ini berhasil diselesaikan dengan `pip install --dry-run`; indeks paket yang diterbitkan mengonfirmasi bahwa versi Agent Framework, Azure, dan MCP yang dipatok adalah versi terbaru.
- Enam pengujian penyimpanan peristiwa MCP berhasil. Pengujian integrasi loopback pada MCP SDK 2.3.0 mencantumkan alat, menerima elisitasi, menjalankan ketiga alat server, dan menerima panggilan balik kemajuan; graf perjalanan serentak juga berhasil diuji pada Agent Framework Core 1.26.0 menggunakan agen pengujian lokal.
- Validasi aktif sebelumnya mencakup sepuluh notebook Python Agent Framework inti dan contoh agen prompt serta harness Pelajaran 02, dengan lima pengujian autentikasi terfokus yang berhasil. Validasi tersebut dilakukan sebelum pembaruan dependensi saat ini dan tidak membuktikan bahwa setiap notebook berhasil menggunakan pin saat ini.
- Sepasang paket A2A opsional lolos pemeriksaan dependensi dan konstruksi klien lokal. Interoperabilitas A2A jarak jauh tidak diuji.
- Masuk dengan akun pribadi, eksekusi Foundry hosted, eksekusi notebook yang didukung Azure, alur kerja koneksi Bing Pelajaran 08, dan deployment agen hosted tidak diuji secara langsung; alur kerja Pelajaran 08 dicoba menggunakan agen pengujian lokal.
- Tidak ada pengaturan proyek aktif atau kredensial yang ditambahkan, dan file terjemahan tidak diubah.

## [Dirilis] — 2026-12-02

### Ditambahkan

- **Ikhtisar jenis agen Microsoft** di [Pelajaran 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): tabel perbandingan untuk agen deklaratif/mesin kustom Microsoft 365 Copilot dan agen prompt, prompt berbasis suara, serta hosted Microsoft Foundry; panduan runtime Microsoft Copilot harness (pratinjau); panduan pemilihan dan tiga pertanyaan pemeriksaan pemahaman.
- **Tautan silang** dari [Pelajaran 01](./01-intro-to-ai-agents/README.md), [Pelajaran 14](./14-microsoft-agent-framework/README.md), dan [Pelajaran 16](./16-deploying-scalable-agents/README.md), serta tautan ke rekayasa konteks dan memori di Pelajaran 12 dan 13.

### Diubah

- **Panduan layanan Pelajaran 02** kini menggunakan Microsoft Foundry Agent Service (sebelumnya Azure AI Agent Service), menghapus pernyataan umum bahwa layanan tersebut dalam pratinjau publik, membedakan tumpukan V2 kursus dari contoh SDK thread/run lama, dan menautkan dokumentasi terkini.
- **Panduan hosting Pelajaran 16** kini membedakan kepemilikan orkestrasi pada agen hosted dari orkestrasi yang dikelola Foundry pada agen prompt. Pratinjau Microsoft Copilot harness tidak direkomendasikan untuk beban kerja produksi.
- **Perbaikan berdasarkan sumber terkini** mencakup Work IQ Dev Tools sebagai jalur pro-code yang direkomendasikan untuk skenario agen deklaratif Microsoft 365 yang didukung dan opsi Copilot Studio untuk membuat agen yang didukung harness dari agen standard-harness.

### Catatan dan batasan yang diketahui

- Foundry declarative workflows (pratinjau) dihentikan pada **1 Desember 2026**; ikhtisar mengarahkan pembaca ke orkestrasi berbasis kode Microsoft Agent Framework dan panduan migrasi.
- Sumber diperiksa pada **2 Desember 2026**. Contoh kode, notebook, dependensi, dan CI tidak berubah. Terjemahan dan gambar yang diterjemahkan diserahkan kepada Co-op Translator setelah penggabungan.

## [Dirilis] — 2026-07-14

Rilis ini memindahkan kursus dari dua model yang baru tidak digunakan lagi, memigrasikan notebook Pelajaran yang tersisa ke API Microsoft Agent Framework yang stabil, dan memvalidasi notebook Python terhadap deployment Microsoft Foundry aktif.

### Diubah

- **Beralih dari model yang tidak digunakan lagi (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** `gpt-4.1` dan `gpt-4.1-mini` kini sama-sama tidak digunakan lagi (tanggal penghentian yang diumumkan **14 Oktober 2026**). Mengganti semua referensi kursus (dokumen, `.env.example`, notebook dan contoh Python/.NET) dengan `gpt-5-mini` yang tidak ditinggalkan. Contoh perutean model Pelajaran 16 mempertahankan perbandingan model kecil/besar menggunakan `gpt-5-nano` (kecil) dan `gpt-5-mini` (besar). File pihak ketiga yang disertakan ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), teks historis GitHub Models, dan catatan kemampuan skill `azure-openai-to-responses` sengaja tidak diubah.
- **Notebook serah-terima Pelajaran 14 dimigrasikan ke API stabil.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) kini menggunakan `agent_framework.orchestrations.HandoffBuilder` dengan `.with_start_agent(...)`, streaming berbasis `HandoffAgentUserRequest.create_response(...)` dan `event.type`, serta `FoundryChatClient` (menggantikan simbol `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` pra-1.0 yang telah dihapus).
- **Notebook human-in-the-loop Pelajaran 14 dimigrasikan ke API stabil.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) kini menjeda melalui `ctx.request_info(...)` + `@response_handler` (menggantikan `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse` yang telah dihapus), membangun dengan `WorkflowBuilder(start_executor=..., output_executors=[...])`, mengarahkan keluaran terstruktur melalui `default_options={"response_format": ...}`, dan menggunakan jawaban yang ditulis sebelumnya agar notebook berjalan tanpa pengawasan (tanpa `input()` yang memblokir).
- **Konfigurasi lingkungan** ([.env.example](../../.env.example)): nama deployment model dialihkan ke `gpt-5-mini`; menambahkan `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (perutean Pelajaran 16) dan `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` yang sebelumnya tidak ada (penggunaan browser Pelajaran 15).
- **Dependensi** ([requirements.txt](../../requirements.txt)): mematok `agent-framework`, `agent-framework-foundry`, dan `agent-framework-openai` ke `~=1.10.0` untuk kumpulan yang konsisten dan tervalidasi (versi 1.11.0 menghadirkan perubahan eksperimental yang merusak antarmuka yang digunakan pelajaran ini).

### Catatan dan batasan yang diketahui

- **Divalidasi terhadap Microsoft Foundry aktif.** Notebook Python dijalankan tanpa antarmuka dengan `nbconvert` pada proyek Microsoft Foundry menggunakan `gpt-5-mini` (dan `gpt-5-nano` untuk perutean Pelajaran 16). Deploy model setara yang tidak ditinggalkan di proyek Anda sendiri; notebook membaca nama deployment dari `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Masih memerlukan sumber daya tambahan untuk beberapa pelajaran.** Pelajaran 05 memerlukan Azure AI Search; alur kerja Bing-grounding Pelajaran 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) memerlukan koneksi Bing dan alat hosted Microsoft Foundry Agent Service; Pelajaran 13 (Cognee) dan Pelajaran 17 (Foundry Local) memerlukan runtime masing-masing.

## [Dirilis] — 2026-07-13

Rilis ini menambahkan dua pelajaran baru yang melengkapi rangkaian deployment — memperluas skala agen hingga Microsoft Foundry dan memperkecilnya hingga satu workstation — serta pipeline uji asap, navigasi kursus yang diperbarui, skill pembelajar baru, dan pencitraan merek yang diperbarui.

### Ditambahkan

- **Pelajaran 16 — Men-deploy Agen yang Dapat Diskalakan dengan Microsoft Foundry.** Pelajaran baru [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) dan notebook yang dapat dijalankan [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) untuk membangun agen dukungan pelanggan produksi (alat, RAG, memori, perutean model, caching respons, persetujuan manusia, gerbang evaluasi, dan penelusuran OpenTelemetry), dengan diagram Mermaid pengembangan/deployment/runtime, pemeriksaan pemahaman, tugas, dan tantangan.
- **Pelajaran 17 — Membuat Agen AI Lokal dengan Foundry Local dan Qwen.** Pelajaran baru [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) dan notebook [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) untuk membangun asisten rekayasa yang sepenuhnya berjalan di perangkat (pemanggilan fungsi Qwen melalui Foundry Local, alat berkas terisolasi, RAG lokal dengan Chroma, MCP lokal opsional), dengan diagram khusus lokal / RAG lokal / pemanggilan alat, pemeriksaan pemahaman, tugas, dan tantangan.
- **Pipeline uji asap.** Alur kerja [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) baru [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) beserta katalog per pelajaran di [tests/](./tests/README.md) untuk agen yang dapat di-deploy di Pelajaran 01, 04, 05, dan 16, dengan README indeks yang memetakan setiap katalog ke pelajaran dan nama agen hosted-nya. Pelajaran 16 mendapatkan bagian "Memvalidasi Agen yang Di-deploy dengan Uji Asap"; Pelajaran 01/04/05 mendapatkan rujukan uji asap opsional.
- **Skill pembelajar.** Agent Skills baru di bawah `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (mengemas panduan Pelajaran 16 dan 17), dan [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (cara memvalidasi contoh notebook terhadap penyiapan Microsoft Foundry / Azure OpenAI aktif).
- **Runner validasi notebook.** [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) baru yang menjalankan setiap notebook Python tanpa antarmuka dengan `nbconvert` dan mencetak matriks PASS/FAIL (serta `results.json`). Runner ini mendeteksi root repositori dan Python secara otomatis, mengecualikan notebook nonkursus (`.venv`, `site-packages`, `translations`, aset templat skill) dan notebook `.NET` secara default, serta mendukung `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, dan `-Python`.
- **Navigasi kursus.** Tautan pelajaran Sebelumnya/Berikutnya ditambahkan ke Pelajaran 11–15 (sebelumnya belum tersedia) agar seluruh kursus tersambung dari 00 → 18 ke kedua arah.
- **Gambar mini baru.** Gambar mini pelajaran untuk Pelajaran 16 dan 17, serta gambar sosial repositori yang diperbarui [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (kini mempromosikan dua pelajaran baru dan URL `aka.ms/ai-agents-beginners`).
- **Dependensi** ([requirements.txt](../../requirements.txt)): menambahkan `foundry-local-sdk` dan `chromadb` untuk Pelajaran 17.

### Diubah

- **Tabel pelajaran [README.md](./README.md) utama:** Pelajaran 16 dan 17 kini ditautkan ke kontennya (sebelumnya "Segera Hadir"); gambar repositori diperbarui ke `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md):** Pelajaran 16 dan 17 ditambahkan ke panduan per pelajaran dan jalur pembelajaran, serta bagian "Memvalidasi Agen yang Di-deploy dengan Uji Asap".
- **[AGENTS.md](./AGENTS.md):** jumlah/deskripsi pelajaran diperbarui (00–18), bagian validasi uji asap ditambahkan, dan contoh penamaan sampel Pelajaran 16/17 ditambahkan.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md):** "Pelajaran Sebelumnya" kini mengarah ke Pelajaran 17 (sebelumnya Pelajaran 15), sehingga rangkaian menjadi lengkap.
- **Referensi model yang distandardisasi pada model yang tidak usang.** Mengganti semua referensi `gpt-4o` / `gpt-4o-mini` di seluruh kursus (dokumen, `.env.example`, notebook dan sampel Python/.NET) dengan `gpt-4.1-mini` — `gpt-4o` (semua versi) akan dihentikan pada 2026. Contoh perutean model di Pelajaran 16 tetap menunjukkan perbandingan model kecil/besar menggunakan `gpt-4.1-mini` (kecil) dan `gpt-4.1` (besar). Notebook Python kini memilih model dari variabel lingkungan (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`), bukan menetapkan nama model secara langsung.

### Catatan dan batasan yang diketahui

- **Otorisasi uji asap.** Konfigurasikan rahasia OIDC Azure (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) dan tetapkan identitas beban kerja **Foundry Agent Consumer** pada setiap agen target, atau pada cakupan proyek saat menguji beberapa agen. Identitas alur kerja tidak memerlukan peran **Foundry User** milik pengembang. Lihat [tests/README.md](./tests/README.md).
- **Pelajaran 17 hanya berjalan secara lokal.** Pelajaran ini tidak memiliki titik akhir Foundry Responses, sehingga tindakan uji asap tidak berlaku; validasi dengan menjalankan notebook di workstation Anda.

## [Dirilis] — 2026-07-06

Rilis ini memigrasikan kursus ke **Azure OpenAI Responses API**, menstandarkan penamaan produk menjadi **Microsoft Foundry** dan **Microsoft Agent Framework (MAF)**, menghentikan GitHub Models, memperbarui versi SDK, serta menambahkan konten baru tentang model lokal dan hosting kerangka kerja lain di Foundry.

### Ditambahkan

- **Keterampilan migrasi** — Memasang Agent Skill [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) (dari [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) di bawah `.agents/skills/`, termasuk referensi dan skrip pemindainya.
- **Foundry Local (jalankan model di perangkat)** — Bagian "Penyedia Alternatif: Foundry Local" baru di [00-course-setup/README.md](./00-course-setup/README.md) yang membahas instalasi (`winget` / `brew`), `foundry model run`, `foundry-local-sdk`, dan menghubungkan `FoundryLocalManager` ke Microsoft Agent Framework melalui `OpenAIChatClient`.
- **Hosting agen LangChain / LangGraph di Microsoft Foundry** — Bagian baru di [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) beserta sampel yang dapat dijalankan [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) yang menggunakan `langchain-azure-ai[hosting]` dan `ResponsesHostServer` (protokol `/responses`), berdasarkan [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Bagian "Contoh di Dunia Nyata: Microsoft Project Opal" baru di [15-browser-use/README.md](./15-browser-use/README.md) yang menjelaskan Opal sebagai agen penggunaan komputer untuk perusahaan dan mengaitkannya dengan konsep kursus (human-in-the-loop, kepercayaan/keamanan, perencanaan, Keterampilan).
- **Sampel Python kedua untuk Pelajaran 02** — Menambahkan [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (lihat "Diubah" — dimigrasikan dari notebook Semantic Kernel sebelumnya) dan menautkannya di README pelajaran.
- Bagian **Model dan Penyedia** ditambahkan ke [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Diubah

- **Chat Completions → Responses API (Python).** Sampel yang memanggil model secara langsung dimigrasikan dari Chat Completions ke Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), menggunakan klien `OpenAI` dengan titik akhir Azure OpenAI `/openai/v1/` yang stabil (tanpa `api_version`). Sampel yang terdampak meliputi:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — panduan lengkap pemanggilan fungsi (skema alat diratakan ke format Responses, hasil alat dikembalikan sebagai `function_call_output`, `max_output_tokens`, dll.).
- **GitHub Models → Azure OpenAI.** GitHub Models sudah usang (akan dihentikan pada **Juli 2026**) dan tidak mendukung Responses API. Semua jalur kode GitHub Models dikonversi ke Azure OpenAI / Microsoft Foundry di seluruh sampel Python dan .NET:
  - Python: Notebook alur kerja Pelajaran 08 (`01`–`03`), Pelajaran 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + dokumentasi pendamping `.md`, dan notebook alur kerja dotNET Pelajaran 08/`.md` (`01`–`03`) kini menggunakan `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` dengan `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** `02-semantic-kernel.ipynb` sebelumnya ditulis ulang agar menggunakan Microsoft Agent Framework dengan Azure OpenAI (Responses API) dan diganti namanya menjadi `02-python-agent-framework-azure-openai.ipynb`.
- **Distandardisasi pada `FoundryChatClient` + `as_agent`.** Kode README dan notebook yang merujuk ke `AzureAIProjectAgentProvider` distandardisasi mengikuti pola kanonis yang digunakan Pelajaran 01 dan sampel kerangka kerjanya sendiri: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` dengan `provider.as_agent(...)`. Diperbarui di README dan notebook Pelajaran 02–14 (misalnya, memori Pelajaran 13, semua notebook Pelajaran 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Penamaan produk.** Diganti di seluruh konten berbahasa Inggris:
  - "Azure AI Foundry" / "Azure AI Studio" → **Microsoft Foundry**
  - "Azure AI Agent Service" → **Microsoft Foundry Agent Service**
  - (Tidak berubah: "Azure OpenAI", "Azure AI Search", "Azure AI Inference", dan nama variabel lingkungan.)
- **Dependensi** ([requirements.txt](../../requirements.txt)):
  - Menetapkan versi `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Menetapkan versi `openai>=1.108.1` (minimum untuk Responses API).
  - Menghapus `azure-ai-inference` (hanya digunakan oleh sampel GitHub Models yang dimigrasikan).
- **Konfigurasi lingkungan** ([.env.example](../../.env.example)): menghapus variabel GitHub Models (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); menambahkan `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`, dan `AZURE_OPENAI_API_KEY` opsional; memperbarui penamaan menjadi Microsoft Foundry.
- **Dokumentasi** — Memperbarui [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md), dan [STUDY_GUIDE.md](./STUDY_GUIDE.md) untuk hal-hal di atas (variabel lingkungan penyiapan, cuplikan verifikasi, panduan penyedia, penamaan).

### Dihapus

- Langkah-langkah orientasi dan variabel lingkungan GitHub Models dari dokumentasi penyiapan (digantikan oleh Azure OpenAI / Microsoft Foundry).

### Keamanan / Privasi (pembersihan untuk berbagi secara publik)

- Menghapus keluaran eksekusi notebook Jupyter yang membocorkan **ID langganan Azure** asli, nama grup sumber daya / sumber daya, dan ID koneksi Bing, serta **jalur file lokal dan nama pengguna** pengembang, di:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Memastikan tidak ada kunci API, token, ID langganan, atau jalur pribadi yang tersisa dalam konten berbahasa Inggris yang dilacak (referensi `GITHUB_TOKEN` yang tersisa adalah token GitHub Actions dalam alur kerja dan PAT server GitHub MCP dalam penyiapan Pelajaran 11 — keduanya sah dan tidak terkait dengan GitHub Models).

### Catatan dan batasan yang diketahui

- **Tidak dijalankan/dikompilasi.** Ini adalah sampel edukasi yang diperbarui agar API/penamaannya benar; sampel tersebut tidak dijalankan terhadap sumber daya Azure aktif, dan sampel .NET tidak dikompilasi di lingkungan ini. Validasi terhadap deployment Microsoft Foundry / Azure OpenAI Anda sendiri.
- **Deployment model harus mendukung Responses API.** Gunakan deployment seperti `gpt-4.1-mini`, `gpt-4.1`, atau model `gpt-5.x`. Model yang lebih lama mendukung fungsionalitas inti Responses, tetapi tidak semua fitur.
- **Versi agent-framework.** Sampel menargetkan MAF terbaru (`>=1.10.0`). Pemanggilan kanonis untuk membuat agen adalah `client.as_agent(...)`; API divalidasi berdasarkan dokumentasi kerangka kerja yang diterbitkan dan build yang terpasang. Jika Anda menetapkan versi lain, pastikan ketersediaan metode (`as_agent` vs `create_agent`).
- **Notebook alur kerja 04 Pelajaran 08** sengaja tetap menggunakan `AzureAIAgentClient` (dari `agent-framework-azure-ai`) karena menggunakan alat yang di-host Microsoft Foundry Agent Service (grounding Bing, interpreter kode); notebook ini sudah berbasis Responses.
- **Deployment default .NET.** Dua sampel alur kerja dotNET Pelajaran 08 sebelumnya menetapkan model tertentu secara langsung; kini keduanya menggunakan `AZURE_OPENAI_DEPLOYMENT` secara default (`gpt-4.1-mini`). Jika sampel bergantung pada input multimodal/visi, tetapkan `AZURE_OPENAI_DEPLOYMENT` ke model yang sesuai.
- **Foundry Local** menyediakan titik akhir **Chat Completions** yang kompatibel dengan OpenAI dan ditujukan untuk pengembangan lokal; gunakan Azure OpenAI / Microsoft Foundry untuk rangkaian fitur Responses API yang lengkap.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->