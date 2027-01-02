# সমস্যা সমাধান, ঝুঁকির সারণি ও সতর্কতা

## ৪০০ ত্রুটি সমাধান

| ত্রুটি | সমাধান |
|-------|-----|
| `missing_required_parameter: tools[0].name` | টুলের সংজ্ঞায় পুরোনো Chat Completions-এর নেস্টেড ফরম্যাট ব্যবহার করা হয়েছে | এভাবে সমতল করুন: `{"type": "function", "function": {"name": ...}}` থেকে `{"type": "function", "name": ..., "parameters": ...}` — name, description, parameters শীর্ষ স্তরে থাকবে |
| `unknown_parameter: input[N].tool_calls` | একাধিক টার্নের টুল ফলাফলে পুরোনো Chat Completions ফরম্যাট ব্যবহার করা হয়েছে | এটি প্রতিস্থাপন করুন `{"role": "assistant", "tool_calls": [...]}` + `{"role": "tool", ...}` দিয়ে `response.output` items + `{"type": "function_call_output", "call_id": ..., "output": ...}` |
| `invalid_function_parameters: 'required' is required` | `strict: true` tool অনুপস্থিত `required` অ্যারে | যখন `strict: true`, সব প্রপার্টি অবশ্যই তালিকাভুক্ত থাকতে হবে `required` এবং `additionalProperties: false` সেট করা থাকতে হবে |
| `invalid_function_parameters: 'additionalProperties' is required` | `strict: true` tool অনুপস্থিত `additionalProperties: false` | যোগ করুন `"additionalProperties": false` parameters অবজেক্টে |
| `invalid input[N].id: Expected an ID that begins with 'fc'` | Few-shot function_call ID-এর উপসর্গ ভুল | Function call ID অবশ্যই শুরু হতে হবে `fc_` (যেমন, `fc_example1`), নয় `call_` |
| `missing_required_parameter: text.format.name` | যোগ করুন `"name"` format dict-এ key (যেমন, `"name": "Output"`) |
| `invalid_type: text.format` | নিশ্চিত করুন `text.format` একটি dict, যাতে আছে `type`, `name`, `strict`, `schema` keys — string নয় |
| `invalid input content type` | ব্যবহার করুন `input_text`/`output_text` Chat-এর পরিবর্তে content types `text` |
| `invalid input content type` (image) | Image content এখনও ব্যবহার করে `"type": "image_url"` | পরিবর্তন করুন `"type": "input_image"` |
| `Expected object, got string` এর জন্য `image_url` | `image_url` এখনও একটি নেস্টেড অবজেক্ট `{"url": "..."}` | সাধারণ string-এ সমতল করুন: `"image_url": "https://..."` অথবা `"image_url": "data:image/...;base64,..."` |
| `integer below minimum value` এর জন্য `max_output_tokens` | সর্বনিম্ন হলো **16** Azure OpenAI-তে। পরীক্ষার জন্য 50+ এবং প্রোডাকশনের জন্য 1000+ ব্যবহার করুন। |
| `429 Too Many Requests` স্ট্রিমিং চলাকালে | রেট-লিমিট হলে। স্ট্রিমিংকে এই দিয়ে মোড়ান `try/except`, ফ্রন্টএন্ডে error JSON দিন, ব্যাকঅফ প্রয়োগ করুন/পুনঃচেষ্টা। |
| `KeyError: 'innererror'` কনটেন্ট ফিল্টার ত্রুটিতে | Responses API-তে কনটেন্ট ফিল্টারের ত্রুটি বডির কাঠামো বদলেছে | Chat Completions-এ ব্যবহৃত হতো `error.body["innererror"]["content_filter_result"]`; Responses API ব্যবহার করে `error.body["content_filters"][0]["content_filter_results"]` (বহুবচন, একটি অ্যারের ভেতরে). সব `innererror` অ্যাক্সেস পুনর্লিখন করুন। |

---

