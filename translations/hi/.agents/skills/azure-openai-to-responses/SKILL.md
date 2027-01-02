---
name: azure-openai-to-responses
license: MIT
---
# Azure OpenAI Chat Completions से Responses API पर Python ऐप्स माइग्रेट करना

> **प्रामाणिक मार्गदर्शन — बिल्कुल पालन करें**
>
> यह स्किल Azure OpenAI Chat Completions का उपयोग करने वाले Python कोडबेस को
> एकीकृत Responses API पर माइग्रेट करती है। इन निर्देशों का सटीकता से पालन करें।
> पैरामीटर मैपिंग का अनुमान न लगाएँ और API आकार न गढ़ें।

---

## ट्रिगर

जब उपयोगकर्ता यह चाहता हो, तब इस स्किल को सक्रिय करें:
- Python ऐप को Azure OpenAI Chat Completions से Responses API पर माइग्रेट करना
- Azure OpenAI के लिए नवीनतम API आकार के अनुरूप Python OpenAI SDK उपयोग को अपग्रेड करना
- GPT-5 या नए मॉडल के लिए Python कोड तैयार करना, जिन्हें Azure पर Responses की आवश्यकता होती है
- से स्विच करना `AzureOpenAI`/`AsyncAzureOpenAI` मानक `OpenAI`/`AsyncOpenAI` v1 endpoint वाले क्लाइंट पर
- इनसे संबंधित अवमूल्यन चेतावनियों को ठीक करना `AzureOpenAI` कंस्ट्रक्टर या `api_version`

---

## ⚠️ मॉडल संगतता — पहले जाँचें

> **माइग्रेट करने से पहले सत्यापित करें कि आपका Azure OpenAI deployment Responses API का समर्थन करता है.**

### 1. अपने deployment का स्मोक टेस्ट करें (सबसे तेज़)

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

> **ध्यान दें**: `max_output_tokens` में Azure OpenAI पर न्यूनतम **16 है** । 16 से कम मान देने पर 400 त्रुटि आती है। स्मोक टेस्ट के लिए 50+ का उपयोग करें।

यदि इससे 404 मिलता है, तो deployment का मॉडल अभी Responses का समर्थन नहीं करता — नीचे दिया गया संदर्भ देखें या समर्थित मॉडल के साथ फिर से deploy करें।

### 2. अपने क्षेत्र में उपलब्ध मॉडल जाँचें (अनुशंसित)

अपने विशिष्ट क्षेत्र में Responses API समर्थन के साथ उपलब्ध मॉडल देखने के लिए अंतर्निहित मॉडल संगतता टूल चलाएँ:

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

यह Azure ARM से लाइव जानकारी प्राप्त करता है और संगतता मैट्रिक्स दिखाता है — कौन-से मॉडल Responses, structured output, tools आदि का समर्थन करते हैं। परिणाम सीमित करने के लिए `--filter gpt-5.1,gpt-5.2` का उपयोग करें, या `--json` स्क्रिप्टिंग के लिए।

### 3. मॉडल समर्थन का पूरा संदर्भ

