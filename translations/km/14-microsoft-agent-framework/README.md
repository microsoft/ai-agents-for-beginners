# ស្វែងយល់អំពី Microsoft Agent Framework

![Agent Framework](../../../translated_images/km/lesson-14-thumbnail.90df0065b9d234ee.webp)

### សេចក្តីណែនាំ

មេរៀននេះនឹងគ្របដណ្តប់លើ៖

- ការយល់ដឹងអំពី Microsoft Agent Framework៖ លក្ខណៈពិសេសសំខាន់ៗ និងតម្លៃ  
- ការស្វែងយល់អំពីគោលគំនិតសំខាន់ៗរបស់ Microsoft Agent Framework
- លំនាំ MAF កម្រិតខ្ពស់៖ Workflows, Middleware និង Memory

## គោលដៅនៃការសិក្សា

បន្ទាប់ពីបញ្ចប់មេរៀននេះ អ្នកនឹងដឹងពីរបៀប៖

- បង្កើត AI Agents ដែលរួចរាល់សម្រាប់ប្រើប្រាស់ក្នុងផលិតកម្ម ដោយប្រើ Microsoft Agent Framework
- អនុវត្តលក្ខណៈពិសេសស្នូលរបស់ Microsoft Agent Framework ទៅតាមករណីប្រើប្រាស់ Agentic របស់អ្នក
- ប្រើលំនាំកម្រិតខ្ពស់ រួមមាន workflows, middleware និង observability

## គំរូកូដ 

គំរូកូដសម្រាប់ [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) អាចរកបាននៅក្នុងឃ្លាំងនេះ ក្រោមឯកសារ `xx-python-agent-framework` និង `xx-dotnet-agent-framework`។

## ស្វែងយល់អំពី Microsoft Agent Framework

![ការណែនាំអំពី Framework](../../../translated_images/km/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) គឺជា framework បង្រួបបង្រួមរបស់ Microsoft សម្រាប់បង្កើត AI agents។ វាផ្តល់នូវភាពបត់បែន ដើម្បីដោះស្រាយករណីប្រើប្រាស់ agentic ជាច្រើនប្រភេទដែលមានទាំងក្នុងបរិស្ថានផលិតកម្ម និងបរិស្ថានស្រាវជ្រាវ រួមមាន៖

- **ការសម្របសម្រួល Agent តាមលំដាប់** ក្នុងស្ថានការណ៍ដែលត្រូវការលំហូរការងារជាជំហានៗ។
- **ការសម្របសម្រួលស្របគ្នា** ក្នុងស្ថានការណ៍ដែល agents ត្រូវបំពេញកិច្ចការក្នុងពេលតែមួយ។
- **ការសម្របសម្រួលជជែកជាក្រុម** ក្នុងស្ថានការណ៍ដែល agents អាចសហការគ្នាលើកិច្ចការមួយ។
- **ការសម្របសម្រួលប្រគល់ការងារ** ក្នុងស្ថានការណ៍ដែល agents ប្រគល់កិច្ចការទៅឱ្យគ្នាទៅវិញទៅមក នៅពេលបញ្ចប់កិច្ចការរងនីមួយៗ។
- **ការសម្របសម្រួលបែបម៉ាញេទិក** ក្នុងស្ថានការណ៍ដែល manager agent បង្កើត និងកែប្រែបញ្ជីកិច្ចការ ហើយសម្របសម្រួល subagents ដើម្បីបំពេញកិច្ចការ។

ដើម្បីផ្តល់ AI Agents សម្រាប់ប្រើប្រាស់ក្នុងផលិតកម្ម MAF ក៏បានដាក់បញ្ចូលលក្ខណៈពិសេសសម្រាប់៖

