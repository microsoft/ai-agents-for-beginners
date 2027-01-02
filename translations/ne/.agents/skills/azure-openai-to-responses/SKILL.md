---
name: azure-openai-to-responses
license: MIT
---
# Azure OpenAI Chat Completions बाट Responses API मा Python एपहरू माइग्रेट गर्नुहोस्

> **आधिकारिक निर्देशन — ठ्याक्कै पालना गर्नुहोस्**
>
> यो सीपले Azure OpenAI Chat Completions प्रयोग गर्ने Python कोडबेसहरूलाई
> एकीकृत Responses API मा माइग्रेट गर्छ। यी निर्देशनहरू ठ्याक्कै पालना गर्नुहोस्।
> प्यारामिटरहरूको म्यापिङ आफैँ नबनाउनुहोस् वा API को बनावट कल्पना नगर्नुहोस्।

---

## सक्रिय हुने अवस्था

प्रयोगकर्ताले निम्नमध्ये कुनै काम गर्न चाहेमा यो सीप सक्रिय गर्नुहोस्:
- Python एपलाई Azure OpenAI Chat Completions बाट Responses API मा माइग्रेट गर्नुहोस्
- Azure OpenAI मा नवीनतम API ढाँचाअनुसार Python OpenAI SDK को प्रयोग अद्यावधिक गर्नुहोस्
- Azure मा Responses आवश्यक पर्ने GPT-5 वा त्यसपछिका मोडेलहरूका लागि Python कोड तयार गर्नुहोस्
- बाट परिवर्तन गर्नुहोस् `AzureOpenAI`/`AsyncAzureOpenAI` मा जाने मानक `OpenAI`/`AsyncOpenAI` v1 endpoint भएको क्लाइन्टमा
- यससँग सम्बन्धित अवमूल्यन चेतावनीहरू समाधान गर्नुहोस् `AzureOpenAI` कन्स्ट्रक्टरहरू वा `api_version`

---

## ⚠️ मोडेल अनुकूलता — पहिले जाँच गर्नुहोस्

> **माइग्रेट गर्नुअघि, तपाईंको Azure OpenAI डिप्लोयमेन्टले Responses API समर्थन गर्छ कि गर्दैन पुष्टि गर्नुहोस्.**

### १. डिप्लोयमेन्टको प्रारम्भिक परीक्षण गर्नुहोस् (सबैभन्दा छिटो)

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

> **ध्यान दिनुहोस्**: `max_output_tokens` को न्यूनतम मान **१६ हो** Azure OpenAI मा। १६ भन्दा कम मानले ४०० त्रुटि दिन्छ। प्रारम्भिक परीक्षणका लागि ५० वा सोभन्दा बढी प्रयोग गर्नुहोस्।

यसले 404 फर्काएमा, डिप्लोयमेन्टको मोडेलले अझै Responses समर्थन गर्दैन — तलको सन्दर्भ जाँच्नुहोस् वा समर्थित मोडेलसहित पुनः डिप्लोय गर्नुहोस्।

### २. आफ्नो क्षेत्रमा उपलब्ध मोडेलहरू जाँच्नुहोस् (सिफारिस गरिएको)

तपाईंको विशिष्ट क्षेत्रमा Responses API समर्थनसहित के उपलब्ध छ हेर्न, निर्मित मोडेल अनुकूलता उपकरण चलाउनुहोस्:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

यसले Azure ARM लाई प्रत्यक्ष सोधपुछ गरी अनुकूलता म्याट्रिक्स देखाउँछ — कुन मोडेलहरूले Responses, संरचित आउटपुट, उपकरणहरू आदि समर्थन गर्छन्। नतिजा सीमित गर्न `--filter gpt-5.1,gpt-5.2` प्रयोग गर्नुहोस् वा स्क्रिप्टिङका लागि `--json` प्रयोग गर्नुहोस्।

### ३. मोडेल समर्थनको पूर्ण सन्दर्भ