- **लाइव क्वेरी**: `python migrate.py models` (ऊपर देखें — क्षेत्र-विशिष्ट और हमेशा अद्यतन)
- **उपलब्धता देखें**: [मॉडल सारांश तालिका और क्षेत्रीय उपलब्धता](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **त्वरित शुरुआत और मार्गदर्शन**: **https://aka.ms/openai/start**

### ⚠️ पुराने मॉडलों की सीमाएँ

> **चेतावनी**: पुराने मॉडल (जो `gpt-4.1`) से पहले के हैं, हो सकता है कि Responses API की सभी सुविधाओं का पूरी तरह समर्थन न करें।
>
> पुराने मॉडलों की ज्ञात सीमाएँ:
> - **`reasoning` पैरामीटर**: कई non-reasoning मॉडलों पर समर्थित नहीं है। केवल तभी माइग्रेट करें `reasoning` यदि यह मूल कोड में पहले से मौजूद था।
> - **`seed` पैरामीटर**: Responses API में बिल्कुल समर्थित नहीं है — इसे सभी अनुरोधों से हटाएँ।
> - **के ज़रिए structured output `text.format`**: पुराने मॉडल `strict: true` JSON स्कीमा को विश्वसनीय ढंग से लागू नहीं कर सकते।
> - **टूल ऑर्केस्ट्रेशन**: GPT-5+ आंतरिक रीजनिंग के हिस्से के रूप में टूल कॉल का ऑर्केस्ट्रेशन करता है। Responses पर पुराने मॉडल काम तो करते हैं, लेकिन उनमें यह गहन एकीकरण नहीं होता।
> - **Temperature की सीमाएँ**: पर माइग्रेट करते समय `gpt-5`, temperature को छोड़ना होगा या इसे `1`पर सेट करना होगा। पुराने मॉडलों पर ऐसी कोई सीमा नहीं है।

### O-series reasoning मॉडल (o1, o3-mini, o3, o4-mini)

O-series मॉडलों के पैरामीटर पर विशिष्ट सीमाएँ हैं। O-series मॉडलों को लक्षित करने वाले ऐप्स माइग्रेट करते समय:

- **`temperature`**: का मान `1` (होना चाहिए या इसे छोड़ दें)। O-series मॉडल अन्य मान स्वीकार नहीं करते।
- **`max_completion_tokens` → `max_output_tokens`**: Azure-विशिष्ट `max_completion_tokens` का उपयोग करने वाले ऐप्स को `max_output_tokens`पर स्विच करना होगा। उच्च मान सेट करें (4096+) क्योंकि reasoning tokens भी सीमा में गिने जाते हैं।
- **`reasoning_effort`**: यदि ऐप `reasoning_effort` (low/medium/high)का उपयोग करता है, तो इसे वैसे ही रखें — Responses API O-series मॉडलों के लिए इस पैरामीटर का समर्थन करती है।
- **स्ट्रीमिंग व्यवहार**: O-series मॉडल text delta इवेंट भेजने से पहले reasoning पूरा होने तक आउटपुट को बफ़र कर सकते हैं। स्ट्रीमिंग फिर भी काम करती है, लेकिन पहला `response.output_text.delta` GPT मॉडलों की तुलना में अधिक विलंब से आ सकता है।
- **`top_p`**: O-series पर समर्थित नहीं है — मौजूद होने पर इसे हटाएँ।
- **टूल का उपयोग**: O-series मॉडल Responses API के माध्यम से GPT मॉडलों की तरह ही tools का समर्थन करते हैं, लेकिन टूल कॉल ऑर्केस्ट्रेशन की गुणवत्ता मॉडल के अनुसार बदलती है।

**कार्रवाई — मॉडल के बारे में सक्रिय सलाह**: स्कैन चरण के दौरान जाँचें कि ऐप किस मॉडल को लक्षित करता है (deployment नाम, env vars, कॉन्फ़िगरेशन)। यदि मॉडल `gpt-4.1` ((gpt-4.1+ नहीं))से पुराना है, तो उपयोगकर्ता को सक्रिय रूप से बताएँ:
- मौजूदा मॉडल पर बुनियादी टेक्स्ट, चैट, स्ट्रीमिंग और tools के लिए माइग्रेशन काम करेगा।
- नए मॉडल (`gpt-5.1`, `gpt-5.2`) बेहतर टूल ऑर्केस्ट्रेशन, structured output प्रवर्तन, reasoning और विभिन्न क्षेत्रों में उपलब्धता प्रदान करते हैं।
- तैयार होने पर उन्हें अपना deployment अपग्रेड करने पर विचार करना चाहिए — इससे माइग्रेशन नहीं रुकेगा।

मॉडल संस्करण के आधार पर माइग्रेशन न रोकें और न ही इससे इनकार करें। यह सलाह केवल जानकारी के लिए है।

### GitHub Models, Responses API का समर्थन नहीं करता

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) Responses API का समर्थन नहीं करता.**

यदि कोडबेस में GitHub Models का कोड-पथ है (ऐसे कोड खोजें `base_url` जो इंगित करते हों `models.github.ai` या `models.inference.ai.azure.com`), **इसे पूरी तरह हटाएँ** माइग्रेशन के दौरान। Responses API के लिए Azure OpenAI, OpenAI या संगत स्थानीय endpoint आवश्यक है (उदाहरण के लिए, Responses समर्थन वाला Ollama).

