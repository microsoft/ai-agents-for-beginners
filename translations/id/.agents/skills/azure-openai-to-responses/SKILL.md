---
name: azure-openai-to-responses
license: MIT
---
# Migrasikan Aplikasi Python dari Azure OpenAI Chat Completions ke Responses API

> **PANDUAN RESMI — IKUTI PERSIS**
>
> Keahlian ini memigrasikan basis kode Python yang menggunakan Azure OpenAI Chat Completions
> ke Responses API terpadu. Ikuti instruksi ini dengan saksama.
> Jangan berimprovisasi dalam pemetaan parameter atau mengarang bentuk API.

---

## Pemicu

Aktifkan keahlian ini saat pengguna ingin:
- Memigrasikan aplikasi Python dari Azure OpenAI Chat Completions ke Responses API
- Memutakhirkan penggunaan SDK OpenAI Python ke bentuk API terbaru di Azure OpenAI
- Menyiapkan kode Python untuk model GPT-5 atau yang lebih baru yang memerlukan Responses di Azure
- Beralih dari `AzureOpenAI`/`AsyncAzureOpenAI` ke `OpenAI`/`AsyncOpenAI` klien standar dengan endpoint v1
- Memperbaiki peringatan penghentian terkait konstruktor `AzureOpenAI` atau `api_version`

---

## ⚠️ Kompatibilitas Model — PERIKSA TERLEBIH DAHULU

> **Sebelum memigrasikan, pastikan deployment Azure OpenAI Anda mendukung Responses API.**

### 1. Uji cepat deployment Anda (tercepat)

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

try:
    resp = client.responses.create(
        model=os.environ["AZURE_OPENAI_DEPLOYMENT"],
        input="ping",
        max_output_tokens=50,
        store=False,
    )
    print(f"✅ Deployment supports Responses API: {resp.output_text}")
except Exception as e:
    print(f"❌ Deployment does NOT support Responses API: {e}")
