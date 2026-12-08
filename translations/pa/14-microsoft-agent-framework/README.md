# Microsoft Agent Framework ਦੀ ਪੜਚੋਲ

![Agent Framework](../../../translated_images/pa/lesson-14-thumbnail.90df0065b9d234ee.webp)

### ਜਾਣ-ਪਛਾਣ

ਇਸ ਪਾਠ ਵਿੱਚ ਇਹ ਵਿਸ਼ੇ ਸ਼ਾਮਲ ਹੋਣਗੇ:

- Microsoft Agent Framework ਨੂੰ ਸਮਝਣਾ: ਮੁੱਖ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਅਤੇ ਮਹੱਤਵ  
- Microsoft Agent Framework ਦੇ ਮੁੱਖ ਸੰਕਲਪਾਂ ਦੀ ਪੜਚੋਲ
- ਉੱਨਤ MAF ਪੈਟਰਨ: ਵਰਕਫਲੋ, ਮਿਡਲਵੇਅਰ ਅਤੇ ਮੈਮੋਰੀ

## ਸਿੱਖਣ ਦੇ ਟੀਚੇ

ਇਹ ਪਾਠ ਪੂਰਾ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਤੁਸੀਂ ਜਾਣੋਗੇ ਕਿ ਕਿਵੇਂ:

- Microsoft Agent Framework ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਉਤਪਾਦਨ-ਲਈ ਤਿਆਰ AI ਏਜੰਟ ਬਣਾਉਣੇ ਹਨ
- ਆਪਣੇ Agentic ਵਰਤੋਂ ਦੇ ਮਾਮਲਿਆਂ ਲਈ Microsoft Agent Framework ਦੀਆਂ ਮੁੱਖ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਲਾਗੂ ਕਰਨੀਆਂ ਹਨ
- ਵਰਕਫਲੋ, ਮਿਡਲਵੇਅਰ ਅਤੇ ਆਬਜ਼ਰਵੇਬਿਲਿਟੀ ਸਮੇਤ ਉੱਨਤ ਪੈਟਰਨ ਵਰਤਣੇ ਹਨ

## ਕੋਡ ਦੇ ਨਮੂਨੇ 

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) ਲਈ ਕੋਡ ਦੇ ਨਮੂਨੇ ਇਸ ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ `xx-python-agent-framework` ਅਤੇ `xx-dotnet-agent-framework` ਫ਼ਾਈਲਾਂ ਹੇਠ ਮਿਲ ਸਕਦੇ ਹਨ।

## Microsoft Agent Framework ਨੂੰ ਸਮਝਣਾ

![Framework Intro](../../../translated_images/pa/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) AI ਏਜੰਟ ਬਣਾਉਣ ਲਈ Microsoft ਦਾ ਇਕਸਾਰ ਫ੍ਰੇਮਵਰਕ ਹੈ। ਇਹ ਉਤਪਾਦਨ ਅਤੇ ਖੋਜ ਦੋਵਾਂ ਮਾਹੌਲਾਂ ਵਿੱਚ ਵੇਖੇ ਜਾਣ ਵਾਲੇ ਏਜੰਟਿਕ ਵਰਤੋਂ ਦੇ ਕਈ ਤਰ੍ਹਾਂ ਦੇ ਮਾਮਲਿਆਂ ਨੂੰ ਸੰਭਾਲਣ ਲਈ ਲਚਕ ਦਿੰਦਾ ਹੈ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਇਹ ਸ਼ਾਮਲ ਹਨ:

- **ਕ੍ਰਮਵਾਰ ਏਜੰਟ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ** ਉਹਨਾਂ ਹਾਲਾਤਾਂ ਵਿੱਚ ਜਿੱਥੇ ਕਦਮ-ਦਰ-ਕਦਮ ਵਰਕਫਲੋ ਲੋੜੀਂਦੇ ਹੋਣ।
- **ਸਮਕਾਲੀ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ** ਉਹਨਾਂ ਹਾਲਾਤਾਂ ਵਿੱਚ ਜਿੱਥੇ ਏਜੰਟਾਂ ਨੂੰ ਇੱਕੋ ਸਮੇਂ ਕਾਰਜ ਪੂਰੇ ਕਰਨੇ ਹੋਣ।
- **ਗਰੁੱਪ ਚੈਟ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ** ਉਹਨਾਂ ਹਾਲਾਤਾਂ ਵਿੱਚ ਜਿੱਥੇ ਏਜੰਟ ਇੱਕ ਕਾਰਜ ਉੱਤੇ ਮਿਲ ਕੇ ਕੰਮ ਕਰ ਸਕਦੇ ਹੋਣ।
- **ਹੈਂਡਆਫ਼ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ** ਉਹਨਾਂ ਹਾਲਾਤਾਂ ਵਿੱਚ ਜਿੱਥੇ ਉਪ-ਕਾਰਜ ਪੂਰੇ ਹੋਣ ਦੇ ਨਾਲ ਏਜੰਟ ਇੱਕ-ਦੂਜੇ ਨੂੰ ਕਾਰਜ ਸੌਂਪਦੇ ਹੋਣ।
- **ਮੈਗਨੈਟਿਕ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ** ਉਹਨਾਂ ਹਾਲਾਤਾਂ ਵਿੱਚ ਜਿੱਥੇ ਇੱਕ ਮੈਨੇਜਰ ਏਜੰਟ ਕਾਰਜ-ਸੂਚੀ ਬਣਾਉਂਦਾ ਅਤੇ ਸੋਧਦਾ ਹੈ ਅਤੇ ਕਾਰਜ ਪੂਰਾ ਕਰਨ ਲਈ ਉਪ-ਏਜੰਟਾਂ ਦੇ ਤਾਲਮੇਲ ਨੂੰ ਸੰਭਾਲਦਾ ਹੈ।

ਉਤਪਾਦਨ ਵਿੱਚ AI ਏਜੰਟ ਦੇਣ ਲਈ, MAF ਵਿੱਚ ਇਹਨਾਂ ਲਈ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਵੀ ਸ਼ਾਮਲ ਹਨ:

- **ਆਬਜ਼ਰਵੇਬਿਲਿਟੀ** OpenTelemetry ਰਾਹੀਂ, ਜਿੱਥੇ AI ਏਜੰਟ ਦੀ ਹਰ ਕਾਰਵਾਈ—ਜਿਸ ਵਿੱਚ ਟੂਲ ਦੀ ਵਰਤੋਂ, ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ ਦੇ ਕਦਮ, ਤਰਕ-ਪ੍ਰਵਾਹ ਅਤੇ Microsoft Foundry ਡੈਸ਼ਬੋਰਡਾਂ ਰਾਹੀਂ ਕਾਰਗੁਜ਼ਾਰੀ ਦੀ ਨਿਗਰਾਨੀ ਸ਼ਾਮਲ ਹਨ।
- **ਸੁਰੱਖਿਆ** ਏਜੰਟਾਂ ਨੂੰ Microsoft Foundry ਉੱਤੇ ਮੂਲ ਰੂਪ ਵਿੱਚ ਹੋਸਟ ਕਰਕੇ, ਜਿਸ ਵਿੱਚ ਭੂਮਿਕਾ-ਅਧਾਰਿਤ ਪਹੁੰਚ, ਨਿੱਜੀ ਡਾਟਾ ਸੰਭਾਲ ਅਤੇ ਅੰਦਰੂਨੀ ਸਮੱਗਰੀ ਸੁਰੱਖਿਆ ਵਰਗੇ ਸੁਰੱਖਿਆ ਨਿਯੰਤਰਣ ਸ਼ਾਮਲ ਹਨ।
- **ਟਿਕਾਊਪਣ** ਕਿਉਂਕਿ Agent threads ਅਤੇ ਵਰਕਫਲੋ ਰੁਕ ਸਕਦੇ ਹਨ, ਮੁੜ ਸ਼ੁਰੂ ਹੋ ਸਕਦੇ ਹਨ ਅਤੇ ਗ਼ਲਤੀਆਂ ਤੋਂ ਮੁੜ ਸੰਭਲ ਸਕਦੇ ਹਨ, ਜਿਸ ਨਾਲ ਲੰਬੇ ਸਮੇਂ ਤੱਕ ਚੱਲਣ ਵਾਲੀਆਂ ਪ੍ਰਕਿਰਿਆਵਾਂ ਸੰਭਵ ਹੁੰਦੀਆਂ ਹਨ।
- **ਨਿਯੰਤਰਣ** ਕਿਉਂਕਿ ਮਨੁੱਖੀ ਦਖ਼ਲ ਵਾਲੇ ਵਰਕਫਲੋ ਸਮਰਥਿਤ ਹਨ, ਜਿੱਥੇ ਕਾਰਜਾਂ ਨੂੰ ਮਨੁੱਖੀ ਮਨਜ਼ੂਰੀ ਲੋੜੀਂਦੀ ਹੋਣ ਵਜੋਂ ਚਿੰਨ੍ਹਿਤ ਕੀਤਾ ਜਾਂਦਾ ਹੈ।

Microsoft Agent Framework ਹੇਠ ਲਿਖੇ ਤਰੀਕਿਆਂ ਰਾਹੀਂ ਅੰਤਰ-ਕਾਰਜਯੋਗਤਾ ਉੱਤੇ ਵੀ ਧਿਆਨ ਦਿੰਦਾ ਹੈ:

- **ਕਲਾਊਡ-ਨਿਰਪੱਖ ਹੋਣਾ** - ਏਜੰਟ ਕੰਟੇਨਰਾਂ ਵਿੱਚ, ਆਨ-ਪ੍ਰੈਮਿਸਿਸ ਅਤੇ ਕਈ ਵੱਖ-ਵੱਖ ਕਲਾਊਡਾਂ ਉੱਤੇ ਚੱਲ ਸਕਦੇ ਹਨ।
- **ਪ੍ਰਦਾਤਾ-ਨਿਰਪੱਖ ਹੋਣਾ** - ਏਜੰਟ ਤੁਹਾਡੇ ਪਸੰਦੀਦਾ SDK ਰਾਹੀਂ ਬਣਾਏ ਜਾ ਸਕਦੇ ਹਨ, ਜਿਸ ਵਿੱਚ Azure OpenAI ਅਤੇ OpenAI ਸ਼ਾਮਲ ਹਨ
- **ਖੁੱਲ੍ਹੇ ਮਿਆਰਾਂ ਨੂੰ ਏਕੀਕ੍ਰਿਤ ਕਰਨਾ** - ਏਜੰਟ ਹੋਰ ਏਜੰਟਾਂ ਅਤੇ ਟੂਲਾਂ ਨੂੰ ਖੋਜਣ ਅਤੇ ਵਰਤਣ ਲਈ Agent-to-Agent(A2A) ਅਤੇ Model Context Protocol (MCP) ਵਰਗੇ ਪ੍ਰੋਟੋਕੋਲ ਵਰਤ ਸਕਦੇ ਹਨ।
- **ਪਲੱਗਇਨ ਅਤੇ ਕਨੈਕਟਰ** - Microsoft Fabric, SharePoint, Pinecone ਅਤੇ Qdrant ਵਰਗੀਆਂ ਡਾਟਾ ਅਤੇ ਮੈਮੋਰੀ ਸੇਵਾਵਾਂ ਨਾਲ ਕਨੈਕਸ਼ਨ ਬਣਾਏ ਜਾ ਸਕਦੇ ਹਨ।

ਆਓ ਵੇਖੀਏ ਕਿ Microsoft Agent Framework ਦੇ ਕੁਝ ਮੁੱਖ ਸੰਕਲਪਾਂ ਉੱਤੇ ਇਹ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਕਿਵੇਂ ਲਾਗੂ ਹੁੰਦੀਆਂ ਹਨ।