स्कैन के दौरान कार्रवाई:
- हटाने के लिए GitHub Models के किसी भी कोड-पथ को चिह्नित करें।

---

## फ़्रेमवर्क माइग्रेशन

कई ऐप्स OpenAI के ऊपर उच्च-स्तरीय फ़्रेमवर्क का उपयोग करते हैं। इन्हें माइग्रेट करते समय केवल अंतर्निहित OpenAI कॉल नहीं, बल्कि फ़्रेमवर्क के अपने API में भी बदलाव होते हैं।

### Microsoft Agent Framework (MAF)

**पहले अपना MAF संस्करण जाँचें** — माइग्रेशन इस पर निर्भर करता है कि आप MAF 1.0.0+ पर हैं या 1.0.0 से पहले के बीटा/या rc पर।

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **पहले से Responses API का उपयोग करता है** — माइग्रेशन की आवश्यकता नहीं। यदि कोडबेस पुराने `OpenAIChatCompletionClient` (का उपयोग करता है, जो `chat.completions.create`)का उपयोग करता है, तो उसे इससे बदलें `OpenAIChatClient`.

| पहले | बाद में |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

अपना संस्करण जाँचने के लिए: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF 1.0.0 से पहले (बीटा/और rc रिलीज़ में)

1.0.0 से पहले के MAF में, `OpenAIChatClient` Chat Completions का उपयोग करता था। इसे अपग्रेड करके `agent-framework-openai>=1.0.0` पर ले जाएँ, जहाँ `OpenAIChatClient` डिफ़ॉल्ट रूप से Responses API का उपयोग करता है।

अन्य बदलाव आवश्यक नहीं हैं — `Agent` और टूल API वैसे ही रहते हैं।

### LangChain (`langchain-openai`)

जोड़ें `use_responses_api=True` को `ChatOpenAI()`। साथ ही, response की पहुँच को इससे अपडेट करें `.content` से `.text`.

| पहले | बाद में |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

पहले और बाद के पूरे/कोड उदाहरणों के लिए देखें [cheat-sheet.md](./references/cheat-sheet.md).

---

## फ़्रंटएंड माइग्रेशन मार्गदर्शन

> **Responses API का संबंध सर्वर-साइड से है.** अपने Python बैकएंड को माइग्रेट करें; फ़्रंटएंड का HTTP अनुबंध अपरिवर्तित रहना चाहिए, जब तक कि आपका बैकएंड केवल अनुरोध आगे भेजने वाला न हो — ऐसी स्थिति में अनुवाद की परत हटाने के लिए Responses अनुरोध आकार अपनाने पर विचार करें। यदि फ़्रंटएंड क्लाइंट-साइड कुंजी के साथ OpenAI को सीधे कॉल करता है, तो पहले उन कॉल्स को बैकएंड पर ले जाएँ।

### `@microsoft/ai-chat-protocol` अवमूल्यन

यह `@microsoft/ai-chat-protocol` npm पैकेज अवमूल्यित है और इसे बदलकर [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream)का उपयोग करना चाहिए। यदि आपको यह फ़्रंटएंड में मिले:

1. CDN script टैग बदलें:
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. हटाएँ `AIChatProtocolClient` का इंस्टैंशिएशन (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. बदलें `client.getStreamedCompletion(messages)` सीधे `fetch()` बैकएंड स्ट्रीमिंग endpoint पर कॉल से।
4. बदलें `for await (const response of result)` से `for await (const chunk of readNDJSONStream(response.body))`.
5. प्रॉपर्टी की पहुँच को इससे अपडेट करें `response.delta.content` / `response.error` से `chunk.delta.content` / `chunk.error`.

---

## लक्ष्य

- Azure OpenAI के लिए Chat Completions या पुराने Completions का उपयोग करने वाले सभी Python कॉल साइट सूचीबद्ध करें।
- Python कोडबेस के लिए माइग्रेशन योजना और क्रम प्रस्तावित करें।
- Responses API पर स्विच करने के लिए सुरक्षित, न्यूनतम बदलाव लागू करें।
- कॉलर्स को Responses आउटपुट स्कीमा के अनुसार अपडेट करें; बैकवर्ड-कम्पैटिबिलिटी रैपर न रखें।
- टेस्ट/और लिंट चलाएँ; माइग्रेशन से आई मामूली टूट-फूट ठीक करें।
- छोटे, समीक्षा योग्य बदलाव तैयार करें और diff सहित अंतिम सारांश दें (कमिट न करें).

---

## सुरक्षा नियम

- केवल git workspace के भीतर की फ़ाइलों में बदलाव करें। बाहर कभी न लिखें।
- बैकवर्ड-कम्पैटिबिलिटी शिम न रखें; कोड को नए API आकार पर माइग्रेट करें।
- हटाए जाने के बाद बचे हुए/संक्रमण-संबंधी टिप्पणियाँ या बैकअप फ़ाइलें न छोड़ें।
- यदि पहले स्ट्रीमिंग का उपयोग होता था, तो उसके व्यवहार को बनाए रखें; अन्यथा non-streaming का उपयोग करें।
- यदि approval मोड चालू है, तो कमांड या नेटवर्क कॉल चलाने से पहले अनुमति माँगें।
- यह न चलाएँ `git add`/`git commit`/`git push`; केवल working tree में बदलाव करें।

---

## चरण 0: Azure OpenAI क्लाइंट माइग्रेशन (पूर्वापेक्षा)

यदि कोडबेस में `AzureOpenAI` या `AsyncAzureOpenAI` कंस्ट्रक्टर का उपयोग होता है, तो पहले मानक `OpenAI` / `AsyncOpenAI` कंस्ट्रक्टर पर माइग्रेट करें। Azure-विशिष्ट कंस्ट्रक्टर अवमूल्यित हैं `openai>=1.108.1`.

### v1 API पथ क्यों?

नया `/openai/v1` endpoint मानक `OpenAI()` क्लाइंट का उपयोग करता है, न कि `AzureOpenAI()`, इसे `api_version` पैरामीटर की आवश्यकता नहीं होती और यह OpenAI तथा Azure OpenAI दोनों पर एक जैसा काम करता है। वही क्लाइंट कोड भविष्य के लिए भी उपयुक्त है — संस्करण प्रबंधन की आवश्यकता नहीं।

### मुख्य बदलाव

| पहले | बाद में |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | पूरी तरह हटाएँ |

### सफ़ाई जाँचसूची

- हटाएँ `api_version` क्लाइंट निर्माण से आर्ग्युमेंट।
- हटाएँ `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` से environment variables `.env`, app settings और Bicep/इन्फ्रा फ़ाइलें।
- नाम बदलें `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` को `.env`, app settings, Bicep/इन्फ्रा और टेस्ट फ़िक्स्चर में (Azure Identity SDK के मानक तरीके के अनुसार).
- सुनिश्चित करें कि `openai>=1.108.1` में `requirements.txt` या `pyproject.toml`.

### पर्यावरण वेरिएबल माइग्रेशन

| पुराना env var | कार्रवाई | टिप्पणियाँ |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **हटाएँ** | v1 endpoint के साथ `api_version` की आवश्यकता नहीं |
| `AZURE_OPENAI_API_VERSION` | **हटाएँ** | ऊपर जैसा ही |
| `AZURE_OPENAI_CLIENT_ID` | **नाम बदलें** → `AZURE_CLIENT_ID` | के लिए Azure Identity SDK का मानक तरीका `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **रखें** | बनाने के लिए अभी भी आवश्यक `base_url` का |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **रखें** | के रूप में उपयोग किया जाता है `model` में पैरामीटर `responses.create` |
| `AZURE_OPENAI_API_KEY` | **रखें** | के रूप में उपयोग किया जाता है `api_key` key-आधारित प्रमाणीकरण के लिए |

क्लाइंट सेटअप के कोड उदाहरणों के लिए (sync, async, EntraID, API key, multi-tenant)देखें [cheat-sheet.md](./references/cheat-sheet.md).

---

## चरण 1: पुराने कॉल साइट पहचानें

चलाएँ [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) स्क्रिप्ट, ताकि माइग्रेशन की ज़रूरत वाले सभी कॉल साइट मिलें:

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

या इन खोजों को हाथ से चलाएँ — हर परिणाम माइग्रेशन का लक्ष्य है:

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

### अनुमान-आधारित नियम (पहचानें और पुनर्लेखन करें)

- **Chat Completions क्लाइंट**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Azure क्लाइंट कंस्ट्रक्टर**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **Tools**: नेस्टेड फ़ॉर्मैट से फ़ंक्शन-कॉलिंग टूल परिभाषाओं को बदलें (`{"type": "function", "function": {"name": ...}}`) Responses के फ़्लैट फ़ॉर्मैट में (`{"type": "function", "name": ...}`); उपयोग करें `tool_choice`; टूल परिणामों को इस रूप में लौटाएँ `{"type": "function_call_output", "call_id": ..., "output": ...}` आइटम (के रूप में नहीं `{"role": "tool", ...}`).
- **टूल राउंड-ट्रिप**: जब मॉडल फ़ंक्शन कॉल लौटाए, तो जोड़ें `response.output` वार्तालाप में आइटम (मैन्युअल `{"role": "assistant", "tool_calls": [...]}` डिक्ट), फिर जोड़ें `function_call_output` हर परिणाम के लिए आइटम।
- **फ़्यू-शॉट टूल उदाहरण**: अगर वार्तालाप में हार्डकोड किए गए टूल कॉल उदाहरण शामिल हों, तो उन्हें बदलकर `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` आइटम करें। ID की शुरुआत इससे होनी चाहिए `fc_`.
- **`pydantic_function_tool()`**: यह हेल्पर अब भी पुराना नेस्टेड फ़ॉर्मैट बनाता है और **संगत नहीं** के साथ `responses.create()`। इसकी जगह मैन्युअल टूल परिभाषाएँ या फ़्लैटनिंग रैपर इस्तेमाल करें।
- **मल्टी-टर्न**: ऐप में वार्तालाप का इतिहास बनाए रखें; पिछले टर्न को इनके ज़रिए पास करें `input` आइटम।
- **फ़ॉर्मैटिंग**: Chat के शीर्ष-स्तरीय `response_format` को `text.format` से बदलें। मानक आकार: `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **कॉन्टेंट आइटम**: Chat `content[].type: "text"` को Responses से बदलें `content[].type: "input_text"` user/और system टर्न के लिए।
- **इमेज कॉन्टेंट आइटम**: Chat `content[].type: "image_url"` को Responses से बदलें `content[].type: "input_image"`। `image_url` फ़ील्ड नेस्टेड ऑब्जेक्ट से बदलकर `{"url": "..."}` एक सपाट स्ट्रिंग हो जाता है। पहले और बाद के उदाहरणों के लिए चीट शीट देखें/।
- **रीज़निंग प्रयास**: **केवल तभी माइग्रेट करें `reasoning` जब यह मूल कोड में पहले से मौजूद हो**.
- **कॉन्टेंट फ़िल्टर त्रुटि प्रबंधन**: त्रुटि बॉडी की संरचना बदल गई है। Chat Completions में इस्तेमाल होता था `error.body["innererror"]["content_filter_result"]` (एकवचन); Responses API में इस्तेमाल होता है `error.body["content_filters"][0]["content_filter_results"]` (बहुवचन, किसी ऐरे के अंदर)। ऐसा कोड जो एक्सेस करता है `innererror` त्रुटि देगा `KeyError`। नए पाथ का इस्तेमाल करने के लिए इसे फिर से लिखें।
- **कच्ची HTTP कॉल**: अगर ऐप सीधे Azure OpenAI REST API को कॉल करता है (इसके ज़रिए `requests`, `httpx`, आदि) का इस्तेमाल करके `/openai/deployments/{name}/chat/completions?api-version=...`, इसे बदलकर करें `/openai/v1/responses`। अनुरोध बॉडी बदलती है: `messages` → `input`, जोड़ें `max_output_tokens` और `store: false`, हटाएँ `api-version` क्वेरी पैरामीटर। प्रतिक्रिया बॉडी बदलती है: `choices[0].message.content` → `output[0].content[0].text` (ध्यान दें: `output_text` SDK की सुविधा देने वाली प्रॉपर्टी है, जो कच्चे REST JSON में मौजूद नहीं होती).

---

## चरण 2: माइग्रेशन लागू करें

### माइग्रेशन नोट्स (Chat Completions → Responses)

- **माइग्रेट क्यों करें**: Responses, टेक्स्ट, टूल और स्ट्रीमिंग के लिए एकीकृत API है; Chat Completions पुराना हो चुका है। GPT-5 के साथ सर्वोत्तम प्रदर्शन के लिए Responses ज़रूरी है।
- **HTTP**: Azure एंडपॉइंट को इससे बदलें `/openai/deployments/{name}/chat/completions` से `/openai/v1/responses`.
- **फ़ील्ड**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` बना रहता है।
- **फ़ॉर्मैटिंग**: `response_format` → `text.format` एक उचित ऑब्जेक्ट के साथ।
- **कॉन्टेंट आइटम**: Chat `content[].type: "text"` को Responses से बदलें `content[].type: "input_text"` system/और user टर्न के लिए।
- **इमेज कॉन्टेंट आइटम**: Chat `content[].type: "image_url"` को Responses से बदलें `content[].type: "input_image"`। `image_url` फ़ील्ड को फ़्लैटन करें, इससे बदलकर `{"image_url": {"url": "..."}}` इसमें `{"image_url": "..."}` (एक सादा स्ट्रिंग — या तो HTTPS URL या `data:image/...;base64,...` डेटा URI).

### पैरामीटर मैपिंग संदर्भ

| Chat Completions | Responses API |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (आइटम का ऐरे) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (ऑब्जेक्ट) |
| `temperature` | `temperature` (अपरिवर्तित) |
| `stop` | `stop` (अपरिवर्तित) |
| `frequency_penalty` | `frequency_penalty` (अपरिवर्तित) |
| `presence_penalty` | `presence_penalty` (अपरिवर्तित) |
| `tools` / फ़ंक्शन-कॉलिंग | `tools` (अपरिवर्तित) |
| `seed` | **हटाएँ** (समर्थित नहीं) |
| `store` | `store` (इस पर सेट करें `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (सपाट स्ट्रिंग) |

पहले और बाद के पूरे/कोड उदाहरणों के लिए देखें [cheat-sheet.md](./references/cheat-sheet.md).

टेस्ट इन्फ़्रास्ट्रक्चर माइग्रेशन के (मॉक्स, स्नैपशॉट, अभिकथनों)के लिए देखें [test-migration.md](./references/test-migration.md).

त्रुटियों और संभावित समस्याओं के निवारण के लिए देखें [troubleshooting.md](./references/troubleshooting.md).

---

## डेटा प्रतिधारण और स्थिति

- सेट करें `store: false` सभी Responses अनुरोधों पर।
- पिछले संदेश ID या सर्वर पर संग्रहीत संदर्भ पर निर्भर न रहें; स्थिति क्लाइंट द्वारा प्रबंधित रखें और मेटाडेटा न्यूनतम रखें।

---

## स्वीकृति मानदंड

### कोड-स्तरीय जाँच (सभी पास होने चाहिए)

- [ ] इसके लिए कोई मिलान नहीं `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` माइग्रेट की गई फ़ाइलों में।
- [ ] इसके लिए कोई मिलान नहीं `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — सभी कंस्ट्रक्टर इस्तेमाल करें `OpenAI`/`AsyncOpenAI` v1 एंडपॉइंट के साथ।
- [ ] इसके लिए कोई मिलान नहीं `rg "models\.github\.ai|models\.inference\.ai\.azure"` — GitHub Models के कोड पाथ हटाए गए।
- [ ] इसके लिए कोई मिलान नहीं `rg "OpenAIChatCompletionClient"` — MAF 1.0.0+ कोड इस्तेमाल करता है `OpenAIChatClient` (जो Responses API इस्तेमाल करता है)। 1.0.0 से पहले के संस्करण में, अपग्रेड करें `agent-framework-openai>=1.0.0`.
- [ ] सभी `ChatOpenAI(...)` कॉल में यह शामिल है `use_responses_api=True`.
- [ ] इसके लिए कोई मिलान नहीं `rg "choices\[0\]"` — सभी प्रतिक्रिया एक्सेस इस्तेमाल करते हैं `resp.output_text` या Responses आउटपुट स्कीमा।
- [ ] शीर्ष स्तर पर कोई `response_format` नहीं; सभी संरचित आउटपुट इस्तेमाल करते हैं `text={"format": {...}}`.
- [ ] `openai>=1.108.1` और `azure-identity` में `requirements.txt` या `pyproject.toml`; निर्भरताएँ फिर से इंस्टॉल की गईं।
- [ ] `store=False` हर `responses.create` कॉल पर सेट करें।
- [ ] क्लाइंट निर्माण में कोई `api_version` नहीं; `AZURE_OPENAI_API_VERSION` पर्यावरण फ़ाइलों और इन्फ़्रा से हटाया गया।

### टेस्ट इन्फ़्रास्ट्रक्चर जाँच (सभी पास होने चाहिए)

- [ ] इसके लिए कोई मिलान नहीं `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] इसके लिए कोई मिलान नहीं `rg "_azure_ad_token_provider" tests/` — अभिकथनों को जाँचने के लिए अपडेट किया गया `isinstance(client, AsyncOpenAI)` या `base_url`.
- [ ] इसके लिए कोई मिलान नहीं `rg "prompt_filter_results|content_filter_results" tests/` — Azure-विशिष्ट फ़िल्टर मॉक्स हटाए गए।
- [ ] मॉक फ़िक्स्चर इस्तेमाल करते हैं `kwargs.get("input")` नहीं `kwargs.get("messages")`.
- [ ] स्नैपशॉट / गोल्डन फ़ाइलें Responses स्ट्रीमिंग आकार के अनुसार अपडेट की गईं (नहीं `choices[0]`, `function_call`, `logprobs`, आदि).
- [ ] `pytest` सभी टेस्ट अपडेट के बाद बिना किसी विफलता के पास होता है।

