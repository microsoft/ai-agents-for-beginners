# Microsoft Agent Framework പരിചയപ്പെടാം

![Agent Framework](../../../translated_images/ml/lesson-14-thumbnail.90df0065b9d234ee.webp)

### ആമുഖം

ഈ പാഠത്തിൽ ഉൾപ്പെടുന്ന വിഷയങ്ങൾ:

- Microsoft Agent Framework മനസ്സിലാക്കൽ: പ്രധാന സവിശേഷതകളും പ്രയോജനങ്ങളും  
- Microsoft Agent Framework-ന്റെ പ്രധാന ആശയങ്ങൾ പരിചയപ്പെടൽ
- വിപുലമായ MAF പാറ്റേണുകൾ: വർക്ക്ഫ്ലോകൾ, മിഡിൽവെയർ, മെമ്മറി

## പഠന ലക്ഷ്യങ്ങൾ

ഈ പാഠം പൂർത്തിയാക്കിയ ശേഷം നിങ്ങൾക്ക് ഇവ ചെയ്യാനാകും:

- Microsoft Agent Framework ഉപയോഗിച്ച് പ്രൊഡക്ഷന് തയ്യാറായ AI ഏജന്റുകൾ നിർമ്മിക്കുക
- Microsoft Agent Framework-ന്റെ അടിസ്ഥാന സവിശേഷതകൾ നിങ്ങളുടെ ഏജന്റിക് ഉപയോഗ സാഹചര്യങ്ങളിൽ പ്രയോഗിക്കുക
- വർക്ക്ഫ്ലോകൾ, മിഡിൽവെയർ, ഒബ്സർവബിലിറ്റി എന്നിവയുൾപ്പെടെയുള്ള വിപുലമായ പാറ്റേണുകൾ ഉപയോഗിക്കുക

## കോഡ് ഉദാഹരണങ്ങൾ 

കോഡ് ഉദാഹരണങ്ങൾ: [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) ഈ റിപ്പോസിറ്ററിയിൽ `xx-python-agent-framework` കൂടാതെ `xx-dotnet-agent-framework` ഫയലുകളിൽ ലഭ്യമാണ്.

## Microsoft Agent Framework മനസ്സിലാക്കൽ

![ഫ്രെയിംവർക്ക് ആമുഖം](../../../translated_images/ml/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) AI ഏജന്റുകളെ നിർമ്മിക്കുന്നതിനുള്ള Microsoft-ന്റെ ഏകീകൃത ഫ്രെയിംവർക്കാണ്. പ്രൊഡക്ഷൻ, ഗവേഷണ പരിതസ്ഥിതികളിൽ കാണപ്പെടുന്ന വൈവിധ്യമാർന്ന ഏജന്റിക് ഉപയോഗ സാഹചര്യങ്ങൾ കൈകാര്യം ചെയ്യാനുള്ള വഴക്കം ഇത് നൽകുന്നു. അവയിൽ ചിലത്:

- **ക്രമാനുഗത ഏജന്റ് ഓർക്കസ്ട്രേഷൻ** ഘട്ടം ഘട്ടമായുള്ള വർക്ക്ഫ്ലോകൾ ആവശ്യമായ സാഹചര്യങ്ങളിൽ.
- **സമകാലിക ഓർക്കസ്ട്രേഷൻ** ഏജന്റുകൾ ഒരേ സമയം ടാസ്കുകൾ പൂർത്തിയാക്കേണ്ട സാഹചര്യങ്ങളിൽ.
- **ഗ്രൂപ്പ് ചാറ്റ് ഓർക്കസ്ട്രേഷൻ** ഏജന്റുകൾക്ക് ഒരു ടാസ്കിൽ ഒരുമിച്ച് സഹകരിക്കാൻ കഴിയുന്ന സാഹചര്യങ്ങളിൽ.
- **ഹാൻഡ്ഓഫ് ഓർക്കസ്ട്രേഷൻ** ഉപടാസ്കുകൾ പൂർത്തിയാകുമ്പോൾ ഏജന്റുകൾ ടാസ്ക് പരസ്പരം കൈമാറുന്ന സാഹചര്യങ്ങളിൽ.
- **മാഗ്നറ്റിക് ഓർക്കസ്ട്രേഷൻ** ഒരു മാനേജർ ഏജന്റ് ടാസ്ക് പട്ടിക സൃഷ്ടിക്കുകയും മാറ്റുകയും, ടാസ്ക് പൂർത്തിയാക്കാൻ ഉപഏജന്റുകളെ ഏകോപിപ്പിക്കുകയും ചെയ്യുന്ന സാഹചര്യങ്ങളിൽ.

പ്രൊഡക്ഷനിൽ AI ഏജന്റുകളെ ലഭ്യമാക്കുന്നതിനായി MAF-ൽ ഈ സവിശേഷതകളും ഉൾപ്പെടുത്തിയിട്ടുണ്ട്:

- **ഒബ്സർവബിലിറ്റി** OpenTelemetry ഉപയോഗിച്ച് ടൂൾ ഇൻവോക്കേഷൻ, ഓർക്കസ്ട്രേഷൻ ഘട്ടങ്ങൾ, റീസണിങ് ഫ്ലോകൾ എന്നിവയുൾപ്പെടെ AI ഏജന്റിന്റെ ഓരോ പ്രവർത്തനവും നിരീക്ഷിക്കാനും Microsoft Foundry ഡാഷ്ബോർഡുകളിലൂടെ പ്രകടനം നിരീക്ഷിക്കാനും കഴിയും.
- **സുരക്ഷ** റോൾ അടിസ്ഥാനമാക്കിയുള്ള ആക്സസ്, സ്വകാര്യ ഡാറ്റ കൈകാര്യം ചെയ്യൽ, ബിൽറ്റ്-ഇൻ ഉള്ളടക്ക സുരക്ഷ തുടങ്ങിയ സുരക്ഷാ നിയന്ത്രണങ്ങൾ ഉൾപ്പെടുന്ന Microsoft Foundry-യിൽ ഏജന്റുകളെ നേരിട്ട് ഹോസ്റ്റ് ചെയ്യുന്നതിലൂടെ.
- **ദൃഢത** ഏജന്റ് ത്രെഡുകൾക്കും വർക്ക്ഫ്ലോകൾക്കും താൽക്കാലികമായി നിർത്താനും പുനരാരംഭിക്കാനും പിശകുകളിൽ നിന്ന് വീണ്ടെടുക്കാനും കഴിയുന്നതിനാൽ ദീർഘനേരം പ്രവർത്തിക്കുന്ന പ്രക്രിയകൾ സാധ്യമാകുന്നു.
- **നിയന്ത്രണം** മനുഷ്യന്റെ അംഗീകാരം ആവശ്യമാണെന്ന് ടാസ്കുകൾ അടയാളപ്പെടുത്തുന്ന ഹ്യൂമൻ-ഇൻ-ദി-ലൂപ്പ് വർക്ക്ഫ്ലോകൾ പിന്തുണയ്ക്കുന്നതിനാൽ.

പരസ്പര പ്രവർത്തനക്ഷമതയും Microsoft Agent Framework ലക്ഷ്യമിടുന്നു:

- **ക്ലൗഡ്-നിരപേക്ഷത** - ഏജന്റുകൾക്ക് കണ്ടെയ്നറുകളിലും ഓൺ-പ്രെമിസിലും വിവിധ ക്ലൗഡുകളിലും പ്രവർത്തിക്കാനാകും.
- **ദാതാവ്-നിരപേക്ഷത** - Azure OpenAI, OpenAI എന്നിവയുൾപ്പെടെ നിങ്ങൾക്ക് ഇഷ്ടമുള്ള SDK വഴി ഏജന്റുകളെ സൃഷ്ടിക്കാം.
- **ഓപ്പൺ സ്റ്റാൻഡേർഡുകളുടെ സംയോജനം** - ഏജന്റുകൾക്ക് Agent-to-Agent(A2A) പോലുള്ള പ്രോട്ടോക്കോളുകളും Model Context Protocol (MCP) ഉപയോഗിച്ച് മറ്റ് ഏജന്റുകളെയും ടൂളുകളെയും കണ്ടെത്താനും ഉപയോഗിക്കാനും കഴിയും.
- **പ്ലഗിനുകളും കണക്ടറുകളും** - Microsoft Fabric, SharePoint, Pinecone, Qdrant തുടങ്ങിയ ഡാറ്റ, മെമ്മറി സേവനങ്ങളുമായി കണക്ഷനുകൾ സൃഷ്ടിക്കാം.

Microsoft Agent Framework-ന്റെ ചില അടിസ്ഥാന ആശയങ്ങളിൽ ഈ സവിശേഷതകൾ എങ്ങനെ പ്രയോഗിക്കുന്നുവെന്ന് നോക്കാം.

നിങ്ങളുടെ Microsoft Agent Framework കോഡ് ലോക്കലായി പ്രവർത്തിപ്പിക്കുകയോ Microsoft Foundry-യിൽ ഹോസ്റ്റ് ചെയ്ത ഏജന്റായി വിന്യസിക്കുകയോ Foundry പ്രോംപ്റ്റ് ഏജന്റുമായി ബന്ധിപ്പിക്കുകയോ ചെയ്യാം. പ്രോംപ്റ്റ് ഏജന്റ് ഉപയോഗിക്കുമ്പോൾ അതിന്റെ ഓർക്കസ്ട്രേഷൻ Foundry പ്രവർത്തിപ്പിക്കുന്നു; ഹോസ്റ്റ് ചെയ്ത ഏജന്റിനെ വിന്യസിക്കുമ്പോൾ നിങ്ങളുടെ കോഡ് ഓർക്കസ്ട്രേഷൻ നിയന്ത്രിക്കുകയും Foundry ഹോസ്റ്റിങ് കൈകാര്യം ചെയ്യുകയും ചെയ്യുന്നു. കാണുക: [പാഠം 02-ലെ Microsoft ഏജന്റ് തരങ്ങളുടെ സംക്ഷിപ്ത അവലോകനം](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) ഫ്രെയിംവർക്ക് തിരഞ്ഞെടുപ്പ് റൺടൈം, ഹോസ്റ്റിങ് തിരഞ്ഞെടുപ്പുകളിൽ നിന്ന് വേർതിരിച്ച് മനസ്സിലാക്കാൻ.

## Microsoft Agent Framework-ന്റെ പ്രധാന ആശയങ്ങൾ

### ഏജന്റുകൾ

![Agent Framework](../../../translated_images/ml/agent-components.410a06daf87b4fef.webp)

**ഏജന്റുകളെ സൃഷ്ടിക്കൽ**

ഇൻഫറൻസ് സേവനം (LLM ദാതാവ്), AI ഏജന്റ് പിന്തുടരേണ്ട
നിർദ്ദേശങ്ങളുടെ ഒരു കൂട്ടം, ഏൽപ്പിച്ച `name`.
കോഴ്‌സ് ഡിപെൻഡൻസികൾ ഇൻസ്റ്റാൾ ചെയ്ത് നിങ്ങളുടെ Microsoft Foundry പ്രോജക്റ്റ് കോൺഫിഗർ ചെയ്യുക
ഇതിനായി [കോഴ്‌സ് സെറ്റപ്പ് ഗൈഡ്](../00-course-setup/README.md) ഉപയോഗിക്കുക, പ്രവർത്തിപ്പിക്കുന്നതിന് മുമ്പ്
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