ਆਪਣਾ Microsoft Agent Framework ਕੋਡ ਸਥਾਨਕ ਤੌਰ ’ਤੇ ਚਲਾਓ, ਇਸਨੂੰ ਹੋਸਟ ਕੀਤੇ ਏਜੰਟ ਵਜੋਂ Microsoft Foundry ਉੱਤੇ ਡਿਪਲੌਇ ਕਰੋ, ਜਾਂ ਇਸਨੂੰ Foundry prompt agent ਨਾਲ ਕਨੈਕਟ ਕਰੋ। Prompt agent ਵਰਤਣ ਦਾ ਮਤਲਬ ਹੈ ਕਿ Foundry ਉਸ ਏਜੰਟ ਦਾ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ ਚਲਾਉਂਦਾ ਹੈ; ਹੋਸਟ ਕੀਤਾ ਏਜੰਟ ਡਿਪਲੌਇ ਕਰਨ ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਤੁਹਾਡਾ ਕੋਡ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ ਸੰਭਾਲਦਾ ਹੈ, ਜਦਕਿ Foundry ਹੋਸਟਿੰਗ ਦਾ ਪ੍ਰਬੰਧ ਕਰਦਾ ਹੈ। ਆਪਣੇ ਫ੍ਰੇਮਵਰਕ ਦੀ ਚੋਣ ਨੂੰ ਰਨਟਾਈਮ ਅਤੇ ਹੋਸਟਿੰਗ ਦੀਆਂ ਚੋਣਾਂ ਤੋਂ ਵੱਖਰਾ ਸਮਝਣ ਲਈ [ਪਾਠ 02 ਵਿੱਚ Microsoft ਏਜੰਟ ਦੀਆਂ ਕਿਸਮਾਂ ਉੱਤੇ ਇੱਕ ਨਜ਼ਰ ਮਾਰੋ](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance)।

## Microsoft Agent Framework ਦੇ ਮੁੱਖ ਸੰਕਲਪ

### ਏਜੰਟ

![Agent Framework](../../../translated_images/pa/agent-components.410a06daf87b4fef.webp)

**ਏਜੰਟ ਬਣਾਉਣਾ**

ਏਜੰਟ ਬਣਾਉਣ ਲਈ ਇਨਫ਼ਰੈਂਸ ਸੇਵਾ (LLM ਪ੍ਰਦਾਤਾ), AI ਏਜੰਟ ਵੱਲੋਂ
ਪਾਲਣ ਕਰਨ ਲਈ ਹਦਾਇਤਾਂ ਦਾ ਇੱਕ ਸਮੂਹ ਅਤੇ ਇੱਕ ਨਿਰਧਾਰਤ `name` ਪਰਿਭਾਸ਼ਿਤ ਕੀਤਾ ਜਾਂਦਾ ਹੈ।
ਉਦਾਹਰਨਾਂ ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਕੋਰਸ ਦੀਆਂ ਨਿਰਭਰਤਾਵਾਂ ਇੰਸਟਾਲ ਕਰੋ ਅਤੇ ਆਪਣੇ Microsoft Foundry ਪ੍ਰੋਜੈਕਟ ਨੂੰ
[ਕੋਰਸ ਸੈੱਟਅੱਪ ਗਾਈਡ](../00-course-setup/README.md) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕਨਫ਼ਿਗਰ ਕਰੋ।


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

ਇਕੱਲੇ Azure OpenAI ਐਂਡਪੌਇੰਟ ਲਈ, [ਪਾਠ 2 ਦਾ Azure OpenAI ਨਮੂਨਾ](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) ਵੇਖੋ।
ਜੇ ਤੁਸੀਂ OpenAI ਵੀ ਵਰਤਦੇ ਹੋ, ਤਾਂ ਆਪਣੇ ਵਾਤਾਵਰਨ ਵਿੱਚ `OPENAI_API_KEY` ਸੈੱਟ ਕਰੋ। `OpenAIChatClient`
Responses API ਵਰਤਦਾ ਹੈ ਅਤੇ `OpenAIChatCompletionClient` Chat Completions API ਵਰਤਦਾ ਹੈ।

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

