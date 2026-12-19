# Penyelesaian masalah, Jadual Risiko & Perkara yang Perlu Diberi Perhatian

## Menyelesaikan Masalah Ralat 400

| Ralat | Pembaikan |
|-------|-----|
| `missing_required_parameter: tools[0].name` | Takrif alat menggunakan format bersarang Chat Completions yang lama | Ratakan daripada `{"type": "function", "function": {"name": ...}}` kepada `{"type": "function", "name": ..., "parameters": ...}` — letakkan name, description dan parameters pada peringkat teratas |
| `unknown_parameter: input[N].tool_calls` | Hasil alat berbilang giliran menggunakan format Chat Completions yang lama | Gantikan `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` dengan `response.output` items + `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` tool tiada `required` array | Apabila `strict: true`, semua sifat mesti disenaraikan dalam `required` dan `additionalProperties: false` mesti ditetapkan |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` tool tiada `additionalProperties: false` | Tambahkan `"additionalProperties": false` pada objek parameters |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | Few-shot function_call ID mempunyai awalan yang salah | ID panggilan fungsi mesti bermula dengan `fc_` (contohnya, `fc_example1`), bukan `call_` |
| `missing_required_parameter: text.format.name` | Tambahkan `"name"` key pada dict format (contohnya, `"name": "Output"`) |
| `invalid_type: text.format` | Pastikan `text.format` ialah dict dengan `type`, `name`, `strict`, `schema` keys — bukan string |
| `invalid input content type` | Gunakan `input_text`/`output_text` jenis kandungan dan bukannya jenis kandungan Chat `text` |
| `invalid input content type` (image) | Kandungan imej masih menggunakan `"type": "image_url"` | Tukar kepada `"type": "input_image"` |
| `Expected object, got string` pada `image_url` | `image_url` masih merupakan objek bersarang `{"url": "..."}` | Ratakan kepada string biasa: `"image_url": "https://..."` atau `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` untuk `max_output_tokens` | Minimum ialah **16** pada Azure OpenAI. Gunakan 50+ untuk ujian, 1000+ untuk pengeluaran. |
| `429 Too Many Requests` semasa penstriman | Dihadkan kadar. Balut penstriman dalam `try/except`, hantar JSON ralat kepada frontend, laksanakan backoff/percubaan semula. |
| `KeyError: 'innererror'` pada ralat penapis kandungan | Struktur badan ralat penapis kandungan berubah dalam Responses API | Chat Completions menggunakan `error.body["innererror"]["content_filter_result"]`; Responses API menggunakan `error.body["content_filters"][0]["content_filter_results"]` (bentuk jamak, di dalam array). Tulis semula semua `innererror` akses. |

---

## Jadual Risiko Migrasi

| Gejala | Kesilapan yang Berkemungkinan | Pembaikan |
|---------|---------------|-----|
| Kosong `output_text` / respons terpotong | `max_output_tokens` terlalu rendah untuk model penaakulan | Tetapkan `max_output_tokens=1000` atau lebih tinggi — token penaakulan dikira dalam had |
| `400 invalid_type: text.format` | Dihantar `response_format` string dan bukannya `text.format` dict | Gunakan `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` pada `/openai/v1/responses` | Salah `base_url` — akhiran `/openai/v1/` tiada | Pastikan `base_url=f"{endpoint}/openai/v1/"` (dengan garis miring di hujung) |
| `401 Unauthorized` selepas bertukar kepada `OpenAI()` | `api_key` tidak ditetapkan atau pembekal token tidak dihantar dengan betul | Untuk EntraID: `api_key=token_provider` (yang boleh dipanggil). Untuk kunci API: `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| Model memulangkan `deployment not found` | `model` param tidak sepadan dengan nama deployment Azure anda | Gunakan `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — ini ialah nama deployment, bukan nama model |
| `json.loads(resp.output_text)` menimbulkan ralat `JSONDecodeError` | Skema tidak dikuatkuasakan atau model tidak menyokong JSON ketat | Pastikan `"strict": True` dalam skema, dan sahkan model menyokong output berstruktur |
| Penstriman tidak menghasilkan `delta` peristiwa | Menyemak jenis peristiwa yang salah | Tapis berdasarkan `event.type == "response.output_text.delta"`, bukan `chat.completion.chunk` |
| `400` ralat pada input imej selepas migrasi | Jenis kandungan imej tidak dikemas kini | Tukar `"type": "image_url"` → `"type": "input_image"` dan ratakan `"image_url": {"url": "..."}` → `"image_url": "..."` (string biasa) |
| Panggilan alat berulang tanpa henti | Hasil alat tiada dalam susulan `input` | Selepas melaksanakan alat, tambahkan item `{"type": "function_call_output", "call_id": ..., "output": ...}` kepada `input` dalam permintaan seterusnya |
| `temperature` ralat dengan GPT-5 atau siri o | Nilai eksplisit `temperature` yang bukan 1 | Buang `temperature` atau tetapkan kepada `1` untuk model GPT-5 dan siri o (o1, o3-mini, o3, o4-mini) |
| `top_p` ralat dengan siri o | `top_p` tidak disokong | Buang `top_p` apabila menyasarkan model siri o |
| `max_completion_tokens` tidak dikenali | Menggunakan parameter khusus Azure | Gantikan `max_completion_tokens` dengan `max_output_tokens`. Tetapkan kepada 4096+ untuk siri o (token penaakulan dikira dalam had). |
| Kosong/output terpotong daripada siri o | `max_output_tokens` terlalu rendah | Siri o menggunakan token penaakulan secara dalaman. Tetapkan `max_output_tokens=4096` atau lebih tinggi — bukan 500–1000. |
| `400 integer_below_min_value` untuk `max_output_tokens` | Nilai di bawah 16 | Azure OpenAI menguatkuasakan `max_output_tokens >= 16`. Gunakan 50+ untuk ujian ringkas, 1000+ untuk pengeluaran. |
| `429 Too Many Requests` di tengah-tengah strim | Dihadkan kadar oleh Azure OpenAI | Strim terputus secara senyap tanpa pengendalian ralat. Sentiasa balut `async for event in await coroutine:` dalam `try/except` dan hantar `{"error": str(e)}` kepada frontend. |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | Tenant salah atau belum log masuk | Hantar `tenant_id=os.getenv("AZURE_TENANT_ID")` secara eksplisit. Jalankan `azd auth login --tenant <tenant-id>` secara setempat. |
| `404 Not Found` menggunakan GitHub Models (`models.github.ai`) | GitHub Models tidak menyokong Responses API | Buang keseluruhan laluan kod GitHub Models. Gunakan Azure OpenAI, OpenAI atau titik akhir setempat yang serasi (contohnya, Ollama dengan sokongan Responses). |
| MAF `OpenAIChatCompletionClient` masih menggunakan Chat Completions | Menggunakan klien MAF legasi dalam 1.0.0+ | Dalam MAF 1.0.0+, `OpenAIChatClient` menggunakan Responses API secara lalai. Gantikan `OpenAIChatCompletionClient` dengan `OpenAIChatClient`. Untuk versi sebelum 1.0.0, naik taraf kepada `agent-framework-openai>=1.0.0`. |
| Ejen LangChain memulangkan hasil kosong atau gagal dengan panggilan alat | `ChatOpenAI` tidak menggunakan Responses API | Tambahkan `use_responses_api=True` kepada `ChatOpenAI(...)`. Tukar juga `.content` → `.text` pada mesej respons. |
| `KeyError: 'innererror'` dalam pengendali ralat penapis kandungan | Struktur badan ralat berubah dalam Responses API | Tulis semula `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`. `innererror` pembalut sudah tiada; butiran penapis kandungan kini berada dalam array `content_filters` peringkat teratas dengan `content_filter_results` (bentuk jamak) dalam setiap entri. |
| Panggilan HTTP mentah kepada `/openai/deployments/.../chat/completions` memulangkan 404 | Titik akhir REST Chat Completions yang lama | Tulis semula URL kepada `/openai/v1/responses`. Ubah badan permintaan: `messages` → `input`, tambahkan `max_output_tokens` + `store: false`, buang `api-version` parameter pertanyaan. Ubah penghuraian respons: `choices[0].message.content` → `output[0].content[0].text` (nota: `output_text` ialah sifat kemudahan SDK, bukan dalam JSON REST mentah). |

---

## Perkara yang Perlu Diberi Perhatian

1. Jika sebelum ini anda menggunakan Chat Completions untuk keadaan perbualan, urus keadaan anda sendiri secara eksplisit dengan Responses.
2. Utamakan `max_output_tokens` berbanding `max_tokens`.
3. Apabila berpindah kepada `gpt-5`, pastikan `temperature` tidak dinyatakan atau ditetapkan kepada `1`.
4. Gantikan Chat `content[].type: "text"` dengan Responses `content[].type: "input_text"` untuk input pengguna/dan sistem.
5. Untuk `text.format`, berikan dict yang betul (contohnya, `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`), bukan string biasa.
6. Parameter `seed` tidak disokong dalam Responses; buangnya daripada permintaan.
7. **Penaakulan**: Sertakan hanya `reasoning` jika kod asal sudah menggunakannya. Jangan tambahkan `reasoning` pada panggilan API yang tidak menggunakannya — banyak model bukan penaakulan tidak menyokong parameter ini.
8. **`max_output_tokens` saiz**: Untuk model penaakulan (GPT-5-mini, GPT-5, siri o), gunakan `max_output_tokens=4096` atau lebih tinggi — bukan 50–1000. Model menggunakan token penaakulan secara dalaman sebelum menjana output yang kelihatan; had yang terlalu rendah menyebabkan respons terpotong atau kosong.
9. **Siri o `max_completion_tokens`**: Jika kod asal menggunakan `max_completion_tokens` (khusus Azure untuk siri o), gantikan dengan `max_output_tokens`. Responses API tidak menerima `max_completion_tokens`.
10. **Siri o `reasoning_effort`**: Jika kod asal menggunakan `reasoning_effort` (low/medium/high), pindahkannya kepada `reasoning={"effort": "<value>"}` dalam panggilan Responses API.
11. **Kelewatan penstriman siri o**: Model siri o melakukan penaakulan dalaman sebelum menjana output. Semasa penstriman, jangkakan kelewatan lebih lama sebelum `response.output_text.delta` peristiwa pertama. Ini perkara biasa — model sedang membuat penaakulan, bukannya tersekat.
9. **`_azure_ad_token_provider` sudah tiada**: `AsyncOpenAI` / `OpenAI` tidak mempunyai `_azure_ad_token_provider` atribut. Ujian atau kod yang mengakses atribut ini akan gagal dengan `AttributeError`. Pembekal token dihantar sebagai `api_key` dan tidak boleh diperiksa pada objek klien.
10. **Snapshot / fail golden**: Jika suite ujian menggunakan ujian snapshot, **semua** fail snapshot yang mengandungi bentuk penstriman Chat Completions (`choices[0]`, `content_filter_results`, `function_call`, dan sebagainya) mesti dikemas kini kepada bentuk Responses yang baharu. Perkara ini mudah terlepas pandang dan menyebabkan pengesahan snapshot gagal.
11. **Laluan monkeypatch mock**: Sasaran monkeypatch berubah daripada `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (atau `Responses.create` untuk sync). Menggunakan laluan lama tidak memberi kesan secara senyap — mock tidak akan memintas panggilan, lalu ujian mengakses API sebenar atau gagal.
12. **`input` bukan `messages`**: Fungsi mock mesti membaca `kwargs.get("input")` bukan `kwargs.get("messages")`. Responses API menggunakan `input` untuk sejarah perbualan.
13. **Penamaan pemboleh ubah persekitaran**: Azure Identity SDK menggunakan `AZURE_CLIENT_ID` (bukan `AZURE_OPENAI_CLIENT_ID`) untuk `ManagedIdentityCredential(client_id=...)`. Namakan semula dalam ujian, `.env` fail, tetapan aplikasi dan Bicep/infrastruktur.
14. **`max_output_tokens` minimum ialah 16**: Azure OpenAI menolak nilai di bawah 16 dengan `400 integer_below_min_value`. Gunakan `50` untuk ujian ringkas, `1000`+ untuk pengeluaran. Yang lama `max_tokens` tidak mempunyai had minimum seperti itu.
15. **`tenant_id` untuk `AzureDeveloperCliCredential`**: Apabila sumber Azure OpenAI berada dalam tenant yang berbeza, anda **mesti** menghantarnya `tenant_id` secara eksplisit — `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`. Tanpanya, kelayakan menggunakan tenant yang salah secara senyap lalu memulangkan `401`.
16. **Had kadar dipaparkan secara berbeza semasa penstriman**: Dengan Chat Completions, ralat 429 biasanya menghalang strim daripada bermula. Dengan penstriman Responses API, ralat 429 boleh berlaku **di tengah-tengah strim** — iterator tak segerak menimbulkan pengecualian. Sentiasa balut gelung penstriman dalam `try/except` dan hantar baris JSON ralat supaya frontend dapat mengendalikannya dengan baik.
17. **Pengendalian ralat penstriman wajib untuk aplikasi web**: Corak `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` amat penting. Tanpanya, strim SSE/JSONL terhenti secara senyap apabila berlaku sebarang ralat pada bahagian pelayan dan frontend tergantung.
18. **Takrif alat mesti menggunakan format rata**: Responses API menjangkakan `{"type": "function", "name": ..., "parameters": ...}` — bukan format bersarang Chat Completions `{"type": "function", "function": {"name": ..., "parameters": ...}}`. Ini ialah ralat migrasi yang paling lazim bagi kod panggilan fungsi.
19. **`pydantic_function_tool()` tidak serasi**: Pembantu `openai.pydantic_function_tool()` masih menjana format bersarang yang lama. Jangan gunakannya dengan `responses.create()`. Takrifkan skema alat secara manual atau ratakan output.
20. **Hasil alat menggunakan `function_call_output`, bukan `role: tool`**: Selepas melaksanakan alat, tambah `{"type": "function_call_output", "call_id": ..., "output": ...}` — bukan `{"role": "tool", "tool_call_id": ..., "content": ...}`. Untuk permintaan alat pembantu, gunakan `messages.extend(response.output)` — bukan manual `{"role": "assistant", "tool_calls": [...]}` dict.
21. **`strict: true` memerlukan `required` + `additionalProperties: false`**: Apabila menggunakan `strict: true` pada alat, setiap sifat mesti disenaraikan dalam `required` tatasusunan dan `additionalProperties` mesti `false`. Jika salah satu tiada, ralat 400 akan berlaku.
22. **ID panggilan fungsi mempunyai awalan tertentu**: Apabila memberikan item few-shot `function_call` dalam `input`, medan `id` mesti bermula dengan `fc_` dan medan `call_id` mesti bermula dengan `call_` (cth., `"id": "fc_example1", "call_id": "call_example1"`). Menggunakan awalan Chat Completions yang lama `call_` untuk `id` akan ditolak.
23. **GitHub Models tidak menyokong Responses API**: Jika aplikasi mempunyai laluan kod GitHub Models (`base_url` yang menghala ke `models.github.ai` atau `models.inference.ai.azure.com`), alih keluar sepenuhnya. Tiada laluan migrasi — beralih kepada Azure OpenAI, OpenAI atau titik akhir setempat yang serasi.
24. **Struktur isi ralat penapis kandungan telah berubah**: Ralat Chat Completions menggunakan bentuk `error.body["innererror"]["content_filter_result"]` (tunggal). Ralat Responses API menggunakan bentuk `error.body["content_filters"][0]["content_filter_results"]` (jamak, di dalam tatasusunan). Kunci `innererror` tidak lagi wujud. Kod yang mengakses secara langsung `innererror` akan mencetuskan ralat `KeyError` semasa runtime — perkara ini mudah terlepas pandang semasa migrasi kerana ia hanya muncul apabila penapis kandungan benar-benar tercetus. Sentiasa cari `innererror` semasa migrasi.
25. **Panggilan HTTP mentah memerlukan penulisan semula URL + isi**: Aplikasi yang memanggil Azure OpenAI REST secara langsung (melalui `requests`, `httpx`, `aiohttp`) menggunakan `/openai/deployments/{name}/chat/completions?api-version=...` mesti beralih kepada `/openai/v1/responses`. Isi permintaan menggunakan `input` dan bukannya `messages`, memerlukan `max_output_tokens` dan `store`, dan parameter pertanyaan `api-version` digugurkan. Teks isi respons berada pada `output[0].content[0].text` — **bukan** `output_text`, iaitu sifat kemudahan SDK yang tiada dalam JSON REST mentah.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->