# Responses API चीट शीट (Python + Azure OpenAI)

> नीचे दिए गए सभी स्निपेट मानते हैं कि `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` और `client` पहले से प्रारंभ किए गए हैं (क्लाइंट सेटअप देखें).

## बुनियादी अनुरोध
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## क्लाइंट सेटअप — EntraID (अनुशंसित)
```python
import os
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from openai import OpenAI

token_provider = get_bearer_token_provider(
    DefaultAzureCredential(),
    "https://cognitiveservices.azure.com/.default"
)

client = OpenAI(
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
    api_key=token_provider,
)
```

## क्लाइंट सेटअप — API key
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## Async क्लाइंट सेटअप — EntraID
```python
import os
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from openai import AsyncOpenAI

token_provider = get_bearer_token_provider(
    DefaultAzureCredential(),
    "https://cognitiveservices.azure.com/.default"
)

client = AsyncOpenAI(
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
    api_key=token_provider,
)
```

## स्पष्ट tenant के साथ Async क्लाइंट सेटअप — EntraID (मल्टी-टेनेंट)

जब Azure OpenAI संसाधन **अलग tenant** में हो, तो क्रेडेंशियल में स्पष्ट रूप से `tenant_id` पास करें। यह आम तौर पर dev/और test के ऐसे मामलों में होता है जहाँ डेवलपर का होम tenant, संसाधन के tenant से अलग होता है।

```python
import os
from azure.identity.aio import (
    AzureDeveloperCliCredential,
    ChainedTokenCredential,
    ManagedIdentityCredential,
    get_bearer_token_provider,
)
from openai import AsyncOpenAI

# ManagedIdentityCredential for production (Azure Container Apps, App Service, etc.)
managed_identity_cred = ManagedIdentityCredential(
    client_id=os.getenv("AZURE_CLIENT_ID")  # user-assigned managed identity
)
# AzureDeveloperCliCredential for local dev — explicit tenant_id is critical
azd_cred = AzureDeveloperCliCredential(
    tenant_id=os.getenv("AZURE_TENANT_ID"),
    process_timeout=60,
)
# Chain: try managed identity first, fall back to azd CLI
azure_credential = ChainedTokenCredential(managed_identity_cred, azd_cred)

token_provider = get_bearer_token_provider(
    azure_credential, "https://cognitiveservices.azure.com/.default"
)

client = AsyncOpenAI(
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
    api_key=token_provider,
)
```

## Async क्लाइंट माइग्रेशन — पहले/बाद में

पहले (बहिष्कृत):
```python
from openai import AsyncAzureOpenAI

client = AsyncAzureOpenAI(
    api_version=os.environ["AZURE_OPENAI_API_VERSION"],
    azure_endpoint=os.environ["AZURE_OPENAI_ENDPOINT"],
    azure_ad_token_provider=token_provider,
)

resp = await client.chat.completions.create(
    model="gpt-4.1",
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=500,
)
print(resp.choices[0].message.content)
```

बाद में:
```python
from openai import AsyncOpenAI

deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]

client = AsyncOpenAI(
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
    api_key=token_provider,
)

resp = await client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## पूर्ण sync माइग्रेशन — पहले/बाद में

पहले (पुराना — Azure OpenAI Chat Completions):
```python
from openai import AzureOpenAI
import os

client = AzureOpenAI(
    api_version=os.environ["AZURE_OPENAI_API_VERSION"],
    azure_endpoint=os.environ["AZURE_OPENAI_ENDPOINT"],
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
)

resp = client.chat.completions.create(
    model="gpt-4.1",
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=500,
)
print(resp.choices[0].message.content)
```

बाद में (Responses API — Azure OpenAI v1 एंडपॉइंट):
```python
from openai import OpenAI
import os

deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## स्ट्रीमिंग (sync)
```python
stream = client.responses.create(
    model=deployment,
    input="Explain streaming in simple terms",
    max_output_tokens=1000,
    stream=True,
)
for event in stream:
    if event.type == "response.output_text.delta":
        print(event.delta, end="", flush=True)
    elif event.type == "response.completed":
        print()  # newline at end
```

