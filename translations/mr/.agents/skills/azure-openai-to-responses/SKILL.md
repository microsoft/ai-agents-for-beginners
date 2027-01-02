---
name: azure-openai-to-responses
license: MIT
---
# Azure OpenAI Chat Completions वरून Responses API मध्ये Python अॅप्स स्थलांतरित करा

> **अधिकृत मार्गदर्शन — तंतोतंत अनुसरण करा**
>
> ही कौशल्य-मार्गदर्शिका Azure OpenAI Chat Completions वापरणाऱ्या Python कोडबेसचे
> एकत्रित Responses API मध्ये स्थलांतर करते. या सूचनांचे तंतोतंत पालन करा.
> पॅरामीटर मॅपिंगचा अंदाज लावू नका किंवा API चे आकार स्वतःहून तयार करू नका.

---

## सक्रिय होण्याच्या अटी

वापरकर्त्याची इच्छा असल्यास हे कौशल्य सक्रिय करा:
- Python अॅप Azure OpenAI Chat Completions वरून Responses API मध्ये स्थलांतरित करणे
- Azure OpenAI साठी Python OpenAI SDK वापर नवीनतम API रचनेवर अद्ययावत करणे
- Azure वर Responses आवश्यक असलेल्या GPT-5 किंवा त्याहून नवीन मॉडेल्ससाठी Python कोड तयार करणे
- यावरून स्विच करणे `AzureOpenAI`/`AsyncAzureOpenAI` मानक `OpenAI`/`AsyncOpenAI` v1 endpoint असलेल्या क्लायंटकडे
- यांच्याशी संबंधित अवमूल्यनाच्या सूचना दुरुस्त करणे `AzureOpenAI` कन्स्ट्रक्टर किंवा `api_version`

---

## ⚠️ मॉडेल सुसंगतता — आधी तपासा

> **स्थलांतर करण्यापूर्वी, तुमचे Azure OpenAI डिप्लॉयमेंट Responses API ला समर्थन देते याची पडताळणी करा.**

### 1. तुमच्या डिप्लॉयमेंटची स्मोक चाचणी घ्या (सर्वात जलद)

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

> **टीप**: `max_output_tokens` यासाठी किमान **16 असणे आवश्यक आहे** Azure OpenAI वर. 16 पेक्षा कमी मूल्ये 400 त्रुटी देतात. स्मोक चाचण्यांसाठी 50+ वापरा.

यातून 404 मिळाल्यास, डिप्लॉयमेंटचे मॉडेल अद्याप Responses ला समर्थन देत नाही — खालील संदर्भ तपासा किंवा समर्थित मॉडेलसह पुन्हा डिप्लॉय करा.

### 2. तुमच्या प्रदेशात उपलब्ध मॉडेल्स तपासा (शिफारस केलेले)

तुमच्या विशिष्ट प्रदेशात Responses API समर्थनासह काय उपलब्ध आहे हे पाहण्यासाठी अंगभूत मॉडेल सुसंगतता साधन चालवा:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

हे Azure ARM वरून थेट माहिती मिळवते आणि सुसंगतता मॅट्रिक्स दाखवते — कोणती मॉडेल्स Responses, संरचित आउटपुट, साधने इत्यादींना समर्थन देतात. परिणाम मर्यादित करण्यासाठी `--filter gpt-5.1,gpt-5.2` वापरा किंवा `--json` स्क्रिप्टिंगसाठी वापरा.

### 3. मॉडेल समर्थनाचा संपूर्ण संदर्भ

