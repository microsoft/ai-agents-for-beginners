# Microsoft Agent Framework ਦੀ ਪੜਚੋਲ

![Agent Framework](../../../translated_images/pa/lesson-14-thumbnail.90df0065b9d234ee.webp)

### ਜਾਣ-ਪਛਾਣ

ਇਸ ਪਾਠ ਵਿੱਚ ਇਹ ਵਿਸ਼ੇ ਸ਼ਾਮਲ ਹੋਣਗੇ:

- Microsoft Agent Framework ਨੂੰ ਸਮਝਣਾ: ਮੁੱਖ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਅਤੇ ਲਾਭ  
- Microsoft Agent Framework ਦੇ ਮੁੱਖ ਸੰਕਲਪਾਂ ਦੀ ਪੜਚੋਲ
- ਉੱਨਤ MAF ਪੈਟਰਨ: ਵਰਕਫਲੋ, ਮਿਡਲਵੇਅਰ ਅਤੇ ਮੈਮੋਰੀ

## ਸਿੱਖਣ ਦੇ ਟੀਚੇ

ਇਹ ਪਾਠ ਪੂਰਾ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਤੁਸੀਂ ਜਾਣੋਗੇ ਕਿ ਕਿਵੇਂ:

- Microsoft Agent Framework ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਉਤਪਾਦਨ-ਲਈ ਤਿਆਰ AI ਏਜੰਟ ਬਣਾਉਣੇ
- ਆਪਣੇ Agentic ਵਰਤੋਂ ਦੇ ਮਾਮਲਿਆਂ ਵਿੱਚ Microsoft Agent Framework ਦੀਆਂ ਮੁੱਖ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਲਾਗੂ ਕਰਨੀਆਂ
- ਵਰਕਫਲੋ, ਮਿਡਲਵੇਅਰ ਅਤੇ ਨਿਰੀਖਣਯੋਗਤਾ ਸਮੇਤ ਉੱਨਤ ਪੈਟਰਨ ਵਰਤਣੇ

## ਕੋਡ ਦੇ ਨਮੂਨੇ 

ਲਈ ਕੋਡ ਦੇ ਨਮੂਨੇ [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) ਇਸ ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਇੱਥੇ ਮਿਲ ਸਕਦੇ ਹਨ `xx-python-agent-framework` ਅਤੇ `xx-dotnet-agent-framework` ਫ਼ਾਈਲਾਂ।

## Microsoft Agent Framework ਨੂੰ ਸਮਝਣਾ

![Framework ਦੀ ਜਾਣ-ਪਛਾਣ](../../../translated_images/pa/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) AI ਏਜੰਟ ਬਣਾਉਣ ਲਈ Microsoft ਦਾ ਏਕੀਕ੍ਰਿਤ ਫਰੇਮਵਰਕ ਹੈ। ਇਹ ਉਤਪਾਦਨ ਅਤੇ ਖੋਜ ਦੇ ਮਾਹੌਲਾਂ ਵਿੱਚ ਮਿਲਣ ਵਾਲੇ ਏਜੰਟਿਕ ਵਰਤੋਂ ਦੇ ਵੱਖ-ਵੱਖ ਮਾਮਲਿਆਂ ਨੂੰ ਸੰਭਾਲਣ ਲਈ ਲਚਕਤਾ ਦਿੰਦਾ ਹੈ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਸ਼ਾਮਲ ਹਨ:

- **ਕ੍ਰਮਵਾਰ ਏਜੰਟ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ** ਉਹਨਾਂ ਹਾਲਾਤਾਂ ਵਿੱਚ ਜਿੱਥੇ ਕਦਮ-ਦਰ-ਕਦਮ ਵਰਕਫਲੋ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ।
- **ਸਮਕਾਲੀ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ** ਉਹਨਾਂ ਹਾਲਾਤਾਂ ਵਿੱਚ ਜਿੱਥੇ ਏਜੰਟਾਂ ਨੂੰ ਇੱਕੋ ਸਮੇਂ ਕੰਮ ਪੂਰੇ ਕਰਨੇ ਹੁੰਦੇ ਹਨ।
- **ਗਰੁੱਪ ਚੈਟ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ** ਉਹਨਾਂ ਹਾਲਾਤਾਂ ਵਿੱਚ ਜਿੱਥੇ ਏਜੰਟ ਇੱਕ ਕੰਮ ਉੱਤੇ ਮਿਲ ਕੇ ਕੰਮ ਕਰ ਸਕਦੇ ਹਨ।
- **ਹਵਾਲਗੀ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ** ਉਹਨਾਂ ਹਾਲਾਤਾਂ ਵਿੱਚ ਜਿੱਥੇ ਉਪ-ਕੰਮ ਪੂਰੇ ਹੋਣ ਦੇ ਨਾਲ ਏਜੰਟ ਕੰਮ ਇੱਕ-ਦੂਜੇ ਨੂੰ ਸੌਂਪਦੇ ਹਨ।
- **ਮੈਗਨੈਟਿਕ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ** ਉਹਨਾਂ ਹਾਲਾਤਾਂ ਵਿੱਚ ਜਿੱਥੇ ਇੱਕ ਮੈਨੇਜਰ ਏਜੰਟ ਕੰਮਾਂ ਦੀ ਸੂਚੀ ਬਣਾਉਂਦਾ ਅਤੇ ਸੋਧਦਾ ਹੈ ਅਤੇ ਕੰਮ ਪੂਰਾ ਕਰਨ ਲਈ ਉਪ-ਏਜੰਟਾਂ ਦੇ ਤਾਲਮੇਲ ਨੂੰ ਸੰਭਾਲਦਾ ਹੈ।

ਉਤਪਾਦਨ ਵਿੱਚ AI ਏਜੰਟ ਤਾਇਨਾਤ ਕਰਨ ਲਈ, MAF ਵਿੱਚ ਇਹ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਵੀ ਸ਼ਾਮਲ ਹਨ:

- **ਨਿਰੀਖਣਯੋਗਤਾ** OpenTelemetry ਦੀ ਵਰਤੋਂ ਰਾਹੀਂ, ਜਿਸ ਨਾਲ AI ਏਜੰਟ ਦੀ ਹਰ ਕਾਰਵਾਈ—ਟੂਲ ਦੀ ਵਰਤੋਂ, ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ ਦੇ ਕਦਮਾਂ ਅਤੇ ਤਰਕ-ਪ੍ਰਕਿਰਿਆਵਾਂ ਸਮੇਤ—ਦਰਜ ਹੁੰਦੀ ਹੈ ਅਤੇ Microsoft Foundry ਡੈਸ਼ਬੋਰਡਾਂ ਰਾਹੀਂ ਕਾਰਗੁਜ਼ਾਰੀ ਦੀ ਨਿਗਰਾਨੀ ਕੀਤੀ ਜਾਂਦੀ ਹੈ।
- **ਸੁਰੱਖਿਆ** ਏਜੰਟਾਂ ਨੂੰ Microsoft Foundry ਉੱਤੇ ਮੂਲ ਰੂਪ ਵਿੱਚ ਹੋਸਟ ਕਰਕੇ, ਜਿਸ ਵਿੱਚ ਭੂਮਿਕਾ-ਅਧਾਰਿਤ ਪਹੁੰਚ, ਨਿੱਜੀ ਡੇਟਾ ਸੰਭਾਲ ਅਤੇ ਅੰਦਰੂਨੀ ਸਮੱਗਰੀ ਸੁਰੱਖਿਆ ਵਰਗੇ ਸੁਰੱਖਿਆ ਨਿਯੰਤਰਣ ਸ਼ਾਮਲ ਹਨ।
- **ਟਿਕਾਊਪਣ** ਕਿਉਂਕਿ ਏਜੰਟ ਥ੍ਰੈੱਡ ਅਤੇ ਵਰਕਫਲੋ ਰੁਕ ਸਕਦੇ ਹਨ, ਮੁੜ ਸ਼ੁਰੂ ਹੋ ਸਕਦੇ ਹਨ ਅਤੇ ਗਲਤੀਆਂ ਤੋਂ ਬਾਅਦ ਬਹਾਲ ਹੋ ਸਕਦੇ ਹਨ, ਜਿਸ ਨਾਲ ਲੰਬੇ ਸਮੇਂ ਤੱਕ ਚੱਲਣ ਵਾਲੀਆਂ ਪ੍ਰਕਿਰਿਆਵਾਂ ਸੰਭਵ ਹੁੰਦੀਆਂ ਹਨ।
- **ਨਿਯੰਤਰਣ** ਕਿਉਂਕਿ ਮਨੁੱਖੀ ਦਖ਼ਲ ਵਾਲੇ ਵਰਕਫਲੋ ਸਮਰਥਿਤ ਹਨ, ਜਿੱਥੇ ਕੰਮਾਂ ਨੂੰ ਮਨੁੱਖੀ ਮਨਜ਼ੂਰੀ ਦੀ ਲੋੜ ਵਾਲੇ ਵਜੋਂ ਚਿੰਨ੍ਹਿਤ ਕੀਤਾ ਜਾਂਦਾ ਹੈ।