```

> **Catatan**: `max_output_tokens` memiliki minimum **16** di Azure OpenAI. Nilai di bawah 16 menghasilkan kesalahan 400. Gunakan 50+ untuk uji cepat.

Jika ini menghasilkan 404, model deployment belum mendukung Responses — periksa referensi di bawah atau lakukan deployment ulang dengan model yang didukung.

### 2. Periksa model yang tersedia di wilayah Anda (disarankan)

Jalankan alat kompatibilitas model bawaan untuk melihat model yang mendukung Responses API di wilayah spesifik Anda:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

Ini melakukan kueri Azure ARM secara langsung dan menampilkan matriks kompatibilitas — model mana yang mendukung Responses, output terstruktur, alat, dan sebagainya. Gunakan `--filter gpt-5.1,gpt-5.2` untuk mempersempit hasil atau `--json` untuk pembuatan skrip.

### 3. Referensi dukungan model lengkap

- **Kueri langsung**: `python migrate.py models` (lihat di atas — spesifik wilayah dan selalu terbaru)
- **Jelajahi ketersediaan**: [Tabel ringkasan model dan ketersediaan wilayah](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **Panduan memulai cepat & panduan**: **https://aka.ms/openai/start**

### ⚠️ Batasan model lama

> **PERINGATAN**: Model lama (yang dirilis sebelum `gpt-4.1`) mungkin tidak mendukung semua fitur Responses API sepenuhnya.
>
> Batasan yang diketahui pada model lama:
> - **`reasoning` parameter**: Tidak didukung pada banyak model non-reasoning. Migrasikan hanya `reasoning` jika parameter tersebut sudah ada di kode asli.
> - **`seed` parameter**: Sama sekali tidak didukung di Responses API — hapus dari semua permintaan.
> - **Output terstruktur melalui `text.format`**: Model lama mungkin tidak menerapkan `strict: true` skema JSON secara andal.
> - **Orkestrasi alat**: GPT-5+ mengorkestrasi pemanggilan alat sebagai bagian dari penalaran internal. Model lama di Responses tetap berfungsi, tetapi tidak memiliki integrasi mendalam ini.
> - **Batasan temperature**: Saat bermigrasi ke `gpt-5`, temperature harus dihilangkan atau diatur ke `1`. Model lama tidak memiliki batasan seperti ini.

### Model penalaran seri O (o1, o3-mini, o3, o4-mini)

Model seri O memiliki batasan parameter khusus. Saat memigrasikan aplikasi yang menggunakan model seri O:

- **`temperature`**: Harus berupa `1` (atau dihilangkan). Model seri O tidak menerima nilai lain.
- **`max_completion_tokens` → `max_output_tokens`**: Aplikasi yang menggunakan `max_completion_tokens` khusus Azure harus beralih ke `max_output_tokens`. Atur nilainya tinggi (4096+) karena token penalaran diperhitungkan dalam batas.
- **`reasoning_effort`**: Jika aplikasi menggunakan `reasoning_effort` (rendah/sedang/tinggi), pertahankan — Responses API mendukung parameter ini untuk model seri O.
- **Perilaku streaming**: Model seri O mungkin menahan output hingga penalaran selesai sebelum mengirimkan peristiwa delta teks. Streaming tetap berfungsi, tetapi peristiwa pertama `response.output_text.delta` mungkin tiba lebih lambat dibandingkan dengan model GPT.
- **`top_p`**: Tidak didukung pada seri O — hapus jika ada.
- **Penggunaan alat**: Model seri O mendukung alat melalui Responses API seperti halnya model GPT, tetapi kualitas orkestrasi pemanggilan alat bervariasi menurut model.

**Tindakan — saran model secara proaktif**: Selama tahap pemindaian, periksa model yang digunakan aplikasi (nama deployment, variabel lingkungan, konfigurasi). Jika model tersebut dirilis sebelum `gpt-4.1` (bukan gpt-4.1+), beri tahu pengguna secara proaktif:
- Migrasi akan berfungsi untuk teks dasar, chat, streaming, dan alat pada model yang mereka gunakan saat ini.
- Model yang lebih baru (`gpt-5.1`, `gpt-5.2`) menawarkan orkestrasi alat yang lebih baik, penerapan output terstruktur, penalaran, dan ketersediaan lintas wilayah.
- Mereka sebaiknya mempertimbangkan peningkatan deployment saat siap — hal ini tidak menghalangi migrasi.

Jangan menghalangi atau menolak migrasi berdasarkan versi model. Saran ini hanya bersifat informatif.

### GitHub Models TIDAK mendukung Responses API

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) tidak mendukung Responses API.**

Jika basis kode memiliki jalur kode GitHub Models (cari `base_url` yang mengarah ke `models.github.ai` atau `models.inference.ai.azure.com`), **hapus sepenuhnya** selama migrasi. Responses API memerlukan Azure OpenAI, OpenAI, atau endpoint lokal yang kompatibel (misalnya Ollama dengan dukungan Responses).

Tindakan saat pemindaian:
- Tandai jalur kode GitHub Models apa pun untuk dihapus.

---

## Migrasi Framework

Banyak aplikasi menggunakan framework tingkat lebih tinggi di atas OpenAI. Saat memigrasikannya, API milik framework itu sendiri yang berubah — bukan hanya pemanggilan OpenAI yang mendasarinya.

### Microsoft Agent Framework (MAF)

**Periksa versi MAF Anda terlebih dahulu** — migrasi bergantung pada apakah Anda menggunakan MAF 1.0.0+ atau beta sebelum 1.0.0/rc.

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **sudah menggunakan Responses API** — tidak perlu migrasi. Jika basis kode menggunakan yang lama `OpenAIChatCompletionClient` (yang menggunakan `chat.completions.create`), ganti dengan `OpenAIChatClient`.

| Sebelum | Sesudah |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

Untuk memeriksa versi Anda: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF sebelum 1.0.0 (rilis beta/rc)

Pada MAF sebelum 1.0.0, `OpenAIChatClient` menggunakan Chat Completions. Tingkatkan ke `agent-framework-openai>=1.0.0` yang `OpenAIChatClient` menggunakan Responses API secara default.

Tidak diperlukan perubahan lain — `Agent` dan API alat tetap sama.

### LangChain (`langchain-openai`)

Tambahkan `use_responses_api=True` ke `ChatOpenAI()`. Perbarui juga akses respons dari `.content` ke `.text`.

| Sebelum | Sesudah |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

Untuk contoh kode lengkap sebelum/dan sesudah, lihat [cheat-sheet.md](./references/cheat-sheet.md).

---

## Panduan Migrasi Frontend

> **Responses API merupakan urusan sisi server.** Migrasikan backend Python Anda; kontrak HTTP frontend sebaiknya tetap sama kecuali backend Anda hanya meneruskan permintaan — dalam hal ini, pertimbangkan untuk menggunakan bentuk permintaan Responses agar lapisan penerjemahan dapat dihilangkan. Jika frontend memanggil OpenAI secara langsung dengan kunci sisi klien, pindahkan pemanggilan tersebut ke backend terlebih dahulu.

### `@microsoft/ai-chat-protocol` penghentian

Paket `@microsoft/ai-chat-protocol` npm sudah tidak digunakan lagi dan sebaiknya diganti dengan [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream). Jika Anda menemukannya di frontend:

1. Ganti tag skrip CDN:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. Hapus `AIChatProtocolClient` inisialisasi (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. Ganti `client.getStreamedCompletion(messages)` dengan pemanggilan langsung `fetch()` ke endpoint streaming backend.
4. Ganti `for await (const response of result)` dengan `for await (const chunk of readNDJSONStream(response.body))`.
5. Perbarui akses properti dari `response.delta.content` / `response.error` ke `chunk.delta.content` / `chunk.error`.

---

## Tujuan

- Identifikasi semua titik pemanggilan Python yang menggunakan Chat Completions atau Completions lama dengan Azure OpenAI.
- Ajukan rencana migrasi dan urutan pengerjaan untuk basis kode Python.
- Terapkan perubahan minimal yang aman untuk beralih ke Responses API.
- Perbarui pemanggil agar menggunakan skema output Responses; tanpa pembungkus kompatibilitas mundur.
- Jalankan pengujian/dan linter; perbaiki kerusakan sepele yang muncul akibat migrasi.
- Siapkan serangkaian perubahan kecil yang mudah ditinjau dan berikan ringkasan akhir beserta perbedaannya (jangan lakukan commit).

---

## Batasan

- Hanya ubah berkas di dalam workspace git. Jangan pernah menulis di luar workspace.
- Jangan pertahankan shim kompatibilitas mundur; migrasikan kode ke bentuk API baru.
- Jangan tinggalkan komentar penanda/transisi atau berkas cadangan.
- Pertahankan semantik streaming jika sebelumnya digunakan; jika tidak, gunakan mode non-streaming.
- Minta persetujuan sebelum menjalankan perintah atau panggilan jaringan jika mode persetujuan aktif.
- Jangan jalankan `git add`/`git commit`/`git push`; hanya buat perubahan pada working tree.

---

## Langkah 0: Migrasi Klien Azure OpenAI (Prasyarat)

Jika basis kode menggunakan `AzureOpenAI` atau `AsyncAzureOpenAI` konstruktor, migrasikan terlebih dahulu ke konstruktor `OpenAI` / `AsyncOpenAI` standar. Konstruktor khusus Azure sudah tidak digunakan lagi di `openai>=1.108.1`.

### Mengapa jalur API v1?

Endpoint `/openai/v1` baru menggunakan klien standar `OpenAI()` alih-alih `AzureOpenAI()`, tidak memerlukan parameter `api_version` , dan berfungsi sama di OpenAI maupun Azure OpenAI. Kode klien yang sama tetap siap untuk masa depan — tidak perlu mengelola versi.

### Perubahan utama

| Sebelum | Sesudah |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | Hapus sepenuhnya |

### Daftar periksa pembersihan

- Hapus argumen `api_version` dari pembuatan klien.
- Hapus variabel lingkungan `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` dari `.env`, pengaturan aplikasi, dan berkas Bicep/infrastruktur.
- Ubah nama `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` di `.env`, pengaturan aplikasi, Bicep/infrastruktur, dan data uji (konvensi standar Azure Identity SDK).
- Pastikan `openai>=1.108.1` di `requirements.txt` atau `pyproject.toml`.

### Migrasi variabel lingkungan

| Variabel lingkungan lama | Tindakan | Catatan |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **Hapus** | Tidak `api_version` diperlukan pada endpoint v1 |
| `AZURE_OPENAI_API_VERSION` | **Hapus** | Sama seperti di atas |
| `AZURE_OPENAI_CLIENT_ID` | **Ubah nama** → `AZURE_CLIENT_ID` | Konvensi standar Azure Identity SDK untuk `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **Pertahankan** | Masih diperlukan untuk pembuatan `base_url` konstruktor |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **Pertahankan** | Digunakan sebagai `model` parameter di `responses.create` |
| `AZURE_OPENAI_API_KEY` | **Pertahankan** | Digunakan sebagai `api_key` untuk autentikasi berbasis kunci |

