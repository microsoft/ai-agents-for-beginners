# సమస్య పరిష్కారం, ప్రమాద పట్టిక & జాగ్రత్తలు

## 400 లోపాల సమస్య పరిష్కారం

| లోపం | పరిష్కారం |
|-------|-----|
| `missing_required_parameter: tools[0].name` | టూల్ నిర్వచనం పాత Chat Completions నెస్టెడ్ ఫార్మాట్‌ను ఉపయోగిస్తోంది | దీని నుంచి ఫ్లాట్ ఫార్మాట్‌కు మార్చండి `{"type": "function", "function": {"name": ...}}` దీనికి `{"type": "function", "name": ..., "parameters": ...}` — name, description, parameters పై స్థాయిలో ఉండాలి |
| `unknown_parameter: input[N].tool_calls` | బహుళ-మలుపుల టూల్ ఫలితాలు పాత Chat Completions ఫార్మాట్‌ను ఉపయోగిస్తున్నాయి | దీనిని భర్తీ చేయండి `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` దీనితో `response.output` items + `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` tool లేదు `required` array | ఉన్నప్పుడు `strict: true`అన్ని properties తప్పనిసరిగా ఇందులో జాబితా చేయాలి `required` మరియు `additionalProperties: false` తప్పనిసరిగా సెట్ చేయాలి |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` tool లేదు `additionalProperties: false` | జోడించండి `"additionalProperties": false` parameters object‌కు |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | Few-shot function_call IDకి తప్పు prefix ఉంది | Function call IDలు దీనితో ప్రారంభం కావాలి `fc_` (ఉదా., `fc_example1`), దీనితో కాదు `call_` |
| `missing_required_parameter: text.format.name` | జోడించండి `"name"` format dict‌కు key (ఉదా., `"name": "Output"`) |
| `invalid_type: text.format` | నిర్ధారించండి `text.format` ఇది dict అని, ఇందులో `type`, `name`, `strict`, `schema` keys ఉన్నాయని — string కాదని |
| `invalid input content type` | ఉపయోగించండి `input_text`/`output_text` Chatకు బదులుగా content types `text` |
| `invalid input content type` (image) | Image content ఇప్పటికీ దీనిని ఉపయోగిస్తోంది `"type": "image_url"` | దీనికి మార్చండి `"type": "input_image"` |
| `Expected object, got string` లో `image_url` | `image_url` ఇప్పటికీ నెస్టెడ్ object `{"url": "..."}` | సాధారణ string‌గా ఫ్లాట్ చేయండి: `"image_url": "https://..."` లేదా `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` కోసం `max_output_tokens` | కనిష్ఠం **16** Azure OpenAIలో. పరీక్షల కోసం 50+, ఉత్పత్తి వినియోగానికి 1000+ ఉపయోగించండి. |
| `429 Too Many Requests` స్ట్రీమింగ్ సమయంలో | రేట్ పరిమితి విధించబడింది. స్ట్రీమింగ్‌ను దీనిలో చుట్టండి `try/except`, ముందుభాగానికి error JSON పంపండి, backoff అమలు చేయండి/మళ్లీ ప్రయత్నించండి. |
| `KeyError: 'innererror'` content filter లోపం వచ్చినప్పుడు | Responses APIలో content filter error body నిర్మాణం మారింది | Chat Completions ఉపయోగించింది `error.body["innererror"]["content_filter_result"]`; Responses API ఉపయోగించేది `error.body["content_filters"][0]["content_filter_results"]` (బహువచన రూపంలో, array లోపల). అన్ని `innererror` యాక్సెస్‌లను తిరగరాయండి. |

---

## మైగ్రేషన్ ప్రమాద పట్టిక

| లక్షణం | సంభావ్య పొరపాటు | పరిష్కారం |
|---------|---------------|-----|
| ఖాళీ `output_text` / కత్తిరించబడిన ప్రతిస్పందన | `max_output_tokens` reasoning మోడళ్లకు చాలా తక్కువ | సెట్ చేయండి `max_output_tokens=1000` లేదా అంతకంటే ఎక్కువ — reasoning tokens కూడా పరిమితిలో లెక్కించబడతాయి |
| `400 invalid_type: text.format` | ఇలా పంపబడింది `response_format` string బదులుగా `text.format` dict | ఉపయోగించండి `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` లో `/openai/v1/responses` | తప్పు `base_url` — suffix లేదు `/openai/v1/` suffix | నిర్ధారించండి `base_url=f"{endpoint}/openai/v1/"` (చివరలో slash ఉన్న) |
| `401 Unauthorized` దీనికి మారిన తర్వాత `OpenAI()` | `api_key` సెట్ చేయలేదు లేదా token provider సరిగ్గా పంపలేదు | EntraID కోసం: `api_key=token_provider` (callable). API key కోసం: `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| మోడల్ తిరిగి ఇచ్చేది `deployment not found` | `model` param మీ Azure deployment పేరుతో సరిపోలడం లేదు | ఉపయోగించండి `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — ఇది deployment పేరు, మోడల్ పేరు కాదు |
| `json.loads(resp.output_text)` లోపం వస్తుంది `JSONDecodeError` | Schema అమలు కాలేదు లేదా మోడల్ strict JSONకు మద్దతు ఇవ్వదు | నిర్ధారించండి `"strict": True` schemaలో ఉందని, అలాగే మోడల్ structured outputకు మద్దతు ఇస్తుందని ధృవీకరించండి |
| స్ట్రీమింగ్‌లో ఇవి రావడం లేదు `delta` events | తప్పు event రకాన్ని తనిఖీ చేస్తున్నారు | దీనిపై ఫిల్టర్ చేయండి `event.type == "response.output_text.delta"`, Chatలోని దానిపై కాదు `chat.completion.chunk` |
| `400` మైగ్రేషన్ తర్వాత image inputపై లోపం | Image content type నవీకరించలేదు | మార్చండి `"type": "image_url"` → `"type": "input_image"` మరియు ఫ్లాట్ చేయండి `"image_url": {"url": "..."}` → `"image_url": "..."` (సాధారణ string) |
| టూల్ కాల్స్ అనంతంగా తిరుగుతున్నాయి | తదుపరి అభ్యర్థనలో టూల్ ఫలితం లేదు `input` | టూల్ అమలు చేసిన తర్వాత, ఒక `{"type": "function_call_output", "call_id": ..., "output": ...}` item‌ను `input` తదుపరి అభ్యర్థనలో చేర్చండి |
| `temperature` GPT-5 లేదా o-seriesతో లోపం | స్పష్టమైన `temperature` 1 కాకుండా వేరే విలువ | తొలగించండి `temperature` లేదా దీనికి సెట్ చేయండి `1` GPT-5 మరియు o-series మోడళ్ల కోసం (o1, o3-mini, o3, o4-mini) |
| `top_p` o-seriesతో లోపం | `top_p` మద్దతు లేదు | తొలగించండి `top_p` o-series మోడళ్లను లక్ష్యంగా చేసుకున్నప్పుడు |
| `max_completion_tokens` గుర్తించబడలేదు | Azure-నిర్దిష్ట parameter ఉపయోగిస్తున్నారు | భర్తీ చేయండి `max_completion_tokens` దీనితో `max_output_tokens`. o-series కోసం 4096+కు సెట్ చేయండి (reasoning tokens కూడా పరిమితిలో లెక్కించబడతాయి). |
| ఖాళీ/o-series నుంచి కత్తిరించబడిన అవుట్‌పుట్ | `max_output_tokens` చాలా తక్కువ | O-series అంతర్గతంగా reasoning tokens ఉపయోగిస్తుంది. సెట్ చేయండి `max_output_tokens=4096` లేదా అంతకంటే ఎక్కువ — 500–1000 కాదు. |
| `400 integer_below_min_value` కోసం `max_output_tokens` | విలువ 16 కంటే తక్కువ | Azure OpenAI అమలు చేసేది `max_output_tokens >= 16`. smoke tests కోసం 50+, production కోసం 1000+ ఉపయోగించండి. |
| `429 Too Many Requests` స్ట్రీమ్ మధ్యలో | Azure OpenAI రేట్ పరిమితి విధించింది | లోపాల నిర్వహణ లేకపోతే స్ట్రీమ్ మౌనంగా ఆగిపోతుంది. ఎల్లప్పుడూ దీనిని చుట్టండి `async for event in await coroutine:` లో `try/except` మరియు పంపండి `{"error": str(e)}` ముందుభాగానికి. |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | తప్పు tenant లేదా లాగిన్ కాలేదు | స్పష్టంగా పంపండి `tenant_id=os.getenv("AZURE_TENANT_ID")` స్థానికంగా అమలు చేయండి. `azd auth login --tenant <tenant-id>` స్థానికంగా. |
| `404 Not Found` GitHub Models ఉపయోగిస్తోంది (`models.github.ai`) | GitHub Models Responses APIకి మద్దతు ఇవ్వదు | GitHub Models కోడ్ మార్గాన్ని పూర్తిగా తొలగించండి. Azure OpenAI, OpenAI లేదా అనుకూల స్థానిక endpoint ఉపయోగించండి (ఉదా., Responses మద్దతు ఉన్న Ollama). |
| MAF `OpenAIChatCompletionClient` ఇప్పటికీ Chat Completions ఉపయోగిస్తోంది | 1.0.0+లో పాత MAF client ఉపయోగిస్తున్నారు | MAF 1.0.0+లో, `OpenAIChatClient` డిఫాల్ట్‌గా Responses APIని ఉపయోగిస్తుంది. భర్తీ చేయండి `OpenAIChatCompletionClient` దీనితో `OpenAIChatClient`. 1.0.0కు ముందటి సంస్కరణ కోసం, దీనికి అప్‌గ్రేడ్ చేయండి `agent-framework-openai>=1.0.0`. |
| LangChain agent ఖాళీ ఫలితం ఇస్తోంది లేదా tool callsతో విఫలమవుతోంది | `ChatOpenAI` Responses APIని ఉపయోగించడం లేదు | జోడించండి `use_responses_api=True` కు `ChatOpenAI(...)`. అలాగే మార్చండి `.content` → `.text` response messagesపై. |
| `KeyError: 'innererror'` content filter error handlerలో | Responses APIలో error body నిర్మాణం మారింది | తిరగరాయండి `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`. `innererror` wrapper తొలగించబడింది; content filter వివరాలు ఇప్పుడు పై-స్థాయి `content_filters` arrayలో `content_filter_results` (బహువచన రూపంలో) ప్రతి నమోదులో. |
| దీనికి ముడి HTTP కాల్ `/openai/deployments/.../chat/completions` 404ను తిరిగి ఇస్తుంది | పాత Chat Completions REST endpoint | URLను తిరగరాసి దీనికి మార్చండి `/openai/v1/responses`. అభ్యర్థన bodyని మార్చండి: `messages` → `input`, జోడించండి `max_output_tokens` + `store: false`, తొలగించండి `api-version` query param. response parsingను మార్చండి: `choices[0].message.content` → `output[0].content[0].text` (గమనిక: `output_text` SDK సౌలభ్య property; ముడి REST JSONలో ఉండదు). |

---

## జాగ్రత్తలు

1. సంభాషణ స్థితి కోసం మీరు ఇంతకు ముందు Chat Completions ఉపయోగించి ఉంటే, Responsesతో మీ స్థితిని స్పష్టంగా నిర్వహించండి.
2. దీనికి ప్రాధాన్యత ఇవ్వండి `max_output_tokens` పాత దానికంటే `max_tokens`.
3. దీనికి మైగ్రేట్ చేస్తున్నప్పుడు `gpt-5`నిర్ధారించండి `temperature` పేర్కొనలేదని లేదా దీనికి సెట్ చేశారని `1`.
4. Chatను భర్తీ చేయండి `content[].type: "text"` Responsesతో `content[].type: "input_text"` user/system ఇన్‌పుట్‌ల కోసం.
5. కోసం `text.format`సరైన dict అందించండి (ఉదా., `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`), సాధారణ string కాదు.
6. ఈ `seed` parameterకు Responsesలో మద్దతు లేదు; అభ్యర్థనల నుంచి తొలగించండి.
7. **Reasoning**: చేర్చండి `reasoning` అసలు కోడ్‌లో ఇది ఇప్పటికే ఉపయోగించినప్పుడే. లేని API కాల్స్‌కు `reasoning` జోడించవద్దు — reasoning కాని అనేక మోడళ్లు ఈ parameterకు మద్దతు ఇవ్వవు.
8. **`max_output_tokens` పరిమాణం**: reasoning మోడళ్ల కోసం (GPT-5-mini, GPT-5, o-series)ఉపయోగించండి `max_output_tokens=4096` లేదా అంతకంటే ఎక్కువ — 50–1000 కాదు. కనిపించే అవుట్‌పుట్‌ను రూపొందించే ముందు మోడల్ అంతర్గతంగా reasoning tokens ఉపయోగిస్తుంది; పరిమితి మరీ తక్కువైతే ప్రతిస్పందన కత్తిరించబడుతుంది లేదా ఖాళీగా వస్తుంది.
9. **O-series `max_completion_tokens`**: అసలు కోడ్‌లో ఉపయోగించినట్లయితే `max_completion_tokens` (o-series కోసం Azure-నిర్దిష్టమైనది)దీనితో భర్తీ చేయండి `max_output_tokens`. Responses API దీనిని అంగీకరించదు `max_completion_tokens`.
10. **O-series `reasoning_effort`**: అసలు కోడ్ ఉపయోగిస్తే `reasoning_effort` (low/medium/high)దీనికి మార్చండి `reasoning={"effort": "<value>"}` Responses API కాల్‌లో.
11. **O-series స్ట్రీమింగ్ ఆలస్యం**: అవుట్‌పుట్‌ను రూపొందించే ముందు O-series మోడళ్లు అంతర్గత reasoning చేస్తాయి. స్ట్రీమింగ్ చేస్తున్నప్పుడు, మొదటి `response.output_text.delta` event రావడానికి ఎక్కువ ఆలస్యం ఉంటుందని భావించండి. ఇది సాధారణమే — మోడల్ reasoning చేస్తోంది, నిలిచిపోలేదు.
9. **`_azure_ad_token_provider` ఇక లేదు**: `AsyncOpenAI` / `OpenAI` ఏదీ లేదు `_azure_ad_token_provider` attribute. ఈ attributeను యాక్సెస్ చేసే పరీక్షలు లేదా కోడ్ `AttributeError`తో విఫలమవుతాయి. Token provider‌ను ఇలా పంపుతారు `api_key` మరియు client objectపై పరిశీలించలేరు.
10. **Snapshot / golden files**: పరీక్షల సమూహం snapshot testing ఉపయోగిస్తే, **అన్ని** Chat Completions streaming ఆకృతులు ఉన్న snapshot ఫైళ్లను (`choices[0]`, `content_filter_results`, `function_call`వంటివి) కొత్త Responses ఆకృతికి నవీకరించాలి. ఇది సులభంగా మరిచిపోవచ్చు; దాంతో snapshot assertionలు విఫలమవుతాయి.
11. **Mock monkeypatch మార్గం**: monkeypatch లక్ష్యం దీని నుంచి మారుతుంది `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (లేదా `Responses.create` sync కోసం). పాత మార్గాన్ని ఉపయోగిస్తే ఏమీ జరగదు — mock అడ్డుకోదు; పరీక్షలు నిజమైన APIని ఉపయోగిస్తాయి లేదా విఫలమవుతాయి.
12. **`input` కాదు `messages`**: Mock ఫంక్షన్లు చదవాల్సింది `kwargs.get("input")` కాదు `kwargs.get("messages")`. Responses API ఉపయోగించేది `input` సంభాషణ చరిత్ర కోసం.
13. **Env var పేర్లు**: Azure Identity SDK ఉపయోగించేది `AZURE_CLIENT_ID` (కాదు `AZURE_OPENAI_CLIENT_ID`) కోసం `ManagedIdentityCredential(client_id=...)`. పరీక్షల్లో పేరు మార్చండి, `.env` ఫైళ్లలో, app settingsలో, Bicep/infraలో.
14. **`max_output_tokens` కనిష్ఠం 16**: 16 కంటే తక్కువ విలువలను Azure OpenAI తిరస్కరిస్తుంది; దీనితో `400 integer_below_min_value`. ఉపయోగించండి `50` smoke tests కోసం, `1000`production కోసం +. పాత `max_tokens` కు అలాంటి కనిష్ఠ పరిమితి లేదు.
15. **`tenant_id` కోసం `AzureDeveloperCliCredential`**: Azure OpenAI resource వేరే tenantలో ఉన్నప్పుడు, మీరు **తప్పనిసరిగా** పంపాలి `tenant_id` స్పష్టంగా — `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`. దీన్ని చేయకపోతే credential తప్పు tenantను మౌనంగా ఉపయోగించి, ఈ లోపాన్ని తిరిగి ఇస్తుంది `401`.
16. **స్ట్రీమింగ్‌లో రేట్ పరిమితులు భిన్నంగా కనిపిస్తాయి**: Chat Completionsలో, 429 సాధారణంగా స్ట్రీమ్ ప్రారంభం కాకుండా అడ్డుకుంటుంది. Responses API స్ట్రీమింగ్‌లో, 429 రావచ్చు **స్ట్రీమ్ మధ్యలో** — async iterator మినహాయింపును ఇస్తుంది. స్ట్రీమింగ్ లూప్‌ను ఎల్లప్పుడూ దీనిలో చుట్టండి `try/except` మరియు ముందుభాగం సులభంగా నిర్వహించగలిగేలా error JSON లైన్‌ను పంపండి.
17. **వెబ్ యాప్‌లకు స్ట్రీమింగ్ లోపాల నిర్వహణ తప్పనిసరి**: ఈ నమూనా `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` కీలకం. ఇది లేకపోతే, SSE/JSONL స్ట్రీమ్ ఏదైనా సర్వర్-వైపు లోపం వచ్చినప్పుడు మౌనంగా ఆగిపోతుంది; ముందుభాగం వేచి ఉండిపోతుంది.
18. **టూల్ నిర్వచనాలు ఫ్లాట్ ఫార్మాట్‌లో ఉండాలి**: Responses API ఆశించేది `{"type": "function", "name": ..., "parameters": ...}` — Chat Completions నెస్టెడ్ ఫార్మాట్ కాదు `{"type": "function", "function": {"name": ..., "parameters": ...}}`. function-calling కోడ్‌లో ఇది అత్యంత సాధారణ మైగ్రేషన్ లోపం.
19. **`pydantic_function_tool()` అనుకూలం కాదు**: ఈ `openai.pydantic_function_tool()` సహాయకం ఇప్పటికీ పాత నెస్టెడ్ ఫార్మాట్‌ను రూపొందిస్తుంది. దీన్ని ఉపయోగించవద్దు `responses.create()`. Tool schemaలను చేతితో నిర్వచించండి లేదా అవుట్‌పుట్‌ను ఫ్లాట్ చేయండి.
20. **టూల్ ఫలితాల కోసం ఉపయోగించేది `function_call_output`, అది కాదు `role: tool`**: టూల్‌ను అమలు చేసిన తర్వాత జోడించండి `{"type": "function_call_output", "call_id": ..., "output": ...}` — అది కాదు `{"role": "tool", "tool_call_id": ..., "content": ...}`అసిస్టెంట్ టూల్ అభ్యర్థన కోసం ఉపయోగించండి `messages.extend(response.output)` — మాన్యువల్ `{"role": "assistant", "tool_calls": [...]}` dict కాదు.
21. **`strict: true` అవసరం `required` + `additionalProperties: false`**: ఉపయోగించినప్పుడు `strict: true` ను టూల్‌పై, ప్రతి ప్రాపర్టీని `required` అర్రేలో జాబితా చేయాలి మరియు `additionalProperties` తప్పనిసరిగా ఉండాలి `false`. వీటిలో ఏదో ఒకటి లేకపోయినా 400 ఎర్రర్ వస్తుంది.
22. **ఫంక్షన్ కాల్ IDలకు నిర్దిష్ట ప్రిఫిక్స్‌లు ఉంటాయి**: ఫ్యూ-షాట్ `function_call` లో అంశాలను `input`ఆ `id` ఫీల్డ్ దీనితో ప్రారంభం కావాలి `fc_` మరియు `call_id` ఫీల్డ్ దీనితో ప్రారంభం కావాలి `call_` (ఉదా., `"id": "fc_example1", "call_id": "call_example1"`). పాత Chat Completions `call_` కోసం ప్రిఫిక్స్‌ను ఉపయోగిస్తే `id` తిరస్కరించబడుతుంది.
23. **GitHub Models Responses APIకి మద్దతు ఇవ్వదు**: యాప్‌లో GitHub Models కోడ్ మార్గం ఉంటే (`base_url` కు సూచించే `models.github.ai` లేదా `models.inference.ai.azure.com`)దాన్ని పూర్తిగా తీసివేయండి. మైగ్రేషన్ మార్గం లేదు — Azure OpenAI, OpenAI లేదా అనుకూలమైన స్థానిక ఎండ్‌పాయింట్‌కు మారండి.
24. **కంటెంట్ ఫిల్టర్ ఎర్రర్ బాడీ నిర్మాణం మారింది**: Chat Completions ఎర్రర్‌లు ఉపయోగించినది `error.body["innererror"]["content_filter_result"]` (ఏకవచన రూపం). Responses API ఎర్రర్‌లు ఉపయోగించేది `error.body["content_filters"][0]["content_filter_results"]` (బహువచన రూపం, అర్రే లోపల). ఆ `innererror` కీ ఇక లేదు. దీన్ని నేరుగా యాక్సెస్ చేసే కోడ్ `innererror` విసురుతుంది `KeyError` రన్‌టైమ్‌లో — మైగ్రేషన్ సమయంలో ఇది సులభంగా గుర్తించకుండా పోవచ్చు, ఎందుకంటే కంటెంట్ ఫిల్టర్ నిజంగా ట్రిగర్ అయినప్పుడే ఇది బయటపడుతుంది. మైగ్రేషన్ సమయంలో ఎల్లప్పుడూ grep చేయండి `innererror` మైగ్రేషన్ సమయంలో.
25. **Raw HTTP కాల్‌లకు URL + బాడీని తిరిగి రాయాలి**: Azure OpenAI REST‌ను నేరుగా పిలిచే యాప్‌లు (ద్వారా `requests`, `httpx`, `aiohttp`) ఉపయోగించి `/openai/deployments/{name}/chat/completions?api-version=...` కు మారాలి `/openai/v1/responses`అభ్యర్థన బాడీ `input` కు బదులుగా `messages`అవసరం `max_output_tokens` మరియు `store`, మరియు దాని `api-version` query param తొలగించబడుతుంది. ప్రతిస్పందన బాడీ టెక్స్ట్ `output[0].content[0].text` — **కాదు** `output_text`, ఇది raw REST JSONలో లేని SDK సౌలభ్య ప్రాపర్టీ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->