## स्ट्रीमिंग (async)
```python
stream = await client.responses.create(
    model=deployment,
    input="Explain streaming in simple terms",
    max_output_tokens=1000,
    stream=True,
)
async for event in stream:
    if event.type == "response.output_text.delta":
        print(event.delta, end="", flush=True)
    elif event.type == "response.completed":
        print()
```

## वेब ऐप स्ट्रीमिंग — बैकएंड से फ्रंटएंड तक का स्वरूप

जब किसी वेब ऐप को SSE/JSONL के रूप में फ्रंटएंड तक स्ट्रीम करने के लिए माइग्रेट करें, तो **बैकएंड का सीरियलाइज़ेशन फ़ॉर्मैट** बदल जाता है। नए बैकएंड आउटपुट को इस तरह डिज़ाइन करें कि फ्रंटएंड के मौजूदा एक्सेस पैटर्न बने रहें और फ्रंटएंड में कोई बदलाव न करना पड़े।

**पहले** — Chat Completions बैकएंड आम तौर पर हर chunk के `choices[0]` dict को सीरियलाइज़ करता था:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
फ्रंटएंड पढ़ता था: `response.delta.content` (choice ऑब्जेक्ट के भीतर का गहरा पथ).

**बाद में** — Responses API बैकएंड ऐसा न्यूनतम स्वरूप देता है जो फ्रंटएंड के उसी एक्सेस पथ को बनाए रखता है:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
फ्रंटएंड अब भी पढ़ता है `response.delta.content` — **फ्रंटएंड में कोई बदलाव ज़रूरी नहीं**.

> **मुख्य बात**: Responses API का स्ट्रीमिंग स्वरूप (`event.type` + `event.delta`) Chat Completions से मूल रूप से अलग है (`chunk.choices[0].delta.content`)। लेकिन बैकएंड और फ्रंटएंड के बीच का अनुबंध आपको तय करना है। बैकएंड आउटपुट को फ्रंटएंड की मौजूदा अपेक्षाओं के अनुरूप रखें।

## स्ट्रीमिंग इवेंट का क्रम

जब `stream: true`होता है, तो API इस क्रम में इवेंट भेजता है:
1. `response.created` – response ऑब्जेक्ट आरंभ किया गया
2. `response.in_progress` – जनरेशन शुरू हुआ
3. `response.output_item.added` – आउटपुट आइटम बनाया गया
4. `response.content_part.added` – कंटेंट का भाग शुरू हुआ
5. `response.output_text.delta` – टेक्स्ट chunks (कई होते हैं, हर एक में `delta: string`)
6. `response.output_text.done` – टेक्स्ट जनरेशन पूरा हुआ
7. `response.content_part.done` – कंटेंट का भाग पूरा हुआ
8. `response.output_item.done` – आउटपुट आइटम पूरा हुआ
9. `response.completed` – पूरा response समाप्त हुआ

बुनियादी टेक्स्ट स्ट्रीमिंग के लिए, केवल इन्हें संभालें: `response.output_text.delta` (टेक्स्ट chunks के लिए) और `response.completed` (समाप्ति के लिए).

## वेब ऐप में स्ट्रीमिंग त्रुटियों को संभालना

वेब ऐप में स्ट्रीमिंग करते समय, async iteration को इसमें लपेटें `try/except` और त्रुटियों को JSON के रूप में भेजें, ताकि फ्रंटएंड उन्हें सहजता से दिखा सके (जैसे, rate limits और अस्थायी विफलताएँ):

```python
@stream_with_context
async def response_stream():
    chat_coroutine = client.responses.create(
        model=deployment,
        input=all_messages,
        max_output_tokens=1000,
        stream=True,
        store=False,
    )
    try:
        async for event in await chat_coroutine:
            if event.type == "response.output_text.delta":
                yield json.dumps({"delta": {"content": event.delta}}) + "\n"
            elif event.type == "response.completed":
                yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
    except Exception as e:
        current_app.logger.error(e)
        yield json.dumps({"error": str(e)}) + "\n"
```

