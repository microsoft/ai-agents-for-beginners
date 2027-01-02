# Microsoft Agent Framework ಅನ್ನು ಅನ್ವೇಷಿಸುವುದು

![Agent Framework](../../../translated_images/kn/lesson-14-thumbnail.90df0065b9d234ee.webp)

### ಪರಿಚಯ

ಈ ಪಾಠದಲ್ಲಿ ನಾವು ಇವುಗಳನ್ನು ತಿಳಿಯುತ್ತೇವೆ:

- Microsoft Agent Framework ಅನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವುದು: ಪ್ರಮುಖ ವೈಶಿಷ್ಟ್ಯಗಳು ಮತ್ತು ಮೌಲ್ಯ  
- Microsoft Agent Framework‌ನ ಪ್ರಮುಖ ಪರಿಕಲ್ಪನೆಗಳನ್ನು ಅನ್ವೇಷಿಸುವುದು
- ಸುಧಾರಿತ MAF ಮಾದರಿಗಳು: ವರ್ಕ್‌ಫ್ಲೋಗಳು, ಮಿಡಲ್‌ವೇರ್ ಮತ್ತು ಮೆಮೊರಿ

## ಕಲಿಕೆಯ ಗುರಿಗಳು

ಈ ಪಾಠವನ್ನು ಪೂರ್ಣಗೊಳಿಸಿದ ನಂತರ, ನೀವು ಇವುಗಳನ್ನು ಮಾಡಲು ತಿಳಿದಿರುತ್ತೀರಿ:

- Microsoft Agent Framework ಬಳಸಿ ಉತ್ಪಾದನೆಗೆ ಸಿದ್ಧವಾದ AI ಏಜೆಂಟ್‌ಗಳನ್ನು ನಿರ್ಮಿಸುವುದು
- ನಿಮ್ಮ Agentic ಬಳಕೆಯ ಸಂದರ್ಭಗಳಿಗೆ Microsoft Agent Framework‌ನ ಪ್ರಮುಖ ವೈಶಿಷ್ಟ್ಯಗಳನ್ನು ಅನ್ವಯಿಸುವುದು
- ವರ್ಕ್‌ಫ್ಲೋಗಳು, ಮಿಡಲ್‌ವೇರ್ ಮತ್ತು ವೀಕ್ಷಣೀಯತೆ ಸೇರಿದಂತೆ ಸುಧಾರಿತ ಮಾದರಿಗಳನ್ನು ಬಳಸುವುದು

## ಕೋಡ್ ಮಾದರಿಗಳು 

ಇದಕ್ಕಾಗಿ ಕೋಡ್ ಮಾದರಿಗಳು [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) ಈ ರೆಪೊಸಿಟರಿಯಲ್ಲಿ ಇಲ್ಲಿ ಕಾಣಬಹುದು: `xx-python-agent-framework` ಮತ್ತು `xx-dotnet-agent-framework` ಫೈಲ್‌ಗಳು.

## Microsoft Agent Framework ಅನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವುದು

![Framework ಪರಿಚಯ](../../../translated_images/kn/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) AI ಏಜೆಂಟ್‌ಗಳನ್ನು ನಿರ್ಮಿಸಲು Microsoft ಒದಗಿಸುವ ಏಕೀಕೃತ ಫ್ರೇಮ್‌ವರ್ಕ್ ಆಗಿದೆ. ಉತ್ಪಾದನೆ ಮತ್ತು ಸಂಶೋಧನಾ ಪರಿಸರಗಳಲ್ಲಿ ಕಂಡುಬರುವ ವಿವಿಧ ರೀತಿಯ ಏಜೆಂಟ್ ಬಳಕೆಯ ಸಂದರ್ಭಗಳನ್ನು ನಿರ್ವಹಿಸಲು ಇದು ಹೊಂದಿಕೊಳ್ಳುವಿಕೆಯನ್ನು ಒದಗಿಸುತ್ತದೆ. ಅವುಗಳಲ್ಲಿ:

- **ಕ್ರಮಾನುಗತ ಏಜೆಂಟ್ ಸಂಯೋಜನೆ** ಹಂತ-ಹಂತದ ವರ್ಕ್‌ಫ್ಲೋಗಳು ಅಗತ್ಯವಿರುವ ಸಂದರ್ಭಗಳಲ್ಲಿ.
- **ಏಕಕಾಲೀನ ಸಂಯೋಜನೆ** ಏಜೆಂಟ್‌ಗಳು ಒಂದೇ ಸಮಯದಲ್ಲಿ ಕಾರ್ಯಗಳನ್ನು ಪೂರ್ಣಗೊಳಿಸಬೇಕಾದ ಸಂದರ್ಭಗಳಲ್ಲಿ.
- **ಗುಂಪು ಚಾಟ್ ಸಂಯೋಜನೆ** ಏಜೆಂಟ್‌ಗಳು ಒಂದು ಕಾರ್ಯದಲ್ಲಿ ಒಟ್ಟಾಗಿ ಸಹಕರಿಸಬಹುದಾದ ಸಂದರ್ಭಗಳಲ್ಲಿ.
- **ಹಸ್ತಾಂತರ ಸಂಯೋಜನೆ** ಉಪಕಾರ್ಯಗಳು ಪೂರ್ಣಗೊಳ್ಳುವಂತೆ ಏಜೆಂಟ್‌ಗಳು ಕಾರ್ಯವನ್ನು ಪರಸ್ಪರ ಹಸ್ತಾಂತರಿಸುವ ಸಂದರ್ಭಗಳಲ್ಲಿ.
- **ಮ್ಯಾಗ್ನೆಟಿಕ್ ಸಂಯೋಜನೆ** ನಿರ್ವಾಹಕ ಏಜೆಂಟ್ ಕಾರ್ಯಪಟ್ಟಿಯನ್ನು ರಚಿಸಿ ಮಾರ್ಪಡಿಸುವುದರ ಜೊತೆಗೆ, ಕಾರ್ಯವನ್ನು ಪೂರ್ಣಗೊಳಿಸಲು ಉಪಏಜೆಂಟ್‌ಗಳ ಸಮನ್ವಯವನ್ನು ನಿರ್ವಹಿಸುವ ಸಂದರ್ಭಗಳಲ್ಲಿ.

ಉತ್ಪಾದನಾ ಪರಿಸರದಲ್ಲಿ AI ಏಜೆಂಟ್‌ಗಳನ್ನು ಒದಗಿಸಲು, MAF ಈ ಕೆಳಗಿನ ವೈಶಿಷ್ಟ್ಯಗಳನ್ನೂ ಒಳಗೊಂಡಿದೆ:

- **ವೀಕ್ಷಣೀಯತೆ** OpenTelemetry ಬಳಸಿ, AI ಏಜೆಂಟ್‌ನ ಪ್ರತಿಯೊಂದು ಕ್ರಿಯೆ—ಟೂಲ್ ಬಳಕೆ, ಸಂಯೋಜನೆಯ ಹಂತಗಳು, ತಾರ್ಕಿಕ ಪ್ರಕ್ರಿಯೆಗಳು ಮತ್ತು Microsoft Foundry ಡ್ಯಾಶ್‌ಬೋರ್ಡ್‌ಗಳ ಮೂಲಕ ಕಾರ್ಯಕ್ಷಮತೆಯ ಮೇಲ್ವಿಚಾರಣೆ ಸೇರಿದಂತೆ.
- **ಸುರಕ್ಷತೆ** Microsoft Foundryಯಲ್ಲಿ ಏಜೆಂಟ್‌ಗಳನ್ನು ಸ್ಥಳೀಯವಾಗಿ ಹೋಸ್ಟ್ ಮಾಡುವ ಮೂಲಕ; ಇದರಲ್ಲಿ ಪಾತ್ರ-ಆಧಾರಿತ ಪ್ರವೇಶ, ಖಾಸಗಿ ಡೇಟಾ ನಿರ್ವಹಣೆ ಮತ್ತು ಅಂತರ್ನಿರ್ಮಿತ ವಿಷಯ ಸುರಕ್ಷತೆಯಂತಹ ಸುರಕ್ಷತಾ ನಿಯಂತ್ರಣಗಳಿವೆ.
- **ಸ್ಥಿರತೆ** ಏಜೆಂಟ್ ಥ್ರೆಡ್‌ಗಳು ಮತ್ತು ವರ್ಕ್‌ಫ್ಲೋಗಳನ್ನು ವಿರಾಮಗೊಳಿಸಬಹುದು, ಪುನರಾರಂಭಿಸಬಹುದು ಮತ್ತು ದೋಷಗಳಿಂದ ಚೇತರಿಸಿಕೊಳ್ಳಬಹುದು; ಇದರಿಂದ ದೀರ್ಘಕಾಲ ನಡೆಯುವ ಪ್ರಕ್ರಿಯೆಗಳಿಗೆ ಅವಕಾಶ ಸಿಗುತ್ತದೆ.
- **ನಿಯಂತ್ರಣ** ಮಾನವ-ಸಹಭಾಗಿತ್ವದ ವರ್ಕ್‌ಫ್ಲೋಗಳಿಗೆ ಬೆಂಬಲವಿದೆ; ಕಾರ್ಯಗಳಿಗೆ ಮಾನವ ಅನುಮೋದನೆ ಅಗತ್ಯವೆಂದು ಗುರುತಿಸಬಹುದು.

Microsoft Agent Framework ಪರಸ್ಪರ ಕಾರ್ಯಸಾಧ್ಯತೆಯ ಮೇಲೂ ಗಮನಹರಿಸುತ್ತದೆ. ಅದು ಹೀಗೆ:

- **ಕ್ಲೌಡ್-ಸ್ವತಂತ್ರವಾಗಿರುವುದು** - ಏಜೆಂಟ್‌ಗಳು ಕಂಟೇನರ್‌ಗಳಲ್ಲಿ, ಸ್ಥಳೀಯ ಸರ್ವರ್‌ಗಳಲ್ಲಿ ಮತ್ತು ಹಲವು ವಿಭಿನ್ನ ಕ್ಲೌಡ್‌ಗಳಲ್ಲಿ ಕಾರ್ಯನಿರ್ವಹಿಸಬಹುದು.
- **ಪೂರೈಕೆದಾರ-ಸ್ವತಂತ್ರವಾಗಿರುವುದು** - Azure OpenAI ಮತ್ತು OpenAI ಸೇರಿದಂತೆ, ನಿಮಗೆ ಇಷ್ಟವಾದ SDK ಬಳಸಿ ಏಜೆಂಟ್‌ಗಳನ್ನು ರಚಿಸಬಹುದು.
- **ಮುಕ್ತ ಮಾನದಂಡಗಳನ್ನು ಸಂಯೋಜಿಸುವುದು** - ಏಜೆಂಟ್‌ಗಳು Agent-to-Agent ನಂತಹ ಪ್ರೋಟೋಕಾಲ್‌ಗಳನ್ನು ಬಳಸಬಹುದು(A2A) ಮತ್ತು Model Context Protocol (MCP) ಇತರ ಏಜೆಂಟ್‌ಗಳು ಮತ್ತು ಟೂಲ್‌ಗಳನ್ನು ಪತ್ತೆಹಚ್ಚಿ ಬಳಸಲು.
- **ಪ್ಲಗಿನ್‌ಗಳು ಮತ್ತು ಕನೆಕ್ಟರ್‌ಗಳು** - Microsoft Fabric, SharePoint, Pinecone ಮತ್ತು Qdrant ನಂತಹ ಡೇಟಾ ಹಾಗೂ ಮೆಮೊರಿ ಸೇವೆಗಳಿಗೆ ಸಂಪರ್ಕ ಕಲ್ಪಿಸಬಹುದು.

ಈ ವೈಶಿಷ್ಟ್ಯಗಳನ್ನು Microsoft Agent Framework‌ನ ಕೆಲವು ಪ್ರಮುಖ ಪರಿಕಲ್ಪನೆಗಳಿಗೆ ಹೇಗೆ ಅನ್ವಯಿಸಲಾಗುತ್ತದೆ ಎಂಬುದನ್ನು ನೋಡೋಣ.

ನಿಮ್ಮ Microsoft Agent Framework ಕೋಡ್ ಅನ್ನು ಸ್ಥಳೀಯವಾಗಿ ರನ್ ಮಾಡಿ, ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್ ಆಗಿ Microsoft Foundryಗೆ ನಿಯೋಜಿಸಿ, ಅಥವಾ ಅದನ್ನು Foundry prompt agent‌ಗೆ ಸಂಪರ್ಕಿಸಿ. Prompt agent ಬಳಸಿದರೆ, Foundry ಆ ಏಜೆಂಟ್‌ನ ಸಂಯೋಜನೆಯನ್ನು ನಿರ್ವಹಿಸುತ್ತದೆ; ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್ ಅನ್ನು ನಿಯೋಜಿಸಿದರೆ, ಸಂಯೋಜನೆಯ ಮಾಲೀಕತ್ವ ನಿಮ್ಮ ಕೋಡ್‌ಗೆ ಇರುತ್ತದೆ ಮತ್ತು ಹೋಸ್ಟಿಂಗ್ ಅನ್ನು Foundry ನಿರ್ವಹಿಸುತ್ತದೆ. ಪರಿಶೀಲಿಸಿ [ಪಾಠ 02ರಲ್ಲಿ Microsoft ಏಜೆಂಟ್‌ಗಳ ವಿಧಗಳ ಸಂಕ್ಷಿಪ್ತ ಅವಲೋಕನ](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) ನಿಮ್ಮ ಫ್ರೇಮ್‌ವರ್ಕ್ ಆಯ್ಕೆಯನ್ನು ರನ್‌ಟೈಮ್ ಮತ್ತು ಹೋಸ್ಟಿಂಗ್ ಆಯ್ಕೆಗಳಿಂದ ಪ್ರತ್ಯೇಕವಾಗಿ ಪರಿಗಣಿಸಲು.

## Microsoft Agent Framework‌ನ ಪ್ರಮುಖ ಪರಿಕಲ್ಪನೆಗಳು

### ಏಜೆಂಟ್‌ಗಳು

![Agent Framework](../../../translated_images/kn/agent-components.410a06daf87b4fef.webp)

**ಏಜೆಂಟ್‌ಗಳನ್ನು ರಚಿಸುವುದು**

ಊಹಾತ್ಮಕ ಸೇವೆಯನ್ನು ವ್ಯಾಖ್ಯಾನಿಸುವ ಮೂಲಕ ಏಜೆಂಟ್ ರಚಿಸಲಾಗುತ್ತದೆ (LLM ಪೂರೈಕೆದಾರ),
AI ಏಜೆಂಟ್ ಅನುಸರಿಸಬೇಕಾದ ಸೂಚನೆಗಳ ಸಮೂಹ ಮತ್ತು ನಿಯೋಜಿಸಲಾದ `name`.
ಕೋರ್ಸ್‌ನ ಅವಲಂಬನೆಗಳನ್ನು ಸ್ಥಾಪಿಸಿ, ನಿಮ್ಮ Microsoft Foundry ಪ್ರಾಜೆಕ್ಟ್ ಅನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡಿ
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