- **Observability** តាមរយៈការប្រើប្រាស់ OpenTelemetry ដែលអាចតាមដានរាល់សកម្មភាពរបស់ AI Agent រួមទាំងការហៅប្រើឧបករណ៍ ជំហាននៃការសម្របសម្រួល លំហូរនៃការវែកញែក និងការត្រួតពិនិត្យដំណើរការតាមរយៈផ្ទាំងគ្រប់គ្រង Microsoft Foundry។
- **សុវត្ថិភាព** ដោយបង្ហោះ agents ដោយផ្ទាល់លើ Microsoft Foundry ដែលរួមមានការគ្រប់គ្រងសុវត្ថិភាព ដូចជាការចូលប្រើប្រាស់ផ្អែកលើតួនាទី ការគ្រប់គ្រងទិន្នន័យឯកជន និងសុវត្ថិភាពមាតិកាដែលមានស្រាប់។
- **ភាពធន់** ដោយសារ Agent threads និង workflows អាចផ្អាក បន្ត និងស្ដារឡើងវិញពីកំហុស ដែលអនុញ្ញាតឱ្យដំណើរការបានយូរជាងមុន។
- **ការគ្រប់គ្រង** ដោយគាំទ្រលំហូរការងារដែលមានការចូលរួមពីមនុស្ស ដែលកិច្ចការត្រូវបានសម្គាល់ថាត្រូវការការអនុម័តពីមនុស្ស។

Microsoft Agent Framework ក៏ផ្តោតលើការធ្វើឱ្យប្រព័ន្ធអាចធ្វើការជាមួយគ្នាបាន ដោយ៖

- **មិនជាប់នឹង Cloud ណាមួយ** - Agents អាចដំណើរការក្នុង containers នៅទីតាំងផ្ទាល់ និងលើ clouds ច្រើនប្រភេទ។
- **មិនជាប់នឹង Provider ណាមួយ** - Agents អាចបង្កើតតាមរយៈ SDK ដែលអ្នកពេញចិត្ត រួមមាន Azure OpenAI និង OpenAI
- **រួមបញ្ចូលស្តង់ដារបើកចំហ** - Agents អាចប្រើពិធីការដូចជា Agent-to-Agent(A2A) និង Model Context Protocol (MCP) ដើម្បីស្វែងរក និងប្រើប្រាស់ agents និងឧបករណ៍ផ្សេងទៀត។
- **Plugins និង Connectors** - អាចភ្ជាប់ទៅកាន់សេវាកម្មទិន្នន័យ និង memory ដូចជា Microsoft Fabric, SharePoint, Pinecone និង Qdrant។

តោះមើលពីរបៀបដែលលក្ខណៈពិសេសទាំងនេះត្រូវបានអនុវត្តទៅលើគោលគំនិតស្នូលមួយចំនួនរបស់ Microsoft Agent Framework។

ដំណើរការកូដ Microsoft Agent Framework របស់អ្នកនៅក្នុងម៉ាស៊ីនផ្ទាល់ខ្លួន ដាក់ពង្រាយវាទៅ Microsoft Foundry ជា hosted agent ឬភ្ជាប់វាទៅ Foundry prompt agent។ ការប្រើ prompt agent មានន័យថា Foundry ដំណើរការការសម្របសម្រួលរបស់ agent នោះ។ ការដាក់ពង្រាយ hosted agent មានន័យថាកូដរបស់អ្នកគ្រប់គ្រងការសម្របសម្រួល ខណៈពេល Foundry គ្រប់គ្រងការបង្ហោះ។ សូមមើល [ប្រភេទ agent របស់ Microsoft ដោយសង្ខេបក្នុងមេរៀនទី 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) ដើម្បីបែងចែកជម្រើស framework របស់អ្នកពីជម្រើស runtime និង hosting។

## គោលគំនិតសំខាន់ៗរបស់ Microsoft Agent Framework

### Agents

![Agent Framework](../../../translated_images/km/agent-components.410a06daf87b4fef.webp)

**ការបង្កើត Agents**

ការបង្កើត agent ធ្វើឡើងដោយកំណត់ inference service (LLM Provider) និង
សំណុំនៃសេចក្ដីណែនាំដែល AI Agent ត្រូវអនុវត្តតាម ព្រមទាំង `name` ដែលបានកំណត់ឱ្យ។
ដំឡើង dependencies របស់វគ្គសិក្សា និងកំណត់រចនាសម្ព័ន្ធគម្រោង Microsoft Foundry របស់អ្នក
ដោយប្រើ [មគ្គុទ្ទេសក៍រៀបចំវគ្គសិក្សា](../00-course-setup/README.md) មុនពេលដំណើរការ
ឧទាហរណ៍ទាំងនេះ។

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