Microsoft Agent Framework ਦਾ ਧਿਆਨ ਅੰਤਰ-ਕਾਰਜਯੋਗ ਹੋਣ ਉੱਤੇ ਵੀ ਹੈ, ਇਹਨਾਂ ਤਰੀਕਿਆਂ ਨਾਲ:

- **ਕਲਾਉਡ-ਨਿਰਪੱਖ ਹੋਣਾ** - ਏਜੰਟ ਕੰਟੇਨਰਾਂ ਵਿੱਚ, ਸਥਾਨਕ ਸਰਵਰਾਂ ਉੱਤੇ ਅਤੇ ਕਈ ਵੱਖ-ਵੱਖ ਕਲਾਉਡਾਂ ਵਿੱਚ ਚੱਲ ਸਕਦੇ ਹਨ।
- **ਪ੍ਰਦਾਤਾ-ਨਿਰਪੱਖ ਹੋਣਾ** - ਏਜੰਟ ਤੁਹਾਡੇ ਪਸੰਦੀਦਾ SDK ਰਾਹੀਂ ਬਣਾਏ ਜਾ ਸਕਦੇ ਹਨ, ਜਿਸ ਵਿੱਚ Azure OpenAI ਅਤੇ OpenAI ਸ਼ਾਮਲ ਹਨ
- **ਖੁੱਲ੍ਹੇ ਮਿਆਰਾਂ ਨੂੰ ਜੋੜਨਾ** - ਏਜੰਟ Agent-to-Agent ਵਰਗੇ ਪ੍ਰੋਟੋਕੋਲ(A2A) ਅਤੇ Model Context Protocol (MCP) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਹੋਰ ਏਜੰਟਾਂ ਅਤੇ ਟੂਲਾਂ ਨੂੰ ਲੱਭ ਅਤੇ ਵਰਤ ਸਕਦੇ ਹਨ।
- **ਪਲੱਗਇਨ ਅਤੇ ਕਨੈਕਟਰ** - Microsoft Fabric, SharePoint, Pinecone ਅਤੇ Qdrant ਵਰਗੀਆਂ ਡੇਟਾ ਅਤੇ ਮੈਮੋਰੀ ਸੇਵਾਵਾਂ ਨਾਲ ਕਨੈਕਸ਼ਨ ਬਣਾਏ ਜਾ ਸਕਦੇ ਹਨ।

ਆਓ ਵੇਖੀਏ ਕਿ Microsoft Agent Framework ਦੇ ਕੁਝ ਮੁੱਖ ਸੰਕਲਪਾਂ ਵਿੱਚ ਇਹ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਕਿਵੇਂ ਲਾਗੂ ਹੁੰਦੀਆਂ ਹਨ।

ਆਪਣਾ Microsoft Agent Framework ਕੋਡ ਸਥਾਨਕ ਤੌਰ ’ਤੇ ਚਲਾਓ, ਇਸਨੂੰ Microsoft Foundry ਵਿੱਚ ਹੋਸਟ ਕੀਤੇ ਏਜੰਟ ਵਜੋਂ ਤਾਇਨਾਤ ਕਰੋ, ਜਾਂ ਇਸਨੂੰ Foundry ਪ੍ਰੌਂਪਟ ਏਜੰਟ ਨਾਲ ਜੋੜੋ। ਪ੍ਰੌਂਪਟ ਏਜੰਟ ਵਰਤਣ ਦਾ ਮਤਲਬ ਹੈ ਕਿ Foundry ਉਸ ਏਜੰਟ ਦੀ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ ਚਲਾਉਂਦਾ ਹੈ; ਹੋਸਟ ਕੀਤਾ ਏਜੰਟ ਤਾਇਨਾਤ ਕਰਨ ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਤੁਹਾਡਾ ਕੋਡ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ ਸੰਭਾਲਦਾ ਹੈ, ਜਦਕਿ Foundry ਹੋਸਟਿੰਗ ਦਾ ਪ੍ਰਬੰਧ ਕਰਦਾ ਹੈ। ਵੇਖੋ [ਪਾਠ 02 ਵਿੱਚ Microsoft ਏਜੰਟ ਕਿਸਮਾਂ ਦੀ ਸੰਖੇਪ ਜਾਣਕਾਰੀ](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) ਤਾਂ ਜੋ ਆਪਣੇ ਫਰੇਮਵਰਕ ਦੀ ਚੋਣ ਨੂੰ ਰਨਟਾਈਮ ਅਤੇ ਹੋਸਟਿੰਗ ਦੀਆਂ ਚੋਣਾਂ ਤੋਂ ਵੱਖ ਰੱਖ ਸਕੋ।

## Microsoft Agent Framework ਦੇ ਮੁੱਖ ਸੰਕਲਪ

### ਏਜੰਟ

![Agent Framework](../../../translated_images/pa/agent-components.410a06daf87b4fef.webp)

**ਏਜੰਟ ਬਣਾਉਣਾ**

ਏਜੰਟ ਬਣਾਉਣ ਲਈ ਇਨਫ਼ਰੈਂਸ ਸੇਵਾ ਪਰਿਭਾਸ਼ਿਤ ਕੀਤੀ ਜਾਂਦੀ ਹੈ (LLM ਪ੍ਰਦਾਤਾ), ਇੱਕ
AI ਏਜੰਟ ਲਈ ਪਾਲਣ ਕਰਨ ਵਾਸਤੇ ਹਦਾਇਤਾਂ ਦਾ ਸਮੂਹ, ਅਤੇ ਨਿਰਧਾਰਤ `name`.
ਕੋਰਸ ਦੀਆਂ ਨਿਰਭਰਤਾਵਾਂ ਇੰਸਟਾਲ ਕਰੋ ਅਤੇ ਆਪਣੇ Microsoft Foundry ਪ੍ਰੋਜੈਕਟ ਦੀ ਸੰਰਚਨਾ ਕਰੋ
ਦੀ ਵਰਤੋਂ ਕਰਕੇ [ਕੋਰਸ ਦੀ ਸੈੱਟਅੱਪ ਗਾਈਡ](../00-course-setup/README.md) ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ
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