ಸ್ವತಂತ್ರ Azure OpenAI ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಾಗಿ, ನೋಡಿ [ಪಾಠ 2ರ Azure OpenAI ಮಾದರಿ](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework ಎರಡು OpenAI ಕ್ಲೈಂಟ್‌ಗಳನ್ನೂ ಒಳಗೊಂಡಿದೆ. ಅವುಗಳ ನಡುವಿನ ವ್ಯತ್ಯಾಸವೆಂದರೆ ಅವು ಯಾವ
API ಅನ್ನು ಕರೆಯುತ್ತವೆ ಎಂಬುದು:

• **`OpenAIChatClient`**: Responses API ಅನ್ನು ಬಳಸುತ್ತದೆ; ಇದು ಈ ಕೋರ್ಸ್‌ನಲ್ಲಿ ಏಜೆಂಟ್‌ಗಳು ಮತ್ತು ಟೂಲ್‌ಗಳಿಗಾಗಿ ಬಳಸುವ ಹೊಸ API ಆಗಿದೆ.

• **`OpenAIChatCompletionClient`**: Chat Completions API ಅನ್ನು ಬಳಸುತ್ತದೆ; ಇದು ಹಳೆಯ “ಸಂದೇಶಗಳನ್ನು ಕಳುಹಿಸಿ, ಪ್ರತಿಯಾಗಿ ಸಂದೇಶ ಪಡೆಯಿರಿ” API ಆಗಿದ್ದು, ಇನ್ನೂ ಅನೇಕ ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ ಆ್ಯಪ್‌ಗಳು ಇದನ್ನು ಬಳಸುತ್ತವೆ.

ಈ ಕೋರ್ಸ್‌ನಲ್ಲಿ ಎರಡೂ ಕ್ಲೈಂಟ್‌ಗಳು Microsoft Foundryಯಲ್ಲಿನ ಮಾದರಿ ನಿಯೋಜನೆಗೆ ಸಂಪರ್ಕಿಸುತ್ತವೆ. ನೀವು ಇವುಗಳನ್ನು ಒದಗಿಸುತ್ತೀರಿ
ಅವುಗಳಿಗೆ `azure_endpoint` ಮತ್ತು `credential`, ಇವುಗಳನ್ನು ಬಳಸಿ `AZURE_OPENAI_ENDPOINT` ಮತ್ತು
`AZURE_OPENAI_DEPLOYMENT` ಇಂದಿನ ಮೌಲ್ಯಗಳು [ಕೋರ್ಸ್ ಸೆಟಪ್ ಮಾರ್ಗದರ್ಶಿ](../00-course-setup/README.md):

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

ಯಾವುದನ್ನು ಆರಿಸಬೇಕೆಂದು ಖಚಿತವಿಲ್ಲದಿದ್ದರೆ, ಇದನ್ನು ಆರಿಸಿ `OpenAIChatClient`. `model` ಮೌಲ್ಯವು
ನಿಮ್ಮ Foundry ನಿಯೋಜನೆಯ ಹೆಸರು; ಆದ್ದರಿಂದ ಅದು ಇದನ್ನು ಅನುಸರಿಸುತ್ತದೆ
[Foundry ಮಾದರಿ ನಿವೃತ್ತಿ ವೇಳಾಪಟ್ಟಿ](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
OpenAIಯದನ್ನು ಅಲ್ಲ.

OpenAI-ಹೊಂದಾಣಿಕೆಯ Chat Completions ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಾಗಿ, ಅದರ ಮೂಲ URL ಮತ್ತು ಮಾದರಿಯನ್ನು ಸೂಚಿಸಿ.
ಈ [MiniMax](https://platform.minimaxi.com/) ಉದಾಹರಣೆಗೆ ಇದೂ ಅಗತ್ಯವಿದೆ `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A ಪ್ರೋಟೋಕಾಲ್ ಬಳಸುವ ದೂರಸ್ಥ ಏಜೆಂಟ್‌ಗಳಿಗಾಗಿ, ನೋಡಿ [ಪಾಠ 11ರ A2A ಮಾದರಿ](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**ಏಜೆಂಟ್‌ಗಳನ್ನು ರನ್ ಮಾಡುವುದು**

ಬಳಸಿ `agent.run()` ಸಂಪೂರ್ಣ ಪ್ರತಿಕ್ರಿಯೆಗಾಗಿ. ಅವು ಬಂದಂತೆ ನವೀಕರಣಗಳನ್ನು ಪಡೆಯಲು,
ಇದರ ಮೇಲೆ ಪುನರಾವರ್ತಿಸಿ `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

ಪ್ರತಿ ಏಜೆಂಟ್ ರನ್‌ನಲ್ಲಿ ಇಂತಹ ನಿಯತಾಂಕಗಳನ್ನು ಕಸ್ಟಮೈಸ್ ಮಾಡುವ ಆಯ್ಕೆಗಳೂ ಇರಬಹುದು `max_tokens` ಏಜೆಂಟ್ ಬಳಸುವ `tools` ಆ ಏಜೆಂಟ್ ಕರೆಮಾಡಬಹುದಾದ ಟೂಲ್‌ಗಳು ಮತ್ತು ಆ `model` ಏಜೆಂಟ್‌ಗಾಗಿ ಬಳಸುವ ಮಾದರಿಯನ್ನೂ.

ಬಳಕೆದಾರರ ಕಾರ್ಯವನ್ನು ಪೂರ್ಣಗೊಳಿಸಲು ನಿರ್ದಿಷ್ಟ ಮಾದರಿಗಳು ಅಥವಾ ಟೂಲ್‌ಗಳು ಅಗತ್ಯವಿರುವ ಸಂದರ್ಭಗಳಲ್ಲಿ ಇದು ಉಪಯುಕ್ತವಾಗಿದೆ.

**ಟೂಲ್‌ಗಳು**

ಏಜೆಂಟ್ ಅನ್ನು ವ್ಯಾಖ್ಯಾನಿಸುವಾಗಲೇ ಟೂಲ್‌ಗಳನ್ನು ವ್ಯಾಖ್ಯಾನಿಸಬಹುದು:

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

ಮತ್ತು ಏಜೆಂಟ್ ಅನ್ನು ರನ್ ಮಾಡುವಾಗಲೂ:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**ಏಜೆಂಟ್ ಸೆಷನ್‌ಗಳು**

ಬಳಸಿ `agent.create_session()` ಮತ್ತು ಪ್ರತಿ ರನ್‌ಗೆ ಅದೇ ಸೆಷನ್ ಅನ್ನು ಒದಗಿಸಿ; ಇದರಿಂದ
ಹಂತಗಳ ನಡುವೆ ಸಂಭಾಷಣೆಯ ಸ್ಥಿತಿ ಉಳಿಯುತ್ತದೆ. ಸೆಷನ್ ಇಲ್ಲದ ರನ್, ನಂತರದ ರನ್‌ನೊಂದಿಗೆ ಸಂದರ್ಭವನ್ನು ಹಂಚಿಕೊಳ್ಳುವುದಿಲ್ಲ.
ಅದನ್ನು

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

ನಂತರ ಬಳಸಲು ಸೆಷನ್ ಅನ್ನು ಸರಣೀಕರಿಸಿ ಸಂಗ್ರಹಿಸಬಹುದು:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**ಏಜೆಂಟ್ ಮಿಡಲ್‌ವೇರ್**

ಬಳಕೆದಾರರ ಕಾರ್ಯಗಳನ್ನು ಪೂರ್ಣಗೊಳಿಸಲು ಏಜೆಂಟ್‌ಗಳು ಟೂಲ್‌ಗಳು ಮತ್ತು LLMಗಳೊಂದಿಗೆ ಸಂವಹನ ನಡೆಸುತ್ತವೆ. ಕೆಲವು ಸಂದರ್ಭಗಳಲ್ಲಿ, ಈ ಸಂವಹನಗಳ ನಡುವೆ ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆ ಅಥವಾ ಟ್ರ್ಯಾಕಿಂಗ್ ಮಾಡಲು ನಾವು ಬಯಸುತ್ತೇವೆ. ಏಜೆಂಟ್ ಮಿಡಲ್‌ವೇರ್ ಇದನ್ನು ಹೀಗೆ ಮಾಡಲು ನೆರವಾಗುತ್ತದೆ:

*ಫಂಕ್ಷನ್ ಮಿಡಲ್‌ವೇರ್*

ಈ ಮಿಡಲ್‌ವೇರ್, ಏಜೆಂಟ್ ಮತ್ತು ಅದು ಕರೆಮಾಡಲಿರುವ ಫಂಕ್ಷನ್/ಟೂಲ್ ನಡುವಿನ ಕ್ರಿಯೆಯನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸಲು ಅವಕಾಶ ಮಾಡುತ್ತದೆ. ಉದಾಹರಣೆಗೆ, ಫಂಕ್ಷನ್ ಕರೆಯನ್ನು ಲಾಗ್ ಮಾಡಲು ಬಯಸಿದಾಗ ಇದನ್ನು ಬಳಸಬಹುದು.

ಕೆಳಗಿನ ಕೋಡ್‌ನಲ್ಲಿ `next` ಮುಂದಿನ ಮಿಡಲ್‌ವೇರ್ ಅನ್ನು ಅಥವಾ ನಿಜವಾದ ಫಂಕ್ಷನ್ ಅನ್ನು ಕರೆಯಬೇಕೆಂದು ನಿರ್ಧರಿಸುತ್ತದೆ.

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

*ಚಾಟ್ ಮಿಡಲ್‌ವೇರ್*

ಈ ಮಿಡಲ್‌ವೇರ್, ಏಜೆಂಟ್ ಮತ್ತು LLMಗೆ ಕಳುಹಿಸುವ ವಿನಂತಿಗಳ ನಡುವೆ ಕ್ರಿಯೆಯನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸಲು ಅಥವಾ ಲಾಗ್ ಮಾಡಲು ಅವಕಾಶ ಮಾಡುತ್ತದೆ.

ಇದು ಇಂತಹ ಪ್ರಮುಖ ಮಾಹಿತಿಯನ್ನು ಒಳಗೊಂಡಿದೆ: `messages` AI ಸೇವೆಗೆ ಕಳುಹಿಸಲಾಗುತ್ತಿರುವ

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

**ಏಜೆಂಟ್ ಮೆಮೊರಿ**

ನಲ್ಲಿ [ಏಜೆಂಟ್ ಮೆಮೊರಿ ಪಾಠ](../13-agent-memory/README.md), ಮೆಮೊರಿ ಏಕೆ ಮುಖ್ಯವೆಂದು ನೀವು ತಿಳಿದುಕೊಂಡಿದ್ದೀರಿ:
ಇದು ಏಜೆಂಟ್‌ಗೆ ನೀವು ಹೇಳಿದ್ದನ್ನು ನೆನಪಿಟ್ಟುಕೊಳ್ಳಲು ಅವಕಾಶ ಮಾಡುತ್ತದೆ; ಹೀಗಾಗಿ ನೀವು ಅದನ್ನೇ ಮತ್ತೆ ಹೇಳಬೇಕಾಗುವುದಿಲ್ಲ.
Microsoft Agent Framework ಮೆಮೊರಿಗಾಗಿ ಮೂರು ಮೂಲ ಘಟಕಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ; ಪ್ರತಿಯೊಂದೂ
ಹಿಂದಿನ ಘಟಕದ ಮೇಲೆ ಆಧಾರಿತವಾಗಿದೆ. ಮೂರನ್ನೂ ಒಟ್ಟಿಗೆ ಬಳಸಬೇಕೆಂದಿಲ್ಲ. ಸೆಷನ್‌ಗಳಿಂದ ಪ್ರಾರಂಭಿಸಿ,
ನಿಮ್ಮ ಏಜೆಂಟ್‌ಗೆ ಅಗತ್ಯವಾದಾಗ ಉಳಿದವುಗಳನ್ನು ಸೇರಿಸಿ.

*ಸೆಷನ್‌ಗಳೊಂದಿಗೆ ಅಲ್ಪಾವಧಿಯ ಮೆಮೊರಿ*

ಒಂದು **ಸೆಷನ್** ಒಂದು ಸಂಭಾಷಣೆಯ ಇತಿಹಾಸವನ್ನು ಹಿಡಿದಿಡುತ್ತದೆ. ನೀವು ಮಾತನಾಡುವಾಗ ಏಜೆಂಟ್ ಇಟ್ಟುಕೊಳ್ಳುವ
ಟಿಪ್ಪಣಿ ಪುಸ್ತಕದಂತೆ ಇದನ್ನು ಪರಿಗಣಿಸಿ. ಮೇಲಿನ ಏಜೆಂಟ್ ಸೆಷನ್‌ಗಳ ವಿಭಾಗದಲ್ಲಿ ನೀವು ಸೆಷನ್‌ಗಳನ್ನು ನೋಡಿದ್ದೀರಿ:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

ಹೆಚ್ಚುವರಿಯಾಗಿ ಏನನ್ನೂ ಹೊಂದಿಸುವ ಅಗತ್ಯವಿಲ್ಲ. Agent Framework ಸೆಷನ್‌ನಲ್ಲಿನ ಸಂದೇಶಗಳನ್ನು ನಿಮಗಾಗಿ
ಅಂತರ್ನಿರ್ಮಿತ **ಇತಿಹಾಸ ಪೂರೈಕೆದಾರ** (ಎಂಬ ಸಂದೇಶಗಳನ್ನು ಲೋಡ್ ಮಾಡಿ ಉಳಿಸುವ ಘಟಕವನ್ನು ಬಳಸಿ ನಿರ್ವಹಿಸುತ್ತದೆ; ಇದಕ್ಕೆ)
ಎಂದು `InMemoryHistoryProvider`ಹೆಸರಿಸಲಾಗಿದೆ. ನಿಮ್ಮ ಪ್ರೋಗ್ರಾಂ ಚಾಲನೆಯಲ್ಲಿರುವವರೆಗೆ ಮಾತ್ರ ಈ ಟಿಪ್ಪಣಿ ಪುಸ್ತಕ ಇರುತ್ತದೆ.

*ಸಂಭಾಷಣೆಯನ್ನು ನಂತರಕ್ಕಾಗಿ ಉಳಿಸುವುದು*

ನಿಮ್ಮ ಆ್ಯಪ್ ಮರುಪ್ರಾರಂಭವಾದ ನಂತರವೂ ಸಂಭಾಷಣೆಯನ್ನು ಮುಂದುವರಿಸಲು, ಸೆಷನ್ ಅನ್ನು ಉಳಿಸಿ ಮತ್ತೆ ಲೋಡ್ ಮಾಡಿ.
`to_dict()` ಇದು ಇತಿಹಾಸವನ್ನೂ ಒಳಗೊಂಡಂತೆ ಸೆಷನ್ ಅನ್ನು JSON ಆಗಿ ಸಂಗ್ರಹಿಸಬಹುದಾದ ಸರಳ ಡೇಟಾವಾಗಿ ಪರಿವರ್ತಿಸುತ್ತದೆ:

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

ಮರುಸ್ಥಾಪಿಸಿದ ಸೆಷನ್‌ನಲ್ಲಿ ಹಿಂದಿನ ಸಂದೇಶಗಳು ಇನ್ನೂ ಇರುವುದರಿಂದ ಏಜೆಂಟ್ “ಲಿಸ್ಬನ್” ಎಂದು ಉತ್ತರಿಸಬಹುದು.
ನೈಜ ಆ್ಯಪ್‌ನಲ್ಲಿ, ಸ್ಥಳೀಯ ಫೈಲ್‌ನಲ್ಲಿ ಉಳಿಸುವ ಬದಲು ಸಾಮಾನ್ಯವಾಗಿ ಪ್ರತಿ ಬಳಕೆದಾರರ ಸೆಷನ್ ಅನ್ನು ಡೇಟಾಬೇಸ್‌ನಲ್ಲಿ ಉಳಿಸಲಾಗುತ್ತದೆ.
ಹಾಗೆ.

*ಸಂದರ್ಭ ಪೂರೈಕೆದಾರರೊಂದಿಗೆ ದೀರ್ಘಾವಧಿಯ ಮೆಮೊರಿ*

ಕೆಲವೊಮ್ಮೆ, ಒಂದು ಸಂಗತಿಯನ್ನು ಏಜೆಂಟ್ *ಬೇರೆ* ಸಂಭಾಷಣೆಗಳಲ್ಲಿಯೂ ನೆನಪಿಟ್ಟುಕೊಳ್ಳಬೇಕು; ಉದಾಹರಣೆಗೆ, ಒಬ್ಬ
ಪ್ರಯಾಣಿಕನ ನೆಚ್ಚಿನ ಆಸನ. ಇದನ್ನು **ಸಂದರ್ಭ ಪೂರೈಕೆದಾರ** ನಿರ್ವಹಿಸುತ್ತದೆ. ಇದು
ಚಿಕ್ಕ ವರ್ಗವಾಗಿದ್ದು, ಪ್ರತಿ ರನ್‌ನಲ್ಲೂ Agent Framework ಕರೆಮಾಡುವ ಎರಡು ಹೂಕ್‌ಗಳನ್ನು ಹೊಂದಿರುತ್ತದೆ:

• **`before_run`**: ಮಾದರಿಯನ್ನು ಕರೆಮಾಡುವ ಮೊದಲು ರನ್ ಆಗುತ್ತದೆ. ಏಜೆಂಟ್ ನೆನಪಿಟ್ಟುಕೊಳ್ಳಬೇಕಾದುದನ್ನು ಸೇರಿಸಲು ಇದನ್ನು ಬಳಸಿ; ಉದಾಹರಣೆಗೆ, “ಈ ಪ್ರಯಾಣಿಕ ಕಿಟಕಿಯ ಪಕ್ಕದ ಆಸನವನ್ನು ಇಷ್ಟಪಡುತ್ತಾರೆ.”

• **`after_run`**: ಮಾದರಿ ಉತ್ತರಿಸಿದ ನಂತರ ರನ್ ಆಗುತ್ತದೆ. ಉಳಿಸಿಕೊಳ್ಳಲು ಯೋಗ್ಯವಾದ ಹೊಸ ಸಂಗತಿಗಳನ್ನು ಗುರುತಿಸಲು ಇದನ್ನು ಬಳಸಿ.

ಒಂದು ಬಗೆಯ ಆದ್ಯತೆಯನ್ನು ನೆನಪಿಟ್ಟುಕೊಳ್ಳುವ ಸರಳ ಪೂರೈಕೆದಾರ ಇಲ್ಲಿದೆ:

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

ಇದನ್ನು ಬಳಸಲು, ಪೂರೈಕೆದಾರವನ್ನು ಇದಕ್ಕೆ ಒದಗಿಸಿ `as_agent()` ಅದೇ `client` ನೀವು ಇದರಲ್ಲಿ ರಚಿಸಿದ
ಈ ಪಾಠದ ಆರಂಭದಲ್ಲಿ:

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

ಎರಡನೇ ರನ್ ಹೊಸ ಸೆಷನ್‌ನಿಂದ ಪ್ರಾರಂಭವಾಗುತ್ತದೆ; ಆದ್ದರಿಂದ ಅದು ಮೊದಲ ಸಂಭಾಷಣೆಯನ್ನು ನೋಡಲಾರದು. ಆದರೂ
ಏಜೆಂಟ್ ಕಿಟಕಿಯ ಪಕ್ಕದ ಆಸನವನ್ನು ಸೂಚಿಸುತ್ತದೆ, ಏಕೆಂದರೆ `before_run` ಉಳಿಸಿದ ಆದ್ಯತೆಯನ್ನು ಸೇರಿಸಿದೆ
ಅದರ ಸೂಚನೆಗಳಿಗೆ. ಸೆಷನ್‌ಗಳೂ ಎಂದಿನಂತೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತವೆ: ನೀವು ನಿಮ್ಮದೇ ಪೂರೈಕೆದಾರವನ್ನು ಒದಗಿಸದಿದ್ದರೆ, Agent Framework ತನ್ನ
ಅಂತರ್ನಿರ್ಮಿತ ಇತಿಹಾಸ ಪೂರೈಕೆದಾರವನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಸೇರಿಸುತ್ತದೆ.

ಈ ಉದಾಹರಣೆ ಪ್ರತಿ ಬಳಕೆದಾರರ ಆದ್ಯತೆಗಳನ್ನು ಮೆಮೊರಿಯಲ್ಲಿ ಉಳಿಸುತ್ತದೆ; ಕಲಿಯಲು ಇದು ಸಾಕು.
ನೈಜ ಆ್ಯಪ್‌ನಲ್ಲಿ, ಅವುಗಳನ್ನು ಪ್ರತಿ ಬಳಕೆದಾರರಿಗಾಗಿ ಡೇಟಾಬೇಸ್‌ನಲ್ಲಿ ಉಳಿಸುತ್ತೀರಿ. ಸಿದ್ಧ ಮೆಮೊರಿ ಸೇವೆಗಳನ್ನೂ ಇದೇ ರೀತಿಯಲ್ಲಿ ಜೋಡಿಸಬಹುದು.
ಉದಾಹರಣೆಗೆ, ಐಚ್ಛಿಕ `agent-framework-mem0` ಪ್ಯಾಕೇಜ್ (ಪೂರ್ವ-ಬಿಡುಗಡೆ ಆವೃತ್ತಿ
ಬರೆಯುವ ಸಮಯದಲ್ಲಿ) ಒದಗಿಸುತ್ತದೆ `Mem0ContextProvider`, ಇದು ಮೆಮೊರಿಗಳನ್ನು ಇಲ್ಲಿ ಸಂಗ್ರಹಿಸುತ್ತದೆ
[Mem0](../13-agent-memory/README.md#mem0).

**ಏಜೆಂಟ್ ವೀಕ್ಷಣೀಯತೆ**

ವಿಶ್ವಾಸಾರ್ಹವಾಗಿ ನಿರ್ವಹಿಸಬಹುದಾದ ಏಜೆಂಟಿಕ್ ವ್ಯವಸ್ಥೆಗಳನ್ನು ನಿರ್ಮಿಸಲು ವೀಕ್ಷಣೀಯತೆ ಮುಖ್ಯವಾಗಿದೆ. ಉತ್ತಮ ವೀಕ್ಷಣೀಯತೆಗಾಗಿ ಟ್ರೇಸಿಂಗ್ ಮತ್ತು ಮೀಟರ್‌ಗಳನ್ನು ಒದಗಿಸಲು MAF OpenTelemetry ಜೊತೆ ಸಂಯೋಜನೆಗೊಳ್ಳುತ್ತದೆ.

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

MAF ಕಾರ್ಯವನ್ನು ಪೂರ್ಣಗೊಳಿಸಲು ಪೂರ್ವನಿರ್ಧರಿತ ಹಂತಗಳನ್ನು ಒಳಗೊಂಡಿರುವ ವರ್ಕ್‌ಫ್ಲೋಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ; ಈ ಹಂತಗಳಲ್ಲಿ AI ಏಜೆಂಟ್‌ಗಳನ್ನು ಘಟಕಗಳಾಗಿ ಸೇರಿಸಬಹುದು.

ವರ್ಕ್‌ಫ್ಲೋಗಳು ಉತ್ತಮ ನಿಯಂತ್ರಣ ಹರಿವಿಗೆ ಅವಕಾಶ ನೀಡುವ ವಿಭಿನ್ನ ಘಟಕಗಳಿಂದ ರಚನೆಯಾಗಿವೆ. ವರ್ಕ್‌ಫ್ಲೋಗಳು ಇದಕ್ಕೂ ಅವಕಾಶ ಮಾಡುತ್ತವೆ **ಬಹು-ಏಜೆಂಟ್ ಸಂಯೋಜನೆ** ಮತ್ತು **ಚೆಕ್‌ಪಾಯಿಂಟಿಂಗ್** ವರ್ಕ್‌ಫ್ಲೋ ಸ್ಥಿತಿಗಳನ್ನು ಉಳಿಸಲು.

ವರ್ಕ್‌ಫ್ಲೋವಿನ ಪ್ರಮುಖ ಘಟಕಗಳು:

**ಎಕ್ಸಿಕ್ಯೂಟರ್‌ಗಳು**

ಎಕ್ಸಿಕ್ಯೂಟರ್‌ಗಳು ಇನ್‌ಪುಟ್ ಸಂದೇಶಗಳನ್ನು ಸ್ವೀಕರಿಸಿ, ತಮಗೆ ನಿಯೋಜಿಸಿದ ಕಾರ್ಯಗಳನ್ನು ನಿರ್ವಹಿಸಿ, ನಂತರ ಔಟ್‌ಪುಟ್ ಸಂದೇಶವನ್ನು ತಯಾರಿಸುತ್ತವೆ. ಇದರಿಂದ ದೊಡ್ಡ ಕಾರ್ಯವನ್ನು ಪೂರ್ಣಗೊಳಿಸುವತ್ತ ವರ್ಕ್‌ಫ್ಲೋ ಮುಂದುವರಿಯುತ್ತದೆ. ಎಕ್ಸಿಕ್ಯೂಟರ್‌ಗಳು AI ಏಜೆಂಟ್‌ಗಳಾಗಿರಬಹುದು ಅಥವಾ ಕಸ್ಟಮ್ ಲಾಜಿಕ್ ಆಗಿರಬಹುದು.

**ಎಡ್ಜ್‌ಗಳು**

ವರ್ಕ್‌ಫ್ಲೋದಲ್ಲಿ ಸಂದೇಶಗಳ ಹರಿವನ್ನು ವ್ಯಾಖ್ಯಾನಿಸಲು ಎಡ್ಜ್‌ಗಳನ್ನು ಬಳಸಲಾಗುತ್ತದೆ. ಅವು ಹೀಗಿರಬಹುದು:

*ನೇರ ಎಡ್ಜ್‌ಗಳು* - ಎಕ್ಸಿಕ್ಯೂಟರ್‌ಗಳ ನಡುವಿನ ಸರಳ ಒಂದರಿಂದ ಒಂದರ ಸಂಪರ್ಕಗಳು:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*ಷರತ್ತುಬದ್ಧ ಎಡ್ಜ್‌ಗಳು* - ನಿರ್ದಿಷ್ಟ ಷರತ್ತು ಪೂರೈಸಿದಾಗ ಸಕ್ರಿಯಗೊಳ್ಳುತ್ತವೆ. ಉದಾಹರಣೆಗೆ, ಹೋಟೆಲ್ ಕೊಠಡಿಗಳು ಲಭ್ಯವಿಲ್ಲದಿದ್ದರೆ, ಎಕ್ಸಿಕ್ಯೂಟರ್ ಬೇರೆ ಆಯ್ಕೆಗಳನ್ನು ಸೂಚಿಸಬಹುದು.

*ಸ್ವಿಚ್-ಕೇಸ್ ಎಡ್ಜ್‌ಗಳು* - ವ್ಯಾಖ್ಯಾನಿಸಿದ ಷರತ್ತುಗಳ ಆಧಾರದ ಮೇಲೆ ಸಂದೇಶಗಳನ್ನು ಬೇರೆ ಎಕ್ಸಿಕ್ಯೂಟರ್‌ಗಳಿಗೆ ಕಳುಹಿಸುತ್ತವೆ. ಉದಾಹರಣೆಗೆ, ಪ್ರಯಾಣಿಕ ಗ್ರಾಹಕರಿಗೆ ಆದ್ಯತೆಯ ಪ್ರವೇಶವಿದ್ದರೆ, ಅವರ ಕಾರ್ಯಗಳನ್ನು ಮತ್ತೊಂದು ವರ್ಕ್‌ಫ್ಲೋ ಮೂಲಕ ನಿರ್ವಹಿಸಬಹುದು.

*ಫ್ಯಾನ್-ಔಟ್ ಎಡ್ಜ್‌ಗಳು* - ಒಂದು ಸಂದೇಶವನ್ನು ಹಲವು ಗುರಿಗಳಿಗೆ ಕಳುಹಿಸುತ್ತವೆ.

*ಫ್ಯಾನ್-ಇನ್ ಎಡ್ಜ್‌ಗಳು* - ವಿವಿಧ ಎಕ್ಸಿಕ್ಯೂಟರ್‌ಗಳಿಂದ ಹಲವು ಸಂದೇಶಗಳನ್ನು ಸಂಗ್ರಹಿಸಿ, ಒಂದೇ ಗುರಿಗೆ ಕಳುಹಿಸುತ್ತವೆ.

**ಈವೆಂಟ್‌ಗಳು**

ಪ್ರತಿ `event.type` ನಲ್ಲಿ `WorkflowEvent` ಏನಾಯಿತು ಎಂದು ತಿಳಿಯಲು ಪರಿಶೀಲಿಸಿ:

- `started` - ವರ್ಕ್‌ಫ್ಲೋ ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆ ಪ್ರಾರಂಭವಾಗುತ್ತದೆ
- `output` - ವರ್ಕ್‌ಫ್ಲೋ ಔಟ್‌ಪುಟ್ ಅನ್ನು ಒದಗಿಸುತ್ತದೆ `event.data`
- `failed` - ವರ್ಕ್‌ಫ್ಲೋ ದೋಷದೊಂದಿಗೆ ಅಂತ್ಯಗೊಳ್ಳುತ್ತದೆ
- `executor_invoked` - ಎಕ್ಸಿಕ್ಯೂಟರ್ ಪ್ರಕ್ರಿಯೆ ಆರಂಭಿಸುತ್ತದೆ
- `executor_completed` - ಎಕ್ಸಿಕ್ಯೂಟರ್ ಪ್ರಕ್ರಿಯೆ ಪೂರ್ಣಗೊಳಿಸುತ್ತದೆ
- `request_info` - ಎಕ್ಸಿಕ್ಯೂಟರ್ ಇನ್‌ಪುಟ್ ಕೇಳುತ್ತದೆ. ಉತ್ತರವನ್ನು ಕಳುಹಿಸಲು ಬಳಸಿ `event.request_id` .

## ಸುಧಾರಿತ MAF ಮಾದರಿಗಳು

ಮೇಲಿನ ವಿಭಾಗಗಳು Microsoft Agent Framework‌ನ ಪ್ರಮುಖ ಪರಿಕಲ್ಪನೆಗಳನ್ನು ವಿವರಿಸುತ್ತವೆ. ಹೆಚ್ಚು ಸಂಕೀರ್ಣವಾದ ಏಜೆಂಟ್‌ಗಳನ್ನು ನಿರ್ಮಿಸುವಾಗ, ಪರಿಗಣಿಸಬೇಕಾದ ಕೆಲವು ಸುಧಾರಿತ ಮಾದರಿಗಳು ಇಲ್ಲಿವೆ:

- **ಮಿಡಲ್‌ವೇರ್ ಸಂಯೋಜನೆ**: ಹಲವು ಮಿಡಲ್‌ವೇರ್ ಹ್ಯಾಂಡ್ಲರ್‌ಗಳನ್ನು ಸರಪಳಿಯಾಗಿ ಜೋಡಿಸಿ (ಲಾಗಿಂಗ್, ದೃಢೀಕರಣ, ದರ-ಮಿತಿ ನಿಯಂತ್ರಣ) ಏಜೆಂಟ್‌ನ ನಡವಳಿಕೆಯನ್ನು ಸೂಕ್ಷ್ಮವಾಗಿ ನಿಯಂತ್ರಿಸಲು ಫಂಕ್ಷನ್ ಮತ್ತು ಚಾಟ್ ಮಿಡಲ್‌ವೇರ್ ಬಳಸಿ.
- **ವರ್ಕ್‌ಫ್ಲೋ ಚೆಕ್‌ಪಾಯಿಂಟಿಂಗ್**: ದೀರ್ಘಕಾಲ ನಡೆಯುವ ಏಜೆಂಟ್ ಪ್ರಕ್ರಿಯೆಗಳನ್ನು ಉಳಿಸಿ ಪುನರಾರಂಭಿಸಲು ವರ್ಕ್‌ಫ್ಲೋ ಈವೆಂಟ್‌ಗಳು ಮತ್ತು ಸರಣೀಕರಣವನ್ನು ಬಳಸಿ.
- **ಡೈನಾಮಿಕ್ ಟೂಲ್ ಆಯ್ಕೆ**: ಪ್ರತಿ ಪ್ರಶ್ನೆಗೆ ಸಂಬಂಧಿತ ಟೂಲ್‌ಗಳನ್ನು ಮಾತ್ರ ತೋರಿಸಲು, ಟೂಲ್ ವಿವರಣೆಗಳ ಮೇಲಿನ RAG ಅನ್ನು MAF‌ನ ಟೂಲ್ ನೋಂದಣಿಯೊಂದಿಗೆ ಸಂಯೋಜಿಸಿ.
- **ಬಹು-ಏಜೆಂಟ್ ಹಸ್ತಾಂತರ**: ವಿಶೇಷ ಏಜೆಂಟ್‌ಗಳ ನಡುವಿನ ಹಸ್ತಾಂತರಗಳನ್ನು ಸಂಯೋಜಿಸಲು ವರ್ಕ್‌ಫ್ಲೋ ಎಡ್ಜ್‌ಗಳು ಮತ್ತು ಷರತ್ತುಬದ್ಧ ರೂಟಿಂಗ್ ಬಳಸಿ.

## LangChain ಅನ್ನು ಹೋಸ್ಟ್ ಮಾಡುವುದು / Microsoft Foundryಯಲ್ಲಿ LangGraph ಏಜೆಂಟ್‌ಗಳು

Microsoft Agent Framework ಎಂದರೆ **ಫ್ರೇಮ್‌ವರ್ಕ್‌ಗಳೊಂದಿಗೆ ಪರಸ್ಪರ ಕಾರ್ಯನಿರ್ವಹಿಸಬಲ್ಲದು** — MAF ಬಳಸಿ ಬರೆಯಲಾದ ಏಜೆಂಟ್‌ಗಳಿಗೆ ಮಾತ್ರ ನೀವು ಸೀಮಿತರಲ್ಲ. ನೀವು ಈಗಾಗಲೇ **LangChain** ಅಥವಾ **LangGraph**, ಬಳಸಿ ನಿರ್ಮಿಸಿದ ಏಜೆಂಟ್ ಹೊಂದಿದ್ದರೆ, ಅದನ್ನು **Microsoft Foundry ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್** ಆಗಿ ಚಲಾಯಿಸಬಹುದು. ಇದರಿಂದ Foundry ರನ್‌ಟೈಮ್, ಸೆಷನ್‌ಗಳು, ಸ್ಕೇಲಿಂಗ್, ಗುರುತು ಮತ್ತು ಪ್ರೋಟೋಕಾಲ್ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳನ್ನು ನಿರ್ವಹಿಸುತ್ತದೆ; ನಿಮ್ಮ ಏಜೆಂಟ್‌ನ ತರ್ಕವು LangGraph‌ನಲ್ಲೇ ಉಳಿಯುತ್ತದೆ.

ಇದನ್ನು `langchain_azure_ai.agents.hosting` ಪ್ಯಾಕೇಜ್ ಬಳಸಿ ಮಾಡಲಾಗುತ್ತದೆ. ಇದು Foundry ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್‌ಗಳು ಬಳಸುವ ಅದೇ ಪ್ರೋಟೋಕಾಲ್‌ಗಳ ಮೂಲಕ ಕಂಪೈಲ್ ಮಾಡಿದ LangGraph ಗ್ರಾಫ್ ಅನ್ನು ಒದಗಿಸುತ್ತದೆ.

**1. ಹೋಸ್ಟಿಂಗ್ ಹೆಚ್ಚುವರಿಯನ್ನು ಸ್ಥಾಪಿಸಿ:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

ಈ `hosting` ಹೆಚ್ಚುವರಿಯು Foundry ಪ್ರೋಟೋಕಾಲ್ ಲೈಬ್ರರಿಗಳನ್ನು ಸ್ಥಾಪಿಸುತ್ತದೆ: `azure-ai-agentserver-responses` (OpenAI-ಹೊಂದಾಣಿಕೆಯ `/responses` ಎಂಡ್‌ಪಾಯಿಂಟ್) ಮತ್ತು `azure-ai-agentserver-invocations` (ಸಾಮಾನ್ಯ `/invocations` ಎಂಡ್‌ಪಾಯಿಂಟ್).

**2. ಹೋಸ್ಟಿಂಗ್ ಪ್ರೋಟೋಕಾಲ್ ಆಯ್ಕೆಮಾಡಿ:**

| ಪ್ರೋಟೋಕಾಲ್ | ಹೋಸ್ಟ್ ವರ್ಗ | ಎಂಡ್‌ಪಾಯಿಂಟ್ | ಯಾವಾಗ ಬಳಸಬೇಕು |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | OpenAI-ಹೊಂದಾಣಿಕೆಯ ಚಾಟ್, ಸ್ಟ್ರೀಮಿಂಗ್, ಪ್ರತಿಕ್ರಿಯೆ ಇತಿಹಾಸ ಮತ್ತು ಸಂಭಾಷಣೆ ಥ್ರೆಡಿಂಗ್ ಬೇಕಿದ್ದರೆ — ಸಂಭಾಷಣಾತ್ಮಕ ಏಜೆಂಟ್‌ಗಳಿಗೆ ಶಿಫಾರಸು ಮಾಡಲಾದ ಡೀಫಾಲ್ಟ್ ಆಯ್ಕೆ. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | ನಿಮಗೆ ಕಸ್ಟಮ್ JSON ರಚನೆ, ವೆಬ್‌ಹುಕ್-ಶೈಲಿಯ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಅಥವಾ ಸಂಭಾಷಣೆಯಲ್ಲದ ಪ್ರಕ್ರಿಯೆ ಅಗತ್ಯವಿದ್ದರೆ. |

ಏಕೆಂದರೆ **Foundryಯಲ್ಲಿ ಏಜೆಂಟ್-ಶೈಲಿಯ ಅಭಿವೃದ್ಧಿಗೆ Responses API ಪ್ರಾಥಮಿಕ API ಆಗಿದೆ**, ಹೆಚ್ಚಿನ ಏಜೆಂಟ್‌ಗಳಿಗೆ `ResponsesHostServer` ಇದರಿಂದ ಪ್ರಾರಂಭಿಸಿ.

**ಪರಿಸರ ವೇರಿಯೇಬಲ್‌ಗಳನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡಿ** (`az login` ಮೊದಲು `DefaultAzureCredential` ದೃಢೀಕರಿಸಿಕೊಳ್ಳಲು):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

ಏಜೆಂಟ್ ನಂತರ Foundryಯಲ್ಲಿ ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್ ಆಗಿ ರನ್ ಆಗುವಾಗ, ಪ್ಲಾಟ್‌ಫಾರ್ಮ್ ಸ್ವಯಂಚಾಲಿತವಾಗಿ `FOUNDRY_PROJECT_ENDPOINT` ಒಳಸೇರಿಸುತ್ತದೆ.

**Responses ಪ್ರೋಟೋಕಾಲ್ ಮೂಲಕ LangGraph ಏಜೆಂಟ್ ಅನ್ನು ಒದಗಿಸಿ:**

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

ಇದನ್ನು ಸ್ಥಳೀಯವಾಗಿ `python main.py`ರನ್ ಮಾಡಿ, ನಂತರ `http://localhost:8088/responses`.

**ಪ್ರಮುಖ ನಡವಳಿಕೆಗಳು:**

- **ಸಂಭಾಷಣೆಗಳು**: ಕ್ಲೈಂಟ್‌ಗಳು `previous_response_id` ಅಥವಾ `conversation` ID ಅನ್ನು ಒದಗಿಸುವ ಮೂಲಕ ಸಂಭಾಷಣೆಯನ್ನು ಮುಂದುವರಿಸುತ್ತವೆ. ನಿಮ್ಮ ಗ್ರಾಫ್ ಅನ್ನು LangGraph checkpointer ಬಳಸಿ ಕಂಪೈಲ್ ಮಾಡಿದ್ದರೆ, Foundry ಸಂಭಾಷಣೆಯ ಸ್ಥಿತಿಯನ್ನು checkpoint‌ಗೆ ಜೋಡಿಸುತ್ತದೆ (ಉತ್ಪಾದನಾ ಪರಿಸರದಲ್ಲಿ ಶಾಶ್ವತ checkpointer ಬಳಸಿ; `MemorySaver` ಸ್ಥಳೀಯ ಪರೀಕ್ಷೆಗೆ ಸೂಕ್ತವಾಗಿದೆ).
- **ಮಾನವ-ಸಹಿತ ಪ್ರಕ್ರಿಯೆ**: ನಿಮ್ಮ ಗ್ರಾಫ್ LangGraph ಅನ್ನು ಬಳಸಿದರೆ `interrupt()`, `ResponsesHostServer` ಬಾಕಿ ಇರುವ interrupt ಅನ್ನು Responses `function_call` / `mcp_approval_request` ಐಟಂ ಆಗಿ ಒದಗಿಸುತ್ತದೆ; ಕ್ಲೈಂಟ್‌ಗಳು ಹೊಂದಾಣಿಕೆಯ `function_call_output` / `mcp_approval_response`.
- **Foundryಗೆ ನಿಯೋಜಿಸಿ**: ಈ ಸ್ಥಳೀಯ `ResponsesHostServer` ಉದಾಹರಣೆ ಮಾತ್ರದಿಂದ Foundry ನಿಯೋಜನೆ ಟೆಂಪ್ಲೇಟ್ ಆಗುವುದಿಲ್ಲ. ನಿಜವಾದ ನಿಯೋಜನೆಗಾಗಿ, ಪ್ರಸ್ತುತ [ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್‌ನ ತ್ವರಿತ ಪ್ರಾರಂಭ ಮಾರ್ಗದರ್ಶಿಯನ್ನು](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)ಅನುಸರಿಸಿ, ಅದರ LangChain/LangGraph ಮಾರ್ಗವನ್ನು ಆಯ್ಕೆಮಾಡಿ ಮತ್ತು ನಿರ್ವಹಿಸಲ್ಪಡುವ [Foundry ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್ ಮಾದರಿಯನ್ನು](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)ಬಳಸಿ. ನಿಯೋಜನೆಗೆ **Foundry Project Manager** ಪಾತ್ರ ಮತ್ತು ಹೆಚ್ಚುವರಿ ಪ್ರಾಜೆಕ್ಟ್ ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು ಅಗತ್ಯವಿವೆ; ಸಂಪನ್ಮೂಲಗಳನ್ನು ಒದಗಿಸುವ ಮೊದಲು ಟೆಂಪ್ಲೇಟ್ ಪರಿಶೀಲಿಸಿ.

ಈ ಉದಾಹರಣೆಯ ಸ್ಥಳೀಯವಾಗಿ ರನ್ ಮಾಡಬಹುದಾದ ಆವೃತ್ತಿ [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py)ನಲ್ಲಿ ಲಭ್ಯವಿದೆ. Invocations ಪ್ರೋಟೋಕಾಲ್, ಕಸ್ಟಮ್ ವಿನಂತಿ ಸ್ಕೀಮಾಗಳು ಮತ್ತು ದೋಷನಿವಾರಣೆ ಸೇರಿದಂತೆ LangGraph ಹೋಸ್ಟಿಂಗ್‌ನ ಸಂಪೂರ್ಣ ಮಾರ್ಗದರ್ಶನಕ್ಕಾಗಿ, ನೋಡಿ [LangGraph ಏಜೆಂಟ್‌ಗಳನ್ನು Foundry ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್‌ಗಳಾಗಿ ಹೋಸ್ಟ್ ಮಾಡುವುದು](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## ಕೋಡ್ ಮಾದರಿಗಳು 

Microsoft Agent Framework ಗಾಗಿ ಕೋಡ್ ಮಾದರಿಗಳು ಈ ರೆಪೊಸಿಟರಿಯಲ್ಲಿ `xx-python-agent-framework` ಅಡಿಯಲ್ಲಿವೆ ಮತ್ತು `xx-dotnet-agent-framework` ಫೈಲ್‌ಗಳಾಗಿವೆ.

## Microsoft Agent Framework ಕುರಿತು ಇನ್ನಷ್ಟು ಪ್ರಶ್ನೆಗಳಿವೆಯೇ?

ಸೇರಿಕೊಳ್ಳಿ [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ಇತರ ಕಲಿಯುವವರನ್ನು ಭೇಟಿಯಾಗಲು, ಕಚೇರಿ ಸಮಯದ ಅಧಿವೇಶನಗಳಲ್ಲಿ ಭಾಗವಹಿಸಲು ಮತ್ತು ನಿಮ್ಮ AI ಏಜೆಂಟ್‌ಗಳ ಪ್ರಶ್ನೆಗಳಿಗೆ ಉತ್ತರ ಪಡೆಯಲು.
## ಹಿಂದಿನ ಪಾಠ

[AI ಏಜೆಂಟ್‌ಗಳ ಸ್ಮರಣೆ](../13-agent-memory/README.md)

## ಮುಂದಿನ ಪಾಠ

[ಕಂಪ್ಯೂಟರ್ ಬಳಕೆಯ ಏಜೆಂಟ್‌ಗಳನ್ನು ನಿರ್ಮಿಸುವುದು (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->