សម្រាប់ Azure OpenAI endpoint ដាច់ដោយឡែក សូមមើល [គំរូ Azure OpenAI មេរៀនទី 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb)។

Agent Framework ក៏មាន OpenAI clients ពីរផងដែរ។ ភាពខុសគ្នារវាងពួកវាគឺ API ដែលពួកវា
ហៅប្រើ៖

• **`OpenAIChatClient`**៖ ប្រើ Responses API ដែលជា API ថ្មីជាងគេ ហើយវគ្គសិក្សានេះប្រើសម្រាប់ agents និង tools។

• **`OpenAIChatCompletionClient`**៖ ប្រើ Chat Completions API ដែលជា API ចាស់ជាង ដែលមានលក្ខណៈ "ផ្ញើសារ ទទួលសារតប" ហើយកម្មវិធីដែលមានស្រាប់ជាច្រើននៅតែប្រើវា។

ក្នុងវគ្គសិក្សានេះ clients ទាំងពីរភ្ជាប់ទៅ model deployment ក្នុង Microsoft Foundry។ អ្នកផ្ដល់
ឱ្យពួកវានូវ `azure_endpoint` និង `credential` ដោយប្រើតម្លៃ `AZURE_OPENAI_ENDPOINT` និង
`AZURE_OPENAI_DEPLOYMENT` ពី [មគ្គុទ្ទេសក៍រៀបចំវគ្គសិក្សា](../00-course-setup/README.md)៖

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

