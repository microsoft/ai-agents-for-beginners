# समस्या निवारण, जोखिम तालिका और सावधानियाँ

## 400 त्रुटियों का निवारण

| त्रुटि | समाधान |
|-------|-----|
| `missing_required_parameter: tools[0].name` | टूल परिभाषा में पुराना Chat Completions नेस्टेड फ़ॉर्मैट इस्तेमाल हो रहा है | इसे समतल करें `{"type": "function", "function": {"name": ...}}` में बदलकर `{"type": "function", "name": ..., "parameters": ...}` — नाम, विवरण और पैरामीटर शीर्ष स्तर पर रखें |
| `unknown_parameter: input[N].tool_calls` | कई चरणों वाले टूल परिणाम पुराने Chat Completions फ़ॉर्मैट का इस्तेमाल करते हैं | बदलें `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` से `response.output` आइटम और `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` टूल अनुपस्थित है `required` सरणी | जब `strict: true`हो, तो सभी प्रॉपर्टी `required` में सूचीबद्ध होनी चाहिए और `additionalProperties: false` पर सेट होना चाहिए |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` टूल अनुपस्थित है `additionalProperties: false` | जोड़ें `"additionalProperties": false` पैरामीटर ऑब्जेक्ट में |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | फ़्यू-शॉट function_call ID का उपसर्ग गलत है | फ़ंक्शन कॉल ID की शुरुआत इससे होनी चाहिए `fc_` (उदाहरण के लिए, `fc_example1`)से नहीं `call_` |
| `missing_required_parameter: text.format.name` | जोड़ें `"name"` फ़ॉर्मैट डिक्शनरी में कुंजी (उदाहरण के लिए, `"name": "Output"`) |
| `invalid_type: text.format` | सुनिश्चित करें कि `text.format` एक डिक्ट है जिसमें `type`, `name`, `strict`, `schema` कुंजियाँ हों — स्ट्रिंग नहीं |
| `invalid input content type` | इस्तेमाल करें `input_text`/`output_text` Chat के बजाय कंटेंट प्रकार `text` |
| `invalid input content type` (इमेज) | कंटेंट अभी भी इस्तेमाल करता है `"type": "image_url"` | इसे बदलकर करें `"type": "input_image"` |
| `Expected object, got string` में `image_url` | `image_url` अभी भी एक नेस्टेड ऑब्जेक्ट है `{"url": "..."}` | इसे एक साधारण स्ट्रिंग में समतल करें: `"image_url": "https://..."` या `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` के लिए `max_output_tokens` | न्यूनतम मान है **16** Azure OpenAI पर। परीक्षणों के लिए 50+, और उत्पादन के लिए 1000+ इस्तेमाल करें। |
| `429 Too Many Requests` स्ट्रीमिंग के दौरान | दर-सीमा लागू है। स्ट्रीमिंग को इसमें लपेटें `try/except`, फ़्रंटएंड को त्रुटि JSON दें और बैकऑफ़ लागू करें/पुनः प्रयास करें। |
| `KeyError: 'innererror'` कंटेंट फ़िल्टर त्रुटि पर | Responses API में कंटेंट फ़िल्टर त्रुटि बॉडी की संरचना बदल गई है | Chat Completions में इस्तेमाल होता था `error.body["innererror"]["content_filter_result"]`; Responses API इस्तेमाल करता है `error.body["content_filters"][0]["content_filter_results"]` (बहुवचन रूप, एक सरणी के अंदर). सभी `innererror` एक्सेस को फिर से लिखें। |

---

## माइग्रेशन जोखिम तालिका

| लक्षण | संभावित गलती | समाधान |
|---------|---------------|-----|
| खाली `output_text` / कटा हुआ जवाब | `max_output_tokens` रीज़निंग मॉडल के लिए बहुत कम | सेट करें `max_output_tokens=1000` या इससे अधिक — रीज़निंग टोकन भी सीमा में गिने जाते हैं |
| `400 invalid_type: text.format` | पास किया गया `response_format` स्ट्रिंग, इसके बजाय `text.format` डिक्ट | इस्तेमाल करें `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` पर `/openai/v1/responses` | गलत `base_url` — प्रत्यय छूटा हुआ है `/openai/v1/` प्रत्यय | सुनिश्चित करें कि `base_url=f"{endpoint}/openai/v1/"` (अंत में स्लैश हो) |
| `401 Unauthorized` पर स्विच करने के बाद `OpenAI()` | `api_key` सेट नहीं है या टोकन प्रदाता सही ढंग से पास नहीं किया गया | EntraID के लिए: `api_key=token_provider` (कॉल करने योग्य). API कुंजी के लिए: `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| मॉडल लौटाता है `deployment not found` | `model` पैरामीटर आपके Azure डिप्लॉयमेंट नाम से मेल नहीं खाता | इस्तेमाल करें `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — यह डिप्लॉयमेंट का नाम है, मॉडल का नाम नहीं |
| `json.loads(resp.output_text)` त्रुटि देता है `JSONDecodeError` | स्कीमा लागू नहीं है या मॉडल strict JSON का समर्थन नहीं करता | सुनिश्चित करें कि `"strict": True` स्कीमा में हो और जाँचें कि मॉडल संरचित आउटपुट का समर्थन करता है |
| स्ट्रीमिंग में कोई `delta` इवेंट नहीं मिलता | गलत इवेंट प्रकार की जाँच हो रही है | इस पर फ़िल्टर करें `event.type == "response.output_text.delta"`, Chat के `chat.completion.chunk` |
| `400` इमेज इनपुट पर माइग्रेशन के बाद त्रुटि | इमेज कंटेंट प्रकार अपडेट नहीं किया गया | बदलें `"type": "image_url"` → `"type": "input_image"` और इसे समतल करें `"image_url": {"url": "..."}` → `"image_url": "..."` (साधारण स्ट्रिंग) |
| टूल कॉल अनंत लूप में चलते हैं | आगे के अनुरोध में टूल परिणाम अनुपस्थित है `input` | टूल निष्पादित करने के बाद, एक `{"type": "function_call_output", "call_id": ..., "output": ...}` आइटम को इसमें जोड़ें `input` अगले अनुरोध में |
| `temperature` GPT-5 या o-series के साथ त्रुटि | स्पष्ट `temperature` मान 1 के अलावा है | हटाएँ `temperature` या इसे इस पर सेट करें `1` GPT-5 और o-series मॉडल के लिए (o1, o3-mini, o3, o4-mini) |
| `top_p` o-series के साथ त्रुटि | `top_p` समर्थित नहीं है | हटाएँ `top_p` o-series मॉडल के लिए लक्ष्य निर्धारित करते समय |
| `max_completion_tokens` पहचाना नहीं गया | Azure-विशिष्ट पैरामीटर इस्तेमाल हो रहा है | बदलें `max_completion_tokens` से `max_output_tokens`. o-series के लिए इसे 4096+ पर सेट करें (रीज़निंग टोकन भी सीमा में गिने जाते हैं). |
| खाली/o-series से कटा हुआ आउटपुट | `max_output_tokens` बहुत कम | O-series आंतरिक रूप से रीज़निंग टोकन इस्तेमाल करता है। सेट करें `max_output_tokens=4096` या इससे अधिक — 500–1000 नहीं। |
| `400 integer_below_min_value` के लिए `max_output_tokens` | मान 16 से कम है | Azure OpenAI इसे लागू करता है `max_output_tokens >= 16`. स्मोक टेस्ट के लिए 50+, और उत्पादन के लिए 1000+ इस्तेमाल करें। |
| `429 Too Many Requests` स्ट्रीम के बीच में | Azure OpenAI द्वारा दर-सीमा लागू | स्ट्रीम बिना त्रुटि प्रबंधन के चुपचाप टूट जाती है। हमेशा इसे लपेटें `async for event in await coroutine:` में `try/except` और दें `{"error": str(e)}` फ़्रंटएंड को। |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | गलत टेनेंट या लॉग इन नहीं है | स्पष्ट रूप से पास करें `tenant_id=os.getenv("AZURE_TENANT_ID")` । स्थानीय रूप से चलाएँ। `azd auth login --tenant <tenant-id>` स्थानीय रूप से। |
| `404 Not Found` GitHub Models का इस्तेमाल करना (`models.github.ai`) | GitHub Models Responses API का समर्थन नहीं करता | GitHub Models का कोड पथ पूरी तरह हटाएँ। Azure OpenAI, OpenAI या संगत स्थानीय एंडपॉइंट इस्तेमाल करें (उदाहरण के लिए, Responses समर्थन वाला Ollama). |
| MAF `OpenAIChatCompletionClient` अभी भी Chat Completions इस्तेमाल कर रहा है | 1.0.0+ में पुराना MAF क्लाइंट इस्तेमाल करना | MAF 1.0.0+ में, `OpenAIChatClient` डिफ़ॉल्ट रूप से Responses API इस्तेमाल करता है। बदलें `OpenAIChatCompletionClient` से `OpenAIChatClient`। 1.0.0 से पुराने संस्करण के लिए, अपग्रेड करें `agent-framework-openai>=1.0.0`. |
| LangChain एजेंट खाली परिणाम देता है या टूल कॉल के साथ विफल होता है | `ChatOpenAI` Responses API इस्तेमाल नहीं कर रहा | जोड़ें `use_responses_api=True` को `ChatOpenAI(...)`. साथ ही बदलें `.content` → `.text` रिस्पॉन्स संदेशों पर। |
| `KeyError: 'innererror'` कंटेंट फ़िल्टर त्रुटि हैंडलर में | Responses API में त्रुटि बॉडी की संरचना बदल गई है | फिर से लिखें `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`. `innererror` रैपर हट गया है; कंटेंट फ़िल्टर का विवरण अब शीर्ष-स्तरीय `content_filters` सरणी में `content_filter_results` (बहुवचन रूप में) हर प्रविष्टि के अंदर है। |
| कच्ची HTTP कॉल `/openai/deployments/.../chat/completions` 404 लौटाती है | पुराना Chat Completions REST एंडपॉइंट | URL को फिर से लिखें `/openai/v1/responses`. अनुरोध बॉडी बदलें: `messages` → `input`, जोड़ें `max_output_tokens` + `store: false`, हटाएँ `api-version` क्वेरी पैरामीटर। रिस्पॉन्स पार्सिंग बदलें: `choices[0].message.content` → `output[0].content[0].text` (ध्यान दें: `output_text` SDK की सुविधा के लिए उपलब्ध प्रॉपर्टी है, कच्चे REST JSON में नहीं). |

---

## सावधानियाँ

1. अगर आपने पहले बातचीत की स्थिति के लिए Chat Completions इस्तेमाल किया था, तो Responses के साथ अपनी स्थिति स्पष्ट रूप से प्रबंधित करें।
2. प्राथमिकता दें `max_output_tokens` पुराने `max_tokens`.
3. पर माइग्रेट करते समय `gpt-5`सुनिश्चित करें कि `temperature` निर्दिष्ट न हो या इस पर सेट हो `1`.
4. Chat को बदलें `content[].type: "text"` Responses से `content[].type: "input_text"` उपयोगकर्ता के/सिस्टम इनपुट के लिए।
5. के लिए `text.format`एक उचित डिक्ट दें (उदाहरण के लिए, `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`)साधारण स्ट्रिंग नहीं।
6. यह `seed` पैरामीटर Responses में समर्थित नहीं है; इसे अनुरोधों से हटाएँ।
7. **रीज़निंग**: केवल शामिल करें `reasoning` अगर मूल कोड में पहले से इसका इस्तेमाल था। इसे API कॉल में न जोड़ें `reasoning` जिनमें यह नहीं था — कई गैर-रीज़निंग मॉडल इस पैरामीटर का समर्थन नहीं करते।
8. **`max_output_tokens` आकार निर्धारण**: रीज़निंग मॉडल के लिए (GPT-5-mini, GPT-5, o-series)इस्तेमाल करें `max_output_tokens=4096` या इससे अधिक — 50–1000 नहीं। दिखाई देने वाला आउटपुट बनाने से पहले मॉडल आंतरिक रूप से रीज़निंग टोकन इस्तेमाल करता है; बहुत कम सीमा से जवाब कट सकते हैं या खाली मिल सकते हैं।
9. **O-series `max_completion_tokens`**: अगर मूल कोड में इस्तेमाल हुआ था `max_completion_tokens` (o-series के लिए Azure-विशिष्ट)तो इसे बदलें `max_output_tokens`. Responses API स्वीकार नहीं करता `max_completion_tokens`.
10. **O-series `reasoning_effort`**: अगर मूल कोड इस्तेमाल करता है `reasoning_effort` (कम/मध्यम/अधिक)तो इसे माइग्रेट करके सेट करें `reasoning={"effort": "<value>"}` Responses API कॉल में।
11. **O-series स्ट्रीमिंग में देरी**: O-series मॉडल आउटपुट बनाने से पहले आंतरिक रीज़निंग करते हैं। स्ट्रीमिंग के दौरान, पहले इवेंट से पहले अधिक देरी की अपेक्षा करें `response.output_text.delta` इवेंट। यह सामान्य है — मॉडल रीज़निंग कर रहा है, अटका नहीं है।
9. **`_azure_ad_token_provider` हट गया है**: `AsyncOpenAI` / `OpenAI` में `_azure_ad_token_provider` विशेषता नहीं है। इस विशेषता को एक्सेस करने वाले परीक्षण या कोड विफल होंगे और `AttributeError`मिलेगा। टोकन प्रदाता को इस रूप में पास किया जाता है `api_key` और क्लाइंट ऑब्जेक्ट पर उसका निरीक्षण नहीं किया जा सकता।
10. **स्नैपशॉट / गोल्डन फ़ाइलें**: अगर टेस्ट सूट स्नैपशॉट परीक्षण इस्तेमाल करता है, तो **सभी** Chat Completions स्ट्रीमिंग के फ़ॉर्मैट वाली स्नैपशॉट फ़ाइलें (`choices[0]`, `content_filter_results`, `function_call`आदि) को नए Responses फ़ॉर्मैट में अपडेट करना होगा। इसे आसानी से नज़रअंदाज़ किया जा सकता है और इससे स्नैपशॉट अभिकथन विफल होते हैं।
11. **मॉक मंकीपैच पथ**: मंकीपैच लक्ष्य अब बदलता है `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (या `Responses.create` सिंक के लिए). पुराना पथ इस्तेमाल करने से चुपचाप कुछ नहीं होता — मॉक इंटरसेप्ट नहीं करेगा और परीक्षण वास्तविक API को कॉल करेंगे या विफल होंगे।
12. **`input` नहीं `messages`**: मॉक फ़ंक्शन को पढ़ना चाहिए `kwargs.get("input")` न कि `kwargs.get("messages")`. Responses API इस्तेमाल करता है `input` बातचीत के इतिहास के लिए।
13. **एनवायरनमेंट वेरिएबल के नाम**: Azure Identity SDK इस्तेमाल करता है `AZURE_CLIENT_ID` (न कि `AZURE_OPENAI_CLIENT_ID`) के लिए `ManagedIdentityCredential(client_id=...)`. परीक्षणों में नाम बदलें, `.env` फ़ाइलों, ऐप सेटिंग और Bicep/इन्फ्रा में।
14. **`max_output_tokens` न्यूनतम मान 16 है**: Azure OpenAI 16 से कम मानों को इसके साथ अस्वीकार करता है `400 integer_below_min_value`. इस्तेमाल करें `50` स्मोक टेस्ट के लिए, `1000`+ उत्पादन के लिए। पुराने `max_tokens` में ऐसी कोई न्यूनतम सीमा नहीं थी।
15. **`tenant_id` के लिए `AzureDeveloperCliCredential`**: जब Azure OpenAI संसाधन किसी दूसरे टेनेंट में हो, तो आपको **ज़रूर** इसे पास करना होगा `tenant_id` स्पष्ट रूप से — `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`. इसके बिना, क्रेडेंशियल चुपचाप गलत टेनेंट इस्तेमाल करता है और यह लौटाता है `401`.
16. **स्ट्रीमिंग में दर-सीमाएँ अलग तरह से सामने आती हैं**: Chat Completions के साथ, 429 आम तौर पर स्ट्रीम शुरू होने से रोकता था। Responses API स्ट्रीमिंग में, 429 आ सकता है **स्ट्रीम के बीच में** — एसिंक्रोनस इटरेटर एक अपवाद उठाता है। स्ट्रीमिंग लूप को हमेशा इसमें लपेटें `try/except` और त्रुटि वाली JSON पंक्ति दें, ताकि फ़्रंटएंड इसे सहज ढंग से संभाल सके।
17. **वेब ऐप्स में स्ट्रीमिंग त्रुटि प्रबंधन अनिवार्य है**: पैटर्न `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` महत्वपूर्ण है। इसके बिना, SSE/JSONL स्ट्रीम सर्वर-साइड की किसी भी त्रुटि पर चुपचाप बंद हो जाती है और फ़्रंटएंड अटक जाता है।
18. **टूल परिभाषाओं का फ़ॉर्मैट समतल होना चाहिए**: Responses API अपेक्षा करता है `{"type": "function", "name": ..., "parameters": ...}` — Chat Completions के नेस्टेड फ़ॉर्मैट का नहीं `{"type": "function", "function": {"name": ..., "parameters": ...}}`. फ़ंक्शन-कॉलिंग कोड में यह सबसे आम माइग्रेशन त्रुटि है।
19. **`pydantic_function_tool()` असंगत है**: यह `openai.pydantic_function_tool()` हेल्पर अभी भी पुराना नेस्टेड फ़ॉर्मैट बनाता है। इसे इसके साथ इस्तेमाल न करें `responses.create()`. टूल स्कीमा खुद तय करें या आउटपुट को समतल करें।
20. **टूल परिणामों में `function_call_output`, न कि `role: tool`**: किसी टूल को निष्पादित करने के बाद, जोड़ें `{"type": "function_call_output", "call_id": ..., "output": ...}` — न कि `{"role": "tool", "tool_call_id": ..., "content": ...}`. सहायक के टूल अनुरोध के लिए, उपयोग करें `messages.extend(response.output)` — न कि कोई मैनुअल `{"role": "assistant", "tool_calls": [...]}` dict.
21. **`strict: true` के लिए आवश्यक है `required` + `additionalProperties: false`**: उपयोग करते समय `strict: true` किसी टूल पर, हर प्रॉपर्टी को `required` ऐरे में सूचीबद्ध होना चाहिए और `additionalProperties` होना चाहिए `false`। इनमें से कोई भी छूटने पर 400 त्रुटि आती है।
22. **फ़ंक्शन कॉल ID के विशिष्ट प्रीफ़िक्स होते हैं**: कुछ उदाहरण देते समय `function_call` आइटमों को `input`में, `id` फ़ील्ड की शुरुआत `fc_` से होनी चाहिए और `call_id` फ़ील्ड की शुरुआत `call_` (से होनी चाहिए, उदाहरण के लिए, `"id": "fc_example1", "call_id": "call_example1"`)। पुराने Chat Completions का उपयोग करना `call_` के लिए उपसर्ग `id` अस्वीकार किया जाता है।
23. **GitHub Models, Responses API का समर्थन नहीं करता**: अगर ऐप में GitHub Models के लिए कोई कोड पाथ है (`base_url` जो इंगित करता है `models.github.ai` या `models.inference.ai.azure.com`)तो उसे पूरी तरह हटा दें। माइग्रेशन का कोई रास्ता नहीं है — Azure OpenAI, OpenAI या किसी संगत स्थानीय एंडपॉइंट पर स्विच करें।
24. **कंटेंट फ़िल्टर की त्रुटि के बॉडी की संरचना बदल गई है**: Chat Completions की त्रुटियों में `error.body["innererror"]["content_filter_result"]` (एकवचन)Responses API की त्रुटियों में `error.body["content_filters"][0]["content_filter_results"]` (बहुवचन का उपयोग होता है, एक ऐरे के अंदर)। यह `innererror` कुंजी अब मौजूद नहीं है। सीधे `innererror` तक पहुँचने वाला कोड रनटाइम पर त्रुटि उत्पन्न करेगा `KeyError` — माइग्रेशन के दौरान इस बात को आसानी से अनदेखा किया जा सकता है, क्योंकि यह केवल तभी सामने आती है जब कंटेंट फ़िल्टर वास्तव में ट्रिगर होता है। हमेशा खोजें `innererror` माइग्रेशन के दौरान।
25. **रॉ HTTP कॉल के लिए URL + बॉडी को फिर से लिखना ज़रूरी है**: वे ऐप्स जो सीधे Azure OpenAI REST को कॉल करते हैं (के ज़रिए `requests`, `httpx`, `aiohttp`) का उपयोग करके `/openai/deployments/{name}/chat/completions?api-version=...` पर स्विच करना होगा `/openai/v1/responses`अनुरोध की बॉडी में `input` की जगह `messages`की आवश्यकता होती है `max_output_tokens` और `store`और `api-version` क्वेरी पैरामीटर हटा दिया जाता है। प्रतिक्रिया बॉडी का टेक्स्ट यहाँ होता है `output[0].content[0].text` — **न कि** `output_text`, जो SDK की एक सुविधाजनक प्रॉपर्टी है और रॉ REST JSON में मौजूद नहीं होती।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->