# Microsoft Agent Framework ಅನ್ನು ಅನ್ವೇಷಿಸುವುದು

![Agent Framework](../../../translated_images/kn/lesson-14-thumbnail.90df0065b9d234ee.webp)

### ಪರಿಚಯ

ಈ ಪಾಠದಲ್ಲಿ ಇವುಗಳನ್ನು ಒಳಗೊಂಡಿರುತ್ತದೆ:

- Microsoft Agent Framework ಅನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವುದು: ಪ್ರಮುಖ ವೈಶಿಷ್ಟ್ಯಗಳು ಮತ್ತು ಪ್ರಯೋಜನ  
- Microsoft Agent Framework ನ ಪ್ರಮುಖ ಪರಿಕಲ್ಪನೆಗಳನ್ನು ಅನ್ವೇಷಿಸುವುದು
- ಸುಧಾರಿತ MAF ಮಾದರಿಗಳು: ವರ್ಕ್‌ಫ್ಲೋಗಳು, ಮಿಡಲ್‌ವೇರ್ ಮತ್ತು ಮೆಮೊರಿ

## ಕಲಿಕೆಯ ಗುರಿಗಳು

ಈ ಪಾಠವನ್ನು ಪೂರ್ಣಗೊಳಿಸಿದ ನಂತರ, ನೀವು ಇವುಗಳನ್ನು ಮಾಡಲು ತಿಳಿದಿರುತ್ತೀರಿ:

- Microsoft Agent Framework ಬಳಸಿ ಉತ್ಪಾದನಾ ಪರಿಸರಕ್ಕೆ ಸಿದ್ಧವಾದ AI ಏಜೆಂಟ್‌ಗಳನ್ನು ನಿರ್ಮಿಸುವುದು
- ನಿಮ್ಮ ಏಜೆಂಟಿಕ್ ಬಳಕೆಯ ಸಂದರ್ಭಗಳಿಗೆ Microsoft Agent Framework ನ ಪ್ರಮುಖ ವೈಶಿಷ್ಟ್ಯಗಳನ್ನು ಅನ್ವಯಿಸುವುದು
- ವರ್ಕ್‌ಫ್ಲೋಗಳು, ಮಿಡಲ್‌ವೇರ್ ಮತ್ತು ವೀಕ್ಷಣೀಯತೆ ಸೇರಿದಂತೆ ಸುಧಾರಿತ ಮಾದರಿಗಳನ್ನು ಬಳಸುವುದು

## ಕೋಡ್ ಮಾದರಿಗಳು 

ಇದಕ್ಕಾಗಿನ ಕೋಡ್ ಮಾದರಿಗಳನ್ನು [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) ಈ ರೆಪೊಸಿಟರಿಯಲ್ಲಿ ಇವುಗಳ ಅಡಿಯಲ್ಲಿ ಕಾಣಬಹುದು `xx-python-agent-framework` ಮತ್ತು `xx-dotnet-agent-framework` ಫೈಲ್‌ಗಳು.

## Microsoft Agent Framework ಅನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವುದು

![Framework ಪರಿಚಯ](../../../translated_images/kn/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) AI ಏಜೆಂಟ್‌ಗಳನ್ನು ನಿರ್ಮಿಸಲು Microsoft ಒದಗಿಸುವ ಏಕೀಕೃತ ಫ್ರೇಮ್‌ವರ್ಕ್ ಆಗಿದೆ. ಉತ್ಪಾದನೆ ಮತ್ತು ಸಂಶೋಧನಾ ಪರಿಸರಗಳಲ್ಲಿ ಕಂಡುಬರುವ ವೈವಿಧ್ಯಮಯ ಏಜೆಂಟಿಕ್ ಬಳಕೆಯ ಸಂದರ್ಭಗಳನ್ನು ನಿಭಾಯಿಸಲು ಇದು ನಮ್ಯತೆಯನ್ನು ಒದಗಿಸುತ್ತದೆ; ಅವುಗಳಲ್ಲಿ ಇವು ಸೇರಿವೆ:

- **ಕ್ರಮಾನುಗತ ಏಜೆಂಟ್ ಸಂಯೋಜನೆ** ಹಂತ-ಹಂತದ ವರ್ಕ್‌ಫ್ಲೋಗಳು ಅಗತ್ಯವಿರುವ ಸಂದರ್ಭಗಳಲ್ಲಿ.
- **ಏಕಕಾಲೀನ ಸಂಯೋಜನೆ** ಏಜೆಂಟ್‌ಗಳು ಒಂದೇ ಸಮಯದಲ್ಲಿ ಕಾರ್ಯಗಳನ್ನು ಪೂರ್ಣಗೊಳಿಸಬೇಕಾದ ಸಂದರ್ಭಗಳಲ್ಲಿ.
- **ಗುಂಪು ಚಾಟ್ ಸಂಯೋಜನೆ** ಏಜೆಂಟ್‌ಗಳು ಒಂದು ಕಾರ್ಯದಲ್ಲಿ ಒಟ್ಟಾಗಿ ಸಹಕರಿಸಬಹುದಾದ ಸಂದರ್ಭಗಳಲ್ಲಿ.
- **ಕಾರ್ಯ ಹಸ್ತಾಂತರ ಸಂಯೋಜನೆ** ಉಪಕಾರ್ಯಗಳು ಪೂರ್ಣಗೊಳ್ಳುತ್ತಿದ್ದಂತೆ ಏಜೆಂಟ್‌ಗಳು ಕಾರ್ಯವನ್ನು ಪರಸ್ಪರ ಹಸ್ತಾಂತರಿಸುವ ಸಂದರ್ಭಗಳಲ್ಲಿ.
- **ಮ್ಯಾಗ್ನೆಟಿಕ್ ಸಂಯೋಜನೆ** ಮ್ಯಾನೇಜರ್ ಏಜೆಂಟ್ ಕಾರ್ಯಪಟ್ಟಿಯನ್ನು ರಚಿಸಿ ಮಾರ್ಪಡಿಸುವುದರ ಜೊತೆಗೆ ಕಾರ್ಯವನ್ನು ಪೂರ್ಣಗೊಳಿಸಲು ಉಪಏಜೆಂಟ್‌ಗಳ ಸಮನ್ವಯವನ್ನು ನಿರ್ವಹಿಸುವ ಸಂದರ್ಭಗಳಲ್ಲಿ.

ಉತ್ಪಾದನಾ ಪರಿಸರದಲ್ಲಿ AI ಏಜೆಂಟ್‌ಗಳನ್ನು ಒದಗಿಸಲು, MAF ಈ ವೈಶಿಷ್ಟ್ಯಗಳನ್ನೂ ಒಳಗೊಂಡಿದೆ:

- **ವೀಕ್ಷಣೀಯತೆ** OpenTelemetry ಬಳಸಿ AI ಏಜೆಂಟ್‌ನ ಪ್ರತಿಯೊಂದು ಕ್ರಿಯೆಯನ್ನು ಗಮನಿಸುವುದು. ಇದರಲ್ಲಿ ಉಪಕರಣದ ಕರೆ, ಸಂಯೋಜನೆಯ ಹಂತಗಳು, ತಾರ್ಕಿಕ ಪ್ರಕ್ರಿಯೆಯ ಹರಿವುಗಳು ಮತ್ತು Microsoft Foundry ಡ್ಯಾಶ್‌ಬೋರ್ಡ್‌ಗಳ ಮೂಲಕ ಕಾರ್ಯಕ್ಷಮತೆಯ ಮೇಲ್ವಿಚಾರಣೆ ಸೇರಿವೆ.
- **ಭದ್ರತೆ** Microsoft Foundry ನಲ್ಲಿ ಏಜೆಂಟ್‌ಗಳನ್ನು ಸ್ಥಳೀಯವಾಗಿ ಹೋಸ್ಟ್ ಮಾಡುವ ಮೂಲಕ; ಇದರಲ್ಲಿ ಪಾತ್ರ-ಆಧಾರಿತ ಪ್ರವೇಶ, ಖಾಸಗಿ ಡೇಟಾ ನಿರ್ವಹಣೆ ಮತ್ತು ಅಂತರ್ನಿರ್ಮಿತ ವಿಷಯ ಸುರಕ್ಷತೆಯಂತಹ ಭದ್ರತಾ ನಿಯಂತ್ರಣಗಳಿವೆ.
- **ದೋಷಸಹಿಷ್ಣುತೆ** ಏಜೆಂಟ್ ಥ್ರೆಡ್‌ಗಳು ಮತ್ತು ವರ್ಕ್‌ಫ್ಲೋಗಳು ವಿರಾಮಗೊಳಿಸಬಹುದು, ಪುನರಾರಂಭಿಸಬಹುದು ಮತ್ತು ದೋಷಗಳಿಂದ ಚೇತರಿಸಿಕೊಳ್ಳಬಹುದು; ಇದರಿಂದ ದೀರ್ಘಕಾಲ ನಡೆಯುವ ಪ್ರಕ್ರಿಯೆಗಳನ್ನು ನಿರ್ವಹಿಸಲು ಸಾಧ್ಯವಾಗುತ್ತದೆ.
- **ನಿಯಂತ್ರಣ** ಮಾನವ-ಪರಿಶೀಲನೆ ವರ್ಕ್‌ಫ್ಲೋಗಳಿಗೆ ಬೆಂಬಲವಿದೆ; ಇಲ್ಲಿ ಕಾರ್ಯಗಳಿಗೆ ಮಾನವ ಅನುಮೋದನೆ ಅಗತ್ಯವೆಂದು ಗುರುತಿಸಲಾಗುತ್ತದೆ.

Microsoft Agent Framework ಪರಸ್ಪರ ಕಾರ್ಯಸಾಧ್ಯತೆಯ ಮೇಲೂ ಗಮನಹರಿಸುತ್ತದೆ; ಇದನ್ನು ಈ ಕೆಳಗಿನಂತೆ ಸಾಧಿಸುತ್ತದೆ:

- **ಕ್ಲೌಡ್-ನಿರಪೇಕ್ಷವಾಗಿರುವುದು** - ಏಜೆಂಟ್‌ಗಳು ಕಂಟೇನರ್‌ಗಳಲ್ಲಿ, ಆನ್-ಪ್ರಿಮೈಸ್‌ನಲ್ಲಿ ಮತ್ತು ಹಲವು ವಿಭಿನ್ನ ಕ್ಲೌಡ್‌ಗಳಲ್ಲಿ ಕಾರ್ಯನಿರ್ವಹಿಸಬಹುದು.
- **ಪೂರೈಕೆದಾರ-ನಿರಪೇಕ್ಷವಾಗಿರುವುದು** - Azure OpenAI ಮತ್ತು OpenAI ಸೇರಿದಂತೆ ನಿಮ್ಮ ಆಯ್ಕೆಯ SDK ಬಳಸಿ ಏಜೆಂಟ್‌ಗಳನ್ನು ರಚಿಸಬಹುದು
- **ಮುಕ್ತ ಮಾನದಂಡಗಳನ್ನು ಅಳವಡಿಸಿಕೊಳ್ಳುವುದು** - ಏಜೆಂಟ್‌ಗಳು Agent-to-Agent ನಂತಹ ಪ್ರೋಟೋಕಾಲ್‌ಗಳನ್ನು ಬಳಸಬಹುದು(A2A) ಮತ್ತು Model Context Protocol (MCP) ಇತರ ಏಜೆಂಟ್‌ಗಳು ಮತ್ತು ಉಪಕರಣಗಳನ್ನು ಪತ್ತೆಹಚ್ಚಲು ಹಾಗೂ ಬಳಸಲು.
- **ಪ್ಲಗಿನ್‌ಗಳು ಮತ್ತು ಕನೆಕ್ಟರ್‌ಗಳು** - Microsoft Fabric, SharePoint, Pinecone ಮತ್ತು Qdrant ನಂತಹ ಡೇಟಾ ಮತ್ತು ಮೆಮೊರಿ ಸೇವೆಗಳಿಗೆ ಸಂಪರ್ಕ ಸಾಧಿಸಬಹುದು.

Microsoft Agent Framework ನ ಕೆಲವು ಪ್ರಮುಖ ಪರಿಕಲ್ಪನೆಗಳಿಗೆ ಈ ವೈಶಿಷ್ಟ್ಯಗಳನ್ನು ಹೇಗೆ ಅನ್ವಯಿಸಲಾಗುತ್ತದೆ ಎಂಬುದನ್ನು ನೋಡೋಣ.

