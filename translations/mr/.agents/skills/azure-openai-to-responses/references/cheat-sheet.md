# Responses API ची झटपट संदर्भपत्रिका (Python + Azure OpenAI)

> खालील सर्व स्निपेट्समध्ये असे गृहीत धरले आहे की `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` आणि `client` आधीच सुरू केलेले आहेत (क्लायंट सेटअप पहा).

## मूलभूत विनंती
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## क्लायंट सेटअप — EntraID (शिफारस केलेले)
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

## क्लायंट सेटअप — API की
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## Async क्लायंट सेटअप — EntraID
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

## स्पष्ट tenant सह Async क्लायंट सेटअप — EntraID (एकाधिक tenant)

Azure OpenAI संसाधन **वेगळ्या tenant मध्ये** असल्यास, credential मध्ये स्पष्टपणे पास करा. हे dev `tenant_id` आणि/test परिस्थितींमध्ये सामान्य आहे, जिथे डेव्हलपरचा home tenant आणि resource tenant वेगळे असतात.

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

## Async क्लायंट स्थलांतर — आधी/नंतर

आधी (अप्रचलित):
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

नंतर:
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

## पूर्ण sync स्थलांतर — आधी/नंतर

आधी (जुने — Azure OpenAI Chat Completions):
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

नंतर (Responses API — Azure OpenAI v1 endpoint):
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

## वेब अॅप स्ट्रीमिंग — बॅकएंड-टू-फ्रंटएंड रचना

SSE/JSONL स्वरूपाचा डेटा फ्रंटएंडला स्ट्रीम करणारे वेब अॅप स्थलांतरित करताना, **बॅकएंड सिरीयलायझेशन स्वरूप** बदलते. फ्रंटएंडचे विद्यमान ऍक्सेस नमुने जपतील असे नवीन बॅकएंड आउटपुट तयार करा, म्हणजे फ्रंटएंडमध्ये बदल करण्याची गरज पडणार नाही.

**आधी** — Chat Completions बॅकएंडमध्ये सामान्यतः प्रत्येक chunk चा `choices[0]` dict:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
फ्रंटएंडचे वाचन: `response.delta.content` (choice ऑब्जेक्टमधील खोल पाथ).

**नंतर** — Responses API बॅकएंड त्याच फ्रंटएंड ऍक्सेस पाथला जपणारी किमान रचना देतो:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
फ्रंटएंड अजूनही वाचतो `response.delta.content` — **फ्रंटएंडमध्ये बदल करण्याची गरज नाही**.

> **मुख्य मुद्दा**: Responses API ची स्ट्रीमिंग रचना (`event.type` + `event.delta`) Chat Completions पेक्षा मूलभूतपणे वेगळी आहे (`chunk.choices[0].delta.content`). पण तुमचा बॅकएंड-टू-फ्रंटएंड करार तुम्हीच ठरवता. फ्रंटएंडला आधीपासून अपेक्षित असलेल्या रचनेशी जुळणारे बॅकएंड आउटपुट तयार करा.

## स्ट्रीमिंग इव्हेंटचा क्रम

जेव्हा `stream: true`, तेव्हा API या क्रमाने इव्हेंट पाठवते:
1. `response.created` – response ऑब्जेक्ट सुरू केला
2. `response.in_progress` – जनरेशन सुरू झाले
3. `response.output_item.added` – आउटपुट आयटम तयार केला
4. `response.content_part.added` – कंटेंट भाग सुरू झाला
5. `response.output_text.delta` – मजकूराचे chunks (अनेक; प्रत्येकामध्ये `delta: string`)
6. `response.output_text.done` – मजकूर जनरेशन पूर्ण झाले
7. `response.content_part.done` – कंटेंट भाग पूर्ण झाला
8. `response.output_item.done` – आउटपुट आयटम पूर्ण झाला
9. `response.completed` – पूर्ण response पूर्ण झाला

मूलभूत मजकूर स्ट्रीमिंगसाठी, फक्त हे हाताळा `response.output_text.delta` (मजकूराच्या chunks साठी) आणि `response.completed` (पूर्णतेसाठी).

## वेब अॅपमध्ये स्ट्रीमिंग त्रुटी हाताळणे

वेब अॅपमध्ये स्ट्रीमिंग करताना, async iteration ला यामध्ये गुंडाळा `try/except` आणि त्रुटी JSON स्वरूपात द्या, जेणेकरून फ्रंटएंड त्या योग्यरीत्या दाखवू शकेल (उदा., rate limits, तात्पुरते अपयश):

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

> **हे महत्त्वाचे का आहे**: Azure OpenAI परत करते `429 Too Many Requests` rate limiting दरम्यान. हे नसल्यास `try/except`, स्ट्रीमिंग response निःशब्दपणे बंद होते. हे असल्यास, फ्रंटएंडला `{"error": "Too Many Requests"}` मिळते आणि तो पुन्हा प्रयत्न करण्याची सूचना दाखवू शकतो.