- **प्रत्यक्ष सोधपुछ**: `python migrate.py models` (माथि हेर्नुहोस् — क्षेत्रअनुसार फरक हुन्छ र सधैँ अद्यावधिक हुन्छ)
- **उपलब्धता हेर्नुहोस्**: [मोडेलको सारांश तालिका र क्षेत्रगत उपलब्धता](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **द्रुत सुरुवात र मार्गदर्शन**: **https://aka.ms/openai/start**

### ⚠️ पुराना मोडेलका सीमितताहरू

> **चेतावनी**: पुराना मोडेलहरूले (भन्दा अघिका `gpt-4.1`) Responses API का सबै सुविधाहरू पूर्ण रूपमा समर्थन नगर्न सक्छन्।
>
> पुराना मोडेलका ज्ञात सीमितताहरू:
> - **`reasoning` प्यारामिटर**: धेरै गैर-रिजनिङ मोडेलमा समर्थित छैन। मूल कोडमा पहिले नै भएमा मात्र `reasoning` माइग्रेट गर्नुहोस्।
> - **`seed` प्यारामिटर**: Responses API मा पटक्कै समर्थित छैन — सबै अनुरोधबाट हटाउनुहोस्।
> - **यसद्वारा संरचित आउटपुट `text.format`**: पुराना मोडेलहरूले `strict: true` JSON स्किमा भरपर्दो रूपमा लागू नगर्न सक्छन्।
> - **उपकरण समन्वय**: GPT-5+ ले आन्तरिक रिजनिङको भागका रूपमा उपकरण कलहरू समन्वय गर्छ। Responses प्रयोग गर्ने पुराना मोडेलहरू पनि चल्छन्, तर यो गहिरो एकीकरण हुँदैन।
> - **तापक्रमसम्बन्धी सर्तहरू**: मा माइग्रेट गर्दा `gpt-5`, तापक्रम हटाउनुपर्छ वा `1`मा सेट गर्नुपर्छ। पुराना मोडेलमा यस्तो सर्त छैन।

### O-श्रृङ्खलाका रिजनिङ मोडेलहरू (o1, o3-mini, o3, o4-mini)

O-श्रृङ्खलाका मोडेलहरूमा विशिष्ट प्यारामिटर सीमितताहरू छन्। O-श्रृङ्खलाका मोडेल लक्षित गर्ने एपहरू माइग्रेट गर्दा:

- **`temperature`**: यो `1` (वा हटाइएको हुनुपर्छ)। O-श्रृङ्खलाका मोडेलहरूले अन्य मान स्वीकार गर्दैनन्।
- **`max_completion_tokens` → `max_output_tokens`**: Azure-विशिष्ट `max_completion_tokens` प्रयोग गर्ने एपहरूले `max_output_tokens`मा परिवर्तन गर्नुपर्छ। उच्च मान सेट गर्नुहोस् (4096+) किनकि रिजनिङ टोकनहरू पनि सीमाभित्र गनिन्छन्।
- **`reasoning_effort`**: यदि एपले `reasoning_effort` (low/medium/high)प्रयोग गर्छ भने, यसलाई यथावत् राख्नुहोस् — Responses API ले O-श्रृङ्खलाका मोडेलका लागि यो प्यारामिटर समर्थन गर्छ।
- **स्ट्रिमिङ व्यवहार**: टेक्स्ट डेल्टा इभेन्ट पठाउनुअघि रिजनिङ पूरा नहुँदासम्म O-श्रृङ्खलाका मोडेलहरूले आउटपुट रोकिराख्न सक्छन्। स्ट्रिमिङ चल्छ, तर पहिलो `response.output_text.delta` GPT मोडेलको तुलनामा ढिलो आउन सक्छ।
- **`top_p`**: O-श्रृङ्खलामा समर्थित छैन — भएमा हटाउनुहोस्।
- **उपकरण प्रयोग**: O-श्रृङ्खलाका मोडेलहरूले GPT मोडेलहरूजस्तै Responses API मार्फत उपकरणहरू समर्थन गर्छन्, तर उपकरण कल समन्वयको गुणस्तर मोडेलअनुसार फरक हुन्छ।

**कारबाही — मोडेलबारे अग्रिम जानकारी**: स्क्यान चरणमा, एपले कुन मोडेल लक्षित गरेको छ जाँच्नुहोस् (डिप्लोयमेन्टका नाम, वातावरणीय चर, कन्फिगरेसन)। यदि मोडेल `gpt-4.1` (gpt-4.1+ होइन)भन्दा पुरानो भए, प्रयोगकर्तालाई अग्रिम रूपमा भन्नुहोस्:
- हालको मोडेलमा आधारभूत टेक्स्ट, च्याट, स्ट्रिमिङ र उपकरणका लागि माइग्रेसन चल्नेछ।
- नयाँ मोडेलहरूले (`gpt-5.1`, `gpt-5.2`) उपकरण समन्वय, संरचित आउटपुटको कार्यान्वयन, रिजनिङ र विभिन्न क्षेत्रहरूमा उपलब्धतामा सुधार दिन्छन्।
- तयार हुँदा उनीहरूले आफ्नो डिप्लोयमेन्ट अपग्रेड गर्ने विचार गर्नुपर्छ — यसले माइग्रेसन रोक्दैन।

मोडेल संस्करणका आधारमा माइग्रेट गर्न रोक्नु वा अस्वीकार गर्नु हुँदैन। यो जानकारीमूलक सल्लाह मात्र हो।

### GitHub Models ले Responses API समर्थन गर्दैन

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) ले Responses API समर्थन गर्दैन.**

