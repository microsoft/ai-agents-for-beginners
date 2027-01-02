# Responses API द्रुत सन्दर्भ (Python + Azure OpenAI)

> तलका सबै स्निपेटहरूले `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` र `client` पहिल्यै सुरु गरिएको छ भन्ने मान्छन् (क्लाइन्ट सेटअप हेर्नुहोस्).

## आधारभूत अनुरोध
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## क्लाइन्ट सेटअप — EntraID (सिफारिस गरिएको)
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

## क्लाइन्ट सेटअप — API कुञ्जी
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## एसिन्क्रोनस क्लाइन्ट सेटअप — EntraID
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

## स्पष्ट टेनेन्टसहित एसिन्क्रोनस क्लाइन्ट सेटअप — EntraID (बहु-टेनेन्ट)

Azure OpenAI स्रोत **अर्को टेनेन्टमा** भन्दा फरक टेनेन्टमा हुँदा, क्रेडेन्सियलमा `tenant_id` स्पष्ट रूपमा दिनुहोस्। विकास र/परीक्षणमा यो सामान्य हुन्छ, जहाँ विकासकर्ताको होम टेनेन्ट स्रोतको टेनेन्टभन्दा फरक हुन्छ।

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

## एसिन्क्रोनस क्लाइन्ट माइग्रेसन — पहिले/पछि

पहिले (बहिष्कृत):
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

पछि:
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

## पूर्ण सिन्क्रोनस माइग्रेसन — पहिले/पछि

पहिले (पुरानो — Azure OpenAI Chat Completions):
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

पछि (Responses API — Azure OpenAI v1 एन्डपोइन्ट):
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

## स्ट्रिमिङ (सिन्क्रोनस)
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

## स्ट्रिमिङ (एसिन्क्रोनस)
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

## वेब एप स्ट्रिमिङ — ब्याकएन्डदेखि फ्रन्टएन्डसम्मको स्वरूप

SSE स्ट्रिम गर्ने वेब एपलाई माइग्रेट गर्दा/फ्रन्टएन्डमा JSONL पठाउने अवस्थामा, **ब्याकएन्डको सिरियलाइजेसन ढाँचा** परिवर्तन हुन्छ। नयाँ ब्याकएन्ड आउटपुटलाई फ्रन्टएन्डको हालको पहुँच ढाँचा कायम राख्ने गरी बनाउनुहोस्, ताकि फ्रन्टएन्डमा कुनै परिवर्तन गर्न नपरोस्।

**पहिले** — Chat Completions ब्याकएन्डले सामान्यतया प्रत्येक चङ्कको `choices[0]` डिक्टलाई यसरी सिरियलाइज गर्थ्यो:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
फ्रन्टएन्डले पढ्ने: `response.delta.content` (च्वाइस वस्तुभित्रको गहिरो मार्ग).

**पछि** — Responses API ब्याकएन्डले उही फ्रन्टएन्ड पहुँच मार्ग कायम राख्ने न्यूनतम स्वरूप निकाल्छ:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
फ्रन्टएन्डले अझै पनि पढ्छ `response.delta.content` — **फ्रन्टएन्डमा कुनै परिवर्तन आवश्यक छैन**.

> **मुख्य कुरा**: Responses API को स्ट्रिमिङ स्वरूप (`event.type` + `event.delta`) Chat Completions भन्दा आधारभूत रूपमा फरक छ (`chunk.choices[0].delta.content`). तर ब्याकएन्डदेखि फ्रन्टएन्डसम्मको सम्झौता तपाईंले परिभाषित गर्न सक्नुहुन्छ। फ्रन्टएन्डले पहिले नै अपेक्षा गरेको स्वरूपसँग मिल्ने गरी ब्याकएन्ड आउटपुट बनाउनुहोस्।

## स्ट्रिमिङ इभेन्टहरूको क्रम

आधारभूत टेक्स्ट स्ट्रिमिङका लागि, `stream: true`भएमा API ले यी क्रममा इभेन्टहरू निकाल्छ:
1. `response.created` – रेस्पोन्स वस्तु प्रारम्भ भयो
2. `response.in_progress` – जेनेरेसन सुरु भयो
3. `response.output_item.added` – आउटपुट आइटम सिर्जना भयो
4. `response.content_part.added` – सामग्रीको भाग सुरु भयो
5. `response.output_text.delta` – टेक्स्टका चङ्कहरू (धेरैवटा, प्रत्येकमा `delta: string`)
6. `response.output_text.done` – टेक्स्ट जेनेरेसन सकियो
7. `response.content_part.done` – सामग्रीको भाग सकियो
8. `response.output_item.done` – आउटपुट आइटम सकियो
9. `response.completed` – पूरा रेस्पोन्स सम्पन्न भयो

