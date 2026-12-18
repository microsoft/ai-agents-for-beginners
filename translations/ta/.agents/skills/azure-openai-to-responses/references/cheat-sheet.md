# Responses API விரைவு வழிகாட்டி (Python + Azure OpenAI)

> கீழே உள்ள அனைத்து குறியீட்டுத் துணுக்குகளும் `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` மற்றும் `client` ஏற்கனவே தொடக்கநிலைப்படுத்தப்பட்டுள்ளன எனக் கருதுகின்றன (கிளையண்ட் அமைப்பைப் பார்க்கவும்).

## அடிப்படை கோரிக்கை
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## கிளையண்ட் அமைப்பு — EntraID (பரிந்துரைக்கப்படுகிறது)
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

## கிளையண்ட் அமைப்பு — API விசை
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## ஒத்திசைவற்ற கிளையண்ட் அமைப்பு — EntraID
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

## வெளிப்படையான tenant உடனான ஒத்திசைவற்ற கிளையண்ட் அமைப்பு — EntraID (பல tenant-கள் கொண்ட)

Azure OpenAI வளம் இயல்புநிலை tenant-ஐ விட **வேறுபட்ட tenant-இல்** இருக்கும்போது, நற்சான்றிதழுக்கு இதை வெளிப்படையாக அனுப்பவும் `tenant_id` இது பொதுவாக dev/சோதனைச் சூழல்களில் நிகழும்; அப்போது டெவலப்பரின் முகப்பு tenant, வளத்தின் tenant-இலிருந்து வேறுபடும்.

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

## ஒத்திசைவற்ற கிளையண்ட் இடம்பெயர்வு — முன்பு/பிறகு

முன்பு (நீக்கப்படவுள்ள):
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

பிறகு:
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

## முழுமையான ஒத்திசைவு இடம்பெயர்வு — முன்பு/பிறகு

முன்பு (மரபு — Azure OpenAI Chat Completions):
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

பிறகு (Responses API — Azure OpenAI v1 endpoint):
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

## ஸ்ட்ரீமிங் (ஒத்திசைவு)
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

## ஸ்ட்ரீமிங் (ஒத்திசைவற்ற)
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

## வலைப் பயன்பாட்டு ஸ்ட்ரீமிங் — பின்புறத்திலிருந்து முன்புறத்திற்கான வடிவம்

SSE JSONL-ஐ முன்புறத்திற்கு ஸ்ட்ரீம் செய்யும் வலைப் பயன்பாட்டை இடம்பெயர்க்கும்போது/முன்புறத்திற்கு **பின்புறத் தொடர் வடிவம்** மாறுகிறது. முன்புறத்தில் மாற்றங்கள் தேவையில்லாதவாறு, அதன் தற்போதைய அணுகல் முறைகளைப் பாதுகாக்கும் வகையில் புதிய பின்புற வெளியீட்டை வடிவமைக்கவும்.

**முன்பு** — Chat Completions பின்புறம் பொதுவாக ஒவ்வொரு துண்டின் `choices[0]` அகராதியையும் தொடராக்கியது:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
முன்புறம் படித்தது: `response.delta.content` (choice பொருளுக்குள் உள்ள ஆழமான பாதையை).

**பிறகு** — Responses API பின்புறம், அதே முன்புற அணுகல் பாதையைப் பாதுகாக்கும் குறைந்தபட்ச வடிவத்தை வெளியிடுகிறது:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
முன்புறம் இன்னும் இதையே படிக்கிறது `response.delta.content` — **முன்புறத்தில் மாற்றங்கள் தேவையில்லை**.

> **முக்கியக் கருத்து**: Responses API ஸ்ட்ரீமிங் வடிவம் (`event.type` + `event.delta`) Chat Completions-இலிருந்து அடிப்படையிலேயே வேறுபட்டது (`chunk.choices[0].delta.content`). ஆனால் பின்புறத்திலிருந்து முன்புறத்திற்கான ஒப்பந்தத்தை நீங்கள் வரையறுக்கலாம். முன்புறம் ஏற்கனவே எதிர்பார்ப்பதற்கு ஏற்றவாறு பின்புற வெளியீட்டை வடிவமைக்கவும்.

## ஸ்ட்ரீமிங் நிகழ்வுகளின் வரிசை

