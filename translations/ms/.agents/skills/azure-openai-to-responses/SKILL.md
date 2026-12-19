---
name: azure-openai-to-responses
license: MIT
---
# Migrasikan Aplikasi Python daripada Chat Completions Azure OpenAI kepada Responses API

> **PANDUAN BERWIBAWA — IKUTI DENGAN TEPAT**
>
> Kemahiran ini memigrasikan pangkalan kod Python yang menggunakan Chat Completions Azure OpenAI
> kepada Responses API yang disatukan. Ikuti arahan ini dengan tepat.
> Jangan mereka pemetaan parameter atau mencipta bentuk API.

---

## Pencetus

Aktifkan kemahiran ini apabila pengguna ingin:
- Memigrasikan aplikasi Python daripada Chat Completions kepada Responses API
- Menaik taraf penggunaan OpenAI SDK Python kepada bentuk API terkini untuk Azure OpenAI
- Menyediakan kod Python untuk model GPT-5 atau lebih baharu yang memerlukan Responses pada Azure
- Beralih daripada `AzureOpenAI`/`AsyncAzureOpenAI` kepada klien standard `OpenAI`/`AsyncOpenAI` dengan titik akhir v1
- Membaiki amaran penamatan penggunaan yang berkaitan dengan `AzureOpenAI` pembina atau `api_version`

---

## ⚠️ Keserasian Model — SEMAK DAHULU

> **Sebelum memigrasikan, sahkan bahawa penyebaran Azure OpenAI anda menyokong Responses API.**

### 1. Uji ringkas penyebaran anda (paling pantas)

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

> **Nota**: `max_output_tokens` mempunyai nilai minimum **16** di Azure OpenAI. Nilai di bawah 16 akan mengembalikan ralat 400. Gunakan 50+ untuk ujian ringkas.

Jika ini mengembalikan 404, model penyebaran itu belum menyokong Responses — semak rujukan di bawah atau sebarkan semula dengan model yang disokong.

### 2. Semak model yang tersedia di rantau anda (disyorkan)

Jalankan alat keserasian model terbina dalam untuk melihat model yang tersedia dengan sokongan Responses API di rantau khusus anda:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

Ini membuat pertanyaan Azure ARM secara langsung dan memaparkan matriks keserasian — model yang menyokong Responses, output berstruktur, alat dan sebagainya. Gunakan `--filter gpt-5.1,gpt-5.2` untuk mengehadkan hasil atau `--json` untuk penskripan.

### 3. Rujukan sokongan model penuh