ប្រសិនបើអ្នកមិនប្រាកដថាគួរជ្រើសមួយណា សូមជ្រើស `OpenAIChatClient`។ តម្លៃ `model` គឺជា
ឈ្មោះ deployment របស់ Foundry ដូច្នេះវាអនុវត្តតាម
[កាលវិភាគបញ្ឈប់ការគាំទ្រ model របស់ Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
ជំនួសឱ្យកាលវិភាគរបស់ OpenAI។

សម្រាប់ OpenAI-compatible Chat Completions endpoint សូមបញ្ជាក់ base URL និង model របស់វា។
ឧទាហរណ៍ [MiniMax](https://platform.minimaxi.com/) នេះក៏ត្រូវការ `MINIMAX_API_KEY` ផងដែរ។

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

សម្រាប់ remote agents ដែលប្រើពិធីការ A2A សូមមើល [គំរូ A2A មេរៀនទី 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb)។

**ការដំណើរការ Agents**

ប្រើ `agent.run()` ដើម្បីទទួលបានការឆ្លើយតបពេញលេញ។ ដើម្បីទទួលបានបច្ចុប្បន្នភាពនៅពេលវាមកដល់
សូមធ្វើការវិលជុំលើ `agent.run(..., stream=True)`។

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

ការដំណើរការរបស់ agent នីមួយៗក៏អាចមានជម្រើសសម្រាប់កែប្រែប៉ារ៉ាម៉ែត្រ ដូចជា `max_tokens` ដែល agent ប្រើ `tools` ដែល agent អាចហៅប្រើបាន និងសូម្បីតែ `model` ផ្ទាល់ដែលប្រើសម្រាប់ agent។

វាមានប្រយោជន៍ក្នុងករណីដែលត្រូវការម៉ូដែល ឬឧបករណ៍ជាក់លាក់ដើម្បីបំពេញកិច្ចការរបស់អ្នកប្រើ។

**ឧបករណ៍**

អាចកំណត់ឧបករណ៍នៅពេលកំណត់ agent៖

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

ហើយក៏អាចកំណត់នៅពេលដំណើរការ agent ផងដែរ៖

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Sessions របស់ Agent**

ប្រើ `agent.create_session()` ហើយបញ្ជូន session ដដែលទៅការដំណើរការនីមួយៗ ដើម្បីរក្សា
ស្ថានភាពសន្ទនាឆ្លងកាត់ជុំផ្សេងៗ។ ការដំណើរការដែលគ្មាន session នឹងមិនចែករំលែកបរិបទ
ជាមួយការដំណើរការបន្ទាប់ទេ។

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

បន្ទាប់មក អ្នកអាច serialize session ដើម្បីរក្សាទុកសម្រាប់ប្រើពេលក្រោយ៖

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Agent Middleware**

Agents ធ្វើអន្តរកម្មជាមួយ tools និង LLMs ដើម្បីបំពេញកិច្ចការរបស់អ្នកប្រើ។ ក្នុងស្ថានការណ៍ខ្លះ យើងចង់ដំណើរការ ឬតាមដានក្នុងចន្លោះអន្តរកម្មទាំងនេះ។ Agent middleware អនុញ្ញាតឱ្យយើងធ្វើដូច្នេះតាមរយៈ៖

*Function Middleware*

Middleware នេះអនុញ្ញាតឱ្យយើងអនុវត្តសកម្មភាពមួយនៅចន្លោះ agent និង function/tool ដែលវានឹងហៅប្រើ។ ឧទាហរណ៍មួយនៃការប្រើប្រាស់គឺនៅពេលអ្នកចង់កត់ត្រាការហៅ function។

ក្នុងកូដខាងក្រោម `next` កំណត់ថាតើ middleware បន្ទាប់ ឬ function ពិតប្រាកដគួរត្រូវបានហៅប្រើ។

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

*Chat Middleware*

Middleware នេះអនុញ្ញាតឱ្យយើងអនុវត្ត ឬកត់ត្រាសកម្មភាពរវាង agent និងសំណើដែលផ្ញើទៅ LLM។

វាផ្ទុកព័ត៌មានសំខាន់ៗ ដូចជា `messages` ដែលកំពុងត្រូវបានផ្ញើទៅសេវាកម្ម AI។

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

**Agent Memory**

ក្នុង [មេរៀន Agent Memory](../13-agent-memory/README.md) អ្នកបានឃើញថាហេតុអ្វីបានជា memory សំខាន់៖
វាអនុញ្ញាតឱ្យ agent ចងចាំអ្វីដែលអ្នកបានប្រាប់វា ដូច្នេះអ្នកមិនចាំបាច់និយាយម្តងហើយម្តងទៀតទេ។
Microsoft Agent Framework ផ្តល់សមាសធាតុសំខាន់បីសម្រាប់ memory ហើយសមាសធាតុនីមួយៗ
បង្កើតឡើងបន្តពីសមាសធាតុមុន។ អ្នកមិនចាំបាច់ប្រើទាំងបីក្នុងពេលតែមួយទេ។ ចាប់ផ្ដើមពី sessions ហើយ
បន្ថែមសមាសធាតុផ្សេងទៀតនៅពេល agent របស់អ្នកត្រូវការវា។

*អង្គចងចាំរយៈពេលខ្លីជាមួយ sessions*

**session** រក្សាប្រវត្តិនៃការសន្ទនាមួយ។ គិតថាវាដូចជាក្រដាសកត់ចំណាំដែល agent
រក្សាទុកពេលអ្នកកំពុងជជែក។ អ្នកបានស្គាល់ sessions នៅក្នុងផ្នែក Sessions របស់ Agent ខាងលើ៖

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

មិនចាំបាច់ដំឡើងអ្វីបន្ថែមទេ។ Agent Framework រក្សាទុកសារនៅក្នុង session ជូនអ្នក
ដោយប្រើ **history provider** ដែលមានស្រាប់ (សមាសធាតុដែលផ្ទុក និងរក្សាទុកសារ)
ឈ្មោះ `InMemoryHistoryProvider`។ ក្រដាសកត់ចំណាំនេះមានសុពលភាពតែពេលកម្មវិធីរបស់អ្នកកំពុងដំណើរការប៉ុណ្ណោះ។

*រក្សាទុកការសន្ទនាសម្រាប់ពេលក្រោយ*

ដើម្បីបន្តការសន្ទនាបន្ទាប់ពីកម្មវិធីរបស់អ្នកចាប់ផ្ដើមឡើងវិញ សូមរក្សាទុក session ហើយផ្ទុកវាម្ដងទៀត។
`to_dict()` បម្លែង session រួមទាំងប្រវត្តិរបស់វា ទៅជាទិន្នន័យធម្មតាដែលអ្នកអាចរក្សាទុកជា JSON៖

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

Agent អាចឆ្លើយថា "Lisbon" ពីព្រោះ session ដែលបានស្ដារឡើងវិញនៅតែរក្សាទុកសារ
មុនៗ។ ជាទូទៅ កម្មវិធីពិតនឹងរក្សាទុក session មួយសម្រាប់អ្នកប្រើម្នាក់ៗក្នុង database ជាជាង
រក្សាទុកក្នុងឯកសារមូលដ្ឋាន។

*អង្គចងចាំរយៈពេលវែងជាមួយ context providers*

ពេលខ្លះ agent គួរចងចាំព័ត៌មានមួយឆ្លងកាត់ការសន្ទនា *ផ្សេងៗគ្នា* ដូចជាកៅអីដែលអ្នកធ្វើដំណើរ
ចូលចិត្ត។ **context provider** ជាអ្នកគ្រប់គ្រងរឿងនេះ។ វាជា class តូចមួយដែលមាន hook
ពីរ ដែល Agent Framework ហៅប្រើរាល់ពេលដំណើរការ៖

• **`before_run`**៖ ដំណើរការមុនពេលហៅ model។ ប្រើវាដើម្បីបន្ថែមអ្វីដែល agent គួរចងចាំ ដូចជា "អ្នកធ្វើដំណើរនេះចូលចិត្តកៅអីក្បែរបង្អួច"។

• **`after_run`**៖ ដំណើរការបន្ទាប់ពី model ឆ្លើយតប។ ប្រើវាដើម្បីរកព័ត៌មានថ្មីៗដែលគួររក្សាទុក។

នេះជាឧទាហរណ៍ provider តូចមួយដែលចងចាំចំណូលចិត្តមួយប្រភេទ៖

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

ដើម្បីប្រើវា សូមបញ្ជូន provider ទៅ `as_agent()` ជាមួយ `client` ដដែលដែលអ្នកបានបង្កើតនៅ
ដើមមេរៀននេះ៖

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

ការដំណើរការលើកទីពីរចាប់ផ្ដើម session ថ្មី ដូច្នេះវាមិនអាចមើលឃើញការសន្ទនាលើកដំបូងបានទេ។ ប៉ុន្តែ
agent នៅតែណែនាំកៅអីក្បែរបង្អួច ពីព្រោះ `before_run` បានបន្ថែមចំណូលចិត្តដែលបានរក្សាទុក
ទៅក្នុងសេចក្ដីណែនាំរបស់វា។ Sessions ក៏បន្តដំណើរការដូចមុនដែរ៖ Agent Framework បន្ថែម history provider
ដែលមានស្រាប់ដោយស្វ័យប្រវត្តិ លុះត្រាតែអ្នកផ្ដល់ provider ផ្ទាល់ខ្លួន។

ឧទាហរណ៍នេះរក្សាទុកចំណូលចិត្តក្នុង memory សម្រាប់អ្នកប្រើទាំងអស់ ដែលសមរម្យសម្រាប់ការរៀន។
ក្នុងកម្មវិធីពិត អ្នកនឹងរក្សាទុកចំណូលចិត្តដាច់ដោយឡែកតាមអ្នកប្រើក្នុង database។ សេវាកម្ម memory ដែលត្រៀមរួចជាស្រេចអាចភ្ជាប់
តាមរបៀបដូចគ្នា។ ឧទាហរណ៍ កញ្ចប់ `agent-framework-mem0` ស្រេចចិត្ត (ដែលមិនទាន់ចេញផ្សាយជាផ្លូវការ
នៅពេលសរសេរនេះ) ផ្ដល់ `Mem0ContextProvider` ដែលរក្សាទុក memories ក្នុង
[Mem0](../13-agent-memory/README.md#mem0)។

**Observability របស់ Agent**

Observability មានសារៈសំខាន់ក្នុងការបង្កើតប្រព័ន្ធ agentic ដែលអាចទុកចិត្តបាន និងងាយស្រួលថែទាំ។ MAF រួមបញ្ចូលជាមួយ OpenTelemetry ដើម្បីផ្ដល់ការតាមដាន និងរង្វាស់វាស់វែងសម្រាប់ observability កាន់តែប្រសើរ។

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

### Workflows

MAF ផ្ដល់ workflows ដែលមានជំហានកំណត់ជាមុនសម្រាប់បំពេញកិច្ចការ និងរួមបញ្ចូល AI agents ជាសមាសធាតុនៅក្នុងជំហានទាំងនោះ។

Workflows ត្រូវបានបង្កើតឡើងពីសមាសធាតុផ្សេងៗដែលអនុញ្ញាតឱ្យគ្រប់គ្រងលំហូរកាន់តែប្រសើរ។ Workflows ក៏អនុញ្ញាតឱ្យមាន **ការសម្របសម្រួល multi-agent** និង **ការរក្សាទុក checkpoint** ដើម្បីរក្សាទុកស្ថានភាព workflow។

សមាសធាតុស្នូលរបស់ workflow មាន៖

**Executors**

Executors ទទួលសារបញ្ចូល អនុវត្តកិច្ចការដែលបានប្រគល់ឱ្យ ហើយបន្ទាប់មកបង្កើតសារលទ្ធផល។ វាជួយឱ្យ workflow បន្តទៅមុខឆ្ពោះទៅរកការបំពេញកិច្ចការធំជាងនេះ។ Executors អាចជា AI agent ឬតក្កវិជ្ជាផ្ទាល់ខ្លួន។

**Edges**

Edges ត្រូវបានប្រើដើម្បីកំណត់លំហូរសារនៅក្នុង workflow។ វាអាចជា៖

*Direct Edges* - ការតភ្ជាប់សាមញ្ញពីមួយទៅមួយរវាង executors៖

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*Conditional Edges* - ដំណើរការបន្ទាប់ពីបំពេញលក្ខខណ្ឌជាក់លាក់។ ឧទាហរណ៍ នៅពេលបន្ទប់សណ្ឋាគារមិនមានទំនេរ executor អាចណែនាំជម្រើសផ្សេងទៀត។

*Switch-case Edges* - បញ្ជូនសារទៅ executors ផ្សេងៗដោយផ្អែកលើលក្ខខណ្ឌដែលបានកំណត់។ ឧទាហរណ៍ ប្រសិនបើអតិថិជនធ្វើដំណើរមានសិទ្ធិអាទិភាព កិច្ចការរបស់ពួកគេនឹងត្រូវបានដោះស្រាយតាមរយៈ workflow ផ្សេងទៀត។

*Fan-out Edges* - ផ្ញើសារមួយទៅកាន់គោលដៅច្រើន។

*Fan-in Edges* - ប្រមូលសារច្រើនពី executors ផ្សេងៗ ហើយផ្ញើទៅកាន់គោលដៅមួយ។

**Events**

ពិនិត្យ `event.type` នៅលើ `WorkflowEvent` នីមួយៗ ដើម្បីមើលថាមានអ្វីកើតឡើង៖

- `started` - ការប្រតិបត្តិ workflow ចាប់ផ្ដើម
- `output` - Workflow បង្កើតលទ្ធផលជា `event.data`
- `failed` - Workflow បញ្ចប់ដោយមានកំហុស
- `executor_invoked` - Executor ចាប់ផ្ដើមដំណើរការ
- `executor_completed` - Executor បញ្ចប់ដំណើរការ
- `request_info` - Executor ស្នើសុំការបញ្ចូល។ ប្រើ `event.request_id` ដើម្បីផ្ញើចម្លើយ។

## លំនាំ MAF កម្រិតខ្ពស់

ផ្នែកខាងលើគ្របដណ្តប់លើគោលគំនិតសំខាន់ៗរបស់ Microsoft Agent Framework។ នៅពេលអ្នកបង្កើត agents កាន់តែស្មុគស្មាញ ខាងក្រោមនេះជាលំនាំកម្រិតខ្ពស់មួយចំនួនដែលគួរពិចារណា៖

- **ការផ្សំ Middleware**៖ តភ្ជាប់ middleware handlers ច្រើន (ការកត់ត្រា ការផ្ទៀងផ្ទាត់សិទ្ធិ ការកំណត់អត្រា) ដោយប្រើ function និង chat middleware ដើម្បីគ្រប់គ្រងឥរិយាបថរបស់ agent ឱ្យបានល្អិតល្អន់។
- **ការរក្សាទុក Checkpoint របស់ Workflow**៖ ប្រើ workflow events និង serialization ដើម្បីរក្សាទុក និងបន្តដំណើរការរបស់ agent ដែលមានរយៈពេលយូរ។
- **ការជ្រើសរើសឧបករណ៍ថាមវន្ត**៖ ផ្សំ RAG លើការពិពណ៌នាឧបករណ៍ជាមួយការចុះបញ្ជីឧបករណ៍របស់ MAF ដើម្បីបង្ហាញតែឧបករណ៍ដែលពាក់ព័ន្ធនឹងសំណួរនីមួយៗ។
- **ការប្រគល់ការងាររវាង Multi-Agent**៖ ប្រើ workflow edges និងការបញ្ជូនតាមលក្ខខណ្ឌ ដើម្បីសម្របសម្រួលការប្រគល់ការងាររវាង agents ឯកទេស។

## ការបង្ហោះ LangChain / LangGraph Agents លើ Microsoft Foundry

Microsoft Agent Framework គឺ **អាចធ្វើអន្តរប្រតិបត្តិការជាមួយ framework ផ្សេងៗបាន** — អ្នកមិនត្រូវបានកំណត់ត្រឹមតែភ្នាក់ងារដែលសរសេរដោយប្រើ MAF នោះទេ។ ប្រសិនបើអ្នកមានភ្នាក់ងារដែលបានបង្កើតដោយប្រើ **LangChain** ឬ **LangGraph** រួចហើយ អ្នកអាចដំណើរការវាជា **ភ្នាក់ងារដែលបង្ហោះនៅលើ Microsoft Foundry** ដើម្បីឱ្យ Foundry គ្រប់គ្រង runtime, sessions, scaling, identity និង protocol endpoints ជំនួសអ្នក ខណៈដែលតក្កវិជ្ជាភ្នាក់ងាររបស់អ្នកនៅតែស្ថិតក្នុង LangGraph។

វាធ្វើបានដោយប្រើកញ្ចប់ `langchain_azure_ai.agents.hosting` ដែលបង្ហាញក្រាហ្វ LangGraph ដែលបានចងក្រងតាម protocols ដូចគ្នាដែលភ្នាក់ងារដែលបង្ហោះនៅលើ Foundry ប្រើ។

**1. ដំឡើង hosting extra៖**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

extra `hosting` ដំឡើងបណ្ណាល័យ protocol របស់ Foundry៖ `azure-ai-agentserver-responses` (endpoint `/responses` ដែលត្រូវគ្នានឹង OpenAI) និង `azure-ai-agentserver-invocations` (endpoint `/invocations` ទូទៅ)។

**2. ជ្រើសរើស hosting protocol៖**

| Protocol | ថ្នាក់ Host | Endpoint | ប្រើនៅពេល |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | អ្នកចង់បានការជជែកដែលត្រូវគ្នានឹង OpenAI, ការផ្សាយជាបន្តបន្ទាប់, ប្រវត្តិការឆ្លើយតប និងការភ្ជាប់ខ្សែស្រឡាយការសន្ទនា — ជាជម្រើសលំនាំដើមដែលណែនាំសម្រាប់ភ្នាក់ងារសន្ទនា។ |
| **Invocations** | `InvocationsHostServer` | `/invocations` | អ្នកត្រូវការទម្រង់ JSON ផ្ទាល់ខ្លួន, endpoint រចនាប័ទ្ម webhook ឬដំណើរការដែលមិនមែនជាការសន្ទនា។ |

ដោយសារ **Responses API គឺជា API ចម្បងសម្រាប់ការអភិវឌ្ឍរចនាប័ទ្មភ្នាក់ងារនៅក្នុង Foundry** សូមចាប់ផ្តើមជាមួយ `ResponsesHostServer` សម្រាប់ភ្នាក់ងារភាគច្រើន។

**3. កំណត់រចនាសម្ព័ន្ធអថេរបរិស្ថាន** (កំណត់ `az login` ជាមុន ដើម្បីឱ្យ `DefaultAzureCredential` អាចផ្ទៀងផ្ទាត់អត្តសញ្ញាណបាន)៖

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

នៅពេលភ្នាក់ងារដំណើរការជាភ្នាក់ងារដែលបានបង្ហោះនៅក្នុង Foundry នៅពេលក្រោយ វេទិកានឹងបញ្ចូល `FOUNDRY_PROJECT_ENDPOINT` ដោយស្វ័យប្រវត្តិ។

**4. បង្ហាញភ្នាក់ងារ LangGraph តាម protocol Responses៖**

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

ដំណើរការវាក្នុងមូលដ្ឋានដោយប្រើ `python main.py` រួចផ្ញើសំណើ Responses ទៅកាន់ `http://localhost:8088/responses`។

**ឥរិយាបថសំខាន់ៗ៖**

- **ការសន្ទនា**៖ អតិថិជនបន្តការសន្ទនាដោយផ្ញើ `previous_response_id` ឬ ID `conversation`។ ប្រសិនបើក្រាហ្វរបស់អ្នកត្រូវបានចងក្រងជាមួយ LangGraph checkpointer នោះ Foundry ភ្ជាប់ស្ថានភាពការសន្ទនាទៅនឹង checkpoint (ប្រើ checkpointer ដែលរក្សាទុកបានយូរអង្វែងក្នុងបរិស្ថានផលិតកម្ម; `MemorySaver` គឺគ្រប់គ្រាន់សម្រាប់ការសាកល្បងក្នុងមូលដ្ឋាន)។
- **មនុស្សចូលរួមក្នុងដំណើរការ**៖ ប្រសិនបើក្រាហ្វរបស់អ្នកប្រើ LangGraph `interrupt()` នោះ `ResponsesHostServer` បង្ហាញការផ្អាកដែលកំពុងរង់ចាំជាធាតុ Responses `function_call` / `mcp_approval_request` ហើយអតិថិជនបន្តដំណើរការដោយប្រើ `function_call_output` / `mcp_approval_response` ដែលត្រូវគ្នា។
- **ដាក់ឱ្យប្រើប្រាស់នៅលើ Foundry**៖ ឧទាហរណ៍ `ResponsesHostServer` ក្នុងមូលដ្ឋាននេះ មិនមែនជាគំរូដាក់ឱ្យប្រើប្រាស់នៅលើ Foundry ដោយខ្លួនវាទេ។ សម្រាប់ការដាក់ឱ្យប្រើប្រាស់ពិតប្រាកដ សូមអនុវត្តតាម [ការណែនាំរហ័សអំពី hosted agent](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent) បច្ចុប្បន្ន ជ្រើសរើសផ្លូវ LangChain/LangGraph របស់វា ហើយប្រើ [គំរូ Foundry hosted-agent](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) ដែលត្រូវបានថែទាំ។ ការដាក់ឱ្យប្រើប្រាស់តម្រូវឱ្យមានតួនាទី **Foundry Project Manager** និងលក្ខខណ្ឌតម្រូវបន្ថែមសម្រាប់គម្រោង; សូមពិនិត្យមើលគំរូមុនពេលផ្តល់ធនធាន។

កំណែក្នុងមូលដ្ឋានដែលអាចដំណើរការបាននៃឧទាហរណ៍នេះមាននៅក្នុង [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py)។ សម្រាប់ការណែនាំពេញលេញអំពីការបង្ហោះ LangGraph រួមទាំង protocol Invocations, គ្រោងការណ៍សំណើផ្ទាល់ខ្លួន និងការដោះស្រាយបញ្ហា សូមមើល [បង្ហោះភ្នាក់ងារ LangGraph ជាភ្នាក់ងារ Foundry ដែលបានបង្ហោះ](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents)។

## គំរូកូដ 

គំរូកូដសម្រាប់ Microsoft Agent Framework អាចរកបានក្នុងឃ្លាំងនេះ នៅក្រោមឯកសារ `xx-python-agent-framework` និង `xx-dotnet-agent-framework`។

## មានសំណួរបន្ថែមអំពី Microsoft Agent Framework ទេ?

ចូលរួមក្នុង [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ដើម្បីជួបអ្នកសិក្សាផ្សេងទៀត ចូលរួមម៉ោងពិគ្រោះ និងទទួលបានចម្លើយចំពោះសំណួររបស់អ្នកអំពី AI Agents។
## មេរៀនមុន

[អង្គចងចាំសម្រាប់ AI Agents](../13-agent-memory/README.md)

## មេរៀនបន្ទាប់

[ការបង្កើតភ្នាក់ងារប្រើប្រាស់កុំព្យូទ័រ (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->