- **थेट क्वेरी**: `python migrate.py models` (वर पहा — प्रदेशानुसार विशिष्ट, नेहमी अद्ययावत)
- **उपलब्धता पाहा**: [मॉडेल सारांश तक्ता आणि प्रदेशातील उपलब्धता](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **द्रुत प्रारंभ आणि मार्गदर्शन**: **https://aka.ms/openai/start**

### ⚠️ जुन्या मॉडेल्सच्या मर्यादा

> **इशारा**: जुनी मॉडेल्स (यापूर्वीची मॉडेल्स `gpt-4.1`) Responses API ची सर्व वैशिष्ट्ये पूर्णपणे समर्थित नसण्याची शक्यता आहे.
>
> जुन्या मॉडेल्सच्या ज्ञात मर्यादा:
> - **`reasoning` पॅरामीटर**: अनेक non-reasoning मॉडेल्सवर समर्थित नाही. मूळ कोडमध्ये आधीपासून असल्यासच `reasoning` स्थलांतर करा.
> - **`seed` पॅरामीटर**: Responses API मध्ये अजिबात समर्थित नाही — सर्व विनंत्यांमधून काढून टाका.
> - **याद्वारे संरचित आउटपुट `text.format`**: जुन्या मॉडेल्सकडून `strict: true` JSON स्कीमा विश्वसनीयपणे लागू होतीलच याची खात्री नसते.
> - **साधनांचे व्यवस्थापन**: GPT-5+ अंतर्गत तर्काचा भाग म्हणून साधन कॉल्सचे व्यवस्थापन करते. Responses वरील जुनी मॉडेल्सही काम करतात, परंतु त्यांच्यात हे सखोल एकत्रीकरण नसते.
> - **Temperature मर्यादा**: यावर स्थलांतर करताना `gpt-5`, temperature वगळणे किंवा `1`वर सेट करणे आवश्यक आहे. जुन्या मॉडेल्सवर अशी मर्यादा नाही.

### O-सिरीजची reasoning मॉडेल्स (o1, o3-mini, o3, o4-mini)

O-सिरीज मॉडेल्सवर पॅरामीटरसंबंधी विशेष मर्यादा आहेत. O-सिरीज मॉडेल्सना लक्ष्य करणारे अॅप्स स्थलांतरित करताना:

- **`temperature`**: हे असणे आवश्यक आहे `1` (किंवा वगळलेले). O-सिरीज मॉडेल्स इतर मूल्ये स्वीकारत नाहीत.
- **`max_completion_tokens` → `max_output_tokens`**: Azure-विशिष्ट `max_completion_tokens` याचा वापर करणाऱ्या अॅप्सनी त्याऐवजी `max_output_tokens`वापरले पाहिजे. उच्च मूल्ये सेट करा (4096+) कारण reasoning tokens मर्यादेत मोजले जातात.
- **`reasoning_effort`**: अॅप वापरत असल्यास `reasoning_effort` (low/medium/high), ते तसेच ठेवा — Responses API O-सिरीज मॉडेल्ससाठी या पॅरामीटरला समर्थन देते.
- **स्ट्रीमिंगचे वर्तन**: O-सिरीज मॉडेल्स मजकूर delta इव्हेंट्स देण्यापूर्वी reasoning पूर्ण होईपर्यंत आउटपुट बफर करू शकतात. स्ट्रीमिंग तरीही कार्य करते, परंतु पहिला `response.output_text.delta` GPT मॉडेल्सच्या तुलनेत अधिक विलंबाने येऊ शकतो.
- **`top_p`**: O-सिरीजवर समर्थित नाही — असल्यास काढून टाका.
- **साधनांचा वापर**: O-सिरीज मॉडेल्स Responses API द्वारे GPT मॉडेल्सप्रमाणेच साधनांना समर्थन देतात, परंतु साधन कॉल्सचे व्यवस्थापन मॉडेलनुसार बदलते.

**कृती — मॉडेलबद्दल आगाऊ सल्ला**: स्कॅन टप्प्यात, अॅप कोणते मॉडेल लक्ष्य करते ते तपासा (डिप्लॉयमेंटची नावे, env vars, कॉन्फिगरेशन). मॉडेल हे यापूर्वीचे असल्यास `gpt-4.1` (gpt-4.1+ नाही), वापरकर्त्याला आगाऊ सांगा:
- सध्याच्या मॉडेलवर मूलभूत मजकूर, चॅट, स्ट्रीमिंग आणि साधनांसाठी स्थलांतर कार्य करेल.
- नवीन मॉडेल्स (`gpt-5.1`, `gpt-5.2`) साधनांचे उत्तम व्यवस्थापन, संरचित आउटपुटची अंमलबजावणी, reasoning आणि विविध प्रदेशांतील उपलब्धता देतात.
- तयार झाल्यावर त्यांनी आपले डिप्लॉयमेंट अपग्रेड करण्याचा विचार करावा — यामुळे स्थलांतर थांबत नाही.

मॉडेलच्या आवृत्तीच्या आधारावर स्थलांतर रोखू नका किंवा नकार देऊ नका. हा सल्ला केवळ माहितीसाठी आहे.

### GitHub Models Responses API ला समर्थन देत नाही

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) Responses API ला समर्थन देत नाही.**