Untuk contoh kode penyiapan klien (sinkron, asinkron, EntraID, kunci API, multi-tenant), lihat [cheat-sheet.md](./references/cheat-sheet.md).

---

## Langkah 1: Deteksi Titik Pemanggilan Lama

Jalankan skrip [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) untuk menemukan semua titik pemanggilan yang perlu dimigrasikan:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

Atau jalankan pencarian ini secara manual — setiap hasil yang cocok merupakan target migrasi:

```bash
# Legacy API calls (must rewrite)
rg "chat\.completions\.create"
rg "ChatCompletion\.create"
rg "Completion\.create"

# Deprecated Azure client constructors (must replace)
rg "AzureOpenAI\("
rg "AsyncAzureOpenAI\("

# Response shape access patterns (must update)
rg "choices\[0\]\.message\.content"
rg "choices\[0\]\.delta\.content"
rg "choices\[0\]\.message\.function_call"
rg "choices\[0\]\.message\.tool_calls"

# Tool definitions in old nested format (must flatten)
rg '"function":\s*{\s*"name"'
rg "pydantic_function_tool"

# Tool results in old format (must convert to function_call_output)
rg '"role":\s*"tool"'
rg '"tool_call_id"'

# Deprecated parameters (must remove or rename)
rg "response_format"
rg "max_tokens\b"        # rename to max_output_tokens
rg "['\"]seed['\"]"      # remove entirely

# Deprecated env vars (clean up)
rg "AZURE_OPENAI_API_VERSION|AZURE_OPENAI_VERSION"
rg "AZURE_OPENAI_CLIENT_ID"  # should be AZURE_CLIENT_ID

# GitHub Models endpoints (must remove — Responses API not supported)
rg "models\.github\.ai|models\.inference\.ai\.azure"

# Framework-level legacy patterns (must update)
rg "OpenAIChatCompletionClient"  # MAF 1.0.0+: replace with OpenAIChatClient
rg "ChatOpenAI\(" | grep -v "use_responses_api"  # LangChain: needs use_responses_api=True

# Test infrastructure (must update)
rg "ChatCompletionChunk|AsyncCompletions\.create" tests/
rg "_azure_ad_token_provider" tests/
rg "prompt_filter_results|content_filter_results" tests/
rg "choices\[0\]" tests/

# Content filter error body access (must update — structure changed)
rg 'innererror.*content_filter_result|error\.body\["innererror"\]'
rg "content_filter_result\[" # old singular form — now content_filter_results (plural) inside content_filters array

# Raw HTTP calls to Chat Completions endpoint (must update URL)
rg "/openai/deployments/.*/chat/completions"
rg "api-version="
```