ನಿಮ್ಮ Microsoft Agent Framework ಕೋಡ್ ಅನ್ನು ಸ್ಥಳೀಯವಾಗಿ ಚಲಾಯಿಸಿ, ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್ ಆಗಿ Microsoft Foundry ಗೆ ನಿಯೋಜಿಸಿ, ಅಥವಾ ಅದನ್ನು Foundry ಪ್ರಾಂಪ್ಟ್ ಏಜೆಂಟ್‌ಗೆ ಸಂಪರ್ಕಿಸಿ. ಪ್ರಾಂಪ್ಟ್ ಏಜೆಂಟ್ ಬಳಸಿದರೆ Foundry ಆ ಏಜೆಂಟ್‌ನ ಸಂಯೋಜನೆಯನ್ನು ಚಲಾಯಿಸುತ್ತದೆ; ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್ ಅನ್ನು ನಿಯೋಜಿಸಿದರೆ, Foundry ಹೋಸ್ಟಿಂಗ್ ಅನ್ನು ನಿರ್ವಹಿಸುವಾಗ ನಿಮ್ಮ ಕೋಡ್ ಸಂಯೋಜನೆಯ ಮಾಲೀಕತ್ವ ಹೊಂದಿರುತ್ತದೆ. ಇವುಗಳನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿ ಅರ್ಥಮಾಡಿಕೊಳ್ಳಲು [ಪಾಠ 02 ರಲ್ಲಿ Microsoft ಏಜೆಂಟ್ ಪ್ರಕಾರಗಳ ಸಂಕ್ಷಿಪ್ತ ಪರಿಚಯ](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) ನಿಮ್ಮ ಫ್ರೇಮ್‌ವರ್ಕ್ ಆಯ್ಕೆಯನ್ನು ರನ್‌ಟೈಮ್ ಮತ್ತು ಹೋಸ್ಟಿಂಗ್ ಆಯ್ಕೆಗಳಿಂದ ಪ್ರತ್ಯೇಕಿಸಿ.

## Microsoft Agent Framework ನ ಪ್ರಮುಖ ಪರಿಕಲ್ಪನೆಗಳು

### ಏಜೆಂಟ್‌ಗಳು

![Agent Framework](../../../translated_images/kn/agent-components.410a06daf87b4fef.webp)

**ಏಜೆಂಟ್‌ಗಳನ್ನು ರಚಿಸುವುದು**

ಏಜೆಂಟ್ ರಚನೆಗಾಗಿ ಇನ್‌ಫರೆನ್ಸ್ ಸೇವೆಯನ್ನು ವ್ಯಾಖ್ಯಾನಿಸಬೇಕು (LLM ಪೂರೈಕೆದಾರ), ಒಂದು
AI ಏಜೆಂಟ್ ಅನುಸರಿಸಬೇಕಾದ ಸೂಚನೆಗಳ ಸಮೂಹ ಮತ್ತು ಅದಕ್ಕೆ ನಿಯೋಜಿಸಲಾದ `name`.
ಕೋರ್ಸ್ ಅವಲಂಬನೆಗಳನ್ನು ಸ್ಥಾಪಿಸಿ, ನಿಮ್ಮ Microsoft Foundry ಯೋಜನೆಯನ್ನು ಸಂರಚಿಸಿ
ಇದನ್ನು ಬಳಸಿ [ಕೋರ್ಸ್ ಸೆಟಪ್ ಮಾರ್ಗದರ್ಶಿ](../00-course-setup/README.md) ಚಲಾಯಿಸುವ ಮೊದಲು
ಈ ಉದಾಹರಣೆಗಳನ್ನು.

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