यदि कोडबेसमा GitHub Models कोड पथ छ भने (खोज्नुहोस् `base_url` जसले संकेत गर्छ `models.github.ai` वा `models.inference.ai.azure.com`), **यसलाई पूरै हटाउनुहोस्** माइग्रेसनका क्रममा। Responses API का लागि Azure OpenAI, OpenAI, वा उपयुक्त स्थानीय endpoint आवश्यक हुन्छ (उदाहरणका लागि, Responses समर्थन भएको Ollama).

स्क्यानका क्रममा गर्ने काम:
- हटाउनुपर्ने GitHub Models कोड पथहरू चिनाउनुहोस्।

---

## फ्रेमवर्क माइग्रेसन

धेरै एपहरूले OpenAI माथि उच्च-स्तरीय फ्रेमवर्क प्रयोग गर्छन्। यस्ता एपहरू माइग्रेट गर्दा, परिवर्तन OpenAI को अन्तर्निहित कलहरूमा मात्र होइन, फ्रेमवर्कको आफ्नै API मा पनि हुन्छ।

### Microsoft Agent Framework (MAF)

**पहिले आफ्नो MAF संस्करण जाँच्नुहोस्** — माइग्रेसन तपाईं MAF 1.0.0+ मा हुनुहुन्छ वा 1.0.0 भन्दा अघिको बेटा/rc मा हुनुहुन्छ भन्नेमा निर्भर हुन्छ।

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **पहिल्यै Responses API प्रयोग गर्छ** — माइग्रेसन आवश्यक छैन। यदि कोडबेसले पुरानो `OpenAIChatCompletionClient` (प्रयोग गर्छ, जसले `chat.completions.create`)प्रयोग गर्छ भने, त्यसलाई यसले प्रतिस्थापन गर्नुहोस् `OpenAIChatClient`.

| पहिले | पछि |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

आफ्नो संस्करण जाँच्न: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF 1.0.0 भन्दा पुरानो (बेटा/rc संस्करणहरू)

MAF 1.0.0 भन्दा अघिका संस्करणमा, `OpenAIChatClient` ले Chat Completions प्रयोग गर्थ्यो। यसमा अपग्रेड गर्नुहोस् `agent-framework-openai>=1.0.0` जहाँ `OpenAIChatClient` पूर्वनिर्धारित रूपमा Responses API प्रयोग गर्छ।

अरू कुनै परिवर्तन आवश्यक छैन — `Agent` र उपकरणका API उस्तै रहन्छन्।

### LangChain (`langchain-openai`)

थप्नुहोस् `use_responses_api=True` लाई `ChatOpenAI()`. साथै, प्रतिक्रियाको पहुँचलाई यहाँबाट अद्यावधिक गर्नुहोस् `.content` मा `.text`.

| पहिले | पछि |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

पूर्ण पहिले-/पछि कोड उदाहरणका लागि, हेर्नुहोस् [cheat-sheet.md](./references/cheat-sheet.md).

---

## फ्रन्टएन्ड माइग्रेसन मार्गदर्शन