### Heuristik (deteksi dan tulis ulang)

- **Klien Chat Completions**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Konstruktor klien Azure**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **Alat**: konversi definisi alat pemanggilan fungsi dari format bersarang (`{"type": "function", "function": {"name": ...}}`) ke format Responses datar (`{"type": "function", "name": ...}`); gunakan `tool_choice`; kembalikan hasil alat sebagai `{"type": "function_call_output", "call_id": ..., "output": ...}` item (bukan `{"role": "tool", ...}`).
- **Siklus bolak-balik tool**: saat model mengembalikan pemanggilan fungsi, tambahkan `response.output` item ke percakapan (bukan sebuah `{"role": "assistant", "tool_calls": [...]}` dict), lalu tambahkan `function_call_output` item untuk setiap hasil.
- **Contoh tool few-shot**: jika percakapan menyertakan contoh pemanggilan tool yang ditulis langsung, ubah menjadi `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` item. ID harus dimulai dengan `fc_`.
- **`pydantic_function_tool()`**: helper ini masih menghasilkan format bersarang yang lama dan **tidak kompatibel** dengan `responses.create()`. Ganti dengan definisi tool manual atau wrapper untuk meratakan struktur.
- **Multi-giliran**: pertahankan riwayat percakapan di aplikasi; teruskan giliran sebelumnya melalui `input` item.
- **Pemformatan**: ganti `response_format` tingkat atas Chat `text.format` di Responses. Bentuk kanonis: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **Item konten**: ganti `content[].type: "text"` Chat dengan Responses `content[].type: "input_text"` untuk giliran pengguna/dan sistem.
- **Item konten gambar**: ganti `content[].type: "image_url"` Chat dengan Responses `content[].type: "input_image"`. `image_url` Struktur bidang `{"url": "..."}` berubah dari objek bersarang menjadi string datar. Lihat lembar contekan untuk contoh sebelum/dan sesudah.
- **Upaya penalaran**: **migrasikan hanya `reasoning` jika sudah ada di kode asli**.
- **Penanganan kesalahan filter konten**: struktur isi kesalahan berubah. Chat Completions menggunakan `error.body["innererror"]["content_filter_result"]` (bentuk tunggal); Responses API menggunakan `error.body["content_filters"][0]["content_filter_results"]` (bentuk jamak, di dalam array). Kode yang mengakses `innererror` akan memunculkan `KeyError`. Tulis ulang agar menggunakan jalur baru.
- **Panggilan HTTP mentah**: jika aplikasi memanggil Azure OpenAI REST API secara langsung (melalui `requests`, `httpx`, dan sebagainya) dengan menggunakan `/openai/deployments/{name}/chat/completions?api-version=...`, tulis ulang menjadi `/openai/v1/responses`. Isi permintaan berubah: `messages` → `input`, tambahkan `max_output_tokens` dan `store: false`, hapus `api-version` parameter kueri. Isi respons berubah: `choices[0].message.content` → `output[0].content[0].text` (catatan: `output_text` adalah properti kemudahan SDK yang tidak ada dalam JSON REST mentah).

