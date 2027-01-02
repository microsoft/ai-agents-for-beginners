# Microsoft Agent Framework പര്യവേക്ഷണം ചെയ്യുന്നു

![Agent Framework](../../../translated_images/ml/lesson-14-thumbnail.90df0065b9d234ee.webp)

### ആമുഖം

ഈ പാഠത്തിൽ ഉൾപ്പെടുന്നത്:

- Microsoft Agent Framework മനസ്സിലാക്കുക: പ്രധാന സവിശേഷതകളും മൂല്യവും  
- Microsoft Agent Framework-ന്റെ പ്രധാന ആശയങ്ങൾ പര്യവേക്ഷണം ചെയ്യുക
- വിപുലമായ MAF മാതൃകകൾ: വർക്ക്ഫ്ലോകൾ, മിഡിൽവെയർ, മെമ്മറി

## പഠനലക്ഷ്യങ്ങൾ

ഈ പാഠം പൂർത്തിയാക്കിയ ശേഷം, നിങ്ങൾക്ക് ഇവ ചെയ്യാനാകും:

- Microsoft Agent Framework ഉപയോഗിച്ച് പ്രൊഡക്ഷൻ-റെഡി AI ഏജന്റുകൾ നിർമ്മിക്കുക
- നിങ്ങളുടെ ഏജന്റിക് ഉപയോഗസാഹചര്യങ്ങളിൽ Microsoft Agent Framework-ന്റെ പ്രധാന സവിശേഷതകൾ പ്രയോഗിക്കുക
- വർക്ക്ഫ്ലോകൾ, മിഡിൽവെയർ, നിരീക്ഷണസൗകര്യം എന്നിവ ഉൾപ്പെടെയുള്ള വിപുലമായ മാതൃകകൾ ഉപയോഗിക്കുക

## കോഡ് ഉദാഹരണങ്ങൾ 

ഇതിനായുള്ള കോഡ് ഉദാഹരണങ്ങൾ [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) ഈ റെപ്പോസിറ്ററിയിൽ കണ്ടെത്താനാകും; അവ `xx-python-agent-framework` കൂടാതെ `xx-dotnet-agent-framework` ഫയലുകൾക്കു കീഴിലാണ്.

## Microsoft Agent Framework മനസ്സിലാക്കുക

![Framework ആമുഖം](../../../translated_images/ml/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) AI ഏജന്റുകൾ നിർമ്മിക്കുന്നതിനുള്ള Microsoft-ന്റെ ഏകീകൃത ഫ്രെയിംവർക്കാണ്. പ്രൊഡക്ഷൻ, ഗവേഷണ പരിതസ്ഥിതികളിൽ കാണുന്ന വൈവിധ്യമാർന്ന ഏജന്റിക് ഉപയോഗസാഹചര്യങ്ങൾ കൈകാര്യം ചെയ്യുന്നതിനുള്ള വഴക്കം ഇത് നൽകുന്നു. അവയിൽ ഉൾപ്പെടുന്നത്:

- **ക്രമാനുസൃത ഏജന്റ് ഓർക്കസ്ട്രേഷൻ** ഘട്ടംഘട്ടമായ വർക്ക്ഫ്ലോകൾ ആവശ്യമുള്ള സാഹചര്യങ്ങളിൽ.
- **സമകാലിക ഓർക്കസ്ട്രേഷൻ** ഏജന്റുകൾക്ക് ഒരേ സമയം ജോലികൾ പൂർത്തിയാക്കേണ്ട സാഹചര്യങ്ങളിൽ.
- **ഗ്രൂപ്പ് ചാറ്റ് ഓർക്കസ്ട്രേഷൻ** ഒരു ജോലിയിൽ ഏജന്റുകൾക്ക് ഒരുമിച്ച് സഹകരിക്കാവുന്ന സാഹചര്യങ്ങളിൽ.
- **കൈമാറ്റ ഓർക്കസ്ട്രേഷൻ** ഉപജോലികൾ പൂർത്തിയാകുന്നതിനനുസരിച്ച് ഏജന്റുകൾ പരസ്പരം ജോലി കൈമാറുന്ന സാഹചര്യങ്ങളിൽ.
- **മാഗ്നറ്റിക് ഓർക്കസ്ട്രേഷൻ** ഒരു മാനേജർ ഏജന്റ് ജോലിപ്പട്ടിക സൃഷ്ടിക്കുകയും പരിഷ്കരിക്കുകയും ഉപഏജന്റുകളെ ഏകോപിപ്പിച്ച് ജോലി പൂർത്തിയാക്കുകയും ചെയ്യുന്ന സാഹചര്യങ്ങളിൽ.

പ്രൊഡക്ഷനിൽ AI ഏജന്റുകൾ ലഭ്യമാക്കുന്നതിനായി, MAF-ൽ ഇവയ്ക്കുള്ള സവിശേഷതകളും ഉൾപ്പെടുത്തിയിട്ടുണ്ട്:

- **നിരീക്ഷണസൗകര്യം** OpenTelemetry ഉപയോഗിച്ച്. Microsoft Foundry ഡാഷ്ബോർഡുകൾ വഴി AI ഏജന്റിന്റെ ഓരോ പ്രവർത്തനവും—ടൂൾ വിളിക്കൽ, ഓർക്കസ്ട്രേഷൻ ഘട്ടങ്ങൾ, യുക്തിചിന്താ പ്രവാഹങ്ങൾ, പ്രകടന നിരീക്ഷണം എന്നിവയുൾപ്പെടെ—നിരീക്ഷിക്കാനാകും.
- **സുരക്ഷ** ഏജന്റുകളെ Microsoft Foundry-യിൽ നേരിട്ട് ഹോസ്റ്റ് ചെയ്യുന്നതിലൂടെ; അതിൽ റോൾ-അധിഷ്ഠിത പ്രവേശനം, സ്വകാര്യ ഡാറ്റ കൈകാര്യം ചെയ്യൽ, അന്തർനിർമിത ഉള്ളടക്ക സുരക്ഷ എന്നിവയുള്ള നിയന്ത്രണങ്ങൾ ഉൾപ്പെടുന്നു.
- **സ്ഥിരത** ഏജന്റ് ത്രെഡുകളും വർക്ക്ഫ്ലോകളും താൽക്കാലികമായി നിർത്താനും പുനരാരംഭിക്കാനും പിശകുകളിൽനിന്ന് വീണ്ടെടുക്കാനും കഴിയുന്നതിനാൽ, കൂടുതൽ സമയം പ്രവർത്തിക്കുന്ന പ്രക്രിയകൾ സാധ്യമാകുന്നു.
- **നിയന്ത്രണം** മനുഷ്യന്റെ ഇടപെടൽ ഉൾപ്പെടുന്ന വർക്ക്ഫ്ലോകൾക്ക് പിന്തുണയുണ്ട്; മനുഷ്യന്റെ അംഗീകാരം ആവശ്യമുള്ളതായി ജോലികൾ അടയാളപ്പെടുത്താം.

Microsoft Agent Framework പരസ്പരപ്രവർത്തനക്ഷമതയ്ക്കും പ്രാധാന്യം നൽകുന്നു:

- **ക്ലൗഡ്-നിഷ്പക്ഷമായിരിക്കുക** ഏജന്റുകൾക്ക് കണ്ടെയ്‌നറുകളിലും ഓൺ-പ്രെമൈസിലും വ്യത്യസ്ത ക്ലൗഡുകളിലുമായി പ്രവർത്തിക്കാനാകും.
- **പ്രൊവൈഡർ-നിഷ്പക്ഷമായിരിക്കുക** Azure OpenAI, OpenAI എന്നിവയുൾപ്പെടെ നിങ്ങൾക്ക് ഇഷ്ടമുള്ള SDK ഉപയോഗിച്ച് ഏജന്റുകൾ സൃഷ്ടിക്കാം.
- **ഓപ്പൺ സ്റ്റാൻഡേർഡുകൾ സംയോജിപ്പിക്കുക** Agent-to-Agent പോലുള്ള പ്രോട്ടോക്കോളുകൾ ഏജന്റുകൾക്ക് ഉപയോഗിക്കാം(A2A) കൂടാതെ Model Context Protocol (MCP) മറ്റ് ഏജന്റുകളെയും ടൂളുകളെയും കണ്ടെത്താനും ഉപയോഗിക്കാനും.
- **പ്ലഗിനുകളും കണക്ടറുകളും** Microsoft Fabric, SharePoint, Pinecone, Qdrant തുടങ്ങിയ ഡാറ്റ, മെമ്മറി സേവനങ്ങളുമായി കണക്ഷനുകൾ സ്ഥാപിക്കാം.

Microsoft Agent Framework-ന്റെ ചില പ്രധാന ആശയങ്ങളിൽ ഈ സവിശേഷതകൾ എങ്ങനെ പ്രയോഗിക്കുന്നുവെന്ന് നോക്കാം.

നിങ്ങളുടെ Microsoft Agent Framework കോഡ് പ്രാദേശികമായി പ്രവർത്തിപ്പിക്കാം, ഹോസ്റ്റ് ചെയ്ത ഏജന്റായി Microsoft Foundry-യിലേക്ക് വിന്യസിക്കാം, അല്ലെങ്കിൽ Foundry പ്രോംപ്റ്റ് ഏജന്റുമായി ബന്ധിപ്പിക്കാം. പ്രോംപ്റ്റ് ഏജന്റ് ഉപയോഗിക്കുമ്പോൾ ആ ഏജന്റിന്റെ ഓർക്കസ്ട്രേഷൻ Foundry പ്രവർത്തിപ്പിക്കുന്നു; ഹോസ്റ്റ് ചെയ്ത ഏജന്റായി വിന്യസിക്കുമ്പോൾ ഓർക്കസ്ട്രേഷൻ നിങ്ങളുടെ കോഡാണ് കൈകാര്യം ചെയ്യുന്നത്, അതേസമയം ഹോസ്റ്റിംഗ് Foundry നിയന്ത്രിക്കുന്നു. പരിശോധിക്കുക: [പാഠം 02-ലെ Microsoft ഏജന്റ് തരങ്ങൾ ഒറ്റനോട്ടത്തിൽ](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) നിങ്ങളുടെ ഫ്രെയിംവർക്ക് തിരഞ്ഞെടുപ്പിനെ റൺടൈം, ഹോസ്റ്റിംഗ് തിരഞ്ഞെടുപ്പുകളിൽനിന്ന് വേർതിരിക്കാൻ.

## Microsoft Agent Framework-ന്റെ പ്രധാന ആശയങ്ങൾ

### ഏജന്റുകൾ

![Agent Framework](../../../translated_images/ml/agent-components.410a06daf87b4fef.webp)

**ഏജന്റുകൾ സൃഷ്ടിക്കൽ**

ഇൻഫറൻസ് സേവനം നിർവചിച്ചാണ് ഏജന്റ് സൃഷ്ടിക്കുന്നത് (LLM പ്രൊവൈഡർ), ഒരു
AI ഏജന്റ് പാലിക്കേണ്ട നിർദ്ദേശങ്ങളുടെ കൂട്ടം, കൂടാതെ നിയോഗിച്ച `name`.
പാഠത്തിനാവശ്യമായ ഡിപെൻഡൻസികൾ ഇൻസ്റ്റാൾ ചെയ്ത് Microsoft Foundry പ്രോജക്റ്റ് ക്രമീകരിക്കുക
ഉപയോഗിച്ച് [പാഠ സജ്ജീകരണ മാർഗ്ഗനിർദ്ദേശം](../00-course-setup/README.md) പ്രവർത്തിപ്പിക്കുന്നതിന് മുമ്പ്
ഈ ഉദാഹരണങ്ങൾ.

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