போது `stream: true`, API நிகழ்வுகளை இந்த வரிசையில் வெளியிடுகிறது:
1. `response.created` – response பொருள் தொடக்கநிலைப்படுத்தப்பட்டது
2. `response.in_progress` – உருவாக்கம் தொடங்கியது
3. `response.output_item.added` – வெளியீட்டுப் பொருள் உருவாக்கப்பட்டது
4. `response.content_part.added` – உள்ளடக்கப் பகுதி தொடங்கியது
5. `response.output_text.delta` – உரைத் துணுக்குகள் (பல துணுக்குகள்; ஒவ்வொன்றிலும் `delta: string`)
6. `response.output_text.done` – உரை உருவாக்கம் முடிந்தது
7. `response.content_part.done` – உள்ளடக்கப் பகுதி முடிந்தது
8. `response.output_item.done` – வெளியீட்டுப் பொருள் முடிந்தது
9. `response.completed` – முழு response நிறைவடைந்தது

அடிப்படை உரை ஸ்ட்ரீமிங்கிற்கு, இவற்றை மட்டும் கையாளவும் `response.output_text.delta` (உரைத் துணுக்குகளுக்கு) மற்றும் `response.completed` (நிறைவுக்காக).

## வலைப் பயன்பாடுகளில் ஸ்ட்ரீமிங் பிழைகளைக் கையாளுதல்

வலைப் பயன்பாட்டில் ஸ்ட்ரீமிங் செய்யும்போது, ஒத்திசைவற்ற மறு செய்கையை இதனுள் சுற்றி `try/except` பிழைகளை JSON ஆக வழங்கவும்; இதனால் முன்புறம் அவற்றை நேர்த்தியாகக் காட்ட முடியும் (எ.கா., கோரிக்கை வரம்பு மீறல்கள், தற்காலிகத் தோல்விகள்):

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

> **இது ஏன் முக்கியம்**: Azure OpenAI, வரம்பு கட்டுப்பாட்டின்போது `429 Too Many Requests` ஐத் திருப்பி அனுப்புகிறது. இது இல்லாமல் `try/except`ஸ்ட்ரீமிங் பதில் அமைதியாக நின்றுவிடும். இதனுடன், முன்புறம் `{"error": "Too Many Requests"}` ஐப் பெற்று மீண்டும் முயற்சிப்பதற்கான அறிவுறுத்தலைக் காட்டும்.

## ஸ்ட்ரீமிங் நிகழ்வு வகைகள் (Python SDK)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## உரையாடல் வடிவம்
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

## உள்ளடக்க வடிகட்டி பிழைகளைக் கையாளுதல்

பிழை உடல் அமைப்பு Chat Completions-இலிருந்து Responses API-க்கு மாறியுள்ளது.

