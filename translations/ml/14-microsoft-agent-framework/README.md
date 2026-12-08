# Microsoft Agent Framework പര്യവേക്ഷണം

![Agent Framework](../../../translated_images/ml/lesson-14-thumbnail.90df0065b9d234ee.webp)

### ആമുഖം

ഈ പാഠത്തിൽ ഉൾപ്പെടുന്നത്:

- Microsoft Agent Framework മനസ്സിലാക്കൽ: പ്രധാന സവിശേഷതകളും മൂല്യവും  
- Microsoft Agent Framework-ന്റെ പ്രധാന ആശയങ്ങൾ പര്യവേക്ഷണം ചെയ്യൽ
- വിപുലമായ MAF മാതൃകകൾ: വർക്ക്ഫ്ലോകൾ, മിഡിൽവെയർ, മെമ്മറി

## പഠനലക്ഷ്യങ്ങൾ

ഈ പാഠം പൂർത്തിയാക്കിയ ശേഷം, നിങ്ങൾക്ക് താഴെ പറയുന്നവ ചെയ്യാനാകും:

- Microsoft Agent Framework ഉപയോഗിച്ച് പ്രൊഡക്ഷൻ-റെഡി AI ഏജന്റുകൾ നിർമ്മിക്കുക
- നിങ്ങളുടെ Agentic ഉപയോഗസാഹചര്യങ്ങളിൽ Microsoft Agent Framework-ന്റെ പ്രധാന സവിശേഷതകൾ പ്രയോഗിക്കുക
- വർക്ക്ഫ്ലോകൾ, മിഡിൽവെയർ, നിരീക്ഷണക്ഷമത എന്നിവയുൾപ്പെടെയുള്ള വിപുലമായ മാതൃകകൾ ഉപയോഗിക്കുക

## കോഡ് ഉദാഹരണങ്ങൾ 

ഇതിനായുള്ള കോഡ് ഉദാഹരണങ്ങൾ [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) ഈ റിപ്പോസിറ്ററിയിൽ ഇവിടെ കണ്ടെത്താം: `xx-python-agent-framework` കൂടാതെ `xx-dotnet-agent-framework` ഫയലുകൾ.

## Microsoft Agent Framework മനസ്സിലാക്കൽ

![Framework ആമുഖം](../../../translated_images/ml/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) AI ഏജന്റുകൾ നിർമ്മിക്കുന്നതിനുള്ള Microsoft-ന്റെ ഏകീകൃത ഫ്രെയിംവർക്കാണ്. പ്രൊഡക്ഷൻ, ഗവേഷണ പരിതസ്ഥിതികളിൽ കാണുന്ന വൈവിധ്യമാർന്ന agentic ഉപയോഗസാഹചര്യങ്ങൾ കൈകാര്യം ചെയ്യാൻ ഇത് വഴക്കം നൽകുന്നു; അവയിൽ ഇവ ഉൾപ്പെടുന്നു:

- **ക്രമാനുസൃത ഏജന്റ് ഓർക്കസ്ട്രേഷൻ** ഘട്ടംഘട്ടമായ വർക്ക്ഫ്ലോകൾ ആവശ്യമുള്ള സാഹചര്യങ്ങളിൽ.
- **സമാന്തര ഓർക്കസ്ട്രേഷൻ** ഏജന്റുകൾക്ക് ഒരേ സമയം ജോലികൾ പൂർത്തിയാക്കേണ്ട സാഹചര്യങ്ങളിൽ.
- **ഗ്രൂപ്പ് ചാറ്റ് ഓർക്കസ്ട്രേഷൻ** ഒരു ജോലിയിൽ ഏജന്റുകൾക്ക് ഒരുമിച്ച് സഹകരിക്കാവുന്ന സാഹചര്യങ്ങളിൽ.
- **കൈമാറ്റ ഓർക്കസ്ട്രേഷൻ** ഉപജോലികൾ പൂർത്തിയാകുന്നതിനനുസരിച്ച് ഏജന്റുകൾ പരസ്പരം ജോലി കൈമാറുന്ന സാഹചര്യങ്ങളിൽ.
- **മാഗ്നറ്റിക് ഓർക്കസ്ട്രേഷൻ** ഒരു മാനേജർ ഏജന്റ് ജോലിപ്പട്ടിക സൃഷ്ടിക്കുകയും പരിഷ്കരിക്കുകയും, ജോലി പൂർത്തിയാക്കുന്നതിനായി ഉപഏജന്റുകളുടെ ഏകോപനം കൈകാര്യം ചെയ്യുകയും ചെയ്യുന്ന സാഹചര്യങ്ങളിൽ.