## মাইগ্রেশনের ঝুঁকির সারণি

| লক্ষণ | সম্ভাব্য ভুল | সমাধান |
|---------|---------------|-----|
| খালি `output_text` / ছাঁটা প্রতিক্রিয়া | `max_output_tokens` reasoning মডেলের জন্য খুব কম | সেট করুন `max_output_tokens=1000` বা তার বেশি — reasoning token-ও সীমার মধ্যে গণ্য হয় |
| `400 invalid_type: text.format` | পাস করা হয়েছে `response_format` string হিসেবে, `text.format` dict-এর পরিবর্তে | ব্যবহার করুন `text={"format": {"type": "json_schema", "name": "...", "strict": True, "schema": {...}}}` |
| `404 Not Found` এর জন্য `/openai/v1/responses` | ভুল `base_url` — অনুপস্থিত `/openai/v1/` প্রত্যয় | নিশ্চিত করুন `base_url=f"{endpoint}/openai/v1/"` (শেষে স্ল্যাশসহ) |
| `401 Unauthorized` এতে স্যুইচ করার পরে `OpenAI()` | `api_key` সেট করা হয়নি বা token provider সঠিকভাবে পাস করা হয়নি | EntraID-এর জন্য: `api_key=token_provider` (কলযোগ্য ফাংশনটি). API key-এর জন্য: `api_key=os.environ["AZURE_OPENAI_API_KEY"]` |
| মডেল ফেরত দেয় `deployment not found` | `model` param আপনার Azure deployment name-এর সঙ্গে মেলে না | ব্যবহার করুন `model=os.environ["AZURE_OPENAI_DEPLOYMENT"]` — এটি deployment name, model name নয় |
| `json.loads(resp.output_text)` ত্রুটি দেয় `JSONDecodeError` | Schema প্রয়োগ করা হয়নি বা মডেল strict JSON সমর্থন করে না | নিশ্চিত করুন `"strict": True` schema-তে আছে, এবং মডেল structured output সমর্থন করে কি না যাচাই করুন |
| স্ট্রিমিংয়ে কোনো `delta` event পাওয়া যায় না | ভুল event type পরীক্ষা করা হচ্ছে | ফিল্টার করুন `event.type == "response.output_text.delta"`, Chat-এর নয় `chat.completion.chunk` |
| `400` মাইগ্রেশনের পরে image input-এ ত্রুটি | Image content type আপডেট করা হয়নি | পরিবর্তন করুন `"type": "image_url"` → `"type": "input_image"` এবং সাধারণ string-এ সমতল করুন `"image_url": {"url": "..."}` → `"image_url": "..."` (সাধারণ string) |
| টুল কল অনন্ত লুপে চলে | পরবর্তী অনুরোধে টুলের ফলাফল অনুপস্থিত `input` | টুল চালানোর পরে, একটি `{"type": "function_call_output", "call_id": ..., "output": ...}` item যোগ করুন `input` পরবর্তী অনুরোধে |
| `temperature` GPT-5 বা o-series-এ ত্রুটি | স্পষ্ট `temperature` মান 1 ছাড়া অন্য | সরিয়ে ফেলুন `temperature` অথবা সেট করুন `1` GPT-5 এবং o-series মডেলের জন্য (o1, o3-mini, o3, o4-mini) |
| `top_p` o-series-এ ত্রুটি | `top_p` সমর্থিত নয় | সরিয়ে ফেলুন `top_p` o-series মডেল লক্ষ্য করলে |
| `max_completion_tokens` চেনা যায়নি | Azure-নির্দিষ্ট প্যারামিটার ব্যবহার করা হচ্ছে | প্রতিস্থাপন করুন `max_completion_tokens` দিয়ে `max_output_tokens`. o-series-এর জন্য 4096+ সেট করুন (reasoning token-ও সীমার মধ্যে গণ্য হয়). |
| খালি/o-series থেকে ছাঁটা আউটপুট | `max_output_tokens` খুব কম | O-series অভ্যন্তরীণভাবে reasoning token ব্যবহার করে। সেট করুন `max_output_tokens=4096` বা তার বেশি — 500–1000 নয়। |
| `400 integer_below_min_value` এর জন্য `max_output_tokens` | 16-এর কম মান | Azure OpenAI বাধ্যতামূলক করে `max_output_tokens >= 16`. স্মোক টেস্টের জন্য 50+ এবং প্রোডাকশনের জন্য 1000+ ব্যবহার করুন। |
| `429 Too Many Requests` স্ট্রিম চলাকালে | Azure OpenAI রেট-লিমিট করেছে | ত্রুটি সামলানোর ব্যবস্থা না থাকলে স্ট্রিম নীরবে ভেঙে যায়। সর্বদা `async for event in await coroutine:` মোড়ান `try/except` এবং দিন `{"error": str(e)}` ফ্রন্টএন্ডে। |
| `AzureDeveloperCliCredential` → `CredentialUnavailableError` | ভুল tenant অথবা লগ ইন করা নেই | স্পষ্টভাবে পাস করুন `tenant_id=os.getenv("AZURE_TENANT_ID")` স্থানীয়ভাবে চালান `azd auth login --tenant <tenant-id>` । |
| `404 Not Found` GitHub Models ব্যবহার করা হচ্ছে (`models.github.ai`) | GitHub Models Responses API সমর্থন করে না | GitHub Models-এর কোড পথ সম্পূর্ণ সরিয়ে ফেলুন। Azure OpenAI, OpenAI অথবা সামঞ্জস্যপূর্ণ স্থানীয় endpoint ব্যবহার করুন (যেমন, Responses সমর্থনসহ Ollama). |
| MAF `OpenAIChatCompletionClient` এখনও Chat Completions ব্যবহার করছে | 1.0.0+ সংস্করণে পুরোনো MAF client ব্যবহার করা হচ্ছে | MAF 1.0.0+-এ, `OpenAIChatClient` ডিফল্টভাবে Responses API ব্যবহার করে। প্রতিস্থাপন করুন `OpenAIChatCompletionClient` দিয়ে `OpenAIChatClient`. 1.0.0-এর আগের সংস্করণের জন্য, আপগ্রেড করুন `agent-framework-openai>=1.0.0`. |
| LangChain agent খালি ফলাফল দেয় বা tool call-এ ব্যর্থ হয় | `ChatOpenAI` Responses API ব্যবহার করছে না | যোগ করুন `use_responses_api=True` এতে `ChatOpenAI(...)`. এছাড়াও পরিবর্তন করুন `.content` → `.text` response message-এ। |
| `KeyError: 'innererror'` কনটেন্ট ফিল্টারের ত্রুটি হ্যান্ডলারে | Responses API-তে ত্রুটি বডির কাঠামো বদলেছে | পুনর্লিখন করুন `error.body["innererror"]["content_filter_result"]["jailbreak"]` → `error.body["content_filters"][0]["content_filter_results"]["jailbreak"]`. `innererror` wrapper আর নেই; কনটেন্ট ফিল্টারের বিবরণ এখন শীর্ষ-স্তরের `content_filters` অ্যারে, যেখানে আছে `content_filter_results` (বহুবচন) প্রতিটি এন্ট্রির ভেতরে। |
| Raw HTTP কল `/openai/deployments/.../chat/completions` 404 ফেরত দেয় | পুরোনো Chat Completions REST endpoint | URL পুনর্লিখন করুন `/openai/v1/responses`. অনুরোধের body-তে পরিবর্তন করুন: `messages` → `input`, যোগ করুন `max_output_tokens` + `store: false`, সরান `api-version` query param। প্রতিক্রিয়া পার্সিংয়ে পরিবর্তন করুন: `choices[0].message.content` → `output[0].content[0].text` (মনে রাখবেন: `output_text` একটি SDK convenience property, raw REST JSON-এ নেই). |