ഒരു സ്വതന്ത്ര Azure OpenAI എൻഡ്‌പോയിന്റിനായി കാണുക: [പാഠം 2-ലെ Azure OpenAI ഉദാഹരണം](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework-ൽ രണ്ട് OpenAI ക്ലയന്റുകളും ഉൾപ്പെടുന്നു. അവ തമ്മിലുള്ള വ്യത്യാസം
അവ ഏത് API വിളിക്കുന്നു എന്നതാണ്:

• **`OpenAIChatClient`**: ഈ കോഴ്‌സിൽ ഏജന്റുകൾക്കും ടൂളുകൾക്കുമായി ഉപയോഗിക്കുന്ന പുതിയ API ആയ Responses API ഉപയോഗിക്കുന്നു.

• **`OpenAIChatCompletionClient`**: നിലവിലുള്ള പല ആപ്പുകളും ഇപ്പോഴും ഉപയോഗിക്കുന്ന, പഴയ "സന്ദേശങ്ങൾ അയയ്ക്കുക, ഒരു സന്ദേശം തിരികെ നേടുക" API ആയ Chat Completions API ഉപയോഗിക്കുന്നു.

ഈ കോഴ്‌സിൽ രണ്ട് ക്ലയന്റുകളും Microsoft Foundry-യിലെ ഒരു മോഡൽ വിന്യാസത്തിലേക്ക് കണക്റ്റ് ചെയ്യുന്നു. അവയ്ക്ക് നൽകേണ്ടത്
ഇവയാണ്: `azure_endpoint` കൂടാതെ `credential`, ഇതിനായി ഉപയോഗിക്കേണ്ടത് `AZURE_OPENAI_ENDPOINT` കൂടാതെ
`AZURE_OPENAI_DEPLOYMENT` മൂല്യങ്ങളാണ്; ഇവ ലഭിക്കുന്നത് [കോഴ്‌സ് സെറ്റപ്പ് ഗൈഡിൽ നിന്നാണ്](../00-course-setup/README.md):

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

ഏതാണ് തിരഞ്ഞെടുക്കേണ്ടതെന്ന് ഉറപ്പില്ലെങ്കിൽ തിരഞ്ഞെടുക്കുക: `OpenAIChatClient`. ഈ `model` മൂല്യം
നിങ്ങളുടെ Foundry വിന്യാസത്തിന്റെ പേരാണ്; അതിനാൽ ഇത് പിന്തുടരുന്നത്
[Foundry മോഡൽ വിരമിക്കൽ ഷെഡ്യൂളാണ്](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
OpenAI-യുടേത് അല്ല.

OpenAI-യുമായി പൊരുത്തപ്പെടുന്ന Chat Completions എൻഡ്‌പോയിന്റിനായി അതിന്റെ അടിസ്ഥാന URL-ഉം മോഡലും വ്യക്തമാക്കുക.
ഈ [MiniMax](https://platform.minimaxi.com/) ഉദാഹരണത്തിന് ഇതും ആവശ്യമാണ്: `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A പ്രോട്ടോക്കോൾ ഉപയോഗിക്കുന്ന റിമോട്ട് ഏജന്റുകൾക്കായി കാണുക: [പാഠം 11-ലെ A2A ഉദാഹരണം](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**ഏജന്റുകളെ പ്രവർത്തിപ്പിക്കൽ**

ഉപയോഗിക്കുക: `agent.run()` ഒരു പൂർണ്ണ പ്രതികരണത്തിനായി. അപ്ഡേറ്റുകൾ എത്തുമ്പോൾ തന്നെ ലഭിക്കാൻ,
ഇതിലൂടെ ആവർത്തിക്കുക: `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

ഓരോ ഏജന്റ് റണ്ണിലും ഏജന്റ് ഉപയോഗിക്കുന്ന `max_tokens` ഏജന്റിന് വിളിക്കാൻ കഴിയുന്ന `tools` കൂടാതെ ഏജന്റിനായി ഉപയോഗിക്കുന്ന `model` എന്നിവ പോലുള്ള പാരാമീറ്ററുകൾ ഇഷ്ടാനുസൃതമാക്കാനുള്ള ഓപ്ഷനുകളും ഉണ്ടാകാം.

ഒരു ഉപയോക്താവിന്റെ ടാസ്ക് പൂർത്തിയാക്കാൻ പ്രത്യേക മോഡലുകളോ ടൂളുകളോ ആവശ്യമായ സാഹചര്യങ്ങളിൽ ഇത് പ്രയോജനകരമാണ്.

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

ഏജന്റിനെ പ്രവർത്തിപ്പിക്കുമ്പോഴും നിർവചിക്കാം:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**ഏജന്റ് സെഷനുകൾ**

ഉപയോഗിക്കുക: `agent.create_session()` സംഭാഷണ ടേണുകളിലുടനീളം അവസ്ഥ നിലനിർത്താൻ ഓരോ റണ്ണിലേക്കും
അതേ സെഷൻ കൈമാറുക. സെഷനില്ലാത്ത ഒരു റൺ, സന്ദർഭം
പിന്നീടുള്ള റണ്ണുമായി പങ്കിടില്ല.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

പിന്നീടുള്ള ഉപയോഗത്തിനായി സൂക്ഷിക്കാൻ നിങ്ങൾക്ക് സെഷൻ സീരിയലൈസ് ചെയ്യാം:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**ഏജന്റ് മിഡിൽവെയർ**

ഉപയോക്താവിന്റെ ടാസ്കുകൾ പൂർത്തിയാക്കാൻ ഏജന്റുകൾ ടൂളുകളുമായും LLM-കളുമായും ഇടപെടുന്നു. ചില സാഹചര്യങ്ങളിൽ ഈ ഇടപെടലുകൾക്കിടയിൽ പ്രവർത്തനങ്ങൾ നടത്താനോ നിരീക്ഷിക്കാനോ നാം ആഗ്രഹിക്കുന്നു. ഏജന്റ് മിഡിൽവെയർ ഇത് സാധ്യമാക്കുന്നു:

*ഫങ്ഷൻ മിഡിൽവെയർ*

ഏജന്റിനും അത് വിളിക്കാൻ പോകുന്ന ഫങ്ഷൻ/ടൂളിനുമിടയിൽ ഒരു പ്രവർത്തനം നടത്താൻ ഈ മിഡിൽവെയർ അനുവദിക്കുന്നു. ഉദാഹരണത്തിന്, ഫങ്ഷൻ കോളിൽ ലോഗിങ് നടത്താൻ ആഗ്രഹിക്കുമ്പോൾ ഇത് ഉപയോഗിക്കാം.

താഴെയുള്ള കോഡിൽ `next` അടുത്ത മിഡിൽവെയറാണോ യഥാർത്ഥ ഫങ്ഷനാണോ വിളിക്കേണ്ടതെന്ന് നിർവചിക്കുന്നു.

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

*ചാറ്റ് മിഡിൽവെയർ*

ഏജന്റിനും LLM-നുമിടയിലെ അഭ്യർത്ഥനകൾക്കിടയിൽ ഒരു പ്രവർത്തനം നടത്താനോ ലോഗ് ചെയ്യാനോ ഈ മിഡിൽവെയർ അനുവദിക്കുന്നു.

ഇതിൽ പ്രധാനപ്പെട്ട വിവരങ്ങൾ അടങ്ങിയിരിക്കുന്നു, ഉദാഹരണത്തിന് `messages` AI സേവനത്തിലേക്ക് അയയ്ക്കുന്നവ.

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

**ഏജന്റ് മെമ്മറി**

ഇവിടെ: [ഏജന്റ് മെമ്മറി പാഠത്തിൽ](../13-agent-memory/README.md), മെമ്മറി പ്രധാനമായിരിക്കുന്നത് എന്തുകൊണ്ടാണെന്ന് നിങ്ങൾ കണ്ടു:
നിങ്ങൾ പറഞ്ഞത് ഓർക്കാൻ അത് ഏജന്റിനെ സഹായിക്കുന്നു; അതിനാൽ ആവർത്തിച്ചു പറയേണ്ടതില്ല.
Microsoft Agent Framework മെമ്മറിക്കായി മൂന്ന് അടിസ്ഥാന ഘടകങ്ങൾ നൽകുന്നു; ഓരോന്നും
മുമ്പുള്ളതിനെ അടിസ്ഥാനമാക്കിയാണ് നിർമ്മിച്ചിരിക്കുന്നത്. മൂന്നും ഒരേസമയം ആവശ്യമില്ല. സെഷനുകളിൽ തുടങ്ങി,
നിങ്ങളുടെ ഏജന്റിന് ആവശ്യമാകുമ്പോൾ മറ്റുള്ളവ ചേർക്കുക.

*സെഷനുകൾ ഉപയോഗിച്ചുള്ള ഹ്രസ്വകാല മെമ്മറി*

ഒരു **സെഷൻ** ഒരു സംഭാഷണത്തിന്റെ ചരിത്രം സൂക്ഷിക്കുന്നു. നിങ്ങൾ സംസാരിക്കുമ്പോൾ ഏജന്റ് സൂക്ഷിക്കുന്ന
ഒരു നോട്ട്പാഡായി അതിനെ കരുതാം. മുകളിലെ ഏജന്റ് സെഷനുകൾ വിഭാഗത്തിൽ നിങ്ങൾ സെഷനുകളെ പരിചയപ്പെട്ടു:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

അധികമായി ഒന്നും സെറ്റപ്പ് ചെയ്യേണ്ടതില്ല. Agent Framework സെഷനിലെ സന്ദേശങ്ങൾ
നിങ്ങൾക്കായി സൂക്ഷിക്കുന്നു; ഇതിനായി ഉപയോഗിക്കുന്നത് ബിൽറ്റ്-ഇൻ **ഹിസ്റ്ററി പ്രൊവൈഡറാണ്** (സന്ദേശങ്ങൾ ലോഡ് ചെയ്യുകയും സംരക്ഷിക്കുകയും ചെയ്യുന്ന ഘടകം)
അതിന്റെ പേര് `InMemoryHistoryProvider`. നിങ്ങളുടെ പ്രോഗ്രാം പ്രവർത്തിക്കുന്നിടത്തോളം മാത്രമേ ഈ നോട്ട്പാഡ് നിലനിൽക്കൂ.

*പിന്നീടത്തേക്ക് ഒരു സംഭാഷണം സംരക്ഷിക്കൽ*

ആപ്പ് പുനരാരംഭിച്ചതിന് ശേഷവും സംഭാഷണം തുടരാൻ സെഷൻ സംരക്ഷിച്ച് വീണ്ടും ലോഡ് ചെയ്യുക.
`to_dict()` സെഷനെയും അതിന്റെ ചരിത്രത്തെയും JSON ആയി സൂക്ഷിക്കാവുന്ന സാധാരണ ഡാറ്റയാക്കി മാറ്റുന്നു:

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

പുനഃസ്ഥാപിച്ച സെഷനിൽ നേരത്തെയുള്ള സന്ദേശങ്ങൾ ഇപ്പോഴും ഉള്ളതിനാൽ
ഏജന്റിന് "Lisbon" എന്ന് ഉത്തരം നൽകാനാകും. ഒരു യഥാർത്ഥ ആപ്പ് സാധാരണയായി ഓരോ ഉപയോക്താവിനും ഒരു സെഷൻ
ലോക്കൽ ഫയലിലല്ല, ഡാറ്റാബേസിലാണ് സംരക്ഷിക്കുക.

*കോൺടെക്സ്റ്റ് പ്രൊവൈഡറുകൾ ഉപയോഗിച്ചുള്ള ദീർഘകാല മെമ്മറി*

ചിലപ്പോൾ ഒരു വസ്തുത *വ്യത്യസ്ത* സംഭാഷണങ്ങളിലുടനീളം ഏജന്റ് ഓർക്കേണ്ടതുണ്ട്, ഉദാഹരണത്തിന്
ഒരു യാത്രക്കാരന്റെ പ്രിയപ്പെട്ട സീറ്റ്. ഒരു **കോൺടെക്സ്റ്റ് പ്രൊവൈഡർ** ഇത് കൈകാര്യം ചെയ്യുന്നു. ഓരോ റണ്ണിലും Agent Framework വിളിക്കുന്ന
രണ്ട് ഹുക്കുകളുള്ള ഒരു ചെറിയ ക്ലാസാണിത്:

• **`before_run`**: മോഡലിനെ വിളിക്കുന്നതിന് മുമ്പ് പ്രവർത്തിക്കുന്നു. "ഈ യാത്രക്കാരൻ ജനലിനടുത്തുള്ള സീറ്റാണ് ഇഷ്ടപ്പെടുന്നത്" എന്നതുപോലെ ഏജന്റ് ഓർക്കേണ്ട കാര്യങ്ങൾ ചേർക്കാൻ ഇത് ഉപയോഗിക്കുക.

• **`after_run`**: മോഡൽ മറുപടി നൽകിയ ശേഷം പ്രവർത്തിക്കുന്നു. സൂക്ഷിക്കേണ്ട പുതിയ വസ്തുതകൾ കണ്ടെത്താൻ ഇത് ഉപയോഗിക്കുക.

ഒരു തരം മുൻഗണന ഓർത്തുവയ്ക്കുന്ന ഒരു ചെറിയ പ്രൊവൈഡർ ഇതാ:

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

ഇത് ഉപയോഗിക്കാൻ പ്രൊവൈഡറെ ഇതിലേക്ക് കൈമാറുക: `as_agent()` അതേ `client` ഉപയോഗിച്ച്; ഇത് നിങ്ങൾ സൃഷ്ടിച്ചത്
ഈ പാഠത്തിന്റെ തുടക്കത്തിലാണ്:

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

രണ്ടാമത്തെ റൺ ഒരു പുതിയ സെഷൻ ആരംഭിക്കുന്നു, അതിനാൽ അതിന് ആദ്യ സംഭാഷണം കാണാനാകില്ല.
എങ്കിലും ഏജന്റ് ജനലിനടുത്തുള്ള സീറ്റ് നിർദ്ദേശിക്കുന്നു, കാരണം `before_run` സംരക്ഷിച്ച മുൻഗണന
അതിന്റെ നിർദ്ദേശങ്ങളിൽ ചേർത്തു. സെഷനുകളും മുമ്പത്തെപ്പോലെ പ്രവർത്തിക്കുന്നു: നിങ്ങൾ സ്വന്തമായി ഹിസ്റ്ററി പ്രൊവൈഡർ നൽകുന്നില്ലെങ്കിൽ Agent Framework അതിന്റെ
ബിൽറ്റ്-ഇൻ ഹിസ്റ്ററി പ്രൊവൈഡർ സ്വയമേവ ചേർക്കുന്നു.

ഈ ഉദാഹരണം എല്ലാ ഉപയോക്താക്കളുടെയും മുൻഗണനകൾ മെമ്മറിയിൽ സൂക്ഷിക്കുന്നു; പഠനത്തിന് അത് മതിയാകും.
ഒരു യഥാർത്ഥ ആപ്പിൽ നിങ്ങൾ അവ ഓരോ ഉപയോക്താവിനും ഡാറ്റാബേസിൽ സംരക്ഷിക്കും. മുൻകൂട്ടി തയ്യാറാക്കിയ മെമ്മറി സേവനങ്ങളും
ഇതേ രീതിയിൽ ബന്ധിപ്പിക്കാം. ഉദാഹരണത്തിന്, ഓപ്ഷണൽ ആയ `agent-framework-mem0` പാക്കേജ് (എഴുതുന്ന സമയത്ത്
പ്രീറിലീസ് പതിപ്പ്) നൽകുന്നത് `Mem0ContextProvider`, ഇത് മെമ്മറികൾ സൂക്ഷിക്കുന്നത്
[Mem0-ലാണ്](../13-agent-memory/README.md#mem0).

**ഏജന്റ് ഒബ്സർവബിലിറ്റി**

വിശ്വസനീയവും പരിപാലിക്കാൻ എളുപ്പവുമായ ഏജന്റിക് സിസ്റ്റങ്ങൾ നിർമ്മിക്കുന്നതിന് ഒബ്സർവബിലിറ്റി പ്രധാനമാണ്. മെച്ചപ്പെട്ട ഒബ്സർവബിലിറ്റിക്കായി ട്രേസിങ്ങും മീറ്ററുകളും നൽകാൻ MAF, OpenTelemetry-യുമായി സംയോജിക്കുന്നു.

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

ഒരു ടാസ്ക് പൂർത്തിയാക്കാനുള്ള മുൻകൂട്ടി നിർവചിച്ച ഘട്ടങ്ങളും അവയിലെ ഘടകങ്ങളായി AI ഏജന്റുകളും ഉൾപ്പെടുന്ന വർക്ക്ഫ്ലോകൾ MAF നൽകുന്നു.

മെച്ചപ്പെട്ട കൺട്രോൾ ഫ്ലോ അനുവദിക്കുന്ന വിവിധ ഘടകങ്ങളാണ് വർക്ക്ഫ്ലോകൾ ഉൾക്കൊള്ളുന്നത്. വർക്ക്ഫ്ലോകൾ സാധ്യമാക്കുന്നത് **മൾട്ടി-ഏജന്റ് ഓർക്കസ്ട്രേഷനും** കൂടാതെ **ചെക്ക്പോയിന്റിങ്ങുമാണ്** വർക്ക്ഫ്ലോ അവസ്ഥകൾ സംരക്ഷിക്കാൻ.

ഒരു വർക്ക്ഫ്ലോയുടെ അടിസ്ഥാന ഘടകങ്ങൾ ഇവയാണ്:

**എക്സിക്യൂട്ടറുകൾ**

എക്സിക്യൂട്ടറുകൾ ഇൻപുട്ട് സന്ദേശങ്ങൾ സ്വീകരിക്കുകയും ഏൽപ്പിച്ച ടാസ്കുകൾ നിർവഹിക്കുകയും തുടർന്ന് ഒരു ഔട്ട്പുട്ട് സന്ദേശം സൃഷ്ടിക്കുകയും ചെയ്യുന്നു. ഇത് വലിയ ടാസ്ക് പൂർത്തിയാക്കുന്നതിലേക്ക് വർക്ക്ഫ്ലോയെ മുന്നോട്ടു കൊണ്ടുപോകുന്നു. എക്സിക്യൂട്ടറുകൾ AI ഏജന്റുകളോ കസ്റ്റം ലോജിക്കോ ആകാം.

**എഡ്ജുകൾ**

ഒരു വർക്ക്ഫ്ലോയിലെ സന്ദേശങ്ങളുടെ പ്രവാഹം നിർവചിക്കാൻ എഡ്ജുകൾ ഉപയോഗിക്കുന്നു. അവ ഇവയാകാം:

*നേരിട്ടുള്ള എഡ്ജുകൾ* - എക്സിക്യൂട്ടറുകൾ തമ്മിലുള്ള ലളിതമായ വൺ-ടു-വൺ കണക്ഷനുകൾ:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*സോപാധിക എഡ്ജുകൾ* - ഒരു നിശ്ചിത വ്യവസ്ഥ പാലിക്കപ്പെടുമ്പോൾ സജീവമാകുന്നു. ഉദാഹരണത്തിന്, ഹോട്ടൽ മുറികൾ ലഭ്യമല്ലെങ്കിൽ ഒരു എക്സിക്യൂട്ടറിന് മറ്റ് ഓപ്ഷനുകൾ നിർദ്ദേശിക്കാം.

*സ്വിച്ച്-കേസ് എഡ്ജുകൾ* - നിർവചിച്ച വ്യവസ്ഥകളെ അടിസ്ഥാനമാക്കി സന്ദേശങ്ങൾ വ്യത്യസ്ത എക്സിക്യൂട്ടറുകളിലേക്ക് അയയ്ക്കുന്നു. ഉദാഹരണത്തിന്, ഒരു യാത്രാ ഉപഭോക്താവിന് മുൻഗണനാ ആക്സസ് ഉണ്ടെങ്കിൽ അവരുടെ ടാസ്കുകൾ മറ്റൊരു വർക്ക്ഫ്ലോ വഴി കൈകാര്യം ചെയ്യാം.

*ഫാൻ-ഔട്ട് എഡ്ജുകൾ* - ഒരു സന്ദേശം ഒന്നിലധികം ലക്ഷ്യങ്ങളിലേക്ക് അയയ്ക്കുന്നു.

*ഫാൻ-ഇൻ എഡ്ജുകൾ* - വ്യത്യസ്ത എക്സിക്യൂട്ടറുകളിൽ നിന്നുള്ള ഒന്നിലധികം സന്ദേശങ്ങൾ ശേഖരിച്ച് ഒരു ലക്ഷ്യത്തിലേക്ക് അയയ്ക്കുന്നു.

**ഇവന്റുകൾ**

പരിശോധിക്കുക: `event.type` ഓരോന്നിലെയും `WorkflowEvent` എന്താണ് സംഭവിച്ചതെന്ന് കാണാൻ:

- `started` - വർക്ക്ഫ്ലോ എക്സിക്യൂഷൻ ആരംഭിക്കുന്നു
- `output` - വർക്ക്ഫ്ലോ ഇതിൽ ഒരു ഔട്ട്പുട്ട് സൃഷ്ടിക്കുന്നു: `event.data`
- `failed` - വർക്ക്ഫ്ലോ ഒരു പിശകോടെ അവസാനിക്കുന്നു
- `executor_invoked` - ഒരു എക്സിക്യൂട്ടർ പ്രോസസിങ് ആരംഭിക്കുന്നു
- `executor_completed` - ഒരു എക്സിക്യൂട്ടർ പ്രോസസിങ് പൂർത്തിയാക്കുന്നു
- `request_info` - ഒരു എക്സിക്യൂട്ടർ ഇൻപുട്ട് ആവശ്യപ്പെടുന്നു. ഉപയോഗിക്കുക: `event.request_id` ഉത്തരം അയയ്ക്കാൻ.

## വിപുലമായ MAF പാറ്റേണുകൾ

മുകളിലെ വിഭാഗങ്ങൾ Microsoft Agent Framework-ന്റെ പ്രധാന ആശയങ്ങൾ ഉൾക്കൊള്ളുന്നു. കൂടുതൽ സങ്കീർണ്ണമായ ഏജന്റുകൾ നിർമ്മിക്കുമ്പോൾ പരിഗണിക്കാവുന്ന ചില വിപുലമായ പാറ്റേണുകൾ ഇതാ:

- **മിഡിൽവെയർ കോമ്പോസിഷൻ**: ഒന്നിലധികം മിഡിൽവെയർ ഹാൻഡ്ലറുകൾ ശൃംഖലയായി ബന്ധിപ്പിക്കുക (ലോഗിങ്, ഓതന്റിക്കേഷൻ, നിരക്ക് പരിമിതപ്പെടുത്തൽ) ഏജന്റിന്റെ പെരുമാറ്റത്തിൽ സൂക്ഷ്മമായ നിയന്ത്രണത്തിനായി ഫങ്ഷൻ, ചാറ്റ് മിഡിൽവെയർ ഉപയോഗിച്ച്.
- **വർക്ക്ഫ്ലോ ചെക്ക്പോയിന്റിങ്**: ദീർഘനേരം പ്രവർത്തിക്കുന്ന ഏജന്റ് പ്രക്രിയകൾ സംരക്ഷിക്കാനും പുനരാരംഭിക്കാനും വർക്ക്ഫ്ലോ ഇവന്റുകളും സീരിയലൈസേഷനും ഉപയോഗിക്കുക.
- **ഡൈനാമിക് ടൂൾ തിരഞ്ഞെടുപ്പ്**: ഓരോ ചോദ്യത്തിനും പ്രസക്തമായ ടൂളുകൾ മാത്രം ലഭ്യമാക്കാൻ ടൂൾ വിവരണങ്ങളിലെ RAG, MAF-ന്റെ ടൂൾ രജിസ്ട്രേഷനുമായി സംയോജിപ്പിക്കുക.
- **മൾട്ടി-ഏജന്റ് ഹാൻഡ്ഓഫ്**: വിദഗ്ധ ഏജന്റുകൾ തമ്മിലുള്ള കൈമാറ്റങ്ങൾ ഏകോപിപ്പിക്കാൻ വർക്ക്ഫ്ലോ എഡ്ജുകളും സോപാധിക റൂട്ടിങ്ങും ഉപയോഗിക്കുക.

## LangChain ഹോസ്റ്റ് ചെയ്യൽ / Microsoft Foundry-യിലെ LangGraph ഏജന്റുകൾ

Microsoft Agent Framework **ഫ്രെയിംവർക്കുകൾക്കിടയിൽ പരസ്പരപ്രവർത്തനക്ഷമമാണ്** — MAF ഉപയോഗിച്ച് എഴുതിയ ഏജന്റുകളിൽ മാത്രം നിങ്ങൾക്ക് പരിമിതിയില്ല. ഇതിനകം നിർമ്മിച്ച ഒരു ഏജന്റ് ഉണ്ടെങ്കിൽ **LangChain** അല്ലെങ്കിൽ **LangGraph**, അതിനെ ഇങ്ങനെ പ്രവർത്തിപ്പിക്കാം: **Microsoft Foundry ഹോസ്റ്റ് ചെയ്യുന്ന ഏജന്റ്** അങ്ങനെ Foundry റൺടൈം, സെഷനുകൾ, സ്കെയിലിംഗ്, ഐഡന്റിറ്റി, പ്രോട്ടോക്കോൾ എൻഡ്‌പോയിന്റുകൾ എന്നിവ നിങ്ങൾക്കായി കൈകാര്യം ചെയ്യും; അതേസമയം നിങ്ങളുടെ ഏജന്റിന്റെ ലജിക് LangGraph-ൽ തന്നെ തുടരും.

ഇത് ചെയ്യുന്നത് `langchain_azure_ai.agents.hosting` പാക്കേജ് ഉപയോഗിച്ചാണ്. Foundry ഹോസ്റ്റ് ചെയ്യുന്ന ഏജന്റുകൾ ഉപയോഗിക്കുന്ന അതേ പ്രോട്ടോക്കോളുകളിലൂടെ കംപൈൽ ചെയ്ത LangGraph ഗ്രാഫ് ഇത് ലഭ്യമാക്കുന്നു.

**1. ഹോസ്റ്റിംഗ് എക്സ്ട്രാ ഇൻസ്റ്റാൾ ചെയ്യുക:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

ഈ `hosting` എക്സ്ട്രാ Foundry പ്രോട്ടോക്കോൾ ലൈബ്രറികൾ ഇൻസ്റ്റാൾ ചെയ്യുന്നു: `azure-ai-agentserver-responses` (OpenAI-യുമായി പൊരുത്തപ്പെടുന്ന `/responses` എൻഡ്‌പോയിന്റും) കൂടാതെ `azure-ai-agentserver-invocations` (പൊതുവായ `/invocations` എൻഡ്‌പോയിന്റും).

**2. ഹോസ്റ്റിംഗ് പ്രോട്ടോക്കോൾ തിരഞ്ഞെടുക്കുക:**

| പ്രോട്ടോക്കോൾ | ഹോസ്റ്റ് ക്ലാസ് | എൻഡ്‌പോയിന്റ് | എപ്പോൾ ഉപയോഗിക്കണം |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | OpenAI-യുമായി പൊരുത്തപ്പെടുന്ന ചാറ്റ്, സ്ട്രീമിംഗ്, പ്രതികരണങ്ങളുടെ ചരിത്രം, സംഭാഷണ ത്രെഡിംഗ് എന്നിവ വേണമെങ്കിൽ — സംഭാഷണ ഏജന്റുകൾക്കായി ശുപാർശ ചെയ്യുന്ന ഡിഫോൾട്ട് ഇതാണ്. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | ഇഷ്ടാനുസൃത JSON ഘടനയോ, വെബ്‌ഹുക്ക്-രീതിയിലുള്ള എൻഡ്‌പോയിന്റോ, സംഭാഷണാത്മകമല്ലാത്ത പ്രോസസ്സിംഗോ ആവശ്യമുണ്ടെങ്കിൽ. |

കാരണം **Foundry-യിലെ ഏജന്റ്-ശൈലിയിലുള്ള വികസനത്തിനുള്ള പ്രാഥമിക API ആണ് Responses API**, മിക്ക ഏജന്റുകൾക്കും ആദ്യം ഉപയോഗിക്കേണ്ടത് `ResponsesHostServer` ആണ്.

**3. പരിസ്ഥിതി വേരിയബിളുകൾ ക്രമീകരിക്കുക** (`az login` ആദ്യം `DefaultAzureCredential` പ്രാമാണീകരണം നടത്താൻ കഴിയും):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

പിന്നീട് ഏജന്റ് Foundry-യിൽ ഹോസ്റ്റ് ചെയ്ത ഏജന്റായി പ്രവർത്തിക്കുമ്പോൾ, പ്ലാറ്റ്ഫോം `FOUNDRY_PROJECT_ENDPOINT` സ്വയമേവ ചേർക്കുന്നു.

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

ഇത് പ്രാദേശികമായി പ്രവർത്തിപ്പിക്കുക `python main.py`എന്നിട്ട് ഇതിലേക്ക് ഒരു Responses അഭ്യർത്ഥന അയയ്ക്കുക: `http://localhost:8088/responses`.

**പ്രധാന പ്രവർത്തനരീതികൾ:**

- **സംഭാഷണങ്ങൾ**: ക്ലയന്റുകൾ സംഭാഷണം തുടരാൻ നൽകുന്നത് `previous_response_id` അല്ലെങ്കിൽ ഒരു `conversation` ID ആണ്. നിങ്ങളുടെ ഗ്രാഫ് LangGraph ചെക്ക്‌പോയിന്റർ ഉപയോഗിച്ച് കംപൈൽ ചെയ്തിട്ടുണ്ടെങ്കിൽ, Foundry സംഭാഷണ നിലയെ ചെക്ക്‌പോയിന്റുമായി ബന്ധിപ്പിക്കുന്നു (പ്രൊഡക്ഷനിൽ സ്ഥിരതയുള്ള ചെക്ക്‌പോയിന്റർ ഉപയോഗിക്കുക; `MemorySaver` പ്രാദേശിക പരിശോധനയ്ക്ക് ഇത് മതിയാകും).
- **മനുഷ്യന്റെ ഇടപെടൽ**: നിങ്ങളുടെ ഗ്രാഫ് LangGraph ഉപയോഗിക്കുന്നുവെങ്കിൽ `interrupt()`, `ResponsesHostServer` തീർപ്പാകാത്ത interrupt-നെ Responses `function_call` / `mcp_approval_request` ഇനമായി ലഭ്യമാക്കുന്നു; പൊരുത്തപ്പെടുന്ന ഒരു `function_call_output` / `mcp_approval_response`.
- **ഉപയോഗിച്ച് ക്ലയന്റുകൾ പുനരാരംഭിക്കുന്നു**: ഈ പ്രാദേശിക `ResponsesHostServer` ഉദാഹരണം മാത്രം കൊണ്ട് Foundry വിന്യാസത്തിനുള്ള ടെംപ്ലേറ്റ് ആകില്ല. യഥാർത്ഥ വിന്യാസത്തിന് നിലവിലുള്ള [ഹോസ്റ്റ് ചെയ്ത ഏജന്റിനുള്ള ക്വിക്ക്‌സ്റ്റാർട്ട്](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)തിരഞ്ഞെടുത്ത്, അതിലെ LangChain/LangGraph പാത ഉപയോഗിക്കുകയും പരിപാലിക്കപ്പെടുന്ന [Foundry ഹോസ്റ്റ് ചെയ്യുന്ന ഏജന്റിന്റെ സാമ്പിൾ](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)ഉപയോഗിക്കുകയും ചെയ്യുക. വിന്യാസത്തിന് **Foundry Project Manager** റോളും അധിക പ്രോജക്റ്റ് മുൻവ്യവസ്ഥകളും ആവശ്യമാണ്; വിഭവങ്ങൾ പ്രൊവിഷൻ ചെയ്യുന്നതിന് മുമ്പ് ടെംപ്ലേറ്റ് പരിശോധിക്കുക.

ഈ ഉദാഹരണത്തിന്റെ പ്രവർത്തിപ്പിക്കാവുന്ന പ്രാദേശിക പതിപ്പ് ഇവിടെ ലഭ്യമാണ്: [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Invocations പ്രോട്ടോക്കോൾ, ഇഷ്ടാനുസൃത അഭ്യർത്ഥന സ്കീമകൾ, പ്രശ്നപരിഹാരം എന്നിവ ഉൾപ്പെടുന്ന LangGraph ഹോസ്റ്റിംഗിന്റെ പൂർണ്ണമായ മാർഗ്ഗനിർദ്ദേശത്തിന് കാണുക: [LangGraph ഏജന്റുകളെ Foundry ഹോസ്റ്റ് ചെയ്യുന്ന ഏജന്റുകളായി ഹോസ്റ്റ് ചെയ്യുക](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## കോഡ് സാമ്പിളുകൾ 

Microsoft Agent Framework-നുള്ള കോഡ് സാമ്പിളുകൾ ഈ റിപ്പോസിറ്ററിയിൽ ഇവിടെ കണ്ടെത്താം: `xx-python-agent-framework` കൂടാതെ `xx-dotnet-agent-framework` ഫയലുകളിലും.

## Microsoft Agent Framework-നെക്കുറിച്ച് കൂടുതൽ ചോദ്യങ്ങളുണ്ടോ?

ചേരൂ: [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) മറ്റ് പഠിതാക്കളെ പരിചയപ്പെടാനും, ഓഫീസ് അവേഴ്‌സിൽ പങ്കെടുക്കാനും, നിങ്ങളുടെ AI ഏജന്റുകളെക്കുറിച്ചുള്ള ചോദ്യങ്ങൾക്ക് ഉത്തരം നേടാനും.
## മുൻ പാഠം

[AI ഏജന്റുകൾക്കായുള്ള മെമ്മറി](../13-agent-memory/README.md)

## അടുത്ത പാഠം

[കമ്പ്യൂട്ടർ ഉപയോഗിക്കുന്ന ഏജന്റുകളെ നിർമ്മിക്കൽ (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->