आधारभूत टेक्स्ट स्ट्रिमिङका लागि, केवल `response.output_text.delta` (टेक्स्ट चङ्कहरूका लागि) र `response.completed` (समाप्तिका लागि).

## वेब एपहरूमा स्ट्रिमिङ त्रुटि व्यवस्थापन

वेब एपमा स्ट्रिमिङ गर्दा, एसिन्क्रोनस पुनरावृत्तिलाई `try/except` भित्र राख्नुहोस् र त्रुटिहरूलाई JSON का रूपमा पठाउनुहोस्, ताकि फ्रन्टएन्डले सहज रूपमा देखाउन सकोस् (उदाहरणका लागि, अनुरोध सीमा र अस्थायी विफलताहरू):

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

> **यो किन महत्त्वपूर्ण छ**: Azure OpenAI ले अनुरोध सीमा लाग्दा `429 Too Many Requests` फिर्ता गर्छ। `try/except`नभए स्ट्रिमिङ रेस्पोन्स चुपचाप बन्द हुन्छ। यो राखेमा फ्रन्टएन्डले `{"error": "Too Many Requests"}` पाउँछ र पुनः प्रयास गर्ने सूचना देखाउन सक्छ।

## स्ट्रिमिङ इभेन्टका प्रकारहरू (Python SDK)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## संवादको ढाँचा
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

## सामग्री फिल्टर त्रुटि व्यवस्थापन

त्रुटिको मुख्य भागको संरचना Chat Completions बाट Responses API मा परिवर्तन भएको छ।