> **यह क्यों मायने रखता है**: Azure OpenAI rate limiting के दौरान `429 Too Many Requests` लौटाता है। इसके बिना `try/except`स्ट्रीमिंग response अचानक बंद हो जाता है। इसके साथ, फ्रंटएंड को `{"error": "Too Many Requests"}` मिलता है और वह retry का संकेत दिखा सकता है।

## स्ट्रीमिंग इवेंट के प्रकार (Python SDK)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## बातचीत का स्वरूप
```python
# The Responses API supports conversation format via input array
response = client.responses.create(
    model=deployment,
    input=[
        {"role": "system", "content": "You are an Azure cloud architect."},
        {"role": "user", "content": "Design a scalable web application architecture."},
    ],
    max_output_tokens=1000,
)
print(response.output_text)
```

## कंटेंट फ़िल्टर त्रुटि प्रबंधन

त्रुटि बॉडी का ढाँचा Chat Completions से Responses API में बदल गया है।

पहले (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

बाद में (Responses API):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

मुख्य अंतर:
- `innererror` रैपर **हटा दिया गया है** — कंटेंट फ़िल्टर का विवरण अब `error.body`.
- `content_filter_result` (के शीर्ष स्तर पर, एकवचन रूप में) → `content_filters` (बहुवचन array) में होता है, जिसमें `content_filter_results` (बहुवचन) हर प्रविष्टि के भीतर होता है।
- हर प्रविष्टि में `content_filters` शामिल होता है `blocked`, `source_type`, और `content_filter_results` हर श्रेणी का विवरण होता है (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

Responses API की कंटेंट फ़िल्टर त्रुटि बॉडी का पूरा स्वरूप:
```json
{
  "message": "The response was filtered...",
  "type": "invalid_request_error",
  "param": "prompt",
  "code": "content_filter",
  "content_filters": [
    {
      "blocked": true,
      "source_type": "prompt",
      "content_filter_results": {
        "jailbreak": { "detected": true, "filtered": true },
        "hate": { "filtered": false, "severity": "safe" },
        "sexual": { "filtered": false, "severity": "safe" },
        "violence": { "filtered": false, "severity": "safe" },
        "self_harm": { "filtered": false, "severity": "safe" }
      }
    }
  ]
}
```

## कच्चे HTTP का माइग्रेशन (requests/httpx)

यदि ऐप SDK का उपयोग करने के बजाय Azure OpenAI REST को सीधे कॉल करता है:

पहले (Chat Completions):
```python
endpoint = f"{azure_endpoint}/openai/deployments/{deployment}/chat/completions?api-version=2024-03-01-preview"
data = {
    "messages": [{"role": "user", "content": query}],
    "model": model_name,
    "temperature": 0,
}
response = requests.post(endpoint, headers=headers, json=data)
message = response.json()["choices"][0]["message"]["content"]
```

बाद में (Responses API):
```python
endpoint = f"{azure_endpoint}/openai/v1/responses"
data = {
    "model": deployment,
    "input": [{"role": "user", "content": query}],
    "temperature": 0,
    "max_output_tokens": 1000,
    "store": False,
}
response = requests.post(endpoint, headers=headers, json=data)
output_text = response.json()["output"][0]["content"][0]["text"]
```

> **ध्यान दें**: `output_text` Python SDK के `Response` ऑब्जेक्ट की एक सुविधाजनक प्रॉपर्टी है। कच्चे REST JSON response में शीर्ष स्तर पर `output_text` फ़ील्ड नहीं होता — टेक्स्ट यहाँ होता है `output[0].content[0].text`.

## कई टर्न वाली बातचीत
```python
# Build a conversation with Responses API
messages = [
    {"role": "system", "content": "You are a helpful coding assistant."},
    {"role": "user", "content": "Write a Python function to calculate factorial"},
]

response = client.responses.create(
    model=deployment,
    input=messages,
    max_output_tokens=400,
)

# Add assistant's response to conversation
messages.append({"role": "assistant", "content": response.output_text})

# Continue the conversation
messages.append({"role": "user", "content": "Now optimize it with memoization"})

response2 = client.responses.create(
    model=deployment,
    input=messages,
    max_output_tokens=400,
)
print(response2.output_text)
```

कंटेंट-टाइप वाली कई टर्न की बातचीत (स्पष्ट `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### के ज़रिए कई टर्न की बातचीत `previous_response_id` (विकल्प)

बातचीत का array खुद संभालने के बजाय, आप responses को आपस में जोड़ सकते हैं
सर्वर-साइड पर `previous_response_id`. API हर response को संग्रहीत करता है और
पिछले टर्न अपने-आप आगे जोड़ देता है।

```python
# First turn
response = client.responses.create(
    model=deployment,
    input=[{"role": "user", "content": "Write a Python function to calculate factorial"}],
)
print(response.output_text)

# Subsequent turns — just pass the new user message + previous response ID
response2 = client.responses.create(
    model=deployment,
    input=[{"role": "user", "content": "Now optimize it with memoization"}],
    previous_response_id=response.id,
)
print(response2.output_text)
```

**किसका उपयोग कब करें:**

| तरीका | फ़ायदे | नुकसान |
|---|---|---|
| `input` array (मैन्युअल) | इतिहास पर पूरा नियंत्रण; इसे छोटा किया जा सकता है/या संक्षेपित किया जा सकता है; सर्वर-साइड स्टोरेज की ज़रूरत नहीं (`store=False`) | अधिक कोड; array आपको संभालना होगा |
| `previous_response_id` | सरल कोड; अपने-आप chaining | इसके लिए `store=True` (डिफ़ॉल्ट)ज़रूरी है; बातचीत सर्वर-साइड पर संग्रहीत होती है; टर्न के बीच इतिहास में बदलाव नहीं कर सकते |

> **माइग्रेशन नोट:** अधिकांश Chat Completions ऐप पहले से ही अपना message array संभालते हैं, इसलिए इसे `input` array में बदलना अधिक सीधा 1:1 माइग्रेशन है। नए कोड के लिए या बातचीत के इतिहास में बदलाव की ज़रूरत न होने पर `previous_response_id` का उपयोग करें।

## O-series रीजनिंग मॉडल (o1, o3-mini, o3, o4-mini)

Responses API में माइग्रेट करते समय O-series मॉडल में पैरामीटर संबंधी विशिष्ट सीमाएँ होती हैं।

### O-series के लिए पैरामीटर मैपिंग

| Chat Completions (o-series) | Responses API | टिप्पणियाँ |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | उच्च मान सेट करें (4096+) — रीजनिंग tokens सीमा में गिने जाते हैं |
| `reasoning_effort` | `reasoning.effort` | मौजूद होने पर यथावत रखें (कम/मध्यम/उच्च) |
| `temperature` | हटाएँ या इस पर सेट करें `1` | O-series केवल `1` |
| `top_p` | हटाएँ | O-series पर समर्थित नहीं |
| `seed` | हटाएँ | Responses API में समर्थित नहीं |

### O-series पहले/बाद में

पहले (O-series के साथ Chat Completions):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

बाद में (Responses API):
```python
resp = client.responses.create(
    model=deployment,
    input="Solve this step by step: 2x + 5 = 13",
    max_output_tokens=4096,
    reasoning={"effort": "medium"},
    store=False,
)
print(resp.output_text)
```

> **ध्यान दें**: टेक्स्ट डेल्टा भेजने से पहले O-series मॉडल रीजनिंग के दौरान आउटपुट को बफ़र कर सकते हैं। स्ट्रीमिंग फिर भी काम करती है, लेकिन पहला `response.output_text.delta` इवेंट GPT मॉडल की तुलना में अधिक देर से आ सकता है।

## रीजनिंग tokens तक पहुँचना
```python
# Reasoning models use internal reasoning — you can see how many reasoning tokens were used
response = client.responses.create(
    model=deployment,
    input="Explain quantum computing in simple terms",
    max_output_tokens=1000,
)
print(response.output_text)
print(f"Status: {response.status}")
print(f"Reasoning tokens: {response.usage.output_tokens_details.reasoning_tokens}")
print(f"Output tokens: {response.usage.output_tokens}")
```

> **महत्वपूर्ण**: उपयोग करें `max_output_tokens=1000` (50–200 नहीं) ताकि रीजनिंग मॉडल की आंतरिक रीजनिंग प्रक्रिया का ध्यान रखा जा सके। अंतिम आउटपुट जनरेट करने से पहले मॉडल आंतरिक रूप से रीजनिंग tokens का उपयोग करता है।

## स्ट्रक्चर्ड आउटपुट — JSON Schema
```python
resp = client.responses.create(
    model=deployment,
    input="What is the capital of France?",
    max_output_tokens=500,
    text={
        "format": {
            "type": "json_schema",
            "name": "Output",
            "strict": True,
            "schema": {
                "type": "object",
                "properties": {"answer": {"type": "string"}},
                "required": ["answer"],
                "additionalProperties": False,
            },
        }
    },
    store=False,
)
import json
data = json.loads(resp.output_text)
print(data["answer"])
```

## टूल का उपयोग

- फ़ंक्शन परिभाषित करें `tools` में **फ्लैट Responses API फ़ॉर्मैट** — `name`, `description`के साथ, और `parameters` शीर्ष स्तर पर (के नीचे नेस्ट करने के बजाय `function`).
- जब मॉडल किसी टूल को कॉल करने के लिए कहे, तो उसे अपने ऐप में चलाएँ और अगले अनुरोध में टूल का परिणाम एक `function_call_output` आइटम के रूप में शामिल करें `input`.
- स्कीमा को न्यूनतम रखें; चलाने से पहले इनपुट की पुष्टि करें।
- का उपयोग करते समय `strict: true`, सभी प्रॉपर्टी को इसमें सूचीबद्ध करना होगा `required` और `additionalProperties: false` अनिवार्य है।

> **⚠️ `pydantic_function_tool()` संगत नहीं है**: यह `openai.pydantic_function_tool()` हेल्पर अब भी पुराना, नेस्टेड Chat Completions फ़ॉर्मैट बनाता है (`{"type": "function", "function": {"name": ...}}`). इसका उपयोग `responses.create()`के साथ न करें। टूल स्कीमा मैन्युअल रूप से परिभाषित करें या आउटपुट को फ़्लैट करने के लिए रैपर लिखें।

### टूल परिभाषा का फ़ॉर्मैट

Responses API एक **फ्लैट** टूल फ़ॉर्मैट का उपयोग करता है — `name`, `description`, `parameters` शीर्ष स्तर की keys हैं (के नीचे नेस्ट नहीं की गईं `function`).

**पहले (Chat Completions — नेस्टेड):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**बाद में (Responses API — फ्लैट):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

पूरा उदाहरण:
```python
tools = [
    {
        "type": "function",
        "name": "lookup_weather",
        "description": "Lookup the weather for a given city name.",
        "parameters": {
            "type": "object",
            "properties": {
                "city_name": {"type": "string", "description": "The city name"},
            },
            "required": ["city_name"],
            "additionalProperties": False,
        },
    }
]

response = client.responses.create(
    model=deployment,
    input=[
        {"role": "system", "content": "You are a weather chatbot."},
        {"role": "user", "content": "What's the weather in Berkeley?"},
    ],
    tools=tools,
    tool_choice="auto",
    store=False,
)
```

इसके साथ `strict: true` (स्कीमा प्रवर्तन):
```python
tools = [
    {
        "type": "function",
        "name": "lookup_weather",
        "description": "Lookup the weather for a given city name.",
        "strict": True,
        "parameters": {
            "type": "object",
            "properties": {
                "city_name": {"type": "string", "description": "The city name"},
            },
            "required": ["city_name"],       # All properties MUST be listed
            "additionalProperties": False,   # Required for strict mode
        },
    }
]
```

### टूल कॉल का पूरा चक्र (नतीजे चलाएँ और लौटाएँ)

जब मॉडल टूल कॉल का अनुरोध करे, तो इसका उपयोग करें `response.output` आइटम + `function_call_output` — **न कि** Chat Completions वाला `role: assistant` + `role: tool` तरीका।

```python
import json

messages = [
    {"role": "system", "content": "You are a weather chatbot."},
    {"role": "user", "content": "Is it sunny in Berkeley?"},
]

response = client.responses.create(
    model=deployment, input=messages, tools=tools, store=False,
)

tool_calls = [item for item in response.output if item.type == "function_call"]
if tool_calls:
    # Add the model's function_call items to conversation
    messages.extend(response.output)

    # Execute each tool and add results
    for tc in tool_calls:
        result = execute_tool(tc.name, json.loads(tc.arguments))
        messages.append({
            "type": "function_call_output",
            "call_id": tc.call_id,
            "output": json.dumps(result),
        })

    # Get final response with tool results
    response = client.responses.create(
        model=deployment, input=messages, tools=tools, store=False,
    )
    print(response.output_text)
```

### Few-shot टूल कॉल के उदाहरण

में टूल कॉल के few-shot उदाहरण देते समय `input`, उपयोग करें `function_call` और `function_call_output` आइटम। IDs की शुरुआत इससे होनी चाहिए `fc_`.

```python
messages = [
    {"role": "system", "content": "You are a product search assistant."},
    {"role": "user", "content": "Find climbing gear for outdoors"},
    {
        "type": "function_call",
        "id": "fc_example1",
        "call_id": "call_example1",
        "name": "search_database",
        "arguments": '{"search_query": "climbing gear outdoor"}',
    },
    {
        "type": "function_call_output",
        "call_id": "call_example1",
        "output": "Results: ...",
    },
    {"role": "user", "content": "Now find shoes under $50"},
]
```

```python
# Built-in web search example
resp = client.responses.create(
    model=deployment,
    tools=[{"type": "web_search_preview"}],
    input="What was a positive news story from today?",
    store=False,
)
print(resp.output_text)
```

## इमेज इनपुट

इमेज कंटेंट आइटम का प्रकार बदलकर `image_url` हो जाता है `input_image`, और URL नेस्टेड ऑब्जेक्ट से बदलकर एक फ्लैट स्ट्रिंग हो जाता है।

### इमेज इनपुट — पहले (Chat Completions)
```python
resp = client.chat.completions.create(
    model=deployment,
    messages=[
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "What's in this image?"},
                {
                    "type": "image_url",
                    "image_url": {"url": "https://example.com/image.jpg"},
                },
            ],
        }
    ],
    max_tokens=500,
)
print(resp.choices[0].message.content)
```

### इमेज इनपुट — बाद में (Responses API, URL)
```python
resp = client.responses.create(
    model=deployment,
    input=[
        {
            "role": "user",
            "content": [
                {"type": "input_text", "text": "What's in this image?"},
                {
                    "type": "input_image",
                    "image_url": "https://example.com/image.jpg",
                },
            ],
        }
    ],
    max_output_tokens=500,
    store=False,
)
print(resp.output_text)
```

### इमेज इनपुट — बाद में (Responses API, base64)
```python
import base64