പ്രൊഡക്ഷനിൽ AI ഏജന്റുകൾ നൽകുന്നതിനായി, MAF താഴെ പറയുന്ന സവിശേഷതകളും ഉൾപ്പെടുത്തിയിട്ടുണ്ട്:

- **നിരീക്ഷണക്ഷമത** OpenTelemetry ഉപയോഗിച്ച്; AI ഏജന്റിന്റെ ഓരോ പ്രവർത്തനവും—ടൂൾ വിളികൾ, ഓർക്കസ്ട്രേഷൻ ഘട്ടങ്ങൾ, റീസണിംഗ് പ്രവാഹങ്ങൾ, Microsoft Foundry ഡാഷ്ബോർഡുകൾ വഴിയുള്ള പ്രകടന നിരീക്ഷണം എന്നിവയുൾപ്പെടെ—നിരീക്ഷിക്കാം.
- **സുരക്ഷ** Microsoft Foundry-യിൽ ഏജന്റുകളെ നേറ്റീവായി ഹോസ്റ്റ് ചെയ്യുന്നതിലൂടെ; ഇതിൽ റോൾ-അധിഷ്ഠിത ആക്‌സസ്, സ്വകാര്യ ഡാറ്റ കൈകാര്യം ചെയ്യൽ, ബിൽറ്റ്-ഇൻ ഉള്ളടക്ക സുരക്ഷ തുടങ്ങിയ സുരക്ഷാ നിയന്ത്രണങ്ങൾ ഉൾപ്പെടുന്നു.
- **സ്ഥിരത** ഏജന്റ് ത്രെഡുകളും വർക്ക്ഫ്ലോകളും താൽക്കാലികമായി നിർത്താനും പുനരാരംഭിക്കാനും പിശകുകളിൽ നിന്ന് വീണ്ടെടുക്കാനും കഴിയുന്നതിനാൽ, ദൈർഘ്യമേറിയ പ്രക്രിയകൾ സാധ്യമാകുന്നു.
- **നിയന്ത്രണം** മനുഷ്യ ഇടപെടലുള്ള വർക്ക്ഫ്ലോകൾ പിന്തുണയ്ക്കുന്നതിനാൽ, മനുഷ്യന്റെ അംഗീകാരം ആവശ്യമുള്ളതായി ജോലികൾ അടയാളപ്പെടുത്താനാകും.

Microsoft Agent Framework പരസ്പര പ്രവർത്തനക്ഷമതയിലും ശ്രദ്ധ കേന്ദ്രീകരിക്കുന്നു:

- **ക്ലൗഡ്-നിഷ്പക്ഷമായിരിക്കുക** - ഏജന്റുകൾക്ക് കണ്ടെയ്‌നറുകളിലും, ഓൺ-പ്രെമിസിലും, വിവിധ ക്ലൗഡുകളിലുമായി പ്രവർത്തിക്കാം.
- **പ്രൊവൈഡർ-നിഷ്പക്ഷമായിരിക്കുക** - Azure OpenAI, OpenAI എന്നിവയുൾപ്പെടെ നിങ്ങൾക്ക് ഇഷ്ടമുള്ള SDK ഉപയോഗിച്ച് ഏജന്റുകൾ സൃഷ്ടിക്കാം
- **ഓപ്പൺ സ്റ്റാൻഡേർഡുകൾ സംയോജിപ്പിക്കുക** - Agent-to-Agent പോലുള്ള പ്രോട്ടോക്കോളുകൾ ഏജന്റുകൾക്ക് ഉപയോഗിക്കാം(A2A) കൂടാതെ Model Context Protocol (MCP) മറ്റ് ഏജന്റുകളെയും ടൂളുകളെയും കണ്ടെത്താനും ഉപയോഗിക്കാനും.
- **പ്ലഗിനുകളും കണക്ടറുകളും** - Microsoft Fabric, SharePoint, Pinecone, Qdrant തുടങ്ങിയ ഡാറ്റാ, മെമ്മറി സേവനങ്ങളിലേക്ക് കണക്ഷനുകൾ സ്ഥാപിക്കാം.

Microsoft Agent Framework-ന്റെ ചില പ്രധാന ആശയങ്ങളിൽ ഈ സവിശേഷതകൾ എങ്ങനെ പ്രയോഗിക്കുന്നുവെന്ന് നോക്കാം.