### व्यवहार संबंधी जाँच (मैन्युअल रूप से या टेस्ट हार्नेस के ज़रिए सत्यापित करें)

- [ ] **बुनियादी पूर्णता**: नॉन-स्ट्रीमिंग `responses.create` गैर-खाली परिणाम देता है `output_text`.
- [ ] **स्ट्रीम समानता**: यदि मूल कोड स्ट्रीमिंग इस्तेमाल करता था, तो माइग्रेट किया गया कोड स्ट्रीम करता है और देता है `response.output_text.delta` गैर-खाली डेल्टा वाले इवेंट।
- [ ] **संरचित आउटपुट**: यदि इस्तेमाल कर रहे हों `text.format` के साथ `json_schema`, `json.loads(resp.output_text)` सफल होता है और स्कीमा से मेल खाता है।
- [ ] **टूल-कॉल लूप**: यदि टूल इस्तेमाल किए जाते हैं, तो मॉडल टूल कॉल जारी करता है, ऐप उन्हें निष्पादित करता है और फ़ॉलो-अप अनुरोध अंतिम परिणाम लौटाता है `output_text` (कोई अनंत लूप नहीं).
- [ ] **Async समानता**: यदि `AsyncAzureOpenAI` इस्तेमाल किया गया था, तो `AsyncOpenAI` के साथ समकक्ष रूप से काम करता है `await`.
- [ ] **त्रुटि दर**: 400 की कोई नई त्रुटि नहीं/401/माइग्रेशन से पहले के आधार-स्तर की तुलना में 404 त्रुटियाँ।

### डिलिवरेबल्स

- सारांश में संपादित फ़ाइलें, पुराने कॉल साइट की पहले और/बाद की संख्या तथा अगले चरण शामिल हैं।
- बदलाव केवल वर्किंग-ट्री संपादन हैं (कोई कमिट नहीं).

---

## SDK संस्करण आवश्यकताएँ

| पैकेज | न्यूनतम संस्करण |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | नवीनतम (EntraID प्रमाणीकरण के लिए) |

---

## संदर्भ

- [चीट शीट — सभी कोड स्निपेट](./references/cheat-sheet.md)
- [टेस्ट माइग्रेशन — मॉक्स, स्नैपशॉट, अभिकथन](./references/test-migration.md)
- [समस्या निवारण — त्रुटियाँ, जोखिम तालिका, संभावित समस्याएँ](./references/troubleshooting.md)
- [detect_legacy.py — स्वचालित स्कैनर](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Azure OpenAI स्टार्टर किट](https://aka.ms/openai/start)
- [Azure OpenAI Responses API दस्तावेज़](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Azure OpenAI API संस्करण जीवनचक्र](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [OpenAI Responses API संदर्भ](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->