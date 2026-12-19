# Responses API చీట్ షీట్ (Python + Azure OpenAI)

> క్రింది అన్ని స్నిప్పెట్లు `deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]` మరియు `client` ఇప్పటికే ప్రారంభించబడ్డాయని (క్లయింట్ సెటప్ చూడండి).

## ప్రాథమిక అభ్యర్థన
```python
resp = client.responses.create(
    model=deployment,
    input="Hello",
    max_output_tokens=1000,
    store=False,
)
print(resp.output_text)
```

## క్లయింట్ సెటప్ — EntraID (సిఫార్సు చేయబడింది)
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

## క్లయింట్ సెటప్ — API కీ
```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

## అసింక్ క్లయింట్ సెటప్ — EntraID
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

## స్పష్టమైన టెనెంట్‌తో అసింక్ క్లయింట్ సెటప్ — EntraID (బహుళ-టెనెంట్)

Azure OpenAI రిసోర్స్ **వేరే టెనెంట్‌లో** ఉన్నప్పుడు, పంపండి `tenant_id` క్రెడెన్షియల్‌కు స్పష్టంగా. డెవలపర్ హోమ్ టెనెంట్ వేరుగా ఉండే డెవ్/టెస్ట్ సందర్భాల్లో, రిసోర్స్ టెనెంట్‌కు భిన్నంగా ఉండే చోట ఇది సాధారణం.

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

## అసింక్ క్లయింట్ మైగ్రేషన్ — ముందు/తర్వాత

ముందు (తీసివేయబడిన):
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

తర్వాత:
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

## పూర్తి సింక్ మైగ్రేషన్ — ముందు/తర్వాత

ముందు (పాతది — Azure OpenAI Chat Completions):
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

తర్వాత (Responses API — Azure OpenAI v1 ఎండ్‌పాయింట్):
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

## స్ట్రీమింగ్ (సింక్)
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

## స్ట్రీమింగ్ (అసింక్)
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

## వెబ్ యాప్ స్ట్రీమింగ్ — బ్యాకెండ్ నుంచి ఫ్రంట్‌ఎండ్‌కు డేటా ఆకృతి

వెబ్ యాప్ SSE స్ట్రీమింగ్‌ను/JSONLగా ఫ్రంట్‌ఎండ్‌కు పంపే యాప్‌ను మైగ్రేట్ చేస్తున్నప్పుడు, **బ్యాకెండ్ సీరియలైజేషన్ ఫార్మాట్** మారుతుంది. ఫ్రంట్‌ఎండ్‌కు మార్పులు అవసరం లేకుండా, దాని ప్రస్తుత యాక్సెస్ పద్ధతులను కొనసాగించేలా కొత్త బ్యాకెండ్ అవుట్‌పుట్‌ను రూపొందించండి.

**ముందు** — Chat Completions బ్యాకెండ్ సాధారణంగా ప్రతి భాగంలోని `choices[0]` dictను సీరియలైజ్ చేసేది:
```python
# Old: serialized full choice dict per chunk
async for chunk in response:
    if chunk.choices:
        yield json.dumps(chunk.choices[0].model_dump()) + "\n"
```
ఫ్రంట్‌ఎండ్ చదివేది: `response.delta.content` (చాయిస్ ఆబ్జెక్ట్‌లోని లోతైన మార్గం).

**తర్వాత** — Responses API బ్యాకెండ్, ఫ్రంట్‌ఎండ్ అదే యాక్సెస్ మార్గాన్ని కొనసాగించేలా కనీస ఆకృతిని ఇస్తుంది:
```python
# New: emit only what the frontend needs
async for event in await chat_coroutine:
    if event.type == "response.output_text.delta":
        yield json.dumps({"delta": {"content": event.delta}}) + "\n"
    elif event.type == "response.completed":
        yield json.dumps({"delta": {"content": None}, "finish_reason": "stop"}) + "\n"
