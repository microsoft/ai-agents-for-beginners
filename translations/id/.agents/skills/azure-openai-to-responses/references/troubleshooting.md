# Pemecahan Masalah, Tabel Risiko & Hal yang Perlu Diwaspadai

## Pemecahan Masalah 400

| Kesalahan | Perbaikan |
|-------|-----|
| `missing_required_parameter: tools[0].name` | Definisi tool menggunakan format bersarang Chat Completions yang lama | Ratakan dari `{"type": "function", "function": {"name": ...}}` menjadi `{"type": "function", "name": ..., "parameters": ...}` — name, description, dan parameters berada di tingkat teratas |
| `unknown_parameter: input[N].tool_calls` | Hasil tool multi-putaran menggunakan format Chat Completions lama | Ganti `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` dengan `response.output` items + `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` tool hilang `required` array | Saat `strict: true`, semua properti harus dicantumkan di `required` dan `additionalProperties: false` harus disetel |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` tool hilang `additionalProperties: false` | Tambahkan `"additionalProperties": false` ke objek parameters |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | Contoh few-shot function_call ID memiliki prefiks yang salah | ID panggilan fungsi harus dimulai dengan `fc_` (misalnya, `fc_example1`), bukan `call_` |
| `missing_required_parameter: text.format.name` | Tambahkan `"name"` kunci ke dict format (misalnya, `"name": "Output"`) |
| `invalid_type: text.format` | Pastikan `text.format` adalah dict dengan `type`, `name`, `strict`, `schema` kunci — bukan string |
| `invalid input content type` | Gunakan `input_text`/`output_text` jenis konten alih-alih jenis konten Chat `text` |
| `invalid input content type` (image) | Konten image masih menggunakan `"type": "image_url"` | Ubah menjadi `"type": "input_image"` |
| `Expected object, got string` pada `image_url` | `image_url` masih berupa objek bersarang `{"url": "..."}` | Ratakan menjadi string biasa: `"image_url": "https://..."` atau `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` untuk `max_output_tokens` | Minimum adalah **16** di Azure OpenAI. Gunakan 50+ untuk pengujian, 1000+ untuk produksi. |
| `429 Too Many Requests` selama streaming | Dibatasi lajunya. Bungkus streaming dengan `try/except`, kirim JSON kesalahan ke frontend, terapkan backoff/retry. |
| `KeyError: 'innererror'` pada kesalahan filter konten | Struktur body kesalahan filter konten berubah di Responses API | Chat Completions menggunakan `error.body["innererror"]["content_filter_result"]`; Responses API menggunakan `error.body["content_filters"][0]["content_filter_results"]` (bentuk jamak, di dalam sebuah array). Tulis ulang semua `innererror` akses. |

---

## Tabel Risiko Migrasi

| Gejala | Kemungkinan Kesalahan | Perbaikan |
|---------|---------------|-----|
| Kosong `output_text` / respons terpotong | `max_output_tokens` terlalu rendah untuk model penalaran | Atur `max_output_tokens=1000` atau lebih tinggi — token penalaran dihitung dalam batas |
| `400 invalid_type: text.format` | Meneruskan `response_format` string alih-alih `text.format` dict | Gunakan `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` pada `/openai/v1/responses` | Salah `base_url` — sufiks `/openai/v1/` Pastikan | dengan garis miring di akhir `base_url=f"{endpoint}/openai/v1/"` (dengan garis miring di akhir) |
| `401 Unauthorized` setelah beralih ke `OpenAI()` | `api_key` tidak disetel atau penyedia token tidak diteruskan dengan benar | Untuk EntraID: `api_key=token_provider` (callable). Untuk kunci API: `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| Model mengembalikan `deployment not found` | `model` param tidak cocok dengan nama deployment Azure Anda | Gunakan `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — ini adalah nama deployment, bukan nama model |
| `json.loads(resp.output_text)` memunculkan `JSONDecodeError` | Skema tidak diterapkan atau model tidak mendukung JSON ketat | Pastikan `"strict": True` dalam skema, dan verifikasi bahwa model mendukung output terstruktur |
| Streaming tidak menghasilkan `delta` event | Memeriksa jenis event yang salah | Filter berdasarkan `event.type == "response.output_text.delta"`, bukan jenis event Chat `chat.completion.chunk` |
| `400` error pada input image setelah migrasi | Jenis konten image tidak diperbarui | Ubah `"type": "image_url"` → `"type": "input_image"` dan ratakan `"image_url": {"url": "..."}` → `"image_url": "..."` (string biasa) |
| Panggilan tool berulang tanpa henti | Hasil tool tidak ada dalam tindak lanjut `input` | Setelah menjalankan tool, tambahkan `{"type": "function_call_output", "call_id": ..., "output": ...}` item ke `input` dalam permintaan berikutnya |
| `temperature` error dengan GPT-5 atau seri o | Nilai eksplisit `temperature` selain 1 | Hapus `temperature` atau atur ke `1` untuk model GPT-5 dan seri o (o1, o3-mini, o3, o4-mini) |
| `top_p` error dengan seri o | `top_p` tidak didukung | Hapus `top_p` saat menargetkan model seri o |
| `max_completion_tokens` tidak dikenali | Menggunakan parameter khusus Azure | Ganti `max_completion_tokens` dengan `max_output_tokens`. Atur ke 4096+ untuk seri o (token penalaran dihitung dalam batas). |
| Kosong/output seri o terpotong | `max_output_tokens` terlalu rendah | Seri o menggunakan token penalaran secara internal. Atur `max_output_tokens=4096` atau lebih tinggi — bukan 500–1000. |
| `400 integer_below_min_value` untuk `max_output_tokens` | Nilai di bawah 16 | Azure OpenAI menerapkan `max_output_tokens >= 16`. Gunakan 50+ untuk uji asap, 1000+ untuk produksi. |
| `429 Too Many Requests` di tengah streaming | Dibatasi lajunya oleh Azure OpenAI | Streaming terputus tanpa pemberitahuan jika tidak ada penanganan kesalahan. Selalu bungkus `async for event in await coroutine:` di `try/except` dan kirim `{"error": str(e)}` ke frontend. |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | Tenant salah atau belum masuk | Teruskan `tenant_id=os.getenv("AZURE_TENANT_ID")` secara eksplisit. Jalankan `azd auth login --tenant <tenant-id>` secara lokal. |
| `404 Not Found` menggunakan GitHub Models (`models.github.ai`) | GitHub Models tidak mendukung Responses API | Hapus seluruh jalur kode GitHub Models. Gunakan Azure OpenAI, OpenAI, atau endpoint lokal yang kompatibel (misalnya, Ollama dengan dukungan Responses). |
| MAF `OpenAIChatCompletionClient` masih menggunakan Chat Completions | Menggunakan klien MAF lama pada versi 1.0.0+ | Pada MAF 1.0.0+, `OpenAIChatClient` menggunakan Responses API secara default. Ganti `OpenAIChatCompletionClient` dengan `OpenAIChatClient`. Untuk versi sebelum 1.0.0, tingkatkan ke `agent-framework-openai>=1.0.0`. |
| Agen LangChain mengembalikan hasil kosong atau gagal dengan panggilan tool | `ChatOpenAI` tidak menggunakan Responses API | Tambahkan `use_responses_api=True` ke `ChatOpenAI(...)`. Ubah juga `.content` → `.text` pada pesan respons. |
| `KeyError: 'innererror'` di penangan kesalahan filter konten | Struktur body kesalahan berubah di Responses API | Tulis ulang `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`. Pembungkus `innererror` sudah dihapus; detail filter konten kini berada dalam array tingkat teratas `content_filters` dengan `content_filter_results` (bentuk jamak) di dalam setiap entri. |
| Panggilan HTTP mentah ke `/openai/deployments/.../chat/completions` mengembalikan 404 | Endpoint REST Chat Completions lama | Tulis ulang URL menjadi `/openai/v1/responses`. Ubah body permintaan: `messages` → `input`, tambahkan `max_output_tokens` + `store: false`, hapus `api-version` parameter kueri. Ubah penguraian respons: `choices[0].message.content` → `output[0].content[0].text` (catatan: `output_text` adalah properti praktis SDK, bukan bagian dari JSON REST mentah). |

---

## Hal yang Perlu Diwaspadai

1. Jika sebelumnya Anda menggunakan Chat Completions untuk status percakapan, kelola status Anda sendiri secara eksplisit dengan Responses.
2. Utamakan `max_output_tokens` daripada yang lama `max_tokens`.
3. Saat bermigrasi ke `gpt-5`, pastikan `temperature` tidak ditentukan atau disetel ke `1`.
4. Ganti Chat `content[].type: "text"` dengan Responses `content[].type: "input_text"` untuk input pengguna/sistem
5. Untuk `text.format`, berikan dict yang benar (misalnya, `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`), bukan string biasa.
6. Parameter `seed` tidak didukung di Responses; hapus dari permintaan.
7. **Penalaran**: Hanya sertakan `reasoning` jika kode asli sudah menggunakannya. Jangan tambahkan `reasoning` ke panggilan API yang sebelumnya tidak memilikinya — banyak model non-penalaran tidak mendukung parameter ini.
8. **`max_output_tokens` ukuran**: Untuk model penalaran (GPT-5-mini, GPT-5, seri o), gunakan `max_output_tokens=4096` atau lebih tinggi — bukan 50–1000. Model menggunakan token penalaran secara internal sebelum menghasilkan output yang terlihat; batas yang terlalu rendah menyebabkan respons terpotong atau kosong.
9. **Seri o `max_completion_tokens`**: Jika kode asli menggunakan `max_completion_tokens` (parameter khusus Azure untuk seri o), ganti dengan `max_output_tokens`. Responses API tidak menerima `max_completion_tokens`.
10. **Seri o `reasoning_effort`**: Jika kode asli menggunakan `reasoning_effort` (rendah/sedang/tinggi), migrasikan ke `reasoning={"effort": "<value>"}` dalam panggilan Responses API.
11. **Penundaan streaming seri o**: Model seri o melakukan penalaran internal sebelum menghasilkan output. Saat streaming, perkirakan penundaan lebih lama sebelum event pertama `response.output_text.delta` . Ini normal — model sedang bernalar, bukan macet.
9. **`_azure_ad_token_provider` sudah tidak ada**: `AsyncOpenAI` / `OpenAI` tidak memiliki `_azure_ad_token_provider` atribut. Pengujian atau kode yang mengakses atribut ini akan gagal dengan `AttributeError`. Penyedia token diteruskan sebagai `api_key` dan tidak dapat diperiksa pada objek klien.
10. **Snapshot / berkas golden**: Jika rangkaian pengujian menggunakan pengujian snapshot, **semua** berkas snapshot yang berisi bentuk streaming Chat Completions (`choices[0]`, `content_filter_results`, `function_call`, dan sebagainya) harus diperbarui ke bentuk Responses yang baru. Ini mudah terlewat dan menyebabkan kegagalan assertion snapshot.
11. **Jalur monkeypatch mock**: Target monkeypatch berubah dari `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (atau `Responses.create` untuk sinkron). Menggunakan jalur lama tidak melakukan apa-apa tanpa pemberitahuan — mock tidak akan mencegat, dan pengujian akan memanggil API sungguhan atau gagal.
12. **`input` bukan `messages`**: Fungsi mock harus membaca `kwargs.get("input")` bukan `kwargs.get("messages")`. Responses API menggunakan `input` untuk riwayat percakapan.
13. **Penamaan variabel lingkungan**: Azure Identity SDK menggunakan `AZURE_CLIENT_ID` (bukan `AZURE_OPENAI_CLIENT_ID`) untuk `ManagedIdentityCredential(client_id=...)`. Ganti namanya dalam pengujian, `.env` berkas, pengaturan aplikasi, dan infra Bicep/infrastruktur.
14. **`max_output_tokens` minimum adalah 16**: Azure OpenAI menolak nilai di bawah 16 dengan `400 integer_below_min_value`. Gunakan `50` untuk uji asap, `1000`+ untuk produksi. Yang lama `max_tokens` tidak memiliki minimum seperti itu.
15. **`tenant_id` untuk `AzureDeveloperCliCredential`**: Saat sumber daya Azure OpenAI berada di tenant yang berbeda, Anda **harus** meneruskan `tenant_id` secara eksplisit — `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`. Tanpanya, kredensial diam-diam menggunakan tenant yang salah dan mengembalikan `401`.
16. **Batas laju ditampilkan secara berbeda saat streaming**: Dengan Chat Completions, 429 biasanya mencegah streaming dimulai. Dengan streaming Responses API, 429 dapat terjadi **di tengah streaming** — iterator asinkron memunculkan pengecualian. Selalu bungkus loop streaming dalam `try/except` dan kirim baris JSON kesalahan agar frontend dapat menanganinya dengan baik.
17. **Penanganan kesalahan streaming wajib untuk aplikasi web**: Pola `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` sangat penting. Tanpanya, SSE/aliran JSONL mati diam-diam saat terjadi kesalahan sisi server dan frontend macet.
18. **Definisi tool harus menggunakan format datar**: Responses API mengharapkan `{"type": "function", "name": ..., "parameters": ...}` — bukan format bersarang Chat Completions `{"type": "function", "function": {"name": ..., "parameters": ...}}`. Ini adalah kesalahan migrasi paling umum untuk kode pemanggilan fungsi.
19. **`pydantic_function_tool()` tidak kompatibel**: Helper `openai.pydantic_function_tool()` tetap menghasilkan format bersarang lama. Jangan gunakan dengan `responses.create()`. Definisikan skema tool secara manual atau ratakan output.
20. **Hasil alat menggunakan `function_call_output`, bukan `role: tool`**: Setelah menjalankan alat, tambahkan `{"type": "function_call_output", "call_id": ..., "output": ...}` — bukan `{"role": "tool", "tool_call_id": ..., "content": ...}`. Untuk permintaan alat dari asisten, gunakan `messages.extend(response.output)` — bukan `{"role": "assistant", "tool_calls": [...]}` dict. manual
21. **`strict: true` memerlukan `required` + `additionalProperties: false`**: Saat menggunakan `strict: true` pada alat, setiap properti harus dicantumkan dalam array `required` dan `additionalProperties` harus berupa `false`. Jika salah satunya tidak ada, akan terjadi kesalahan 400.
22. **ID pemanggilan fungsi memiliki prefiks tertentu**: Saat memberikan item `function_call` few-shot di `input`, kolom `id` harus diawali dengan `fc_` dan kolom `call_id` harus diawali dengan `call_` (misalnya, `"id": "fc_example1", "call_id": "call_example1"`). Menggunakan prefiks `call_` lama Chat Completions untuk `id` akan ditolak.
23. **GitHub Models tidak mendukung Responses API**: Jika aplikasi memiliki jalur kode GitHub Models yang (`base_url` mengarah ke `models.github.ai` atau `models.inference.ai.azure.com`), hapus sepenuhnya. Tidak ada jalur migrasi — beralihlah ke Azure OpenAI, OpenAI, atau endpoint lokal yang kompatibel.
24. **Struktur isi respons kesalahan filter konten berubah**: Kesalahan Chat Completions menggunakan bentuk `error.body["innererror"]["content_filter_result"]` (tunggal). Kesalahan Responses API menggunakan bentuk `error.body["content_filters"][0]["content_filter_results"]` (jamak, di dalam sebuah array). Kunci `innererror` sudah tidak ada. Kode yang mengakses langsung `innererror` akan menimbulkan `KeyError` saat runtime — hal ini mudah terlewat saat migrasi karena hanya muncul ketika filter konten benar-benar terpicu. Selalu cari `innererror` selama migrasi.
25. **Pemanggilan HTTP mentah memerlukan penulisan ulang URL + isi**: Aplikasi yang memanggil REST Azure OpenAI secara langsung (melalui `requests`, `httpx`, `aiohttp`) menggunakan `/openai/deployments/{name}/chat/completions?api-version=...` harus beralih ke `/openai/v1/responses`. Isi permintaan menggunakan `input` alih-alih `messages`, memerlukan `max_output_tokens` dan `store`, dan parameter kueri `api-version` dihilangkan. Teks isi respons berada di `output[0].content[0].text` — **bukan** `output_text`, yang merupakan properti kemudahan SDK yang tidak tersedia dalam JSON REST mentah.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->