पहिले (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

पछि (Responses API):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

मुख्य भिन्नताहरू:
- `innererror` आवरण **हटाइएको छ** — सामग्री फिल्टरका विवरणहरू अब `error.body`.
- `content_filter_result` (एकवचन) → `content_filters` (बहुवचन एरे) भित्र हुन्छन्, जसमा `content_filter_results` (बहुवचन विवरणहरू) प्रत्येक प्रविष्टिभित्र हुन्छन्।
- प्रत्येक प्रविष्टि `content_filters` मा `blocked`, `source_type`र `content_filter_results` प्रत्येक श्रेणीका विवरणहरू समावेश हुन्छन् (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

Responses API सामग्री फिल्टर त्रुटिको मुख्य भागको पूर्ण स्वरूप:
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

## कच्चा HTTP माइग्रेसन (requests/httpx)

यदि एपले SDK प्रयोग नगरी Azure OpenAI REST लाई सीधै कल गर्छ भने:

पहिले (Chat Completions):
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

पछि (Responses API):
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

> **ध्यान दिनुहोस्**: `output_text` Python SDK को वस्तुमा रहेको सुविधाजनक गुण हो। `Response` कच्चा REST JSON रेस्पोन्समा माथिल्लो तहमा `output_text` फिल्ड हुँदैन — टेक्स्ट यहाँ हुन्छ `output[0].content[0].text`.

## बहु-टर्न संवाद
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

सामग्री-प्रकारसहितको बहु-टर्न (स्पष्ट `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### मार्फत बहु-टर्न `previous_response_id` (विकल्प)

संवादको एरे आफैँ व्यवस्थापन गर्नुको सट्टा, तपाईं रेस्पोन्सहरूलाई सर्भर-साइडमा
प्रयोग गरेर श्रृङ्खलाबद्ध गर्न सक्नुहुन्छ `previous_response_id`. API ले प्रत्येक रेस्पोन्स भण्डारण गर्छ र
अघिल्ला टर्नहरूलाई स्वतः अगाडि थप्छ।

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

**कुन विकल्प कहिले प्रयोग गर्ने:**

| विधि | फाइदाहरू | बेफाइदाहरू |
|---|---|---|
| `input` एरे (म्यानुअल) | इतिहासमाथि पूर्ण नियन्त्रण; छोट्याउन वा/सारांश बनाउन सकिन्छ; सर्भर-साइड भण्डारण आवश्यक पर्दैन (`store=False`) | थप कोड चाहिन्छ; एरे तपाईंले व्यवस्थापन गर्नुपर्छ |
| `previous_response_id` | सरल कोड; स्वतः श्रृङ्खलाबद्ध हुन्छ | आवश्यक पर्छ `store=True` (पूर्वनिर्धारित); संवाद सर्भर-साइडमा भण्डारण हुन्छ; टर्नहरूबीच इतिहास परिमार्जन गर्न सकिँदैन |

> **माइग्रेसनसम्बन्धी सूचना:** धेरैजसो Chat Completions एपहरूले आफ्नै सन्देश एरे पहिले नै व्यवस्थापन गर्छन्, त्यसैले `input` एरेमा रूपान्तरण गर्नु १:१ को थप सीधा माइग्रेसन हो। `previous_response_id` नयाँ कोडका लागि वा संवाद इतिहास परिमार्जन गर्न नपर्ने अवस्थामा प्रयोग गर्नुहोस्।

## O-शृङ्खलाका तर्क मोडेलहरू (o1, o3-mini, o3, o4-mini)

Responses API मा माइग्रेट गर्दा O-शृङ्खलाका मोडेलहरूमा प्यारामिटरसम्बन्धी विशेष सीमाहरू हुन्छन्।

### O-शृङ्खलाका लागि प्यारामिटर म्यापिङ

| Chat Completions (O-शृङ्खला) | Responses API | टिप्पणीहरू |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | उच्च सेट गर्नुहोस् (4096+) — तर्क टोकनहरू पनि सीमामा गनिन्छन् |
| `reasoning_effort` | `reasoning.effort` | उपस्थित भए यथावत् राख्नुहोस् (कम/मध्यम/उच्च) |
| `temperature` | हटाउनुहोस् वा सेट गर्नुहोस् `1` | O-शृङ्खलाले मात्र स्वीकार गर्छ `1` |
| `top_p` | हटाउनुहोस् | O-शृङ्खलामा समर्थित छैन |
| `seed` | हटाउनुहोस् | Responses API मा समर्थित छैन |

### O-शृङ्खला पहिले/पछि

पहिले (O-शृङ्खलासहित Chat Completions):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

पछि (Responses API):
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

> **ध्यान दिनुहोस्**: टेक्स्ट डेल्टा निकाल्नुअघि O-शृङ्खलाका मोडेलहरूले तर्क भइरहँदा आउटपुटलाई बफर गर्न सक्छन्। स्ट्रिमिङ चलिरहन्छ, तर पहिलो `response.output_text.delta` इभेन्ट GPT मोडेलहरूको तुलनामा धेरै ढिलो आउन सक्छ।

## तर्क टोकनहरूमा पहुँच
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

> **महत्त्वपूर्ण**: प्रयोग गर्नुहोस् `max_output_tokens=1000` (५०–२०० होइन) तर्क मोडेलहरूको आन्तरिक तर्क प्रक्रियालाई ध्यानमा राख्न। अन्तिम आउटपुट सिर्जना गर्नुअघि मोडेलले आन्तरिक रूपमा तर्क टोकनहरू प्रयोग गर्छ।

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

## उपकरण प्रयोग

- फङ्सनहरू परिभाषित गर्नुहोस् `tools` मा **Responses API को समतल ढाँचासहित** — `name`, `description`र `parameters` माथिल्लो तहमा (भित्र राख्नुको सट्टा `function`).
- मोडेलले उपकरण कल गर्न भनेमा, आफ्नो एपमा त्यसलाई कार्यान्वयन गर्नुहोस् र अर्को अनुरोधमा उपकरणको नतिजालाई `function_call_output` भित्रको आइटमका रूपमा समावेश गर्नुहोस् `input`.
- स्किमा न्यूनतम राख्नुहोस्; कार्यान्वयन गर्नुअघि इनपुटहरू मान्य गर्नुहोस्।
- प्रयोग गर्दा `strict: true`, सबै गुणहरू `required` मा सूचीकृत हुनुपर्छ र `additionalProperties: false` अनिवार्य हुन्छ।

> **⚠️ `pydantic_function_tool()` असङ्गत छ**: यो `openai.pydantic_function_tool()` हेल्परले अझै पुरानो Chat Completions को नेस्टेड ढाँचा बनाउँछ (`{"type": "function", "function": {"name": ...}}`). यसलाई `responses.create()`सँग प्रयोग नगर्नुहोस्। उपकरण स्किमा आफैँ परिभाषित गर्नुहोस् वा आउटपुटलाई समतल बनाउने र्‍यापर लेख्नुहोस्।

### उपकरण परिभाषाको ढाँचा

Responses API ले **समतल** उपकरण ढाँचा प्रयोग गर्छ — `name`, `description`, `parameters` माथिल्लो तहका कुञ्जीहरू हुन् (भित्र नेस्टेड हुँदैनन् `function`).

**पहिले (Chat Completions — नेस्टेड):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**पछि (Responses API — समतल):**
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

प्रयोग गर्दा `strict: true` (स्किमा लागू गराउने):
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

### उपकरण कलको आवतजावत (कार्यान्वयन गरेर नतिजा फर्काउनुहोस्)

मोडेलले उपकरण कल अनुरोध गर्दा, प्रयोग गर्नुहोस् `response.output` आइटमहरू + `function_call_output` — **यसको सट्टा** Chat Completions को `role: assistant` + `role: tool` ढाँचा।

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

### Few-shot उपकरण कलका उदाहरणहरू

उपकरण कलका few-shot उदाहरणहरू दिने बेला `input`मा, प्रयोग गर्नुहोस् `function_call` र `function_call_output` आइटमहरू। ID हरूको सुरुआत यसबाट हुनुपर्छ `fc_`.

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

## छवि इनपुट

छविको सामग्री आइटमहरूको प्रकार `image_url` बाट `input_image`मा परिवर्तन हुन्छ, र URL नेस्टेड वस्तुबाट समतल स्ट्रिङमा परिवर्तन हुन्छ।

### छवि इनपुट — पहिले (Chat Completions)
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

### छवि इनपुट — पछि (Responses API, URL)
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

### छवि इनपुट — पछि (Responses API, base64)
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

> **मुख्य परिवर्तनहरू**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (नेस्टेड वस्तु) → `"image_url": "..."` (समतल स्ट्रिङ — HTTPS URL वा `data:image/...;base64,...` data URI), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) माइग्रेसन

**पहिले आफ्नो MAF संस्करण जाँच गर्नुहोस्** — तपाईं MAF 1.0.0+ मा हुनुहुन्छ वा 1.0.0 भन्दा पहिलेको बिटामा हुनुहुन्छ भन्नेमा माइग्रेसन निर्भर हुन्छ/rc.

जाँच्नका लागि: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

MAF 1.0.0+ मा, `OpenAIChatClient` **पहिल्यै Responses API प्रयोग गर्छ** — माइग्रेसन आवश्यक छैन।

यदि कोडबेसले पुरानो `OpenAIChatCompletionClient` (प्रयोग गर्छ, जसले `chat.completions.create`)प्रयोग गर्छ, भने त्यसलाई यसले प्रतिस्थापन गर्नुहोस् `OpenAIChatClient`:

पहिले:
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

पछि:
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

### MAF 1.0.0 भन्दा पहिलेको (बिटा/rc संस्करणहरू)

1.0.0 भन्दा पहिलेको MAF मा, `OpenAIChatClient` ले Chat Completions प्रयोग गर्थ्यो। यसमा अपग्रेड गर्नुहोस् `agent-framework-openai>=1.0.0` जहाँ `OpenAIChatClient` पूर्वनिर्धारित रूपमा Responses API प्रयोग गर्छ।

> **ध्यान दिनुहोस्**: यो `Agent`, `MCPStreamableHTTPTool`, र अन्य MAF API हरू अपरिवर्तित रहन्छन् — क्लाइन्ट क्लासको इम्पोर्ट र इन्स्ट्यान्सिएसन मात्र परिवर्तन हुन्छ।

## LangChain (`langchain-openai`) माइग्रेसन

थप्नुहोस् `use_responses_api=True` मा `ChatOpenAI()`. साथै सन्देशको सामग्री पहुँचलाई यसबाट `.content` मा अद्यावधिक गर्नुहोस्। `.text`.

पहिले:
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

पछि:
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

> **मुख्य परिवर्तनहरू**: (1) `use_responses_api=True` कन्स्ट्रक्टरमा, (2) `.content` → `.text` रेस्पोन्स सन्देशहरूमा

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->