Agent Framework ਵਿੱਚ ਦੋ OpenAI ਕਲਾਇੰਟ ਵੀ ਸ਼ਾਮਲ ਹਨ। ਉਹਨਾਂ ਵਿੱਚ ਫ਼ਰਕ ਇਹ ਹੈ ਕਿ ਉਹ ਕਿਹੜੀ
API ਨੂੰ ਕਾਲ ਕਰਦੇ ਹਨ:

• **`OpenAIChatClient`**: Responses API ਵਰਤਦਾ ਹੈ, ਜੋ ਨਵਾਂ API ਹੈ ਅਤੇ ਇਹ ਕੋਰਸ ਏਜੰਟਾਂ ਅਤੇ ਟੂਲਾਂ ਲਈ ਵਰਤਦਾ ਹੈ।

• **`OpenAIChatCompletionClient`**: Chat Completions API ਵਰਤਦਾ ਹੈ, ਜੋ ਪੁਰਾਣਾ “ਸੁਨੇਹੇ ਭੇਜੋ, ਜਵਾਬ ਵਿੱਚ ਸੁਨੇਹਾ ਲਵੋ” API ਹੈ ਅਤੇ ਕਈ ਮੌਜੂਦਾ ਐਪਾਂ ਹਾਲੇ ਵੀ ਵਰਤਦੀਆਂ ਹਨ।

ਇਸ ਕੋਰਸ ਵਿੱਚ, ਦੋਵੇਂ ਕਲਾਇੰਟ Microsoft Foundry ਵਿੱਚ ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ ਨਾਲ ਜੁੜਦੇ ਹਨ। ਤੁਸੀਂ ਉਹਨਾਂ ਨੂੰ ਦਿੰਦੇ ਹੋ
ਉਹਨਾਂ ਨੂੰ `azure_endpoint` ਅਤੇ `credential`, ਵਰਤਦੇ ਹੋਏ `AZURE_OPENAI_ENDPOINT` ਅਤੇ
`AZURE_OPENAI_DEPLOYMENT` ਵੈਲਿਊਜ਼, ਜੋ [ਕੋਰਸ ਦੀ ਸੈੱਟਅੱਪ ਗਾਈਡ](../00-course-setup/README.md):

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