---

## সতর্কতা

1. আগে যদি কথোপকথনের অবস্থা পরিচালনায় Chat Completions ব্যবহার করে থাকেন, Responses-এর মাধ্যমে নিজের অবস্থা স্পষ্টভাবে পরিচালনা করুন।
2. অগ্রাধিকার দিন `max_output_tokens` পুরোনো `max_tokens`.
3. এ মাইগ্রেট করার সময় `gpt-5`, নিশ্চিত করুন `temperature` উল্লেখ করা হয়নি অথবা সেট করা আছে `1`.
4. Chat প্রতিস্থাপন করুন `content[].type: "text"` Responses দিয়ে `content[].type: "input_text"` ব্যবহারকারীর//system ইনপুটের জন্য।
5. এর জন্য `text.format`একটি উপযুক্ত dict দিন (যেমন, `{"type": "json_schema", "name": "Output", "schema": ..., "strict": True}`), সাধারণ string নয়।
6. প্যারামিটারটি `seed` Responses-এ সমর্থিত নয়; অনুরোধ থেকে এটি সরিয়ে ফেলুন।
7. **Reasoning**: শুধু অন্তর্ভুক্ত করুন `reasoning` যদি মূল কোডে এটি আগে থেকেই ব্যবহৃত হয়ে থাকে। যোগ করবেন না `reasoning` যেসব API কলে এটি ছিল না—অনেক non-reasoning মডেল এই প্যারামিটার সমর্থন করে না।
8. **`max_output_tokens` আকার নির্ধারণ**: reasoning মডেলের জন্য (GPT-5-mini, GPT-5, o-series), ব্যবহার করুন `max_output_tokens=4096` বা তার বেশি — 50–1000 নয়। দৃশ্যমান আউটপুট তৈরি করার আগে মডেলটি অভ্যন্তরীণভাবে reasoning token ব্যবহার করে; সীমা খুব কম হলে প্রতিক্রিয়া ছাঁটা বা ফাঁকা হতে পারে।
9. **O-series `max_completion_tokens`**: মূল কোডে যদি ব্যবহার করা হয়ে থাকে `max_completion_tokens` (o-series-এর জন্য Azure-নির্দিষ্ট), প্রতিস্থাপন করুন `max_output_tokens`. Responses API গ্রহণ করে না `max_completion_tokens`.
10. **O-series `reasoning_effort`**: মূল কোডে যদি ব্যবহার করা হয় `reasoning_effort` (low/medium/high), তাহলে Responses API কলে এটিতে মাইগ্রেট করুন `reasoning={"effort": "<value>"}` ।
11. **O-series স্ট্রিমিং বিলম্ব**: আউটপুট তৈরির আগে O-series মডেলগুলো অভ্যন্তরীণ reasoning করে। স্ট্রিমিংয়ের সময় প্রথম `response.output_text.delta` event আসার আগে বেশি বিলম্ব হবে বলে আশা করুন। এটি স্বাভাবিক—মডেলটি reasoning করছে, আটকে যায়নি।
9. **`_azure_ad_token_provider` আর নেই**: `AsyncOpenAI` / `OpenAI` এর কোনো `_azure_ad_token_provider` attribute নেই। এই attribute-এ অ্যাক্সেস করা পরীক্ষা বা কোড ব্যর্থ হবে `AttributeError`। Token provider পাস করা হয় `api_key` হিসেবে এবং client object-এ এটি পরিদর্শন করা যায় না।
10. **Snapshot / golden file**: পরীক্ষা স্যুটে snapshot testing থাকলে, **সব** Chat Completions streaming-এর কাঠামো থাকা snapshot file (`choices[0]`, `content_filter_results`, `function_call`, ইত্যাদি) নতুন Responses কাঠামো অনুযায়ী আপডেট করতে হবে। এটি সহজেই চোখ এড়িয়ে যায় এবং snapshot assertion ব্যর্থ হয়।
11. **Mock monkeypatch পথ**: monkeypatch লক্ষ্যটি বদলে যায় `openai.resources.chat.AsyncCompletions.create` → `openai.resources.responses.AsyncResponses.create` (অথবা `Responses.create` sync-এর জন্য)। পুরোনো পথ ব্যবহার করলে নীরবে কিছুই হয় না—mock আর intercept করবে না, ফলে পরীক্ষা আসল API-তে যাবে বা ব্যর্থ হবে।
12. **`input` নয় `messages`**: Mock ফাংশনগুলোকে পড়তে হবে `kwargs.get("input")` নয় `kwargs.get("messages")`. Responses API ব্যবহার করে `input` কথোপকথনের ইতিহাসের জন্য।
13. **Env var-এর নামকরণ**: Azure Identity SDK ব্যবহার করে `AZURE_CLIENT_ID` (নয় `AZURE_OPENAI_CLIENT_ID`) এর জন্য `ManagedIdentityCredential(client_id=...)`. পরীক্ষায়, `.env` file, app settings এবং Bicep/অবকাঠামোতে নাম পরিবর্তন করুন।
14. **`max_output_tokens` সর্বনিম্ন 16**: Azure OpenAI 16-এর নিচের মান প্রত্যাখ্যান করে, ত্রুটিসহ `400 integer_below_min_value`. ব্যবহার করুন `50` স্মোক টেস্টের জন্য, `1000`+ প্রোডাকশনের জন্য। পুরোনো `max_tokens` এমন কোনো সর্বনিম্ন সীমা ছিল না।
15. **`tenant_id` এর জন্য `AzureDeveloperCliCredential`**: Azure OpenAI resource অন্য tenant-এ থাকলে, আপনি **অবশ্যই** পাস করবেন `tenant_id` স্পষ্টভাবে — `AzureDeveloperCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID"))`. তা না হলে credential নীরবে ভুল tenant ব্যবহার করে এবং ফেরত দেয় `401`.
16. **স্ট্রিমিংয়ে রেট-লিমিট ভিন্নভাবে দেখা দেয়**: Chat Completions-এ 429 সাধারণত স্ট্রিম শুরু হতে বাধা দিত। Responses API স্ট্রিমিংয়ে 429 ঘটতে পারে **স্ট্রিম চলাকালে** — async iterator একটি exception তোলে। স্ট্রিমিং লুপকে সর্বদা মোড়ান `try/except` এবং একটি error JSON লাইন দিন, যাতে ফ্রন্টএন্ড এটি সুন্দরভাবে সামলাতে পারে।
17. **ওয়েব অ্যাপের জন্য স্ট্রিমিং ত্রুটি সামলানো বাধ্যতামূলক**: প্যাটার্নটি `try: async for event in await coroutine: ... except Exception as e: yield json.dumps({"error": str(e)})` গুরুত্বপূর্ণ। এটি না থাকলে SSE/JSONL stream যেকোনো সার্ভার-সাইড ত্রুটিতে নীরবে বন্ধ হয়ে যায় এবং ফ্রন্টএন্ড আটকে থাকে।
18. **টুলের সংজ্ঞায় সমতল ফরম্যাট ব্যবহার করতে হবে**: Responses API প্রত্যাশা করে `{"type": "function", "name": ..., "parameters": ...}` — Chat Completions-এর নেস্টেড `{"type": "function", "function": {"name": ..., "parameters": ...}}`ফরম্যাট নয়। function-calling কোডে এটিই সবচেয়ে সাধারণ মাইগ্রেশন ত্রুটি।
19. **`pydantic_function_tool()` সামঞ্জস্যপূর্ণ নয়**: টি `openai.pydantic_function_tool()` helper এখনও পুরোনো নেস্টেড ফরম্যাট তৈরি করে। এটি ব্যবহার করবেন না `responses.create()`এর সঙ্গে। টুল schema নিজে সংজ্ঞায়িত করুন অথবা আউটপুট সমতল করুন।
20. **টুলের ফলাফলে ব্যবহার করুন `function_call_output`, নয় `role: tool`**: টুল কার্যকর করার পরে যোগ করুন `{"type": "function_call_output", "call_id": ..., "output": ...}` — নয় `{"role": "tool", "tool_call_id": ..., "content": ...}`। সহকারীর টুল অনুরোধের জন্য ব্যবহার করুন `messages.extend(response.output)` — ম্যানুয়াল `{"role": "assistant", "tool_calls": [...]}` ডিক্ট. নয়
21. **`strict: true` প্রয়োজন `required` + `additionalProperties: false`**: ব্যবহার করার সময় `strict: true` কোনো টুলে, প্রতিটি প্রপার্টি অবশ্যই তালিকাভুক্ত থাকতে হবে `required` অ্যারেতে এবং `additionalProperties` হতে হবে `false`। যেকোনো একটি অনুপস্থিত থাকলে 400 ত্রুটি হয়।
22. **ফাংশন কল আইডির নির্দিষ্ট প্রিফিক্স থাকে**: ফিউ-শট `function_call` আইটেম `input`-এ, `id` ফিল্ডটি শুরু হতে হবে `fc_` এবং `call_id` ফিল্ডটি শুরু হতে হবে `call_` (যেমন, `"id": "fc_example1", "call_id": "call_example1"`)। পুরোনো Chat Completions `call_` প্রিফিক্স ব্যবহার করে `id` প্রত্যাখ্যান করা হয়।
23. **GitHub Models Responses API সমর্থন করে না**: অ্যাপে যদি GitHub Models-এর কোনো কোড পাথ থাকে (`base_url` যা নির্দেশ করে `models.github.ai` অথবা `models.inference.ai.azure.com`), সেটি পুরোপুরি সরিয়ে ফেলুন। মাইগ্রেশনের কোনো পথ নেই — Azure OpenAI, OpenAI, অথবা সামঞ্জস্যপূর্ণ কোনো স্থানীয় এন্ডপয়েন্টে স্যুইচ করুন।
24. **কনটেন্ট ফিল্টার ত্রুটির বডির কাঠামো বদলে গেছে**: Chat Completions-এর ত্রুটিতে ব্যবহৃত হতো `error.body["innererror"]["content_filter_result"]` (একবচন)। Responses API-এর ত্রুটিতে ব্যবহৃত হয় `error.body["content_filters"][0]["content_filter_results"]` (বহুবচন, একটি অ্যারের ভেতরে)। `innererror` কি আর নেই। সরাসরি `innererror` অ্যাক্সেস করা কোড রানটাইমে `KeyError` ত্রুটি তৈরি করবে — মাইগ্রেশনের সময় এটি সহজেই চোখ এড়িয়ে যেতে পারে, কারণ কনটেন্ট ফিল্টার সক্রিয় হলেই কেবল এটি দেখা দেয়। মাইগ্রেশনের সময় অবশ্যই খুঁজে দেখুন `innererror` ।
25. **কাঁচা HTTP কলের URL ও বডি পুনর্লিখন করতে হবে**: যেসব অ্যাপ সরাসরি Azure OpenAI REST-কে কল করে (এর মাধ্যমে `requests`, `httpx`, `aiohttp`) ব্যবহার করে `/openai/deployments/{name}/chat/completions?api-version=...` এ স্যুইচ করতে হবে `/openai/v1/responses`। রিকোয়েস্ট বডিতে ব্যবহার করা হয় `input` এর বদলে `messages`প্রয়োজন হয় `max_output_tokens` এবং `store`, আর `api-version` কোয়েরি প্যারামিটারটি বাদ দেওয়া হয়। রেসপন্স বডির টেক্সট থাকে `output[0].content[0].text` — **এ নয়** `output_text`-এ, যা SDK-এর একটি সুবিধাজনক প্রপার্টি, কাঁচা REST JSON-এ এটি থাকে না।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->