def encode_image(image_path):
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode("utf-8")

base64_image = encode_image("path_to_your_image.jpg")

resp = client.responses.create(
    model=deployment,
    input=[
        {
            "role": "user",
            "content": [
                {"type": "input_text", "text": "What's in this image?"},
                {
                    "type": "input_image",
                    "image_url": f"data:image/jpeg;base64,{base64_image}",
                },
            ],
        }
    ],
    max_output_tokens=500,
    store=False,
)
print(resp.output_text)
```

> **मुख्य बदलाव**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (नेस्टेड ऑब्जेक्ट) → `"image_url": "..."` (फ्लैट स्ट्रिंग — या तो HTTPS URL या `data:image/...;base64,...` data URI), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) माइग्रेशन

**पहले अपना MAF संस्करण जाँचें** — माइग्रेशन इस बात पर निर्भर करता है कि आप MAF 1.0.0+ पर हैं या 1.0.0 से पहले के beta/या rc पर।

जाँचने के लिए: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

MAF 1.0.0+ में, `OpenAIChatClient` **पहले से Responses API का उपयोग करता है** — माइग्रेशन की ज़रूरत नहीं।

यदि कोडबेस पुराने `OpenAIChatCompletionClient` (का उपयोग करता है, जो `chat.completions.create`)का उपयोग करता है, तो उसकी जगह इसे रखें `OpenAIChatClient`:

पहले:
```python
from agent_framework.openai import OpenAIChatCompletionClient
from azure.identity.aio import DefaultAzureCredential, get_bearer_token_provider

