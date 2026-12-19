# समस्यानिवारण, जोखीम तक्ता आणि लक्षात ठेवण्याच्या बाबी

## 400 त्रुटींचे समस्यानिवारण

| त्रुटी | दुरुस्ती |
|-------|-----|
| `missing_required_parameter: tools[0].name` | टूलची व्याख्या जुना Chat Completions नेस्टेड फॉरमॅट वापरते | यातून सपाट स्वरूपात बदला `{"type": "function", "function": {"name": ...}}` यामध्ये `{"type": "function", "name": ..., "parameters": ...}` — name, description, parameters हे वरच्या स्तरावर असतात |
| `unknown_parameter: input[N].tool_calls` | अनेक टप्प्यांचे टूल परिणाम जुना Chat Completions फॉरमॅट वापरतात | याऐवजी `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` वापरा `response.output` items आणि `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` tool गहाळ `required` array | जेव्हा `strict: true`तेव्हा सर्व properties `required` मध्ये सूचीबद्ध असणे `additionalProperties: false` आवश्यक आहे |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` tool गहाळ `additionalProperties: false` | याची भर घाला `"additionalProperties": false` parameters ऑब्जेक्टमध्ये |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | Few-shot function_call ID मध्ये चुकीचा prefix आहे | Function call IDs ची सुरुवात `fc_` (उदा., `fc_example1`)ने झाली पाहिजे, `call_` |
| `missing_required_parameter: text.format.name` | याची भर घाला `"name"` format dict मध्ये key (उदा., `"name": "Output"`) |
| `invalid_type: text.format` | खात्री करा की `text.format` हा dict आहे आणि त्यात `type`, `name`, `strict`, `schema` keys आहेत — string नाही |
| `invalid input content type` | वापरा `input_text`/`output_text` Chat ऐवजी content types `text` |
| `invalid input content type` (image) | प्रतिमेचा content अजूनही `"type": "image_url"` | यामध्ये बदला `"type": "input_image"` |
| `Expected object, got string` वरील `image_url` | `image_url` अजूनही नेस्टेड ऑब्जेक्ट आहे `{"url": "..."}` | साध्या string मध्ये बदला: `"image_url": "https://..."` किंवा `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` साठी `max_output_tokens` | किमान मूल्य **16** Azure OpenAI वर. चाचण्यांसाठी 50+, उत्पादनासाठी 1000+ वापरा. |
| `429 Too Many Requests` streaming दरम्यान | दरमर्यादा लागू झाली. streaming ला `try/except`मध्ये गुंडाळा, frontend ला error JSON द्या आणि backoff लागू करा/पुन्हा प्रयत्न करा. |
| `KeyError: 'innererror'` content filter त्रुटीवर | Responses API मध्ये content filter त्रुटीच्या body ची रचना बदलली | Chat Completions मध्ये वापरले `error.body["innererror"]["content_filter_result"]`; Responses API मध्ये वापरले जाते `error.body["content_filters"][0]["content_filter_results"]` (अनेकवचनी रूप, array मध्ये). सर्व `innererror` access पुन्हा लिहा. |

---

## मायग्रेशन जोखीम तक्ता

| लक्षण | संभाव्य चूक | दुरुस्ती |
|---------|---------------|-----|
| रिक्त `output_text` / छाटलेला प्रतिसाद | `max_output_tokens` reasoning मॉडेल्ससाठी खूप कमी | सेट करा `max_output_tokens=1000` किंवा अधिक — reasoning tokens मर्यादेत मोजले जातात |
| `400 invalid_type: text.format` | पाठवले `response_format` string ऐवजी `text.format` dict | वापरा `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` यावर `/openai/v1/responses` | चुकीचे `base_url` — suffix गहाळ `/openai/v1/` suffix | खात्री करा की `base_url=f"{endpoint}/openai/v1/"` (शेवटी slash असलेले) |
| `401 Unauthorized` यावर स्विच केल्यानंतर `OpenAI()` | `api_key` सेट केलेले नाही किंवा token provider योग्यरीत्या पास केलेला नाही | EntraID साठी: `api_key=token_provider` (callable). API key साठी: `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| मॉडेल परत करते `deployment not found` | `model` param तुमच्या Azure deployment name शी जुळत नाही | वापरा `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — हे deployment name आहे, model name नाही |
| `json.loads(resp.output_text)` त्रुटी देते `JSONDecodeError` | Schema लागू केलेला नाही किंवा मॉडेल strict JSON ला समर्थन देत नाही | खात्री करा की `"strict": True` हे schema मध्ये आहे आणि मॉडेल structured output ला समर्थन देते याची पडताळणी करा |
| Streaming मध्ये कोणतेही `delta` events मिळत नाहीत | चुकीचा event type तपासत आहात | यावर filter करा `event.type == "response.output_text.delta"`, Chat च्या `chat.completion.chunk` |
| `400` मायग्रेशननंतर image input वर त्रुटी | Image content type अपडेट केलेला नाही | बदला `"type": "image_url"` → `"type": "input_image"` आणि सपाट करा `"image_url": {"url": "..."}` → `"image_url": "..."` (साधी string) |
| Tool calls अनंत चक्रात फिरतात | पुढील विनंतीत tool result गहाळ `input` | टूल चालवल्यानंतर, एक `{"type": "function_call_output", "call_id": ..., "output": ...}` item `input` पुढील विनंतीत जोडा |
| `temperature` GPT-5 किंवा o-series मध्ये त्रुटी | स्पष्ट `temperature` 1 पेक्षा वेगळे मूल्य | काढून टाका `temperature` किंवा यावर सेट करा `1` GPT-5 आणि o-series मॉडेल्ससाठी (o1, o3-mini, o3, o4-mini) |
| `top_p` o-series मध्ये त्रुटी | `top_p` समर्थित नाही | काढून टाका `top_p` o-series मॉडेल्स वापरताना |
| `max_completion_tokens` ओळखले जात नाही | Azure-विशिष्ट parameter वापरत आहे | बदला `max_completion_tokens` याने `max_output_tokens`. o-series साठी 4096+ वर सेट करा (reasoning tokens मर्यादेत मोजले जातात). |
| रिक्त/o-series मधून छाटलेले output | `max_output_tokens` खूप कमी | O-series अंतर्गत reasoning tokens वापरते. सेट करा `max_output_tokens=4096` किंवा अधिक — 500–1000 नाही. |
| `400 integer_below_min_value` साठी `max_output_tokens` | मूल्य 16 पेक्षा कमी | Azure OpenAI लागू करते `max_output_tokens >= 16`. smoke चाचण्यांसाठी 50+, उत्पादनासाठी 1000+ वापरा. |
| `429 Too Many Requests` stream च्या मध्यावर | Azure OpenAI ने दरमर्यादा लागू केली | त्रुटी हाताळणी नसल्यास Stream शांतपणे खंडित होतो. नेहमी `async for event in await coroutine:` ला `try/except` मध्ये गुंडाळा आणि `{"error": str(e)}` frontend ला द्या. |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | चुकीचा tenant किंवा लॉग इन केलेले नाही | स्पष्टपणे पास करा `tenant_id=os.getenv("AZURE_TENANT_ID")` स्थानिकरीत्या चालवा `azd auth login --tenant <tenant-id>` . |
| `404 Not Found` GitHub Models वापरताना (`models.github.ai`) | GitHub Models Responses API ला समर्थन देत नाही | GitHub Models चा code path पूर्णपणे काढून टाका. Azure OpenAI, OpenAI किंवा सुसंगत स्थानिक endpoint वापरा (उदा., Responses समर्थनासह Ollama). |
| MAF `OpenAIChatCompletionClient` अजूनही Chat Completions वापरत आहे | 1.0.0+ मध्ये जुना MAF client वापरत आहे | MAF 1.0.0+ मध्ये, `OpenAIChatClient` पूर्वनिर्धारितपणे Responses API वापरते. बदला `OpenAIChatCompletionClient` याने `OpenAIChatClient`. 1.0.0 पूर्वीच्या आवृत्तीसाठी, यावर upgrade करा `agent-framework-openai>=1.0.0`. |
| LangChain agent रिकामे उत्तर देतो किंवा tool calls मुळे अपयशी ठरतो | `ChatOpenAI` Responses API वापरत नाही | जोडा `use_responses_api=True` यामध्ये `ChatOpenAI(...)`. तसेच बदला `.content` → `.text` response messages वर. |
| `KeyError: 'innererror'` content filter त्रुटी handler मध्ये | Responses API मध्ये त्रुटीच्या body ची रचना बदलली | पुन्हा लिहा `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`. `innererror` wrapper काढून टाकले आहे; content filter तपशील आता वरच्या स्तरावरील `content_filters` array मध्ये `content_filter_results` (अनेकवचनी रूपात) प्रत्येक entry मध्ये आहेत. |
| Raw HTTP call `/openai/deployments/.../chat/completions` 404 देते | जुना Chat Completions REST endpoint | URL पुन्हा लिहा `/openai/v1/responses`. विनंतीचा body बदला: `messages` → `input`, जोडा `max_output_tokens` + `store: false`, काढा `api-version` query param. Response parsing बदला: `choices[0].message.content` → `output[0].content[0].text` (टीप: `output_text` ही SDK मधील सोयीची property आहे; raw REST JSON मध्ये नाही). |

---

## लक्षात ठेवण्याच्या बाबी

1. संवादाची स्थिती व्यवस्थापित करण्यासाठी तुम्ही पूर्वी Chat Completions वापरत असल्यास, Responses सह स्वतःची स्थिती स्पष्टपणे व्यवस्थापित करा.
2. याला प्राधान्य द्या `max_output_tokens` जुन्या `max_tokens`.
3. कडे स्थलांतर करताना `gpt-5`खात्री करा की `temperature` निर्दिष्ट केलेले नाही किंवा यावर सेट केले आहे `1`.
4. Chat ऐवजी `content[].type: "text"` Responses वापरा `content[].type: "input_text"` user साठी/system inputs.
5. साठी `text.format`योग्य dict द्या (उदा., `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`)साधी string नाही.
6. हा `seed` parameter Responses मध्ये समर्थित नाही; तो विनंत्यांमधून काढून टाका.
7. **Reasoning**: फक्त `reasoning` समाविष्ट करा, जर मूळ code मध्ये तो आधीपासून वापरला असेल. ज्या API calls मध्ये तो नव्हता त्यात `reasoning` जोडू नका — reasoning नसलेली अनेक मॉडेल्स या parameter ला समर्थन देत नाहीत.
8. **`max_output_tokens` आकारमान**: reasoning मॉडेल्ससाठी (GPT-5-mini, GPT-5, o-series)वापरा `max_output_tokens=4096` किंवा अधिक — 50–1000 नाही. दिसणारे output तयार करण्यापूर्वी मॉडेल अंतर्गतरीत्या reasoning tokens वापरते; खूप कमी मर्यादेमुळे प्रतिसाद छाटलेले किंवा रिकामे येतात.
9. **O-series `max_completion_tokens`**: मूळ code मध्ये वापरले असल्यास `max_completion_tokens` (o-series साठी Azure-विशिष्ट)याने बदला `max_output_tokens`. Responses API स्वीकारत नाही `max_completion_tokens`.
10. **O-series `reasoning_effort`**: मूळ code वापरत असल्यास `reasoning_effort` (कमी/मध्यम/उच्च), ते Responses API call मधील यामध्ये स्थलांतरित करा `reasoning={"effort": "<value>"}` .
11. **O-series streaming मधील विलंब**: O-series मॉडेल्स output तयार करण्यापूर्वी अंतर्गत reasoning करतात. Streaming करताना, पहिला `response.output_text.delta` event येण्यापूर्वी अधिक विलंब अपेक्षित ठेवा. हे सामान्य आहे — मॉडेल reasoning करत आहे, अडकलेले नाही.
9. **`_azure_ad_token_provider` काढून टाकले आहे**: `AsyncOpenAI` / `OpenAI` यांच्याकडे नाही `_azure_ad_token_provider` attribute. या attribute ला access करणाऱ्या चाचण्या किंवा code मध्ये `AttributeError`त्रुटी येईल. Token provider हा `api_key` म्हणून पास केला जातो आणि client object वरून तपासता येत नाही.
10. **Snapshot / golden files**: चाचणी संच snapshot testing वापरत असल्यास, **सर्व** Chat Completions streaming ची रचना असलेल्या snapshot files (`choices[0]`, `content_filter_results`, `function_call`इत्यादी) नवीन Responses रचनेनुसार अद्ययावत करणे आवश्यक आहे. हे सहज नजरेतून सुटते आणि snapshot assertion अपयशी ठरतात.
11. **Mock monkeypatch path**: monkeypatch target बदलतो `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (किंवा `Responses.create` sync साठी). जुना path वापरल्यास काहीच घडत नाही — mock विनंती अडवत नाही आणि चाचण्या खऱ्या API ला hit करतात किंवा अपयशी ठरतात.
12. **`input` नाही `messages`**: Mock functions ने वाचले पाहिजे `kwargs.get("input")` नाही `kwargs.get("messages")`. Responses API वापरते `input` संवादाच्या इतिहासासाठी.
13. **Env var नामकरण**: Azure Identity SDK वापरते `AZURE_CLIENT_ID` (नाही `AZURE_OPENAI_CLIENT_ID`) साठी `ManagedIdentityCredential(client_id=...)`. चाचण्यांमध्ये, `.env` files, app settings आणि Bicep/infra मध्ये नाव बदला.
14. **`max_output_tokens` किमान मूल्य 16 आहे**: Azure OpenAI 16 पेक्षा कमी मूल्ये नाकारते आणि `400 integer_below_min_value`देते. वापरा `50` smoke चाचण्यांसाठी, `1000`+ उत्पादनासाठी. जुन्या `max_tokens` मध्ये अशी किमान मर्यादा नव्हती.
15. **`tenant_id` साठी `AzureDeveloperCliCredential`**: Azure OpenAI resource वेगळ्या tenant मध्ये असल्यास, तुम्ही **अवश्य** पास केले पाहिजे `tenant_id` स्पष्टपणे — `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`. अन्यथा credential शांतपणे चुकीचा tenant वापरते आणि `401`.
16. **परत करते**: Chat Completions मध्ये, 429 मुळे सहसा stream सुरूच होत नसे. Responses API streaming मध्ये, 429 येऊ शकतो **stream च्या मध्यावर** — async iterator अपवाद निर्माण करतो. Streaming loop नेहमी `try/except` मध्ये गुंडाळा आणि frontend ला सहजपणे हाताळता येईल अशी error JSON line द्या.
17. **Web apps साठी streaming error हाताळणी अनिवार्य आहे**: हा pattern `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` महत्त्वाचा आहे. त्याशिवाय SSE/JSONL stream कोणत्याही server-side त्रुटीवर शांतपणे बंद पडतो आणि frontend अडकते.
18. **Tool definitions सपाट फॉरमॅटमध्ये असणे आवश्यक आहे**: Responses API ला अपेक्षित आहे `{"type": "function", "name": ..., "parameters": ...}` — Chat Completions मधील नेस्टेड `{"type": "function", "function": {"name": ..., "parameters": ...}}`नाही. Function-calling code मधील ही सर्वात सामान्य migration त्रुटी आहे.
19. **`pydantic_function_tool()` सुसंगत नाही**: हा `openai.pydantic_function_tool()` helper अजूनही जुना नेस्टेड फॉरमॅट तयार करतो. याचा वापर करू नका `responses.create()`. Tool schemas स्वतः परिभाषित करा किंवा output सपाट करा.
20. **टूलचे परिणाम वापरतात `function_call_output`, नव्हे `role: tool`**: टूल कार्यान्वित केल्यानंतर, जोडा `{"type": "function_call_output", "call_id": ..., "output": ...}` — नव्हे `{"role": "tool", "tool_call_id": ..., "content": ...}`. असिस्टंटच्या टूल विनंतीसाठी, वापरा `messages.extend(response.output)` — हाताने तयार केलेला `{"role": "assistant", "tool_calls": [...]}` डिक्शनरी नव्हे.
21. **`strict: true` आवश्यक आहे `required` + `additionalProperties: false`**: वापरताना `strict: true` टूलवर, प्रत्येक प्रॉपर्टी `required` अॅरेमध्ये सूचीबद्ध असली पाहिजे आणि `additionalProperties` असले पाहिजे `false`. यांपैकी काहीही नसल्यास 400 त्रुटी येते.
22. **फंक्शन कॉल ID साठी विशिष्ट उपसर्ग असतात**: few-shot `function_call` मधील आयटम देताना `input`, `id` फील्डची सुरुवात `fc_` फील्डची सुरुवात `call_id` याने झाली पाहिजे `call_` (उदा., `"id": "fc_example1", "call_id": "call_example1"`). Chat Completions मधील जुना `call_` साठीचा उपसर्ग `id` नाकारला जातो.
23. **GitHub Models Responses API ला सपोर्ट करत नाही**: अॅपमध्ये GitHub Models साठी कोड पथ असल्यास (`base_url` कडे निर्देश करणारा `models.github.ai` किंवा `models.inference.ai.azure.com`), तो पूर्णपणे काढून टाका. स्थलांतराचा कोणताही मार्ग नाही — Azure OpenAI, OpenAI किंवा सुसंगत स्थानिक एंडपॉइंटवर स्विच करा.
24. **कंटेंट फिल्टरच्या त्रुटीच्या प्रतिसादाची रचना बदलली आहे**: Chat Completions मधील त्रुटींमध्ये `error.body["innererror"]["content_filter_result"]` (एकवचनी)Responses API मधील त्रुटींमध्ये `error.body["content_filters"][0]["content_filter_results"]` (अनेकवचनी, अॅरेमध्ये). `innererror` की आता अस्तित्वात नाही. थेट `innererror` अॅक्सेस करणारा कोड रनटाइममध्ये `KeyError` त्रुटी देईल — स्थलांतरादरम्यान हे सहज लक्षात येत नाही, कारण कंटेंट फिल्टर प्रत्यक्ष सक्रिय झाल्यावरच ही त्रुटी दिसते. स्थलांतर करताना नेहमी `innererror` शोधा.
25. **कच्च्या HTTP कॉलसाठी URL आणि बॉडीमध्ये बदल आवश्यक**: Azure OpenAI REST ला थेट कॉल करणाऱ्या अॅप्सनी (मार्गे `requests`, `httpx`, `aiohttp`) वापरून `/openai/deployments/{name}/chat/completions?api-version=...` वर स्विच केले पाहिजे `/openai/v1/responses`. विनंतीच्या बॉडीमध्ये `input` ऐवजी `messages`आवश्यक आहे `max_output_tokens` आणि `store`, तसेच `api-version` क्वेरी पॅरामीटर काढून टाकला आहे. प्रतिसादाच्या बॉडीमधील मजकूर येथे आहे `output[0].content[0].text` — **नव्हे** `output_text`, ही SDK ची सोयीसाठीची प्रॉपर्टी आहे; कच्च्या REST JSON मध्ये ती नसते.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->