कोडबेसमध्ये GitHub Models साठी कोडचा मार्ग असल्यास (याचा शोध घ्या `base_url` याकडे निर्देश करणारे `models.github.ai` किंवा `models.inference.ai.azure.com`), **ते पूर्णपणे काढून टाका** स्थलांतरादरम्यान. Responses API साठी Azure OpenAI, OpenAI किंवा सुसंगत स्थानिक endpoint आवश्यक आहे (उदा., Responses समर्थनासह Ollama).

स्कॅनदरम्यानची कृती:
- GitHub Models चे कोणतेही कोड मार्ग काढून टाकण्यासाठी चिन्हांकित करा.

---

## फ्रेमवर्क स्थलांतर

अनेक अॅप्स OpenAI च्या वर उच्च-स्तरीय फ्रेमवर्क वापरतात. अशा अॅप्सचे स्थलांतर करताना, केवळ अंतर्निहित OpenAI कॉल्सच नव्हे तर फ्रेमवर्कचे स्वतःचे API बदलते.

### Microsoft Agent Framework (MAF)

**आधी तुमची MAF आवृत्ती तपासा** — तुम्ही MAF 1.0.0+ वर आहात की 1.0.0 पूर्वीच्या बीटा/rc. वर, यावर स्थलांतर अवलंबून आहे

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **आधीपासूनच Responses API वापरते** — स्थलांतराची गरज नाही. कोडबेसमध्ये जुने `OpenAIChatCompletionClient` (वापरले असल्यास, जे `chat.completions.create`)वापरते, ते याने बदला `OpenAIChatClient`.

| आधी | नंतर |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

तुमची आवृत्ती तपासण्यासाठी: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF 1.0.0 पूर्वीचे (बीटा/rc आवृत्त्या)

MAF च्या 1.0.0 पूर्वीच्या आवृत्त्यांमध्ये, `OpenAIChatClient` Chat Completions वापरत होते. यावर अपग्रेड करा `agent-framework-openai>=1.0.0` जिथे `OpenAIChatClient` डिफॉल्टनुसार Responses API वापरते.

इतर बदलांची गरज नाही — `Agent` आणि साधनांचे API तसेच राहतात.

### LangChain (`langchain-openai`)

जोडा `use_responses_api=True` यामध्ये `ChatOpenAI()`. तसेच प्रतिसादाचा ॲक्सेस यावरून बदला `.content` यावर `.text`.

| आधी | नंतर |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

पूर्ण आधीचे/आणि नंतरचे कोड उदाहरणांसाठी, पहा [cheat-sheet.md](./references/cheat-sheet.md).

---

## फ्रंटएंड स्थलांतर मार्गदर्शन

> **Responses API ही सर्व्हर-साइडची बाब आहे.** तुमचे Python बॅकएंड स्थलांतरित करा; बॅकएंड फक्त विनंती पुढे पाठवत नसेल तर फ्रंटएंडचा HTTP करार बदलू नये — अशा वेळी भाषांतराचा एक स्तर काढून टाकण्यासाठी Responses विनंतीची रचना स्वीकारण्याचा विचार करा. फ्रंटएंड क्लायंट-साइड की वापरून OpenAI ला थेट कॉल करत असल्यास, ते कॉल आधी बॅकएंडकडे हलवा.

### `@microsoft/ai-chat-protocol` अवमूल्यित

हे `@microsoft/ai-chat-protocol` npm पॅकेज अवमूल्यित झाले आहे आणि त्याऐवजी [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream)वापरावे. फ्रंटएंडमध्ये ते आढळल्यास:

1. CDN script tag बदला:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. काढून टाका `AIChatProtocolClient` इन्स्टॅन्शिएशन (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. बदला `client.getStreamedCompletion(messages)` थेट `fetch()` बॅकएंड स्ट्रीमिंग endpoint ला कॉल करून.
4. बदला `for await (const response of result)` याने `for await (const chunk of readNDJSONStream(response.body))`.
5. प्रॉपर्टीचा ॲक्सेस यावरून बदला `response.delta.content` / `response.error` यावर `chunk.delta.content` / `chunk.error`.

---

## उद्दिष्टे

- Azure OpenAI साठी Chat Completions किंवा जुने Completions वापरणाऱ्या सर्व Python कॉल साइट्सची यादी करा.
- Python कोडबेससाठी स्थलांतर योजना आणि क्रम सुचवा.
- Responses API वर स्विच करण्यासाठी सुरक्षित, कमीत कमी संपादने लागू करा.
- Responses आउटपुट स्कीमा वापरण्यासाठी कॉलर अद्ययावत करा; बॅकवर्ड-कॉम्पॅटिबिलिटी रॅपर नकोत.
- चाचण्या चालवा/लिंट तपासा; स्थलांतरामुळे उद्भवलेल्या किरकोळ समस्या दुरुस्त करा.
- लहान, पुनरावलोकनास सोपे बदलांचे संच तयार करा आणि diff सह अंतिम सारांश द्या (कमिट करू नका).

---

## सुरक्षा नियम

- फक्त git workspace मधील फाइल्समध्ये बदल करा. त्याबाहेर कधीही लिहू नका.
- बॅकवर्ड-कॉम्पॅटिबिलिटी शिम्स ठेवू नका; कोडचे स्थलांतर नवीन API रचनेवर करा.
- कालबाह्य/संक्रमण टिप्पण्या किंवा बॅकअप फाइल्स ठेवू नका.
- आधी स्ट्रीमिंग वापरले असल्यास त्याचा अर्थ कायम ठेवा; अन्यथा नॉन-स्ट्रीमिंग वापरा.
- मंजुरी मोडमध्ये असल्यास, कमांड किंवा नेटवर्क कॉल चालवण्यापूर्वी मंजुरी मागा.
- चालवू नका `git add`/`git commit`/`git push`; फक्त working-tree मधील संपादने करा.

---

## पायरी 0: Azure OpenAI क्लायंट स्थलांतर (पूर्वअट)

कोडबेसमध्ये `AzureOpenAI` किंवा `AsyncAzureOpenAI` कन्स्ट्रक्टर वापरले असल्यास, आधी मानक `OpenAI` / `AsyncOpenAI` कन्स्ट्रक्टरकडे स्थलांतर करा. Azure-विशिष्ट कन्स्ट्रक्टर अवमूल्यित आहेत `openai>=1.108.1`.

### v1 API मार्ग का?

नवीन `/openai/v1` endpoint मानक `OpenAI()` क्लायंट वापरतो, `AzureOpenAI()`ऐवजी; यासाठी `api_version` पॅरामीटरची गरज नाही आणि OpenAI तसेच Azure OpenAI या दोन्हींसाठी तो सारखाच कार्य करतो. समान क्लायंट कोड भविष्यासाठी सज्ज आहे — आवृत्ती व्यवस्थापनाची गरज नाही.

### मुख्य बदल

| आधी | नंतर |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | पूर्णपणे काढून टाका |

### स्वच्छता तपासणीसूची

- काढून टाका `api_version` क्लायंट तयार करताना दिलेला argument.
- काढून टाका `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` यांमधील environment variables `.env`, app settings आणि Bicep/infra फाइल्स.
- नाव बदला `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` मध्ये `.env`, app settings, Bicep/infra आणि चाचणी fixtures मध्ये (Azure Identity SDK ची मानक पद्धत).
- याची खात्री करा `openai>=1.108.1` मध्ये `requirements.txt` किंवा `pyproject.toml`.

### पर्यावरण व्हेरिएबलचे स्थलांतर

| जुना env var | कृती | टिपा |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **काढून टाका** | v1 endpoint सह `api_version` आवश्यक नाही |
| `AZURE_OPENAI_API_VERSION` | **काढून टाका** | वरीलप्रमाणेच |
| `AZURE_OPENAI_CLIENT_ID` | **नाव बदला** → `AZURE_CLIENT_ID` | यासाठीची Azure Identity SDK ची मानक पद्धत `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **ठेवा** | तरीही आवश्यक आहे `base_url` तयार करण्यासाठी |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **ठेवा** | म्हणून वापरले जाते `model` पॅरामीटर म्हणून `responses.create` |
| `AZURE_OPENAI_API_KEY` | **ठेवा** | म्हणून वापरले जाते `api_key` की-आधारित प्रमाणीकरणासाठी |

क्लायंट सेटअपच्या कोड उदाहरणांसाठी (सिंक, असिंक, EntraID, API की, मल्टी-टेनंट), पहा [cheat-sheet.md](./references/cheat-sheet.md).

---

## पायरी 1: जुने कॉल साइट्स शोधा

चालवा [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) स्थलांतर आवश्यक असलेल्या सर्व कॉल साइट्स शोधण्यासाठी स्क्रिप्ट:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

किंवा हे शोध स्वतः चालवा — प्रत्येक जुळणी स्थलांतराचे लक्ष्य आहे:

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

### अनुमानाधारित नियम (शोध आणि पुनर्लेखन)

- **Chat Completions क्लायंट**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Azure क्लायंट कन्स्ट्रक्टर**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **साधने**: नेस्टेड स्वरूपातील function-calling साधनांच्या व्याख्या (`{"type": "function", "function": {"name": ...}}`) Responses च्या सपाट स्वरूपात रूपांतरित करा (`{"type": "function", "name": ...}`); वापरा `tool_choice`; साधनांचे परिणाम `{"type": "function_call_output", "call_id": ..., "output": ...}` आयटम म्हणून परत द्या (म्हणून नाही `{"role": "tool", ...}`).
- **साधनांचे round-trip व्यवहार**: मॉडेल function calls परत करते तेव्हा, जोडा `response.output` संभाषणातील आयटम (मॅन्युअल `{"role": "assistant", "tool_calls": [...]}` dict), नंतर जोडा `function_call_output` प्रत्येक निकालासाठी आयटम.
- **Few-shot साधन उदाहरणे**: संभाषणात हार्डकोड केलेली साधन-कॉल उदाहरणे असल्यास, त्यांचे रूपांतर करा `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` आयटममध्ये. IDs ची सुरुवात याने झाली पाहिजे `fc_`.
- **`pydantic_function_tool()`**: हा helper अजूनही जुना nested format तयार करतो आणि तो **सुसंगत नाही** याच्याशी `responses.create()`. मॅन्युअल tool definitions किंवा flattening wrapper वापरून बदला.
- **अनेक टर्न**: अॅपमध्ये संभाषणाचा इतिहास कायम ठेवा; मागील turns यांद्वारे पाठवा `input` आयटम.
- **स्वरूपन**: Chat चे top-level `response_format` याने बदला `text.format` Responses मध्ये. प्रमाणित आकार: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **Content items**: Chat `content[].type: "text"` Responses ने बदला `content[].type: "input_text"` वापरकर्ता/system turns साठी.
- **Image content items**: Chat `content[].type: "image_url"` Responses ने बदला `content[].type: "input_image"`. `image_url` field बदलून nested object `{"url": "..."}` एक सपाट string होते. आधीची/नंतरची उदाहरणे cheat sheet मध्ये पहा.
- **Reasoning effort**: **फक्त ते स्थलांतरित करा `reasoning` जर ते आधीपासून मूळ कोडमध्ये असेल**.
- **Content filter त्रुटी हाताळणी**: त्रुटीच्या body ची रचना बदलली आहे. Chat Completions मध्ये वापरले होते `error.body["innererror"]["content_filter_result"]` (एकवचनी); Responses API मध्ये वापरले जाते `error.body["content_filters"][0]["content_filter_results"]` (अॅरेमधील अनेकवचनी). याचा प्रवेश करणारा कोड `innererror` त्रुटी देईल `KeyError`. नवीन path वापरण्यासाठी पुन्हा लिहा.
- **Raw HTTP calls**: अॅप थेट Azure OpenAI REST API ला कॉल करत असल्यास (द्वारे `requests`, `httpx`, इत्यादी.) वापरून `/openai/deployments/{name}/chat/completions?api-version=...`, पुन्हा लिहून वापरा `/openai/v1/responses`. विनंतीचा body बदलतो: `messages` → `input`, जोडा `max_output_tokens` आणि `store: false`, काढा `api-version` query param. प्रतिसादाचा body बदलतो: `choices[0].message.content` → `output[0].content[0].text` (टीप: `output_text` ही SDK ची सोयीची property आहे; raw REST JSON मध्ये ती नसते).

---

## पायरी 2: स्थलांतर लागू करा

### स्थलांतराच्या नोंदी (Chat Completions → Responses)

- **स्थलांतर का करावे**: Responses हा मजकूर, साधने आणि streaming साठी एकत्रित API आहे; Chat Completions जुना पर्याय आहे. GPT-5 सह सर्वोत्तम कामगिरीसाठी Responses आवश्यक आहे.
- **HTTP**: Azure endpoint यावरून बदलतो `/openai/deployments/{name}/chat/completions` याकडे `/openai/v1/responses`.
- **Fields**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` तसेच राहते.
- **स्वरूपन**: `response_format` → `text.format` योग्य object सह
- **Content items**: Chat `content[].type: "text"` Responses ने बदला `content[].type: "input_text"` system/आणि user turns साठी.
- **Image content items**: Chat `content[].type: "image_url"` Responses ने बदला `content[].type: "input_image"`. याचे `image_url` field यावरून `{"image_url": {"url": "..."}}` यामध्ये सपाट करा `{"image_url": "..."}` (एक साधा string — HTTPS URL किंवा `data:image/...;base64,...` data URI).

### पॅरामीटर मॅपिंग संदर्भ

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (आयटमचा अॅरे) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (object) |
| `temperature` | `temperature` (बदल नाही) |
| `stop` | `stop` (बदल नाही) |
| `frequency_penalty` | `frequency_penalty` (बदल नाही) |
| `presence_penalty` | `presence_penalty` (बदल नाही) |
| `tools` / function-calling | `tools` (बदल नाही) |
| `seed` | **काढून टाका** (समर्थित नाही) |
| `store` | `store` (यावर सेट करा `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (सपाट string) |

संपूर्ण आधीच्या/नंतरच्या कोड उदाहरणांसाठी, पहा [cheat-sheet.md](./references/cheat-sheet.md).

चाचणी इन्फ्रास्ट्रक्चर स्थलांतरासाठी (mocks, snapshots, assertions), पहा [test-migration.md](./references/test-migration.md).

त्रुटी आणि संभाव्य अडचणींच्या निवारणासाठी, पहा [troubleshooting.md](./references/troubleshooting.md).

---

## डेटा राखून ठेवणे आणि स्थिती

- सेट करा `store: false` सर्व Responses विनंत्यांवर.
- मागील message IDs किंवा सर्व्हरवर साठवलेल्या संदर्भावर अवलंबून राहू नका; स्थिती क्लायंटकडे व्यवस्थापित ठेवा आणि metadata कमीत कमी ठेवा.

---

## स्वीकृती निकष

### कोड-स्तरीय अटी (सर्व उत्तीर्ण झाले पाहिजेत)

- [ ] यासाठी एकही जुळणारा परिणाम नाही `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` स्थलांतरित फाइल्समध्ये.
- [ ] यासाठी एकही जुळणारा परिणाम नाही `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — सर्व constructors वापरतात `OpenAI`/`AsyncOpenAI` v1 endpoint सह.
- [ ] यासाठी एकही जुळणारा परिणाम नाही `rg "models\.github\.ai|models\.inference\.ai\.azure"` — GitHub Models कोड मार्ग काढून टाकले आहेत.
- [ ] यासाठी एकही जुळणारा परिणाम नाही `rg "OpenAIChatCompletionClient"` — MAF 1.0.0+ कोड वापरतो `OpenAIChatClient` (जो Responses API वापरतो). 1.0.0 पूर्वीच्या आवृत्तीत, यावर upgrade करा `agent-framework-openai>=1.0.0`.
- [ ] सर्व `ChatOpenAI(...)` कॉलमध्ये हे समाविष्ट आहे `use_responses_api=True`.
- [ ] यासाठी एकही जुळणारा परिणाम नाही `rg "choices\[0\]"` — सर्व प्रतिसाद प्रवेश वापरतात `resp.output_text` किंवा Responses output schema.
- [ ] नाही `response_format` top level वर; सर्व structured output वापरते `text={"format": {...}}`.
- [ ] `openai>=1.108.1` आणि `azure-identity` यामध्ये `requirements.txt` किंवा `pyproject.toml`; dependencies पुन्हा स्थापित केल्या आहेत.
- [ ] `store=False` प्रत्येकावर सेट करा `responses.create` कॉल.
- [ ] नाही `api_version` क्लायंट तयार करताना; `AZURE_OPENAI_API_VERSION` env files आणि infra मधून काढले आहे.

### चाचणी इन्फ्रास्ट्रक्चरच्या अटी (सर्व उत्तीर्ण झाले पाहिजेत)

- [ ] यासाठी एकही जुळणारा परिणाम नाही `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] यासाठी एकही जुळणारा परिणाम नाही `rg "_azure_ad_token_provider" tests/` — assertions अद्ययावत करून तपासतात `isinstance(client, AsyncOpenAI)` किंवा `base_url`.
- [ ] यासाठी एकही जुळणारा परिणाम नाही `rg "prompt_filter_results|content_filter_results" tests/` — Azure-विशिष्ट filter mocks काढून टाकले आहेत.
- [ ] Mock fixtures वापरतात `kwargs.get("input")` नाही `kwargs.get("messages")`.
- [ ] Snapshot / golden files Responses streaming आकारानुसार अद्ययावत केल्या आहेत (नाही `choices[0]`, `function_call`, `logprobs`, इत्यादी.).
- [ ] `pytest` सर्व चाचणी अद्ययावत केल्यानंतर शून्य अपयशांसह उत्तीर्ण होते.

### वर्तनविषयक अटी (स्वतः तपासा किंवा test harness द्वारे पडताळा)

- [ ] **मूलभूत completion**: streaming नसलेला `responses.create` रिकामा नसलेला प्रतिसाद देतो `output_text`.
- [ ] **Stream समानता**: मूळ कोडमध्ये streaming वापरले असल्यास, स्थलांतरित कोड streaming करतो आणि `response.output_text.delta` रिकामे नसलेले deltas असलेल्या events देतो.
- [ ] **Structured output**: वापरत असल्यास `text.format` यासह `json_schema`, `json.loads(resp.output_text)` यशस्वी होते आणि schema शी जुळते.
- [ ] **Tool-call loop**: साधने वापरली असल्यास, मॉडेल tool calls देते, अॅप त्यांची अंमलबजावणी करते आणि पाठपुराव्याची विनंती अंतिम प्रतिसाद देते `output_text` (अनंत loop नाही).
- [ ] **Async समानता**: जर `AsyncAzureOpenAI` वापरले असेल, तर `AsyncOpenAI` यासह समतुल्य काम करते `await`.
- [ ] **त्रुटी दर**: नवीन 400 त्रुटी नाहीत/401/स्थलांतरापूर्वीच्या आधाररेषेच्या तुलनेत 404 त्रुटी.

### डिलिव्हरेबल्स

- सारांशात संपादित फाइल्स, जुन्या call sites ची आधीची/नंतरची संख्या आणि पुढील पायऱ्या समाविष्ट आहेत.
- बदल फक्त working tree मधील संपादने आहेत (कोणतेही commits नाहीत).

---

## SDK आवृत्तीच्या आवश्यकता

| पॅकेज | किमान आवृत्ती |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | नवीनतम (EntraID प्रमाणीकरणासाठी) |

---

## संदर्भ

- [Cheat Sheet — सर्व कोड snippets](./references/cheat-sheet.md)
- [चाचणी स्थलांतर — mocks, snapshots, assertions](./references/test-migration.md)
- [समस्यानिवारण — त्रुटी, जोखीम तक्ता, संभाव्य अडचणी](./references/troubleshooting.md)
- [detect_legacy.py — स्वयंचलित scanner](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Azure OpenAI Starter Kit](https://aka.ms/openai/start)
- [Azure OpenAI Responses API दस्तऐवज](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Azure OpenAI API आवृत्ती जीवनचक्र](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [OpenAI Responses API संदर्भ](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->