## स्ट्रीमिंग इव्हेंटचे प्रकार (Python SDK)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## संभाषणाचे स्वरूप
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

## कंटेंट फिल्टर त्रुटी हाताळणे

त्रुटीच्या मुख्य भागाची रचना Chat Completions वरून Responses API मध्ये बदलली आहे.

आधी (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

नंतर (Responses API):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

मुख्य फरक:
- `innererror` wrapper **काढून टाकला आहे** — कंटेंट फिल्टरचे तपशील आता `error.body`.
- `content_filter_result` (एकवचनी) → `content_filters` (अनेकवचनी array) यात समाविष्ट आहेत `content_filter_results` (अनेकवचनी) प्रत्येक नोंदीमध्ये.
- मधील प्रत्येक नोंदीत `content_filters` आहे `blocked`, `source_type`, आणि `content_filter_results` प्रत्येक श्रेणीचे तपशील आहेत (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

Responses API च्या कंटेंट फिल्टर त्रुटीच्या मुख्य भागाची संपूर्ण रचना:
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

## कच्चे HTTP स्थलांतर (requests/httpx)

अॅप SDK वापरण्याऐवजी Azure OpenAI REST ला थेट कॉल करत असल्यास:

आधी (Chat Completions):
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

नंतर (Responses API):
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

> **टीप**: `output_text` ही Python SDK च्या `Response` ऑब्जेक्टवरील सोयीची property आहे. कच्च्या REST JSON response मध्ये शीर्ष-स्तरीय `output_text` फील्ड नसते — मजकूर येथे असतो `output[0].content[0].text`.

## अनेक टप्प्यांचे संभाषण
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

कंटेंट-प्रकारानुसार अनेक टप्प्यांचे संभाषण (स्पष्ट `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### वापरून अनेक टप्प्यांचे संभाषण `previous_response_id` (पर्याय)

संभाषणाचा array स्वतः व्यवस्थापित करण्याऐवजी, तुम्ही responses एकमेकांना जोडू शकता
सर्व्हर-साइडवर `previous_response_id`. API प्रत्येक response साठवते आणि
मागील टप्पे आपोआप सुरुवातीला जोडते.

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

**कोणता पर्याय वापरावा:**

| पद्धत | फायदे | तोटे |
|---|---|---|
| `input` array (मॅन्युअल) | इतिहासावर पूर्ण नियंत्रण; तो कमी करू शकता/सारांशित करू शकता; सर्व्हर-साइड स्टोरेजची गरज नाही (`store=False`) | अधिक कोड; array तुम्ही व्यवस्थापित करता |
| `previous_response_id` | सोपे कोड; आपोआप chaining | आवश्यक आहे `store=True` (डीफॉल्ट); संभाषण सर्व्हर-साइडवर साठवले जाते; टप्प्यांदरम्यान इतिहास बदलता येत नाही |

> **स्थलांतराची टीप:** बहुतेक Chat Completions अॅप्स स्वतःचा message array आधीच व्यवस्थापित करतात, त्यामुळे त्यांना `input` array मध्ये रूपांतरित करणे हे अधिक थेट 1:1 स्थलांतर आहे. नवीन कोडसाठी किंवा संभाषणाचा इतिहास हाताळण्याची गरज नसल्यास वापरा `previous_response_id` .

## O-series reasoning मॉडेल्स (o1, o3-mini, o3, o4-mini)

Responses API मध्ये स्थलांतर करताना O-series मॉडेल्सवर काही विशिष्ट parameter मर्यादा असतात.

### O-series साठी parameter मॅपिंग

| Chat Completions (o-series) | Responses API | टिपा |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | कमाल मूल्य सेट करा (4096+) — reasoning tokens मर्यादेत मोजले जातात |
| `reasoning_effort` | `reasoning.effort` | असल्यास तसेच ठेवा (low/medium/high) |
| `temperature` | काढून टाका किंवा यावर सेट करा `1` | O-series मध्ये फक्त हेच स्वीकारले जाते `1` |
| `top_p` | काढून टाका | O-series वर समर्थित नाही |
| `seed` | काढून टाका | Responses API मध्ये समर्थित नाही |

### O-series — आधी/नंतर

आधी (o-series सह Chat Completions):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

नंतर (Responses API):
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

> **टीप**: O-series मॉडेल्स मजकूराचे deltas पाठवण्यापूर्वी reasoning दरम्यान आउटपुट बफर करू शकतात. स्ट्रीमिंग तरीही कार्य करते, परंतु पहिला `response.output_text.delta` इव्हेंट GPT मॉडेल्सच्या तुलनेत अधिक उशिरा येऊ शकतो.

## reasoning tokens मिळवणे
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

> **महत्त्वाचे**: वापरा `max_output_tokens=1000` (50–200 नव्हे) reasoning मॉडेल्सच्या अंतर्गत reasoning प्रक्रियेसाठी. अंतिम आउटपुट तयार करण्यापूर्वी मॉडेल अंतर्गतरीत्या reasoning tokens वापरते.

## संरचित आउटपुट — JSON Schema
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

## टूल वापरणे

- यामध्ये functions परिभाषित करा `tools` सह **सपाट Responses API स्वरूप** — `name`, `description`, आणि `parameters` शीर्ष-स्तरावर (याच्या खाली नेस्ट न करता `function`).
- मॉडेलने टूल कॉल करण्यास सांगितल्यास, ते तुमच्या अॅपमध्ये चालवा आणि पुढील विनंतीत टूलचा परिणाम `function_call_output` आयटम म्हणून `input`.
- समाविष्ट करा. Schema किमान ठेवा; अंमलबजावणीपूर्वी इनपुटची पडताळणी करा.
- वापरताना `strict: true`, सर्व properties यादीत असणे आवश्यक आहे `required` आणि `additionalProperties: false` अनिवार्य आहे.

> **⚠️ `pydantic_function_tool()` सुसंगत नाही**: हा `openai.pydantic_function_tool()` helper अजूनही जुने Chat Completions नेस्टेड स्वरूप तयार करतो (`{"type": "function", "function": {"name": ...}}`). याचा वापर `responses.create()`सोबत करू नका. टूल schema स्वतः परिभाषित करा किंवा आउटपुट सपाट करण्यासाठी wrapper लिहा.

### टूल व्याख्या स्वरूप

Responses API मध्ये **सपाट** टूल स्वरूप वापरले जाते — `name`, `description`, `parameters` शीर्ष-स्तरीय keys असतात (याच्या खाली नेस्ट केलेले नसतात `function`).

**आधी (Chat Completions — नेस्टेड):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**नंतर (Responses API — सपाट):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

संपूर्ण उदाहरण:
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

यासह `strict: true` (schema अंमलबजावणी):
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

### टूल कॉलची पूर्ण फेरी (परिणाम कार्यान्वित करून परत करा)

मॉडेलने टूल कॉलची विनंती केल्यावर, वापरा `response.output` आयटम + `function_call_output` — **नाही** Chat Completions चा `role: assistant` + `role: tool` नमुना.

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

### Few-shot टूल कॉलची उदाहरणे

टूल कॉलची few-shot उदाहरणे देताना `input`, वापरा `function_call` आणि `function_call_output` आयटम. ID ची सुरुवात याने झाली पाहिजे `fc_`.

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

## प्रतिमा इनपुट

प्रतिमा कंटेंट आयटमचा प्रकार यावरून बदलतो `image_url` यावर `input_image`, आणि URL नेस्टेड ऑब्जेक्टऐवजी सपाट स्ट्रिंग बनतो.

### प्रतिमा इनपुट — आधी (Chat Completions)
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

### प्रतिमा इनपुट — नंतर (Responses API, URL)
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

### प्रतिमा इनपुट — नंतर (Responses API, base64)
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

> **मुख्य बदल**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (नेस्टेड ऑब्जेक्ट) → `"image_url": "..."` (सपाट स्ट्रिंग — HTTPS URL किंवा `data:image/...;base64,...` data URI), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) स्थलांतर

**सर्वप्रथम तुमची MAF आवृत्ती तपासा** — तुम्ही MAF 1.0.0+ वापरत आहात की 1.0.0 पूर्वीची beta आवृत्ती, यावर स्थलांतर अवलंबून आहे/rc.

तपासण्यासाठी: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

MAF 1.0.0+ मध्ये, `OpenAIChatClient` **आधीपासूनच Responses API वापरते** — स्थलांतराची गरज नाही.

कोडबेसमध्ये जुने `OpenAIChatCompletionClient` (वापरले असल्यास, जे `chat.completions.create`)वापरते, तर त्याऐवजी हे वापरा `OpenAIChatClient`:

आधी:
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

नंतर:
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

### MAF 1.0.0 पूर्वी (beta/rc प्रकाशने)

1.0.0 पूर्वीच्या MAF मध्ये, `OpenAIChatClient` Chat Completions वापरले जात असे. यावर अपग्रेड करा `agent-framework-openai>=1.0.0` जिथे `OpenAIChatClient` डीफॉल्टनुसार Responses API वापरते.

> **टीप**: हे `Agent`, `MCPStreamableHTTPTool`, तसेच इतर MAF APIs बदलत नाहीत — फक्त client class चे import आणि instantiation बदलतात.

## LangChain (`langchain-openai`) स्थलांतर

जोडा `use_responses_api=True` मध्ये `ChatOpenAI()`. तसेच message content मिळवण्याची पद्धत यावरून बदला `.content` यावर `.text`.

आधी:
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

नंतर:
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

> **मुख्य बदल**: (1) `use_responses_api=True` constructor मध्ये, (2) `.content` → `.text` response messages वर.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->