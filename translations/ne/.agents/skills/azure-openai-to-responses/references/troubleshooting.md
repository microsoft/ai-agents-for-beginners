# समस्या समाधान, जोखिम तालिका र ध्यान दिनुपर्ने कुरा

## 400 त्रुटिहरूको समस्या समाधान

| त्रुटि | समाधान |
|-------|-----|
| `missing_required_parameter: tools[0].name` | उपकरणको परिभाषामा पुरानो Chat Completions को नेस्टेड ढाँचा प्रयोग भएको छ | यसबाट समतल ढाँचामा बदल्नुहोस् `{"type": "function", "function": {"name": ...}}` मा बदल्नुहोस् `{"type": "function", "name": ..., "parameters": ...}` — नाम, विवरण र प्यारामिटरहरू शीर्ष तहमा राख्नुहोस् |
| `unknown_parameter: input[N].tool_calls` | धेरै चरणका उपकरण नतिजाहरूमा पुरानो Chat Completions ढाँचा प्रयोग भएको छ | यसलाई बदल्नुहोस् `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` ले `response.output` आइटमहरू थप्नुहोस् र `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` उपकरण छुटेको छ `required` एरे | जब `strict: true`सबै गुणहरू सूचीबद्ध हुनुपर्छ `required` र `additionalProperties: false` सेट गरिएको हुनुपर्छ |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` उपकरण छुटेको छ `additionalProperties: false` | थप्नुहोस् `"additionalProperties": false` प्यारामिटर वस्तुमा |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | केही उदाहरणहरू function_call ID को उपसर्ग गलत छ | फङ्सन कल ID हरूको सुरुवात `fc_` (जस्तै, `fc_example1`)हुनुपर्छ, `call_` |
| `missing_required_parameter: text.format.name` | थप्नुहोस् `"name"` ढाँचा डिक्टमा कुञ्जी (जस्तै, `"name": "Output"`) |
| `invalid_type: text.format` | निश्चित गर्नुहोस् कि `text.format` डिक्ट हो र यसमा `type`, `name`, `strict`, `schema` कुञ्जीहरू छन् — स्ट्रिङ होइन |
| `invalid input content type` | प्रयोग गर्नुहोस् `input_text`/`output_text` Chat का सट्टा सामग्री प्रकारहरू `text` |
| `invalid input content type` (छवि) | छविको सामग्रीमा अझै पनि `"type": "image_url"` | यसमा बदल्नुहोस् `"type": "input_image"` |
| `Expected object, got string` मा `image_url` | `image_url` अझै नेस्टेड वस्तु नै छ `{"url": "..."}` | साधारण स्ट्रिङमा समतल बनाउनुहोस्: `"image_url": "https://..."` वा `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` का लागि `max_output_tokens` | न्यूनतम **16** Azure OpenAI मा हो। परीक्षणका लागि 50+, उत्पादनका लागि 1000+ प्रयोग गर्नुहोस्। |
| `429 Too Many Requests` स्ट्रिमिङका क्रममा | दर सीमा लाग्यो। स्ट्रिमिङलाई यसमा बेर्नुहोस् `try/except`र, त्रुटिको JSON फ्रन्टएन्डमा पठाउनुहोस्; ब्याकअफ लागू गर्नुहोस्/पुनः प्रयास। |
| `KeyError: 'innererror'` सामग्री फिल्टर त्रुटि हुँदा | Responses API मा सामग्री फिल्टरको त्रुटि बडीको संरचना बदलिएको छ | Chat Completions ले प्रयोग गर्‍यो `error.body["innererror"]["content_filter_result"]`; Responses API ले प्रयोग गर्छ `error.body["content_filters"][0]["content_filter_results"]` (बहुवचन रूपमा, एरेभित्र). सबै पहुँचहरूलाई पुनर्लेखन गर्नुहोस् `innererror` । |

---

## माइग्रेसन जोखिम तालिका

| लक्षण | सम्भावित गल्ती | समाधान |
|---------|---------------|-----|
| खाली `output_text` / काटिएको प्रतिक्रिया | `max_output_tokens` तर्क गर्ने मोडेलहरूका लागि धेरै कम | सेट गर्नुहोस् `max_output_tokens=1000` वा बढी — तर्क टोकनहरू पनि सीमाभित्र गणना हुन्छन् |
| `400 invalid_type: text.format` | पठाइयो `response_format` डिक्टको सट्टा स्ट्रिङ `text.format` डिक्ट | प्रयोग गर्नुहोस् `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` मा `/openai/v1/responses` | गलत `base_url` — पछिल्लो `/openai/v1/` प्रत्यय छुटेको छ | निश्चित गर्नुहोस् `base_url=f"{endpoint}/openai/v1/"` (अन्त्यमा स्ल्याससहित) |
| `401 Unauthorized` मा स्विच गरेपछि `OpenAI()` | `api_key` सेट गरिएको छैन वा टोकन प्रदायक सही तरिकाले पठाइएको छैन | EntraID का लागि: `api_key=token_provider` (कल गर्न मिल्ने). API key का लागि: `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| मोडेलले फर्काउँछ `deployment not found` | `model` प्यारामिटर तपाईंको Azure deployment नामसँग मेल खाँदैन | प्रयोग गर्नुहोस् `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — यो deployment नाम हो, मोडेलको नाम होइन |
| `json.loads(resp.output_text)` त्रुटि दिन्छ `JSONDecodeError` | स्किमा लागू गरिएको छैन वा मोडेलले strict JSON समर्थन गर्दैन | निश्चित गर्नुहोस् `"strict": True` स्किमामा छ र मोडेलले संरचित आउटपुट समर्थन गर्छ कि जाँच्नुहोस् |
| स्ट्रिमिङले कुनै `delta` इभेन्टहरू दिँदैन | गलत इभेन्ट प्रकार जाँच्दै | यसमा फिल्टर गर्नुहोस् `event.type == "response.output_text.delta"`, Chat को होइन `chat.completion.chunk` |
| `400` माइग्रेसनपछि छवि इनपुटमा त्रुटि | छविको सामग्री प्रकार अद्यावधिक गरिएको छैन | बदल्नुहोस् `"type": "image_url"` → `"type": "input_image"` र समतल बनाउनुहोस् `"image_url": {"url": "..."}` → `"image_url": "..."` (साधारण स्ट्रिङ) |
| उपकरण कल अनन्तसम्म दोहोरिन्छ | फलो-अपमा उपकरणको नतिजा छुटेको छ `input` | उपकरण कार्यान्वयन गरेपछि, एउटा `{"type": "function_call_output", "call_id": ..., "output": ...}` आइटम थप्नुहोस् `input` अर्को अनुरोधमा |
| `temperature` GPT-5 वा o-series मा त्रुटि | स्पष्ट `temperature` 1 बाहेकको मान | हटाउनुहोस् `temperature` वा यसमा सेट गर्नुहोस् `1` GPT-5 र o-series मोडेलहरूका लागि (o1, o3-mini, o3, o4-mini) |
| `top_p` o-series मा त्रुटि | `top_p` समर्थित छैन | हटाउनुहोस् `top_p` o-series मोडेलहरू लक्षित गर्दा |
| `max_completion_tokens` चिनिएन | Azure-विशिष्ट प्यारामिटर प्रयोग गर्दै | बदल्नुहोस् `max_completion_tokens` ले `max_output_tokens`. o-series का लागि 4096+ मा सेट गर्नुहोस् (तर्क टोकनहरू पनि सीमाभित्र गणना हुन्छन्). |
| खाली/o-series बाट आएको काटिएको आउटपुट | `max_output_tokens` धेरै कम | O-series ले आन्तरिक रूपमा तर्क टोकनहरू प्रयोग गर्छ। सेट गर्नुहोस् `max_output_tokens=4096` वा बढी — 500–1000 होइन। |
| `400 integer_below_min_value` का लागि `max_output_tokens` | 16 भन्दा कम मान | Azure OpenAI ले लागू गर्छ `max_output_tokens >= 16`. परीक्षणका लागि 50+, उत्पादनका लागि 1000+ प्रयोग गर्नुहोस्। |
| `429 Too Many Requests` स्ट्रिमको बीचमा | Azure OpenAI द्वारा दर सीमा लगाइयो | त्रुटि व्यवस्थापन नगर्दा स्ट्रिम चुपचाप रोकिन्छ। सधैँ यसलाई बेर्नुहोस् `async for event in await coroutine:` मा `try/except` र पठाउनुहोस् `{"error": str(e)}` फ्रन्टएन्डमा। |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | गलत टेनन्ट वा लगइन गरिएको छैन | स्पष्ट रूपमा पठाउनुहोस् `tenant_id=os.getenv("AZURE_TENANT_ID")` स्थानीय रूपमा चलाउनुहोस् `azd auth login --tenant <tenant-id>` । |
| `404 Not Found` GitHub Models प्रयोग गर्दा (`models.github.ai`) | GitHub Models ले Responses API समर्थन गर्दैन | GitHub Models को कोड मार्ग पूरै हटाउनुहोस्। Azure OpenAI, OpenAI वा मिल्दो स्थानीय एन्डपोइन्ट प्रयोग गर्नुहोस् (जस्तै, Responses समर्थन भएको Ollama). |
| MAF `OpenAIChatCompletionClient` अझै Chat Completions प्रयोग गर्दैछ | 1.0.0+ मा पुरानो MAF क्लाइन्ट प्रयोग गर्दै | MAF 1.0.0+ मा, `OpenAIChatClient` पूर्वनिर्धारित रूपमा Responses API प्रयोग गर्छ। बदल्नुहोस् `OpenAIChatCompletionClient` ले `OpenAIChatClient`। 1.0.0 भन्दा पुरानो संस्करणका लागि, यसमा अपग्रेड गर्नुहोस् `agent-framework-openai>=1.0.0`. |
| LangChain एजेन्टले खाली नतिजा दिन्छ वा उपकरण कल गर्दा असफल हुन्छ | `ChatOpenAI` Responses API प्रयोग गरिरहेको छैन | थप्नुहोस् `use_responses_api=True` मा `ChatOpenAI(...)`. साथै बदल्नुहोस् `.content` → `.text` प्रतिक्रिया सन्देशहरूमा। |
| `KeyError: 'innererror'` सामग्री फिल्टर त्रुटि ह्यान्डलरमा | Responses API मा त्रुटि बडीको संरचना बदलिएको छ | पुनर्लेखन गर्नुहोस् `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`. `innererror` र्‍यापर हटाइएको छ; सामग्री फिल्टरको विवरण अब शीर्ष तहको `content_filters` एरेमा `content_filter_results` (बहुवचन रूपमा) प्रत्येक प्रविष्टिभित्र हुन्छ। |
| मा कच्चा HTTP कल `/openai/deployments/.../chat/completions` 404 फर्काउँछ | पुरानो Chat Completions REST एन्डपोइन्ट | URL लाई यसमा पुनर्लेखन गर्नुहोस् `/openai/v1/responses`. अनुरोध बडी बदल्नुहोस्: `messages` → `input`, थप्नुहोस् `max_output_tokens` + `store: false`, हटाउनुहोस् `api-version` क्वेरी प्यारामिटर। प्रतिक्रियाको पार्सिङ बदल्नुहोस्: `choices[0].message.content` → `output[0].content[0].text` (ध्यान दिनुहोस्: `output_text` SDK को सुविधाका लागि दिइएको गुण हो, कच्चा REST JSON मा हुँदैन). |

---

## ध्यान दिनुपर्ने कुरा

1. यदि तपाईंले पहिले संवादको अवस्था व्यवस्थापन गर्न Chat Completions प्रयोग गर्नुभएको थियो भने, Responses मार्फत आफ्नै अवस्था स्पष्ट रूपमा व्यवस्थापन गर्नुहोस्।
2. यसलाई प्राथमिकता दिनुहोस् `max_output_tokens` पुरानोको सट्टा `max_tokens`.
3. मा माइग्रेट गर्दा `gpt-5`निश्चित गर्नुहोस् कि `temperature` निर्दिष्ट गरिएको छैन वा यसमा सेट गरिएको छ `1`.
4. Chat लाई बदल्नुहोस् `content[].type: "text"` Responses ले `content[].type: "input_text"` प्रयोगकर्ता/सिस्टम इनपुटहरूका लागि।
5. का लागि `text.format`उचित डिक्ट दिनुहोस् (जस्तै, `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`), साधारण स्ट्रिङ होइन।
6. यो `seed` प्यारामिटर Responses मा समर्थित छैन; अनुरोधहरूबाट हटाउनुहोस्।
7. **तर्क**: समावेश गर्नुहोस् `reasoning` मूल कोडमा पहिले नै प्रयोग भएको भए मात्र। नभएको API कलमा `reasoning` नथप्नुहोस् — तर्क नगर्ने धेरै मोडेलले यो प्यारामिटर समर्थन गर्दैनन्।
8. **`max_output_tokens` आकार निर्धारण**: तर्क गर्ने मोडेलहरूका लागि (GPT-5-mini, GPT-5, o-series)प्रयोग गर्नुहोस् `max_output_tokens=4096` वा बढी — 50–1000 होइन। देखिने आउटपुट सिर्जना गर्नुअघि मोडेलले आन्तरिक रूपमा तर्क टोकनहरू प्रयोग गर्छ; सीमा धेरै कम हुँदा प्रतिक्रिया काटिन सक्छ वा खाली आउन सक्छ।
9. **O-series `max_completion_tokens`**: यदि मूल कोडले प्रयोग गरेको थियो भने `max_completion_tokens` (o-series का लागि Azure-विशिष्ट)लाई बदल्नुहोस् `max_output_tokens`. Responses API ले स्वीकार गर्दैन `max_completion_tokens`.
10. **O-series `reasoning_effort`**: यदि मूल कोडले प्रयोग गर्छ भने `reasoning_effort` (कम/मध्यम/उच्च)लाई Responses API कलमा `reasoning={"effort": "<value>"}` मा माइग्रेट गर्नुहोस्।
11. **O-series स्ट्रिमिङमा हुने ढिलाइ**: O-series मोडेलहरूले आउटपुट सिर्जना गर्नुअघि आन्तरिक तर्क गर्छन्। स्ट्रिमिङ गर्दा, पहिलो इभेन्ट आउनुअघि लामो ढिलाइ हुन सक्छ `response.output_text.delta` । यो सामान्य हो — मोडेलले तर्क गरिरहेको हो, अड्किएको होइन।
9. **`_azure_ad_token_provider` हटाइएको छ**: `AsyncOpenAI` / `OpenAI` मा `_azure_ad_token_provider` विशेषता छैन। यो विशेषता पहुँच गर्ने परीक्षण वा कोड `AttributeError`सहित असफल हुन्छ। टोकन प्रदायक यस रूपमा पठाइन्छ `api_key` र क्लाइन्ट वस्तुमा निरीक्षण गर्न सकिँदैन।
10. **स्न्यापसट / गोल्डेन फाइलहरू**: यदि परीक्षण समूहले स्न्यापसट परीक्षण प्रयोग गर्छ भने, **सबै** Chat Completions स्ट्रिमिङ संरचना भएका स्न्यापसट फाइलहरू (`choices[0]`, `content_filter_results`, `function_call`आदि) नयाँ Responses संरचनामा अद्यावधिक गर्नुपर्छ। यो सजिलै छुट्न सक्छ र स्न्यापसट तुलना असफल गराउँछ।
11. **मक monkeypatch मार्ग**: monkeypatch लक्ष्य यसबाट बदलिन्छ `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (वा `Responses.create` सिङ्क्रोनसका लागि)। पुरानो मार्ग प्रयोग गर्दा केही पनि हुँदैन — मकले अनुरोध रोक्दैन, र परीक्षणहरूले वास्तविक API मा पुग्छन् वा असफल हुन्छन्।
12. **`input` होइन `messages`**: मक फङ्सनहरूले पढ्नुपर्छ `kwargs.get("input")` होइन `kwargs.get("messages")`. Responses API ले संवाद इतिहासका लागि `input` प्रयोग गर्छ।
13. **वातावरणीय भेरिएबलको नामकरण**: Azure Identity SDK ले प्रयोग गर्छ `AZURE_CLIENT_ID` (होइन `AZURE_OPENAI_CLIENT_ID`) का लागि `ManagedIdentityCredential(client_id=...)`. परीक्षणमा नाम बदल्नुहोस्, `.env` फाइलहरू, एप सेटिङहरू र Bicep/पूर्वाधारमा।
14. **`max_output_tokens` न्यूनतम 16 हो**: Azure OpenAI ले 16 भन्दा कम मानहरू अस्वीकार गर्छ र `400 integer_below_min_value`त्रुटि दिन्छ। प्रयोग गर्नुहोस् `50` परीक्षणका लागि, `1000`+ उत्पादनका लागि। पुरानो `max_tokens` मा यस्तो न्यूनतम सीमा थिएन।
15. **`tenant_id` का लागि `AzureDeveloperCliCredential`**: Azure OpenAI स्रोत फरक टेनन्टमा हुँदा, तपाईंले **अनिवार्य रूपमा** पठाउनुपर्छ `tenant_id` स्पष्ट रूपमा — `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`। यो नगर्दा प्रमाणपत्रले चुपचाप गलत टेनन्ट प्रयोग गर्छ र फर्काउँछ `401`.
16. **स्ट्रिमिङमा दर सीमाहरू फरक तरिकाले देखिन्छन्**: Chat Completions मा, 429 ले सामान्यतया स्ट्रिम सुरु हुनै दिँदैनथ्यो। Responses API स्ट्रिमिङमा 429 त्रुटि हुन सक्छ **स्ट्रिमको बीचमै** — async iterator ले अपवाद उठाउँछ। स्ट्रिमिङ लुपलाई सधैँ यसमा बेर्नुहोस् `try/except` र त्रुटिको JSON लाइन पठाउनुहोस्, ताकि फ्रन्टएन्डले यसलाई सहज रूपमा सम्हाल्न सकोस्।
17. **वेब एपहरूका लागि स्ट्रिमिङ त्रुटि व्यवस्थापन अनिवार्य छ**: ढाँचा `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` महत्त्वपूर्ण छ। यो नभए SSE/JSONL स्ट्रिम कुनै पनि सर्भर-पक्षको त्रुटिमा चुपचाप बन्द हुन्छ र फ्रन्टएन्ड अड्किन्छ।
18. **उपकरणका परिभाषाहरू समतल ढाँचामा हुनुपर्छ**: Responses API ले अपेक्षा गर्छ `{"type": "function", "name": ..., "parameters": ...}` — Chat Completions को नेस्टेड ढाँचा होइन `{"type": "function", "function": {"name": ..., "parameters": ...}}`। फङ्सन कल गर्ने कोडमा माइग्रेसन गर्दा हुने यो सबैभन्दा सामान्य गल्ती हो।
19. **`pydantic_function_tool()` असंगत छ**: यो `openai.pydantic_function_tool()` हेल्परले अझै पुरानो नेस्टेड ढाँचा बनाउँछ। यसलाई प्रयोग नगर्नुहोस् `responses.create()`सँग। उपकरण स्किमा आफैँ परिभाषित गर्नुहोस् वा आउटपुटलाई समतल बनाउनुहोस्।
20. **उपकरणका नतिजाहरूमा `function_call_output`, होइन `role: tool`**: उपकरण कार्यान्वयन गरेपछि थप्नुहोस् `{"type": "function_call_output", "call_id": ..., "output": ...}` — होइन `{"role": "tool", "tool_call_id": ..., "content": ...}`सहायकको उपकरण अनुरोधका लागि प्रयोग गर्नुहोस् `messages.extend(response.output)` — म्यानुअल `{"role": "assistant", "tool_calls": [...]}` शब्दकोश।
21. **`strict: true` आवश्यक पर्छ `required` + `additionalProperties: false`**: प्रयोग गर्दा `strict: true` उपकरणमा प्रत्येक गुण `required` एरेमा सूचीबद्ध हुनुपर्छ र `additionalProperties` हुनुपर्छ `false`। यीमध्ये कुनै एक छुटेमा 400 त्रुटि आउँछ।
22. **फङ्सन कल ID का निश्चित उपसर्गहरू हुन्छन्**: few-shot `function_call` वस्तुहरू दिँदा `input`त्यो `id` फिल्डको सुरुवात `fc_` र `call_id` फिल्डको सुरुवात `call_` (उदाहरणका लागि, `"id": "fc_example1", "call_id": "call_example1"`)। पुरानो Chat Completions `call_` को उपसर्ग प्रयोग गर्दा `id` अस्वीकार गरिन्छ।
23. **GitHub Models ले Responses API लाई समर्थन गर्दैन**: यदि एपमा GitHub Models को कोड पथ छ (`base_url` तर्फ निर्देशित `models.github.ai` वा `models.inference.ai.azure.com`)त्यसलाई पूरै हटाउनुहोस्। माइग्रेट गर्ने कुनै उपाय छैन — Azure OpenAI, OpenAI वा मिल्दो स्थानीय एन्डपोइन्टमा स्विच गर्नुहोस्।
24. **सामग्री फिल्टर त्रुटिको बडी संरचना परिवर्तन भएको छ**: Chat Completions का त्रुटिहरूमा `error.body["innererror"]["content_filter_result"]` (एकवचन)Responses API का त्रुटिहरूमा `error.body["content_filters"][0]["content_filter_results"]` (बहुवचन, एरेभित्र)। `innererror` यसमा सीधै पहुँच गर्ने कोडले `innererror` उत्पन्न गर्नेछ `KeyError` चल्ने क्रममा — माइग्रेसन गर्दा यो सजिलै छुट्न सक्छ, किनकि सामग्री फिल्टर सक्रिय हुँदा मात्र यो देखिन्छ। माइग्रेसन गर्दा सधैँ `innererror` खोज्नुहोस्।
25. **कच्चा HTTP कलहरूका URL र बडी पुनर्लेखन गर्नुपर्छ**: Azure OpenAI REST लाई सिधै कल गर्ने एपहरूले (मार्फत `requests`, `httpx`, `aiohttp`) प्रयोग गरेर `/openai/deployments/{name}/chat/completions?api-version=...` मा स्विच गर्नुपर्छ `/openai/v1/responses`अनुरोधको बडीमा `input` को सट्टा `messages`आवश्यक पर्छ `max_output_tokens` र `store`र `api-version` क्वेरी प्यारामिटर हटाइएको छ। प्रतिक्रिया बडीको पाठ `output[0].content[0].text` — **मा छ,** `output_text`जुन SDK को सुविधाका लागि उपलब्ध गराइएको प्रपर्टी हो र कच्चा REST JSON मा हुँदैन।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->