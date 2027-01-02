---
name: microsoft-docs
---
# Microsoft Docs

Keahlian riset untuk ekosistem teknologi Microsoft. Mencakup learn.microsoft.com dan dokumentasi yang tersedia di luar situs tersebut (Repositori VS Code, GitHub, Aspire, Agent Framework).

---

## Default: Microsoft Learn MCP

Gunakan alat ini untuk **semua hal di learn.microsoft.com** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows, dan lainnya. Ini adalah alat utama untuk sebagian besar kueri dokumentasi Microsoft.

| Alat | Tujuan |
|------|---------|
| `microsoft_docs_search` | Menelusuri learn.microsoft.com — konsep, panduan, tutorial, konfigurasi |
| `microsoft_code_sample_search` | Menemukan cuplikan kode yang berfungsi dari dokumentasi Learn. Sertakan `language` (`python`, `csharp`, dan sebagainya.) agar hasilnya optimal |
| `microsoft_docs_fetch` | Mendapatkan konten halaman lengkap dari URL tertentu (jika cuplikan hasil penelusuran belum memadai) |

Gunakan `microsoft_docs_fetch` setelah penelusuran jika Anda membutuhkan tutorial lengkap, semua opsi konfigurasi, atau jika cuplikan hasil penelusuran terpotong.

---

## Pengecualian: Kapan Menggunakan Alat Lain

Kategori berikut tersedia **di luar** learn.microsoft.com. Gunakan alat yang ditentukan sebagai gantinya.

### Aspire — Gunakan Aspire MCP Server (diutamakan) atau Context7

Dokumentasi Aspire tersedia di **aspire.dev**, bukan Learn. Alat terbaik bergantung pada versi Aspire CLI Anda:

**CLI 13.2+** (direkomendasikan) — Aspire MCP server menyertakan alat penelusuran dokumentasi bawaan:

| Alat MCP | Deskripsi |
|----------|-------------|
| `list_docs` | Mencantumkan semua dokumentasi yang tersedia dari aspire.dev |
| `search_docs` | Penelusuran leksikal berbobot pada konten aspire.dev |
| `get_doc` | Mengambil dokumen tertentu berdasarkan slug |

Fitur ini tersedia di Aspire CLI 13.2 ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). Untuk memperbarui: `aspire update --self --channel daily`.

**CLI 13.1** — MCP server menyediakan pencarian integrasi (`list_integrations`, `get_integration_docs`) tetapi **tidak menyediakan** penelusuran dokumentasi. Gunakan Context7 sebagai alternatif:

| ID Pustaka | Gunakan untuk |
|---|---|
| `/microsoft/aspire.dev` | Utama — panduan, integrasi, referensi CLI, deployment |
| `/microsoft/aspire` | Kode sumber runtime — internal API, detail implementasi |
| `/communitytoolkit/aspire` | Integrasi komunitas — Go, Java, Node.js, Ollama |

### VS Code — Gunakan Context7

Dokumentasi VS Code tersedia di **code.visualstudio.com**, bukan Learn.

| ID Pustaka | Gunakan untuk |
|---|---|
| `/websites/code_visualstudio` | Dokumentasi pengguna — pengaturan, fitur, debugging, pengembangan jarak jauh |
| `/websites/code_visualstudio_api` | Extension API — webview, TreeView, perintah, titik kontribusi |

### GitHub — Gunakan Context7

Dokumentasi GitHub tersedia di **docs.github.com** dan **cli.github.com**.

| ID Pustaka | Gunakan untuk |
|---|---|
| `/websites/github_en` | Actions, API, repositori, keamanan, administrasi, Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) perintah dan flag |

### Agent Framework — Gunakan Learn MCP + Context7

Tutorial Agent Framework tersedia di learn.microsoft.com (gunakan `microsoft_docs_search`), tetapi **repositori GitHub** memuat detail tingkat API yang sering kali lebih mutakhir daripada dokumentasi yang diterbitkan — terutama referensi REST API DevUI, opsi CLI, dan integrasi .NET.

| ID Pustaka | Gunakan untuk |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | Tutorial — panduan DevUI, tracing, orkestrasi alur kerja |
| `/microsoft/agent-framework` | Detail API — endpoint REST DevUI, flag CLI, autentikasi, .NET `AddDevUI`/`MapDevUI` |

**Tips DevUI:** Tanyakan ke sumber situs Learn untuk panduan cara melakukan sesuatu, lalu ke sumber repositori untuk detail spesifik tingkat API (skema endpoint, konfigurasi proxy, token autentikasi).

---

## Penyiapan Context7

Untuk setiap kueri Context7, tentukan ID pustaka terlebih dahulu (satu kali per sesi):

1. Panggil `mcp_context7_resolve-library-id` dengan nama teknologi
2. Panggil `mcp_context7_query-docs` dengan ID pustaka yang dikembalikan dan kueri yang spesifik

---

## Menulis Kueri yang Efektif

Bersikaplah spesifik — sertakan versi, tujuan, dan bahasa:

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
- **Versi** jika relevan (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **Tujuan tugas** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **Bahasa** untuk dokumentasi multibahasa (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->