```
ఫ్రంట్‌ఎండ్ ఇప్పటికీ చదివేది `response.delta.content` — **ఫ్రంట్‌ఎండ్‌లో మార్పులు అవసరం లేదు**.

> **ముఖ్యమైన విషయం**: Responses API స్ట్రీమింగ్ ఆకృతి (`event.type` + `event.delta`) Chat Completions ఆకృతికి ప్రాథమికంగా భిన్నంగా ఉంటుంది (`chunk.choices[0].delta.content`). అయితే, బ్యాకెండ్ నుంచి ఫ్రంట్‌ఎండ్‌కు ఉండే ఒప్పందాన్ని మీరే నిర్వచించవచ్చు. ఫ్రంట్‌ఎండ్ ఇప్పటికే ఆశించే ఆకృతికి సరిపోయేలా బ్యాకెండ్ అవుట్‌పుట్‌ను రూపొందించండి.

## స్ట్రీమింగ్ ఈవెంట్‌ల క్రమం

ఉన్నప్పుడు `stream: true`, API ఈ క్రమంలో ఈవెంట్‌లను పంపుతుంది:
1. `response.created` – response ఆబ్జెక్ట్ ప్రారంభమైంది
2. `response.in_progress` – జనరేషన్ ప్రారంభమైంది
3. `response.output_item.added` – అవుట్‌పుట్ ఐటమ్ సృష్టించబడింది
4. `response.content_part.added` – కంటెంట్ భాగం ప్రారంభమైంది
5. `response.output_text.delta` – టెక్స్ట్ భాగాలు (– ఒక్కోటి ఒకటి లేదా అంతకంటే ఎక్కువ; ప్రతిదానిలో `delta: string`)
6. `response.output_text.done` – టెక్స్ట్ జనరేషన్ పూర్తయింది
7. `response.content_part.done` – కంటెంట్ భాగం పూర్తయింది
8. `response.output_item.done` – అవుట్‌పుట్ ఐటమ్ పూర్తయింది
9. `response.completed` – పూర్తి response పూర్తయింది

ప్రాథమిక టెక్స్ట్ స్ట్రీమింగ్ కోసం, వీటినే నిర్వహించండి `response.output_text.delta` (టెక్స్ట్ భాగాల కోసం) మరియు `response.completed` (పూర్తి అయినప్పుడు).

## వెబ్ యాప్‌లలో స్ట్రీమింగ్ లోపాల నిర్వహణ

వెబ్ యాప్‌లో స్ట్రీమింగ్ చేస్తున్నప్పుడు, అసింక్ ఇటరేషన్‌ను చుట్టి `try/except` లోపాలను JSONగా పంపండి; అప్పుడు ఫ్రంట్‌ఎండ్ వాటిని సరిగ్గా చూపగలదు (ఉదా., రేట్ పరిమితులు, తాత్కాలిక వైఫల్యాలు):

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

> **ఇది ఎందుకు ముఖ్యం**: Azure OpenAI తిరిగి ఇస్తుంది `429 Too Many Requests` రేట్ పరిమితి విధించినప్పుడు. ఇది లేకపోతే, `try/except`స్ట్రీమింగ్ స్పందన ఎలాంటి సమాచారం లేకుండా ఆగిపోతుంది. దీన్ని ఉపయోగిస్తే, ఫ్రంట్‌ఎండ్‌కు `{"error": "Too Many Requests"}` అందుతుంది; మళ్లీ ప్రయత్నించమని అడిగే సూచనను చూపగలదు.

## స్ట్రీమింగ్ ఈవెంట్ రకాలు (Python SDK)

- `ResponseTextDeltaEvent`: `type='response.output_text.delta'`, `delta: str`
- `ResponseCompletedEvent`: `type='response.completed'`, `response: Response`

## సంభాషణ ఆకృతి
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

## కంటెంట్ ఫిల్టర్ లోపాల నిర్వహణ

లోప ప్రతిస్పందన బాడీ నిర్మాణం Chat Completions నుంచి Responses APIకి మారింది.

ముందు (Chat Completions):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["innererror"]["content_filter_result"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

తర్వాత (Responses API):
```python
except openai.APIError as error:
    if error.code == "content_filter":
        if error.body["content_filters"][0]["content_filter_results"]["jailbreak"]["filtered"] is True:
            print("Jailbreak detected!")
