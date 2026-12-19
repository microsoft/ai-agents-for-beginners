# ട്രബിൾഷൂട്ടിംഗ്, അപകടസാധ്യതാ പട്ടിക, ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ

## 400 പിശകുകൾ പരിഹരിക്കൽ

| പിശക് | പരിഹാരം |
|-------|-----|
| `missing_required_parameter: tools[0].name` | ടൂൾ നിർവചനത്തിൽ പഴയ Chat Completions നെസ്റ്റഡ് ഫോർമാറ്റാണ് ഉപയോഗിക്കുന്നത് | ഇതിൽ നിന്ന് ഫ്ലാറ്റ് ഫോർമാറ്റിലേക്ക് മാറ്റുക `{"type": "function", "function": {"name": ...}}` ഇതിലേക്ക് `{"type": "function", "name": ..., "parameters": ...}` — name, description, parameters എന്നിവ top level-ൽ നൽകുക |
| `unknown_parameter: input[N].tool_calls` | ഒന്നിലധികം ടേണുകളിലെ ടൂൾ ഫലങ്ങൾ പഴയ Chat Completions ഫോർമാറ്റിലാണ് | മാറ്റിസ്ഥാപിക്കുക `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` ഇതിന് പകരം `response.output` items + `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` tool ഇല്ല `required` array | എപ്പോൾ `strict: true`ആകുമ്പോൾ, എല്ലാ properties-ഉം ഇതിൽ പട്ടികപ്പെടുത്തിയിരിക്കണം `required` കൂടാതെ `additionalProperties: false` സജ്ജമാക്കിയിരിക്കണം |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` tool ഇല്ല `additionalProperties: false` | ചേർക്കുക `"additionalProperties": false` parameters object-ലേക്ക് |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | ഫ്യൂ-ഷോട്ട് function_call ID-യുടെ prefix തെറ്റാണ് | ഫംഗ്ഷൻ കോൾ ID-കൾ തുടങ്ങേണ്ടത് `fc_` (ഉദാ., `fc_example1`)ആയിട്ടാണ്, `call_` |
| `missing_required_parameter: text.format.name` | ചേർക്കുക `"name"` format dict-ലേക്ക് key (ഉദാ., `"name": "Output"`) |
| `invalid_type: text.format` | ഉറപ്പാക്കുക `text.format` ഒരു dict ആണെന്നും ഇതിൽ `type`, `name`, `strict`, `schema` keys ഉണ്ടെന്നും — string അല്ലെന്നും |
| `invalid input content type` | ഉപയോഗിക്കുക `input_text`/`output_text` Chat-ന് പകരം content types `text` |
| `invalid input content type` (ഇമേജ്) | ഇമേജ് ഉള്ളടക്കം ഇപ്പോഴും ഉപയോഗിക്കുന്നത് `"type": "image_url"` | ഇതിലേക്ക് മാറ്റുക `"type": "input_image"` |
| `Expected object, got string` ഇതിൽ `image_url` | `image_url` ഇപ്പോഴും നെസ്റ്റഡ് object ആണ് `{"url": "..."}` | സാധാരണ string ആക്കി മാറ്റുക: `"image_url": "https://..."` അല്ലെങ്കിൽ `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` ഇതിനായി `max_output_tokens` | ഏറ്റവും കുറഞ്ഞത് **16** Azure OpenAI-യിൽ. ടെസ്റ്റുകൾക്ക് 50+, പ്രൊഡക്ഷന് 1000+ ഉപയോഗിക്കുക. |
| `429 Too Many Requests` സ്ട്രീമിംഗ് നടക്കുമ്പോൾ | നിരക്ക് പരിധി കവിഞ്ഞു. സ്ട്രീമിംഗ് ഇതിൽ പൊതിയുക `try/except`, ഫ്രണ്ട്എൻഡിലേക്ക് പിശക് JSON നൽകുക, വീണ്ടും ശ്രമിക്കുന്നതിന് ഇടവേള നടപ്പാക്കുക/വീണ്ടും ശ്രമിക്കുക. |
| `KeyError: 'innererror'` content filter പിശകുണ്ടാകുമ്പോൾ | Responses API-യിൽ content filter പിശക് ബോഡിയുടെ ഘടന മാറി | Chat Completions ഉപയോഗിച്ചത് `error.body["innererror"]["content_filter_result"]`; Responses API ഉപയോഗിക്കുന്നത് `error.body["content_filters"][0]["content_filter_results"]` (ബഹുവചന രൂപത്തിൽ, ഒരു array-ക്കുള്ളിൽ). എല്ലാ `innererror` ആക്സസ് പുനഃരചിക്കുക. |

---

## മൈഗ്രേഷൻ അപകടസാധ്യതാ പട്ടിക

| ലക്ഷണം | സാധ്യതയുള്ള പിഴവ് | പരിഹാരം |
|---------|---------------|-----|
| ശൂന്യമായ `output_text` / മുറിഞ്ഞ പ്രതികരണം | `max_output_tokens` reasoning മോഡലുകൾക്കുള്ള പരിധി വളരെ കുറവാണ് | സജ്ജമാക്കുക `max_output_tokens=1000` അല്ലെങ്കിൽ അതിൽ കൂടുതൽ — reasoning ടോക്കണുകളും പരിധിയിൽപ്പെടും |
| `400 invalid_type: text.format` | നൽകിയത് `response_format` string ആണ്, `text.format` dict അല്ല | ഉപയോഗിക്കുക `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` ഇതിൽ `/openai/v1/responses` | തെറ്റായ `base_url` — ഇതിന്റെ `/openai/v1/` suffix കാണാനില്ല | ഉറപ്പാക്കുക `base_url=f"{endpoint}/openai/v1/"` (അവസാനത്തിൽ slash ഉള്ളത്) |
| `401 Unauthorized` ഇതിലേക്ക് മാറിയതിന് ശേഷം `OpenAI()` | `api_key` സജ്ജമാക്കിയിട്ടില്ല, അല്ലെങ്കിൽ token provider ശരിയായി നൽകിയിട്ടില്ല | EntraID-യ്ക്ക്: `api_key=token_provider` (വിളിക്കാവുന്ന ഫംഗ്ഷൻ). API key-യ്ക്ക്: `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| മോഡൽ നൽകുന്നത് `deployment not found` | `model` param നിങ്ങളുടെ Azure deployment പേരുമായി പൊരുത്തപ്പെടുന്നില്ല | ഉപയോഗിക്കുക `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — ഇത് deployment പേരാണ്, മോഡൽ പേരല്ല |
| `json.loads(resp.output_text)` ഉയർത്തുന്നു `JSONDecodeError` | Schema പ്രാബല്യത്തിലാക്കിയിട്ടില്ല, അല്ലെങ്കിൽ മോഡൽ strict JSON പിന്തുണയ്ക്കുന്നില്ല | ഉറപ്പാക്കുക `"strict": True` schema-യിൽ ഉണ്ടെന്നും, മോഡൽ structured output പിന്തുണയ്ക്കുന്നുണ്ടെന്നും പരിശോധിക്കുക |
| സ്ട്രീമിംഗിൽ ഒന്നും ലഭിക്കുന്നില്ല `delta` events | തെറ്റായ event type പരിശോധിക്കുന്നു | ഇതിൽ filter ചെയ്യുക `event.type == "response.output_text.delta"`, Chat-ന്റെ ഇതിൽ അല്ല `chat.completion.chunk` |
| `400` മൈഗ്രേഷനുശേഷം ഇമേജ് ഇൻപുട്ടിൽ പിശക് | ഇമേജ് content type അപ്ഡേറ്റ് ചെയ്തിട്ടില്ല | മാറ്റുക `"type": "image_url"` → `"type": "input_image"` കൂടാതെ ഫ്ലാറ്റ് ആക്കുക `"image_url": {"url": "..."}` → `"image_url": "..."` (സാധാരണ string) |
| ടൂൾ കോളുകൾ അനന്തമായി ആവർത്തിക്കുന്നു | തുടർന്നുള്ള അഭ്യർത്ഥനയിൽ ടൂൾ ഫലം ഇല്ല `input` | ഒരു ടൂൾ പ്രവർത്തിപ്പിച്ച ശേഷം, ചേർക്കുക `{"type": "function_call_output", "call_id": ..., "output": ...}` ഇനം `input` അടുത്ത അഭ്യർത്ഥനയിലെ ഇതിലേക്ക് |
| `temperature` GPT-5 അല്ലെങ്കിൽ o-series-ൽ പിശക് | വ്യക്തമായ `temperature` 1-ൽ നിന്ന് വ്യത്യസ്തമായ മൂല്യം | നീക്കം ചെയ്യുക `temperature` അല്ലെങ്കിൽ ഇതായി സജ്ജമാക്കുക `1` GPT-5, o-series മോഡലുകൾക്കായി (o1, o3-mini, o3, o4-mini) |
| `top_p` o-series-ൽ പിശക് | `top_p` പിന്തുണയ്ക്കുന്നില്ല | നീക്കം ചെയ്യുക `top_p` o-series മോഡലുകൾ ഉപയോഗിക്കുമ്പോൾ |
| `max_completion_tokens` തിരിച്ചറിയുന്നില്ല | Azure-നിർദ്ദിഷ്ട parameter ഉപയോഗിക്കുന്നു | മാറ്റിസ്ഥാപിക്കുക `max_completion_tokens` ഇതിന് പകരം `max_output_tokens`. o-series-ന് 4096+ ആയി സജ്ജമാക്കുക (reasoning ടോക്കണുകളും പരിധിയിൽപ്പെടും). |
| ശൂന്യമായ/o-series-ൽ നിന്നുള്ള മുറിഞ്ഞ ഔട്ട്പുട്ട് | `max_output_tokens` വളരെ കുറവാണ് | O-series ആന്തരികമായി reasoning ടോക്കണുകൾ ഉപയോഗിക്കുന്നു. സജ്ജമാക്കുക `max_output_tokens=4096` അല്ലെങ്കിൽ അതിൽ കൂടുതൽ — 500–1000 അല്ല. |
| `400 integer_below_min_value` ഇതിനായി `max_output_tokens` | 16-ൽ താഴെയുള്ള മൂല്യം | Azure OpenAI പ്രാബല്യത്തിലാക്കുന്നത് `max_output_tokens >= 16`. smoke test-ുകൾക്ക് 50+, പ്രൊഡക്ഷന് 1000+ ഉപയോഗിക്കുക. |
| `429 Too Many Requests` സ്ട്രീമിനിടയിൽ | Azure OpenAI നിരക്ക് പരിധി ഏർപ്പെടുത്തി | പിശക് കൈകാര്യം ചെയ്യാതെ സ്ട്രീം നിശ്ശബ്ദമായി നിലയ്ക്കും. എല്ലായ്പ്പോഴും പൊതിയുക `async for event in await coroutine:` ഇതിൽ `try/except` മാറ്റി നൽകുക `{"error": str(e)}` ഫ്രണ്ട്എൻഡിലേക്ക്. |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | തെറ്റായ tenant അല്ലെങ്കിൽ ലോഗിൻ ചെയ്തിട്ടില്ല | നൽകുക `tenant_id=os.getenv("AZURE_TENANT_ID")` വ്യക്തമായി. പ്രവർത്തിപ്പിക്കുക `azd auth login --tenant <tenant-id>` പ്രാദേശികമായി. |
| `404 Not Found` GitHub Models ഉപയോഗിക്കുമ്പോൾ (`models.github.ai`) | GitHub Models Responses API പിന്തുണയ്ക്കുന്നില്ല | GitHub Models കോഡ് പാത പൂർണമായും നീക്കം ചെയ്യുക. Azure OpenAI, OpenAI, അല്ലെങ്കിൽ അനുയോജ്യമായ പ്രാദേശിക endpoint ഉപയോഗിക്കുക (ഉദാ., Responses പിന്തുണയുള്ള Ollama). |
| MAF `OpenAIChatCompletionClient` ഇപ്പോഴും Chat Completions ഉപയോഗിക്കുന്നു | 1.0.0+-ൽ പഴയ MAF client ഉപയോഗിക്കുന്നു | MAF 1.0.0+-ൽ, `OpenAIChatClient` സ്വതവേ Responses API ഉപയോഗിക്കുന്നു. മാറ്റിസ്ഥാപിക്കുക `OpenAIChatCompletionClient` ഇതിന് പകരം `OpenAIChatClient`. 1.0.0-ന് മുമ്പുള്ള പതിപ്പാണെങ്കിൽ, ഇതിലേക്ക് അപ്ഗ്രേഡ് ചെയ്യുക `agent-framework-openai>=1.0.0`. |
| LangChain agent ശൂന്യമായി മടങ്ങുന്നു അല്ലെങ്കിൽ tool call-ുകളിൽ പരാജയപ്പെടുന്നു | `ChatOpenAI` Responses API ഉപയോഗിക്കുന്നില്ല | ചേർക്കുക `use_responses_api=True` ഇതിലേക്ക് `ChatOpenAI(...)`. കൂടാതെ മാറ്റുക `.content` → `.text` response സന്ദേശങ്ങളിൽ. |
| `KeyError: 'innererror'` content filter പിശക് കൈകാര്യം ചെയ്യുന്നിടത്ത് | Responses API-യിൽ പിശക് ബോഡിയുടെ ഘടന മാറി | പുനഃരചിക്കുക `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`. `innererror` wrapper ഇല്ലാതായി; content filter വിശദാംശങ്ങൾ ഇപ്പോൾ top-level `content_filters` array-ൽ `content_filter_results` (ബഹുവചന രൂപത്തിൽ) ഓരോ എൻട്രിക്കുള്ളിലും. |
| Raw HTTP കോൾ `/openai/deployments/.../chat/completions` 404 നൽകുന്നു | പഴയ Chat Completions REST endpoint | URL ഇതിലേക്ക് പുനഃരചിക്കുക `/openai/v1/responses`. അഭ്യർത്ഥന ബോഡി മാറ്റുക: `messages` → `input`, ചേർക്കുക `max_output_tokens` + `store: false`, നീക്കം ചെയ്യുക `api-version` query param. പ്രതികരണത്തിന്റെ parsing മാറ്റുക: `choices[0].message.content` → `output[0].content[0].text` (കുറിപ്പ്: `output_text` ഒരു SDK സൗകര്യപ്രദമായ property ആണ്, raw REST JSON-ൽ ഇല്ല). |

---

## ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ

1. സംഭാഷണ നിലയ്ക്കായി മുമ്പ് Chat Completions ഉപയോഗിച്ചിരുന്നെങ്കിൽ, Responses ഉപയോഗിച്ച് നിങ്ങളുടെ നില വ്യക്തമായി കൈകാര്യം ചെയ്യുക.
2. ഇതിന് മുൻഗണന നൽകുക `max_output_tokens` പഴയതിനെക്കാൾ `max_tokens`.
3. ഇതിലേക്ക് മൈഗ്രേറ്റ് ചെയ്യുമ്പോൾ `gpt-5`ഉറപ്പാക്കുക `temperature` നൽകിയിട്ടില്ല അല്ലെങ്കിൽ ഇതായി സജ്ജമാക്കിയിട്ടുണ്ടെന്ന് `1`.
4. Chat മാറ്റുക `content[].type: "text"` Responses-ലേക്ക് `content[].type: "input_text"` user/system ഇൻപുട്ടുകൾക്കായി.
5. ഇതിനായി `text.format`ശരിയായ dict നൽകുക (ഉദാ., `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`), സാധാരണ string അല്ല.
6. ഇത് `seed` parameter Responses-ൽ പിന്തുണയ്ക്കുന്നില്ല; അഭ്യർത്ഥനകളിൽ നിന്ന് നീക്കം ചെയ്യുക.
7. **Reasoning**: ഉൾപ്പെടുത്തുക `reasoning` യഥാർത്ഥ കോഡിൽ ഇത് ഇതിനകം ഉപയോഗിച്ചിരുന്നെങ്കിൽ മാത്രം. ഇല്ലാതിരുന്ന API കോളുകളിലേക്ക് `reasoning` ചേർക്കരുത് — reasoning പിന്തുണയ്ക്കാത്ത നിരവധി മോഡലുകൾ ഈ parameter പിന്തുണയ്ക്കുന്നില്ല.
8. **`max_output_tokens` വലുപ്പം നിശ്ചയിക്കൽ**: reasoning മോഡലുകൾക്ക് (GPT-5-mini, GPT-5, o-series)ഉപയോഗിക്കുക `max_output_tokens=4096` അല്ലെങ്കിൽ അതിൽ കൂടുതൽ — 50–1000 അല്ല. ദൃശ്യമായ ഔട്ട്പുട്ട് സൃഷ്ടിക്കുന്നതിന് മുമ്പ് മോഡൽ ആന്തരികമായി reasoning ടോക്കണുകൾ ഉപയോഗിക്കുന്നു; പരിധി വളരെ കുറവായാൽ പ്രതികരണങ്ങൾ മുറിയുകയോ ശൂന്യമാകുകയോ ചെയ്യും.
9. **O-series `max_completion_tokens`**: യഥാർത്ഥ കോഡ് ഉപയോഗിച്ചിരുന്നെങ്കിൽ `max_completion_tokens` (o-series-നുള്ള Azure-നിർദ്ദിഷ്ടത്)ഇതിനു പകരം ഉപയോഗിക്കുക `max_output_tokens`. Responses API ഇത് സ്വീകരിക്കുന്നില്ല `max_completion_tokens`.
10. **O-series `reasoning_effort`**: യഥാർത്ഥ കോഡ് ഉപയോഗിക്കുന്നുവെങ്കിൽ `reasoning_effort` (low/medium/high), ഇതിലേക്ക് മാറ്റുക `reasoning={"effort": "<value>"}` Responses API കോളിൽ.
11. **O-series സ്ട്രീമിംഗ് വൈകൽ**: ഔട്ട്പുട്ട് സൃഷ്ടിക്കുന്നതിന് മുമ്പ് O-series മോഡലുകൾ ആന്തരിക reasoning നടത്തുന്നു. സ്ട്രീമിംഗ് ചെയ്യുമ്പോൾ, ആദ്യത്തേതിന് മുമ്പ് കൂടുതൽ സമയം വൈകുമെന്ന് പ്രതീക്ഷിക്കുക `response.output_text.delta` event. ഇത് സാധാരണമാണ് — മോഡൽ reasoning നടത്തുകയാണ്, പ്രതികരിക്കാതിരിക്കുന്നതല്ല.
9. **`_azure_ad_token_provider` ഇല്ലാതായി**: `AsyncOpenAI` / `OpenAI` ഇതിന് ഇല്ല `_azure_ad_token_provider` attribute. ഈ attribute ആക്സസ് ചെയ്യുന്ന ടെസ്റ്റുകളോ കോഡോ ഇതോടെ പരാജയപ്പെടും `AttributeError`. token provider നൽകുന്നത് `api_key` ആണ്; client object-ൽ നിന്ന് ഇത് പരിശോധിക്കാനാകില്ല.
10. **Snapshot / golden ഫയലുകൾ**: ടെസ്റ്റ് സ്യൂട്ട് snapshot testing ഉപയോഗിക്കുന്നുവെങ്കിൽ, **എല്ലാ** Chat Completions streaming ഘടനയുള്ള snapshot ഫയലുകളും (`choices[0]`, `content_filter_results`, `function_call`മുതലായവ) പുതിയ Responses ഘടനയിലേക്ക് അപ്ഡേറ്റ് ചെയ്യണം. ഇത് ശ്രദ്ധയിൽപ്പെടാതെ പോകാനും snapshot assertion പരാജയങ്ങൾക്ക് കാരണമാകാനും എളുപ്പമാണ്.
11. **Mock monkeypatch പാത**: monkeypatch ലക്ഷ്യം മാറുന്നത് `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (അല്ലെങ്കിൽ `Responses.create` sync-നുള്ള)എന്നാണ്. പഴയ പാത ഉപയോഗിച്ചാൽ നിശ്ശബ്ദമായി ഒന്നും സംഭവിക്കില്ല — mock ഇടപെടില്ല; ടെസ്റ്റുകൾ യഥാർത്ഥ API-യെ വിളിക്കുകയോ പരാജയപ്പെടുകയോ ചെയ്യും.
12. **`input` അല്ല `messages`**: Mock ഫംഗ്ഷനുകൾ വായിക്കേണ്ടത് `kwargs.get("input")` അല്ല `kwargs.get("messages")`. Responses API സംഭാഷണ ചരിത്രത്തിനായി ഉപയോഗിക്കുന്നത് `input` ആണ്.
13. **Env var പേരിടൽ**: Azure Identity SDK ഉപയോഗിക്കുന്നത് `AZURE_CLIENT_ID` (അല്ല `AZURE_OPENAI_CLIENT_ID`) ഇതിനായി `ManagedIdentityCredential(client_id=...)`. ടെസ്റ്റുകൾ, `.env` ഫയലുകൾ, ആപ്പ് ക്രമീകരണങ്ങൾ, Bicep/ഇൻഫ്രാസ്ട്രക്ചർ എന്നിവയിൽ പേര് മാറ്റുക.
14. **`max_output_tokens` ഏറ്റവും കുറഞ്ഞത് 16 ആണ്**: Azure OpenAI 16-ൽ താഴെയുള്ള മൂല്യങ്ങൾ നൽകുമ്പോൾ `400 integer_below_min_value`ഉപയോഗിച്ച് നിരസിക്കുന്നു. ഉപയോഗിക്കുക `50` smoke test-ുകൾക്ക് `1000`+, പ്രൊഡക്ഷന്. പഴയ `max_tokens` ഇത്തരമൊരു കുറഞ്ഞ പരിധി ഉണ്ടായിരുന്നില്ല.
15. **`tenant_id` ഇതിനായി `AzureDeveloperCliCredential`**: Azure OpenAI resource മറ്റൊരു tenant-ലായിരിക്കുമ്പോൾ, നിങ്ങൾ **നിർബന്ധമായും** നൽകണം `tenant_id` വ്യക്തമായി — `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`. ഇത് നൽകാത്തപക്ഷം, credential നിശ്ശബ്ദമായി തെറ്റായ tenant ഉപയോഗിക്കുകയും നൽകുകയും ചെയ്യും `401`.
16. **സ്ട്രീമിംഗിൽ നിരക്ക് പരിധികൾ വ്യത്യസ്തമായി പ്രകടമാകുന്നു**: Chat Completions-ൽ, 429 സാധാരണയായി സ്ട്രീം ആരംഭിക്കുന്നത് തടയും. Responses API സ്ട്രീമിംഗിൽ, 429 സംഭവിക്കാം **സ്ട്രീമിനിടയിൽ** — async iterator ഒരു exception ഉയർത്തും. സ്ട്രീമിംഗ് ലൂപ്പ് എല്ലായ്പ്പോഴും പൊതിയുക `try/except` കൂടാതെ ഫ്രണ്ട്എൻഡിന് സുഗമമായി കൈകാര്യം ചെയ്യാൻ കഴിയുന്ന തരത്തിൽ പിശക് JSON വരി നൽകുക.
17. **വെബ് ആപ്പുകൾക്ക് സ്ട്രീമിംഗ് പിശക് കൈകാര്യം ചെയ്യൽ നിർബന്ധമാണ്**: ഈ പാറ്റേൺ `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` നിർണായകമാണ്. ഇത് ഇല്ലെങ്കിൽ, SSE/JSONL സ്ട്രീം സെർവർ ഭാഗത്തെ ഏത് പിശകിലും നിശ്ശബ്ദമായി നിലയ്ക്കുകയും ഫ്രണ്ട്എൻഡ് കാത്തുനിൽക്കുകയും ചെയ്യും.
18. **ടൂൾ നിർവചനങ്ങൾ ഫ്ലാറ്റ് ഫോർമാറ്റിലായിരിക്കണം**: Responses API പ്രതീക്ഷിക്കുന്നത് `{"type": "function", "name": ..., "parameters": ...}` — Chat Completions-ലെ നെസ്റ്റഡ് `{"type": "function", "function": {"name": ..., "parameters": ...}}`ഫോർമാറ്റല്ല. function-calling കോഡിലെ ഏറ്റവും സാധാരണമായ മൈഗ്രേഷൻ പിശകാണിത്.
19. **`pydantic_function_tool()` പൊരുത്തപ്പെടുന്നില്ല**: ഈ `openai.pydantic_function_tool()` helper ഇപ്പോഴും പഴയ നെസ്റ്റഡ് ഫോർമാറ്റാണ് സൃഷ്ടിക്കുന്നത്. ഇത് `responses.create()`യോടൊപ്പം ഉപയോഗിക്കരുത്. ടൂൾ schema-കൾ സ്വയം നിർവചിക്കുകയോ ഔട്ട്പുട്ട് ഫ്ലാറ്റ് ആക്കുകയോ ചെയ്യുക.
20. **ടൂൾ ഫലങ്ങൾ ഉപയോഗിക്കുന്നത് `function_call_output`അല്ല, `role: tool`**: ഒരു ടൂൾ എക്സിക്യൂട്ട് ചെയ്ത ശേഷം ചേർക്കുക `{"type": "function_call_output", "call_id": ..., "output": ...}` — അല്ല `{"role": "tool", "tool_call_id": ..., "content": ...}`. അസിസ്റ്റന്റിന്റെ ടൂൾ അഭ്യർത്ഥനയ്ക്കായി ഉപയോഗിക്കുക `messages.extend(response.output)` — കൈകൊണ്ട് സൃഷ്ടിച്ച `{"role": "assistant", "tool_calls": [...]}` dict.
21. **`strict: true` ആവശ്യപ്പെടുന്നു `required` + `additionalProperties: false`**: ഉപയോഗിക്കുമ്പോൾ `strict: true` ഒരു ടൂളിൽ, എല്ലാ പ്രോപ്പർട്ടികളും `required` അറേയിലും `additionalProperties` ആയിരിക്കണം `false`. രണ്ടിലൊന്ന് ഇല്ലെങ്കിലും 400 പിശക് ഉണ്ടാകും.
22. **ഫംഗ്ഷൻ കോൾ ഐഡികൾക്ക് പ്രത്യേക പ്രിഫിക്സുകളുണ്ട്**: few-shot ഇനങ്ങൾ നൽകുമ്പോൾ `function_call` ഇനങ്ങൾ `input`ലെ `id` ഫീൽഡ് തുടങ്ങേണ്ടത് `fc_` കൂടാതെ `call_id` ഫീൽഡ് തുടങ്ങേണ്ടത് `call_` (ഉദാ., `"id": "fc_example1", "call_id": "call_example1"`). പഴയ Chat Completions `call_` പ്രിഫിക്സ് ഉപയോഗിക്കുന്നത് `id` നിരസിക്കപ്പെടും.
23. **GitHub Models, Responses API-യെ പിന്തുണയ്ക്കുന്നില്ല**: ആപ്പിന് GitHub Models-നായി ഒരു കോഡ് പാതയുണ്ടെങ്കിൽ (`base_url` ലേക്ക് ചൂണ്ടിക്കാണിക്കുന്ന `models.github.ai` അല്ലെങ്കിൽ `models.inference.ai.azure.com`), അത് പൂർണമായും നീക്കം ചെയ്യുക. മൈഗ്രേഷൻ ചെയ്യാനുള്ള വഴിയില്ല — Azure OpenAI, OpenAI, അല്ലെങ്കിൽ അനുയോജ്യമായ ഒരു ലോക്കൽ എൻഡ്‌പോയിന്റിലേക്ക് മാറുക.
24. **ഉള്ളടക്ക ഫിൽട്ടർ പിശക് ബോഡിയുടെ ഘടന മാറി**: Chat Completions പിശകുകളിൽ ഉപയോഗിച്ചിരുന്നത് `error.body["innererror"]["content_filter_result"]` (ഏകവചനം)Responses API പിശകുകൾ ഉപയോഗിക്കുന്നത് `error.body["content_filters"][0]["content_filter_results"]` (ബഹുവചനം, ഒരു അറേയ്ക്കുള്ളിൽ). `innererror` കീ ഇനി നിലവിലില്ല. നേരിട്ട് ആക്സസ് ചെയ്യുന്ന കോഡ് `innererror` ഉയർത്തും `KeyError` റൺടൈമിൽ — മൈഗ്രേഷൻ സമയത്ത് ഇത് ശ്രദ്ധയിൽപ്പെടാതെ പോകാൻ എളുപ്പമാണ്; ഉള്ളടക്ക ഫിൽട്ടർ യഥാർത്ഥത്തിൽ പ്രവർത്തനക്ഷമമാകുമ്പോൾ മാത്രമാണ് ഇത് പ്രത്യക്ഷപ്പെടുന്നത്. മൈഗ്രേഷൻ സമയത്ത് ഇവയ്ക്കായി grep ഉപയോഗിച്ച് തിരയുക `innererror` മൈഗ്രേഷൻ സമയത്ത്.
25. **Raw HTTP കോളുകൾക്ക് URL + ബോഡി പുനരാഖ്യാനം ആവശ്യമാണ്**: Azure OpenAI REST-നെ നേരിട്ട് വിളിക്കുന്ന ആപ്പുകൾ (വഴി `requests`, `httpx`, `aiohttp`) ഉപയോഗിച്ച് `/openai/deployments/{name}/chat/completions?api-version=...` മാറണം `/openai/v1/responses`അഭ്യർത്ഥന ബോഡി ഉപയോഗിക്കുന്നത് `input` ന് പകരം `messages`ആവശ്യപ്പെടുന്നു `max_output_tokens` കൂടാതെ `store`ക്വറി പാരാമീറ്റർ ഒഴിവാക്കിയിരിക്കുന്നു. പ്രതികരണ ബോഡിയിലെ ടെക്സ്റ്റ് `api-version` ലാണ് `output[0].content[0].text` — **അല്ല** `output_text`ഇത് raw REST JSON-ൽ ഇല്ലാത്ത SDK-യുടെ സൗകര്യപ്രദമായ ഒരു പ്രോപ്പർട്ടിയാണ്.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->