നിങ്ങളുടെ Microsoft Agent Framework കോഡ് ലോക്കലായി പ്രവർത്തിപ്പിക്കാം, ഹോസ്റ്റ് ചെയ്ത ഏജന്റായി Microsoft Foundry-യിൽ വിന്യസിക്കാം, അല്ലെങ്കിൽ Foundry prompt agent-ലേക്ക് ബന്ധിപ്പിക്കാം. Prompt agent ഉപയോഗിക്കുമ്പോൾ ആ ഏജന്റിന്റെ ഓർക്കസ്ട്രേഷൻ Foundry പ്രവർത്തിപ്പിക്കുന്നു; ഹോസ്റ്റ് ചെയ്ത ഏജന്റായി വിന്യസിക്കുമ്പോൾ, Foundry ഹോസ്റ്റിംഗ് കൈകാര്യം ചെയ്യുമ്പോഴും ഓർക്കസ്ട്രേഷൻ നിങ്ങളുടെ കോഡാണ് നിയന്ത്രിക്കുന്നത്. അവലോകനം ചെയ്യുക [പാഠം 02-ലെ Microsoft ഏജന്റ് തരങ്ങൾ ഒറ്റനോട്ടത്തിൽ](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) നിങ്ങളുടെ ഫ്രെയിംവർക്ക് തിരഞ്ഞെടുപ്പിനെ റൺടൈം, ഹോസ്റ്റിംഗ് തിരഞ്ഞെടുപ്പുകളിൽ നിന്ന് വേർതിരിക്കാൻ.

## Microsoft Agent Framework-ന്റെ പ്രധാന ആശയങ്ങൾ

### ഏജന്റുകൾ

![Agent Framework](../../../translated_images/ml/agent-components.410a06daf87b4fef.webp)

**ഏജന്റുകൾ സൃഷ്ടിക്കൽ**

ഇൻഫറൻസ് സേവനം നിർവചിച്ചുകൊണ്ടാണ് ഏജന്റ് സൃഷ്ടിക്കുന്നത് (LLM പ്രൊവൈഡർ)ഒരു
AI ഏജന്റ് പിന്തുടരേണ്ട നിർദ്ദേശങ്ങളുടെ കൂട്ടവും, നിയോഗിച്ചിട്ടുള്ള `name`.
കോഴ്‌സിന്റെ ഡിപെൻഡൻസികൾ ഇൻസ്റ്റാൾ ചെയ്ത് Microsoft Foundry പ്രോജക്റ്റ് കോൺഫിഗർ ചെയ്യുക
ഉപയോഗിച്ച് [കോഴ്‌സ് സജ്ജീകരണ ഗൈഡ്](../00-course-setup/README.md) പ്രവർത്തിപ്പിക്കുന്നതിന് മുമ്പ്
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
OpenAI-യും ഉപയോഗിക്കുന്നുവെങ്കിൽ, സജ്ജീകരിക്കുക `OPENAI_API_KEY` നിങ്ങളുടെ പരിതസ്ഥിതിയിൽ. `OpenAIChatClient`
Responses API ഉപയോഗിക്കുന്നു, അതേസമയം `OpenAIChatCompletionClient` Chat Completions API ഉപയോഗിക്കുന്നു.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

