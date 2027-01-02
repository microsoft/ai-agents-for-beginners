# ការដោះស្រាយបញ្ហា តារាងហានិភ័យ និងចំណុចគួរប្រុងប្រយ័ត្ន

## ការដោះស្រាយបញ្ហា 400

| កំហុស | ដំណោះស្រាយ |
|-------|-----|
| `missing_required_parameter: tools[0].name` | និយមន័យឧបករណ៍ប្រើទម្រង់ nested ចាស់របស់ Chat Completions | បម្លែងទម្រង់ពី `{"type": "function", "function": {"name": ...}}` ទៅជា `{"type": "function", "name": ..., "parameters": ...}` — name, description និង parameters ស្ថិតនៅកម្រិតកំពូល |
| `unknown_parameter: input[N].tool_calls` | លទ្ធផលឧបករណ៍ច្រើនវេនប្រើទម្រង់ចាស់របស់ Chat Completions | ប្ដូរ `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` ជាមួយ `response.output` items បូកនឹង `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` tool បាត់ `required` array | នៅពេល `strict: true`លក្ខណៈសម្បត្តិទាំងអស់ត្រូវតែរាយក្នុង `required` ហើយ `additionalProperties: false` ត្រូវកំណត់ជា |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` tool បាត់ `additionalProperties: false` | បន្ថែម `"additionalProperties": false` ទៅក្នុងវត្ថុ parameters |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | Few-shot function_call ID មាន prefix មិនត្រឹមត្រូវ | ID នៃការហៅមុខងារត្រូវចាប់ផ្ដើមដោយ `fc_` (ឧ.‌ `fc_example1`)មិនមែន `call_` |
| `missing_required_parameter: text.format.name` | បន្ថែម `"name"` key ទៅក្នុង dict ទម្រង់ (ឧ.‌ `"name": "Output"`) |
| `invalid_type: text.format` | ធានាថា `text.format` ជា dict ដែលមាន `type`, `name`, `strict`, `schema` keys — មិនមែនជា string |
| `invalid input content type` | ប្រើ `input_text`/`output_text` ប្រភេទ content ជំនួសឱ្យ Chat `text` |
| `invalid input content type` (image) | content រូបភាពនៅតែប្រើ `"type": "image_url"` | ប្ដូរទៅជា `"type": "input_image"` |
| `Expected object, got string` នៅលើ `image_url` | `image_url` នៅតែជាវត្ថុ nested `{"url": "..."}` | បម្លែងទៅជា string ធម្មតា៖ `"image_url": "https://..."` ឬ `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` សម្រាប់ `max_output_tokens` | អប្បបរមាគឺ **16** នៅលើ Azure OpenAI។ ប្រើ 50+ សម្រាប់ការសាកល្បង និង 1000+ សម្រាប់បរិស្ថានផលិតកម្ម។ |
| `429 Too Many Requests` ក្នុងអំឡុងពេល streaming | ត្រូវបានកំណត់អត្រា។ ដាក់ streaming ក្នុង `try/except`, បញ្ជូន JSON កំហុសទៅ frontend និងអនុវត្តការរង់ចាំមុនសាកល្បងម្ដងទៀត/សាកល្បងម្ដងទៀត។ |
| `KeyError: 'innererror'` នៅពេលមានកំហុស content filter | រចនាសម្ព័ន្ធ body នៃកំហុស content filter បានផ្លាស់ប្ដូរនៅក្នុង Responses API | Chat Completions ប្រើ `error.body["innererror"]["content_filter_result"]`; Responses API ប្រើ `error.body["content_filters"][0]["content_filter_results"]` (ទម្រង់ពហុវចនៈ ក្នុង array). សរសេរ `innererror` access ឡើងវិញ។ |

---

## តារាងហានិភ័យនៃការផ្លាស់ប្ដូរ

| រោគសញ្ញា | កំហុសដែលទំនងជាកើតឡើង | ដំណោះស្រាយ |
|---------|---------------|-----|
| ទទេ `output_text` / ការឆ្លើយតបត្រូវបានកាត់ផ្ដាច់ | `max_output_tokens` ទាបពេកសម្រាប់ម៉ូដែល reasoning | កំណត់ `max_output_tokens=1000` ឬខ្ពស់ជាងនេះ — tokens សម្រាប់ reasoning ក៏ត្រូវរាប់ក្នុងកំណត់ត្រានេះដែរ |
| `400 invalid_type: text.format` | បានបញ្ជូនជា `response_format` string ជំនួសឱ្យ `text.format` dict | ប្រើ `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` លើ `/openai/v1/responses` | ខុស `base_url` — បាត់ `/openai/v1/` suffix | ធានាថា `base_url=f"{endpoint}/openai/v1/"` (ដែលមាន slash នៅខាងចុង) |
| `401 Unauthorized` បន្ទាប់ពីប្ដូរទៅ `OpenAI()` | `api_key` មិនបានកំណត់ ឬ token provider មិនបានបញ្ជូនត្រឹមត្រូវ | សម្រាប់ EntraID៖ `api_key=token_provider` (ដែលអាចហៅបាន). សម្រាប់ API key៖ `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| ម៉ូដែលត្រឡប់ `deployment not found` | `model` param មិនត្រូវនឹងឈ្មោះ deployment របស់ Azure របស់អ្នក | ប្រើ `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — នេះជាឈ្មោះ deployment មិនមែនឈ្មោះម៉ូដែលទេ |
| `json.loads(resp.output_text)` បង្កើតកំហុស `JSONDecodeError` | មិនបានអនុវត្ត Schema ឬម៉ូដែលមិនគាំទ្រ strict JSON | ធានាថា `"strict": True` មាននៅក្នុង schema ហើយផ្ទៀងផ្ទាត់ថាម៉ូដែលគាំទ្រ structured output |
| Streaming មិនបញ្ចេញ `delta` events | ពិនិត្យប្រភេទ event ខុស | ច្រោះតាម `event.type == "response.output_text.delta"`, មិនមែន `chat.completion.chunk` |
| `400` មានកំហុសនៅពេលបញ្ចូលរូបភាពបន្ទាប់ពីការផ្លាស់ប្ដូរ | មិនបានធ្វើបច្ចុប្បន្នភាពប្រភេទ content រូបភាព | ប្ដូរ `"type": "image_url"` → `"type": "input_image"` ហើយបម្លែងទៅជាទម្រង់រាបស្មើ `"image_url": {"url": "..."}` → `"image_url": "..."` (string ធម្មតា) |
| ការហៅ tool បន្តវដ្តដោយគ្មានទីបញ្ចប់ | ខ្វះលទ្ធផល tool ក្នុងសំណើបន្ទាប់ `input` | បន្ទាប់ពីប្រតិបត្តិ tool រួច បន្ថែម `{"type": "function_call_output", "call_id": ..., "output": ...}` item ទៅក្នុង `input` នៅសំណើបន្ទាប់ |
| `temperature` មានកំហុសជាមួយ GPT-5 ឬ o-series | ច្បាស់លាស់ `temperature` តម្លៃផ្សេងពី 1 | ដកចេញ `temperature` ឬកំណត់ជា `1` សម្រាប់ម៉ូដែល GPT-5 និង o-series (o1, o3-mini, o3, o4-mini) |
| `top_p` មានកំហុសជាមួយ o-series | `top_p` មិនគាំទ្រ | ដកចេញ `top_p` នៅពេលកំណត់គោលដៅលើម៉ូដែល o-series |
| `max_completion_tokens` មិនត្រូវបានស្គាល់ | កំពុងប្រើ parameter ជាក់លាក់របស់ Azure | ជំនួស `max_completion_tokens` ដោយ `max_output_tokens`. កំណត់ជា 4096+ សម្រាប់ o-series (tokens សម្រាប់ reasoning ត្រូវរាប់ក្នុងកំណត់ត្រានេះដែរ). |
| ទទេ/លទ្ធផលពី o-series ត្រូវបានកាត់ផ្ដាច់ | `max_output_tokens` ទាបពេក | O-series ប្រើ tokens សម្រាប់ reasoning នៅខាងក្នុង។ កំណត់ `max_output_tokens=4096` ឬខ្ពស់ជាងនេះ — មិនមែន 500–1000 ទេ។ |
| `400 integer_below_min_value` សម្រាប់ `max_output_tokens` | តម្លៃទាបជាង 16 | Azure OpenAI កំណត់ឱ្យ `max_output_tokens >= 16`. ប្រើ 50+ សម្រាប់ការសាកល្បង smoke និង 1000+ សម្រាប់បរិស្ថានផលិតកម្ម។ |
| `429 Too Many Requests` នៅពាក់កណ្ដាល stream | ត្រូវបាន Azure OpenAI កំណត់អត្រា | Stream ត្រូវបានផ្ដាច់ដោយស្ងៀមស្ងាត់ ប្រសិនបើគ្មានការដោះស្រាយកំហុស។ តែងតែដាក់ `async for event in await coroutine:` នៅក្នុង `try/except` ហើយបញ្ជូន `{"error": str(e)}` ទៅ frontend។ |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | tenant ខុស ឬមិនបានចូលគណនី | បញ្ជូន `tenant_id=os.getenv("AZURE_TENANT_ID")` យ៉ាងច្បាស់។ ដំណើរការ `azd auth login --tenant <tenant-id>` នៅក្នុងម៉ាស៊ីនផ្ទាល់។ |
| `404 Not Found` ប្រើ GitHub Models (`models.github.ai`) | GitHub Models មិនគាំទ្រ Responses API ទេ | ដកផ្លូវកូដ GitHub Models ចេញទាំងស្រុង។ ប្រើ Azure OpenAI, OpenAI ឬ endpoint ក្នុងតំបន់ដែលឆបគ្នា (ឧ. Ollama ដែលគាំទ្រ Responses). |
| MAF `OpenAIChatCompletionClient` នៅតែប្រើ Chat Completions | កំពុងប្រើ MAF client ចាស់ក្នុង 1.0.0+ | ក្នុង MAF 1.0.0+ `OpenAIChatClient` ប្រើ Responses API តាមលំនាំដើម។ ជំនួស `OpenAIChatCompletionClient` ដោយ `OpenAIChatClient`. សម្រាប់កំណែមុន 1.0.0 សូមធ្វើបច្ចុប្បន្នភាពទៅ `agent-framework-openai>=1.0.0`. |
| LangChain agent ត្រឡប់លទ្ធផលទទេ ឬបរាជ័យពេលហៅ tool | `ChatOpenAI` មិនបានប្រើ Responses API | បន្ថែម `use_responses_api=True` ទៅ `ChatOpenAI(...)`. ក៏ប្ដូរ `.content` → `.text` លើសារ response ផងដែរ។ |
| `KeyError: 'innererror'` ក្នុង handler កំហុស content filter | រចនាសម្ព័ន្ធ body កំហុសបានផ្លាស់ប្ដូរនៅក្នុង Responses API | សរសេរ `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`ឡើងវិញ។ `innererror` wrapper លែងមានទៀតហើយ; ព័ត៌មានលម្អិត content filter ឥឡូវស្ថិតនៅក្នុង array កម្រិតកំពូល `content_filters` ដែលមាន `content_filter_results` (ទម្រង់ពហុវចនៈ) នៅក្នុងធាតុនីមួយៗ។ |
| ការហៅ HTTP ដោយផ្ទាល់ទៅកាន់ `/openai/deployments/.../chat/completions` ត្រឡប់ 404 | endpoint REST ចាស់របស់ Chat Completions | សរសេរ URL ឡើងវិញជា `/openai/v1/responses`. ប្ដូរ request body៖ `messages` → `input`, បន្ថែម `max_output_tokens` + `store: false`, ដកចេញ `api-version` query param។ ប្ដូរការបកស្រាយ response៖ `choices[0].message.content` → `output[0].content[0].text` (ចំណាំ៖ `output_text` ជា property ងាយស្រួលប្រើរបស់ SDK មិនមានក្នុង JSON REST ដើមទេ). |

---

## ចំណុចគួរប្រុងប្រយ័ត្ន

1. ប្រសិនបើពីមុនអ្នកបានប្រើ Chat Completions សម្រាប់ស្ថានភាពសន្ទនា សូមគ្រប់គ្រងស្ថានភាពផ្ទាល់ខ្លួនយ៉ាងច្បាស់ដោយប្រើ Responses។
2. គួរប្រើ `max_output_tokens` ជាង `max_tokens`.
3. នៅពេលផ្លាស់ប្ដូរទៅ `gpt-5`ត្រូវប្រាកដថា `temperature` មិនត្រូវបានបញ្ជាក់ ឬត្រូវបានកំណត់ជា `1`.
4. ជំនួស Chat `content[].type: "text"` ដោយ Responses `content[].type: "input_text"` សម្រាប់ធាតុបញ្ចូល/របស់ user និង system។
5. សម្រាប់ `text.format`ផ្ដល់ dict ត្រឹមត្រូវ (ឧ.‌ `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`), មិនមែនជា string ធម្មតាទេ។
6. ប៉ារ៉ាម៉ែត្រ `seed` មិនត្រូវបានគាំទ្រនៅក្នុង Responses ទេ; ដកវាចេញពីសំណើ។
7. **Reasoning**: បញ្ចូលតែ `reasoning` ប្រសិនបើកូដដើមប្រើវារួចហើយ។ កុំបន្ថែម `reasoning` ទៅការហៅ API ដែលមិនធ្លាប់មានវា — ម៉ូដែលជាច្រើនដែលមិនប្រើ reasoning មិនគាំទ្រ parameter នេះទេ។
8. **`max_output_tokens` ការកំណត់ទំហំ**: សម្រាប់ម៉ូដែល reasoning (GPT-5-mini, GPT-5, o-series), ប្រើ `max_output_tokens=4096` ឬខ្ពស់ជាងនេះ — មិនមែន 50–1000 ទេ។ ម៉ូដែលប្រើ tokens សម្រាប់ reasoning នៅខាងក្នុង មុនពេលបង្កើតលទ្ធផលដែលបង្ហាញឱ្យឃើញ; កំណត់ត្រាទាបពេកអាចធ្វើឱ្យការឆ្លើយតបត្រូវបានកាត់ផ្ដាច់ ឬទទេ។
9. **O-series `max_completion_tokens`**: ប្រសិនបើកូដដើមប្រើ `max_completion_tokens` (ជាក់លាក់របស់ Azure សម្រាប់ o-series), ជំនួសដោយ `max_output_tokens`. Responses API មិនទទួលយក `max_completion_tokens`.
10. **O-series `reasoning_effort`**: ប្រសិនបើកូដដើមប្រើ `reasoning_effort` (ទាប/មធ្យម/ខ្ពស់), ប្ដូរវាទៅជា `reasoning={"effort": "<value>"}` ក្នុងការហៅ Responses API។
11. **ការពន្យារពេល streaming របស់ O-series**: ម៉ូដែល O-series ធ្វើ reasoning នៅខាងក្នុង មុនពេលបង្កើតលទ្ធផល។ នៅពេលប្រើ streaming រំពឹងថានឹងមានការពន្យារពេលយូរជាងមុន មុនពេលទទួលបាន `response.output_text.delta` event ដំបូង។ នេះជារឿងធម្មតា — ម៉ូដែលកំពុងធ្វើ reasoning មិនមែនជាប់គាំងទេ។
9. **`_azure_ad_token_provider` លែងមានទៀតហើយ**: `AsyncOpenAI` / `OpenAI` មិនមាន `_azure_ad_token_provider` attribute ទេ។ ការធ្វើតេស្ត ឬកូដដែលចូលប្រើ attribute នេះនឹងបរាជ័យដោយមាន `AttributeError`. token provider ត្រូវបានបញ្ជូនជា `api_key` ហើយមិនអាចពិនិត្យមើលលើ client object បានទេ។
10. **Snapshot / ឯកសារ golden**: ប្រសិនបើឈុតតេស្តប្រើ snapshot testing **ឯកសារ** snapshot ទាំងអស់ដែលមានទម្រង់ streaming របស់ Chat Completions (`choices[0]`, `content_filter_results`, `function_call`និងអ្វីៗផ្សេងទៀត) ត្រូវធ្វើបច្ចុប្បន្នភាពទៅទម្រង់ Responses ថ្មី។ ចំណុចនេះងាយនឹងមើលរំលង ហើយបណ្ដាលឱ្យការផ្ទៀងផ្ទាត់ snapshot បរាជ័យ។
11. **ផ្លូវ mock monkeypatch**: គោលដៅ monkeypatch ផ្លាស់ប្ដូរពី `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (ឬ `Responses.create` សម្រាប់ sync). ការប្រើផ្លូវចាស់មិនមានប្រសិទ្ធភាពដោយស្ងៀមស្ងាត់ទេ — mock នឹងមិនស្ទាក់ចាប់ឡើយ ហើយតេស្តនឹងហៅ API ពិត ឬបរាជ័យ។
12. **`input` មិន `messages`**: មុខងារ Mock ត្រូវអាន `kwargs.get("input")` មិនមែន `kwargs.get("messages")`ទេ។ Responses API ប្រើ `input` សម្រាប់ប្រវត្តិសន្ទនា។
13. **ការដាក់ឈ្មោះ Env var**: Azure Identity SDK ប្រើ `AZURE_CLIENT_ID` (មិនមែន `AZURE_OPENAI_CLIENT_ID`) សម្រាប់ `ManagedIdentityCredential(client_id=...)`ទេ។ ប្ដូរឈ្មោះនៅក្នុងតេស្ត `.env` ឯកសារ ការកំណត់កម្មវិធី និង Bicep/infrastructure។
14. **`max_output_tokens` អប្បបរមាគឺ 16**: Azure OpenAI បដិសេធតម្លៃក្រោម 16 ដោយមាន `400 integer_below_min_value`. ប្រើ `50` សម្រាប់ការសាកល្បង smoke `1000`+ សម្រាប់បរិស្ថានផលិតកម្ម។ `max_tokens` ចាស់មិនមានកម្រិតអប្បបរមាបែបនេះទេ។
15. **`tenant_id` សម្រាប់ `AzureDeveloperCliCredential`**: នៅពេលធនធាន Azure OpenAI ស្ថិតនៅក្នុង tenant ផ្សេង អ្នក **ត្រូវតែ** បញ្ជូន `tenant_id` យ៉ាងច្បាស់ — `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`. បើមិនដូច្នោះទេ credential នឹងប្រើ tenant ខុសដោយស្ងៀមស្ងាត់ ហើយត្រឡប់ `401`.
16. **ការបង្ហាញកំហុសកំណត់អត្រាមានលក្ខណៈខុសគ្នានៅក្នុង streaming**: ជាមួយ Chat Completions កំហុស 429 ជាទូទៅរារាំង stream មិនឱ្យចាប់ផ្ដើម។ ជាមួយ Responses API streaming កំហុស 429 អាចកើតឡើង **នៅពាក់កណ្ដាល stream** — async iterator បង្កើត exception។ តែងតែដាក់រង្វិលជុំ streaming ក្នុង `try/except` ហើយបញ្ជូនបន្ទាត់ JSON កំហុស ដើម្បីឱ្យ frontend អាចដោះស្រាយវាបានយ៉ាងសមស្រប។
17. **ការដោះស្រាយកំហុស Streaming គឺចាំបាច់សម្រាប់ web app**: លំនាំ `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` មានសារៈសំខាន់ណាស់។ បើគ្មានវា SSE/JSONL stream នឹងដាច់ដោយស្ងៀមស្ងាត់ពេលមានកំហុសណាមួយនៅខាងម៉ាស៊ីនមេ ហើយ frontend នឹងជាប់រង់ចាំ។
18. **និយមន័យ tool ត្រូវប្រើទម្រង់រាបស្មើ**: Responses API រំពឹងថា `{"type": "function", "name": ..., "parameters": ...}` — មិនមែនជា nested របស់ Chat Completions `{"type": "function", "function": {"name": ..., "parameters": ...}}`ទេ។ នេះជាកំហុសផ្លាស់ប្ដូរដែលជួបញឹកញាប់បំផុតសម្រាប់កូដហៅ function។
19. **`pydantic_function_tool()` មិនឆបគ្នា**: helper `openai.pydantic_function_tool()` នៅតែបង្កើតទម្រង់ nested ចាស់។ កុំប្រើវាជាមួយ `responses.create()`។ កំណត់ schema របស់ tool ដោយដៃ ឬបម្លែងលទ្ធផលឱ្យរាបស្មើ។
20. **លទ្ធផលឧបករណ៍ប្រើ `function_call_output`មិនមែន `role: tool`**: បន្ទាប់ពីប្រតិបត្តិឧបករណ៍ សូមបន្ថែម `{"type": "function_call_output", "call_id": ..., "output": ...}` — មិនមែន `{"role": "tool", "tool_call_id": ..., "content": ...}`សម្រាប់សំណើឧបករណ៍របស់ assistant ប្រើ `messages.extend(response.output)` — មិនមែនជា dict ដែលសរសេរដោយដៃ `{"role": "assistant", "tool_calls": [...]}` dict។
21. **`strict: true` តម្រូវឱ្យ `required` + `additionalProperties: false`**: នៅពេលប្រើ `strict: true` លើឧបករណ៍មួយ លក្ខណៈសម្បត្តិទាំងអស់ត្រូវតែរាយក្នុង `required` អារេ ហើយ `additionalProperties` ត្រូវតែជា `false`។ ការខ្វះមួយក្នុងចំណោមទាំងពីរនឹងបង្កកំហុស 400។
22. **ID នៃការហៅមុខងារមានបុព្វបទជាក់លាក់**: នៅពេលផ្តល់ឧទាហរណ៍ few-shot `function_call` ធាតុនៅក្នុង `input`នោះ `id` វាលត្រូវតែចាប់ផ្តើមដោយ `fc_` ហើយវាល `call_id` ត្រូវតែចាប់ផ្តើមដោយ `call_` (ឧទាហរណ៍ `"id": "fc_example1", "call_id": "call_example1"`)។ ការប្រើ Chat Completions ចាស់ `call_` បុព្វបទសម្រាប់ `id` នឹងត្រូវបានបដិសេធ។
23. **GitHub Models មិនគាំទ្រ Responses API**: ប្រសិនបើកម្មវិធីមានផ្លូវកូដ GitHub Models (`base_url` ដែលចង្អុលទៅ `models.github.ai` ឬ `models.inference.ai.azure.com`)សូមលុបវាចោលទាំងស្រុង។ មិនមានផ្លូវសម្រាប់ធ្វើចំណាកស្រុកទេ — សូមប្តូរទៅ Azure OpenAI, OpenAI ឬ endpoint មូលដ្ឋានដែលឆបគ្នា។
24. **រចនាសម្ព័ន្ធតួ error របស់តម្រងមាតិកាបានផ្លាស់ប្តូរ**: កំហុស Chat Completions ប្រើ `error.body["innererror"]["content_filter_result"]` (ឯកវចនៈ)។ កំហុស Responses API ប្រើ `error.body["content_filters"][0]["content_filter_results"]` (ពហុវចនៈ នៅក្នុងអារេ)។ `innererror` key លែងមានទៀតហើយ។ កូដដែលចូលប្រើដោយផ្ទាល់ `innererror` នឹងបង្កកំហុស `KeyError` នៅពេលដំណើរការ — ចំណុចនេះងាយនឹងរំលងពេលធ្វើចំណាកស្រុក ព្រោះវាបង្ហាញឡើងតែនៅពេលតម្រងមាតិកាដំណើរការពិតប្រាកដប៉ុណ្ណោះ។ តែងតែប្រើ grep ដើម្បីស្វែងរក `innererror` ក្នុងអំឡុងពេលធ្វើចំណាកស្រុក។
25. **ការហៅ HTTP ដោយផ្ទាល់ត្រូវការកែ URL និង body ឡើងវិញ**: កម្មវិធីដែលហៅ Azure OpenAI REST ដោយផ្ទាល់ (តាមរយៈ `requests`, `httpx`, `aiohttp`) ដោយប្រើ `/openai/deployments/{name}/chat/completions?api-version=...` ត្រូវប្តូរទៅ `/openai/v1/responses`។ តួសំណើប្រើ `input` ជំនួសឱ្យ `messages`តម្រូវឱ្យមាន `max_output_tokens` និង `store`ហើយ `api-version` ប៉ារ៉ាម៉ែត្រ query ត្រូវបានដកចេញ។ អត្ថបទក្នុងតួការឆ្លើយតបស្ថិតនៅ `output[0].content[0].text` — **មិនមែន** `output_text`ដែលជាលក្ខណៈសម្បត្តិងាយស្រួលប្រើរបស់ SDK ហើយមិនមាននៅក្នុង JSON REST ដើមទេ។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->