ਜੇ ਤੁਹਾਨੂੰ ਪਤਾ ਨਹੀਂ ਕਿ ਕਿਹੜਾ ਚੁਣਨਾ ਹੈ, ਤਾਂ ਚੁਣੋ `OpenAIChatClient`। `model` ਵੈਲਿਊ
ਤੁਹਾਡੇ Foundry ਡਿਪਲੌਇਮੈਂਟ ਦਾ
[Foundry ਮਾਡਲ ਰਿਟਾਇਰਮੈਂਟ ਸ਼ਡਿਊਲ](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
ਦੇ ਅਨੁਸਾਰ ਹੈ, OpenAI ਦੇ ਸ਼ਡਿਊਲ ਅਨੁਸਾਰ ਨਹੀਂ।

OpenAI-ਅਨੁਕੂਲ Chat Completions ਐਂਡਪੌਇੰਟ ਲਈ, ਇਸਦਾ ਬੇਸ URL ਅਤੇ ਮਾਡਲ ਦਿਓ।
ਇਸ [MiniMax](https://platform.minimaxi.com/) ਉਦਾਹਰਨ ਲਈ ਇਹ ਵੀ ਲੋੜੀਂਦਾ ਹੈ `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A ਪ੍ਰੋਟੋਕੋਲ ਵਰਤਣ ਵਾਲੇ ਰਿਮੋਟ ਏਜੰਟਾਂ ਲਈ, ਵੇਖੋ [ਪਾਠ 11 ਦਾ A2A ਨਮੂਨਾ](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**ਏਜੰਟ ਚਲਾਉਣਾ**

ਵਰਤੋ `agent.run()` ਪੂਰਾ ਜਵਾਬ ਪ੍ਰਾਪਤ ਕਰਨ ਲਈ। ਜਵਾਬ ਆਉਂਦੇ ਹੀ ਅੱਪਡੇਟ ਪ੍ਰਾਪਤ ਕਰਨ ਲਈ,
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

ਹਰ ਏਜੰਟ ਰਨ ਵਿੱਚ ਪੈਰਾਮੀਟਰਾਂ ਨੂੰ ਆਪਣੀ ਲੋੜ ਮੁਤਾਬਕ ਬਦਲਣ ਦੇ ਵਿਕਲਪ ਵੀ ਹੋ ਸਕਦੇ ਹਨ, ਜਿਵੇਂ ਕਿ `max_tokens` ਏਜੰਟ ਵੱਲੋਂ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ, `tools` ਉਹ ਏਜੰਟ ਕਿਹੜੇ ਟੂਲ ਕਾਲ ਕਰ ਸਕਦਾ ਹੈ, ਅਤੇ ਇੱਥੋਂ ਤੱਕ ਕਿ `model` ਏਜੰਟ ਲਈ ਵਰਤਿਆ ਮਾਡਲ ਵੀ।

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

ਵਰਤੋ `agent.create_session()` ਅਤੇ ਹਰ ਰਨ ਲਈ ਉਹੀ ਸੈਸ਼ਨ ਦਿਓ ਤਾਂ ਜੋ
ਵਾਰੀ-ਵਾਰੀ ਗੱਲਬਾਤ ਦੀ ਸਥਿਤੀ ਬਣੀ ਰਹੇ। ਬਿਨਾਂ ਸੈਸ਼ਨ ਵਾਲਾ ਰਨ ਸੰਦਰਭ ਸਾਂਝਾ ਨਹੀਂ ਕਰਦਾ
ਅਗਲੇ ਰਨ ਨਾਲ।

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

ਫਿਰ ਤੁਸੀਂ ਸੈਸ਼ਨ ਨੂੰ ਲੜੀਬੱਧ ਕਰਕੇ ਬਾਅਦ ਵਿੱਚ ਵਰਤੋਂ ਲਈ ਸੰਭਾਲ ਸਕਦੇ ਹੋ:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**ਏਜੰਟ ਮਿਡਲਵੇਅਰ**

ਏਜੰਟ ਵਰਤੋਂਕਾਰਾਂ ਦੇ ਕੰਮ ਪੂਰੇ ਕਰਨ ਲਈ ਟੂਲਾਂ ਅਤੇ LLM ਨਾਲ ਸੰਪਰਕ ਕਰਦੇ ਹਨ। ਕੁਝ ਹਾਲਾਤਾਂ ਵਿੱਚ, ਅਸੀਂ ਇਹਨਾਂ ਪਰਸਪਰ ਕਿਰਿਆਵਾਂ ਦੇ ਵਿਚਕਾਰ ਕਾਰਵਾਈ ਕਰਨੀ ਜਾਂ ਉਹਨਾਂ ਦਾ ਰਿਕਾਰਡ ਰੱਖਣਾ ਚਾਹੁੰਦੇ ਹਾਂ। ਏਜੰਟ ਮਿਡਲਵੇਅਰ ਇਹ ਕੰਮ ਇਹਨਾਂ ਤਰੀਕਿਆਂ ਨਾਲ ਕਰਨ ਦਿੰਦਾ ਹੈ:

*ਫੰਕਸ਼ਨ ਮਿਡਲਵੇਅਰ*

ਇਹ ਮਿਡਲਵੇਅਰ ਏਜੰਟ ਅਤੇ ਉਸ ਵੱਲੋਂ ਕਾਲ ਕੀਤੇ ਜਾਣ ਵਾਲੇ ਫੰਕਸ਼ਨ/ਟੂਲ ਦੇ ਵਿਚਕਾਰ ਕੋਈ ਕਾਰਵਾਈ ਕਰਨ ਦਿੰਦਾ ਹੈ। ਉਦਾਹਰਨ ਲਈ, ਜਦੋਂ ਤੁਸੀਂ ਫੰਕਸ਼ਨ ਕਾਲ ਦਾ ਲੌਗ ਰੱਖਣਾ ਚਾਹੋ ਤਾਂ ਇਹ ਵਰਤਿਆ ਜਾ ਸਕਦਾ ਹੈ।

ਹੇਠਾਂ ਦਿੱਤੇ ਕੋਡ ਵਿੱਚ `next` ਤੈਅ ਕਰਦਾ ਹੈ ਕਿ ਅਗਲਾ ਮਿਡਲਵੇਅਰ ਕਾਲ ਕਰਨਾ ਹੈ ਜਾਂ ਅਸਲ ਫੰਕਸ਼ਨ।

```python
async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[FunctionInvocationContext], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next(context)

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

*ਚੈਟ ਮਿਡਲਵੇਅਰ*

ਇਹ ਮਿਡਲਵੇਅਰ ਏਜੰਟ ਅਤੇ LLM ਨੂੰ ਭੇਜੀਆਂ ਜਾਣ ਵਾਲੀਆਂ ਬੇਨਤੀਆਂ ਦੇ ਵਿਚਕਾਰ ਕਾਰਵਾਈ ਕਰਨ ਜਾਂ ਲੌਗ ਰੱਖਣ ਦਿੰਦਾ ਹੈ।

ਇਸ ਵਿੱਚ ਅਹਿਮ ਜਾਣਕਾਰੀ ਹੁੰਦੀ ਹੈ, ਜਿਵੇਂ ਕਿ `messages` ਜੋ AI ਸੇਵਾ ਨੂੰ ਭੇਜੀਆਂ ਜਾ ਰਹੀਆਂ ਹਨ।

```python
async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[ChatContext], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next(context)

    # Post-processing: Log after AI response
    print("[Chat] AI response received")

```

**ਏਜੰਟ ਮੈਮੋਰੀ**

ਵਿੱਚ [ਏਜੰਟ ਮੈਮੋਰੀ ਪਾਠ](../13-agent-memory/README.md), ਤੁਸੀਂ ਵੇਖਿਆ ਕਿ ਮੈਮੋਰੀ ਕਿਉਂ ਮਹੱਤਵਪੂਰਨ ਹੈ:
ਇਹ ਏਜੰਟ ਨੂੰ ਤੁਹਾਡੀਆਂ ਦੱਸੀਆਂ ਗੱਲਾਂ ਯਾਦ ਰੱਖਣ ਦਿੰਦੀ ਹੈ, ਤਾਂ ਜੋ ਤੁਹਾਨੂੰ ਉਹੀ ਗੱਲ ਮੁੜ ਨਾ ਦੱਸਣੀ ਪਵੇ।
Microsoft Agent Framework ਮੈਮੋਰੀ ਲਈ ਤਿੰਨ ਬੁਨਿਆਦੀ ਹਿੱਸੇ ਦਿੰਦਾ ਹੈ ਅਤੇ ਹਰ ਇੱਕ
ਪਿਛਲੇ ਹਿੱਸੇ ਉੱਤੇ ਆਧਾਰਿਤ ਹੈ। ਤੁਹਾਨੂੰ ਤਿੰਨੇ ਇੱਕੋ ਵਾਰ ਵਰਤਣ ਦੀ ਲੋੜ ਨਹੀਂ। ਸੈਸ਼ਨਾਂ ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ ਅਤੇ
ਜਦੋਂ ਤੁਹਾਡੇ ਏਜੰਟ ਨੂੰ ਲੋੜ ਹੋਵੇ ਤਾਂ ਬਾਕੀ ਜੋੜੋ।

*ਸੈਸ਼ਨਾਂ ਨਾਲ ਛੋਟੀ ਮਿਆਦ ਦੀ ਮੈਮੋਰੀ*

ਇੱਕ **ਸੈਸ਼ਨ** ਇੱਕ ਗੱਲਬਾਤ ਦਾ ਇਤਿਹਾਸ ਸੰਭਾਲਦਾ ਹੈ। ਇਸਨੂੰ ਉਸ ਨੋਟਪੈਡ ਵਾਂਗ ਸਮਝੋ ਜਿਸਨੂੰ ਏਜੰਟ
ਗੱਲਬਾਤ ਦੌਰਾਨ ਆਪਣੇ ਕੋਲ ਰੱਖਦਾ ਹੈ। ਤੁਸੀਂ ਉੱਪਰ ਏਜੰਟ ਸੈਸ਼ਨ ਭਾਗ ਵਿੱਚ ਸੈਸ਼ਨਾਂ ਬਾਰੇ ਜਾਣਿਆ ਸੀ:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

ਇਸ ਲਈ ਕੁਝ ਵਾਧੂ ਸੈੱਟਅੱਪ ਕਰਨ ਦੀ ਲੋੜ ਨਹੀਂ। Agent Framework ਸੈਸ਼ਨ ਵਿੱਚ ਸੁਨੇਹੇ
ਤੁਹਾਡੇ ਲਈ ਸੰਭਾਲਦਾ ਹੈ, ਇੱਕ ਅੰਦਰੂਨੀ **ਇਤਿਹਾਸ ਪ੍ਰਦਾਤਾ** (ਵਰਤ ਕੇ—ਇੱਕ ਅਜਿਹਾ ਹਿੱਸਾ ਜੋ ਸੁਨੇਹੇ ਲੋਡ ਅਤੇ ਸੰਭਾਲਦਾ ਹੈ)
ਜਿਸਨੂੰ ਕਹਿੰਦੇ ਹਨ `InMemoryHistoryProvider`. ਇਹ ਨੋਟਪੈਡ ਸਿਰਫ਼ ਉਦੋਂ ਤੱਕ ਰਹਿੰਦਾ ਹੈ ਜਦੋਂ ਤੱਕ ਤੁਹਾਡਾ ਪ੍ਰੋਗਰਾਮ ਚੱਲਦਾ ਹੈ।

*ਗੱਲਬਾਤ ਨੂੰ ਬਾਅਦ ਲਈ ਸੰਭਾਲਣਾ*

ਐਪ ਮੁੜ ਸ਼ੁਰੂ ਹੋਣ ਤੋਂ ਬਾਅਦ ਗੱਲਬਾਤ ਜਾਰੀ ਰੱਖਣ ਲਈ, ਸੈਸ਼ਨ ਸੰਭਾਲੋ ਅਤੇ ਇਸਨੂੰ ਮੁੜ ਲੋਡ ਕਰੋ।
`to_dict()` ਸੈਸ਼ਨ ਨੂੰ, ਇਸਦੇ ਇਤਿਹਾਸ ਸਮੇਤ, ਸਾਦੇ ਡੇਟਾ ਵਿੱਚ ਬਦਲਦਾ ਹੈ ਜਿਸਨੂੰ ਤੁਸੀਂ JSON ਵਜੋਂ ਸੰਭਾਲ ਸਕਦੇ ਹੋ:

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

ਏਜੰਟ “Lisbon” ਦਾ ਜਵਾਬ ਦੇ ਸਕਦਾ ਹੈ ਕਿਉਂਕਿ ਬਹਾਲ ਕੀਤੇ ਸੈਸ਼ਨ ਵਿੱਚ ਪਹਿਲਾਂ ਦੇ
ਸੁਨੇਹੇ ਹਾਲੇ ਵੀ ਮੌਜੂਦ ਹਨ। ਅਸਲ ਐਪ ਆਮ ਤੌਰ ’ਤੇ ਹਰ ਵਰਤੋਂਕਾਰ ਲਈ ਸੰਭਾਲਿਆ ਸੈਸ਼ਨ ਸਥਾਨਕ
ਫ਼ਾਈਲ ਦੀ ਬਜਾਏ ਡੇਟਾਬੇਸ ਵਿੱਚ ਰੱਖੇਗੀ।

*ਸੰਦਰਭ ਪ੍ਰਦਾਤਾਵਾਂ ਨਾਲ ਲੰਬੀ ਮਿਆਦ ਦੀ ਮੈਮੋਰੀ*

ਕਈ ਵਾਰ ਏਜੰਟ ਨੂੰ ਕਿਸੇ ਤੱਥ ਨੂੰ ਕਈ *ਵੱਖ-ਵੱਖ* ਗੱਲਬਾਤਾਂ ਦੌਰਾਨ ਯਾਦ ਰੱਖਣਾ ਚਾਹੀਦਾ ਹੈ, ਜਿਵੇਂ ਕਿਸੇ
ਯਾਤਰੀ ਦੀ ਪਸੰਦੀਦਾ ਸੀਟ। ਇੱਕ **ਸੰਦਰਭ ਪ੍ਰਦਾਤਾ** ਇਹ ਕੰਮ ਕਰਦਾ ਹੈ। ਇਹ ਇੱਕ ਛੋਟੀ ਜਿਹੀ ਕਲਾਸ ਹੈ ਜਿਸ ਵਿੱਚ
ਦੋ ਹੁੱਕ ਹਨ, ਜਿਨ੍ਹਾਂ ਨੂੰ Agent Framework ਹਰ ਰਨ ਉੱਤੇ ਕਾਲ ਕਰਦਾ ਹੈ:

• **`before_run`**: ਮਾਡਲ ਨੂੰ ਕਾਲ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਚੱਲਦਾ ਹੈ। ਇਸਦੀ ਵਰਤੋਂ ਏਜੰਟ ਨੂੰ ਯਾਦ ਕਰਵਾਉਣ ਲਈ ਕਰੋ, ਜਿਵੇਂ “ਇਹ ਯਾਤਰੀ ਖਿੜਕੀ ਕੋਲ ਵਾਲੀ ਸੀਟ ਪਸੰਦ ਕਰਦਾ ਹੈ।”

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

ਇਸਦੀ ਵਰਤੋਂ ਕਰਨ ਲਈ, ਪ੍ਰਦਾਤਾ ਨੂੰ ਦਿਓ `as_agent()` ਉਸੇ `client` ਨਾਲ, ਜਿਸਨੂੰ ਤੁਸੀਂ ਇਸ ਪਾਠ ਦੇ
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

ਦੂਜਾ ਰਨ ਨਵੇਂ ਸੈਸ਼ਨ ਨਾਲ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ, ਇਸ ਲਈ ਇਹ ਪਹਿਲੀ ਗੱਲਬਾਤ ਨਹੀਂ ਵੇਖ ਸਕਦਾ।
ਫਿਰ ਵੀ ਏਜੰਟ ਖਿੜਕੀ ਕੋਲ ਵਾਲੀ ਸੀਟ ਸੁਝਾਉਂਦਾ ਹੈ, ਕਿਉਂਕਿ `before_run` ਨੇ ਸੰਭਾਲੀ ਹੋਈ ਪਸੰਦ
ਆਪਣੀਆਂ ਹਦਾਇਤਾਂ ਵਿੱਚ ਜੋੜ ਦਿੱਤੀ। ਸੈਸ਼ਨ ਪਹਿਲਾਂ ਵਾਂਗ ਹੀ ਕੰਮ ਕਰਦੇ ਰਹਿੰਦੇ ਹਨ: ਜਦੋਂ ਤੱਕ ਤੁਸੀਂ ਆਪਣਾ ਪ੍ਰਦਾਤਾ ਨਹੀਂ ਦਿੰਦੇ, Agent Framework ਆਪਣੇ ਆਪ
ਅੰਦਰੂਨੀ ਇਤਿਹਾਸ ਪ੍ਰਦਾਤਾ ਜੋੜਦਾ ਹੈ।

ਇਸ ਉਦਾਹਰਨ ਵਿੱਚ ਹਰ ਵਰਤੋਂਕਾਰ ਦੀਆਂ ਪਸੰਦਾਂ ਮੈਮੋਰੀ ਵਿੱਚ ਰੱਖੀਆਂ ਜਾਂਦੀਆਂ ਹਨ, ਜੋ ਸਿੱਖਣ ਲਈ ਠੀਕ ਹੈ।
ਅਸਲ ਐਪ ਵਿੱਚ, ਤੁਸੀਂ ਉਹਨਾਂ ਨੂੰ ਡੇਟਾਬੇਸ ਵਿੱਚ ਹਰ ਵਰਤੋਂਕਾਰ ਲਈ ਵੱਖਰੇ ਤੌਰ ’ਤੇ ਸੰਭਾਲੋਗੇ। ਤਿਆਰ-ਵਰਤੋਂ ਮੈਮੋਰੀ ਸੇਵਾਵਾਂ ਵੀ
ਇਸੇ ਤਰ੍ਹਾਂ ਜੁੜਦੀਆਂ ਹਨ। ਉਦਾਹਰਨ ਲਈ, ਚੋਣਵਾਂ `agent-framework-mem0` ਪੈਕੇਜ (ਜੋ ਲਿਖਣ ਦੇ ਸਮੇਂ
ਪ੍ਰੀ-ਰਿਲੀਜ਼ ਸੀ,) ਇਹ ਪ੍ਰਦਾਨ ਕਰਦਾ ਹੈ `Mem0ContextProvider`, ਜੋ ਮੈਮੋਰੀਆਂ ਨੂੰ ਇਸ ਵਿੱਚ ਸੰਭਾਲਦਾ ਹੈ
[Mem0](../13-agent-memory/README.md#mem0).

**ਏਜੰਟ ਨਿਰੀਖਣਯੋਗਤਾ**

ਭਰੋਸੇਯੋਗ ਅਤੇ ਸੰਭਾਲਣ-ਯੋਗ ਏਜੰਟਿਕ ਸਿਸਟਮ ਬਣਾਉਣ ਲਈ ਨਿਰੀਖਣਯੋਗਤਾ ਮਹੱਤਵਪੂਰਨ ਹੈ। MAF ਬਿਹਤਰ ਨਿਰੀਖਣਯੋਗਤਾ ਲਈ ਟ੍ਰੇਸਿੰਗ ਅਤੇ ਮੀਟਰ ਪ੍ਰਦਾਨ ਕਰਨ ਵਾਸਤੇ OpenTelemetry ਨਾਲ ਏਕੀਕ੍ਰਿਤ ਹੁੰਦਾ ਹੈ।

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

### ਵਰਕਫਲੋ

MAF ਵਿੱਚ ਕੰਮ ਪੂਰਾ ਕਰਨ ਲਈ ਪਹਿਲਾਂ ਤੋਂ ਪਰਿਭਾਸ਼ਿਤ ਕਦਮਾਂ ਵਾਲੇ ਵਰਕਫਲੋ ਹਨ ਅਤੇ ਉਹਨਾਂ ਕਦਮਾਂ ਵਿੱਚ AI ਏਜੰਟ ਹਿੱਸਿਆਂ ਵਜੋਂ ਸ਼ਾਮਲ ਹੁੰਦੇ ਹਨ।

ਵਰਕਫਲੋ ਵੱਖ-ਵੱਖ ਹਿੱਸਿਆਂ ਤੋਂ ਬਣਦੇ ਹਨ, ਜੋ ਕੰਟਰੋਲ ਫ਼ਲੋ ਨੂੰ ਬਿਹਤਰ ਢੰਗ ਨਾਲ ਸੰਭਾਲਣ ਦਿੰਦੇ ਹਨ। ਵਰਕਫਲੋ ਇਹ ਵੀ ਸੰਭਵ ਬਣਾਉਂਦੇ ਹਨ **ਬਹੁ-ਏਜੰਟ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ** ਅਤੇ **ਚੈੱਕਪੁਆਇੰਟਿੰਗ** ਵਰਕਫਲੋ ਦੀਆਂ ਸਥਿਤੀਆਂ ਸੰਭਾਲਣ ਲਈ।

ਵਰਕਫਲੋ ਦੇ ਮੁੱਖ ਹਿੱਸੇ ਹਨ:

**ਐਗਜ਼ਿਕਿਊਟਰ**

ਐਗਜ਼ਿਕਿਊਟਰ ਇਨਪੁੱਟ ਸੁਨੇਹੇ ਪ੍ਰਾਪਤ ਕਰਦੇ ਹਨ, ਆਪਣੇ ਨਿਰਧਾਰਤ ਕੰਮ ਕਰਦੇ ਹਨ ਅਤੇ ਫਿਰ ਆਉਟਪੁੱਟ ਸੁਨੇਹਾ ਤਿਆਰ ਕਰਦੇ ਹਨ। ਇਸ ਨਾਲ ਵੱਡਾ ਕੰਮ ਪੂਰਾ ਕਰਨ ਵੱਲ ਵਰਕਫਲੋ ਅੱਗੇ ਵਧਦਾ ਹੈ। ਐਗਜ਼ਿਕਿਊਟਰ AI ਏਜੰਟ ਜਾਂ ਕਸਟਮ ਲਾਜਿਕ ਹੋ ਸਕਦੇ ਹਨ।

**ਐਜ**

ਵਰਕਫਲੋ ਵਿੱਚ ਸੁਨੇਹਿਆਂ ਦਾ ਪ੍ਰਵਾਹ ਪਰਿਭਾਸ਼ਿਤ ਕਰਨ ਲਈ ਐਜ ਵਰਤੇ ਜਾਂਦੇ ਹਨ। ਇਹ ਹੋ ਸਕਦੇ ਹਨ:

*ਸਿੱਧੇ ਐਜ* - ਐਗਜ਼ਿਕਿਊਟਰਾਂ ਵਿਚਕਾਰ ਸਧਾਰਣ, ਇੱਕ-ਤੋਂ-ਇੱਕ ਕਨੈਕਸ਼ਨ:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*ਸ਼ਰਤੀ ਐਜ* - ਕਿਸੇ ਖ਼ਾਸ ਸ਼ਰਤ ਦੇ ਪੂਰਾ ਹੋਣ ਤੋਂ ਬਾਅਦ ਸਰਗਰਮ ਹੁੰਦੇ ਹਨ। ਉਦਾਹਰਨ ਲਈ, ਜਦੋਂ ਹੋਟਲ ਦੇ ਕਮਰੇ ਉਪਲਬਧ ਨਾ ਹੋਣ, ਤਾਂ ਇੱਕ ਐਗਜ਼ਿਕਿਊਟਰ ਹੋਰ ਵਿਕਲਪ ਸੁਝਾ ਸਕਦਾ ਹੈ।

*ਸਵਿੱਚ-ਕੇਸ ਐਜ* - ਨਿਰਧਾਰਤ ਸ਼ਰਤਾਂ ਦੇ ਆਧਾਰ ’ਤੇ ਸੁਨੇਹਿਆਂ ਨੂੰ ਵੱਖ-ਵੱਖ ਐਗਜ਼ਿਕਿਊਟਰਾਂ ਵੱਲ ਭੇਜਦੇ ਹਨ। ਉਦਾਹਰਨ ਲਈ, ਜੇ ਯਾਤਰਾ ਕਰਨ ਵਾਲੇ ਗਾਹਕ ਕੋਲ ਤਰਜੀਹੀ ਪਹੁੰਚ ਹੈ, ਤਾਂ ਉਸਦੇ ਕੰਮ ਕਿਸੇ ਹੋਰ ਵਰਕਫਲੋ ਰਾਹੀਂ ਸੰਭਾਲੇ ਜਾਣਗੇ।

*ਫੈਨ-ਆਉਟ ਐਜ* - ਇੱਕ ਸੁਨੇਹਾ ਕਈ ਟੀਚਿਆਂ ਨੂੰ ਭੇਜਦੇ ਹਨ।

*ਫੈਨ-ਇਨ ਐਜ* - ਵੱਖ-ਵੱਖ ਐਗਜ਼ਿਕਿਊਟਰਾਂ ਤੋਂ ਕਈ ਸੁਨੇਹੇ ਇਕੱਠੇ ਕਰਕੇ ਇੱਕ ਟੀਚੇ ਨੂੰ ਭੇਜਦੇ ਹਨ।

**ਇਵੈਂਟ**

ਵਰਕਫਲੋ ਦੀ ਬਿਹਤਰ ਨਿਰੀਖਣਯੋਗਤਾ ਲਈ, MAF ਵਿੱਚ ਚਲਾਉਣ ਦੌਰਾਨ ਵਰਤਣ ਲਈ ਅੰਦਰੂਨੀ ਇਵੈਂਟ ਸ਼ਾਮਲ ਹਨ, ਜਿਵੇਂ:

- `WorkflowStartedEvent`  - ਵਰਕਫਲੋ ਚੱਲਣਾ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ
- `WorkflowOutputEvent` - ਵਰਕਫਲੋ ਆਉਟਪੁੱਟ ਦਿੰਦਾ ਹੈ
- `WorkflowErrorEvent` - ਵਰਕਫਲੋ ਵਿੱਚ ਗਲਤੀ ਆਉਂਦੀ ਹੈ
- `ExecutorInvokeEvent`  - ਐਗਜ਼ਿਕਿਊਟਰ ਪ੍ਰਕਿਰਿਆ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ
- `ExecutorCompleteEvent`  - ਐਗਜ਼ਿਕਿਊਟਰ ਪ੍ਰਕਿਰਿਆ ਪੂਰੀ ਕਰਦਾ ਹੈ
- `RequestInfoEvent` - ਬੇਨਤੀ ਜਾਰੀ ਕੀਤੀ ਜਾਂਦੀ ਹੈ

## ਉੱਨਤ MAF ਪੈਟਰਨ

ਉੱਪਰਲੇ ਭਾਗਾਂ ਵਿੱਚ Microsoft Agent Framework ਦੇ ਮੁੱਖ ਸੰਕਲਪ ਦੱਸੇ ਗਏ ਹਨ। ਜਿਵੇਂ-ਜਿਵੇਂ ਤੁਸੀਂ ਹੋਰ ਗੁੰਝਲਦਾਰ ਏਜੰਟ ਬਣਾਉਂਦੇ ਹੋ, ਇੱਥੇ ਕੁਝ ਉੱਨਤ ਪੈਟਰਨ ਹਨ ਜਿਨ੍ਹਾਂ ਉੱਤੇ ਵਿਚਾਰ ਕਰਨਾ ਚਾਹੀਦਾ ਹੈ:

- **ਮਿਡਲਵੇਅਰ ਸੰਯੋਜਨ**: ਕਈ ਮਿਡਲਵੇਅਰ ਹੈਂਡਲਰਾਂ ਨੂੰ ਲੜੀਵਾਰ ਜੋੜੋ (ਲੌਗਿੰਗ, ਪ੍ਰਮਾਣੀਕਰਨ, ਦਰ-ਸੀਮਾ ਨਿਯੰਤਰਣ) ਏਜੰਟ ਦੇ ਵਿਹਾਰ ਉੱਤੇ ਬਾਰੀਕੀ ਨਾਲ ਨਿਯੰਤਰਣ ਲਈ ਫੰਕਸ਼ਨ ਅਤੇ ਚੈਟ ਮਿਡਲਵੇਅਰ ਵਰਤ ਕੇ।
- **ਵਰਕਫਲੋ ਚੈੱਕਪੁਆਇੰਟਿੰਗ**: ਲੰਬੇ ਸਮੇਂ ਤੱਕ ਚੱਲਣ ਵਾਲੀਆਂ ਏਜੰਟ ਪ੍ਰਕਿਰਿਆਵਾਂ ਸੰਭਾਲਣ ਅਤੇ ਮੁੜ ਸ਼ੁਰੂ ਕਰਨ ਲਈ ਵਰਕਫਲੋ ਇਵੈਂਟ ਅਤੇ ਲੜੀਬੱਧਤਾ ਵਰਤੋ।
- **ਗਤੀਸ਼ੀਲ ਟੂਲ ਚੋਣ**: ਹਰ ਪੁੱਛਗਿੱਛ ਲਈ ਸਿਰਫ਼ ਸੰਬੰਧਿਤ ਟੂਲ ਪੇਸ਼ ਕਰਨ ਵਾਸਤੇ, ਟੂਲ ਵੇਰਵਿਆਂ ਉੱਤੇ RAG ਨੂੰ MAF ਦੀ ਟੂਲ ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਨਾਲ ਜੋੜੋ।
- **ਬਹੁ-ਏਜੰਟ ਹਵਾਲਗੀ**: ਵਿਸ਼ੇਸ਼ਗਿਆ ਏਜੰਟਾਂ ਵਿਚਕਾਰ ਕੰਮ ਦੀ ਹਵਾਲਗੀ ਆਰਕੇਸਟ੍ਰੇਟ ਕਰਨ ਲਈ ਵਰਕਫਲੋ ਐਜ ਅਤੇ ਸ਼ਰਤੀ ਰੂਟਿੰਗ ਵਰਤੋ।

## LangChain ਦੀ ਹੋਸਟਿੰਗ / Microsoft Foundry ਉੱਤੇ LangGraph ਏਜੰਟ

Microsoft Agent Framework ਹੈ **ਫ੍ਰੇਮਵਰਕਾਂ ਵਿਚਕਾਰ ਅੰਤਰ-ਕਾਰਜਯੋਗ** — ਤੁਸੀਂ MAF ਨਾਲ ਲਿਖੇ ਏਜੰਟਾਂ ਤੱਕ ਸੀਮਿਤ ਨਹੀਂ ਹੋ। ਜੇ ਤੁਹਾਡੇ ਕੋਲ ਪਹਿਲਾਂ ਹੀ ਇਸ ਨਾਲ ਬਣਾਇਆ ਏਜੰਟ ਹੈ **LangChain** ਜਾਂ **LangGraph**, ਤਾਂ ਤੁਸੀਂ ਇਸਨੂੰ ਇੱਕ **Microsoft Foundry ਹੋਸਟਡ ਏਜੰਟ** ਵਜੋਂ ਚਲਾ ਸਕਦੇ ਹੋ, ਤਾਂ ਜੋ Foundry ਤੁਹਾਡੇ ਲਈ ਰਨਟਾਈਮ, ਸੈਸ਼ਨਾਂ, ਸਕੇਲਿੰਗ, ਪਛਾਣ ਅਤੇ ਪ੍ਰੋਟੋਕੋਲ ਐਂਡਪੌਇੰਟਾਂ ਦਾ ਪ੍ਰਬੰਧ ਕਰੇ, ਜਦਕਿ ਤੁਹਾਡਾ ਏਜੰਟ ਲੌਜਿਕ LangGraph ਵਿੱਚ ਹੀ ਰਹੇ।

ਇਹ ਇਸ `langchain_azure_ai.agents.hosting` ਪੈਕੇਜ ਨਾਲ ਕੀਤਾ ਜਾਂਦਾ ਹੈ, ਜੋ Foundry ਹੋਸਟਡ ਏਜੰਟਾਂ ਵੱਲੋਂ ਵਰਤੇ ਜਾਂਦੇ ਉਹੀ ਪ੍ਰੋਟੋਕੋਲਾਂ ਉੱਤੇ ਕੰਪਾਇਲ ਕੀਤਾ LangGraph ਗ੍ਰਾਫ ਉਪਲਬਧ ਕਰਵਾਉਂਦਾ ਹੈ।

**1. ਹੋਸਟਿੰਗ ਐਕਸਟਰਾ ਇੰਸਟਾਲ ਕਰੋ:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

ਇਹ `hosting` ਐਕਸਟਰਾ Foundry ਪ੍ਰੋਟੋਕੋਲ ਲਾਇਬ੍ਰੇਰੀਆਂ ਇੰਸਟਾਲ ਕਰਦੀ ਹੈ: `azure-ai-agentserver-responses` (OpenAI-ਅਨੁਕੂਲ `/responses` ਐਂਡਪੌਇੰਟ) ਅਤੇ `azure-ai-agentserver-invocations` (ਆਮ `/invocations` ਐਂਡਪੌਇੰਟ).

**2. ਹੋਸਟਿੰਗ ਪ੍ਰੋਟੋਕੋਲ ਚੁਣੋ:**

| ਪ੍ਰੋਟੋਕੋਲ | ਹੋਸਟ ਕਲਾਸ | ਐਂਡਪੌਇੰਟ | ਇਸ ਵੇਲੇ ਵਰਤੋ |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | ਤੁਹਾਨੂੰ OpenAI-ਅਨੁਕੂਲ ਚੈਟ, ਸਟ੍ਰੀਮਿੰਗ, ਜਵਾਬਾਂ ਦਾ ਇਤਿਹਾਸ ਅਤੇ ਗੱਲਬਾਤ ਦੀ ਥ੍ਰੈਡਿੰਗ ਚਾਹੀਦੀ ਹੈ — ਗੱਲਬਾਤੀ ਏਜੰਟਾਂ ਲਈ ਸਿਫ਼ਾਰਸ਼ੀ ਡਿਫ਼ਾਲਟ। |
| **Invocations** | `InvocationsHostServer` | `/invocations` | ਤੁਹਾਨੂੰ ਕਸਟਮ JSON ਬਣਤਰ, ਵੈਬਹੁੱਕ-ਸ਼ੈਲੀ ਐਂਡਪੌਇੰਟ ਜਾਂ ਗੈਰ-ਗੱਲਬਾਤੀ ਪ੍ਰੋਸੈਸਿੰਗ ਦੀ ਲੋੜ ਹੈ। |

ਕਿਉਂਕਿ **Foundry ਵਿੱਚ ਏਜੰਟ-ਸ਼ੈਲੀ ਵਿਕਾਸ ਲਈ Responses API ਮੁੱਖ API ਹੈ**, ਇਸ ਲਈ ਸ਼ੁਰੂਆਤ ਕਰੋ `ResponsesHostServer` ਜ਼ਿਆਦਾਤਰ ਏਜੰਟਾਂ ਲਈ।

**3. ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਕੌਂਫਿਗਰ ਕਰੋ** (`az login` ਪਹਿਲਾਂ, ਤਾਂ ਜੋ `DefaultAzureCredential` ਪ੍ਰਮਾਣੀਕਰਨ ਕਰ ਸਕੇ):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

ਜਦੋਂ ਏਜੰਟ ਬਾਅਦ ਵਿੱਚ Foundry ਵਿੱਚ ਹੋਸਟਡ ਏਜੰਟ ਵਜੋਂ ਚੱਲਦਾ ਹੈ, ਤਾਂ ਪਲੇਟਫਾਰਮ ਇਸਨੂੰ `FOUNDRY_PROJECT_ENDPOINT` ਆਪਣੇ ਆਪ ਇੰਜੈਕਟ ਕਰਦਾ ਹੈ।

**4. Responses ਪ੍ਰੋਟੋਕੋਲ ਰਾਹੀਂ LangGraph ਏਜੰਟ ਉਪਲਬਧ ਕਰਵਾਓ:**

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

ਇਸਨੂੰ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਚਲਾਓ `python main.py`, ਫਿਰ ਨੂੰ Responses ਬੇਨਤੀ ਭੇਜੋ `http://localhost:8088/responses`.

**ਮੁੱਖ ਵਿਹਾਰ:**

- **ਗੱਲਬਾਤਾਂ**: ਕਲਾਇੰਟ ਇਹ ਪਾਸ ਕਰਕੇ ਗੱਲਬਾਤ ਜਾਰੀ ਰੱਖਦੇ ਹਨ `previous_response_id` ਜਾਂ ਇੱਕ `conversation` ID। ਜੇ ਤੁਹਾਡਾ ਗ੍ਰਾਫ LangGraph ਚੈੱਕਪੌਇੰਟਰ ਨਾਲ ਕੰਪਾਇਲ ਕੀਤਾ ਗਿਆ ਹੈ, ਤਾਂ Foundry ਗੱਲਬਾਤ ਦੀ ਸਥਿਤੀ ਨੂੰ ਚੈੱਕਪੌਇੰਟ ਨਾਲ ਜੋੜਦਾ ਹੈ (ਉਤਪਾਦਨ ਵਿੱਚ ਟਿਕਾਊ ਚੈੱਕਪੌਇੰਟਰ ਵਰਤੋ; `MemorySaver` ਸਥਾਨਕ ਟੈਸਟਿੰਗ ਲਈ ਠੀਕ ਹੈ).
- **ਮਨੁੱਖ-ਦੀ-ਲੂਪ ਵਿੱਚ ਭਾਗੀਦਾਰੀ**: ਜੇ ਤੁਹਾਡਾ ਗ੍ਰਾਫ LangGraph ਵਰਤਦਾ ਹੈ `interrupt()`, `ResponsesHostServer` ਲੰਬਿਤ ਇੰਟਰੱਪਟ ਨੂੰ Responses `function_call` / `mcp_approval_request` ਆਈਟਮ ਵਜੋਂ ਦਿਖਾਉਂਦਾ ਹੈ, ਅਤੇ ਕਲਾਇੰਟ ਮੇਲ ਖਾਂਦਾ ਪਾਸ ਕਰਕੇ ਮੁੜ ਸ਼ੁਰੂ ਕਰਦੇ ਹਨ `function_call_output` / `mcp_approval_response`.
- **Foundry ਵਿੱਚ ਡਿਪਲੌਇ ਕਰੋ**: ਇਹ ਸਥਾਨਕ `ResponsesHostServer` ਉਦਾਹਰਨ ਆਪਣੇ ਆਪ ਵਿੱਚ Foundry ਡਿਪਲੌਇਮੈਂਟ ਟੈਂਪਲੇਟ ਨਹੀਂ ਹੈ। ਅਸਲ ਡਿਪਲੌਇਮੈਂਟ ਲਈ, ਮੌਜੂਦਾ [ਹੋਸਟਡ-ਏਜੰਟ ਦੀ ਤੁਰੰਤ ਸ਼ੁਰੂਆਤੀ ਗਾਈਡ](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)ਚੁਣੋ, ਇਸਦਾ LangChain/LangGraph ਮਾਰਗ ਚੁਣੋ ਅਤੇ ਸੰਭਾਲੇ ਹੋਏ [Foundry ਹੋਸਟਡ-ਏਜੰਟ ਨਮੂਨੇ](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)ਦੀ ਵਰਤੋਂ ਕਰੋ। ਡਿਪਲੌਇਮੈਂਟ ਲਈ **Foundry Project Manager** ਭੂਮਿਕਾ ਅਤੇ ਪ੍ਰੋਜੈਕਟ ਦੀਆਂ ਵਾਧੂ ਪੂਰਵ-ਸ਼ਰਤਾਂ ਲੋੜੀਂਦੀਆਂ ਹਨ; ਸਰੋਤਾਂ ਦੀ ਵਿਵਸਥਾ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਟੈਂਪਲੇਟ ਦੀ ਸਮੀਖਿਆ ਕਰੋ।

ਇਸ ਉਦਾਹਰਨ ਦਾ ਚਲਾਉਣਯੋਗ ਸਥਾਨਕ ਰੂਪ ਇੱਥੇ ਮੌਜੂਦ ਹੈ [ਕੋਡ-ਨਮੂਨੇ/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py)। Invocations ਪ੍ਰੋਟੋਕੋਲ, ਕਸਟਮ ਬੇਨਤੀ ਸਕੀਮਾਵਾਂ ਅਤੇ ਸਮੱਸਿਆ-ਨਿਵਾਰਣ ਸਮੇਤ LangGraph ਹੋਸਟਿੰਗ ਦੀ ਪੂਰੀ ਜਾਣਕਾਰੀ ਲਈ ਵੇਖੋ [LangGraph ਏਜੰਟਾਂ ਨੂੰ Foundry ਹੋਸਟਡ ਏਜੰਟਾਂ ਵਜੋਂ ਹੋਸਟ ਕਰੋ](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## ਕੋਡ ਨਮੂਨੇ 

Microsoft Agent Framework ਲਈ ਕੋਡ ਨਮੂਨੇ ਇਸ ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ `xx-python-agent-framework` ਅਤੇ `xx-dotnet-agent-framework` ਫ਼ਾਈਲਾਂ ਹੇਠਾਂ ਮਿਲ ਸਕਦੇ ਹਨ।

## Microsoft Agent Framework ਬਾਰੇ ਹੋਰ ਸਵਾਲ ਹਨ?

ਸ਼ਾਮਲ ਹੋਵੋ [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ਹੋਰ ਸਿੱਖਣ ਵਾਲਿਆਂ ਨਾਲ ਮਿਲਣ, ਦਫ਼ਤਰੀ ਸਮੇਂ ਦੀਆਂ ਬੈਠਕਾਂ ਵਿੱਚ ਸ਼ਾਮਲ ਹੋਣ ਅਤੇ ਆਪਣੇ AI Agents ਬਾਰੇ ਸਵਾਲਾਂ ਦੇ ਜਵਾਬ ਲੈਣ ਲਈ।
## ਪਿਛਲਾ ਪਾਠ

[AI ਏਜੰਟਾਂ ਲਈ ਮੈਮੋਰੀ](../13-agent-memory/README.md)

## ਅਗਲਾ ਪਾਠ

[ਕੰਪਿਊਟਰ ਵਰਤੋਂ ਵਾਲੇ ਏਜੰਟ ਬਣਾਉਣਾ (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->