---

## Langkah 2: Terapkan Migrasi

### Catatan migrasi (Chat Completions → Responses)

- **Alasan migrasi**: Responses adalah API terpadu untuk teks, tool, dan streaming; Chat Completions adalah API lama. Dengan GPT-5, Responses diperlukan untuk kinerja terbaik.
- **HTTP**: Endpoint Azure beralih dari `/openai/deployments/{name}/chat/completions` ke `/openai/v1/responses`.
- **Bidang**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` tetap sama.
- **Pemformatan**: `response_format` → `text.format` dengan objek yang sesuai.
- **Item konten**: Ganti `content[].type: "text"` Chat dengan Responses `content[].type: "input_text"` untuk giliran sistem/dan pengguna.
- **Item konten gambar**: Ganti `content[].type: "image_url"` Chat dengan Responses `content[].type: "input_image"`. Ratakan `image_url` bidang dari `{"image_url": {"url": "..."}}` menjadi `{"image_url": "..."}` (string biasa — berupa URL HTTPS atau `data:image/...;base64,...` URI data).

### Referensi pemetaan parameter

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (array item) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (objek) |
| `temperature` | `temperature` (tidak berubah) |
| `stop` | `stop` (tidak berubah) |
| `frequency_penalty` | `frequency_penalty` (tidak berubah) |
| `presence_penalty` | `presence_penalty` (tidak berubah) |
| `tools` / pemanggilan fungsi | `tools` (tidak berubah) |
| `seed` | **Hapus** (tidak didukung) |
| `store` | `store` (diatur ke `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (string datar) |

Untuk contoh kode lengkap sebelum/dan sesudah, lihat [cheat-sheet.md](./references/cheat-sheet.md).

Untuk migrasi infrastruktur pengujian (mock, snapshot, asersi), lihat [test-migration.md](./references/test-migration.md).

Untuk pemecahan masalah terkait kesalahan dan hal yang perlu diperhatikan, lihat [troubleshooting.md](./references/troubleshooting.md).

---

## Retensi Data & Status

- Atur `store: false` di semua permintaan Responses.
- Jangan mengandalkan ID pesan sebelumnya atau konteks yang disimpan di server; kelola status di sisi klien dan minimalkan metadata.

---

## Kriteria Penerimaan

### Pemeriksaan tingkat kode (semuanya harus lulus)

