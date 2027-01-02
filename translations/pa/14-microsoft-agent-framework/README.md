# Microsoft Agent Framework ਦੀ ਪੜਚੋਲ

![Agent Framework](../../../translated_images/pa/lesson-14-thumbnail.90df0065b9d234ee.webp)

### ਜਾਣ-ਪਛਾਣ

ਇਸ ਪਾਠ ਵਿੱਚ ਇਹ ਵਿਸ਼ੇ ਸ਼ਾਮਲ ਹੋਣਗੇ:

- Microsoft Agent Framework ਨੂੰ ਸਮਝਣਾ: ਮੁੱਖ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਅਤੇ ਲਾਭ  
- Microsoft Agent Framework ਦੇ ਮੁੱਖ ਸੰਕਲਪਾਂ ਦੀ ਪੜਚੋਲ
- ਉੱਨਤ MAF ਪੈਟਰਨ: ਵਰਕਫ਼ਲੋ, ਮਿਡਲਵੇਅਰ ਅਤੇ ਮੈਮੋਰੀ

## ਸਿੱਖਣ ਦੇ ਟੀਚੇ

ਇਸ ਪਾਠ ਨੂੰ ਪੂਰਾ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਤੁਸੀਂ ਜਾਣੋਗੇ ਕਿ ਕਿਵੇਂ:

- Microsoft Agent Framework ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਉਤਪਾਦਨ ਲਈ ਤਿਆਰ AI ਏਜੰਟ ਬਣਾਉਣੇ ਹਨ
- ਆਪਣੇ ਏਜੈਂਟਿਕ ਵਰਤੋਂ-ਮਾਮਲਿਆਂ ਲਈ Microsoft Agent Framework ਦੀਆਂ ਮੁੱਖ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਲਾਗੂ ਕਰਨੀਆਂ ਹਨ
- ਵਰਕਫ਼ਲੋ, ਮਿਡਲਵੇਅਰ ਅਤੇ ਓਬਜ਼ਰਵੇਬਿਲਿਟੀ ਸਮੇਤ ਉੱਨਤ ਪੈਟਰਨ ਵਰਤਣੇ ਹਨ

## ਕੋਡ ਦੇ ਨਮੂਨੇ 

ਲਈ ਕੋਡ ਦੇ ਨਮੂਨੇ [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) ਇਸ ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਇੱਥੇ ਮਿਲ ਸਕਦੇ ਹਨ `xx-python-agent-framework` ਅਤੇ `xx-dotnet-agent-framework` ਫ਼ਾਈਲਾਂ।

## Microsoft Agent Framework ਨੂੰ ਸਮਝਣਾ

![Framework ਦੀ ਜਾਣ-ਪਛਾਣ](../../../translated_images/pa/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) AI ਏਜੰਟ ਬਣਾਉਣ ਲਈ Microsoft ਦਾ ਇਕਸਾਰ ਫਰੇਮਵਰਕ ਹੈ। ਇਹ ਉਤਪਾਦਨ ਅਤੇ ਖੋਜ ਦੇ ਮਾਹੌਲਾਂ ਵਿੱਚ ਮਿਲਣ ਵਾਲੇ ਏਜੈਂਟਿਕ ਵਰਤੋਂ-ਮਾਮਲਿਆਂ ਦੀ ਵਿਸ਼ਾਲ ਵਿਭਿੰਨਤਾ ਨਾਲ ਨਜਿੱਠਣ ਲਈ ਲਚਕਤਾ ਪ੍ਰਦਾਨ ਕਰਦਾ ਹੈ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਸ਼ਾਮਲ ਹਨ:

- **ਕ੍ਰਮਵਾਰ ਏਜੰਟ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ** ਉਹਨਾਂ ਹਾਲਾਤਾਂ ਵਿੱਚ ਜਿੱਥੇ ਕਦਮ-ਦਰ-ਕਦਮ ਵਰਕਫ਼ਲੋ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ।
- **ਸਮਕਾਲੀ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ** ਉਹਨਾਂ ਹਾਲਾਤਾਂ ਵਿੱਚ ਜਿੱਥੇ ਏਜੰਟਾਂ ਨੂੰ ਇੱਕੋ ਸਮੇਂ ਕੰਮ ਪੂਰੇ ਕਰਨੇ ਹੁੰਦੇ ਹਨ।
- **ਗਰੁੱਪ ਚੈਟ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ** ਉਹਨਾਂ ਹਾਲਾਤਾਂ ਵਿੱਚ ਜਿੱਥੇ ਏਜੰਟ ਇੱਕ ਕੰਮ ਲਈ ਮਿਲ ਕੇ ਸਹਿਯੋਗ ਕਰ ਸਕਦੇ ਹਨ।
- **ਹੈਂਡਆਫ਼ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ** ਉਹਨਾਂ ਹਾਲਾਤਾਂ ਵਿੱਚ ਜਿੱਥੇ ਉਪ-ਕੰਮ ਪੂਰੇ ਹੋਣ 'ਤੇ ਏਜੰਟ ਕੰਮ ਇੱਕ-ਦੂਜੇ ਨੂੰ ਸੌਂਪਦੇ ਹਨ।
- **ਮੈਗਨੈਟਿਕ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ** ਉਹਨਾਂ ਹਾਲਾਤਾਂ ਵਿੱਚ ਜਿੱਥੇ ਇੱਕ ਮੈਨੇਜਰ ਏਜੰਟ ਕੰਮਾਂ ਦੀ ਸੂਚੀ ਬਣਾਉਂਦਾ ਅਤੇ ਸੋਧਦਾ ਹੈ ਅਤੇ ਕੰਮ ਪੂਰਾ ਕਰਨ ਲਈ ਉਪ-ਏਜੰਟਾਂ ਵਿਚਕਾਰ ਤਾਲਮੇਲ ਸੰਭਾਲਦਾ ਹੈ।

ਉਤਪਾਦਨ ਵਿੱਚ AI ਏਜੰਟ ਮੁਹੱਈਆ ਕਰਵਾਉਣ ਲਈ, MAF ਵਿੱਚ ਇਹ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਵੀ ਸ਼ਾਮਲ ਹਨ:

- **ਓਬਜ਼ਰਵੇਬਿਲਿਟੀ** OpenTelemetry ਦੀ ਵਰਤੋਂ ਰਾਹੀਂ, ਜਿਸ ਨਾਲ AI ਏਜੰਟ ਦੀ ਹਰ ਕਾਰਵਾਈ—ਟੂਲ ਦੀ ਵਰਤੋਂ, ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ ਦੇ ਪੜਾਅ, ਤਰਕ-ਪ੍ਰਕਿਰਿਆਵਾਂ ਅਤੇ Microsoft Foundry ਡੈਸ਼ਬੋਰਡਾਂ ਰਾਹੀਂ ਕਾਰਗੁਜ਼ਾਰੀ ਦੀ ਨਿਗਰਾਨੀ ਸਮੇਤ—ਦਿਖਾਈ ਦਿੰਦੀ ਹੈ।
- **ਸੁਰੱਖਿਆ** ਏਜੰਟਾਂ ਨੂੰ Microsoft Foundry 'ਤੇ ਮੂਲ ਰੂਪ ਵਿੱਚ ਹੋਸਟ ਕਰਕੇ, ਜਿਸ ਵਿੱਚ ਭੂਮਿਕਾ-ਅਧਾਰਿਤ ਪਹੁੰਚ, ਨਿੱਜੀ ਡਾਟਾ ਦੀ ਸੰਭਾਲ ਅਤੇ ਅੰਦਰੂਨੀ ਸਮੱਗਰੀ ਸੁਰੱਖਿਆ ਵਰਗੇ ਸੁਰੱਖਿਆ ਨਿਯੰਤਰਣ ਸ਼ਾਮਲ ਹਨ।
- **ਟਿਕਾਊਪਣ** ਕਿਉਂਕਿ Agent threads ਅਤੇ ਵਰਕਫ਼ਲੋ ਰੁਕ ਸਕਦੇ ਹਨ, ਮੁੜ ਸ਼ੁਰੂ ਹੋ ਸਕਦੇ ਹਨ ਅਤੇ ਗਲਤੀਆਂ ਤੋਂ ਬਾਅਦ ਮੁੜ ਸੰਭਲ ਸਕਦੇ ਹਨ, ਜਿਸ ਨਾਲ ਲੰਬੇ ਸਮੇਂ ਤੱਕ ਚੱਲਣ ਵਾਲੀਆਂ ਪ੍ਰਕਿਰਿਆਵਾਂ ਸੰਭਵ ਹੁੰਦੀਆਂ ਹਨ।
- **ਨਿਯੰਤਰਣ** ਕਿਉਂਕਿ ਮਨੁੱਖੀ ਦਖ਼ਲ ਵਾਲੇ ਵਰਕਫ਼ਲੋ ਸਮਰਥਿਤ ਹਨ, ਜਿੱਥੇ ਕੰਮਾਂ ਨੂੰ ਮਨੁੱਖੀ ਮਨਜ਼ੂਰੀ ਦੀ ਲੋੜ ਵਾਲੇ ਵਜੋਂ ਨਿਸ਼ਾਨਬੱਧ ਕੀਤਾ ਜਾਂਦਾ ਹੈ।