- **Pertanyaan langsung**: `python migrate.py models` (lihat di atas — khusus mengikut rantau dan sentiasa terkini)
- **Semak ketersediaan**: [Jadual ringkasan model dan ketersediaan rantau](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **Panduan mula pantas & panduan**: **https://aka.ms/openai/start**

### ⚠️ Had model lama

> **AMARAN**: Model lama (model yang lebih lama daripada `gpt-4.1`) mungkin tidak menyokong sepenuhnya semua ciri Responses API.
>
> Had yang diketahui pada model lama:
> - **`reasoning` parameter**: Tidak disokong pada banyak model bukan penaakulan. Migrasikan `reasoning` hanya jika parameter itu sudah ada dalam kod asal.
> - **`seed` parameter**: Tidak disokong langsung dalam Responses API — buang daripada semua permintaan.
> - **Output berstruktur melalui `text.format`**: Model lama mungkin tidak dapat menguatkuasakan skema `strict: true` JSON dengan andal.
> - **Orkestrasi alat**: GPT-5+ mengatur panggilan alat sebagai sebahagian daripada penaakulan dalaman. Model lama yang menggunakan Responses masih berfungsi tetapi tidak mempunyai integrasi mendalam ini.
> - **Kekangan suhu**: Apabila memigrasikan kepada `gpt-5`, suhu mesti digugurkan atau ditetapkan kepada `1`. Model lama tidak mempunyai kekangan sedemikian.

### Model penaakulan siri O (o1, o3-mini, o3, o4-mini)

Model siri O mempunyai kekangan parameter yang tersendiri. Apabila memigrasikan aplikasi yang menyasarkan model siri O:

- **`temperature`**: Mesti bernilai `1` (atau digugurkan). Model siri O tidak menerima nilai lain.
- **`max_completion_tokens` → `max_output_tokens`**: Aplikasi yang menggunakan `max_completion_tokens` khusus Azure mesti beralih kepada `max_output_tokens`. Tetapkan nilai tinggi (4096+) kerana token penaakulan dikira dalam had tersebut.
- **`reasoning_effort`**: Jika aplikasi menggunakan `reasoning_effort` (rendah/sederhana/tinggi), kekalkannya — Responses API menyokong parameter ini untuk model siri O.
- **Tingkah laku penstriman**: Model siri O mungkin menimbal output sehingga penaakulan selesai sebelum mengeluarkan peristiwa delta teks. Penstriman masih berfungsi, tetapi `response.output_text.delta` pertama mungkin tiba selepas kelewatan yang lebih lama berbanding model GPT.
- **`top_p`**: Tidak disokong pada siri O — buang jika ada.
- **Penggunaan alat**: Model siri O menyokong alat melalui Responses API sama seperti model GPT, tetapi mutu orkestrasi panggilan alat berbeza-beza mengikut model.

**Tindakan — nasihat model secara proaktif**: Semasa fasa imbasan, semak model yang disasarkan oleh aplikasi (nama penyebaran, pemboleh ubah persekitaran, konfigurasi). Jika model itu lebih lama daripada `gpt-4.1` (bukan gpt-4.1+), maklumkan pengguna secara proaktif:
- Migrasi ini akan berfungsi untuk teks asas, sembang, penstriman dan alat pada model semasa mereka.
- Model lebih baharu (`gpt-5.1`, `gpt-5.2`) menawarkan orkestrasi alat yang lebih baik, penguatkuasaan output berstruktur, penaakulan dan ketersediaan merentas rantau.
- Mereka patut mempertimbangkan untuk menaik taraf penyebaran apabila bersedia — hal ini tidak menghalang migrasi.

Jangan halang atau menolak migrasi berdasarkan versi model. Nasihat ini hanya untuk makluman.

### GitHub Models TIDAK menyokong Responses API

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) tidak menyokong Responses API.**

Jika pangkalan kod mempunyai laluan kod GitHub Models (cari `base_url` yang merujuk kepada `models.github.ai` atau `models.inference.ai.azure.com`), **buang sepenuhnya** semasa migrasi. Responses API memerlukan Azure OpenAI, OpenAI atau titik akhir setempat yang serasi (contohnya, Ollama dengan sokongan Responses).

Tindakan semasa imbasan:
- Tandakan sebarang laluan kod GitHub Models untuk dibuang.

---

## Migrasi Rangka Kerja

Banyak aplikasi menggunakan rangka kerja peringkat tinggi di atas OpenAI. Apabila memigrasikan aplikasi ini, API rangka kerja itu sendiri yang berubah — bukan sekadar panggilan OpenAI yang mendasarinya.

### Microsoft Agent Framework (MAF)

**Semak versi MAF anda dahulu** — migrasi bergantung pada sama ada anda menggunakan MAF 1.0.0+ atau keluaran beta sebelum 1.0.0/rc.

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **sudah menggunakan Responses API** — tiada migrasi diperlukan. Jika pangkalan kod menggunakan `OpenAIChatCompletionClient` (legasi yang menggunakan `chat.completions.create`), gantikannya dengan `OpenAIChatClient`.

| Sebelum | Selepas |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

Untuk menyemak versi anda: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF sebelum 1.0.0 (keluaran beta/rc)

Dalam MAF sebelum 1.0.0, `OpenAIChatClient` menggunakan Chat Completions. Naik taraf kepada `agent-framework-openai>=1.0.0` yang `OpenAIChatClient` menggunakan Responses API secara lalai.