OpenAI-ਅਨੁਕੂਲ Chat Completions ਐਂਡਪੌਇੰਟ ਲਈ, ਇਸਦਾ base URL ਅਤੇ ਮਾਡਲ ਦਿਓ।
ਇਸ [MiniMax](https://platform.minimaxi.com/) ਉਦਾਹਰਨ ਲਈ `MINIMAX_API_KEY` ਵੀ ਲੋੜੀਂਦਾ ਹੈ।

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A ਪ੍ਰੋਟੋਕੋਲ ਵਰਤਣ ਵਾਲੇ ਰਿਮੋਟ ਏਜੰਟਾਂ ਲਈ, [ਪਾਠ 11 ਦਾ A2A ਨਮੂਨਾ](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb) ਵੇਖੋ।

**ਏਜੰਟ ਚਲਾਉਣਾ**

ਪੂਰਾ ਜਵਾਬ ਲੈਣ ਲਈ `agent.run()` ਵਰਤੋ। ਅੱਪਡੇਟ ਆਉਂਦੇ ਹੀ ਪ੍ਰਾਪਤ ਕਰਨ ਲਈ,
`agent.run(..., stream=True)` ਉੱਤੇ ਦੁਹਰਾਓ।

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

ਹਰ ਏਜੰਟ ਰਨ ਵਿੱਚ ਪੈਰਾਮੀਟਰ ਕਸਟਮਾਈਜ਼ ਕਰਨ ਦੇ ਵਿਕਲਪ ਵੀ ਹੋ ਸਕਦੇ ਹਨ, ਜਿਵੇਂ ਏਜੰਟ ਵੱਲੋਂ ਵਰਤੇ ਜਾਣ ਵਾਲੇ `max_tokens`, ਉਹ `tools` ਜਿਨ੍ਹਾਂ ਨੂੰ ਏਜੰਟ ਕਾਲ ਕਰ ਸਕਦਾ ਹੈ, ਅਤੇ ਇੱਥੋਂ ਤੱਕ ਕਿ ਏਜੰਟ ਲਈ ਵਰਤਿਆ ਜਾਣ ਵਾਲਾ `model` ਵੀ।

ਇਹ ਉਹਨਾਂ ਹਾਲਾਤਾਂ ਵਿੱਚ ਲਾਭਦਾਇਕ ਹੈ ਜਿੱਥੇ ਵਰਤੋਂਕਾਰ ਦਾ ਕਾਰਜ ਪੂਰਾ ਕਰਨ ਲਈ ਖ਼ਾਸ ਮਾਡਲਾਂ ਜਾਂ ਟੂਲਾਂ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ।

**ਟੂਲ**

ਟੂਲ ਏਜੰਟ ਪਰਿਭਾਸ਼ਿਤ ਕਰਦੇ ਸਮੇਂ ਵੀ ਪਰਿਭਾਸ਼ਿਤ ਕੀਤੇ ਜਾ ਸਕਦੇ ਹਨ:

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

ਗੱਲਬਾਤ ਦੀ ਸਥਿਤੀ ਨੂੰ ਵਾਰ-ਵਾਰ ਚੱਲਣ ਵਾਲੇ ਪੜਾਵਾਂ ਵਿੱਚ ਕਾਇਮ ਰੱਖਣ ਲਈ `agent.create_session()` ਵਰਤੋ
ਅਤੇ ਹਰ ਰਨ ਵਿੱਚ ਉਹੀ ਸੈਸ਼ਨ ਦਿਓ। ਬਿਨਾਂ ਸੈਸ਼ਨ ਵਾਲਾ ਰਨ, ਬਾਅਦ ਵਾਲੇ ਰਨ
ਨਾਲ ਸੰਦਰਭ ਸਾਂਝਾ ਨਹੀਂ ਕਰਦਾ।

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

ਫਿਰ ਤੁਸੀਂ ਸੈਸ਼ਨ ਨੂੰ ਬਾਅਦ ਵਿੱਚ ਵਰਤਣ ਲਈ ਸੀਰੀਅਲਾਈਜ਼ ਕਰਕੇ ਸੰਭਾਲ ਸਕਦੇ ਹੋ:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**ਏਜੰਟ ਮਿਡਲਵੇਅਰ**

ਏਜੰਟ ਵਰਤੋਂਕਾਰ ਦੇ ਕਾਰਜ ਪੂਰੇ ਕਰਨ ਲਈ ਟੂਲਾਂ ਅਤੇ LLMs ਨਾਲ ਇੰਟਰੈਕਟ ਕਰਦੇ ਹਨ। ਕੁਝ ਹਾਲਾਤਾਂ ਵਿੱਚ, ਅਸੀਂ ਇਹਨਾਂ ਇੰਟਰੈਕਸ਼ਨਾਂ ਦੇ ਵਿਚਕਾਰ ਕੋਈ ਕਾਰਵਾਈ ਕਰਨੀ ਜਾਂ ਉਸਦਾ ਰਿਕਾਰਡ ਰੱਖਣਾ ਚਾਹੁੰਦੇ ਹਾਂ। ਏਜੰਟ ਮਿਡਲਵੇਅਰ ਸਾਨੂੰ ਇਹ ਕੰਮ ਕਰਨ ਦੇ ਯੋਗ ਬਣਾਉਂਦਾ ਹੈ:

*ਫੰਕਸ਼ਨ ਮਿਡਲਵੇਅਰ*

ਇਹ ਮਿਡਲਵੇਅਰ ਸਾਨੂੰ ਏਜੰਟ ਅਤੇ ਉਸ ਫੰਕਸ਼ਨ/ਟੂਲ ਦੇ ਵਿਚਕਾਰ ਕੋਈ ਕਾਰਵਾਈ ਕਰਨ ਦੀ ਇਜਾਜ਼ਤ ਦਿੰਦਾ ਹੈ ਜਿਸਨੂੰ ਉਹ ਕਾਲ ਕਰਨ ਵਾਲਾ ਹੈ। ਇਸਦੀ ਵਰਤੋਂ ਦੀ ਇੱਕ ਉਦਾਹਰਨ ਇਹ ਹੈ ਕਿ ਤੁਸੀਂ ਫੰਕਸ਼ਨ ਕਾਲ ਲਈ ਕੁਝ ਲੌਗਿੰਗ ਕਰਨਾ ਚਾਹੁੰਦੇ ਹੋ।

ਹੇਠਾਂ ਦਿੱਤੇ ਕੋਡ ਵਿੱਚ `next` ਇਹ ਨਿਰਧਾਰਤ ਕਰਦਾ ਹੈ ਕਿ ਅਗਲਾ ਮਿਡਲਵੇਅਰ ਕਾਲ ਕੀਤਾ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ ਜਾਂ ਅਸਲ ਫੰਕਸ਼ਨ।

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

ਇਹ ਮਿਡਲਵੇਅਰ ਸਾਨੂੰ ਏਜੰਟ ਅਤੇ LLM ਨੂੰ ਭੇਜੀਆਂ ਜਾਣ ਵਾਲੀਆਂ ਬੇਨਤੀਆਂ ਦੇ ਵਿਚਕਾਰ ਕੋਈ ਕਾਰਵਾਈ ਕਰਨ ਜਾਂ ਉਸਦਾ ਲੌਗ ਰੱਖਣ ਦੀ ਇਜਾਜ਼ਤ ਦਿੰਦਾ ਹੈ।

ਇਸ ਵਿੱਚ ਮਹੱਤਵਪੂਰਨ ਜਾਣਕਾਰੀ ਸ਼ਾਮਲ ਹੁੰਦੀ ਹੈ, ਜਿਵੇਂ AI ਸੇਵਾ ਨੂੰ ਭੇਜੇ ਜਾ ਰਹੇ `messages`।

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

`Agentic Memory` ਪਾਠ ਵਿੱਚ ਦੱਸੇ ਅਨੁਸਾਰ, ਏਜੰਟ ਨੂੰ ਵੱਖ-ਵੱਖ ਸੰਦਰਭਾਂ ਵਿੱਚ ਕੰਮ ਕਰਨ ਦੇ ਯੋਗ ਬਣਾਉਣ ਲਈ ਮੈਮੋਰੀ ਇੱਕ ਮਹੱਤਵਪੂਰਨ ਤੱਤ ਹੈ। MAF ਕਈ ਵੱਖ-ਵੱਖ ਕਿਸਮਾਂ ਦੀਆਂ ਮੈਮੋਰੀਆਂ ਪੇਸ਼ ਕਰਦਾ ਹੈ:

*ਇਨ-ਮੈਮੋਰੀ ਸਟੋਰੇਜ*

ਇਹ ਐਪਲੀਕੇਸ਼ਨ ਦੇ ਰਨਟਾਈਮ ਦੌਰਾਨ ਸੈਸ਼ਨਾਂ ਵਿੱਚ ਸਟੋਰ ਕੀਤੀ ਮੈਮੋਰੀ ਹੈ।

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*ਸਥਾਈ ਸੁਨੇਹੇ*

ਇਹ ਮੈਮੋਰੀ ਵੱਖ-ਵੱਖ ਸੈਸ਼ਨਾਂ ਵਿੱਚ ਗੱਲਬਾਤ ਦਾ ਇਤਿਹਾਸ ਸੰਭਾਲਣ ਲਈ ਵਰਤੀ ਜਾਂਦੀ ਹੈ। ਇਸਨੂੰ `chat_message_store_factory` ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਪਰਿਭਾਸ਼ਿਤ ਕੀਤਾ ਜਾਂਦਾ ਹੈ:

```python
from agent_framework import ChatMessageStore

# Create a custom message store
def create_message_store():
    return ChatMessageStore()

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a Travel assistant.",
    chat_message_store_factory=create_message_store
)

```

*ਡਾਇਨਾਮਿਕ ਮੈਮੋਰੀ*

ਇਹ ਮੈਮੋਰੀ ਏਜੰਟਾਂ ਨੂੰ ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਸੰਦਰਭ ਵਿੱਚ ਜੋੜੀ ਜਾਂਦੀ ਹੈ। ਇਹ ਮੈਮੋਰੀਆਂ mem0 ਵਰਗੀਆਂ ਬਾਹਰੀ ਸੇਵਾਵਾਂ ਵਿੱਚ ਸਟੋਰ ਕੀਤੀਆਂ ਜਾ ਸਕਦੀਆਂ ਹਨ:

```python
from agent_framework.mem0 import Mem0Provider

# Using Mem0 for advanced memory capabilities
memory_provider = Mem0Provider(
    api_key="your-mem0-api-key",
    user_id="user_123",
    application_id="my_app"
)

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a helpful assistant with memory.",
    context_providers=memory_provider
)

```

**ਏਜੰਟ ਆਬਜ਼ਰਵੇਬਿਲਿਟੀ**

ਭਰੋਸੇਯੋਗ ਅਤੇ ਆਸਾਨੀ ਨਾਲ ਸੰਭਾਲੇ ਜਾ ਸਕਣ ਵਾਲੇ ਏਜੰਟਿਕ ਸਿਸਟਮ ਬਣਾਉਣ ਲਈ ਆਬਜ਼ਰਵੇਬਿਲਿਟੀ ਮਹੱਤਵਪੂਰਨ ਹੈ। ਬਿਹਤਰ ਆਬਜ਼ਰਵੇਬਿਲਿਟੀ ਲਈ MAF ਟ੍ਰੇਸਿੰਗ ਅਤੇ ਮੀਟਰ ਪ੍ਰਦਾਨ ਕਰਨ ਵਾਸਤੇ OpenTelemetry ਨਾਲ ਏਕੀਕ੍ਰਿਤ ਹੁੰਦਾ ਹੈ।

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

MAF ਕਾਰਜ ਪੂਰਾ ਕਰਨ ਲਈ ਪਹਿਲਾਂ ਤੋਂ ਪਰਿਭਾਸ਼ਿਤ ਕਦਮਾਂ ਵਾਲੇ ਵਰਕਫਲੋ ਪੇਸ਼ ਕਰਦਾ ਹੈ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਉਹਨਾਂ ਕਦਮਾਂ ਦੇ ਹਿੱਸੇ ਵਜੋਂ AI ਏਜੰਟ ਸ਼ਾਮਲ ਹੁੰਦੇ ਹਨ।

ਵਰਕਫਲੋ ਵੱਖ-ਵੱਖ ਹਿੱਸਿਆਂ ਨਾਲ ਬਣੇ ਹੁੰਦੇ ਹਨ ਜੋ ਕੰਟਰੋਲ ਫ਼ਲੋ ਨੂੰ ਬਿਹਤਰ ਢੰਗ ਨਾਲ ਸੰਭਾਲਣ ਦਿੰਦੇ ਹਨ। ਵਰਕਫਲੋ **ਬਹੁ-ਏਜੰਟ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ** ਅਤੇ ਵਰਕਫਲੋ ਦੀਆਂ ਸਥਿਤੀਆਂ ਸੰਭਾਲਣ ਲਈ **ਚੈਕਪੌਇੰਟਿੰਗ** ਨੂੰ ਵੀ ਸੰਭਵ ਬਣਾਉਂਦੇ ਹਨ।

ਵਰਕਫਲੋ ਦੇ ਮੁੱਖ ਹਿੱਸੇ ਇਹ ਹਨ:

**ਐਗਜ਼ਿਕਿਊਟਰ**

ਐਗਜ਼ਿਕਿਊਟਰ ਇਨਪੁੱਟ ਸੁਨੇਹੇ ਪ੍ਰਾਪਤ ਕਰਦੇ ਹਨ, ਉਹਨਾਂ ਨੂੰ ਸੌਂਪੇ ਗਏ ਕਾਰਜ ਕਰਦੇ ਹਨ ਅਤੇ ਫਿਰ ਆਉਟਪੁੱਟ ਸੁਨੇਹਾ ਦਿੰਦੇ ਹਨ। ਇਸ ਨਾਲ ਵੱਡਾ ਕਾਰਜ ਪੂਰਾ ਕਰਨ ਵੱਲ ਵਰਕਫਲੋ ਅੱਗੇ ਵਧਦਾ ਹੈ। ਐਗਜ਼ਿਕਿਊਟਰ AI ਏਜੰਟ ਜਾਂ ਕਸਟਮ ਲਾਜਿਕ ਹੋ ਸਕਦੇ ਹਨ।

**ਐਜ**

ਵਰਕਫਲੋ ਵਿੱਚ ਸੁਨੇਹਿਆਂ ਦੇ ਪ੍ਰਵਾਹ ਨੂੰ ਪਰਿਭਾਸ਼ਿਤ ਕਰਨ ਲਈ ਐਜ ਵਰਤੇ ਜਾਂਦੇ ਹਨ। ਇਹ ਇਸ ਤਰ੍ਹਾਂ ਦੇ ਹੋ ਸਕਦੇ ਹਨ:

*ਸਿੱਧੇ ਐਜ* - ਐਗਜ਼ਿਕਿਊਟਰਾਂ ਵਿਚਕਾਰ ਸਧਾਰਨ ਇੱਕ-ਤੋਂ-ਇੱਕ ਕਨੈਕਸ਼ਨ:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*ਸ਼ਰਤੀਆ ਐਜ* - ਕੋਈ ਖ਼ਾਸ ਸ਼ਰਤ ਪੂਰੀ ਹੋਣ ਤੋਂ ਬਾਅਦ ਸਰਗਰਮ ਹੁੰਦੇ ਹਨ। ਉਦਾਹਰਨ ਲਈ, ਜਦੋਂ ਹੋਟਲ ਦੇ ਕਮਰੇ ਉਪਲਬਧ ਨਾ ਹੋਣ, ਤਾਂ ਕੋਈ ਐਗਜ਼ਿਕਿਊਟਰ ਹੋਰ ਵਿਕਲਪ ਸੁਝਾ ਸਕਦਾ ਹੈ।

*Switch-case ਐਜ* - ਪਰਿਭਾਸ਼ਿਤ ਸ਼ਰਤਾਂ ਦੇ ਆਧਾਰ ’ਤੇ ਸੁਨੇਹਿਆਂ ਨੂੰ ਵੱਖ-ਵੱਖ ਐਗਜ਼ਿਕਿਊਟਰਾਂ ਵੱਲ ਭੇਜਦੇ ਹਨ। ਉਦਾਹਰਨ ਲਈ, ਜੇ ਯਾਤਰਾ ਕਰਨ ਵਾਲੇ ਗਾਹਕ ਕੋਲ ਤਰਜੀਹੀ ਪਹੁੰਚ ਹੈ, ਤਾਂ ਉਸਦੇ ਕਾਰਜ ਕਿਸੇ ਹੋਰ ਵਰਕਫਲੋ ਰਾਹੀਂ ਸੰਭਾਲੇ ਜਾਣਗੇ।

*Fan-out ਐਜ* - ਇੱਕ ਸੁਨੇਹਾ ਕਈ ਟੀਚਿਆਂ ਨੂੰ ਭੇਜਦੇ ਹਨ।

*Fan-in ਐਜ* - ਵੱਖ-ਵੱਖ ਐਗਜ਼ਿਕਿਊਟਰਾਂ ਤੋਂ ਕਈ ਸੁਨੇਹੇ ਇਕੱਠੇ ਕਰਕੇ ਇੱਕ ਟੀਚੇ ਨੂੰ ਭੇਜਦੇ ਹਨ।

**ਇਵੈਂਟ**

ਵਰਕਫਲੋ ਵਿੱਚ ਬਿਹਤਰ ਆਬਜ਼ਰਵੇਬਿਲਿਟੀ ਦੇਣ ਲਈ, MAF ਐਗਜ਼ਿਕਿਊਸ਼ਨ ਲਈ ਬਿਲਟ-ਇਨ ਇਵੈਂਟ ਪੇਸ਼ ਕਰਦਾ ਹੈ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਇਹ ਸ਼ਾਮਲ ਹਨ:

- `WorkflowStartedEvent`  - ਵਰਕਫਲੋ ਦਾ ਐਗਜ਼ਿਕਿਊਸ਼ਨ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ
- `WorkflowOutputEvent` - ਵਰਕਫਲੋ ਇੱਕ ਆਉਟਪੁੱਟ ਦਿੰਦਾ ਹੈ
- `WorkflowErrorEvent` - ਵਰਕਫਲੋ ਵਿੱਚ ਗ਼ਲਤੀ ਆਉਂਦੀ ਹੈ
- `ExecutorInvokeEvent`  - ਐਗਜ਼ਿਕਿਊਟਰ ਪ੍ਰੋਸੈਸਿੰਗ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ
- `ExecutorCompleteEvent`  - ਐਗਜ਼ਿਕਿਊਟਰ ਪ੍ਰੋਸੈਸਿੰਗ ਪੂਰੀ ਕਰਦਾ ਹੈ
- `RequestInfoEvent` - ਇੱਕ ਬੇਨਤੀ ਜਾਰੀ ਕੀਤੀ ਜਾਂਦੀ ਹੈ

## ਉੱਨਤ MAF ਪੈਟਰਨ

ਉੱਪਰਲੇ ਭਾਗਾਂ ਵਿੱਚ Microsoft Agent Framework ਦੇ ਮੁੱਖ ਸੰਕਲਪ ਸ਼ਾਮਲ ਹਨ। ਜਿਵੇਂ-ਜਿਵੇਂ ਤੁਸੀਂ ਵਧੇਰੇ ਗੁੰਝਲਦਾਰ ਏਜੰਟ ਬਣਾਉਂਦੇ ਹੋ, ਇੱਥੇ ਕੁਝ ਉੱਨਤ ਪੈਟਰਨ ਹਨ ਜਿਨ੍ਹਾਂ ਉੱਤੇ ਵਿਚਾਰ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ:

- **ਮਿਡਲਵੇਅਰ ਕੰਪੋਜ਼ੀਸ਼ਨ**: ਏਜੰਟ ਦੇ ਵਿਹਾਰ ਉੱਤੇ ਬਾਰੀਕੀ ਨਾਲ ਨਿਯੰਤਰਣ ਲਈ ਫੰਕਸ਼ਨ ਅਤੇ ਚੈਟ ਮਿਡਲਵੇਅਰ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕਈ ਮਿਡਲਵੇਅਰ ਹੈਂਡਲਰਾਂ (ਲੌਗਿੰਗ, ਪ੍ਰਮਾਣੀਕਰਨ, ਰੇਟ-ਲਿਮਿਟਿੰਗ) ਨੂੰ ਲੜੀਵਾਰ ਜੋੜੋ।
- **ਵਰਕਫਲੋ ਚੈਕਪੌਇੰਟਿੰਗ**: ਲੰਬੇ ਸਮੇਂ ਤੱਕ ਚੱਲਣ ਵਾਲੀਆਂ ਏਜੰਟ ਪ੍ਰਕਿਰਿਆਵਾਂ ਨੂੰ ਸੰਭਾਲਣ ਅਤੇ ਮੁੜ ਸ਼ੁਰੂ ਕਰਨ ਲਈ ਵਰਕਫਲੋ ਇਵੈਂਟ ਅਤੇ ਸੀਰੀਅਲਾਈਜ਼ੇਸ਼ਨ ਵਰਤੋ।
- **ਡਾਇਨਾਮਿਕ ਟੂਲ ਚੋਣ**: ਹਰ ਪੁੱਛਗਿੱਛ ਲਈ ਸਿਰਫ਼ ਸੰਬੰਧਿਤ ਟੂਲ ਪੇਸ਼ ਕਰਨ ਵਾਸਤੇ, ਟੂਲ ਦੇ ਵੇਰਵਿਆਂ ਉੱਤੇ RAG ਨੂੰ MAF ਦੀ ਟੂਲ ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਨਾਲ ਜੋੜੋ।
- **ਬਹੁ-ਏਜੰਟ ਹੈਂਡਆਫ਼**: ਵਿਸ਼ੇਸ਼ ਏਜੰਟਾਂ ਵਿਚਕਾਰ ਹੈਂਡਆਫ਼ ਦਾ ਤਾਲਮੇਲ ਕਰਨ ਲਈ ਵਰਕਫਲੋ ਐਜ ਅਤੇ ਸ਼ਰਤੀਆ ਰੂਟਿੰਗ ਵਰਤੋ।

## Microsoft Foundry ਉੱਤੇ LangChain / LangGraph ਏਜੰਟਾਂ ਦੀ ਹੋਸਟਿੰਗ

Microsoft Agent Framework **ਫ੍ਰੇਮਵਰਕ-ਅੰਤਰ-ਕਾਰਜਯੋਗ** ਹੈ — ਤੁਸੀਂ ਸਿਰਫ਼ MAF ਨਾਲ ਲਿਖੇ ਏਜੰਟਾਂ ਤੱਕ ਸੀਮਿਤ ਨਹੀਂ ਹੋ। ਜੇ ਤੁਹਾਡੇ ਕੋਲ ਪਹਿਲਾਂ ਹੀ **LangChain** ਜਾਂ **LangGraph** ਨਾਲ ਬਣਿਆ ਏਜੰਟ ਹੈ, ਤਾਂ ਤੁਸੀਂ ਇਸਨੂੰ **Microsoft Foundry ਹੋਸਟ ਕੀਤੇ ਏਜੰਟ** ਵਜੋਂ ਚਲਾ ਸਕਦੇ ਹੋ। ਇਸ ਤਰ੍ਹਾਂ Foundry ਤੁਹਾਡੇ ਲਈ ਰਨਟਾਈਮ, ਸੈਸ਼ਨਾਂ, ਸਕੇਲਿੰਗ, ਪਛਾਣ ਅਤੇ ਪ੍ਰੋਟੋਕੋਲ ਐਂਡਪੌਇੰਟਾਂ ਦਾ ਪ੍ਰਬੰਧ ਕਰਦਾ ਹੈ, ਜਦਕਿ ਤੁਹਾਡੇ ਏਜੰਟ ਦਾ ਲਾਜਿਕ LangGraph ਵਿੱਚ ਹੀ ਰਹਿੰਦਾ ਹੈ।

ਇਹ ਕੰਮ `langchain_azure_ai.agents.hosting` ਪੈਕੇਜ ਰਾਹੀਂ ਹੁੰਦਾ ਹੈ, ਜੋ ਕੰਪਾਈਲ ਕੀਤੇ LangGraph ਗ੍ਰਾਫ਼ ਨੂੰ ਉਹਨਾਂ ਹੀ ਪ੍ਰੋਟੋਕੋਲਾਂ ਰਾਹੀਂ ਉਪਲਬਧ ਕਰਵਾਉਂਦਾ ਹੈ ਜੋ Foundry ਹੋਸਟ ਕੀਤੇ ਏਜੰਟ ਵਰਤਦੇ ਹਨ।

**1. ਹੋਸਟਿੰਗ ਐਕਸਟਰਾ ਇੰਸਟਾਲ ਕਰੋ:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

`hosting` ਐਕਸਟਰਾ Foundry ਪ੍ਰੋਟੋਕੋਲ ਲਾਇਬ੍ਰੇਰੀਆਂ ਇੰਸਟਾਲ ਕਰਦਾ ਹੈ: `azure-ai-agentserver-responses` (OpenAI-ਅਨੁਕੂਲ `/responses` ਐਂਡਪੌਇੰਟ) ਅਤੇ `azure-ai-agentserver-invocations` (ਆਮ `/invocations` ਐਂਡਪੌਇੰਟ)।

**2. ਹੋਸਟਿੰਗ ਪ੍ਰੋਟੋਕੋਲ ਚੁਣੋ:**

| ਪ੍ਰੋਟੋਕੋਲ | ਹੋਸਟ ਕਲਾਸ | ਐਂਡਪੌਇੰਟ | ਕਦੋਂ ਵਰਤਣਾ ਹੈ |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | ਜਦੋਂ ਤੁਹਾਨੂੰ OpenAI-ਅਨੁਕੂਲ ਚੈਟ, ਸਟ੍ਰੀਮਿੰਗ, ਜਵਾਬਾਂ ਦਾ ਇਤਿਹਾਸ ਅਤੇ ਗੱਲਬਾਤ ਦੀ ਥ੍ਰੈਡਿੰਗ ਚਾਹੀਦੀ ਹੋਵੇ — ਗੱਲਬਾਤੀ ਏਜੰਟਾਂ ਲਈ ਸਿਫ਼ਾਰਸ਼ੀ ਡਿਫ਼ਾਲਟ। |
| **Invocations** | `InvocationsHostServer` | `/invocations` | ਜਦੋਂ ਤੁਹਾਨੂੰ ਕਸਟਮ JSON ਸ਼ੇਪ, ਵੈੱਬਹੁੱਕ-ਸ਼ੈਲੀ ਦਾ ਐਂਡਪੌਇੰਟ ਜਾਂ ਗੱਲਬਾਤ ਤੋਂ ਇਲਾਵਾ ਹੋਰ ਪ੍ਰੋਸੈਸਿੰਗ ਦੀ ਲੋੜ ਹੋਵੇ। |

ਕਿਉਂਕਿ **Foundry ਵਿੱਚ ਏਜੰਟ-ਸ਼ੈਲੀ ਦੇ ਵਿਕਾਸ ਲਈ Responses API ਮੁੱਖ API ਹੈ**, ਇਸ ਲਈ ਜ਼ਿਆਦਾਤਰ ਏਜੰਟਾਂ ਲਈ `ResponsesHostServer` ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ।

**3. ਵਾਤਾਵਰਨ ਵੇਰੀਏਬਲ ਕਨਫ਼ਿਗਰ ਕਰੋ** (ਪਹਿਲਾਂ `az login`, ਤਾਂ ਜੋ `DefaultAzureCredential` ਪ੍ਰਮਾਣਿਤ ਹੋ ਸਕੇ):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

ਜਦੋਂ ਏਜੰਟ ਬਾਅਦ ਵਿੱਚ Foundry ਵਿੱਚ ਹੋਸਟ ਕੀਤੇ ਏਜੰਟ ਵਜੋਂ ਚੱਲੇਗਾ, ਤਾਂ ਪਲੇਟਫਾਰਮ ਆਪਣੇ ਆਪ `FOUNDRY_PROJECT_ENDPOINT` ਜੋੜ ਦੇਵੇਗਾ।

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

ਇਸਨੂੰ `python main.py` ਨਾਲ ਸਥਾਨਕ ਤੌਰ ’ਤੇ ਚਲਾਓ, ਫਿਰ `http://localhost:8088/responses` ਨੂੰ Responses ਬੇਨਤੀ ਭੇਜੋ।

**ਮੁੱਖ ਵਿਹਾਰ:**

- **ਗੱਲਬਾਤਾਂ**: ਕਲਾਇੰਟ `previous_response_id` ਜਾਂ `conversation` ID ਭੇਜ ਕੇ ਗੱਲਬਾਤ ਜਾਰੀ ਰੱਖਦੇ ਹਨ। ਜੇ ਤੁਹਾਡਾ ਗ੍ਰਾਫ਼ LangGraph ਚੈਕਪੌਇੰਟਰ ਨਾਲ ਕੰਪਾਈਲ ਕੀਤਾ ਗਿਆ ਹੈ, ਤਾਂ Foundry ਗੱਲਬਾਤ ਦੀ ਸਥਿਤੀ ਨੂੰ ਚੈਕਪੌਇੰਟ ਨਾਲ ਜੋੜਦਾ ਹੈ (ਉਤਪਾਦਨ ਵਿੱਚ ਟਿਕਾਊ ਚੈਕਪੌਇੰਟਰ ਵਰਤੋ; ਸਥਾਨਕ ਜਾਂਚ ਲਈ `MemorySaver` ਠੀਕ ਹੈ)।
- **ਮਨੁੱਖੀ ਦਖ਼ਲ**: ਜੇ ਤੁਹਾਡਾ ਗ੍ਰਾਫ਼ LangGraph `interrupt()` ਵਰਤਦਾ ਹੈ, ਤਾਂ `ResponsesHostServer` ਬਕਾਇਆ ਇੰਟਰੱਪਟ ਨੂੰ Responses `function_call` / `mcp_approval_request` ਆਈਟਮ ਵਜੋਂ ਦਿਖਾਉਂਦਾ ਹੈ, ਅਤੇ ਕਲਾਇੰਟ ਮੇਲ ਖਾਂਦੇ `function_call_output` / `mcp_approval_response` ਨਾਲ ਮੁੜ ਸ਼ੁਰੂ ਕਰਦੇ ਹਨ।
- **Foundry ਉੱਤੇ ਡਿਪਲੌਇ ਕਰੋ**: ਇਹ ਸਥਾਨਕ `ResponsesHostServer` ਉਦਾਹਰਨ ਆਪਣੇ ਆਪ ਵਿੱਚ Foundry ਡਿਪਲੌਇਮੈਂਟ ਟੈਂਪਲੇਟ ਨਹੀਂ ਹੈ। ਅਸਲ ਡਿਪਲੌਇਮੈਂਟ ਲਈ, ਮੌਜੂਦਾ [ਹੋਸਟ ਕੀਤੇ ਏਜੰਟ ਦੀ ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ ਗਾਈਡ](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent) ਦੀ ਪਾਲਣਾ ਕਰੋ, ਇਸਦਾ LangChain/LangGraph ਰਸਤਾ ਚੁਣੋ ਅਤੇ ਸੰਭਾਲੇ ਜਾ ਰਹੇ [Foundry ਹੋਸਟ ਕੀਤੇ ਏਜੰਟ ਦੇ ਨਮੂਨੇ](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) ਦੀ ਵਰਤੋਂ ਕਰੋ। ਡਿਪਲੌਇਮੈਂਟ ਲਈ **Foundry Project Manager** ਭੂਮਿਕਾ ਅਤੇ ਪ੍ਰੋਜੈਕਟ ਦੀਆਂ ਵਾਧੂ ਪੂਰਵ-ਸ਼ਰਤਾਂ ਲੋੜੀਂਦੀਆਂ ਹਨ; ਸਰੋਤਾਂ ਦੀ ਵਿਵਸਥਾ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਟੈਂਪਲੇਟ ਵੇਖੋ।

ਇਸ ਉਦਾਹਰਨ ਦਾ ਚਲਾਉਣਯੋਗ ਸਥਾਨਕ ਸੰਸਕਰਣ [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) ਵਿੱਚ ਮੌਜੂਦ ਹੈ। Invocations ਪ੍ਰੋਟੋਕੋਲ, ਕਸਟਮ ਬੇਨਤੀ ਸਕੀਮਾਵਾਂ ਅਤੇ ਸਮੱਸਿਆ-ਨਿਵਾਰਣ ਸਮੇਤ, LangGraph ਹੋਸਟਿੰਗ ਦੀ ਪੂਰੀ ਜਾਣਕਾਰੀ ਲਈ [LangGraph ਏਜੰਟਾਂ ਨੂੰ Foundry ਹੋਸਟ ਕੀਤੇ ਏਜੰਟਾਂ ਵਜੋਂ ਹੋਸਟ ਕਰਨਾ](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents) ਵੇਖੋ।

## ਕੋਡ ਨਮੂਨੇ 

Microsoft Agent Framework ਲਈ ਕੋਡ ਨਮੂਨੇ ਇਸ ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ `xx-python-agent-framework` ਅਤੇ `xx-dotnet-agent-framework` ਫ਼ਾਈਲਾਂ ਹੇਠਾਂ ਮਿਲ ਸਕਦੇ ਹਨ।

## Microsoft Agent Framework ਬਾਰੇ ਹੋਰ ਸਵਾਲ ਹਨ?

ਹੋਰ ਸਿੱਖਿਆਰਥੀਆਂ ਨੂੰ ਮਿਲਣ, ਦਫ਼ਤਰੀ ਸਮੇਂ ਵਿੱਚ ਸ਼ਾਮਲ ਹੋਣ ਅਤੇ ਆਪਣੇ AI ਏਜੰਟਾਂ ਬਾਰੇ ਸਵਾਲਾਂ ਦੇ ਜਵਾਬ ਲੈਣ ਲਈ [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ਨਾਲ ਜੁੜੋ।
## ਪਿਛਲਾ ਪਾਠ

[AI ਏਜੰਟਾਂ ਲਈ ਮੈਮੋਰੀ](../13-agent-memory/README.md)

## ਅਗਲਾ ਪਾਠ

[ਕੰਪਿਊਟਰ ਵਰਤਣ ਵਾਲੇ ਏਜੰਟ ਬਣਾਉਣਾ (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->