Microsoft Agent Framework ਦਾ ਧਿਆਨ ਅੰਤਰ-ਕਾਰਜਸ਼ੀਲਤਾ 'ਤੇ ਵੀ ਹੈ, ਜਿਸ ਲਈ ਇਹ:

- **ਕਲਾਉਡ-ਨਿਰਪੱਖ ਹੈ** - ਏਜੰਟ ਕੰਟੇਨਰਾਂ, ਆਨ-ਪ੍ਰੈਮਿਸ ਅਤੇ ਵੱਖ-ਵੱਖ ਕਲਾਉਡਾਂ ਵਿੱਚ ਚੱਲ ਸਕਦੇ ਹਨ।
- **ਪ੍ਰਦਾਤਾ-ਨਿਰਪੱਖ ਹੈ** - ਏਜੰਟ ਤੁਹਾਡੇ ਪਸੰਦੀਦਾ SDK ਰਾਹੀਂ ਬਣਾਏ ਜਾ ਸਕਦੇ ਹਨ, ਜਿਸ ਵਿੱਚ Azure OpenAI ਅਤੇ OpenAI ਸ਼ਾਮਲ ਹਨ।
- **ਖੁੱਲ੍ਹੇ ਮਿਆਰਾਂ ਨੂੰ ਏਕੀਕ੍ਰਿਤ ਕਰਦਾ ਹੈ** - ਏਜੰਟ Agent-to-Agent ਵਰਗੇ ਪ੍ਰੋਟੋਕੋਲ ਵਰਤ ਸਕਦੇ ਹਨ(A2A) ਅਤੇ Model Context Protocol (MCP) ਹੋਰ ਏਜੰਟਾਂ ਅਤੇ ਟੂਲਾਂ ਨੂੰ ਖੋਜਣ ਅਤੇ ਵਰਤਣ ਲਈ।
- **ਪਲੱਗਇਨ ਅਤੇ ਕਨੈਕਟਰ** - Microsoft Fabric, SharePoint, Pinecone ਅਤੇ Qdrant ਵਰਗੀਆਂ ਡਾਟਾ ਅਤੇ ਮੈਮੋਰੀ ਸੇਵਾਵਾਂ ਨਾਲ ਕਨੈਕਸ਼ਨ ਬਣਾਏ ਜਾ ਸਕਦੇ ਹਨ।

ਆਓ ਵੇਖੀਏ ਕਿ Microsoft Agent Framework ਦੇ ਕੁਝ ਮੁੱਖ ਸੰਕਲਪਾਂ 'ਤੇ ਇਹ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਕਿਵੇਂ ਲਾਗੂ ਹੁੰਦੀਆਂ ਹਨ।

ਆਪਣਾ Microsoft Agent Framework ਕੋਡ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਚਲਾਓ, ਇਸਨੂੰ Microsoft Foundry 'ਤੇ ਹੋਸਟ ਕੀਤੇ ਏਜੰਟ ਵਜੋਂ ਡਿਪਲੌਇ ਕਰੋ, ਜਾਂ ਇਸਨੂੰ Foundry prompt agent ਨਾਲ ਜੋੜੋ। Prompt agent ਵਰਤਣ ਦਾ ਮਤਲਬ ਹੈ ਕਿ Foundry ਉਸ ਏਜੰਟ ਦੀ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ ਚਲਾਉਂਦਾ ਹੈ; ਹੋਸਟ ਕੀਤੇ ਏਜੰਟ ਨੂੰ ਡਿਪਲੌਇ ਕਰਨ ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਤੁਹਾਡਾ ਕੋਡ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ ਸੰਭਾਲਦਾ ਹੈ, ਜਦਕਿ Foundry ਹੋਸਟਿੰਗ ਦਾ ਪ੍ਰਬੰਧ ਕਰਦਾ ਹੈ। ਵੇਖੋ [ਪਾਠ 02 ਵਿੱਚ Microsoft ਏਜੰਟ ਕਿਸਮਾਂ ਦੀ ਇੱਕ ਝਲਕ](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) ਤਾਂ ਜੋ ਤੁਸੀਂ ਫਰੇਮਵਰਕ ਦੀ ਚੋਣ ਨੂੰ ਰਨਟਾਈਮ ਅਤੇ ਹੋਸਟਿੰਗ ਦੀਆਂ ਚੋਣਾਂ ਤੋਂ ਵੱਖ ਰੱਖ ਸਕੋ।

## Microsoft Agent Framework ਦੇ ਮੁੱਖ ਸੰਕਲਪ

### ਏਜੰਟ

![Agent Framework](../../../translated_images/pa/agent-components.410a06daf87b4fef.webp)

**ਏਜੰਟ ਬਣਾਉਣਾ**

ਏਜੰਟ ਬਣਾਉਣ ਲਈ ਇਨਫ਼ਰੈਂਸ ਸੇਵਾ ਪਰਿਭਾਸ਼ਿਤ ਕੀਤੀ ਜਾਂਦੀ ਹੈ (LLM ਪ੍ਰਦਾਤਾ), ਇੱਕ
AI ਏਜੰਟ ਵੱਲੋਂ ਪਾਲਣ ਕਰਨ ਲਈ ਹਦਾਇਤਾਂ ਦਾ ਸਮੂਹ, ਅਤੇ ਨਿਰਧਾਰਤ `name`.
ਕੋਰਸ ਦੀਆਂ ਨਿਰਭਰਤਾਵਾਂ ਇੰਸਟਾਲ ਕਰੋ ਅਤੇ ਆਪਣਾ Microsoft Foundry ਪ੍ਰੋਜੈਕਟ ਕੌਂਫ਼ਿਗਰ ਕਰੋ
ਇਸ ਦੀ ਵਰਤੋਂ ਕਰਕੇ [ਕੋਰਸ ਸੈੱਟਅੱਪ ਗਾਈਡ](../00-course-setup/README.md) ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ
ਇਹ ਉਦਾਹਰਨਾਂ।

```python
import os

from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()

client = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)
agent = client.as_agent(
    name="TripRecommender",
    instructions="Recommend destinations based on the traveler's preferences.",
)
```

ਇੱਕ ਸੁਤੰਤਰ Azure OpenAI ਐਂਡਪੌਇੰਟ ਲਈ, ਵੇਖੋ [ਪਾਠ 2 ਦਾ Azure OpenAI ਨਮੂਨਾ](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework ਵਿੱਚ ਦੋ OpenAI ਕਲਾਇੰਟ ਵੀ ਸ਼ਾਮਲ ਹਨ। ਉਹਨਾਂ ਵਿੱਚ ਫ਼ਰਕ ਇਸ ਗੱਲ ਦਾ ਹੈ ਕਿ ਉਹ ਕਿਹੜੀ
API ਨੂੰ ਕਾਲ ਕਰਦੇ ਹਨ:

• **`OpenAIChatClient`**: Responses API ਵਰਤਦਾ ਹੈ; ਇਹ ਨਵਾਂ API ਹੈ, ਜਿਸਨੂੰ ਇਹ ਕੋਰਸ ਏਜੰਟਾਂ ਅਤੇ ਟੂਲਾਂ ਲਈ ਵਰਤਦਾ ਹੈ।

• **`OpenAIChatCompletionClient`**: Chat Completions API ਵਰਤਦਾ ਹੈ; ਇਹ ਪੁਰਾਣਾ “ਸੰਦੇਸ਼ ਭੇਜੋ, ਜਵਾਬ ਵਜੋਂ ਸੰਦੇਸ਼ ਲਵੋ” API ਹੈ, ਜਿਸਨੂੰ ਅਜੇ ਵੀ ਕਈ ਮੌਜੂਦਾ ਐਪਾਂ ਵਰਤਦੀਆਂ ਹਨ।

ਇਸ ਕੋਰਸ ਵਿੱਚ, ਦੋਵੇਂ ਕਲਾਇੰਟ Microsoft Foundry ਵਿੱਚ ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ ਨਾਲ ਜੁੜਦੇ ਹਨ। ਤੁਸੀਂ ਉਹਨਾਂ ਨੂੰ ਇਹ ਦਿੰਦੇ ਹੋ
ਉਹਨਾਂ `azure_endpoint` ਅਤੇ `credential`, ਵਰਤਦੇ ਹੋਏ `AZURE_OPENAI_ENDPOINT` ਅਤੇ
`AZURE_OPENAI_DEPLOYMENT` ਦੇ ਮੁੱਲ [ਕੋਰਸ ਸੈੱਟਅੱਪ ਗਾਈਡ](../00-course-setup/README.md):

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]
credential = AzureCliCredential()