OpenAI-യുമായി പൊരുത്തപ്പെടുന്ന Chat Completions എൻഡ്‌പോയിന്റിനായി, അതിന്റെ അടിസ്ഥാന URL-ഉം മോഡലും വ്യക്തമാക്കുക.
ഈ [MiniMax](https://platform.minimaxi.com/) ഉദാഹരണത്തിനും ഇത് ആവശ്യമാണ് `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A പ്രോട്ടോക്കോൾ ഉപയോഗിക്കുന്ന റിമോട്ട് ഏജന്റുകൾക്കായി, കാണുക [പാഠം 11-ലെ A2A ഉദാഹരണം](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**ഏജന്റുകൾ പ്രവർത്തിപ്പിക്കൽ**

ഉപയോഗിക്കുക `agent.run()` പൂർണ്ണമായ പ്രതികരണത്തിനായി. അപ്‌ഡേറ്റുകൾ ലഭിക്കുന്നതനുസരിച്ച് സ്വീകരിക്കാൻ,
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

ഓരോ ഏജന്റ് റണ്ണിനും ഇഷ്ടാനുസൃതമാക്കാവുന്ന ഓപ്ഷനുകൾ ഉണ്ടായിരിക്കാം; ഉദാഹരണത്തിന് `max_tokens` ഏജന്റ് ഉപയോഗിക്കുന്നത്, `tools` ആ ഏജന്റിന് വിളിക്കാനാകുന്നവ, കൂടാതെ ഏജന്റിനായി ഉപയോഗിക്കുന്ന `model` തന്നെയും.

ഒരു ഉപയോക്താവിന്റെ ജോലി പൂർത്തിയാക്കാൻ പ്രത്യേക മോഡലുകളോ ടൂളുകളോ ആവശ്യമായ സാഹചര്യങ്ങളിൽ ഇത് പ്രയോജനകരമാണ്.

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
ടേണുകൾക്കിടയിലെ സംഭാഷണാവസ്ഥ. സെഷനില്ലാതെ നടത്തുന്ന ഒരു റൺ, പിന്നീട് നടത്തുന്ന റണ്ണുമായി സന്ദർഭം പങ്കിടില്ല
അതോടൊപ്പം.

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

ഉപയോക്താക്കളുടെ ജോലികൾ പൂർത്തിയാക്കാൻ ഏജന്റുകൾ ടൂളുകളുമായും LLM-കളുമായും ഇടപഴകുന്നു. ചില സാഹചര്യങ്ങളിൽ, ഈ ഇടപെടലുകൾക്കിടയിൽ എന്തെങ്കിലും പ്രവർത്തിപ്പിക്കാനോ നിരീക്ഷിക്കാനോ നമുക്ക് വേണ്ടിവരും. ഏജന്റ് മിഡിൽവെയർ അതിന് സഹായിക്കുന്നു:

*ഫംഗ്ഷൻ മിഡിൽവെയർ*

വിളിക്കാനിരിക്കുന്ന ഫംഗ്ഷൻ ടൂളിനും ഏജന്റിനും ഇടയിൽ ഒരു പ്രവർത്തനം നടത്താൻ ഈ മിഡിൽവെയർ സഹായിക്കുന്നു/ഫംഗ്ഷൻ കോൾ ലോഗ് ചെയ്യേണ്ടിവരുന്നത് ഇതിന്റെ ഒരു ഉദാഹരണമാണ്.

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

ഏജന്റിനും LLM-ലേക്കുള്ള അഭ്യർത്ഥനകൾക്കുമിടയിൽ ഒരു പ്രവർത്തനം നടത്താനോ ലോഗ് ചെയ്യാനോ ഈ മിഡിൽവെയർ സഹായിക്കുന്നു.

ഇതിൽ പ്രധാനപ്പെട്ട വിവരങ്ങൾ ഉൾപ്പെടുന്നു; ഉദാഹരണത്തിന് `messages` AI സേവനത്തിലേക്ക് അയയ്ക്കുന്നവ.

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

ഇതിൽ ചർച്ച ചെയ്തതുപോലെ `Agentic Memory` പാഠത്തിൽ, വ്യത്യസ്ത സന്ദർഭങ്ങളിൽ ഏജന്റിന് പ്രവർത്തിക്കാൻ മെമ്മറി പ്രധാനമാണ്. MAF നിരവധി തരത്തിലുള്ള മെമ്മറികൾ നൽകുന്നു:

*ഇൻ-മെമ്മറി സംഭരണം*

ആപ്ലിക്കേഷൻ പ്രവർത്തിക്കുന്ന സമയത്ത് സെഷനുകളിൽ സൂക്ഷിക്കുന്ന മെമ്മറിയാണിത്.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*സ്ഥിരമായ സന്ദേശങ്ങൾ*

വിവിധ സെഷനുകളിലുടനീളമുള്ള സംഭാഷണ ചരിത്രം സൂക്ഷിക്കാൻ ഈ മെമ്മറി ഉപയോഗിക്കുന്നു. ഇത് നിർവചിക്കുന്നത് `chat_message_store_factory` :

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

*ഡൈനാമിക് മെമ്മറി*

ഏജന്റുകൾ പ്രവർത്തിപ്പിക്കുന്നതിന് മുമ്പ് ഈ മെമ്മറി സന്ദർഭത്തിലേക്ക് ചേർക്കുന്നു. ഈ മെമ്മറികൾ mem0 പോലുള്ള ബാഹ്യ സേവനങ്ങളിൽ സൂക്ഷിക്കാം:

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

**ഏജന്റ് നിരീക്ഷണക്ഷമത**

വിശ്വസനീയവും പരിപാലിക്കാൻ എളുപ്പവുമായ agentic സംവിധാനങ്ങൾ നിർമ്മിക്കുന്നതിന് നിരീക്ഷണക്ഷമത പ്രധാനമാണ്. മെച്ചപ്പെട്ട നിരീക്ഷണക്ഷമതയ്ക്കായി ട്രേസിംഗും മീറ്ററുകളും നൽകാൻ MAF OpenTelemetry-യുമായി സംയോജിക്കുന്നു.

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

ഒരു ജോലി പൂർത്തിയാക്കാനുള്ള മുൻകൂട്ടി നിർവചിച്ച ഘട്ടങ്ങളുള്ള വർക്ക്ഫ്ലോകൾ MAF നൽകുന്നു; ആ ഘട്ടങ്ങളിൽ AI ഏജന്റുകൾ ഘടകങ്ങളായി ഉൾപ്പെടുന്നു.

നിയന്ത്രണ പ്രവാഹം മെച്ചമായി കൈകാര്യം ചെയ്യാൻ സഹായിക്കുന്ന വിവിധ ഘടകങ്ങൾ ചേർന്നാണ് വർക്ക്ഫ്ലോകൾ നിർമ്മിച്ചിരിക്കുന്നത്. വർക്ക്ഫ്ലോകൾ ഇവയും സാധ്യമാക്കുന്നു: **മൾട്ടി-ഏജന്റ് ഓർക്കസ്ട്രേഷൻ** കൂടാതെ **ചെക്ക്‌പോയിന്റിംഗ്** വർക്ക്ഫ്ലോ നിലകൾ സംരക്ഷിക്കാൻ.

ഒരു വർക്ക്ഫ്ലോയുടെ പ്രധാന ഘടകങ്ങൾ:

**എക്സിക്യൂട്ടറുകൾ**

എക്സിക്യൂട്ടറുകൾ ഇൻപുട്ട് സന്ദേശങ്ങൾ സ്വീകരിച്ച്, അവയ്ക്ക് നിയോഗിച്ച ജോലികൾ നിർവഹിച്ചശേഷം ഔട്ട്പുട്ട് സന്ദേശം സൃഷ്ടിക്കുന്നു. ഇതിലൂടെ വലിയ ജോലി പൂർത്തിയാക്കുന്നതിലേക്ക് വർക്ക്ഫ്ലോ മുന്നേറുന്നു. എക്സിക്യൂട്ടറുകൾ AI ഏജന്റുകളോ ഇഷ്ടാനുസൃത ലോജിക്കോ ആകാം.

**എഡ്ജുകൾ**

വർക്ക്ഫ്ലോയിലെ സന്ദേശങ്ങളുടെ പ്രവാഹം നിർവചിക്കാൻ എഡ്ജുകൾ ഉപയോഗിക്കുന്നു. അവ ഇങ്ങനെയാകാം:

*നേരിട്ടുള്ള എഡ്ജുകൾ* - എക്സിക്യൂട്ടറുകൾക്കിടയിലെ ലളിതമായ ഒന്ന്-ടു-ഒന്ന് കണക്ഷനുകൾ:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*കണ്ടീഷണൽ എഡ്ജുകൾ* - ഒരു പ്രത്യേക നിബന്ധന പാലിക്കുമ്പോൾ സജീവമാകുന്നു. ഉദാഹരണത്തിന്, ഹോട്ടൽ മുറികൾ ലഭ്യമല്ലെങ്കിൽ മറ്റുള്ളവ നിർദേശിക്കാൻ ഒരു എക്സിക്യൂട്ടറിന് കഴിയും.

*Switch-case എഡ്ജുകൾ* - നിർവചിച്ച നിബന്ധനകളെ അടിസ്ഥാനമാക്കി സന്ദേശങ്ങൾ വിവിധ എക്സിക്യൂട്ടറുകളിലേക്ക് വഴിതിരിച്ചുവിടുന്നു. ഉദാഹരണത്തിന്, യാത്രക്കാരന് മുൻഗണനാ ആക്‌സസ് ഉണ്ടെങ്കിൽ അവരുടെ ജോലികൾ മറ്റൊരു വർക്ക്ഫ്ലോയിലൂടെ കൈകാര്യം ചെയ്യാം.

*ഫാൻ-ഔട്ട് എഡ്ജുകൾ* - ഒരു സന്ദേശം ഒന്നിലധികം ലക്ഷ്യങ്ങളിലേക്ക് അയയ്ക്കുക.

*ഫാൻ-ഇൻ എഡ്ജുകൾ* - വിവിധ എക്സിക്യൂട്ടറുകളിൽ നിന്നുള്ള ഒന്നിലധികം സന്ദേശങ്ങൾ ശേഖരിച്ച് ഒരു ലക്ഷ്യത്തിലേക്ക് അയയ്ക്കുക.

**ഇവന്റുകൾ**

വർക്ക്ഫ്ലോകളുടെ നിരീക്ഷണക്ഷമത മെച്ചപ്പെടുത്താൻ, നിർവഹണത്തിനായുള്ള ബിൽറ്റ്-ഇൻ ഇവന്റുകൾ MAF നൽകുന്നു; അവയിൽ ഇവ ഉൾപ്പെടുന്നു:

- `WorkflowStartedEvent`  - വർക്ക്ഫ്ലോ നിർവഹണം ആരംഭിക്കുന്നു
- `WorkflowOutputEvent` - വർക്ക്ഫ്ലോ ഔട്ട്പുട്ട് സൃഷ്ടിക്കുന്നു
- `WorkflowErrorEvent` - വർക്ക്ഫ്ലോയിൽ പിശക് സംഭവിക്കുന്നു
- `ExecutorInvokeEvent`  - എക്സിക്യൂട്ടർ പ്രോസസ്സിംഗ് ആരംഭിക്കുന്നു
- `ExecutorCompleteEvent`  - എക്സിക്യൂട്ടർ പ്രോസസ്സിംഗ് പൂർത്തിയാക്കുന്നു
- `RequestInfoEvent` - ഒരു അഭ്യർത്ഥന അയയ്ക്കുന്നു

## വിപുലമായ MAF മാതൃകകൾ

മുകളിലെ വിഭാഗങ്ങൾ Microsoft Agent Framework-ന്റെ പ്രധാന ആശയങ്ങൾ വിശദീകരിക്കുന്നു. കൂടുതൽ സങ്കീർണ്ണമായ ഏജന്റുകൾ നിർമ്മിക്കുമ്പോൾ, പരിഗണിക്കേണ്ട ചില വിപുലമായ മാതൃകകൾ ഇവയാണ്:

- **മിഡിൽവെയർ സംയോജനം**: ഒന്നിലധികം മിഡിൽവെയർ ഹാൻഡ്ലറുകൾ പരസ്പരം ബന്ധിപ്പിക്കുക (ലോഗിംഗ്, ഓത്ത്, നിരക്ക് നിയന്ത്രണം) ഏജന്റിന്റെ പെരുമാറ്റത്തിൽ സൂക്ഷ്മമായ നിയന്ത്രണത്തിനായി ഫംഗ്ഷൻ, ചാറ്റ് മിഡിൽവെയറുകൾ ഉപയോഗിച്ച്.
- **വർക്ക്ഫ്ലോ ചെക്ക്‌പോയിന്റിംഗ്**: ദൈർഘ്യമേറിയ ഏജന്റ് പ്രക്രിയകൾ സംരക്ഷിക്കാനും പുനരാരംഭിക്കാനും വർക്ക്ഫ്ലോ ഇവന്റുകളും സീരിയലൈസേഷനും ഉപയോഗിക്കുക.
- **ഡൈനാമിക് ടൂൾ തിരഞ്ഞെടുക്കൽ**: ഓരോ അന്വേഷണത്തിനും പ്രസക്തമായ ടൂളുകൾ മാത്രം കാണിക്കുന്നതിന്, ടൂൾ വിവരണങ്ങളിലുള്ള RAG-ഉം MAF-ന്റെ ടൂൾ രജിസ്ട്രേഷനും സംയോജിപ്പിക്കുക.
- **മൾട്ടി-ഏജന്റ് കൈമാറ്റം**: വിദഗ്ധ ഏജന്റുകൾക്കിടയിലെ കൈമാറ്റങ്ങൾ ഓർക്കസ്ട്രേറ്റ് ചെയ്യാൻ വർക്ക്ഫ്ലോ എഡ്ജുകളും കണ്ടീഷണൽ റൂട്ടിംഗും ഉപയോഗിക്കുക.

## ഹോസ്റ്റിംഗ്: LangChain / Microsoft Foundry-യിലെ LangGraph ഏജന്റുകൾ

Microsoft Agent Framework **ഫ്രെയിംവർക്ക്-പരസ്പരപ്രവർത്തനക്ഷമമാണ്** — MAF ഉപയോഗിച്ച് എഴുതിയ ഏജന്റുകളിൽ മാത്രം നിങ്ങൾക്ക് പരിമിതിയില്ല. ഇതിനകം നിർമ്മിച്ച ഒരു ഏജന്റ് നിങ്ങളുടെ പക്കലുണ്ടെങ്കിൽ **LangChain** അല്ലെങ്കിൽ **LangGraph**, അത് പ്രവർത്തിപ്പിക്കാം **Microsoft Foundry-യിൽ ഹോസ്റ്റ് ചെയ്ത ഏജന്റായി** അങ്ങനെ Foundry റൺടൈം, സെഷനുകൾ, സ്കെയിലിംഗ്, ഐഡന്റിറ്റി, പ്രോട്ടോക്കോൾ എൻഡ്‌പോയിന്റുകൾ എന്നിവ നിങ്ങൾക്കായി കൈകാര്യം ചെയ്യും; അതേസമയം നിങ്ങളുടെ ഏജന്റ് ലോജിക് LangGraph-ൽ തന്നെ തുടരും.

ഇത് ചെയ്യുന്നത് `langchain_azure_ai.agents.hosting` പാക്കേജ് ഉപയോഗിച്ചാണ്; Foundry-യിൽ ഹോസ്റ്റ് ചെയ്ത ഏജന്റുകൾ ഉപയോഗിക്കുന്ന അതേ പ്രോട്ടോക്കോളുകൾ വഴി കംപൈൽ ചെയ്ത LangGraph ഗ്രാഫ് ഇത് ലഭ്യമാക്കുന്നു.

**1. ഹോസ്റ്റിംഗ് എക്സ്ട്രാ ഇൻസ്റ്റാൾ ചെയ്യുക:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

ഈ `hosting` എക്സ്ട്രാ Foundry പ്രോട്ടോക്കോൾ ലൈബ്രറികൾ ഇൻസ്റ്റാൾ ചെയ്യുന്നു: `azure-ai-agentserver-responses` (OpenAI-യുമായി പൊരുത്തപ്പെടുന്ന `/responses` എൻഡ്‌പോയിന്റും) പൊതുവായ `azure-ai-agentserver-invocations` (എൻഡ്‌പോയിന്റും `/invocations` .).

**2. ഒരു ഹോസ്റ്റിംഗ് പ്രോട്ടോക്കോൾ തിരഞ്ഞെടുക്കുക:**

| പ്രോട്ടോക്കോൾ | ഹോസ്റ്റ് ക്ലാസ് | എൻഡ്‌പോയിന്റ് | എപ്പോൾ ഉപയോഗിക്കണം |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | OpenAI-യുമായി പൊരുത്തപ്പെടുന്ന ചാറ്റ്, സ്ട്രീമിംഗ്, പ്രതികരണ ചരിത്രം, സംഭാഷണ ത്രെഡിംഗ് എന്നിവ ആവശ്യമുള്ളപ്പോൾ — സംഭാഷണാധിഷ്ഠിത ഏജന്റുകൾക്ക് ശുപാർശ ചെയ്യുന്ന ഡിഫോൾട്ട്. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | ഇഷ്ടാനുസൃത JSON ഘടനയോ, വെബ്‌ഹുക്ക്-ശൈലിയിലുള്ള എൻഡ്‌പോയിന്റോ, സംഭാഷണേതര പ്രോസസ്സിംഗോ ആവശ്യമുള്ളപ്പോൾ. |

കാരണം **Responses API ആണ് Foundry-യിലെ ഏജന്റ്-ശൈലിയിലുള്ള വികസനത്തിനുള്ള പ്രാഥമിക API**, ആരംഭിക്കുക `ResponsesHostServer` മിക്ക ഏജന്റുകൾക്കും.

**3. പരിസ്ഥിതി വേരിയബിളുകൾ കോൺഫിഗർ ചെയ്യുക** (`az login` ആദ്യം, അങ്ങനെ `DefaultAzureCredential` പ്രാമാണീകരിക്കാൻ കഴിയും):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

ഏജന്റ് പിന്നീട് Foundry-യിൽ ഹോസ്റ്റ് ചെയ്ത ഏജന്റായി പ്രവർത്തിക്കുമ്പോൾ, പ്ലാറ്റ്ഫോം ഇത് നൽകുന്നു `FOUNDRY_PROJECT_ENDPOINT` സ്വയമേവ.

**4. Responses പ്രോട്ടോക്കോൾ വഴി LangGraph ഏജന്റ് ലഭ്യമാക്കുക:**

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

ഇത് ലോക്കലായി പ്രവർത്തിപ്പിക്കുക `python main.py`തുടർന്ന് Responses അഭ്യർത്ഥന അയയ്ക്കുക `http://localhost:8088/responses`.

**പ്രധാന പ്രവർത്തനരീതികൾ:**

- **സംഭാഷണങ്ങൾ**: ക്ലയന്റുകൾ കൈമാറുന്നതിലൂടെ സംഭാഷണം തുടരുന്നു `previous_response_id` അല്ലെങ്കിൽ ഒരു `conversation` ID. നിങ്ങളുടെ ഗ്രാഫ് LangGraph ചെക്ക്‌പോയിന്റർ ഉപയോഗിച്ച് കംപൈൽ ചെയ്തതാണെങ്കിൽ, Foundry സംഭാഷണാവസ്ഥയെ ആ ചെക്ക്‌പോയിന്റുമായി ബന്ധിപ്പിക്കുന്നു (പ്രൊഡക്ഷനിൽ സ്ഥിരമായ ചെക്ക്‌പോയിന്റർ ഉപയോഗിക്കുക; `MemorySaver` ലോക്കൽ പരിശോധനയ്ക്ക് മതിയാകും).
- **മനുഷ്യ ഇടപെടൽ**: നിങ്ങളുടെ ഗ്രാഫ് LangGraph ഉപയോഗിക്കുന്നുവെങ്കിൽ `interrupt()`, `ResponsesHostServer` തടസ്സപ്പെട്ട ഇടപെടലിനെ Responses ആയി ലഭ്യമാക്കുന്നു `function_call` / `mcp_approval_request` ഇനം; ക്ലയന്റുകൾ അനുയോജ്യമായ ഒന്ന് ഉപയോഗിച്ച് തുടരുന്നു `function_call_output` / `mcp_approval_response`.
- **Foundry-യിലേക്ക് വിന്യസിക്കുക**: ഈ ലോക്കൽ `ResponsesHostServer` ഉദാഹരണം മാത്രം ഉപയോഗിച്ച് Foundry വിന്യാസ ടെംപ്ലേറ്റ് ലഭിക്കില്ല. യഥാർത്ഥ വിന്യാസത്തിനായി നിലവിലെ നിർദ്ദേശങ്ങൾ പിന്തുടരുക [ഹോസ്റ്റ് ചെയ്ത ഏജന്റിനുള്ള ക്വിക്ക്‌സ്റ്റാർട്ട്](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent); അതിൽ LangChain/LangGraph പാത തിരഞ്ഞെടുക്കുക, തുടർന്ന് പരിപാലിക്കപ്പെടുന്ന [Foundry ഹോസ്റ്റ് ചെയ്ത ഏജന്റ് ഉദാഹരണം](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)ഉപയോഗിക്കുക. വിന്യാസത്തിന് **Foundry Project Manager** റോളും പ്രോജക്റ്റിനായുള്ള അധിക മുൻവ്യവസ്ഥകളും ആവശ്യമാണ്; വിഭവങ്ങൾ സജ്ജീകരിക്കുന്നതിന് മുമ്പ് ടെംപ്ലേറ്റ് അവലോകനം ചെയ്യുക.

ഈ ഉദാഹരണത്തിന്റെ പ്രവർത്തിപ്പിക്കാവുന്ന പ്രാദേശിക പതിപ്പ് [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) എന്നതിൽ ലഭ്യമാണ്. Invocations പ്രോട്ടോക്കോൾ, ഇഷ്ടാനുസൃത അഭ്യർത്ഥനാ സ്കീമകൾ, പ്രശ്നപരിഹാരം എന്നിവ ഉൾപ്പെടുന്ന പൂർണ്ണമായ LangGraph ഹോസ്റ്റിംഗ് മാർഗ്ഗനിർദ്ദേശത്തിന്, [Foundry ഹോസ്റ്റഡ് ഏജന്റുകളായി LangGraph ഏജന്റുകളെ ഹോസ്റ്റ് ചെയ്യുക](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents) കാണുക.

## കോഡ് സാമ്പിളുകൾ 

Microsoft Agent Framework-നുള്ള കോഡ് സാമ്പിളുകൾ ഈ ശേഖരത്തിൽ `xx-python-agent-framework`, `xx-dotnet-agent-framework` ഫയലുകൾക്കു കീഴിൽ കണ്ടെത്താം.

## Microsoft Agent Framework-നെക്കുറിച്ച് കൂടുതൽ ചോദ്യങ്ങളുണ്ടോ?

മറ്റ് പഠിതാക്കളെ കാണാനും, ഓഫീസ് അവേഴ്സിൽ പങ്കെടുക്കാനും, നിങ്ങളുടെ AI ഏജന്റുകളെക്കുറിച്ചുള്ള ചോദ്യങ്ങൾക്ക് ഉത്തരം നേടാനും [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D)-ൽ ചേരുക.
## മുമ്പത്തെ പാഠം

[AI ഏജന്റുകൾക്കുള്ള മെമ്മറി](../13-agent-memory/README.md)

## അടുത്ത പാഠം

[കമ്പ്യൂട്ടർ ഉപയോഗിക്കുന്ന ഏജന്റുകൾ നിർമ്മിക്കൽ (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->