async_credential = DefaultAzureCredential()
token_provider = get_bearer_token_provider(async_credential, "https://cognitiveservices.azure.com/.default")

client = OpenAIChatCompletionClient(
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT']}/openai/v1/",
    api_key=token_provider,
    model=os.environ["AZURE_OPENAI_CHAT_DEPLOYMENT"],
)
```

बाद में:
```python
from agent_framework.openai import OpenAIChatClient
from azure.identity.aio import DefaultAzureCredential, get_bearer_token_provider

async_credential = DefaultAzureCredential()
token_provider = get_bearer_token_provider(async_credential, "https://cognitiveservices.azure.com/.default")

client = OpenAIChatClient(
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT']}/openai/v1/",
    api_key=token_provider,
    model=os.environ["AZURE_OPENAI_CHAT_DEPLOYMENT"],
)
```

### MAF 1.0.0 से पहले (beta/और rc रिलीज़)

1.0.0 से पहले के MAF में, `OpenAIChatClient` Chat Completions का उपयोग करता था। अपग्रेड करें `agent-framework-openai>=1.0.0` जहाँ `OpenAIChatClient` डिफ़ॉल्ट रूप से Responses API का उपयोग करता है।

> **ध्यान दें**: यह `Agent`, `MCPStreamableHTTPTool`, और अन्य MAF APIs अपरिवर्तित रहते हैं — केवल क्लाइंट क्लास का इंपोर्ट और इंस्टैंशिएशन बदलता है।

## LangChain (`langchain-openai`) माइग्रेशन

जोड़ें `use_responses_api=True` को `ChatOpenAI()`. साथ ही, message content तक पहुँच को इससे बदलें `.content` से `.text`.

पहले:
```python
import azure.identity
from langchain_openai import ChatOpenAI
from pydantic import SecretStr