responses_agent = OpenAIChatClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="WeatherBot", instructions="You are a helpful weather assistant.")
chat_agent = OpenAIChatCompletionClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

ਜੇ ਤੁਹਾਨੂੰ ਪੱਕਾ ਨਹੀਂ ਕਿ ਕਿਹੜਾ ਚੁਣਨਾ ਹੈ, ਤਾਂ ਚੁਣੋ `OpenAIChatClient`। `model` ਮੁੱਲ
ਤੁਹਾਡੇ Foundry ਡਿਪਲੌਇਮੈਂਟ ਦਾ ਨਾਮ ਹੈ, ਇਸ ਲਈ ਇਹ ਇਸ ਅਨੁਸਾਰ ਹੁੰਦਾ ਹੈ
[Foundry ਮਾਡਲ ਰਿਟਾਇਰਮੈਂਟ ਸਮਾਂ-ਸਾਰਣੀ](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
ਨਾ ਕਿ OpenAI ਦੀ।

OpenAI-ਅਨੁਕੂਲ Chat Completions ਐਂਡਪੌਇੰਟ ਲਈ, ਇਸਦਾ ਬੇਸ URL ਅਤੇ ਮਾਡਲ ਦਿਓ।
ਇਸ [MiniMax](https://platform.minimaxi.com/) ਉਦਾਹਰਨ ਲਈ ਵੀ ਲੋੜੀਂਦਾ ਹੈ `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A ਪ੍ਰੋਟੋਕੋਲ ਵਰਤਣ ਵਾਲੇ ਰਿਮੋਟ ਏਜੰਟਾਂ ਲਈ, ਵੇਖੋ [ਪਾਠ 11 ਦਾ A2A ਨਮੂਨਾ](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**ਏਜੰਟ ਚਲਾਉਣਾ**

ਵਰਤੋ `agent.run()` ਪੂਰਾ ਜਵਾਬ ਪ੍ਰਾਪਤ ਕਰਨ ਲਈ। ਅੱਪਡੇਟ ਆਉਂਦੇ ਹੀ ਪ੍ਰਾਪਤ ਕਰਨ ਲਈ,
ਉੱਤੇ ਦੁਹਰਾਓ `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

ਹਰ ਏਜੰਟ ਰਨ ਵਿੱਚ ਪੈਰਾਮੀਟਰਾਂ ਨੂੰ ਅਨੁਕੂਲਿਤ ਕਰਨ ਦੇ ਵਿਕਲਪ ਵੀ ਹੋ ਸਕਦੇ ਹਨ, ਜਿਵੇਂ ਕਿ `max_tokens` ਏਜੰਟ ਵੱਲੋਂ ਵਰਤਿਆ ਜਾਂਦਾ `tools` ਉਹ ਏਜੰਟ ਕਿਹੜੇ ਟੂਲ ਕਾਲ ਕਰ ਸਕਦਾ ਹੈ, ਅਤੇ ਇੱਥੋਂ ਤੱਕ ਕਿ `model` ਏਜੰਟ ਲਈ ਵਰਤਿਆ ਜਾਣ ਵਾਲਾ ਮਾਡਲ

ਇਹ ਉਹਨਾਂ ਮਾਮਲਿਆਂ ਵਿੱਚ ਲਾਭਦਾਇਕ ਹੈ ਜਿੱਥੇ ਵਰਤੋਂਕਾਰ ਦਾ ਕੰਮ ਪੂਰਾ ਕਰਨ ਲਈ ਖ਼ਾਸ ਮਾਡਲਾਂ ਜਾਂ ਟੂਲਾਂ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ।

**ਟੂਲ**

ਏਜੰਟ ਪਰਿਭਾਸ਼ਿਤ ਕਰਦੇ ਸਮੇਂ ਵੀ ਟੂਲ ਪਰਿਭਾਸ਼ਿਤ ਕੀਤੇ ਜਾ ਸਕਦੇ ਹਨ:

```python
from typing import Annotated

from agent_framework import tool
from pydantic import Field


@tool
def get_attractions(
    location: Annotated[str, Field(description="The city to look up")],
) -> str:
    """Look up attractions in a small example directory."""
    attractions = {"seattle": "Pike Place Market and the Space Needle"}
    return attractions.get(location.strip().lower(), f"No attractions listed for {location}.")


agent_with_tools = client.as_agent(
    instructions="Use the directory to recommend attractions.",
    tools=[get_attractions],
)
```

ਅਤੇ ਏਜੰਟ ਚਲਾਉਂਦੇ ਸਮੇਂ ਵੀ:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**ਏਜੰਟ ਸੈਸ਼ਨ**

ਵਰਤੋ `agent.create_session()` ਅਤੇ ਹਰ ਰਨ ਲਈ ਉਹੀ ਸੈਸ਼ਨ ਦਿਓ, ਤਾਂ ਜੋ
ਗੱਲਬਾਤ ਦੀ ਸਥਿਤੀ ਅਗਲੀਆਂ ਵਾਰੀਆਂ ਵਿੱਚ ਵੀ ਬਣੀ ਰਹੇ। ਬਿਨਾਂ ਸੈਸ਼ਨ ਵਾਲਾ ਰਨ ਸੰਦਰਭ ਸਾਂਝਾ ਨਹੀਂ ਕਰਦਾ
ਅਗਲੇ ਰਨ ਨਾਲ।

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

ਫਿਰ ਤੁਸੀਂ ਸੈਸ਼ਨ ਨੂੰ ਬਾਅਦ ਵਿੱਚ ਵਰਤਣ ਲਈ ਸਟੋਰ ਕਰਨ ਵਾਸਤੇ ਸੀਰੀਅਲਾਈਜ਼ ਕਰ ਸਕਦੇ ਹੋ:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**ਏਜੰਟ ਮਿਡਲਵੇਅਰ**

ਏਜੰਟ ਵਰਤੋਂਕਾਰਾਂ ਦੇ ਕੰਮ ਪੂਰੇ ਕਰਨ ਲਈ ਟੂਲਾਂ ਅਤੇ LLM ਨਾਲ ਸੰਪਰਕ ਕਰਦੇ ਹਨ। ਕੁਝ ਹਾਲਾਤਾਂ ਵਿੱਚ, ਅਸੀਂ ਇਹਨਾਂ ਅੰਤਰਕਿਰਿਆਵਾਂ ਦੇ ਵਿਚਕਾਰ ਕਾਰਵਾਈ ਕਰਨਾ ਜਾਂ ਉਹਨਾਂ ਨੂੰ ਟ੍ਰੈਕ ਕਰਨਾ ਚਾਹੁੰਦੇ ਹਾਂ। ਏਜੰਟ ਮਿਡਲਵੇਅਰ ਸਾਨੂੰ ਇਹ ਕੰਮ ਕਰਨ ਦੇ ਯੋਗ ਬਣਾਉਂਦਾ ਹੈ:

*ਫੰਕਸ਼ਨ ਮਿਡਲਵੇਅਰ*

ਇਹ ਮਿਡਲਵੇਅਰ ਏਜੰਟ ਅਤੇ ਉਸ ਵੱਲੋਂ ਕਾਲ ਕੀਤੇ ਜਾਣ ਵਾਲੇ ਫੰਕਸ਼ਨ ਟੂਲ ਦੇ ਵਿਚਕਾਰ ਕਾਰਵਾਈ ਕਰਨ ਦੀ ਸਹੂਲਤ ਦਿੰਦਾ ਹੈ। ਇਸਦੀ ਵਰਤੋਂ ਦੀ ਇੱਕ ਉਦਾਹਰਨ ਫੰਕਸ਼ਨ ਕਾਲ ਦੀ ਲੌਗਿੰਗ ਕਰਨਾ ਹੋ ਸਕਦੀ ਹੈ।/ਜਿਸਨੂੰ ਇਹ ਕਾਲ ਕਰੇਗਾ। ਇਸਦੀ ਵਰਤੋਂ ਦੀ ਇੱਕ ਉਦਾਹਰਨ ਫੰਕਸ਼ਨ ਕਾਲ ਦੀ ਲੌਗਿੰਗ ਕਰਨਾ ਹੋ ਸਕਦੀ ਹੈ।

ਹੇਠਾਂ ਦਿੱਤੇ ਕੋਡ ਵਿੱਚ `next` ਇਹ ਨਿਰਧਾਰਤ ਕਰਦਾ ਹੈ ਕਿ ਅਗਲਾ ਮਿਡਲਵੇਅਰ ਕਾਲ ਕੀਤਾ ਜਾਵੇ ਜਾਂ ਅਸਲ ਫੰਕਸ਼ਨ।

```python
from collections.abc import Awaitable, Callable

from agent_framework import FunctionInvocationContext


async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next()

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

*ਚੈਟ ਮਿਡਲਵੇਅਰ*

ਇਹ ਮਿਡਲਵੇਅਰ ਏਜੰਟ ਅਤੇ LLM ਨੂੰ ਕੀਤੀਆਂ ਬੇਨਤੀਆਂ ਦੇ ਵਿਚਕਾਰ ਕਾਰਵਾਈ ਕਰਨ ਜਾਂ ਉਸਨੂੰ ਲੌਗ ਕਰਨ ਦੀ ਸਹੂਲਤ ਦਿੰਦਾ ਹੈ।

ਇਸ ਵਿੱਚ ਮਹੱਤਵਪੂਰਨ ਜਾਣਕਾਰੀ ਹੁੰਦੀ ਹੈ, ਜਿਵੇਂ ਕਿ `messages` AI ਸੇਵਾ ਨੂੰ ਭੇਜੇ ਜਾ ਰਹੇ ਸੰਦੇਸ਼।

```python
from collections.abc import Awaitable, Callable

from agent_framework import ChatContext


async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next()

    # Post-processing: Log when the AI call ends (a failed response also ends the call)
    if context.stream:
        # The caller reads the stream later, so log when it ends
        context.stream_result_hooks.append(lambda _: print("[Chat] AI call finished"))
    else:
        print("[Chat] AI call finished")

```

**ਏਜੰਟ ਮੈਮੋਰੀ**

ਵਿੱਚ [ਏਜੰਟ ਮੈਮੋਰੀ ਪਾਠ](../13-agent-memory/README.md), ਤੁਸੀਂ ਵੇਖਿਆ ਕਿ ਮੈਮੋਰੀ ਕਿਉਂ ਮਹੱਤਵਪੂਰਨ ਹੈ:
ਇਹ ਏਜੰਟ ਨੂੰ ਤੁਹਾਡੀ ਦੱਸੀ ਗੱਲ ਯਾਦ ਰੱਖਣ ਦਿੰਦੀ ਹੈ, ਤਾਂ ਜੋ ਤੁਹਾਨੂੰ ਵਾਰ-ਵਾਰ ਉਹੀ ਗੱਲ ਨਾ ਦੱਸਣੀ ਪਵੇ।
Microsoft Agent Framework ਮੈਮੋਰੀ ਲਈ ਤਿੰਨ ਬੁਨਿਆਦੀ ਹਿੱਸੇ ਦਿੰਦਾ ਹੈ, ਅਤੇ ਹਰ ਇੱਕ
ਪਿਛਲੇ ਹਿੱਸੇ ਉੱਤੇ ਆਧਾਰਿਤ ਹੈ। ਤੁਹਾਨੂੰ ਤਿੰਨੇ ਇੱਕੋ ਵਾਰ ਲੋੜੀਂਦੇ ਨਹੀਂ। ਸੈਸ਼ਨਾਂ ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ ਅਤੇ
ਜਦੋਂ ਤੁਹਾਡੇ ਏਜੰਟ ਨੂੰ ਲੋੜ ਹੋਵੇ ਤਾਂ ਹੋਰ ਹਿੱਸੇ ਸ਼ਾਮਲ ਕਰੋ।

*ਸੈਸ਼ਨਾਂ ਨਾਲ ਥੋੜ੍ਹੇ ਸਮੇਂ ਦੀ ਮੈਮੋਰੀ*

ਇੱਕ **ਸੈਸ਼ਨ** ਇੱਕ ਗੱਲਬਾਤ ਦਾ ਇਤਿਹਾਸ ਸੰਭਾਲਦਾ ਹੈ। ਇਸਨੂੰ ਇੱਕ ਨੋਟਪੈਡ ਵਾਂਗ ਸਮਝੋ, ਜਿਸਨੂੰ ਏਜੰਟ
ਤੁਹਾਡੇ ਨਾਲ ਗੱਲ ਕਰਦਿਆਂ ਸੰਭਾਲ ਕੇ ਰੱਖਦਾ ਹੈ। ਤੁਸੀਂ ਉੱਪਰ ਏਜੰਟ ਸੈਸ਼ਨ ਭਾਗ ਵਿੱਚ ਸੈਸ਼ਨਾਂ ਬਾਰੇ ਜਾਣਿਆ:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

ਇਸਨੂੰ ਸੈੱਟ ਕਰਨ ਲਈ ਹੋਰ ਕੁਝ ਕਰਨ ਦੀ ਲੋੜ ਨਹੀਂ। Agent Framework ਸੈਸ਼ਨ ਵਿੱਚ ਸੁਨੇਹੇ ਤੁਹਾਡੇ ਲਈ
ਇੱਕ ਅੰਦਰੂਨੀ **ਇਤਿਹਾਸ ਪ੍ਰਦਾਤਾ** (ਇੱਕ ਅਜਿਹਾ ਹਿੱਸਾ ਜੋ ਸੁਨੇਹੇ ਲੋਡ ਅਤੇ ਸੇਵ ਕਰਦਾ ਹੈ)
ਰਾਹੀਂ ਸੰਭਾਲਦਾ ਹੈ, ਜਿਸਨੂੰ `InMemoryHistoryProvider`ਕਹਿੰਦੇ ਹਨ। ਇਹ ਨੋਟਪੈਡ ਸਿਰਫ਼ ਉਦੋਂ ਤੱਕ ਰਹਿੰਦਾ ਹੈ ਜਦੋਂ ਤੱਕ ਤੁਹਾਡਾ ਪ੍ਰੋਗਰਾਮ ਚੱਲਦਾ ਹੈ।

*ਗੱਲਬਾਤ ਨੂੰ ਬਾਅਦ ਲਈ ਸੇਵ ਕਰਨਾ*

ਤੁਹਾਡੀ ਐਪ ਮੁੜ ਸ਼ੁਰੂ ਹੋਣ ਤੋਂ ਬਾਅਦ ਗੱਲਬਾਤ ਜਾਰੀ ਰੱਖਣ ਲਈ, ਸੈਸ਼ਨ ਸੇਵ ਕਰੋ ਅਤੇ ਇਸਨੂੰ ਮੁੜ ਲੋਡ ਕਰੋ।
`to_dict()` ਸੈਸ਼ਨ ਅਤੇ ਇਸਦੇ ਇਤਿਹਾਸ ਨੂੰ ਸਧਾਰਨ ਡਾਟਾ ਵਿੱਚ ਬਦਲਦਾ ਹੈ, ਜਿਸਨੂੰ ਤੁਸੀਂ JSON ਵਜੋਂ ਸਟੋਰ ਕਰ ਸਕਦੇ ਹੋ:

```python
import json

from agent_framework import AgentSession

# Save the conversation, for example when the user closes the app.
with open("trip_session.json", "w", encoding="utf-8") as file:
    json.dump(session.to_dict(), file)

# Later, load it and carry on where you left off.
with open("trip_session.json", encoding="utf-8") as file:
    restored_session = AgentSession.from_dict(json.load(file))

response = await agent.run("Where am I going again?", session=restored_session)
print(response.text)
```

ਏਜੰਟ “ਲਿਸਬਨ” ਜਵਾਬ ਦੇ ਸਕਦਾ ਹੈ, ਕਿਉਂਕਿ ਮੁੜ-ਬਹਾਲ ਕੀਤੇ ਸੈਸ਼ਨ ਵਿੱਚ ਪਹਿਲਾਂ ਦੇ
ਸੁਨੇਹੇ ਹਾਲੇ ਵੀ ਮੌਜੂਦ ਹਨ। ਅਸਲ ਐਪ ਵਿੱਚ ਆਮ ਤੌਰ 'ਤੇ ਹਰੇਕ ਵਰਤੋਂਕਾਰ ਲਈ ਇੱਕ ਸੇਵ ਕੀਤਾ ਸੈਸ਼ਨ ਸਥਾਨਕ ਫ਼ਾਈਲ ਦੀ ਬਜਾਏ
ਡਾਟਾਬੇਸ ਵਿੱਚ ਰੱਖਿਆ ਜਾਂਦਾ ਹੈ।

*ਕੰਟੈਕਸਟ ਪ੍ਰਦਾਤਾਵਾਂ ਨਾਲ ਲੰਬੇ ਸਮੇਂ ਦੀ ਮੈਮੋਰੀ*

ਕਈ ਵਾਰ ਏਜੰਟ ਨੂੰ ਕੋਈ ਤੱਥ *ਵੱਖ-ਵੱਖ* ਗੱਲਬਾਤਾਂ ਵਿੱਚ ਯਾਦ ਰੱਖਣਾ ਚਾਹੀਦਾ ਹੈ, ਜਿਵੇਂ ਕਿ ਕਿਸੇ
ਯਾਤਰੀ ਦੀ ਮਨਪਸੰਦ ਸੀਟ। ਇੱਕ **ਕੰਟੈਕਸਟ ਪ੍ਰਦਾਤਾ** ਇਹ ਕੰਮ ਕਰਦਾ ਹੈ। ਇਹ ਇੱਕ ਛੋਟੀ ਜਿਹੀ ਕਲਾਸ ਹੁੰਦੀ ਹੈ, ਜਿਸ ਵਿੱਚ
ਦੋ ਹੁੱਕ ਹੁੰਦੇ ਹਨ, ਜਿਨ੍ਹਾਂ ਨੂੰ Agent Framework ਹਰ ਰਨ 'ਤੇ ਕਾਲ ਕਰਦਾ ਹੈ:

• **`before_run`**: ਮਾਡਲ ਨੂੰ ਕਾਲ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਚੱਲਦਾ ਹੈ। ਇਸਦੀ ਵਰਤੋਂ ਉਹ ਜਾਣਕਾਰੀ ਜੋੜਨ ਲਈ ਕਰੋ ਜੋ ਏਜੰਟ ਨੂੰ ਯਾਦ ਰੱਖਣੀ ਚਾਹੀਦੀ ਹੈ, ਜਿਵੇਂ “ਇਹ ਯਾਤਰੀ ਖਿੜਕੀ ਕੋਲ ਵਾਲੀ ਸੀਟ ਪਸੰਦ ਕਰਦਾ ਹੈ।”

• **`after_run`**: ਮਾਡਲ ਦੇ ਜਵਾਬ ਤੋਂ ਬਾਅਦ ਚੱਲਦਾ ਹੈ। ਇਸਦੀ ਵਰਤੋਂ ਯਾਦ ਰੱਖਣ ਯੋਗ ਨਵੇਂ ਤੱਥ ਪਛਾਣਨ ਲਈ ਕਰੋ।

ਇੱਥੇ ਇੱਕ ਛੋਟਾ ਪ੍ਰਦਾਤਾ ਹੈ ਜੋ ਇੱਕ ਕਿਸਮ ਦੀ ਪਸੰਦ ਯਾਦ ਰੱਖਦਾ ਹੈ:

```python
from agent_framework import ContextProvider


class TravelPreferences(ContextProvider):
    """Remembers seat preferences the traveler mentions."""

    def __init__(self) -> None:
        super().__init__(source_id="travel_preferences")
        self.preferences: set[str] = set()

    async def before_run(self, *, agent, session, context, state) -> None:
        # Tell the model what we already know before it answers.
        if self.preferences:
            context.extend_instructions(
                self.source_id,
                "Traveler preferences: " + ", ".join(sorted(self.preferences)),
            )

    async def after_run(self, *, agent, session, context, state) -> None:
        # Remember a preference if the traveler just mentioned one.
        for message in context.input_messages:
            if "window seat" in message.text.lower():
                self.preferences.add("prefers a window seat")
```

ਇਸਦੀ ਵਰਤੋਂ ਕਰਨ ਲਈ, ਪ੍ਰਦਾਤਾ ਨੂੰ ਦਿਓ `as_agent()` ਉਸੇ `client` ਨਾਲ ਜੋ ਤੁਸੀਂ ਇਸ ਪਾਠ ਦੇ
ਸ਼ੁਰੂ ਵਿੱਚ ਬਣਾਇਆ ਸੀ:

```python
agent = client.as_agent(
    name="TravelAgent",
    instructions="You are a friendly travel assistant.",
    context_providers=[TravelPreferences()],
)

await agent.run("I always book a window seat.", session=agent.create_session())

# A brand-new session has no shared history, but the provider still remembers.
response = await agent.run("Which seat should I choose?", session=agent.create_session())
print(response.text)
```

ਦੂਜਾ ਰਨ ਇੱਕ ਨਵਾਂ ਸੈਸ਼ਨ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ ਇਹ ਪਹਿਲੀ ਗੱਲਬਾਤ ਨਹੀਂ ਵੇਖ ਸਕਦਾ। ਫਿਰ ਵੀ
ਏਜੰਟ ਖਿੜਕੀ ਕੋਲ ਵਾਲੀ ਸੀਟ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕਰਦਾ ਹੈ, ਕਿਉਂਕਿ `before_run` ਨੇ ਸੇਵ ਕੀਤੀ ਪਸੰਦ
ਆਪਣੀਆਂ ਹਦਾਇਤਾਂ ਵਿੱਚ ਸ਼ਾਮਲ ਕਰ ਲਈ। ਸੈਸ਼ਨ ਪਹਿਲਾਂ ਵਾਂਗ ਕੰਮ ਕਰਦੇ ਰਹਿੰਦੇ ਹਨ: Agent Framework ਆਪਣੇ-ਆਪ
ਅੰਦਰੂਨੀ ਇਤਿਹਾਸ ਪ੍ਰਦਾਤਾ ਜੋੜਦਾ ਹੈ, ਜਦੋਂ ਤੱਕ ਤੁਸੀਂ ਆਪਣਾ ਪ੍ਰਦਾਤਾ ਨਹੀਂ ਦਿੰਦੇ।

ਇਹ ਉਦਾਹਰਨ ਹਰ ਵਰਤੋਂਕਾਰ ਦੀਆਂ ਪਸੰਦਾਂ ਮੈਮੋਰੀ ਵਿੱਚ ਰੱਖਦੀ ਹੈ, ਜੋ ਸਿੱਖਣ ਲਈ ਠੀਕ ਹੈ।
ਅਸਲ ਐਪ ਵਿੱਚ ਤੁਸੀਂ ਇਹਨਾਂ ਨੂੰ ਡਾਟਾਬੇਸ ਵਿੱਚ ਹਰੇਕ ਵਰਤੋਂਕਾਰ ਲਈ ਸੇਵ ਕਰੋਗੇ। ਤਿਆਰ ਮੈਮੋਰੀ ਸੇਵਾਵਾਂ ਵੀ
ਇਸੇ ਤਰ੍ਹਾਂ ਜੋੜੀਆਂ ਜਾਂਦੀਆਂ ਹਨ। ਉਦਾਹਰਨ ਲਈ, ਵਿਕਲਪਿਕ `agent-framework-mem0` ਪੈਕੇਜ (ਇੱਕ ਪੂਰਵ-ਰਿਲੀਜ਼ ਸੰਸਕਰਣ
ਇਹ ਲਿਖੇ ਜਾਣ ਦੇ ਸਮੇਂ) ਮੁਹੱਈਆ ਕਰਦਾ ਹੈ `Mem0ContextProvider`, ਜੋ ਮੈਮੋਰੀਆਂ ਨੂੰ ਇੱਥੇ ਸਟੋਰ ਕਰਦਾ ਹੈ
[Mem0](../13-agent-memory/README.md#mem0).

**ਏਜੰਟ ਓਬਜ਼ਰਵੇਬਿਲਿਟੀ**

ਭਰੋਸੇਯੋਗ ਅਤੇ ਰੱਖ-ਰਖਾਅਯੋਗ ਏਜੈਂਟਿਕ ਸਿਸਟਮ ਬਣਾਉਣ ਲਈ ਓਬਜ਼ਰਵੇਬਿਲਿਟੀ ਮਹੱਤਵਪੂਰਨ ਹੈ। ਬਿਹਤਰ ਓਬਜ਼ਰਵੇਬਿਲਿਟੀ ਲਈ MAF, ਟ੍ਰੇਸਿੰਗ ਅਤੇ ਮੀਟਰ ਮੁਹੱਈਆ ਕਰਵਾਉਣ ਵਾਸਤੇ OpenTelemetry ਨਾਲ ਏਕੀਕ੍ਰਿਤ ਹੁੰਦਾ ਹੈ।

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()
with tracer.start_as_current_span("my_custom_span"):
    # do something
    pass
counter = meter.create_counter("my_custom_counter")
counter.add(1, {"key": "value"})
```

### ਵਰਕਫ਼ਲੋ

MAF ਪਹਿਲਾਂ ਤੋਂ ਪਰਿਭਾਸ਼ਿਤ ਕਦਮਾਂ ਵਾਲੇ ਵਰਕਫ਼ਲੋ ਦਿੰਦਾ ਹੈ, ਜੋ ਕਿਸੇ ਕੰਮ ਨੂੰ ਪੂਰਾ ਕਰਨ ਲਈ ਹਨ ਅਤੇ ਉਹਨਾਂ ਕਦਮਾਂ ਵਿੱਚ AI ਏਜੰਟਾਂ ਨੂੰ ਹਿੱਸਿਆਂ ਵਜੋਂ ਸ਼ਾਮਲ ਕਰਦੇ ਹਨ।

ਵਰਕਫ਼ਲੋ ਵੱਖ-ਵੱਖ ਹਿੱਸਿਆਂ ਨਾਲ ਬਣੇ ਹੁੰਦੇ ਹਨ, ਜੋ ਕੰਟਰੋਲ ਫ਼ਲੋ ਨੂੰ ਬਿਹਤਰ ਢੰਗ ਨਾਲ ਸੰਭਾਲਣ ਦਿੰਦੇ ਹਨ। ਵਰਕਫ਼ਲੋ ਇਹ ਵੀ ਸੰਭਵ ਬਣਾਉਂਦੇ ਹਨ **ਬਹੁ-ਏਜੰਟ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ** ਅਤੇ **ਚੈਕਪੌਇੰਟਿੰਗ** ਵਰਕਫ਼ਲੋ ਦੀਆਂ ਸਥਿਤੀਆਂ ਸੇਵ ਕਰਨ ਲਈ।

ਵਰਕਫ਼ਲੋ ਦੇ ਮੁੱਖ ਹਿੱਸੇ ਹਨ:

**ਐਗਜ਼ੀਕਿਊਟਰ**

ਐਗਜ਼ੀਕਿਊਟਰ ਇਨਪੁੱਟ ਸੁਨੇਹੇ ਪ੍ਰਾਪਤ ਕਰਦੇ ਹਨ, ਉਹਨਾਂ ਨੂੰ ਸੌਂਪੇ ਕੰਮ ਕਰਦੇ ਹਨ ਅਤੇ ਫਿਰ ਇੱਕ ਆਉਟਪੁੱਟ ਸੁਨੇਹਾ ਤਿਆਰ ਕਰਦੇ ਹਨ। ਇਸ ਨਾਲ ਵੱਡਾ ਕੰਮ ਪੂਰਾ ਕਰਨ ਵੱਲ ਵਰਕਫ਼ਲੋ ਅੱਗੇ ਵਧਦਾ ਹੈ। ਐਗਜ਼ੀਕਿਊਟਰ AI ਏਜੰਟ ਜਾਂ ਕਸਟਮ ਲੌਜਿਕ ਹੋ ਸਕਦੇ ਹਨ।

**ਐਜ**

ਐਜ ਦੀ ਵਰਤੋਂ ਵਰਕਫ਼ਲੋ ਵਿੱਚ ਸੁਨੇਹਿਆਂ ਦੇ ਪ੍ਰਵਾਹ ਨੂੰ ਪਰਿਭਾਸ਼ਿਤ ਕਰਨ ਲਈ ਹੁੰਦੀ ਹੈ। ਇਹ ਹੋ ਸਕਦੇ ਹਨ:

*ਸਿੱਧੇ ਐਜ* - ਐਗਜ਼ੀਕਿਊਟਰਾਂ ਵਿਚਕਾਰ ਸਧਾਰਨ ਇੱਕ-ਤੋਂ-ਇੱਕ ਕਨੈਕਸ਼ਨ:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*ਸ਼ਰਤੀ ਐਜ* - ਕਿਸੇ ਸ਼ਰਤ ਦੇ ਪੂਰਾ ਹੋਣ ਤੋਂ ਬਾਅਦ ਸਰਗਰਮ ਹੁੰਦੇ ਹਨ। ਉਦਾਹਰਨ ਲਈ, ਜਦੋਂ ਹੋਟਲ ਦੇ ਕਮਰੇ ਉਪਲਬਧ ਨਾ ਹੋਣ, ਤਾਂ ਇੱਕ ਐਗਜ਼ੀਕਿਊਟਰ ਹੋਰ ਵਿਕਲਪ ਸੁਝਾ ਸਕਦਾ ਹੈ।

*ਸਵਿੱਚ-ਕੇਸ ਐਜ* - ਪਰਿਭਾਸ਼ਿਤ ਸ਼ਰਤਾਂ ਦੇ ਆਧਾਰ 'ਤੇ ਸੁਨੇਹਿਆਂ ਨੂੰ ਵੱਖ-ਵੱਖ ਐਗਜ਼ੀਕਿਊਟਰਾਂ ਵੱਲ ਭੇਜਦੇ ਹਨ। ਉਦਾਹਰਨ ਲਈ, ਜੇ ਯਾਤਰਾ ਕਰ ਰਹੇ ਗਾਹਕ ਕੋਲ ਤਰਜੀਹੀ ਪਹੁੰਚ ਹੈ, ਤਾਂ ਉਸਦੇ ਕੰਮ ਕਿਸੇ ਹੋਰ ਵਰਕਫ਼ਲੋ ਰਾਹੀਂ ਸੰਭਾਲੇ ਜਾਣਗੇ।

*ਫੈਨ-ਆਉਟ ਐਜ* - ਇੱਕ ਸੁਨੇਹਾ ਕਈ ਟੀਚਿਆਂ ਨੂੰ ਭੇਜਦੇ ਹਨ।

*ਫੈਨ-ਇਨ ਐਜ* - ਵੱਖ-ਵੱਖ ਐਗਜ਼ੀਕਿਊਟਰਾਂ ਤੋਂ ਕਈ ਸੁਨੇਹੇ ਇਕੱਠੇ ਕਰਕੇ ਇੱਕ ਟੀਚੇ ਨੂੰ ਭੇਜਦੇ ਹਨ।

**ਇਵੈਂਟ**

ਜਾਂਚੋ `event.type` ਹਰ `WorkflowEvent` 'ਤੇ ਕਿ ਕੀ ਹੋਇਆ:

- `started` - ਵਰਕਫ਼ਲੋ ਚੱਲਣਾ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ
- `output` - ਵਰਕਫ਼ਲੋ ਇੱਕ ਆਉਟਪੁੱਟ ਦਿੰਦਾ ਹੈ `event.data`
- `failed` - ਵਰਕਫ਼ਲੋ ਗਲਤੀ ਨਾਲ ਸਮਾਪਤ ਹੁੰਦਾ ਹੈ
- `executor_invoked` - ਇੱਕ ਐਗਜ਼ੀਕਿਊਟਰ ਪ੍ਰਕਿਰਿਆ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ
- `executor_completed` - ਇੱਕ ਐਗਜ਼ੀਕਿਊਟਰ ਪ੍ਰਕਿਰਿਆ ਪੂਰੀ ਕਰਦਾ ਹੈ
- `request_info` - ਇੱਕ ਐਗਜ਼ੀਕਿਊਟਰ ਇਨਪੁੱਟ ਮੰਗਦਾ ਹੈ। ਵਰਤੋ `event.request_id` ਜਵਾਬ ਭੇਜਣ ਲਈ।

## ਉੱਨਤ MAF ਪੈਟਰਨ

ਉੱਪਰਲੇ ਭਾਗ Microsoft Agent Framework ਦੇ ਮੁੱਖ ਸੰਕਲਪਾਂ ਬਾਰੇ ਹਨ। ਜਿਵੇਂ-ਜਿਵੇਂ ਤੁਸੀਂ ਹੋਰ ਗੁੰਝਲਦਾਰ ਏਜੰਟ ਬਣਾਉਂਦੇ ਹੋ, ਇਹਨਾਂ ਉੱਨਤ ਪੈਟਰਨਾਂ 'ਤੇ ਵਿਚਾਰ ਕਰੋ:

- **ਮਿਡਲਵੇਅਰ ਸੰਯੋਜਨ**: ਕਈ ਮਿਡਲਵੇਅਰ ਹੈਂਡਲਰਾਂ ਨੂੰ ਲੜੀ ਵਿੱਚ ਜੋੜੋ (ਲੌਗਿੰਗ, ਪ੍ਰਮਾਣੀਕਰਨ, ਰੇਟ-ਲਿਮਿਟਿੰਗ) ਏਜੰਟ ਦੇ ਵਿਹਾਰ 'ਤੇ ਬਾਰੀਕੀ ਨਾਲ ਨਿਯੰਤਰਣ ਲਈ ਫੰਕਸ਼ਨ ਅਤੇ ਚੈਟ ਮਿਡਲਵੇਅਰ ਵਰਤਦੇ ਹੋਏ।
- **ਵਰਕਫ਼ਲੋ ਚੈਕਪੌਇੰਟਿੰਗ**: ਲੰਬੇ ਸਮੇਂ ਤੱਕ ਚੱਲਣ ਵਾਲੀਆਂ ਏਜੰਟ ਪ੍ਰਕਿਰਿਆਵਾਂ ਨੂੰ ਸੇਵ ਕਰਨ ਅਤੇ ਮੁੜ ਸ਼ੁਰੂ ਕਰਨ ਲਈ ਵਰਕਫ਼ਲੋ ਇਵੈਂਟ ਅਤੇ ਸੀਰੀਅਲਾਈਜ਼ੇਸ਼ਨ ਵਰਤੋ।
- **ਗਤੀਸ਼ੀਲ ਟੂਲ ਚੋਣ**: ਹਰ ਪੁੱਛਗਿੱਛ ਲਈ ਸਿਰਫ਼ ਸੰਬੰਧਿਤ ਟੂਲ ਦਿਖਾਉਣ ਵਾਸਤੇ ਟੂਲ ਵੇਰਵਿਆਂ 'ਤੇ RAG ਨੂੰ MAF ਦੀ ਟੂਲ ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਨਾਲ ਜੋੜੋ।
- **ਬਹੁ-ਏਜੰਟ ਹੈਂਡਆਫ਼**: ਖ਼ਾਸ ਕੰਮਾਂ ਵਾਲੇ ਏਜੰਟਾਂ ਵਿਚਕਾਰ ਹੈਂਡਆਫ਼ ਦਾ ਤਾਲਮੇਲ ਕਰਨ ਲਈ ਵਰਕਫ਼ਲੋ ਐਜ ਅਤੇ ਸ਼ਰਤੀ ਰੂਟਿੰਗ ਵਰਤੋ।

## ਹੋਸਟ ਕਰਨਾ: LangChain / Microsoft Foundry 'ਤੇ LangGraph ਏਜੰਟ

Microsoft Agent Framework **ਫ੍ਰੇਮਵਰਕਾਂ ਨਾਲ ਅੰਤਰ-ਕਾਰਜਸ਼ੀਲ** ਹੈ — ਤੁਸੀਂ ਸਿਰਫ਼ MAF ਨਾਲ ਬਣਾਏ ਏਜੰਟਾਂ ਤੱਕ ਸੀਮਿਤ ਨਹੀਂ ਹੋ। ਜੇ ਤੁਹਾਡੇ ਕੋਲ ਪਹਿਲਾਂ ਹੀ **LangChain** ਜਾਂ **LangGraph** ਨਾਲ ਬਣਿਆ ਏਜੰਟ ਹੈ, ਤਾਂ ਤੁਸੀਂ ਇਸਨੂੰ **Microsoft Foundry ਹੋਸਟ ਕੀਤੇ ਏਜੰਟ** ਵਜੋਂ ਚਲਾ ਸਕਦੇ ਹੋ, ਤਾਂ ਜੋ Foundry ਤੁਹਾਡੇ ਲਈ ਰਨਟਾਈਮ, ਸੈਸ਼ਨਾਂ, ਸਕੇਲਿੰਗ, ਪਛਾਣ ਅਤੇ ਪ੍ਰੋਟੋਕੋਲ ਐਂਡਪੌਇੰਟਾਂ ਦਾ ਪ੍ਰਬੰਧ ਕਰੇ, ਜਦਕਿ ਤੁਹਾਡੇ ਏਜੰਟ ਦਾ ਤਰਕ LangGraph ਵਿੱਚ ਹੀ ਰਹੇ।

ਇਹ `langchain_azure_ai.agents.hosting` ਪੈਕੇਜ ਰਾਹੀਂ ਕੀਤਾ ਜਾਂਦਾ ਹੈ, ਜੋ ਕੰਪਾਇਲ ਕੀਤੇ LangGraph ਗ੍ਰਾਫ ਨੂੰ ਉਹਨਾਂ ਹੀ ਪ੍ਰੋਟੋਕੋਲਾਂ ਉੱਤੇ ਉਪਲਬਧ ਕਰਵਾਉਂਦਾ ਹੈ, ਜਿਨ੍ਹਾਂ ਦੀ ਵਰਤੋਂ Foundry ਹੋਸਟ ਕੀਤੇ ਏਜੰਟ ਕਰਦੇ ਹਨ।

**1. ਹੋਸਟਿੰਗ ਐਕਸਟਰਾ ਇੰਸਟਾਲ ਕਰੋ:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

`hosting` ਐਕਸਟਰਾ Foundry ਪ੍ਰੋਟੋਕੋਲ ਲਾਇਬ੍ਰੇਰੀਆਂ ਇੰਸਟਾਲ ਕਰਦਾ ਹੈ: `azure-ai-agentserver-responses` (OpenAI-ਅਨੁਕੂਲ `/responses` ਐਂਡਪੌਇੰਟ) ਅਤੇ `azure-ai-agentserver-invocations` (ਆਮ `/invocations` ਐਂਡਪੌਇੰਟ)।

**2. ਹੋਸਟਿੰਗ ਪ੍ਰੋਟੋਕੋਲ ਚੁਣੋ:**

| ਪ੍ਰੋਟੋਕੋਲ | ਹੋਸਟ ਕਲਾਸ | ਐਂਡਪੌਇੰਟ | ਇਸ ਵੇਲੇ ਵਰਤੋ ਜਦੋਂ |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | ਤੁਹਾਨੂੰ OpenAI-ਅਨੁਕੂਲ ਚੈਟ, ਸਟ੍ਰੀਮਿੰਗ, ਜਵਾਬਾਂ ਦਾ ਇਤਿਹਾਸ ਅਤੇ ਗੱਲਬਾਤ ਦੇ ਥ੍ਰੈਡ ਚਾਹੀਦੇ ਹੋਣ — ਗੱਲਬਾਤੀ ਏਜੰਟਾਂ ਲਈ ਸਿਫ਼ਾਰਸ਼ੀ ਡਿਫ਼ਾਲਟ। |
| **Invocations** | `InvocationsHostServer` | `/invocations` | ਤੁਹਾਨੂੰ ਕਸਟਮ JSON ਆਕਾਰ, ਵੈੱਬਹੁੱਕ-ਸ਼ੈਲੀ ਦਾ ਐਂਡਪੌਇੰਟ ਜਾਂ ਗੈਰ-ਗੱਲਬਾਤੀ ਪ੍ਰੋਸੈਸਿੰਗ ਦੀ ਲੋੜ ਹੋਵੇ। |

ਕਿਉਂਕਿ **Foundry ਵਿੱਚ ਏਜੰਟ-ਸ਼ੈਲੀ ਦੇ ਵਿਕਾਸ ਲਈ Responses API ਮੁੱਖ API ਹੈ**, ਇਸ ਲਈ ਜ਼ਿਆਦਾਤਰ ਏਜੰਟਾਂ ਲਈ `ResponsesHostServer` ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ।

**3. ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਕੌਂਫਿਗਰ ਕਰੋ** (ਪਹਿਲਾਂ `az login`, ਤਾਂ ਜੋ `DefaultAzureCredential` ਪ੍ਰਮਾਣਿਤ ਹੋ ਸਕੇ):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

ਜਦੋਂ ਏਜੰਟ ਬਾਅਦ ਵਿੱਚ Foundry ਵਿੱਚ ਹੋਸਟ ਕੀਤੇ ਏਜੰਟ ਵਜੋਂ ਚੱਲੇਗਾ, ਤਾਂ ਪਲੇਟਫਾਰਮ ਆਪਣੇ ਆਪ `FOUNDRY_PROJECT_ENDPOINT` ਇੰਜੈਕਟ ਕਰੇਗਾ।

**4. Responses ਪ੍ਰੋਟੋਕੋਲ ਉੱਤੇ LangGraph ਏਜੰਟ ਉਪਲਬਧ ਕਰਵਾਓ:**

```python
import os

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain_azure_ai.agents.hosting import ResponsesHostServer

_AZURE_AI_SCOPE = "https://ai.azure.com/.default"


def build_chat_model() -> ChatOpenAI:
    project_endpoint = os.environ["FOUNDRY_PROJECT_ENDPOINT"].rstrip("/")
    deployment = os.environ.get("FOUNDRY_MODEL_NAME", "gpt-5-mini")
    credential = DefaultAzureCredential()
    project = AIProjectClient(endpoint=project_endpoint, credential=credential)
    openai_client = project.get_openai_client()
    token_provider = get_bearer_token_provider(credential, _AZURE_AI_SCOPE)

    # ChatOpenAI here targets the Foundry project's OpenAI-compatible (Responses) endpoint.
    return ChatOpenAI(
        model=deployment,
        base_url=str(openai_client.base_url),
        api_key=token_provider,
    )


def main() -> None:
    graph = create_agent(build_chat_model(), tools=[])
    port = int(os.environ.get("PORT", "8088"))
    ResponsesHostServer(graph).run(port=port)


if __name__ == "__main__":
    main()
```

ਇਸਨੂੰ `python main.py` ਨਾਲ ਸਥਾਨਕ ਤੌਰ ’ਤੇ ਚਲਾਓ, ਫਿਰ `http://localhost:8088/responses` ਨੂੰ Responses ਬੇਨਤੀ ਭੇਜੋ।

**ਮੁੱਖ ਵਿਹਾਰ:**

- **ਗੱਲਬਾਤਾਂ**: ਕਲਾਇੰਟ `previous_response_id` ਜਾਂ `conversation` ID ਦੇ ਕੇ ਗੱਲਬਾਤ ਜਾਰੀ ਰੱਖਦੇ ਹਨ। ਜੇ ਤੁਹਾਡਾ ਗ੍ਰਾਫ LangGraph ਚੈਕਪੌਇੰਟਰ ਨਾਲ ਕੰਪਾਇਲ ਕੀਤਾ ਗਿਆ ਹੈ, ਤਾਂ Foundry ਗੱਲਬਾਤ ਦੀ ਸਥਿਤੀ ਨੂੰ ਚੈਕਪੌਇੰਟ ਨਾਲ ਜੋੜਦਾ ਹੈ (ਉਤਪਾਦਨ ਵਿੱਚ ਟਿਕਾਊ ਚੈਕਪੌਇੰਟਰ ਵਰਤੋ; ਸਥਾਨਕ ਜਾਂਚ ਲਈ `MemorySaver` ਠੀਕ ਹੈ)।
- **ਮਨੁੱਖ-ਇਨ-ਦਾ-ਲੂਪ**: ਜੇ ਤੁਹਾਡਾ ਗ੍ਰਾਫ LangGraph `interrupt()` ਵਰਤਦਾ ਹੈ, ਤਾਂ `ResponsesHostServer` ਬਕਾਇਆ ਇੰਟਰੱਪਟ ਨੂੰ Responses `function_call` / `mcp_approval_request` ਆਈਟਮ ਵਜੋਂ ਦਰਸਾਉਂਦਾ ਹੈ, ਅਤੇ ਕਲਾਇੰਟ ਮੇਲ ਖਾਂਦੇ `function_call_output` / `mcp_approval_response` ਨਾਲ ਮੁੜ ਸ਼ੁਰੂ ਕਰਦੇ ਹਨ।
- **Foundry ਵਿੱਚ ਡਿਪਲੌਇ ਕਰੋ**: ਇਹ ਸਥਾਨਕ `ResponsesHostServer` ਉਦਾਹਰਨ ਆਪਣੇ ਆਪ ਵਿੱਚ Foundry ਡਿਪਲੌਇਮੈਂਟ ਟੈਂਪਲੇਟ ਨਹੀਂ ਹੈ। ਅਸਲ ਡਿਪਲੌਇਮੈਂਟ ਲਈ, ਮੌਜੂਦਾ [ਹੋਸਟ ਕੀਤੇ ਏਜੰਟ ਦੀ ਤੁਰੰਤ ਸ਼ੁਰੂਆਤੀ ਗਾਈਡ](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent) ਦੀ ਪਾਲਣਾ ਕਰੋ, ਇਸ ਵਿੱਚ LangChain/LangGraph ਵਾਲਾ ਮਾਰਗ ਚੁਣੋ ਅਤੇ ਸੰਭਾਲੇ ਜਾਂਦੇ [Foundry ਹੋਸਟ ਕੀਤੇ ਏਜੰਟ ਦਾ ਨਮੂਨਾ](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) ਵਰਤੋ। ਡਿਪਲੌਇਮੈਂਟ ਲਈ **Foundry Project Manager** ਭੂਮਿਕਾ ਅਤੇ ਪ੍ਰੋਜੈਕਟ ਦੀਆਂ ਹੋਰ ਪੂਰਵ-ਸ਼ਰਤਾਂ ਲੋੜੀਂਦੀਆਂ ਹਨ; ਸਰੋਤਾਂ ਦੀ ਵਿਵਸਥਾ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਟੈਂਪਲੇਟ ਦੀ ਸਮੀਖਿਆ ਕਰੋ।

ਇਸ ਉਦਾਹਰਨ ਦਾ ਚਲਾਉਣਯੋਗ ਸਥਾਨਕ ਰੂਪ [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) ਵਿੱਚ ਹੈ। ਪੂਰੀ LangGraph ਹੋਸਟਿੰਗ ਜਾਣ-ਪਛਾਣ ਲਈ, ਜਿਸ ਵਿੱਚ Invocations ਪ੍ਰੋਟੋਕੋਲ, ਕਸਟਮ ਬੇਨਤੀ ਸਕੀਮਾਵਾਂ ਅਤੇ ਸਮੱਸਿਆ-ਨਿਵਾਰਣ ਸ਼ਾਮਲ ਹਨ, [LangGraph ਏਜੰਟਾਂ ਨੂੰ Foundry ਹੋਸਟ ਕੀਤੇ ਏਜੰਟਾਂ ਵਜੋਂ ਹੋਸਟ ਕਰੋ](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents) ਵੇਖੋ।

## ਕੋਡ ਦੇ ਨਮੂਨੇ 

Microsoft Agent Framework ਲਈ ਕੋਡ ਦੇ ਨਮੂਨੇ ਇਸ ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ `xx-python-agent-framework` ਅਤੇ `xx-dotnet-agent-framework` ਫਾਈਲਾਂ ਹੇਠ ਮਿਲ ਸਕਦੇ ਹਨ।

## Microsoft Agent Framework ਬਾਰੇ ਹੋਰ ਸਵਾਲ ਹਨ?

ਹੋਰ ਸਿਖਿਆਰਥੀਆਂ ਨੂੰ ਮਿਲਣ, ਦਫ਼ਤਰੀ ਸਮੇਂ ਵਿੱਚ ਸ਼ਾਮਲ ਹੋਣ ਅਤੇ ਆਪਣੇ AI ਏਜੰਟਾਂ ਬਾਰੇ ਸਵਾਲਾਂ ਦੇ ਜਵਾਬ ਲੈਣ ਲਈ [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ਵਿੱਚ ਸ਼ਾਮਲ ਹੋਵੋ।
## ਪਿਛਲਾ ਪਾਠ

[AI ਏਜੰਟਾਂ ਲਈ ਮੈਮੋਰੀ](../13-agent-memory/README.md)

## ਅਗਲਾ ਪਾਠ

[ਕੰਪਿਊਟਰ ਵਰਤੋਂ ਵਾਲੇ ਏਜੰਟ ਬਣਾਉਣਾ (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->