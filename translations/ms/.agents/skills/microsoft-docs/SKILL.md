---
name: microsoft-docs
---
# Microsoft Docs

Kemahiran penyelidikan untuk ekosistem teknologi Microsoft. Meliputi learn.microsoft.com dan dokumentasi di luarnya (repositori VS Code, GitHub, Aspire, Agent Framework).

---

## Lalai: Microsoft Learn MCP

Gunakan alat ini untuk **semua kandungan di learn.microsoft.com** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows dan banyak lagi. Ini ialah alat utama untuk sebahagian besar pertanyaan dokumentasi Microsoft.

| Alat | Tujuan |
|------|---------|
| `microsoft_docs_search` | Cari di learn.microsoft.com — konsep, panduan, tutorial, konfigurasi |
| `microsoft_code_sample_search` | Cari cebisan kod berfungsi daripada dokumen Learn. Berikan `language` (`python`, `csharp`, dan sebagainya.) untuk hasil terbaik |
| `microsoft_docs_fetch` | Dapatkan kandungan halaman penuh daripada URL tertentu (apabila petikan carian tidak mencukupi) |

Gunakan `microsoft_docs_fetch` selepas carian apabila anda memerlukan tutorial lengkap, semua pilihan konfigurasi atau apabila petikan carian dipendekkan.

---

## Pengecualian: Bila Perlu Menggunakan Alat Lain

Kategori berikut berada **di luar** learn.microsoft.com. Sebaliknya, gunakan alat yang dinyatakan.

### Aspire — Gunakan Aspire MCP Server (diutamakan) atau Context7

Dokumentasi Aspire tersedia di **aspire.dev**, bukan Learn. Alat terbaik bergantung pada versi Aspire CLI anda:

**CLI 13.2+** (disyorkan) — Pelayan Aspire MCP merangkumi alat carian dokumentasi terbina dalam:

| Alat MCP | Perihalan |
|----------|-------------|
| `list_docs` | Menyenaraikan semua dokumentasi yang tersedia daripada aspire.dev |
| `search_docs` | Carian leksikal berwajaran merentas kandungan aspire.dev |
| `get_doc` | Mendapatkan dokumen tertentu berdasarkan slug |

Ini disertakan dalam Aspire CLI 13.2 ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). Untuk mengemas kini: `aspire update --self --channel daily`.

**CLI 13.1** — Pelayan MCP menyediakan carian integrasi (`list_integrations`, `get_integration_docs`) tetapi **tidak menyediakan** carian dokumentasi. Gunakan Context7 sebagai alternatif:

| ID pustaka | Gunakan untuk |
|---|---|
| `/microsoft/aspire.dev` | Utama — panduan, integrasi, rujukan CLI, penggunaan |
| `/microsoft/aspire` | Kod sumber Runtime — dalaman API, butiran pelaksanaan |
| `/communitytoolkit/aspire` | Integrasi komuniti — Go, Java, Node.js, Ollama |

### VS Code — Gunakan Context7

Dokumentasi VS Code tersedia di **code.visualstudio.com**, bukan Learn.

| ID pustaka | Gunakan untuk |
|---|---|
| `/websites/code_visualstudio` | Dokumentasi pengguna — tetapan, ciri, penyahpepijatan, pembangunan jauh |
| `/websites/code_visualstudio_api` | API sambungan — paparan web, TreeView, arahan, titik sumbangan |

### GitHub — Gunakan Context7

Dokumentasi GitHub tersedia di **docs.github.com** dan **cli.github.com**.

| ID pustaka | Gunakan untuk |
|---|---|
| `/websites/github_en` | Actions, API, repositori, keselamatan, pentadbiran, Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) arahan dan bendera |

### Agent Framework — Gunakan Learn MCP + Context7

Tutorial Agent Framework tersedia di learn.microsoft.com (gunakan `microsoft_docs_search`), tetapi **repositori GitHub** mempunyai butiran peringkat API yang sering lebih terkini daripada dokumentasi yang diterbitkan — khususnya rujukan API REST DevUI, pilihan CLI dan integrasi .NET.

| ID pustaka | Gunakan untuk |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | Tutorial — panduan DevUI, penjejakan, orkestrasi aliran kerja |
| `/microsoft/agent-framework` | Butiran API — titik akhir REST DevUI, bendera CLI, pengesahan, .NET `AddDevUI`/`MapDevUI` |

**Petua DevUI:** Buat pertanyaan pada sumber laman web Learn untuk panduan cara, kemudian sumber repositori untuk butiran khusus peringkat API (skema titik akhir, konfigurasi proksi, token pengesahan).

---

## Persediaan Context7

Untuk sebarang pertanyaan Context7, cari ID pustaka terlebih dahulu (sekali bagi setiap sesi):

1. Panggil `mcp_context7_resolve-library-id` dengan nama teknologi
2. Panggil `mcp_context7_query-docs` dengan ID pustaka yang dikembalikan dan pertanyaan khusus

---

## Menulis Pertanyaan yang Berkesan

Nyatakan secara khusus — sertakan versi, tujuan dan bahasa:

```
# ❌ Too broad
"Azure Functions"
"agent framework"

# ✅ Specific
"Azure Functions Python v2 programming model"
"Cosmos DB partition key design best practices"
"GitHub Actions workflow_dispatch inputs matrix strategy"
"Aspire AddUvicornApp Python FastAPI integration"
"DevUI serve agents tracing OpenTelemetry directory discovery"
"Agent Framework workflow conditional edges branching handoff"
```

Sertakan konteks:
- **Versi** jika berkaitan (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **Tujuan tugasan** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **Bahasa** untuk dokumentasi berbilang bahasa (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->