token_provider = azure.identity.get_bearer_token_provider(
    azure.identity.DefaultAzureCredential(),
    "https://cognitiveservices.azure.com/.default",
)
model = ChatOpenAI(
    model=os.environ.get("AZURE_OPENAI_CHAT_DEPLOYMENT"),
    base_url=os.environ["AZURE_OPENAI_ENDPOINT"] + "/openai/v1/",
    api_key=token_provider,
)

# ... agent invocation ...
result = await agent.ainvoke({"messages": [HumanMessage(content=query)]})
print(result['messages'][-1].content)
```

बाद में:
```python
import azure.identity
from langchain_openai import ChatOpenAI
from pydantic import SecretStr

token_provider = azure.identity.get_bearer_token_provider(
    azure.identity.DefaultAzureCredential(),
    "https://cognitiveservices.azure.com/.default",
)
model = ChatOpenAI(
    model=os.environ.get("AZURE_OPENAI_CHAT_DEPLOYMENT"),
    base_url=os.environ["AZURE_OPENAI_ENDPOINT"] + "/openai/v1/",
    api_key=token_provider,
    use_responses_api=True,
)

# ... agent invocation ...
result = await agent.ainvoke({"messages": [HumanMessage(content=query)]})
print(result['messages'][-1].text)
```

> **मुख्य बदलाव**: (1) `use_responses_api=True` कंस्ट्रक्टर में, (2) `.content` → `.text` response messages पर

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->