സ്വതന്ത്ര Azure OpenAI എൻഡ്‌പോയിന്റിനായി, കാണുക [പാഠം 2-ലെ Azure OpenAI ഉദാഹരണം](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework-ൽ രണ്ട് OpenAI ക്ലയന്റുകളും ഉൾപ്പെടുന്നു. അവ തമ്മിലുള്ള വ്യത്യാസം വിളിക്കുന്ന
API ആണ്:

• **`OpenAIChatClient`**: Responses API ഉപയോഗിക്കുന്നു; ഏജന്റുകൾക്കും ടൂളുകൾക്കുമായി ഈ കോഴ്‌സിൽ ഉപയോഗിക്കുന്ന പുതിയ API ഇതാണ്.

• **`OpenAIChatCompletionClient`**: Chat Completions API ഉപയോഗിക്കുന്നു; പഴയ “സന്ദേശങ്ങൾ അയച്ച് മറുപടി നേടുക” API. നിലവിലുള്ള പല ആപ്പുകളും ഇപ്പോഴും ഇത് ഉപയോഗിക്കുന്നു.

ഈ കോഴ്‌സിൽ, രണ്ട് ക്ലയന്റുകളും Microsoft Foundry-യിലെ ഒരു മോഡൽ ഡിപ്ലോയ്‌മെന്റുമായി ബന്ധിപ്പിക്കുന്നു. ഇവ നൽകുക
അവയ്ക്ക് `azure_endpoint` കൂടാതെ `credential`, എന്നിവ ഉപയോഗിച്ച് `AZURE_OPENAI_ENDPOINT` കൂടാതെ
`AZURE_OPENAI_DEPLOYMENT` മൂല്യങ്ങൾ [പാഠ സജ്ജീകരണ മാർഗ്ഗനിർദ്ദേശത്തിൽ](../00-course-setup/README.md):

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

ഏതാണ് തിരഞ്ഞെടുക്കേണ്ടതെന്ന് ഉറപ്പില്ലെങ്കിൽ, തിരഞ്ഞെടുക്കുക `OpenAIChatClient`. `model` മൂല്യം
നിങ്ങളുടെ Foundry ഡിപ്ലോയ്‌മെന്റിന്റെ പേരാണ്; അതിനാൽ ഇത് പിന്തുടരുന്നത്
[Foundry മോഡൽ വിരമിക്കൽ ഷെഡ്യൂളാണ്](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
OpenAI-യുടേതല്ല.

OpenAI-യുമായി പൊരുത്തപ്പെടുന്ന Chat Completions എൻഡ്‌പോയിന്റിനായി, അതിന്റെ അടിസ്ഥാന URL-ഉം മോഡലും വ്യക്തമാക്കുക.
ഈ [MiniMax](https://platform.minimaxi.com/) ഉദാഹരണത്തിന് ഇതും ആവശ്യമാണ് `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A പ്രോട്ടോക്കോൾ ഉപയോഗിക്കുന്ന റിമോട്ട് ഏജന്റുകൾക്കായി, കാണുക [പാഠം 11-ലെ A2A ഉദാഹരണം](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**ഏജന്റുകൾ പ്രവർത്തിപ്പിക്കൽ**

ഉപയോഗിക്കുക `agent.run()` പൂർണ്ണമായ മറുപടിക്കായി. അപ്‌ഡേറ്റുകൾ ലഭിക്കുന്നതനുസരിച്ച് സ്വീകരിക്കാൻ,
ആവർത്തിച്ച് പരിശോധിക്കുക `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

ഓരോ ഏജന്റ് റണ്ണിലും ഇത്തരം പാരാമീറ്ററുകൾ ക്രമീകരിക്കാനുള്ള ഓപ്ഷനുകളും ഉണ്ടായേക്കാം: `max_tokens` ഏജന്റ് ഉപയോഗിക്കുന്ന `tools` ആ ഏജന്റിന് വിളിക്കാനാകുന്ന `model` തന്നെയും; ഏജന്റിനായി ഉപയോഗിക്കുന്ന

ഒരു ഉപയോക്താവിന്റെ ജോലി പൂർത്തിയാക്കാൻ നിർദ്ദിഷ്ട മോഡലുകളോ ടൂളുകളോ ആവശ്യമായ സാഹചര്യങ്ങളിൽ ഇത് പ്രയോജനകരമാണ്.

**ടൂളുകൾ**

ഏജന്റിനെ നിർവചിക്കുമ്പോഴും ടൂളുകൾ നിർവചിക്കാം:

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

ഏജന്റ് പ്രവർത്തിപ്പിക്കുമ്പോഴും:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**ഏജന്റ് സെഷനുകൾ**

ഉപയോഗിക്കുക `agent.create_session()` ഓരോ റണ്ണിനും ഒരേ സെഷൻ കൈമാറി നിലനിർത്തുക
വട്ടങ്ങൾക്കിടയിലെ സംഭാഷണാവസ്ഥ. സെഷനില്ലാത്ത ഒരു റൺ, പിന്നീടുള്ള റണ്ണുമായി സന്ദർഭം പങ്കിടില്ല
.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

പിന്നീട് ഉപയോഗിക്കാനായി സെഷൻ സീരിയലൈസ് ചെയ്ത് സൂക്ഷിക്കാം:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**ഏജന്റ് മിഡിൽവെയർ**

ഉപയോക്താക്കളുടെ ജോലികൾ പൂർത്തിയാക്കാൻ ഏജന്റുകൾ ടൂളുകളുമായും LLM-കളുമായും ഇടപെടുന്നു. ചില സാഹചര്യങ്ങളിൽ, ഈ ഇടപെടലുകൾക്കിടയിൽ പ്രവർത്തനങ്ങൾ നടത്തുകയോ അവയുടെ ട്രാക്ക് സൂക്ഷിക്കുകയോ വേണം. ഏജന്റ് മിഡിൽവെയർ ഇത് സാധ്യമാക്കുന്നത് ഇങ്ങനെയാണ്:

*ഫംഗ്ഷൻ മിഡിൽവെയർ*

വിളിക്കാനിരിക്കുന്ന ഫംഗ്ഷൻ ടൂളിനും ഏജന്റിനും ഇടയിൽ ഒരു പ്രവർത്തനം നടത്താൻ ഈ മിഡിൽവെയർ സഹായിക്കുന്നു/ഉദാഹരണത്തിന്, ഫംഗ്ഷൻ കോൾ ലോഗ് ചെയ്യേണ്ടിവരുമ്പോൾ ഇത് ഉപയോഗിക്കാം.

താഴെയുള്ള കോഡിൽ `next` അടുത്ത മിഡിൽവെയറാണോ യഥാർത്ഥ ഫംഗ്ഷനാണോ വിളിക്കേണ്ടതെന്ന് നിർവചിക്കുന്നു.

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

*ചാറ്റ് മിഡിൽവെയർ*

ഏജന്റിനും LLM-ലേക്കുള്ള അഭ്യർത്ഥനകൾക്കും ഇടയിൽ ഒരു പ്രവർത്തനം നടത്താനോ അത് ലോഗ് ചെയ്യാനോ ഈ മിഡിൽവെയർ സഹായിക്കുന്നു.

ഇതിൽ പ്രധാനപ്പെട്ട വിവരങ്ങൾ അടങ്ങിയിരിക്കുന്നു; ഉദാഹരണത്തിന് `messages` AI സേവനത്തിലേക്ക് അയയ്ക്കുന്നവ.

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

**ഏജന്റ് മെമ്മറി**

ൽ [ഏജന്റ് മെമ്മറി പാഠത്തിൽ](../13-agent-memory/README.md), മെമ്മറി എന്തുകൊണ്ട് പ്രധാനമാണെന്ന് നിങ്ങൾ കണ്ടു:
നിങ്ങൾ പറഞ്ഞ കാര്യങ്ങൾ ഏജന്റിന് ഓർത്തുവെക്കാൻ ഇത് സഹായിക്കുന്നു; അതിനാൽ നിങ്ങൾക്ക് അവ വീണ്ടും പറയേണ്ടതില്ല.
മെമ്മറിക്കായി Microsoft Agent Framework മൂന്ന് അടിസ്ഥാന ഘടകങ്ങൾ നൽകുന്നു; ഓരോന്നും
മുമ്പത്തേതിനെ അടിസ്ഥാനമാക്കിയാണ് വികസിക്കുന്നത്. മൂന്നും ഒരേസമയം ആവശ്യമില്ല. സെഷനുകളിൽ തുടങ്ങി
ഏജന്റിന് ആവശ്യമുള്ളപ്പോൾ മറ്റുള്ളവ ചേർക്കുക.

*സെഷനുകളിലൂടെയുള്ള ഹ്രസ്വകാല മെമ്മറി*

ഒരു **സെഷൻ** ഒരു സംഭാഷണത്തിന്റെ ചരിത്രം സൂക്ഷിക്കുന്നു. ഏജന്റ് നിങ്ങളോട് സംസാരിക്കുമ്പോൾ ഉപയോഗിക്കുന്ന
ഒരു കുറിപ്പുപുസ്തകമായി ഇതിനെ കരുതാം. മുകളിലെ ഏജന്റ് സെഷനുകൾ വിഭാഗത്തിൽ സെഷനുകളെക്കുറിച്ച് കണ്ടു:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

പ്രത്യേകമായി ഒന്നും സജ്ജീകരിക്കേണ്ടതില്ല. Agent Framework സെഷനിലെ സന്ദേശങ്ങൾ നിങ്ങൾക്കായി
അന്തർനിർമിതമായ **ചരിത്ര പ്രൊവൈഡർ** (സന്ദേശങ്ങൾ ലോഡ് ചെയ്ത് സംരക്ഷിക്കുന്ന ഘടകം)
എന്ന `InMemoryHistoryProvider`ഉപയോഗിച്ച് പരിപാലിക്കുന്നു. നിങ്ങളുടെ പ്രോഗ്രാം പ്രവർത്തിക്കുന്നിടത്തോളം മാത്രമേ ഈ കുറിപ്പുപുസ്തകം നിലനിൽക്കൂ.

*സംഭാഷണം പിന്നീട് ഉപയോഗിക്കാനായി സംരക്ഷിക്കൽ*

ആപ്പ് വീണ്ടും ആരംഭിച്ച ശേഷവും സംഭാഷണം തുടരാൻ, സെഷൻ സംരക്ഷിച്ച് വീണ്ടും ലോഡ് ചെയ്യുക.
`to_dict()` സെഷനെയും അതിന്റെ ചരിത്രത്തെയും JSON ആയി സൂക്ഷിക്കാവുന്ന ലളിതമായ ഡാറ്റയാക്കി മാറ്റുന്നു:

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

പുനഃസ്ഥാപിച്ച സെഷനിൽ മുമ്പത്തെ സന്ദേശങ്ങൾ ഇപ്പോഴും ഉള്ളതിനാൽ ഏജന്റിന് “ലിസ്ബൺ” എന്ന് മറുപടി നൽകാനാകും.
യഥാർത്ഥ ആപ്പ് സാധാരണയായി ഓരോ ഉപയോക്താവിനുമുള്ള സംരക്ഷിച്ച സെഷൻ ഒരു ഡാറ്റാബേസിൽ സൂക്ഷിക്കും;
പ്രാദേശിക ഫയലിലല്ല.

*സന്ദർഭ പ്രൊവൈഡറുകളിലൂടെയുള്ള ദീർഘകാല മെമ്മറി*

ചിലപ്പോൾ ഒരു വസ്തുത ഏജന്റ് ഓർത്തുവെക്കേണ്ടിവരും *വ്യത്യസ്ത* സംഭാഷണങ്ങളിലുടനീളം; ഉദാഹരണത്തിന്
ഒരു യാത്രക്കാരന്റെ ഇഷ്ടപ്പെട്ട ഇരിപ്പിടം. ഒരു **സന്ദർഭ പ്രൊവൈഡർ** ഇത് കൈകാര്യം ചെയ്യുന്നു. ഇതൊരു ചെറിയ ക്ലാസാണ്; അതിൽ
ഓരോ റണ്ണിലും Agent Framework വിളിക്കുന്ന രണ്ട് ഹുക്കുകളുണ്ട്:

• **`before_run`**: മോഡലിനെ വിളിക്കുന്നതിന് മുമ്പ് പ്രവർത്തിക്കുന്നു. “ഈ യാത്രക്കാരന് ജനലരികിലെ ഇരിപ്പിടമാണ് ഇഷ്ടം” എന്നതുപോലെ, ഏജന്റ് ഓർത്തിരിക്കേണ്ട കാര്യം ചേർക്കാൻ ഇത് ഉപയോഗിക്കുക.

• **`after_run`**: മോഡൽ മറുപടി നൽകിയ ശേഷം പ്രവർത്തിക്കുന്നു. സൂക്ഷിക്കേണ്ട പുതിയ വസ്തുതകൾ കണ്ടെത്താൻ ഇത് ഉപയോഗിക്കുക.

ഒരു തരത്തിലുള്ള മുൻഗണന ഓർത്തുവെക്കുന്ന ചെറിയൊരു പ്രൊവൈഡർ ഇതാ:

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

ഇത് ഉപയോഗിക്കാൻ, പ്രൊവൈഡർ കൈമാറുക `as_agent()` അതേ `client` നിങ്ങൾ സൃഷ്ടിച്ച
ഈ പാഠത്തിന്റെ തുടക്കത്തിൽ:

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

രണ്ടാമത്തെ റൺ പുതിയ സെഷനിലാണ് തുടങ്ങുന്നത്; അതിനാൽ ആദ്യ സംഭാഷണം അതിന് കാണാനാകില്ല. എന്നിരുന്നാലും
ഏജന്റ് ജനലരികിലെ ഇരിപ്പിടം നിർദ്ദേശിക്കുന്നു, കാരണം `before_run` സംരക്ഷിച്ച മുൻഗണന അതിന്റെ നിർദ്ദേശങ്ങളിൽ ചേർത്തു
ഇതിനുമുമ്പത്തെപ്പോലെ സെഷനുകളും പ്രവർത്തിക്കുന്നു: നിങ്ങളുടെ സ്വന്തം പ്രൊവൈഡർ നൽകാത്തപക്ഷം Agent Framework സ്വയമേവ അതിന്റെ
അന്തർനിർമിത ചരിത്ര പ്രൊവൈഡർ ചേർക്കുന്നു.

ഈ ഉദാഹരണം എല്ലാ ഉപയോക്താക്കൾക്കുമുള്ള മുൻഗണനകൾ മെമ്മറിയിൽ സൂക്ഷിക്കുന്നു; പഠനത്തിനായി ഇത് മതിയാകും.
യഥാർത്ഥ ആപ്പിൽ ഓരോ ഉപയോക്താവിന്റെയും മുൻഗണനകൾ ഒരു ഡാറ്റാബേസിൽ സൂക്ഷിക്കും. തയ്യാറായ മെമ്മറി സേവനങ്ങളും
ഇതേ രീതിയിൽ ബന്ധിപ്പിക്കാം. ഉദാഹരണത്തിന്, ഐച്ഛികമായ `agent-framework-mem0` പാക്കേജ് (എഴുതിയിരുന്ന സമയത്ത് പ്രീ-റിലീസ് പതിപ്പായിരുന്ന
ത്) നൽകുന്നു `Mem0ContextProvider`, ഇത് മെമ്മറികൾ
[Mem0-ൽ](../13-agent-memory/README.md#mem0).

**ഏജന്റ് നിരീക്ഷണസൗകര്യം**

വിശ്വസനീയവും പരിപാലിക്കാവുന്നതുമായ ഏജന്റിക് സംവിധാനങ്ങൾ നിർമ്മിക്കാൻ നിരീക്ഷണസൗകര്യം പ്രധാനമാണ്. മെച്ചപ്പെട്ട നിരീക്ഷണത്തിനായി ട്രേസിംഗും മീറ്ററുകളും നൽകാൻ MAF OpenTelemetry-യുമായി സംയോജിക്കുന്നു.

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

### വർക്ക്ഫ്ലോകൾ

ഒരു ജോലി പൂർത്തിയാക്കാനുള്ള മുൻനിർവചിത ഘട്ടങ്ങളുള്ള വർക്ക്ഫ്ലോകൾ MAF നൽകുന്നു; ആ ഘട്ടങ്ങളിൽ AI ഏജന്റുകളെ ഘടകങ്ങളായി ഉൾപ്പെടുത്താനും കഴിയും.

കൂടുതൽ നിയന്ത്രിതമായ പ്രവാഹം സാധ്യമാക്കുന്ന വിവിധ ഘടകങ്ങൾ ചേർന്നാണ് വർക്ക്ഫ്ലോകൾ നിർമ്മിച്ചിരിക്കുന്നത്. കൂടാതെ, വർക്ക്ഫ്ലോകൾ **മൾട്ടി-ഏജന്റ് ഓർക്കസ്ട്രേഷനും** കൂടാതെ **ചെക്ക്‌പോയിന്റിംഗും** വർക്ക്ഫ്ലോ അവസ്ഥകൾ സംരക്ഷിക്കാനും സാധ്യമാക്കുന്നു.

ഒരു വർക്ക്ഫ്ലോയുടെ പ്രധാന ഘടകങ്ങൾ:

**എക്സിക്യൂട്ടറുകൾ**

എക്സിക്യൂട്ടറുകൾ ഇൻപുട്ട് സന്ദേശങ്ങൾ സ്വീകരിച്ച്, നിയോഗിച്ച ജോലികൾ നിർവഹിച്ച്, തുടർന്ന് ഔട്ട്പുട്ട് സന്ദേശം നൽകുന്നു. ഇതിലൂടെ വലിയ ജോലി പൂർത്തിയാക്കുന്നതിനായി വർക്ക്ഫ്ലോ മുന്നോട്ടുപോകുന്നു. എക്സിക്യൂട്ടറുകൾ AI ഏജന്റുകളോ ഇഷ്ടാനുസൃത ലോജിക്കോ ആകാം.

**എഡ്ജുകൾ**

ഒരു വർക്ക്ഫ്ലോയിൽ സന്ദേശങ്ങളുടെ പ്രവാഹം നിർവചിക്കാൻ എഡ്ജുകൾ ഉപയോഗിക്കുന്നു. അവ ഇങ്ങനെയാകാം:

*നേരിട്ടുള്ള എഡ്ജുകൾ* എക്സിക്യൂട്ടറുകൾക്കിടയിലെ ലളിതമായ ഒന്ന്-ഒന്നിലേക്കുള്ള കണക്ഷനുകൾ:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*നിബന്ധനാപരമായ എഡ്ജുകൾ* നിശ്ചിത നിബന്ധനകൾ നിറവേറ്റുമ്പോൾ സജീവമാകുന്നു. ഉദാഹരണത്തിന്, ഹോട്ടൽ മുറികൾ ലഭ്യമല്ലെങ്കിൽ, മറ്റുവഴികൾ നിർദ്ദേശിക്കാൻ ഒരു എക്സിക്യൂട്ടറിന് കഴിയും.

*Switch-case എഡ്ജുകൾ* നിർവചിച്ച നിബന്ധനകളുടെ അടിസ്ഥാനത്തിൽ സന്ദേശങ്ങൾ വ്യത്യസ്ത എക്സിക്യൂട്ടറുകളിലേക്ക് വഴിതിരിച്ചുവിടുന്നു. ഉദാഹരണത്തിന്, യാത്രക്കാരന് മുൻഗണനാ പ്രവേശനമുണ്ടെങ്കിൽ, അവരുടെ ജോലികൾ മറ്റൊരു വർക്ക്ഫ്ലോയിലൂടെ കൈകാര്യം ചെയ്യാം.

*ഫാൻ-ഔട്ട് എഡ്ജുകൾ* ഒരു സന്ദേശം ഒന്നിലധികം ലക്ഷ്യങ്ങളിലേക്ക് അയയ്ക്കുക.

*ഫാൻ-ഇൻ എഡ്ജുകൾ* വ്യത്യസ്ത എക്സിക്യൂട്ടറുകളിൽനിന്നുള്ള ഒന്നിലധികം സന്ദേശങ്ങൾ ശേഖരിച്ച് ഒരു ലക്ഷ്യത്തിലേക്ക് അയയ്ക്കുക.

**ഇവന്റുകൾ**

വർക്ക്ഫ്ലോകളുടെ നിരീക്ഷണസൗകര്യം മെച്ചപ്പെടുത്താൻ, നിർവഹണത്തിനായുള്ള അന്തർനിർമിത ഇവന്റുകൾ MAF നൽകുന്നു. അവയിൽ ഉൾപ്പെടുന്നത്:

- `WorkflowStartedEvent`  വർക്ക്ഫ്ലോ നിർവഹണം ആരംഭിക്കുന്നു
- `WorkflowOutputEvent` വർക്ക്ഫ്ലോ ഒരു ഔട്ട്പുട്ട് സൃഷ്ടിക്കുന്നു
- `WorkflowErrorEvent` വർക്ക്ഫ്ലോയിൽ ഒരു പിശക് സംഭവിക്കുന്നു
- `ExecutorInvokeEvent`  എക്സിക്യൂട്ടർ പ്രോസസ്സിംഗ് ആരംഭിക്കുന്നു
- `ExecutorCompleteEvent`  എക്സിക്യൂട്ടർ പ്രോസസ്സിംഗ് പൂർത്തിയാക്കുന്നു
- `RequestInfoEvent` ഒരു അഭ്യർത്ഥന പുറപ്പെടുവിക്കുന്നു

## വിപുലമായ MAF മാതൃകകൾ

മുകളിലെ വിഭാഗങ്ങൾ Microsoft Agent Framework-ന്റെ പ്രധാന ആശയങ്ങൾ വിശദീകരിക്കുന്നു. കൂടുതൽ സങ്കീർണ്ണമായ ഏജന്റുകൾ നിർമ്മിക്കുമ്പോൾ, പരിഗണിക്കാവുന്ന ചില വിപുലമായ മാതൃകകൾ ഇവയാണ്:

- **മിഡിൽവെയർ സംയോജനം**: ഒന്നിലധികം മിഡിൽവെയർ ഹാൻഡ്‌ലറുകൾ ശൃംഖലപ്പെടുത്തുക (ലോഗിംഗ്, ഓത്, നിരക്ക് നിയന്ത്രണം) ഏജന്റിന്റെ പെരുമാറ്റം സൂക്ഷ്മമായി നിയന്ത്രിക്കാൻ ഫംഗ്ഷൻ, ചാറ്റ് മിഡിൽവെയർ ഉപയോഗിച്ച്.
- **വർക്ക്ഫ്ലോ ചെക്ക്‌പോയിന്റിംഗ്**: ദീർഘനേരം പ്രവർത്തിക്കുന്ന ഏജന്റ് പ്രക്രിയകൾ സംരക്ഷിക്കാനും പുനരാരംഭിക്കാനും വർക്ക്ഫ്ലോ ഇവന്റുകളും സീരിയലൈസേഷനും ഉപയോഗിക്കുക.
- **ഡൈനാമിക് ടൂൾ തിരഞ്ഞെടുപ്പ്**: ഓരോ ചോദ്യത്തിനും പ്രസക്തമായ ടൂളുകൾ മാത്രം നൽകാൻ, ടൂൾ വിവരണങ്ങളിലെ RAG-ഉം MAF-ന്റെ ടൂൾ രജിസ്ട്രേഷനും സംയോജിപ്പിക്കുക.
- **മൾട്ടി-ഏജന്റ് കൈമാറ്റം**: വിശേഷജ്ഞരായ ഏജന്റുകൾക്കിടയിലെ കൈമാറ്റങ്ങൾ ക്രമീകരിക്കാൻ വർക്ക്ഫ്ലോ എഡ്ജുകളും നിബന്ധനാപരമായ റൂട്ടിംഗും ഉപയോഗിക്കുക.

## LangChain ഹോസ്റ്റിംഗ് / Microsoft Foundry-യിലെ LangGraph ഏജന്റുകൾ

Microsoft Agent Framework ഒരു **ഫ്രെയിംവർക്കുകൾക്കിടയിൽ പരസ്പരപ്രവർത്തനക്ഷമമായ** താണ് — MAF ഉപയോഗിച്ച് നിർമ്മിച്ച ഏജന്റുമാരിൽ മാത്രമായി നിങ്ങൾക്ക് പരിമിതിയില്ല. ഇതിനകം നിർമ്മിച്ച ഒരു ഏജന്റ് **LangChain** അല്ലെങ്കിൽ **LangGraph**, ഉണ്ടെങ്കിൽ, അത് **Microsoft Foundry ഹോസ്റ്റ് ചെയ്യുന്ന ഏജന്റായി** പ്രവർത്തിപ്പിക്കാം. അങ്ങനെ Foundry റൺടൈം, സെഷനുകൾ, സ്കെയിലിംഗ്, ഐഡന്റിറ്റി, പ്രോട്ടോക്കോൾ എൻഡ്‌പോയിന്റുകൾ എന്നിവ കൈകാര്യം ചെയ്യും; അതേസമയം നിങ്ങളുടെ ഏജന്റിന്റെ ലോജിക് LangGraph-ൽ തന്നെ തുടരും.

ഇത് `langchain_azure_ai.agents.hosting` പാക്കേജ് ഉപയോഗിച്ചാണ് ചെയ്യുന്നത്. Foundry ഹോസ്റ്റ് ചെയ്യുന്ന ഏജന്റുകൾ ഉപയോഗിക്കുന്ന അതേ പ്രോട്ടോക്കോളുകൾ വഴി കംപൈൽ ചെയ്ത LangGraph ഗ്രാഫ് ഇത് ലഭ്യമാക്കുന്നു.

**1. ഹോസ്റ്റിംഗ് എക്സ്ട്രാ ഇൻസ്റ്റാൾ ചെയ്യുക:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

ഈ `hosting` എക്സ്ട്രാ Foundry പ്രോട്ടോക്കോൾ ലൈബ്രറികൾ ഇൻസ്റ്റാൾ ചെയ്യുന്നു: `azure-ai-agentserver-responses` (OpenAI-യുമായി പൊരുത്തപ്പെടുന്ന `/responses` എൻഡ്‌പോയിന്റും) കൂടാതെ `azure-ai-agentserver-invocations` (പൊതുവായ `/invocations` എൻഡ്‌പോയിന്റും.).

**2. ഒരു ഹോസ്റ്റിംഗ് പ്രോട്ടോക്കോൾ തിരഞ്ഞെടുക്കുക:**

| പ്രോട്ടോക്കോൾ | ഹോസ്റ്റ് ക്ലാസ് | എൻഡ്‌പോയിന്റ് | ഉപയോഗിക്കേണ്ട സാഹചര്യം |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | OpenAI-യുമായി പൊരുത്തപ്പെടുന്ന ചാറ്റ്, സ്ട്രീമിംഗ്, പ്രതികരണ ചരിത്രം, സംഭാഷണ ത്രെഡിംഗ് എന്നിവ വേണമെങ്കിൽ — സംഭാഷണ ഏജന്റുകൾക്കായി ശുപാർശ ചെയ്യുന്ന ഡിഫോൾട്ട് ഇതാണ്. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | ഇഷ്ടാനുസൃത JSON ഘടനയോ, വെബ്‌ഹുക്ക് ശൈലിയിലുള്ള എൻഡ്‌പോയിന്റോ, സംഭാഷണാത്മകമല്ലാത്ത പ്രോസസ്സിംഗോ ആവശ്യമെങ്കിൽ. |

കാരണം **Foundry-യിലെ ഏജന്റ്-ശൈലിയിലുള്ള വികസനത്തിനുള്ള പ്രധാന API ആണ് Responses API**, അതിനാൽ മിക്ക ഏജന്റുകൾക്കും `ResponsesHostServer` ഉപയോഗിച്ച് തുടങ്ങുക.

**3. പരിസ്ഥിതി വേരിയബിളുകൾ ക്രമീകരിക്കുക** (`az login` ആദ്യം, അതിനാൽ `DefaultAzureCredential` പ്രാമാണീകരണം നടത്താൻ കഴിയും):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

ഏജന്റ് പിന്നീട് Foundry-യിൽ ഹോസ്റ്റ് ചെയ്യുന്ന ഏജന്റായി പ്രവർത്തിക്കുമ്പോൾ, പ്ലാറ്റ്‌ഫോം `FOUNDRY_PROJECT_ENDPOINT` സ്വയമേവ ചേർക്കുന്നു.

**4. Responses പ്രോട്ടോക്കോൾ വഴി LangGraph ഏജന്റിനെ ലഭ്യമാക്കുക:**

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

ഇത് പ്രാദേശികമായി `python main.py`ഉപയോഗിച്ച് പ്രവർത്തിപ്പിക്കുക, തുടർന്ന് ഒരു Responses അഭ്യർത്ഥന `http://localhost:8088/responses`.

**അയയ്ക്കുക.:**

- **സംഭാഷണങ്ങൾ**: ക്ലയന്റുകൾ `previous_response_id` അല്ലെങ്കിൽ ഒരു `conversation` ID കൈമാറി സംഭാഷണം തുടരുന്നു. നിങ്ങളുടെ ഗ്രാഫ് LangGraph ചെക്ക്‌പോയിന്റർ ഉപയോഗിച്ച് കംപൈൽ ചെയ്തിട്ടുണ്ടെങ്കിൽ, Foundry സംഭാഷണ നിലയെ ചെക്ക്‌പോയിന്റുമായി ബന്ധിപ്പിക്കുന്നു. (പ്രൊഡക്ഷനിൽ സ്ഥിരതയുള്ള ഒരു ചെക്ക്‌പോയിന്റർ ഉപയോഗിക്കുക; `MemorySaver` പ്രാദേശിക പരിശോധനയ്ക്ക്).
- **മനുഷ്യന്റെ ഇടപെടൽ**: നിങ്ങളുടെ ഗ്രാഫ് LangGraph `interrupt()`, `ResponsesHostServer` ഉപയോഗിക്കുന്നുവെങ്കിൽ, കാത്തിരിക്കുന്ന ഇടവേളയെ Responses-ൽ `function_call` / `mcp_approval_request` ഇനമായി ലഭ്യമാക്കും; ക്ലയന്റുകൾ പൊരുത്തപ്പെടുന്ന `function_call_output` / `mcp_approval_response`.
- **ID ഉപയോഗിച്ച് തുടരുന്നു.**: Foundry-യിലേക്ക് വിന്യസിക്കുക `ResponsesHostServer` ഈ പ്രാദേശിക [ഉദാഹരണം മാത്രം ഒരു Foundry വിന്യാസ ടെംപ്ലേറ്റല്ല. യഥാർത്ഥ വിന്യാസത്തിനായി, നിലവിലെ](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)ഹോസ്റ്റ് ചെയ്യുന്ന ഏജന്റിനുള്ള ക്വിക്ക്‌സ്റ്റാർട്ട് പിന്തുടരുക; അതിൽ LangChain-ന്റെ/LangGraph പാത തിരഞ്ഞെടുക്കുകയും പരിപാലിക്കപ്പെടുന്ന [Foundry ഹോസ്റ്റ് ചെയ്യുന്ന ഏജന്റ് സാമ്പിൾ](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)ഉപയോഗിക്കുകയും ചെയ്യുക. വിന്യാസത്തിന് **Foundry Project Manager** റോളും പ്രോജക്റ്റിനുള്ള അധിക മുൻവ്യവസ്ഥകളും ആവശ്യമാണ്; വിഭവങ്ങൾ സജ്ജമാക്കുന്നതിന് മുമ്പ് ടെംപ്ലേറ്റ് പരിശോധിക്കുക.

ഈ ഉദാഹരണത്തിന്റെ പ്രവർത്തിപ്പിക്കാവുന്ന പ്രാദേശിക പതിപ്പ് [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py)എന്നതിൽ ലഭ്യമാണ്. Invocations പ്രോട്ടോക്കോൾ, ഇഷ്ടാനുസൃത അഭ്യർത്ഥന സ്കീമകൾ, പ്രശ്നപരിഹാരം എന്നിവ ഉൾപ്പെടുന്ന LangGraph ഹോസ്റ്റിംഗിന്റെ പൂർണ്ണ മാർഗ്ഗനിർദ്ദേശത്തിന്, [LangGraph ഏജന്റുകളെ Foundry ഹോസ്റ്റ് ചെയ്യുന്ന ഏജന്റുകളായി ഹോസ്റ്റ് ചെയ്യുക](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## കോഡ് സാമ്പിളുകൾ 

Microsoft Agent Framework-നുള്ള കോഡ് സാമ്പിളുകൾ ഈ ശേഖരത്തിൽ `xx-python-agent-framework` എന്നതിന് കീഴിലും `xx-dotnet-agent-framework` ഫയലുകളിലും ലഭ്യമാണ്.

## Microsoft Agent Framework-നെക്കുറിച്ച് കൂടുതൽ ചോദ്യങ്ങളുണ്ടോ?

ചേരൂ: [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) മറ്റ് പഠിതാക്കളുമായി ബന്ധപ്പെടാനും, ഓഫീസ് അവേഴ്‌സിൽ പങ്കെടുക്കാനും, നിങ്ങളുടെ AI ഏജന്റുകളെക്കുറിച്ചുള്ള ചോദ്യങ്ങൾക്ക് ഉത്തരം നേടാനും.
## മുൻ പാഠം

[AI ഏജന്റുകൾക്കായുള്ള മെമ്മറി](../13-agent-memory/README.md)

## അടുത്ത പാഠം

[കമ്പ്യൂട്ടർ ഉപയോഗിക്കുന്ന ഏജന്റുകളെ നിർമ്മിക്കൽ (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->