முன்பு (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

பிறகு (Responses API):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

முக்கிய வேறுபாடுகள்:
- `innererror` சுற்றுப்பெட்டி **நீக்கப்பட்டுள்ளது** — உள்ளடக்க வடிகட்டி விவரங்கள் இப்போது `error.body`.
- `content_filter_result` (ஒற்றை) → `content_filters` (பன்மை வரிசையில்) உள்ளடங்கியுள்ளன `content_filter_results` (பன்மை) ஒவ்வொரு உள்ளீட்டினுள்ளும்.
- இதிலுள்ள ஒவ்வொரு உள்ளீடும் `content_filters` கொண்டுள்ளது `blocked`, `source_type`, மேலும் `content_filter_results` ஒவ்வொரு வகைக்குமான விவரங்களுடன் (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

முழுமையான Responses API உள்ளடக்க வடிகட்டி பிழை உடல் அமைப்பு:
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

## மூல HTTP இடம்பெயர்வு (requests/httpx)

SDK-ஐப் பயன்படுத்தாமல், பயன்பாடு Azure OpenAI REST-ஐ நேரடியாக அழைத்தால்:

முன்பு (Chat Completions):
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

பிறகு (Responses API):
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

> **குறிப்பு**: `output_text` என்பது Python SDK-இன் `Response` பொருளில் உள்ள வசதிப் பண்பு. மூல REST JSON பதிலில் உயர்மட்ட `output_text` புலம் இல்லை — உரை இங்கு உள்ளது `output[0].content[0].text`.

## பல-சுற்று உரையாடல்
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

உள்ளடக்க வகை கொண்ட பல-சுற்று (வெளிப்படையான `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### மூலம் பல-சுற்று `previous_response_id` (மாற்று)

உரையாடல் வரிசையை நீங்களே நிர்வகிப்பதற்குப் பதிலாக, பதில்களை ஒன்றோடொன்று இணைக்கலாம்
சேவையகப் பக்கத்தில் `previous_response_id`. API ஒவ்வொரு பதிலையும் சேமித்து
முந்தைய சுற்றுகளைத் தானாகவே முன்சேர்க்கிறது.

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

**எதை எப்போது பயன்படுத்துவது:**

| அணுகுமுறை | நன்மைகள் | குறைபாடுகள் |
|---|---|---|
| `input` வரிசை (கைமுறை) | வரலாற்றின் மீது முழுக் கட்டுப்பாடு; சுருக்கலாம்/; சேவையகப் பக்கச் சேமிப்பு தேவையில்லை (`store=False`) | அதிகக் குறியீடு; வரிசையை நீங்களே நிர்வகிக்க வேண்டும் |
| `previous_response_id` | எளிய குறியீடு; தானியங்கித் தொடர் இணைப்பு | தேவை `store=True` (இயல்புநிலை); உரையாடல் சேவையகத்தில் சேமிக்கப்படும்; சுற்றுகளுக்கு இடையில் வரலாற்றை மாற்ற முடியாது |

> **இடம்பெயர்வு குறிப்பு:** பெரும்பாலான Chat Completions பயன்பாடுகள் ஏற்கனவே தங்கள் சொந்த செய்தி வரிசையை நிர்வகிக்கின்றன; ஆகவே இதற்கு மாற்றுவது `input` வரிசை என்பது நேரடியான 1:1 இடம்பெயர்வாகும். புதிய குறியீட்டில் அல்லது உரையாடல் வரலாற்றைக் கையாளத் தேவையில்லாதபோது இதைப் பயன்படுத்தவும் `previous_response_id` .

## O-series பகுத்தறிவு மாதிரிகள் (o1, o3-mini, o3, o4-mini)

Responses API-க்கு இடம்பெயரும்போது, O-series மாதிரிகளுக்குத் தனித்துவமான அளவுருக் கட்டுப்பாடுகள் உள்ளன.

### o-series-க்கான அளவுரு வரைபடம்

| Chat Completions (o-series) | Responses API | குறிப்புகள் |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | அதிகமாக அமைக்கவும் (4096+) — பகுத்தறிவு token-களும் வரம்பில் கணக்கிடப்படும் |
| `reasoning_effort` | `reasoning.effort` | இருந்தால் அப்படியே வைத்திருக்கவும் (குறைவு/நடுத்தரம்/அதிகம்) |
| `temperature` | நீக்கவும் அல்லது இதற்கு அமைக்கவும் `1` | O-series ஏற்றுக்கொள்வது `1` |
| `top_p` | நீக்கவும் | O-series-இல் ஆதரிக்கப்படாது |
| `seed` | நீக்கவும் | Responses API-இல் ஆதரிக்கப்படாது |

### O-series முன்பு/பிறகு

முன்பு (O-series உடனான Chat Completions):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

பிறகு (Responses API):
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

> **குறிப்பு**: உரை வேறுபாடுகளை வெளியிடுவதற்கு முன், O-series மாதிரிகள் பகுத்தறிவின்போது வெளியீட்டைத் தற்காலிகமாகச் சேமிக்கலாம். ஸ்ட்ரீமிங் தொடர்ந்து இயங்கும்; ஆனால் முதல் `response.output_text.delta` நிகழ்வு, GPT மாதிரிகளைவிட அதிகத் தாமதத்திற்குப் பிறகே வரக்கூடும்.

## பகுத்தறிவு token-களை அணுகுதல்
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

> **முக்கியம்**: பயன்படுத்தவும் `max_output_tokens=1000` (50–200 அல்ல) பகுத்தறிவு மாதிரிகளின் உள் பகுத்தறிவு செயல்முறையைக் கணக்கில் கொள்ள. இறுதி வெளியீட்டை உருவாக்குவதற்கு முன், மாதிரி உள்முறையில் பகுத்தறிவு token-களைப் பயன்படுத்துகிறது.

## கட்டமைக்கப்பட்ட வெளியீடு — JSON Schema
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

## கருவிப் பயன்பாடு

- செயல்பாடுகளை இங்கு வரையறுக்கவும் `tools` உடன் **தட்டையான Responses API வடிவத்தில்** — `name`, `description`, மேலும் `parameters` உயர்மட்டத்தில் (இதன் கீழ் உள்ளமைக்காமல் `function`).
- மாதிரி ஒரு கருவியை அழைக்கக் கோரும்போது, அதை உங்கள் பயன்பாட்டில் செயல்படுத்தி, அடுத்த கோரிக்கையில் கருவியின் முடிவை ஒரு `function_call_output` உருப்படியாகச் சேர்க்கவும் `input`.
- Schema-களை எளிமையாக வைத்திருங்கள்; செயல்படுத்துவதற்கு முன் உள்ளீடுகளைச் சரிபார்க்கவும்.
- பயன்படுத்தும்போது `strict: true`, எல்லா பண்புகளும் `required` இல் பட்டியலிடப்பட வேண்டும்; மேலும் `additionalProperties: false` கட்டாயமானது.

> **⚠️ `pydantic_function_tool()` ஒத்துப்போகாது**: இந்த `openai.pydantic_function_tool()` உதவிச் செயல்பாடு இன்னும் பழைய Chat Completions உள்ளமைக்கப்பட்ட வடிவத்தையே உருவாக்குகிறது (`{"type": "function", "function": {"name": ...}}`). இதை `responses.create()`உடன் பயன்படுத்த வேண்டாம். கருவி Schema-களை கைமுறையாக வரையறுக்கவும் அல்லது வெளியீட்டைத் தட்டையாக்கும் wrapper ஒன்றை எழுதவும்.

### கருவி வரையறை வடிவம்

Responses API பயன்படுத்துவது **தட்டையான** கருவி வடிவம் — `name`, `description`, `parameters` உயர்மட்ட விசைகள் (இதன் கீழ் உள்ளமைக்கப்படவில்லை `function`).

**முன்பு (Chat Completions — உள்ளமைக்கப்பட்டது):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**பிறகு (Responses API — தட்டையானது):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

முழு எடுத்துக்காட்டு:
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

உடன் `strict: true` (Schema செயலாக்கம்):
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

### கருவி அழைப்பு — சுற்றுப்பயணம் (செயல்படுத்தி முடிவுகளைத் திருப்பி அனுப்புதல்)

மாதிரி கருவி அழைப்பைக் கோரும்போது, இதைப் பயன்படுத்தவும் `response.output` உருப்படிகள் + `function_call_output` — **அல்ல** Chat Completions `role: assistant` + `role: tool` முறையைப்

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

### சில-எடுத்துக்காட்டு கருவி அழைப்பு எடுத்துக்காட்டுகள்

கருவி அழைப்புகளின் சில-எடுத்துக்காட்டு உதாரணங்களை வழங்கும்போது `input`, இதைப் பயன்படுத்தவும் `function_call` மற்றும் `function_call_output` உருப்படிகள். ID-கள் இதிலிருந்து தொடங்க வேண்டும் `fc_`.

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

## பட உள்ளீடு

பட உள்ளடக்க உருப்படிகளின் வகை `image_url` என்பதிலிருந்து `input_image`என மாறுகிறது; URL-மும் உள்ளமைக்கப்பட்ட பொருளிலிருந்து தட்டையான சரமாக மாறுகிறது.

### பட உள்ளீடு — முன்பு (Chat Completions)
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

### பட உள்ளீடு — பிறகு (Responses API, URL)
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

### பட உள்ளீடு — பிறகு (Responses API, base64)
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

> **முக்கிய மாற்றங்கள்**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (உள்ளமைக்கப்பட்ட பொருள்) → `"image_url": "..."` (தட்டையான சரம் — HTTPS URL அல்லது `data:image/...;base64,...` தரவு URI), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) இடம்பெயர்வு

**முதலில் உங்கள் MAF பதிப்பைச் சரிபார்க்கவும்** — நீங்கள் MAF 1.0.0+ பதிப்பிலா அல்லது 1.0.0-க்கு முந்தைய beta பதிப்பிலா என்பதைப் பொறுத்து இடம்பெயர்வு அமையும்/rc.

சரிபார்க்க: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

MAF 1.0.0+ இல், `OpenAIChatClient` **ஏற்கனவே Responses API-ஐப் பயன்படுத்துகிறது** — இடம்பெயர்வு தேவையில்லை.

குறியீட்டுத் தளம் மரபுவழி `OpenAIChatCompletionClient` (ஐப் பயன்படுத்தினால்; அது `chat.completions.create`)ஐப் பயன்படுத்துகிறது; அதற்குப் பதிலாக `OpenAIChatClient`:

முன்பு:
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

பிறகு:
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

### MAF 1.0.0-க்கு முந்தையது (beta/rc வெளியீடுகள்)

1.0.0-க்கு முந்தைய MAF-இல், `OpenAIChatClient` Chat Completions-ஐப் பயன்படுத்தியது. இதற்கு மேம்படுத்தவும் `agent-framework-openai>=1.0.0` இதில் `OpenAIChatClient` இயல்பாகவே Responses API-ஐப் பயன்படுத்துகிறது.

> **குறிப்பு**: இந்த `Agent`, `MCPStreamableHTTPTool`, மற்ற MAF API-களும் மாறாமல் இருக்கும் — கிளையண்ட் வகுப்பின் இறக்குமதி மற்றும் உருவாக்கம் மட்டுமே மாறும்.

## LangChain (`langchain-openai`) இடம்பெயர்வு

சேர்க்கவும் `use_responses_api=True` ஐ `ChatOpenAI()`. மேலும் செய்தி உள்ளடக்க அணுகலை இதிலிருந்து மாற்றவும் `.content` என `.text`.

முன்பு:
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

பிறகு:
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

> **முக்கிய மாற்றங்கள்**: (1) `use_responses_api=True` கட்டமைப்பாளரில், (2) `.content` → `.text` பதில் செய்திகளில்.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->