- [ ] Tidak ada kecocokan untuk `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` dalam file yang dimigrasikan.
- [ ] Tidak ada kecocokan untuk `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — semua konstruktor menggunakan `OpenAI`/`AsyncOpenAI` dengan endpoint v1.
- [ ] Tidak ada kecocokan untuk `rg "models\.github\.ai|models\.inference\.ai\.azure"` — jalur kode GitHub Models dihapus.
- [ ] Tidak ada kecocokan untuk `rg "OpenAIChatCompletionClient"` — kode MAF 1.0.0+ menggunakan `OpenAIChatClient` (yang menggunakan Responses API). Untuk versi sebelum 1.0.0, tingkatkan ke `agent-framework-openai>=1.0.0`.
- [ ] Semua `ChatOpenAI(...)` panggilan menyertakan `use_responses_api=True`.
- [ ] Tidak ada kecocokan untuk `rg "choices\[0\]"` — semua akses respons menggunakan `resp.output_text` atau skema output Responses.
- [ ] Tidak ada `response_format` di tingkat atas; semua output terstruktur menggunakan `text={"format": {...}}`.
- [ ] `openai>=1.108.1` dan `azure-identity` di `requirements.txt` atau `pyproject.toml`; dependensi dipasang ulang.
- [ ] `store=False` ditetapkan pada setiap `responses.create` panggilan.
- [ ] Tidak ada `api_version` dalam konstruksi klien; `AZURE_OPENAI_API_VERSION` dihapus dari file env dan infrastruktur.

### Pemeriksaan infrastruktur pengujian (semuanya harus lulus)

- [ ] Tidak ada kecocokan untuk `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] Tidak ada kecocokan untuk `rg "_azure_ad_token_provider" tests/` — asersi diperbarui untuk memeriksa `isinstance(client, AsyncOpenAI)` atau `base_url`.
- [ ] Tidak ada kecocokan untuk `rg "prompt_filter_results|content_filter_results" tests/` — mock filter khusus Azure dihapus.
- [ ] Fixture mock menggunakan `kwargs.get("input")` bukan `kwargs.get("messages")`.
- [ ] Snapshot / file golden diperbarui ke bentuk streaming Responses (tanpa `choices[0]`, `function_call`, `logprobs`, dan sebagainya).
- [ ] `pytest` lulus tanpa kegagalan setelah semua pembaruan pengujian.

### Pemeriksaan perilaku (verifikasi secara manual atau melalui harness pengujian)

- [ ] **Penyelesaian dasar**: non-streaming `responses.create` mengembalikan `output_text`.
- [ ] **Kesetaraan streaming**: jika kode asli menggunakan streaming, kode yang dimigrasikan melakukan streaming dan menghasilkan `response.output_text.delta` peristiwa dengan delta yang tidak kosong.
- [ ] **Output terstruktur**: jika menggunakan `text.format` dengan `json_schema`, `json.loads(resp.output_text)` berhasil dan sesuai dengan skema.
- [ ] **Siklus pemanggilan tool**: jika tool digunakan, model mengeluarkan pemanggilan tool, aplikasi menjalankannya, dan permintaan tindak lanjut mengembalikan `output_text` (tanpa putaran tak terbatas).
- [ ] **Kesetaraan asinkron**: jika `AsyncAzureOpenAI` digunakan, `AsyncOpenAI` padanannya berfungsi dengan `await`.
- [ ] **Tingkat kesalahan**: tidak ada kesalahan 400 baru/401/atau 404 dibandingkan dengan tolok ukur sebelum migrasi.

### Hasil yang harus diserahkan

- Ringkasan mencakup file yang diedit, jumlah sebelum/dan sesudah untuk titik pemanggilan API lama, serta langkah berikutnya.
- Perubahan hanya berupa edit di working tree (tanpa commit).

---

## Persyaratan Versi SDK

| Paket | Versi Minimum |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | Terbaru (untuk autentikasi EntraID) |

---

## Referensi

- [Lembar Contekan — semua cuplikan kode](./references/cheat-sheet.md)
- [Migrasi Pengujian — mock, snapshot, asersi](./references/test-migration.md)
- [Pemecahan Masalah — kesalahan, tabel risiko, hal yang perlu diperhatikan](./references/troubleshooting.md)
- [detect_legacy.py — pemindai otomatis](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Azure OpenAI Starter Kit](https://aka.ms/openai/start)
- [Dokumentasi Azure OpenAI Responses API](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Siklus hidup versi API Azure OpenAI](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [Referensi OpenAI Responses API](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->