> **Responses API सर्भर-साइडको विषय हो.** आफ्नो Python ब्याकएन्ड माइग्रेट गर्नुहोस्; ब्याकएन्डले केवल अनुरोध अगाडि पठाउने काम मात्र नगरेसम्म फ्रन्टएन्डको HTTP सम्झौता परिवर्तन नगर्नुहोस् — त्यस्तो अवस्थामा, अनुवादको तह हटाउन Responses अनुरोधको ढाँचा अपनाउने विचार गर्नुहोस्। यदि फ्रन्टएन्डले क्लाइन्ट-साइड कुञ्जी प्रयोग गरेर OpenAI लाई सीधै कल गर्छ भने, ती कलहरू पहिले ब्याकएन्डमा सार्नुहोस्।

### `@microsoft/ai-chat-protocol` अवमूल्यन

यो `@microsoft/ai-chat-protocol` npm प्याकेज अवमूल्यन गरिएको छ र यसको सट्टा [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream)प्रयोग गर्नुपर्छ। फ्रन्टएन्डमा यो भेटिएमा:

1. CDN स्क्रिप्ट ट्याग बदल्नुहोस्:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
२. यो हटाउनुहोस् `AIChatProtocolClient` इन्स्ट्यान्सिएसन (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. यसलाई बदल्नुहोस् `client.getStreamedCompletion(messages)` सिधा `fetch()` ब्याकएन्ड स्ट्रिमिङ endpoint मा गरिने कलले।
4. यसलाई बदल्नुहोस् `for await (const response of result)` यसले `for await (const chunk of readNDJSONStream(response.body))`.
5. गुणको पहुँचलाई यहाँबाट अद्यावधिक गर्नुहोस् `response.delta.content` / `response.error` मा `chunk.delta.content` / `chunk.error`.

---

## लक्ष्यहरू

- Azure OpenAI विरुद्ध Chat Completions वा पुरानो Completions प्रयोग गर्ने सबै Python कल-साइटहरू सूचीकृत गर्नुहोस्।
- Python कोडबेसका लागि माइग्रेसन योजना र क्रम प्रस्ताव गर्नुहोस्।
- Responses API मा रूपान्तरण गर्न सुरक्षित, न्यूनतम सम्पादनहरू लागू गर्नुहोस्।
- Responses आउटपुट स्किमाअनुसार नतिजा उपभोग गर्न कल गर्ने कोड अद्यावधिक गर्नुहोस्; पछाडिसँग अनुकूलता मिलाउने र्‍यापर नराख्नुहोस्।
- परीक्षणहरू/लिन्टहरू चलाउनुहोस्; माइग्रेसनले ल्याएका सामान्य त्रुटिहरू समाधान गर्नुहोस्।
- साना, समीक्षा गर्न मिल्ने परिवर्तन-समूहहरू तयार गर्नुहोस् र डिफसहित अन्तिम सारांश दिनुहोस् (कमिट नगर्नुहोस्).

---

## सुरक्षा सीमाहरू

- Git कार्यक्षेत्रभित्रका फाइल मात्र परिवर्तन गर्नुहोस्। बाहिर कहिल्यै नलेख्नुहोस्।
- पछाडिसँग अनुकूलता मिलाउने उपाय नराख्नुहोस्; कोडलाई नयाँ API ढाँचामा माइग्रेट गर्नुहोस्।
- हटाइएका वस्तुका अवशेषस्वरूप/रूपान्तरणसम्बन्धी टिप्पणी वा ब्याकअप फाइल नराख्नुहोस्।
- पहिले स्ट्रिमिङ प्रयोग गरिएको भए त्यसको व्यवहार जस्ताको तस्तै राख्नुहोस्; नभए स्ट्रिमिङ नगर्नुहोस्।
- स्वीकृति मोडमा आदेश वा नेटवर्क कल चलाउनुअघि स्वीकृति माग्नुहोस्।
- चलाउनु हुँदैन `git add`/`git commit`/`git push`; काम गर्ने ट्रीमा मात्र सम्पादन गर्नुहोस्।

---

## चरण ०: Azure OpenAI क्लाइन्ट माइग्रेसन (पूर्वापेक्षा)

कोडबेसले प्रयोग गर्छ भने `AzureOpenAI` वा `AsyncAzureOpenAI` कन्स्ट्रक्टरहरू, पहिले मानक `OpenAI` / `AsyncOpenAI` कन्स्ट्रक्टरहरूमा माइग्रेट गर्नुहोस्। Azure-विशिष्ट कन्स्ट्रक्टरहरूलाई अवमूल्यन गरिएको छ `openai>=1.108.1`.

### v1 API पथ किन?

नयाँ `/openai/v1` endpoint ले मानक `OpenAI()` क्लाइन्ट प्रयोग गर्छ, `AzureOpenAI()`को सट्टा; यसलाई `api_version` प्यारामिटर आवश्यक पर्दैन र OpenAI तथा Azure OpenAI दुवैमा उस्तै काम गर्छ। एउटै क्लाइन्ट कोड भविष्यका लागि पनि उपयुक्त छ — संस्करण व्यवस्थापन आवश्यक पर्दैन।

### मुख्य परिवर्तनहरू

| पहिले | पछि |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | पूरै हटाउनुहोस् |

### सफाइ जाँचसूची

- हटाउनुहोस् `api_version` क्लाइन्ट बनाउँदा दिइने आर्गुमेन्ट।
- हटाउनुहोस् `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` बाट वातावरणीय चरहरू `.env`, एप सेटिङहरू र Bicep/इन्फ्रा फाइलहरू।
- नाम परिवर्तन गर्नुहोस् `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` मा `.env`, एप सेटिङहरू, Bicep/इन्फ्रा र परीक्षण फिक्स्चरहरू (Azure Identity SDK को मानक प्रचलन).
- यो सुनिश्चित गर्नुहोस् `openai>=1.108.1` मा `requirements.txt` वा `pyproject.toml`.

### वातावरणीय चर माइग्रेसन

| पुरानो वातावरणीय चर | कारबाही | टिप्पणीहरू |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **हटाउनुहोस्** | v1 endpoint प्रयोग गर्दा `api_version` आवश्यक पर्दैन |
| `AZURE_OPENAI_API_VERSION` | **हटाउनुहोस्** | माथिको जस्तै |
| `AZURE_OPENAI_CLIENT_ID` | **नाम परिवर्तन गर्नुहोस्** → `AZURE_CLIENT_ID` | का लागि Azure Identity SDK को मानक प्रचलन `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **यथावत् राख्नुहोस्** | बनाउन अझै आवश्यक छ `base_url` को |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **यथावत् राख्नुहोस्** | को रूपमा प्रयोग गरिन्छ `model` प्यारामिटर `responses.create` |
| `AZURE_OPENAI_API_KEY` | **यथावत् राख्नुहोस्** | को रूपमा प्रयोग गरिन्छ `api_key` कुञ्जीमा आधारित प्रमाणीकरणका लागि |

क्लाइन्ट सेटअपका कोड उदाहरणहरूका लागि (सिङ्क, एसिङ्क, EntraID, API कुञ्जी, बहु-भाडावाला), हेर्नुहोस् [cheat-sheet.md](./references/cheat-sheet.md).

---

## चरण १: पुराना कल-साइटहरू पत्ता लगाउनुहोस्

चलाउनुहोस् [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) माइग्रेट गर्नुपर्ने सबै कल-साइटहरू पत्ता लगाउन स्क्रिप्ट:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

वा यी खोजहरू आफैँ चलाउनुहोस् — भेटिएको प्रत्येक मिलान माइग्रेसनको लक्ष्य हो:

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

### अनुमान गर्ने नियमहरू (पत्ता लगाउने र पुनर्लेखन गर्ने)

- **Chat Completions क्लाइन्ट**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Azure क्लाइन्ट कन्स्ट्रक्टरहरू**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **उपकरणहरू**: नेस्टेड ढाँचाका फङ्सन-कल उपकरण परिभाषाहरूलाई (`{"type": "function", "function": {"name": ...}}`) समतल Responses ढाँचामा रूपान्तरण गर्नुहोस् (`{"type": "function", "name": ...}`); प्रयोग गर्नुहोस् `tool_choice`; उपकरणका नतिजाहरू यस रूपमा फर्काउनुहोस् `{"type": "function_call_output", "call_id": ..., "output": ...}` आइटमहरू (होइन `{"role": "tool", ...}`).
- **उपकरणका राउन्ड-ट्रिपहरू**: मोडेलले function calls फर्काउँदा, थप्नुहोस् `response.output` संवादमा आइटमहरू (म्यानुअल `{"role": "assistant", "tool_calls": [...]}` डिक्ट), त्यसपछि थप्नुहोस् `function_call_output` प्रत्येक नतिजाका लागि आइटमहरू।
- **Few-shot उपकरणका उदाहरणहरू**: यदि संवादमा हार्डकोड गरिएका उपकरण कलका उदाहरणहरू छन् भने, तिनलाई रूपान्तरण गर्नुहोस् `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` आइटमहरू। ID हरूको सुरुवात हुनुपर्छ `fc_`.
- **`pydantic_function_tool()`**: यो हेल्परले अझै पुरानो नेस्टेड ढाँचा बनाउँछ र यो **मिल्दैन** सँग `responses.create()`। म्यानुअल उपकरण परिभाषा वा flattening wrapper प्रयोग गर्नुहोस्।
- **बहु-टर्न**: एपमा संवाद इतिहास कायम राख्नुहोस्; अघिल्ला टर्नहरू पठाउनुहोस् `input` आइटमहरू।
- **ढाँचा**: Chat को शीर्ष-स्तरको `response_format` लाई प्रतिस्थापन गर्नुहोस् `text.format` Responses मा। मानक संरचना: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **सामग्रीका आइटमहरू**: Chat लाई `content[].type: "text"` Responses ले प्रतिस्थापन गर्नुहोस् `content[].type: "input_text"` प्रयोगकर्ता/सिस्टम टर्नहरूका लागि।
- **छविको सामग्री आइटमहरू**: Chat लाई `content[].type: "image_url"` Responses ले प्रतिस्थापन गर्नुहोस् `content[].type: "input_image"`। `image_url` फिल्ड नेस्टेड वस्तुबाट परिवर्तन भएर `{"url": "..."}` सिधा स्ट्रिङ बन्छ। यसअघिका/र पछिका उदाहरणहरूका लागि cheat sheet हेर्नुहोस्।
- **Reasoning effort**: **त्यो पहिल्यै मूल कोडमा छ भने मात्र `reasoning` माइग्रेट गर्नुहोस्**.
- **सामग्री फिल्टर त्रुटि व्यवस्थापन**: त्रुटिको body संरचना परिवर्तन भएको छ। Chat Completions मा `error.body["innererror"]["content_filter_result"]` (एकवचन)प्रयोग हुन्थ्यो; Responses API मा `error.body["content_filters"][0]["content_filter_results"]` (एरेभित्र बहुवचन)प्रयोग हुन्छ। पहुँच गर्ने कोड `innererror` त्रुटि दिनेछ `KeyError`। नयाँ पथ प्रयोग हुने गरी पुनर्लेखन गर्नुहोस्।
- **कच्चा HTTP कलहरू**: यदि एपले Azure OpenAI REST API लाई सिधै कल गर्छ भने (मार्फत `requests`, `httpx`, आदि।) प्रयोग गर्दै `/openai/deployments/{name}/chat/completions?api-version=...`, यसमा पुनर्लेखन गर्नुहोस् `/openai/v1/responses`। अनुरोधको body परिवर्तन हुन्छ: `messages` → `input`, थप्नुहोस् `max_output_tokens` र `store: false`, हटाउनुहोस् `api-version` query param। प्रतिक्रियाको body परिवर्तन हुन्छ: `choices[0].message.content` → `output[0].content[0].text` (ध्यान दिनुहोस्: `output_text` SDK को सुविधाजनक property हो, जुन कच्चा REST JSON मा हुँदैन).

---

## चरण २: माइग्रेसन लागू गर्नुहोस्

### माइग्रेसनसम्बन्धी नोटहरू (Chat Completions → Responses)

- **माइग्रेट किन गर्ने**: Responses पाठ, उपकरण र streaming का लागि एकीकृत API हो; Chat Completions पुरानो हो। GPT-5 सँग उत्कृष्ट कार्यसम्पादनका लागि Responses आवश्यक छ।
- **HTTP**: Azure endpoint यसबाट परिवर्तन हुन्छ `/openai/deployments/{name}/chat/completions` यसमा `/openai/v1/responses`.
- **फिल्डहरू**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` यथावत् रहन्छ।
- **ढाँचा**: `response_format` → `text.format` उचित वस्तुसहित
- **सामग्रीका आइटमहरू**: Chat लाई प्रतिस्थापन गर्नुहोस् `content[].type: "text"` Responses ले `content[].type: "input_text"` सिस्टम/प्रयोगकर्ता टर्नहरूका लागि।
- **छविको सामग्री आइटमहरू**: Chat लाई प्रतिस्थापन गर्नुहोस् `content[].type: "image_url"` Responses ले `content[].type: "input_image"`। flatten गर्नुहोस् `image_url` फिल्डलाई `{"image_url": {"url": "..."}}` बाट `{"image_url": "..."}` (साधारण स्ट्रिङमा — HTTPS URL वा `data:image/...;base64,...` data URI).

### प्यारामिटर म्यापिङ सन्दर्भ

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (आइटमहरूको एरे) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (वस्तु) |
| `temperature` | `temperature` (अपरिवर्तित) |
| `stop` | `stop` (अपरिवर्तित) |
| `frequency_penalty` | `frequency_penalty` (अपरिवर्तित) |
| `presence_penalty` | `presence_penalty` (अपरिवर्तित) |
| `tools` / function-calling | `tools` (अपरिवर्तित) |
| `seed` | **हटाउनुहोस्** (समर्थित छैन) |
| `store` | `store` (यसमा सेट गरिएको `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (सादा स्ट्रिङ) |

अघिल्लो/पछिल्लो कोडका पूर्ण उदाहरणहरूका लागि हेर्नुहोस् [cheat-sheet.md](./references/cheat-sheet.md).

परीक्षण पूर्वाधार माइग्रेसनका लागि (mocks, snapshots, assertions)हेर्नुहोस् [test-migration.md](./references/test-migration.md).

समस्या निवारणका त्रुटि र ध्यान दिनुपर्ने कुराहरूका लागि हेर्नुहोस् [troubleshooting.md](./references/troubleshooting.md).

---

## डेटा अवधारण र अवस्था

- सेट गर्नुहोस् `store: false` सबै Responses अनुरोधहरूमा।
- अघिल्ला सन्देश ID वा सर्भरमा भण्डारण गरिएको सन्दर्भमा निर्भर नगर्नुहोस्; अवस्था क्लाइन्टद्वारा व्यवस्थापन गर्नुहोस् र मेटाडेटा न्यूनतम राख्नुहोस्।

---

## स्वीकृति मापदण्ड

### कोड-स्तरका जाँचद्वारहरू (सबै पास हुनुपर्छ)

- [ ] यसका कुनै पनि मेल नआउनु `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` माइग्रेट गरिएका फाइलहरूमा।
- [ ] यसका कुनै पनि मेल नआउनु `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — सबै constructors ले प्रयोग गर्छन् `OpenAI`/`AsyncOpenAI` v1 endpoint सँग।
- [ ] यसका कुनै पनि मेल नआउनु `rg "models\.github\.ai|models\.inference\.ai\.azure"` — GitHub Models का कोड पथहरू हटाइएका छन्।
- [ ] यसका कुनै पनि मेल नआउनु `rg "OpenAIChatCompletionClient"` — MAF 1.0.0+ कोडले प्रयोग गर्छ `OpenAIChatClient` (जसले Responses API प्रयोग गर्छ)। 1.0.0 भन्दा अघिको संस्करणमा, अपग्रेड गर्नुहोस् `agent-framework-openai>=1.0.0`.
- [ ] सबै `ChatOpenAI(...)` कलहरूमा समावेश हुन्छ `use_responses_api=True`.
- [ ] यसका कुनै पनि मेल नआउनु `rg "choices\[0\]"` — सबै प्रतिक्रिया पहुँचले प्रयोग गर्छ `resp.output_text` वा Responses को output schema।
- [ ] माथिल्लो स्तरमा `response_format` छैन; सबै संरचित output ले प्रयोग गर्छ `text={"format": {...}}`.
- [ ] `openai>=1.108.1` र `azure-identity` मध्ये `requirements.txt` वा `pyproject.toml`; निर्भरताहरू पुनः स्थापना गरिएको छ।
- [ ] `store=False` हरेकमा सेट गरिएको `responses.create` कल।
- [ ] क्लाइन्ट निर्माणमा `api_version` छैन; `AZURE_OPENAI_API_VERSION` परिवेश फाइल र पूर्वाधारबाट हटाइएको छ।

### परीक्षण पूर्वाधारका जाँचद्वारहरू (सबै पास हुनुपर्छ)

- [ ] यसका कुनै पनि मेल नआउनु `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] यसका कुनै पनि मेल नआउनु `rg "_azure_ad_token_provider" tests/` — जाँचहरूलाई जाँच्ने गरी अद्यावधिक गरिएको छ `isinstance(client, AsyncOpenAI)` वा `base_url`.
- [ ] यसका कुनै पनि मेल नआउनु `rg "prompt_filter_results|content_filter_results" tests/` — Azure-विशिष्ट filter mocks हटाइएका छन्।
- [ ] Mock fixtures ले प्रयोग गर्छन् `kwargs.get("input")` होइन `kwargs.get("messages")`.
- [ ] Snapshot / golden files लाई Responses streaming ढाँचाअनुसार अद्यावधिक गरिएको छ (छैन `choices[0]`, `function_call`, `logprobs`, आदि।).
- [ ] `pytest` सबै परीक्षण अद्यावधिक गरेपछि कुनै असफलताबिना पास हुन्छ।

### व्यवहारसम्बन्धी जाँचद्वारहरू (म्यानुअल रूपमा वा परीक्षण harness मार्फत प्रमाणित गर्नुहोस्)

- [ ] **आधारभूत completion**: streaming नभएको `responses.create` गैर-रिक्त नतिजा दिन्छ `output_text`.
- [ ] **Stream समानता**: मूल कोडले streaming प्रयोग गरेको भए, माइग्रेट गरिएको कोडले stream गर्छ र दिन्छ `response.output_text.delta` गैर-रिक्त delta भएका घटनाहरू।
- [ ] **संरचित output**: यदि प्रयोग गर्दै हुनुहुन्छ भने `text.format` सँग `json_schema`, `json.loads(resp.output_text)` सफल हुन्छ र schema सँग मेल खान्छ।
- [ ] **उपकरण-कल लूप**: उपकरणहरू प्रयोग भएमा, मोडेलले उपकरण कलहरू गर्छ, एपले ती कार्यान्वयन गर्छ, र त्यसपछिको अनुरोधले अन्तिम नतिजा फर्काउँछ `output_text` (अनन्त लूप हुँदैन).
- [ ] **Async समानता**: यदि `AsyncAzureOpenAI` प्रयोग गरिएको थियो भने, `AsyncOpenAI` यससँग समान विकल्प काम गर्छ `await`.
- [ ] **त्रुटि दर**: कुनै नयाँ 400/401/वा माइग्रेसनअघिको आधाररेखाको तुलनामा 404 त्रुटिहरू हुँदैनन्।

### डेलिभरेबलहरू

- सारांशमा सम्पादन गरिएका फाइलहरू, पुरानो कल-साइटहरूको अघिको/पछिको गणना र अर्को चरणहरू समावेश छन्।
- परिवर्तनहरू working tree मा गरिएका सम्पादन मात्र हुन् (कुनै commit छैन).

---

## SDK संस्करणका आवश्यकताहरू

| प्याकेज | न्यूनतम संस्करण |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | नवीनतम (EntraID प्रमाणीकरणका लागि) |

---

## सन्दर्भहरू

- [Cheat Sheet — सबै कोड स्निपेटहरू](./references/cheat-sheet.md)
- [Test Migration — mocks, snapshots, assertions](./references/test-migration.md)
- [Troubleshooting — त्रुटिहरू, जोखिम तालिका, ध्यान दिनुपर्ने कुराहरू](./references/troubleshooting.md)
- [detect_legacy.py — स्वचालित स्क्यानर](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Azure OpenAI Starter Kit](https://aka.ms/openai/start)
- [Azure OpenAI Responses API कागजातहरू](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Azure OpenAI API संस्करणको जीवनचक्र](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [OpenAI Responses API सन्दर्भ](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->