```

ముఖ్యమైన తేడాలు:
- `innererror` రేపర్ **తొలగించబడింది** — కంటెంట్ ఫిల్టర్ వివరాలు ఇప్పుడు `error.body`.
- `content_filter_result` (ఏకవచన) → `content_filters` (బహువచన శ్రేణిలో) కలిగి ఉంటాయి `content_filter_results` (బహువచన) ప్రతి ఎంట్రీలో ఉంటాయి.
- లోని ప్రతి ఎంట్రీ `content_filters` కలిగి ఉంటుంది `blocked`, `source_type`, మరియు `content_filter_results` ప్రతి వర్గానికి సంబంధించిన వివరాలు (`jailbreak`, `hate`, `sexual`, `violence`, `self_harm`).

పూర్తి Responses API కంటెంట్ ఫిల్టర్ లోప బాడీ ఆకృతి:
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

## ముడి HTTP మైగ్రేషన్ (requests/httpx)

SDKని ఉపయోగించకుండా యాప్ నేరుగా Azure OpenAI REST APIని పిలిస్తే:

ముందు (Chat Completions):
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

తర్వాత (Responses API):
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

> **గమనిక**: `output_text` అనేది Python SDKలోని `Response` ఆబ్జెక్ట్‌పై ఉన్న సౌలభ్య ప్రాపర్టీ. ముడి REST JSON ప్రతిస్పందనలో టాప్-లెవల్ `output_text` ఫీల్డ్ ఉండదు — టెక్స్ట్ ఇందులో ఉంటుంది `output[0].content[0].text`.

## బహుళ-మలుపుల సంభాషణ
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

కంటెంట్-రకంతో కూడిన బహుళ-మలుపుల సంభాషణ (స్పష్టమైన `input_text`/`output_text`):
```python
messages = [
    {"role": "system", "content": [{"type": "input_text", "text": "You are helpful."}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Hi"}]},
    {"role": "assistant", "content": [{"type": "output_text", "text": "Hello!"}]},
    {"role": "user", "content": [{"type": "input_text", "text": "Tell me a joke"}]},
]
resp = client.responses.create(model=deployment, input=messages, store=False)
```

### ద్వారా బహుళ-మలుపుల సంభాషణ `previous_response_id` (ప్రత్యామ్నాయం)

సంభాషణ శ్రేణిని మీరే నిర్వహించడానికి బదులుగా, మీరు responsesను గొలుసుగా అనుసంధానించవచ్చు
సర్వర్ వైపు `previous_response_id`. API ప్రతి responseను నిల్వ చేసి
మునుపటి మలుపులను స్వయంచాలకంగా ముందుకు జతచేస్తుంది.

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

**ఏది ఎప్పుడు ఉపయోగించాలి:**

| విధానం | ప్రయోజనాలు | లోపాలు |
|---|---|---|
| `input` శ్రేణి (మాన్యువల్) | చరిత్రపై పూర్తి నియంత్రణ; కుదించవచ్చు/సారాంశం చేయవచ్చు; సర్వర్ వైపు నిల్వ అవసరం లేదు (`store=False`) | ఎక్కువ కోడ్; శ్రేణిని మీరే నిర్వహించాలి |
| `previous_response_id` | సరళమైన కోడ్; స్వయంచాలక గొలుసు అనుసంధానం | అవసరం `store=True` (డిఫాల్ట్); సంభాషణ సర్వర్ వైపు నిల్వ చేయబడుతుంది; మలుపుల మధ్య చరిత్రను మార్చలేరు |

> **మైగ్రేషన్ గమనిక:** చాలా Chat Completions యాప్‌లు ఇప్పటికే తమ సందేశాల శ్రేణిని నిర్వహిస్తాయి; అందువల్ల దీనికి మార్చడం `input` శ్రేణికి నేరుగా 1:1 మైగ్రేషన్ అవుతుంది. కొత్త కోడ్ కోసం లేదా సంభాషణ చరిత్రను మార్చాల్సిన అవసరం లేనప్పుడు ఉపయోగించండి `previous_response_id` .

## O-సిరీస్ రీజనింగ్ మోడళ్లు (o1, o3-mini, o3, o4-mini)

Responses APIకి మైగ్రేట్ చేస్తున్నప్పుడు O-సిరీస్ మోడళ్లకు ప్రత్యేక పారామీటర్ పరిమితులు ఉంటాయి.

### o-సిరీస్ కోసం పారామీటర్ మ్యాపింగ్

| Chat Completions (o-సిరీస్) | Responses API | గమనికలు |
|---|---|---|
| `max_completion_tokens` | `max_output_tokens` | అధికంగా సెట్ చేయండి (4096+) — రీజనింగ్ టోకెన్‌లు పరిమితిలో లెక్కించబడతాయి |
| `reasoning_effort` | `reasoning.effort` | ఉంటే యథాతథంగా ఉంచండి (తక్కువ/మధ్యస్థం/అధికం) |
| `temperature` | తొలగించండి లేదా దీనికి సెట్ చేయండి `1` | O-సిరీస్‌లో దీనినే అంగీకరిస్తుంది `1` |
| `top_p` | తొలగించండి | O-సిరీస్‌లో మద్దతు లేదు |
| `seed` | తొలగించండి | Responses APIలో మద్దతు లేదు |

### O-సిరీస్ — ముందు/తర్వాత

ముందు (o-సిరీస్‌తో Chat Completions):
```python
resp = client.chat.completions.create(
    model="o4-mini",
    messages=[{"role": "user", "content": "Solve this step by step: 2x + 5 = 13"}],
    max_completion_tokens=4096,
    reasoning_effort="medium",
)
print(resp.choices[0].message.content)
```

తర్వాత (Responses API):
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

> **గమనిక**: O-సిరీస్ మోడళ్లు టెక్స్ట్ డెల్టాలను పంపే ముందు రీజనింగ్ సమయంలో అవుట్‌పుట్‌ను బఫర్ చేయవచ్చు. స్ట్రీమింగ్ పనిచేస్తుంది, కానీ మొదటి `response.output_text.delta` ఈవెంట్ GPT మోడళ్లతో పోలిస్తే ఎక్కువ ఆలస్యంగా రావచ్చు.

## రీజనింగ్ టోకెన్‌లను యాక్సెస్ చేయడం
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

> **ముఖ్యమైనది**: ఉపయోగించండి `max_output_tokens=1000` (50–200 కాదు) రీజనింగ్ మోడళ్ల అంతర్గత రీజనింగ్ ప్రక్రియకు తగినట్లుగా. తుది అవుట్‌పుట్‌ను రూపొందించే ముందు మోడల్ అంతర్గతంగా రీజనింగ్ టోకెన్‌లను ఉపయోగిస్తుంది.

## నిర్మాణాత్మక అవుట్‌పుట్ — JSON Schema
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

## టూల్ వినియోగం

- ఫంక్షన్‌లను నిర్వచించండి `tools` లో **ఫ్లాట్ Responses API ఆకృతితో** — `name`, `description`, మరియు `parameters` టాప్ లెవెల్‌లో (లోపల నెస్టెడ్‌గా కాకుండా `function`).
- మోడల్ టూల్‌ను పిలవమని అడిగినప్పుడు, దాన్ని మీ యాప్‌లో అమలు చేసి, తదుపరి అభ్యర్థనలో టూల్ ఫలితాన్ని ఒక `function_call_output` ఐటమ్‌గా చేర్చండి `input`.
- స్కీమాలను కనిష్ఠంగా ఉంచండి; అమలు చేయడానికి ముందు ఇన్‌పుట్‌లను ధృవీకరించండి.
- ఉపయోగిస్తున్నప్పుడు `strict: true`, అన్ని ప్రాపర్టీలను తప్పనిసరిగా ఇందులో పేర్కొనాలి `required` మరియు `additionalProperties: false` తప్పనిసరి.

> **⚠️ `pydantic_function_tool()` అనుకూలంగా లేదు**: ఈ `openai.pydantic_function_tool()` సహాయక సాధనం ఇప్పటికీ పాత Chat Completions నెస్టెడ్ ఆకృతిని రూపొందిస్తుంది (`{"type": "function", "function": {"name": ...}}`). దీన్ని `responses.create()`తో ఉపయోగించవద్దు. టూల్ స్కీమాలను మాన్యువల్‌గా నిర్వచించండి లేదా అవుట్‌పుట్‌ను ఫ్లాట్ చేసే రాపర్‌ను రాయండి.

### టూల్ నిర్వచన ఆకృతి

Responses API ఒక **ఫ్లాట్** టూల్ ఆకృతిని ఉపయోగిస్తుంది — `name`, `description`, `parameters` టాప్-లెవల్ కీలుగా ఉంటాయి (లోపల నెస్టెడ్‌గా ఉండవు `function`).

**ముందు (Chat Completions — నెస్టెడ్):**
```python
tools = [{"type": "function", "function": {"name": "lookup_weather", "parameters": {...}}}]
```

**తర్వాత (Responses API — ఫ్లాట్):**
```python
tools = [{"type": "function", "name": "lookup_weather", "parameters": {...}}]
```

పూర్తి ఉదాహరణ:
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

తో `strict: true` (స్కీమా అమలు):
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

### టూల్ కాల్ రౌండ్-ట్రిప్ (ఫలితాలను అమలు చేసి తిరిగి ఇవ్వండి)

మోడల్ టూల్ కాల్‌ను అభ్యర్థించినప్పుడు, ఉపయోగించండి `response.output` ఐటమ్‌లు + `function_call_output` — **కాదు** Chat Completions `role: assistant` + `role: tool` పద్ధతిని.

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

### ఫ్యూ-షాట్ టూల్ కాల్ ఉదాహరణలు

లో టూల్ కాల్‌ల ఫ్యూ-షాట్ ఉదాహరణలను అందించేటప్పుడు `input`, ఉపయోగించండి `function_call` మరియు `function_call_output` ఐటమ్‌లు. IDలు తప్పనిసరిగా దీనితో ప్రారంభం కావాలి `fc_`.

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

## చిత్ర ఇన్‌పుట్

చిత్ర కంటెంట్ ఐటమ్‌ల రకం దీని నుంచి మారుతుంది `image_url` దీనికి `input_image`, అలాగే URL నెస్టెడ్ ఆబ్జెక్ట్ నుంచి ఫ్లాట్ స్ట్రింగ్‌గా మారుతుంది.

### చిత్ర ఇన్‌పుట్ — ముందు (Chat Completions)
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

### చిత్ర ఇన్‌పుట్ — తర్వాత (Responses API, URL)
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

### చిత్ర ఇన్‌పుట్ — తర్వాత (Responses API, base64)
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

> **ముఖ్యమైన మార్పులు**: (1) `"type": "image_url"` → `"type": "input_image"`, (2) `"image_url": {"url": "..."}` (నెస్టెడ్ ఆబ్జెక్ట్) → `"image_url": "..."` (ఫ్లాట్ స్ట్రింగ్ — HTTPS URL లేదా `data:image/...;base64,...` data URI), (3) `"type": "text"` → `"type": "input_text"`.

## Microsoft Agent Framework (MAF) మైగ్రేషన్

**ముందుగా మీ MAF వెర్షన్‌ను తనిఖీ చేయండి** — మీరు MAF 1.0.0+లో ఉన్నారా లేదా 1.0.0కు ముందు బీటాలో ఉన్నారా అనే దానిపై మైగ్రేషన్ ఆధారపడి ఉంటుంది/rc.

తనిఖీ చేయడానికి: `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

MAF 1.0.0+లో, `OpenAIChatClient` **ఇప్పటికే Responses APIని ఉపయోగిస్తుంది** — మైగ్రేషన్ అవసరం లేదు.

కోడ్‌బేస్ పాత `OpenAIChatCompletionClient` (ని ఉపయోగిస్తే, అది `chat.completions.create`)ను ఉపయోగిస్తుంది; దాని స్థానంలో `OpenAIChatClient`:

ముందు:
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

తర్వాత:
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

### MAF 1.0.0కు ముందు (బీటా/rc విడుదలలు)

MAF 1.0.0కు ముందు వెర్షన్‌లలో, `OpenAIChatClient` Chat Completionsను ఉపయోగించేది. దీనికి అప్‌గ్రేడ్ చేయండి `agent-framework-openai>=1.0.0` ఇక్కడ `OpenAIChatClient` డిఫాల్ట్‌గా Responses APIని ఉపయోగిస్తుంది.

> **గమనిక**: ఈ `Agent`, `MCPStreamableHTTPTool`, అలాగే ఇతర MAF APIలు మారవు — క్లయింట్ క్లాస్ దిగుమతి మరియు ఇన్‌స్టాన్షియేషన్ మాత్రమే మారతాయి.

## LangChain (`langchain-openai`) మైగ్రేషన్

జోడించండి `use_responses_api=True` ను `ChatOpenAI()`కు. సందేశ కంటెంట్ యాక్సెస్‌ను కూడా దీని నుంచి మార్చండి `.content` దీనికి. `.text`.

ముందు:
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

తర్వాత:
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

> **ముఖ్యమైన మార్పులు**: (1) `use_responses_api=True` కన్‌స్ట్రక్టర్‌లో, (2) `.content` → `.text` ప్రతిస్పందన సందేశాల్లో.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->