Tiada perubahan lain diperlukan — API `Agent` dan alat kekal sama.

### LangChain (`langchain-openai`)

Tambahkan `use_responses_api=True` kepada `ChatOpenAI()`. Kemas kini juga akses respons daripada `.content` kepada `.text`.

| Sebelum | Selepas |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

Untuk contoh kod penuh sebelum dan/selepas, lihat [cheat-sheet.md](./references/cheat-sheet.md).

---

## Panduan Migrasi Bahagian Hadapan

> **Responses API ialah hal bahagian pelayan.** Migrasikan bahagian belakang Python anda; kontrak HTTP bahagian hadapan sepatutnya kekal tanpa perubahan kecuali bahagian belakang anda hanya perantara nipis — dalam kes itu, pertimbangkan untuk menggunakan bentuk permintaan Responses bagi menghapuskan lapisan terjemahan. Jika bahagian hadapan memanggil OpenAI secara langsung menggunakan kunci sisi klien, pindahkan panggilan itu ke bahagian belakang dahulu.

### `@microsoft/ai-chat-protocol` penamatan penggunaan

Pakej `@microsoft/ai-chat-protocol` npm sudah ditamatkan penggunaannya dan patut digantikan dengan [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream). Jika anda menemuinya di bahagian hadapan:

1. Gantikan teg skrip CDN:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. Buang `AIChatProtocolClient` pembinaan tika (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. Gantikan `client.getStreamedCompletion(messages)` dengan panggilan terus `fetch()` ke titik akhir penstriman bahagian belakang.
4. Gantikan `for await (const response of result)` dengan `for await (const chunk of readNDJSONStream(response.body))`.
5. Kemas kini akses sifat daripada `response.delta.content` / `response.error` kepada `chunk.delta.content` / `chunk.error`.

---

## Matlamat

- Senaraikan semua tapak panggilan Python yang menggunakan Chat Completions atau Completions legasi dengan Azure OpenAI.
- Cadangkan pelan migrasi dan urutan pelaksanaan untuk pangkalan kod Python.
- Gunakan suntingan minimum yang selamat untuk beralih kepada Responses API.
- Kemas kini pemanggil supaya menggunakan skema output Responses; jangan gunakan pembalut keserasian ke belakang.
- Jalankan ujian/dan pemeriksaan kod; baiki kerosakan kecil yang berpunca daripada migrasi.
- Sediakan set perubahan kecil yang mudah disemak dan berikan ringkasan akhir berserta perbezaan (jangan buat komit).

---

## Kawalan

- Ubah suai fail hanya di dalam ruang kerja git. Jangan sekali-kali menulis di luar ruang itu.
- Jangan kekalkan lapisan pemampas keserasian ke belakang; migrasikan kod kepada bentuk API baharu.
- Jangan tinggalkan/komen peralihan atau fail sandaran.
- Kekalkan semantik penstriman jika digunakan sebelum ini; jika tidak, gunakan mod tanpa penstriman.
- Minta kelulusan sebelum menjalankan arahan atau membuat panggilan rangkaian jika mod kelulusan diaktifkan.
- Jangan jalankan `git add`/`git commit`/`git push`; buat suntingan pada pokok kerja sahaja.

---

## Langkah 0: Migrasi Klien Azure OpenAI (Prasyarat)

Jika pangkalan kod menggunakan `AzureOpenAI` atau `AsyncAzureOpenAI` pembina, migrasikan kepada klien standard `OpenAI` / `AsyncOpenAI` terlebih dahulu. Pembina khusus Azure sudah ditamatkan penggunaannya dalam `openai>=1.108.1`.

### Mengapa laluan API v1?

Titik akhir `/openai/v1` baharu menggunakan klien standard `OpenAI()` dan bukannya `AzureOpenAI()`, tidak memerlukan parameter `api_version` , dan berfungsi dengan cara yang sama pada OpenAI dan Azure OpenAI. Kod klien yang sama kalis perubahan untuk masa hadapan — tiada pengurusan versi diperlukan.

### Perubahan utama

| Sebelum | Selepas |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | Buang sepenuhnya |

### Senarai semak pembersihan

- Buang `api_version` argumen daripada pembinaan klien.
- Buang `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` pemboleh ubah persekitaran daripada `.env`, tetapan aplikasi dan fail infrastruktur/Bicep.
- Namakan semula `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` dalam `.env`, tetapan aplikasi, infrastruktur/Bicep dan lekapan ujian (mengikut konvensyen SDK Azure Identity standard).
- Pastikan `openai>=1.108.1` dalam `requirements.txt` atau `pyproject.toml`.

### Migrasi pemboleh ubah persekitaran

| Pemboleh ubah persekitaran lama | Tindakan | Nota |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **Buang** | Tiada `api_version` diperlukan dengan titik akhir v1 |
| `AZURE_OPENAI_API_VERSION` | **Buang** | Sama seperti di atas |
| `AZURE_OPENAI_CLIENT_ID` | **Namakan semula** → `AZURE_CLIENT_ID` | Konvensyen SDK Azure Identity standard untuk `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **Kekalkan** | Masih diperlukan untuk pembinaan `base_url` klien |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **Kekalkan** | Digunakan sebagai parameter `model` dalam `responses.create` |
| `AZURE_OPENAI_API_KEY` | **Kekalkan** | Digunakan sebagai `api_key` untuk pengesahan berasaskan kunci |

Untuk contoh kod persediaan klien (segerak, tak segerak, EntraID, kunci API, berbilang penyewa), lihat [cheat-sheet.md](./references/cheat-sheet.md).

---

## Langkah 1: Kesan Tapak Panggilan Legasi

Jalankan skrip [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) untuk mencari semua tapak panggilan yang memerlukan migrasi:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

Atau jalankan carian ini secara manual — setiap padanan ialah sasaran migrasi:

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

### Heuristik (kesan dan tulis semula)

- **Klien Chat Completions**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Pembina klien Azure**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **Alat**: tukarkan takrif alat pemanggilan fungsi daripada format bersarang (`{"type": "function", "function": {"name": ...}}`) kepada format Responses rata (`{"type": "function", "name": ...}`); gunakan `tool_choice`; pulangkan hasil alat sebagai item `{"type": "function_call_output", "call_id": ..., "output": ...}` items (bukan `{"role": "tool", ...}`).
- **Kitaran pergi-balik alat**: apabila model memulangkan panggilan fungsi, tambahkan `response.output` item pada perbualan (bukan `{"role": "assistant", "tool_calls": [...]}` dict), kemudian tambahkan `function_call_output` item bagi setiap hasil.
- **Contoh alat few-shot**: jika perbualan mengandungi contoh panggilan alat yang dikodkan secara keras, tukarkannya kepada `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` item. ID mesti bermula dengan `fc_`.
- **`pydantic_function_tool()`**: pembantu ini masih menjana format bersarang lama dan **tidak serasi** dengan `responses.create()`. Gantikan dengan takrif alat manual atau pembalut yang meratakan format.
- **Berbilang giliran**: kekalkan sejarah perbualan dalam aplikasi; hantarkan giliran terdahulu melalui `input` item.
- **Pemformatan**: gantikan peringkat teratas Chat `response_format` dengan `text.format` dalam Responses. Bentuk kanonik: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **Item kandungan**: gantikan Chat `content[].type: "text"` dengan Responses `content[].type: "input_text"` untuk giliran pengguna/dan sistem.
- **Item kandungan imej**: gantikan Chat `content[].type: "image_url"` dengan Responses `content[].type: "input_image"`. Medan `image_url` berubah daripada objek bersarang `{"url": "..."}` kepada rentetan rata. Lihat helaian panduan untuk contoh sebelum/dan selepas.
- **Usaha penaakulan**: **pindahkan hanya `reasoning` jika ia sudah wujud dalam kod asal**.
- **Pengendalian ralat penapis kandungan**: struktur isi ralat berubah. Chat Completions menggunakan `error.body["innererror"]["content_filter_result"]` (tunggal); API Responses menggunakan `error.body["content_filters"][0]["content_filter_results"]` (jamak, di dalam tatasusunan). Kod yang mengakses `innererror` akan mencetuskan `KeyError`. Tulis semula supaya menggunakan laluan baharu.
- **Panggilan HTTP mentah**: jika aplikasi memanggil API REST Azure OpenAI secara langsung (melalui `requests`, `httpx`, dan sebagainya.) menggunakan `/openai/deployments/{name}/chat/completions?api-version=...`, tulis semula kepada `/openai/v1/responses`. Isi permintaan berubah: `messages` → `input`, tambah `max_output_tokens` dan `store: false`, alih keluar `api-version` parameter pertanyaan. Isi respons berubah: `choices[0].message.content` → `output[0].content[0].text` (nota: `output_text` ialah sifat kemudahan SDK yang tiada dalam JSON REST mentah).

---

## Langkah 2: Gunakan Migrasi

### Nota migrasi (Chat Completions → Responses)

- **Sebab migrasi**: Responses ialah API bersatu untuk teks, alat dan penstriman; Chat Completions ialah API legasi. Dengan GPT-5, Responses diperlukan untuk prestasi terbaik.
- **HTTP**: Titik akhir Azure bertukar daripada `/openai/deployments/{name}/chat/completions` kepada `/openai/v1/responses`.
- **Medan**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` kekal.
- **Pemformatan**: `response_format` → `text.format` dengan objek yang betul.
- **Item kandungan**: Gantikan Chat `content[].type: "text"` dengan Responses `content[].type: "input_text"` untuk giliran sistem/dan pengguna.
- **Item kandungan imej**: Gantikan Chat `content[].type: "image_url"` dengan Responses `content[].type: "input_image"`. Ratakan medan `image_url` daripada `{"image_url": {"url": "..."}}` kepada `{"image_url": "..."}` (rentetan biasa — sama ada URL HTTPS atau `data:image/...;base64,...` URI data).

### Rujukan pemetaan parameter

| Chat Completions | API Responses |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (tatasusunan item) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (objek) |
| `temperature` | `temperature` (tidak berubah) |
| `stop` | `stop` (tidak berubah) |
| `frequency_penalty` | `frequency_penalty` (tidak berubah) |
| `presence_penalty` | `presence_penalty` (tidak berubah) |
| `tools` / pemanggilan fungsi | `tools` (tidak berubah) |
| `seed` | **Alih keluar** (tidak disokong) |
| `store` | `store` (ditetapkan kepada `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (rentetan rata) |

Untuk contoh kod lengkap sebelum/dan selepas, lihat [cheat-sheet.md](./references/cheat-sheet.md).

Untuk migrasi infrastruktur ujian (mock, syot kilat, penegasan), lihat [test-migration.md](./references/test-migration.md).

Untuk penyelesaian masalah ralat dan perkara yang perlu diketahui, lihat [troubleshooting.md](./references/troubleshooting.md).

---

## Pengekalan Data & Keadaan

- Tetapkan `store: false` pada semua permintaan Responses.
- Jangan bergantung pada ID mesej terdahulu atau konteks yang disimpan pada pelayan; urus keadaan di pihak klien dan minimumkan metadata.

---

## Kriteria Penerimaan

### Pemeriksaan peringkat kod (semuanya mesti lulus)

- [ ] Tiada padanan untuk `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` dalam fail yang dimigrasikan.
- [ ] Tiada padanan untuk `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — semua pembina menggunakan `OpenAI`/`AsyncOpenAI` dengan titik akhir v1.
- [ ] Tiada padanan untuk `rg "models\.github\.ai|models\.inference\.ai\.azure"` — laluan kod GitHub Models telah dialih keluar.
- [ ] Tiada padanan untuk `rg "OpenAIChatCompletionClient"` — kod MAF 1.0.0+ menggunakan `OpenAIChatClient` (yang menggunakan API Responses). Bagi versi sebelum 1.0.0, naik taraf kepada `agent-framework-openai>=1.0.0`.
- [ ] Semua `ChatOpenAI(...)` panggilan menyertakan `use_responses_api=True`.
- [ ] Tiada padanan untuk `rg "choices\[0\]"` — semua capaian respons menggunakan `resp.output_text` atau skema output Responses.
- [ ] Tiada `response_format` pada peringkat teratas; semua output berstruktur menggunakan `text={"format": {...}}`.
- [ ] `openai>=1.108.1` dan `azure-identity` dalam `requirements.txt` atau `pyproject.toml`; kebergantungan dipasang semula.
- [ ] `store=False` ditetapkan pada setiap `responses.create` panggilan.
- [ ] Tiada `api_version` dalam pembinaan klien; `AZURE_OPENAI_API_VERSION` dialih keluar daripada fail persekitaran dan infrastruktur.

### Pemeriksaan infrastruktur ujian (semuanya mesti lulus)

- [ ] Tiada padanan untuk `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] Tiada padanan untuk `rg "_azure_ad_token_provider" tests/` — penegasan dikemas kini untuk menyemak `isinstance(client, AsyncOpenAI)` atau `base_url`.
- [ ] Tiada padanan untuk `rg "prompt_filter_results|content_filter_results" tests/` — mock penapis khusus Azure dialih keluar.
- [ ] Perlengkapan mock menggunakan `kwargs.get("input")` bukan `kwargs.get("messages")`.
- [ ] Syot kilat / fail emas dikemas kini kepada bentuk penstriman Responses (tiada `choices[0]`, `function_call`, `logprobs`, dan sebagainya.).
- [ ] `pytest` lulus tanpa kegagalan selepas semua kemas kini ujian.

### Pemeriksaan tingkah laku (sahkan secara manual atau melalui rangka kerja ujian)

- [ ] **Pelengkapan asas**: bukan penstriman `responses.create` memulangkan `output_text`.
- [ ] **Kesetaraan penstriman**: jika kod asal menggunakan penstriman, kod yang dimigrasikan menstrim dan menghasilkan `response.output_text.delta` peristiwa dengan delta yang tidak kosong.
- [ ] **Output berstruktur**: jika menggunakan `text.format` dengan `json_schema`, `json.loads(resp.output_text)` berjaya dan sepadan dengan skema.
- [ ] **Gelung panggilan alat**: jika alat digunakan, model mengeluarkan panggilan alat, aplikasi melaksanakannya dan permintaan susulan memulangkan `output_text` (tiada gelung tanpa penghujung).
- [ ] **Kesetaraan tak segerak**: jika `AsyncAzureOpenAI` digunakan, `AsyncOpenAI` setara berfungsi dengan `await`.
- [ ] **Kadar ralat**: tiada ralat 400 baharu atau/401/ralat 404 berbanding garis dasar sebelum migrasi.

### Hasil serahan

- Ringkasan merangkumi fail yang diedit, kiraan sebelum/dan selepas bagi lokasi panggilan legasi, serta langkah seterusnya.
- Perubahan hanya berupa suntingan dalam pepohon kerja (tiada komit).

---

## Keperluan Versi SDK

| Pakej | Versi Minimum |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | Terbaharu (untuk pengesahan EntraID) |

---

## Rujukan

- [Helaian Panduan — semua petikan kod](./references/cheat-sheet.md)
- [Migrasi Ujian — mock, syot kilat, penegasan](./references/test-migration.md)
- [Penyelesaian Masalah — ralat, jadual risiko, perkara yang perlu diketahui](./references/troubleshooting.md)
- [detect_legacy.py — pengimbas automatik](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Kit Permulaan Azure OpenAI](https://aka.ms/openai/start)
- [Dokumen API Azure OpenAI Responses](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Kitar hayat versi API Azure OpenAI](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [Rujukan API OpenAI Responses](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->