ಸ್ವತಂತ್ರ Azure OpenAI ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಾಗಿ, ನೋಡಿ [ಪಾಠ 2 ರ Azure OpenAI ಮಾದರಿ](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
ನೀವು OpenAI ಯನ್ನೂ ಬಳಸುತ್ತಿದ್ದರೆ, ನಿಮ್ಮ ಪರಿಸರದಲ್ಲಿ ಹೊಂದಿಸಿ `OPENAI_API_KEY` . `OpenAIChatClient`
Responses API ಅನ್ನು ಬಳಸುತ್ತದೆ ಮತ್ತು `OpenAIChatCompletionClient` Chat Completions API ಅನ್ನು ಬಳಸುತ್ತದೆ.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

OpenAI-ಹೊಂದಾಣಿಕೆಯ Chat Completions ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಾಗಿ, ಅದರ ಮೂಲ URL ಮತ್ತು ಮಾದರಿಯನ್ನು ಸೂಚಿಸಿ.
ಈ [MiniMax](https://platform.minimaxi.com/) ಉದಾಹರಣೆಗೆ ಇದೂ ಅಗತ್ಯವಿದೆ `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A ಪ್ರೋಟೋಕಾಲ್ ಬಳಸುವ ರಿಮೋಟ್ ಏಜೆಂಟ್‌ಗಳಿಗಾಗಿ, ನೋಡಿ [ಪಾಠ 11 ರ A2A ಮಾದರಿ](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**ಏಜೆಂಟ್‌ಗಳನ್ನು ಚಲಾಯಿಸುವುದು**

ಬಳಸಿ `agent.run()` ಸಂಪೂರ್ಣ ಪ್ರತಿಕ್ರಿಯೆಗಾಗಿ. ನವೀಕರಣಗಳು ಬಂದ ತಕ್ಷಣ ಪಡೆಯಲು,
ಇವುಗಳ ಮೇಲೆ ಪುನರಾವರ್ತಿಸಿ `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

ಪ್ರತಿಯೊಂದು ಏಜೆಂಟ್ ರನ್‌ನಲ್ಲೂ ಇಂತಹ ನಿಯತಾಂಕಗಳನ್ನು ಕಸ್ಟಮೈಸ್ ಮಾಡುವ ಆಯ್ಕೆಗಳಿರಬಹುದು `max_tokens` ಏಜೆಂಟ್ ಬಳಸುವ `tools` ಆ ಏಜೆಂಟ್ ಕರೆ ಮಾಡಬಹುದಾದ `model` ಏಜೆಂಟ್‌ಗಾಗಿ ಬಳಸುವ

ಬಳಕೆದಾರರ ಕಾರ್ಯವನ್ನು ಪೂರ್ಣಗೊಳಿಸಲು ನಿರ್ದಿಷ್ಟ ಮಾದರಿಗಳು ಅಥವಾ ಉಪಕರಣಗಳು ಅಗತ್ಯವಿರುವ ಸಂದರ್ಭಗಳಲ್ಲಿ ಇದು ಉಪಯುಕ್ತವಾಗಿದೆ.

**ಉಪಕರಣಗಳು**

ಏಜೆಂಟ್ ಅನ್ನು ವ್ಯಾಖ್ಯಾನಿಸುವಾಗಲೇ ಉಪಕರಣಗಳನ್ನು ವ್ಯಾಖ್ಯಾನಿಸಬಹುದು:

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

ಏಜೆಂಟ್ ಅನ್ನು ಚಲಾಯಿಸುವಾಗಲೂ ವ್ಯಾಖ್ಯಾನಿಸಬಹುದು:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**ಏಜೆಂಟ್ ಸೆಷನ್‌ಗಳು**

ಬಳಸಿ `agent.create_session()` ಮತ್ತು ಪ್ರತಿಯೊಂದು ರನ್‌ಗೂ ಅದೇ ಸೆಷನ್ ಅನ್ನು ಹಸ್ತಾಂತರಿಸಿ; ಇದರಿಂದ
ಸಂಭಾಷಣೆಯ ಸ್ಥಿತಿ ಮುಂದಿನ ಹಂತಗಳಲ್ಲೂ ಉಳಿಯುತ್ತದೆ. ಸೆಷನ್ ಇಲ್ಲದ ರನ್ ತನ್ನ ಸಂದರ್ಭವನ್ನು
ನಂತರದ ರನ್‌ನೊಂದಿಗೆ ಹಂಚಿಕೊಳ್ಳುವುದಿಲ್ಲ.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

ನಂತರ ಬಳಸಲು ಸೆಷನ್ ಅನ್ನು ಸರಣಿ ರೂಪಕ್ಕೆ ಪರಿವರ್ತಿಸಿ ಸಂಗ್ರಹಿಸಬಹುದು:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**ಏಜೆಂಟ್ ಮಿಡಲ್‌ವೇರ್**

ಬಳಕೆದಾರರ ಕಾರ್ಯಗಳನ್ನು ಪೂರ್ಣಗೊಳಿಸಲು ಏಜೆಂಟ್‌ಗಳು ಉಪಕರಣಗಳು ಮತ್ತು LLM ಗಳೊಂದಿಗೆ ಸಂವಹನ ನಡೆಸುತ್ತವೆ. ಕೆಲವು ಸಂದರ್ಭಗಳಲ್ಲಿ, ಈ ಸಂವಹನಗಳ ನಡುವೆ ಕ್ರಿಯೆಗಳನ್ನು ನಡೆಸಲು ಅಥವಾ ಅವುಗಳನ್ನು ಗಮನಿಸಲು ನಾವು ಬಯಸುತ್ತೇವೆ. ಏಜೆಂಟ್ ಮಿಡಲ್‌ವೇರ್ ಇದನ್ನು ಈ ಮೂಲಕ ಸಾಧ್ಯವಾಗಿಸುತ್ತದೆ:

*ಫಂಕ್ಷನ್ ಮಿಡಲ್‌ವೇರ್*

ಈ ಮಿಡಲ್‌ವೇರ್ ಏಜೆಂಟ್ ಮತ್ತು ಅದು ಕರೆ ಮಾಡುವ ಫಂಕ್ಷನ್ ಉಪಕರಣದ ನಡುವೆ ಕ್ರಿಯೆಯನ್ನು ನಡೆಸಲು ನಮಗೆ ಅವಕಾಶ ನೀಡುತ್ತದೆ. ಫಂಕ್ಷನ್ ಕರೆಯನ್ನು ಲಾಗ್ ಮಾಡಬೇಕಾದ ಸಂದರ್ಭ ಇದಕ್ಕೆ ಒಂದು ಉದಾಹರಣೆ./ಅದು ಕರೆ ಮಾಡಲಿರುವ ಫಂಕ್ಷನ್ ಉಪಕರಣದ ನಡುವೆ ಕ್ರಿಯೆಯನ್ನು ನಡೆಸಲು ಈ ಮಿಡಲ್‌ವೇರ್ ಅವಕಾಶ ನೀಡುತ್ತದೆ. ಫಂಕ್ಷನ್ ಕರೆಯನ್ನು ಲಾಗ್ ಮಾಡಲು ಬಯಸುವ ಸಂದರ್ಭ ಇದಕ್ಕೆ ಒಂದು ಉದಾಹರಣೆ.

ಕೆಳಗಿನ ಕೋಡ್‌ನಲ್ಲಿ `next` ಮುಂದಿನ ಮಿಡಲ್‌ವೇರ್ ಅನ್ನು ಕರೆಯಬೇಕೇ ಅಥವಾ ನಿಜವಾದ ಫಂಕ್ಷನ್ ಅನ್ನು ಕರೆಯಬೇಕೇ ಎಂದು ನಿರ್ಧರಿಸುತ್ತದೆ.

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

*ಚಾಟ್ ಮಿಡಲ್‌ವೇರ್*

ಈ ಮಿಡಲ್‌ವೇರ್ ಏಜೆಂಟ್ ಮತ್ತು LLM ಗೆ ಕಳುಹಿಸುವ ವಿನಂತಿಗಳ ನಡುವೆ ಕ್ರಿಯೆಯನ್ನು ನಡೆಸಲು ಅಥವಾ ಲಾಗ್ ಮಾಡಲು ಅವಕಾಶ ನೀಡುತ್ತದೆ.

ಇದರಲ್ಲಿ ಈ ರೀತಿಯ ಪ್ರಮುಖ ಮಾಹಿತಿ ಇರುತ್ತದೆ: `messages` AI ಸೇವೆಗೆ ಕಳುಹಿಸಲಾಗುತ್ತಿರುವವು.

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

**ಏಜೆಂಟ್ ಮೆಮೊರಿ**

ಹಿಂದಿನ `Agentic Memory` ಪಾಠದಲ್ಲಿ ಚರ್ಚಿಸಿದಂತೆ, ವಿಭಿನ್ನ ಸಂದರ್ಭಗಳಲ್ಲಿ ಏಜೆಂಟ್ ಕಾರ್ಯನಿರ್ವಹಿಸಲು ಮೆಮೊರಿ ಒಂದು ಪ್ರಮುಖ ಅಂಶವಾಗಿದೆ. MAF ಹಲವಾರು ವಿಭಿನ್ನ ರೀತಿಯ ಮೆಮೊರಿಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ:

*ಇನ್-ಮೆಮೊರಿ ಸಂಗ್ರಹಣೆ*

ಅಪ್ಲಿಕೇಶನ್ ರನ್‌ಟೈಮ್ ಸಮಯದಲ್ಲಿ ಸೆಷನ್‌ಗಳಲ್ಲಿ ಸಂಗ್ರಹವಾಗುವ ಮೆಮೊರಿ ಇದು.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*ಶಾಶ್ವತ ಸಂದೇಶಗಳು*

ವಿಭಿನ್ನ ಸೆಷನ್‌ಗಳಾದ್ಯಂತ ಸಂಭಾಷಣೆಯ ಇತಿಹಾಸವನ್ನು ಸಂಗ್ರಹಿಸಲು ಈ ಮೆಮೊರಿಯನ್ನು ಬಳಸಲಾಗುತ್ತದೆ. ಇದನ್ನು ಹೀಗೆ ವ್ಯಾಖ್ಯಾನಿಸಲಾಗುತ್ತದೆ `chat_message_store_factory` :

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

*ಡೈನಾಮಿಕ್ ಮೆಮೊರಿ*

ಏಜೆಂಟ್‌ಗಳನ್ನು ಚಲಾಯಿಸುವ ಮೊದಲು ಈ ಮೆಮೊರಿಯನ್ನು ಸಂದರ್ಭಕ್ಕೆ ಸೇರಿಸಲಾಗುತ್ತದೆ. ಈ ಮೆಮೊರಿಗಳನ್ನು mem0 ನಂತಹ ಬಾಹ್ಯ ಸೇವೆಗಳಲ್ಲಿ ಸಂಗ್ರಹಿಸಬಹುದು:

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

**ಏಜೆಂಟ್ ವೀಕ್ಷಣೀಯತೆ**

ವಿಶ್ವಾಸಾರ್ಹ ಮತ್ತು ನಿರ್ವಹಿಸಬಹುದಾದ ಏಜೆಂಟಿಕ್ ವ್ಯವಸ್ಥೆಗಳನ್ನು ನಿರ್ಮಿಸಲು ವೀಕ್ಷಣೀಯತೆ ಮುಖ್ಯವಾಗಿದೆ. ಉತ್ತಮ ವೀಕ್ಷಣೀಯತೆಗಾಗಿ MAF OpenTelemetry ಜೊತೆಗೆ ಸಂಯೋಜನೆಗೊಂಡು ಟ್ರೇಸ್‌ಗಳು ಮತ್ತು ಮೀಟರ್‌ಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ.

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

### ವರ್ಕ್‌ಫ್ಲೋಗಳು

ಕಾರ್ಯವನ್ನು ಪೂರ್ಣಗೊಳಿಸಲು ಪೂರ್ವನಿರ್ಧರಿತ ಹಂತಗಳನ್ನು ಹೊಂದಿರುವ ಮತ್ತು ಆ ಹಂತಗಳಲ್ಲಿ AI ಏಜೆಂಟ್‌ಗಳನ್ನು ಘಟಕಗಳಾಗಿ ಸೇರಿಸುವ ವರ್ಕ್‌ಫ್ಲೋಗಳನ್ನು MAF ಒದಗಿಸುತ್ತದೆ.

ಉತ್ತಮ ನಿಯಂತ್ರಣ ಹರಿವಿಗೆ ಅವಕಾಶ ನೀಡುವ ವಿಭಿನ್ನ ಘಟಕಗಳಿಂದ ವರ್ಕ್‌ಫ್ಲೋಗಳು ರೂಪುಗೊಳ್ಳುತ್ತವೆ. ವರ್ಕ್‌ಫ್ಲೋಗಳು ಇದಕ್ಕೂ ಅವಕಾಶ ನೀಡುತ್ತವೆ **ಬಹು-ಏಜೆಂಟ್ ಸಂಯೋಜನೆ** ಮತ್ತು **ಚೆಕ್‌ಪಾಯಿಂಟಿಂಗ್** ವರ್ಕ್‌ಫ್ಲೋ ಸ್ಥಿತಿಗಳನ್ನು ಉಳಿಸಲು.

ವರ್ಕ್‌ಫ್ಲೋದ ಪ್ರಮುಖ ಘಟಕಗಳು:

**ಎಕ್ಸಿಕ್ಯೂಟರ್‌ಗಳು**

ಎಕ್ಸಿಕ್ಯೂಟರ್‌ಗಳು ಇನ್‌ಪುಟ್ ಸಂದೇಶಗಳನ್ನು ಸ್ವೀಕರಿಸಿ, ತಮಗೆ ನಿಯೋಜಿಸಲಾದ ಕಾರ್ಯಗಳನ್ನು ನಿರ್ವಹಿಸಿ, ನಂತರ ಔಟ್‌ಪುಟ್ ಸಂದೇಶವನ್ನು ರಚಿಸುತ್ತವೆ. ಇದರಿಂದ ದೊಡ್ಡ ಕಾರ್ಯವನ್ನು ಪೂರ್ಣಗೊಳಿಸುವತ್ತ ವರ್ಕ್‌ಫ್ಲೋ ಮುಂದುವರಿಯುತ್ತದೆ. ಎಕ್ಸಿಕ್ಯೂಟರ್‌ಗಳು AI ಏಜೆಂಟ್ ಆಗಿರಬಹುದು ಅಥವಾ ಕಸ್ಟಮ್ ಲಾಜಿಕ್ ಆಗಿರಬಹುದು.

**ಎಡ್ಜ್‌ಗಳು**

ವರ್ಕ್‌ಫ್ಲೋದಲ್ಲಿ ಸಂದೇಶಗಳ ಹರಿವನ್ನು ವ್ಯಾಖ್ಯಾನಿಸಲು ಎಡ್ಜ್‌ಗಳನ್ನು ಬಳಸಲಾಗುತ್ತದೆ. ಅವು ಹೀಗಿರಬಹುದು:

*ನೇರ ಎಡ್ಜ್‌ಗಳು* - ಎಕ್ಸಿಕ್ಯೂಟರ್‌ಗಳ ನಡುವಿನ ಸರಳ ಒಂದರಿಂದ ಒಂದಕ್ಕೆ ಸಂಪರ್ಕಗಳು:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*ಷರತ್ತುಬದ್ಧ ಎಡ್ಜ್‌ಗಳು* - ನಿರ್ದಿಷ್ಟ ಷರತ್ತು ಪೂರೈಸಿದ ನಂತರ ಸಕ್ರಿಯಗೊಳ್ಳುತ್ತವೆ. ಉದಾಹರಣೆಗೆ, ಹೋಟೆಲ್ ಕೊಠಡಿಗಳು ಲಭ್ಯವಿಲ್ಲದಿದ್ದರೆ, ಎಕ್ಸಿಕ್ಯೂಟರ್ ಇತರ ಆಯ್ಕೆಗಳನ್ನು ಸೂಚಿಸಬಹುದು.

*Switch-case ಎಡ್ಜ್‌ಗಳು* - ವ್ಯಾಖ್ಯಾನಿಸಿದ ಷರತ್ತುಗಳ ಆಧಾರದ ಮೇಲೆ ಸಂದೇಶಗಳನ್ನು ವಿಭಿನ್ನ ಎಕ್ಸಿಕ್ಯೂಟರ್‌ಗಳಿಗೆ ರವಾನಿಸುತ್ತವೆ. ಉದಾಹರಣೆಗೆ, ಪ್ರಯಾಣಿಕ ಗ್ರಾಹಕರಿಗೆ ಆದ್ಯತೆಯ ಪ್ರವೇಶವಿದ್ದರೆ, ಅವರ ಕಾರ್ಯಗಳನ್ನು ಮತ್ತೊಂದು ವರ್ಕ್‌ಫ್ಲೋ ಮೂಲಕ ನಿರ್ವಹಿಸಬಹುದು.

*ಫ್ಯಾನ್-ಔಟ್ ಎಡ್ಜ್‌ಗಳು* - ಒಂದು ಸಂದೇಶವನ್ನು ಹಲವು ಗುರಿಗಳಿಗೆ ಕಳುಹಿಸುತ್ತವೆ.

*ಫ್ಯಾನ್-ಇನ್ ಎಡ್ಜ್‌ಗಳು* - ವಿಭಿನ್ನ ಎಕ್ಸಿಕ್ಯೂಟರ್‌ಗಳಿಂದ ಹಲವು ಸಂದೇಶಗಳನ್ನು ಸಂಗ್ರಹಿಸಿ ಒಂದೇ ಗುರಿಗೆ ಕಳುಹಿಸುತ್ತವೆ.

**ಈವೆಂಟ್‌ಗಳು**

ವರ್ಕ್‌ಫ್ಲೋಗಳ ಉತ್ತಮ ವೀಕ್ಷಣೀಯತೆಗಾಗಿ, ಕಾರ್ಯನಿರ್ವಹಣೆಗೆ ಸಂಬಂಧಿಸಿದ ಅಂತರ್ನಿರ್ಮಿತ ಈವೆಂಟ್‌ಗಳನ್ನು MAF ಒದಗಿಸುತ್ತದೆ; ಅವುಗಳಲ್ಲಿ ಇವು ಸೇರಿವೆ:

- `WorkflowStartedEvent`  - ವರ್ಕ್‌ಫ್ಲೋ ಕಾರ್ಯನಿರ್ವಹಣೆ ಪ್ರಾರಂಭವಾಗುತ್ತದೆ
- `WorkflowOutputEvent` - ವರ್ಕ್‌ಫ್ಲೋ ಔಟ್‌ಪುಟ್ ನೀಡುತ್ತದೆ
- `WorkflowErrorEvent` - ವರ್ಕ್‌ಫ್ಲೋದಲ್ಲಿ ದೋಷ ಸಂಭವಿಸುತ್ತದೆ
- `ExecutorInvokeEvent`  - ಎಕ್ಸಿಕ್ಯೂಟರ್ ಪ್ರಕ್ರಿಯೆ ಆರಂಭಿಸುತ್ತದೆ
- `ExecutorCompleteEvent`  - ಎಕ್ಸಿಕ್ಯೂಟರ್ ಪ್ರಕ್ರಿಯೆಯನ್ನು ಪೂರ್ಣಗೊಳಿಸುತ್ತದೆ
- `RequestInfoEvent` - ವಿನಂತಿಯನ್ನು ನೀಡಲಾಗುತ್ತದೆ

## ಸುಧಾರಿತ MAF ಮಾದರಿಗಳು

ಮೇಲಿನ ವಿಭಾಗಗಳು Microsoft Agent Framework ನ ಪ್ರಮುಖ ಪರಿಕಲ್ಪನೆಗಳನ್ನು ಒಳಗೊಂಡಿವೆ. ಹೆಚ್ಚು ಸಂಕೀರ್ಣ ಏಜೆಂಟ್‌ಗಳನ್ನು ನಿರ್ಮಿಸುವಾಗ, ಪರಿಗಣಿಸಬೇಕಾದ ಕೆಲವು ಸುಧಾರಿತ ಮಾದರಿಗಳು ಇಲ್ಲಿವೆ:

- **ಮಿಡಲ್‌ವೇರ್ ಸಂಯೋಜನೆ**: ಹಲವು ಮಿಡಲ್‌ವೇರ್ ಹ್ಯಾಂಡ್ಲರ್‌ಗಳನ್ನು ಸರಪಳಿಯಾಗಿ ಜೋಡಿಸಿ (ಲಾಗಿಂಗ್, ದೃಢೀಕರಣ, ದರ ಮಿತಿ) ಫಂಕ್ಷನ್ ಮತ್ತು ಚಾಟ್ ಮಿಡಲ್‌ವೇರ್ ಬಳಸಿ ಏಜೆಂಟ್‌ನ ವರ್ತನೆಯ ಮೇಲೆ ನಿಖರ ನಿಯಂತ್ರಣ ಸಾಧಿಸಿ.
- **ವರ್ಕ್‌ಫ್ಲೋ ಚೆಕ್‌ಪಾಯಿಂಟಿಂಗ್**: ದೀರ್ಘಕಾಲ ನಡೆಯುವ ಏಜೆಂಟ್ ಪ್ರಕ್ರಿಯೆಗಳನ್ನು ಉಳಿಸಲು ಮತ್ತು ಪುನರಾರಂಭಿಸಲು ವರ್ಕ್‌ಫ್ಲೋ ಈವೆಂಟ್‌ಗಳು ಹಾಗೂ ಸರಣೀಕರಣವನ್ನು ಬಳಸಿ.
- **ಡೈನಾಮಿಕ್ ಉಪಕರಣ ಆಯ್ಕೆ**: ಪ್ರತಿ ಪ್ರಶ್ನೆಗೆ ಸಂಬಂಧಿತ ಉಪಕರಣಗಳನ್ನು ಮಾತ್ರ ತೋರಿಸಲು, ಉಪಕರಣಗಳ ವಿವರಣೆಗಳ ಮೇಲಿನ RAG ಅನ್ನು MAF ನ ಉಪಕರಣ ನೋಂದಣಿಯೊಂದಿಗೆ ಸಂಯೋಜಿಸಿ.
- **ಬಹು-ಏಜೆಂಟ್ ಹಸ್ತಾಂತರ**: ವಿಶೇಷ ಏಜೆಂಟ್‌ಗಳ ನಡುವಿನ ಹಸ್ತಾಂತರಗಳನ್ನು ಸಂಯೋಜಿಸಲು ವರ್ಕ್‌ಫ್ಲೋ ಎಡ್ಜ್‌ಗಳು ಮತ್ತು ಷರತ್ತುಬದ್ಧ ರವಾನೆಯನ್ನು ಬಳಸಿ.

## LangChain ಏಜೆಂಟ್‌ಗಳನ್ನು ಹೋಸ್ಟ್ ಮಾಡುವುದು / Microsoft Foundry ನಲ್ಲಿ LangGraph ಏಜೆಂಟ್‌ಗಳು

Microsoft Agent Framework **ಫ್ರೇಮ್‌ವರ್ಕ್‌ಗಳ ನಡುವೆ ಪರಸ್ಪರ ಕಾರ್ಯನಿರ್ವಹಿಸಬಲ್ಲದು** — MAF ಬಳಸಿ ಬರೆದ ಏಜೆಂಟ್‌ಗಳಿಗೆ ಮಾತ್ರ ನೀವು ಸೀಮಿತವಾಗಿಲ್ಲ. ನೀವು ಈಗಾಗಲೇ ಏಜೆಂಟ್ ಅನ್ನು ನಿರ್ಮಿಸಿದ್ದರೆ **LangChain** ಅಥವಾ **LangGraph**, ಅದನ್ನು ಹೀಗೆ ಚಲಾಯಿಸಬಹುದು **Microsoft Foundry ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್** ಇದರಿಂದ ನಿಮ್ಮ ಏಜೆಂಟ್‌ನ ಲಾಜಿಕ್ LangGraph ನಲ್ಲೇ ಉಳಿಯುವಾಗ, Foundry ರನ್‌ಟೈಮ್, ಸೆಷನ್‌ಗಳು, ಸ್ಕೇಲಿಂಗ್, ಐಡೆಂಟಿಟಿ ಮತ್ತು ಪ್ರೋಟೋಕಾಲ್ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳನ್ನು ನಿಮಗಾಗಿ ನಿರ್ವಹಿಸುತ್ತದೆ.

ಇದನ್ನು ಈ ಮೂಲಕ ಮಾಡಲಾಗುತ್ತದೆ `langchain_azure_ai.agents.hosting` ಪ್ಯಾಕೇಜ್; ಇದು Foundry ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್‌ಗಳು ಬಳಸುವ ಅದೇ ಪ್ರೋಟೋಕಾಲ್‌ಗಳ ಮೂಲಕ ಕಂಪೈಲ್ ಮಾಡಿದ LangGraph ಗ್ರಾಫ್ ಅನ್ನು ಬಹಿರಂಗಪಡಿಸುತ್ತದೆ.

**1. ಹೋಸ್ಟಿಂಗ್ ಹೆಚ್ಚುವರಿ ಘಟಕವನ್ನು ಸ್ಥಾಪಿಸಿ:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

ಈ `hosting` ಹೆಚ್ಚುವರಿ ಘಟಕವು Foundry ಪ್ರೋಟೋಕಾಲ್ ಲೈಬ್ರರಿಗಳನ್ನು ಸ್ಥಾಪಿಸುತ್ತದೆ: `azure-ai-agentserver-responses` (OpenAI-ಹೊಂದಾಣಿಕೆಯ `/responses` ಎಂಡ್‌ಪಾಯಿಂಟ್) ಮತ್ತು `azure-ai-agentserver-invocations` (ಸಾಮಾನ್ಯ `/invocations` ಎಂಡ್‌ಪಾಯಿಂಟ್).

**2. ಹೋಸ್ಟಿಂಗ್ ಪ್ರೋಟೋಕಾಲ್ ಆಯ್ಕೆಮಾಡಿ:**

| ಪ್ರೋಟೋಕಾಲ್ | ಹೋಸ್ಟ್ ಕ್ಲಾಸ್ | ಎಂಡ್‌ಪಾಯಿಂಟ್ | ಯಾವಾಗ ಬಳಸಬೇಕು |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | ನಿಮಗೆ OpenAI-ಹೊಂದಾಣಿಕೆಯ ಚಾಟ್, ಸ್ಟ್ರೀಮಿಂಗ್, ಪ್ರತಿಕ್ರಿಯೆ ಇತಿಹಾಸ ಮತ್ತು ಸಂಭಾಷಣೆ ಥ್ರೆಡಿಂಗ್ ಬೇಕಾದರೆ — ಸಂಭಾಷಣಾತ್ಮಕ ಏಜೆಂಟ್‌ಗಳಿಗೆ ಶಿಫಾರಸು ಮಾಡಲಾದ ಡೀಫಾಲ್ಟ್ ಆಯ್ಕೆ. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | ನಿಮಗೆ ಕಸ್ಟಮ್ JSON ರಚನೆ, ವೆಬ್‌ಹುಕ್‌ನಂತಹ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಅಥವಾ ಸಂಭಾಷಣಾತ್ಮಕವಲ್ಲದ ಪ್ರಕ್ರಿಯೆ ಬೇಕಾದರೆ. |

ಏಕೆಂದರೆ **Responses API ಎಂಬುದು Foundry ಯಲ್ಲಿ ಏಜೆಂಟ್-ಶೈಲಿಯ ಅಭಿವೃದ್ಧಿಗಾಗಿ ಬಳಸುವ ಪ್ರಾಥಮಿಕ API ಆಗಿದೆ**, ಆದ್ದರಿಂದ ಬಹುತೇಕ ಏಜೆಂಟ್‌ಗಳಿಗೆ ಇದರಿಂದ ಪ್ರಾರಂಭಿಸಿ `ResponsesHostServer` .

**3. ಪರಿಸರ ವೇರಿಯಬಲ್‌ಗಳನ್ನು ಸಂರಚಿಸಿ** (`az login` ಮೊದಲು, ಇದರಿಂದ `DefaultAzureCredential` ದೃಢೀಕರಿಸಬಹುದು):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

ಏಜೆಂಟ್ ನಂತರ Foundry ಯಲ್ಲಿ ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್ ಆಗಿ ಕಾರ್ಯನಿರ್ವಹಿಸಿದಾಗ, ಪ್ಲಾಟ್‌ಫಾರ್ಮ್ ಇದನ್ನು ಸೇರಿಸುತ್ತದೆ `FOUNDRY_PROJECT_ENDPOINT` ಸ್ವಯಂಚಾಲಿತವಾಗಿ.

**4. Responses ಪ್ರೋಟೋಕಾಲ್ ಮೂಲಕ LangGraph ಏಜೆಂಟ್ ಅನ್ನು ಬಹಿರಂಗಪಡಿಸಿ:**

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

ಇದನ್ನು ಸ್ಥಳೀಯವಾಗಿ ಚಲಾಯಿಸಿ `python main.py`, ನಂತರ ಇದಕ್ಕೆ Responses ವಿನಂತಿಯನ್ನು ಕಳುಹಿಸಿ `http://localhost:8088/responses`.

**ಪ್ರಮುಖ ನಡವಳಿಕೆಗಳು:**

- **ಸಂಭಾಷಣೆಗಳು**: ಕ್ಲೈಂಟ್‌ಗಳು ಇದನ್ನು ಹಸ್ತಾಂತರಿಸುವ ಮೂಲಕ ಸಂಭಾಷಣೆಯನ್ನು ಮುಂದುವರಿಸುತ್ತವೆ `previous_response_id` ಅಥವಾ ಒಂದು `conversation` ID. ನಿಮ್ಮ ಗ್ರಾಫ್ ಅನ್ನು LangGraph ಚೆಕ್‌ಪಾಯಿಂಟರ್‌ನೊಂದಿಗೆ ಕಂಪೈಲ್ ಮಾಡಿದರೆ, Foundry ಸಂಭಾಷಣೆಯ ಸ್ಥಿತಿಯನ್ನು ಚೆಕ್‌ಪಾಯಿಂಟ್‌ಗೆ ಜೋಡಿಸುತ್ತದೆ (ಉತ್ಪಾದನಾ ಪರಿಸರದಲ್ಲಿ ದೋಷಸಹಿಷ್ಣು ಚೆಕ್‌ಪಾಯಿಂಟರ್ ಬಳಸಿ; `MemorySaver` ಸ್ಥಳೀಯ ಪರೀಕ್ಷೆಗೆ ಸಾಕಾಗುತ್ತದೆ).
- **ಮಾನವ-ಪರಿಶೀಲನೆ**: ನಿಮ್ಮ ಗ್ರಾಫ್ LangGraph ಅನ್ನು ಬಳಸಿದರೆ `interrupt()`, `ResponsesHostServer` ಬಾಕಿ ಇರುವ ಇಂಟರಪ್ಟ್ ಅನ್ನು Responses ಆಗಿ ಬಹಿರಂಗಪಡಿಸುತ್ತದೆ `function_call` / `mcp_approval_request` ಐಟಂ; ಕ್ಲೈಂಟ್‌ಗಳು ಹೊಂದಿಕೆಯಾಗುವದನ್ನು ಹಸ್ತಾಂತರಿಸಿ ಪುನರಾರಂಭಿಸುತ್ತವೆ `function_call_output` / `mcp_approval_response`.
- **Foundry ಗೆ ನಿಯೋಜಿಸಿ**: ಈ ಸ್ಥಳೀಯ `ResponsesHostServer` ಉದಾಹರಣೆ ಸ್ವತಃ Foundry ನಿಯೋಜನೆ ಟೆಂಪ್ಲೇಟ್ ಅಲ್ಲ. ನಿಜವಾದ ನಿಯೋಜನೆಗಾಗಿ, ಪ್ರಸ್ತುತದ ಸೂಚನೆಗಳನ್ನು ಅನುಸರಿಸಿ [ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್‌ನ ತ್ವರಿತ ಪ್ರಾರಂಭ ಮಾರ್ಗದರ್ಶಿ](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), ಅದರ LangChain ಆಯ್ಕೆಮಾಡಿ/LangGraph ಮಾರ್ಗ, ಮತ್ತು ನಿರ್ವಹಿಸಲ್ಪಡುವುದನ್ನು ಬಳಸಿ [Foundry ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್ ಮಾದರಿ](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). ನಿಯೋಜನೆಗೆ **Foundry Project Manager** ಪಾತ್ರ ಮತ್ತು ಯೋಜನೆಗೆ ಸಂಬಂಧಿಸಿದ ಹೆಚ್ಚುವರಿ ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು ಅಗತ್ಯವಿವೆ; ಸಂಪನ್ಮೂಲಗಳನ್ನು ಒದಗಿಸುವ ಮೊದಲು ಟೆಂಪ್ಲೇಟ್ ಪರಿಶೀಲಿಸಿ.

ಈ ಉದಾಹರಣೆಯ ರನ್ ಮಾಡಬಹುದಾದ ಸ್ಥಳೀಯ ಆವೃತ್ತಿ [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) ನಲ್ಲಿ ಲಭ್ಯವಿದೆ. Invocations ಪ್ರೋಟೋಕಾಲ್, ಕಸ್ಟಮ್ ವಿನಂತಿ ಸ್ಕೀಮಾಗಳು ಮತ್ತು ದೋಷನಿವಾರಣೆ ಸೇರಿದಂತೆ ಸಂಪೂರ್ಣ LangGraph ಹೋಸ್ಟಿಂಗ್ ಮಾರ್ಗದರ್ಶಿಗಾಗಿ, [LangGraph ಏಜೆಂಟ್‌ಗಳನ್ನು Foundry ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್‌ಗಳಾಗಿ ಹೋಸ್ಟ್ ಮಾಡಿ](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents) ನೋಡಿ.

## ಕೋಡ್ ಮಾದರಿಗಳು 

Microsoft Agent Framework ಗಾಗಿ ಕೋಡ್ ಮಾದರಿಗಳನ್ನು ಈ ರೆಪೊಸಿಟರಿಯಲ್ಲಿ `xx-python-agent-framework` ಮತ್ತು `xx-dotnet-agent-framework` ಫೈಲ್‌ಗಳ ಅಡಿಯಲ್ಲಿ ಕಾಣಬಹುದು.

## Microsoft Agent Framework ಕುರಿತು ಇನ್ನಷ್ಟು ಪ್ರಶ್ನೆಗಳಿವೆಯೇ?

ಇತರ ಕಲಿಯುವವರನ್ನು ಭೇಟಿಯಾಗಲು, ಕಚೇರಿ ಸಮಯದ ಕಾರ್ಯಕ್ರಮಗಳಲ್ಲಿ ಭಾಗವಹಿಸಲು ಮತ್ತು ನಿಮ್ಮ AI ಏಜೆಂಟ್‌ಗಳ ಪ್ರಶ್ನೆಗಳಿಗೆ ಉತ್ತರ ಪಡೆಯಲು [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ಗೆ ಸೇರಿ.
## ಹಿಂದಿನ ಪಾಠ

[AI ಏಜೆಂಟ್‌ಗಳಿಗಾಗಿ ಮೆಮೊರಿ](../13-agent-memory/README.md)

## ಮುಂದಿನ ಪಾಠ

[ಕಂಪ್ಯೂಟರ್ ಬಳಕೆಯ ಏಜೆಂಟ್‌ಗಳನ್ನು ನಿರ್ಮಿಸುವುದು (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->