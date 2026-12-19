# ស្វែងយល់អំពី Microsoft Agent Framework

![Agent Framework](../../../translated_images/km/lesson-14-thumbnail.90df0065b9d234ee.webp)

### សេចក្តីណែនាំ

មេរៀននេះនឹងគ្របដណ្តប់លើ៖

- ការយល់ដឹងអំពី Microsoft Agent Framework៖ លក្ខណៈពិសេសសំខាន់ៗ និងតម្លៃ  
- ស្វែងយល់ពីគោលគំនិតសំខាន់ៗរបស់ Microsoft Agent Framework
- លំនាំ MAF កម្រិតខ្ពស់៖ លំហូរការងារ មីដលវែរ និងអង្គចងចាំ

## គោលដៅសិក្សា

បន្ទាប់ពីបញ្ចប់មេរៀននេះ អ្នកនឹងដឹងពីរបៀប៖

- បង្កើត AI Agents ដែលត្រៀមរួចសម្រាប់ប្រើក្នុងផលិតកម្មដោយប្រើ Microsoft Agent Framework
- អនុវត្តមុខងារស្នូលរបស់ Microsoft Agent Framework ទៅតាមករណីប្រើប្រាស់ Agentic របស់អ្នក
- ប្រើលំនាំកម្រិតខ្ពស់ រួមមាន លំហូរការងារ មីដលវែរ និងការសង្កេតតាមដាន

## ឧទាហរណ៍កូដ 

ឧទាហរណ៍កូដសម្រាប់ [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) អាចរកបានក្នុងឃ្លាំងនេះ នៅក្រោមឯកសារ `xx-python-agent-framework` និង `xx-dotnet-agent-framework` ។

## ការយល់ដឹងអំពី Microsoft Agent Framework

![ការណែនាំអំពី Framework](../../../translated_images/km/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) គឺជា framework បង្រួបបង្រួមរបស់ Microsoft សម្រាប់បង្កើត AI agents។ វាផ្តល់ភាពបត់បែនក្នុងការដោះស្រាយករណីប្រើប្រាស់ agentic ជាច្រើនដែលមានទាំងក្នុងបរិស្ថានផលិតកម្ម និងការស្រាវជ្រាវ រួមមាន៖

- **ការសម្របសម្រួល Agent តាមលំដាប់** ក្នុងស្ថានភាពដែលត្រូវការលំហូរការងារជាជំហានៗ។
- **ការសម្របសម្រួលស្របគ្នា** ក្នុងស្ថានភាពដែល agents ត្រូវបំពេញកិច្ចការក្នុងពេលតែមួយ។
- **ការសម្របសម្រួលតាមរយៈការជជែកជាក្រុម** ក្នុងស្ថានភាពដែល agents អាចសហការគ្នាលើកិច្ចការមួយ។
- **ការសម្របសម្រួលប្រគល់បន្ត** ក្នុងស្ថានភាពដែល agents ប្រគល់កិច្ចការបន្តទៅឱ្យគ្នា នៅពេលកិច្ចការរងត្រូវបានបញ្ចប់។
- **ការសម្របសម្រួលបែបម៉ាញេទិក** ក្នុងស្ថានភាពដែល agent អ្នកគ្រប់គ្រងបង្កើត និងកែប្រែបញ្ជីកិច្ចការ ហើយសម្របសម្រួល subagents ដើម្បីបំពេញកិច្ចការ។

ដើម្បីដាក់ឱ្យប្រើ AI Agents ក្នុងផលិតកម្ម MAF ក៏បានរួមបញ្ចូលមុខងារសម្រាប់៖

- **ការសង្កេតតាមដាន** តាមរយៈការប្រើ OpenTelemetry ដែលអនុញ្ញាតឱ្យតាមដានរាល់សកម្មភាពរបស់ AI Agent រួមទាំងការហៅឧបករណ៍ ជំហានសម្របសម្រួល លំហូរហេតុផល និងការតាមដានប្រសិទ្ធភាពតាមរយៈផ្ទាំងគ្រប់គ្រង Microsoft Foundry។
- **សុវត្ថិភាព** ដោយបង្ហោះ agents ដោយផ្ទាល់នៅលើ Microsoft Foundry ដែលរួមមានការគ្រប់គ្រងសុវត្ថិភាព ដូចជា ការចូលប្រើតាមតួនាទី ការគ្រប់គ្រងទិន្នន័យឯកជន និងសុវត្ថិភាពមាតិកាដែលមានស្រាប់។
- **ភាពធន់** ដោយសារ Agent threads និង workflows អាចផ្អាក បន្ត និងស្ដារឡើងវិញពីកំហុស ដែលអនុញ្ញាតឱ្យដំណើរការបានយូរជាងមុន។
- **ការគ្រប់គ្រង** ដោយសារគាំទ្រលំហូរការងារដែលមានមនុស្សចូលរួមក្នុងដំណើរការ ដែលកិច្ចការត្រូវបានសម្គាល់ថាត្រូវការការអនុម័តពីមនុស្ស។

Microsoft Agent Framework ក៏ផ្តោតលើភាពអាចធ្វើអន្តរប្រតិបត្តិការបាន ដោយ៖

- **មិនជាប់នឹង Cloud តែមួយ** - Agents អាចដំណើរការក្នុង containers នៅលើម៉ាស៊ីនផ្ទាល់ និងឆ្លងកាត់ cloud ផ្សេងៗជាច្រើន។
- **មិនជាប់នឹងអ្នកផ្តល់សេវាតែមួយ** - អាចបង្កើត Agents តាមរយៈ SDK ដែលអ្នកពេញចិត្ត រួមមាន Azure OpenAI និង OpenAI
- **ការរួមបញ្ចូលស្តង់ដារបើកចំហ** - Agents អាចប្រើពិធីការដូចជា Agent-to-Agent(A2A) និង Model Context Protocol (MCP) ដើម្បីស្វែងរក និងប្រើ agents និងឧបករណ៍ផ្សេងទៀត។
- **កម្មវិធីជំនួយ និងឧបករណ៍ភ្ជាប់** - អាចភ្ជាប់ទៅកាន់ទិន្នន័យ និងសេវាកម្មអង្គចងចាំ ដូចជា Microsoft Fabric, SharePoint, Pinecone និង Qdrant។

តោះមើលរបៀបដែលមុខងារទាំងនេះត្រូវបានអនុវត្តចំពោះគោលគំនិតស្នូលមួយចំនួនរបស់ Microsoft Agent Framework។

ដំណើរការកូដ Microsoft Agent Framework របស់អ្នកក្នុងមូលដ្ឋាន ដាក់ពង្រាយវាទៅ Microsoft Foundry ជា hosted agent ឬភ្ជាប់វាទៅ Foundry prompt agent។ ការប្រើ prompt agent មានន័យថា Foundry ដំណើរការការសម្របសម្រួលរបស់ agent នោះ។ ចំណែកឯការដាក់ពង្រាយជា hosted agent មានន័យថាកូដរបស់អ្នកគ្រប់គ្រងការសម្របសម្រួល ខណៈ Foundry គ្រប់គ្រងការបង្ហោះ។ សូមមើល [ប្រភេទ agent របស់ Microsoft មួយភ្លែតក្នុងមេរៀន 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) ដើម្បីបែងចែកជម្រើស framework របស់អ្នកពីជម្រើស runtime និងការបង្ហោះ។

## គោលគំនិតសំខាន់ៗរបស់ Microsoft Agent Framework

### Agents

![Agent Framework](../../../translated_images/km/agent-components.410a06daf87b4fef.webp)

**ការបង្កើត Agents**

ការបង្កើត agent ធ្វើឡើងដោយកំណត់សេវាកម្ម inference (អ្នកផ្តល់សេវា LLM)និង
សំណុំនៃសេចក្តីណែនាំដែល AI Agent ត្រូវអនុវត្តតាម ព្រមទាំងឧបករណ៍ដែលបានកំណត់ឱ្យ `name`.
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

សម្រាប់ Azure OpenAI endpoint ដាច់ដោយឡែក សូមមើល [ឧទាហរណ៍ Azure OpenAI ក្នុងមេរៀន 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework ក៏មាន OpenAI clients ពីរផងដែរ។ ភាពខុសគ្នារវាងពួកវាគឺ API
ដែលពួកវាហៅ៖

• **`OpenAIChatClient`**: ប្រើ Responses API ដែលជាអាប់ដេត API ថ្មីជាងគេ ហើយវគ្គសិក្សានេះប្រើសម្រាប់ agents និង tools។

• **`OpenAIChatCompletionClient`**: ប្រើ Chat Completions API ដែលជាអាប់ដេតចាស់ជាង ដែលដំណើរការតាមរបៀប «ផ្ញើសារ ទទួលសារត្រឡប់» ហើយកម្មវិធីដែលមានស្រាប់ជាច្រើននៅតែប្រើ។

ក្នុងវគ្គសិក្សានេះ clients ទាំងពីរភ្ជាប់ទៅកាន់ model deployment នៅក្នុង Microsoft Foundry។ អ្នកបញ្ជូន
វា `azure_endpoint` និង `credential`ដោយប្រើ `AZURE_OPENAI_ENDPOINT` និង
`AZURE_OPENAI_DEPLOYMENT` តម្លៃពី [មគ្គុទ្ទេសក៍រៀបចំវគ្គសិក្សា](../00-course-setup/README.md):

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

ប្រសិនបើអ្នកមិនប្រាកដថាត្រូវជ្រើសរើសមួយណា សូមជ្រើសរើស `OpenAIChatClient`។ តម្លៃ `model` គឺជា
ឈ្មោះ deployment នៅក្នុង Foundry របស់អ្នក ដូច្នេះវាអនុវត្តតាម
[កាលវិភាគបញ្ឈប់ការគាំទ្រ model របស់ Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
មិនមែនរបស់ OpenAI ទេ។

សម្រាប់ Chat Completions endpoint ដែលឆបគ្នាជាមួយ OpenAI សូមបញ្ជាក់ base URL និង model របស់វា។
ឧទាហរណ៍ [MiniMax](https://platform.minimaxi.com/) នេះក៏ត្រូវការ `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

សម្រាប់ agents ពីចម្ងាយដែលប្រើពិធីការ A2A សូមមើល [ឧទាហរណ៍ A2A ក្នុងមេរៀន 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**ការដំណើរការ Agents**

ប្រើ `agent.run()` សម្រាប់ចម្លើយពេញលេញ។ ដើម្បីទទួលបានបច្ចុប្បន្នភាពនៅពេលវាមកដល់ សូម
ធ្វើអន្តរកម្មលើ `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

ការដំណើរការ agent នីមួយៗក៏អាចមានជម្រើសសម្រាប់កែតម្រូវប៉ារ៉ាម៉ែត្រ ដូចជា `max_tokens` ដែល agent ប្រើ `tools` ដែល agent នោះអាចហៅបាន និងសូម្បីតែ `model` ដែលប្រើសម្រាប់ agent នោះផ្ទាល់។

វាមានប្រយោជន៍ក្នុងករណីដែលត្រូវការ models ឬ tools ជាក់លាក់ ដើម្បីបំពេញកិច្ចការរបស់អ្នកប្រើ។

**Tools**

អាចកំណត់ Tools បានទាំងពេលកំណត់ agent៖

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

និងពេលដំណើរការ agent ផងដែរ៖

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**សម័យ Agent**

ប្រើ `agent.create_session()` ហើយបញ្ជូន session ដដែលទៅរាល់ការដំណើរការ ដើម្បីរក្សា
ស្ថានភាពការសន្ទនាឆ្លងកាត់វេននីមួយៗ។ ការដំណើរការដែលគ្មាន session មិនចែករំលែកបរិបទ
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

Agents ធ្វើអន្តរកម្មជាមួយ tools និង LLMs ដើម្បីបំពេញកិច្ចការរបស់អ្នកប្រើ។ ក្នុងស្ថានភាពខ្លះ យើងចង់ប្រតិបត្តិ ឬតាមដានសកម្មភាពរវាងការធ្វើអន្តរកម្មទាំងនេះ។ Agent middleware អនុញ្ញាតឱ្យយើងធ្វើដូច្នេះតាមរយៈ៖

*Function Middleware*

middleware នេះអនុញ្ញាតឱ្យយើងប្រតិបត្តិសកម្មភាពមួយរវាង agent និង function/tool ដែលវានឹងហៅ។ ឧទាហរណ៍មួយនៃការប្រើប្រាស់នេះ គឺនៅពេលអ្នកចង់កត់ត្រាការហៅ function។

ក្នុងកូដខាងក្រោម `next` កំណត់ថាតើគួរហៅ middleware បន្ទាប់ ឬ function ផ្ទាល់។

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

*Chat Middleware*

middleware នេះអនុញ្ញាតឱ្យយើងប្រតិបត្តិ ឬកត់ត្រាសកម្មភាពរវាង agent និងសំណើទៅកាន់ LLM។

វាមានព័ត៌មានសំខាន់ៗ ដូចជា `messages` ដែលត្រូវបានផ្ញើទៅសេវា AI។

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

**អង្គចងចាំ Agent**

ក្នុង [មេរៀនអំពីអង្គចងចាំ Agent](../13-agent-memory/README.md)អ្នកបានឃើញហើយថាហេតុអ្វីបានជាអង្គចងចាំមានសារៈសំខាន់៖
វាអនុញ្ញាតឱ្យ agent ចងចាំអ្វីដែលអ្នកបានប្រាប់ ដូច្នេះអ្នកមិនចាំបាច់និយាយដដែលៗទេ។
Microsoft Agent Framework ផ្តល់ធាតុផ្សំមូលដ្ឋានចំនួនបីសម្រាប់អង្គចងចាំ ហើយធាតុនីមួយៗ
បន្តពីធាតុមុន។ អ្នកមិនចាំបាច់ប្រើទាំងបីក្នុងពេលតែមួយទេ។ ចាប់ផ្តើមពី sessions ហើយ
បន្ថែមធាតុផ្សេងទៀតនៅពេល agent របស់អ្នកត្រូវការ។

*អង្គចងចាំរយៈពេលខ្លីដោយប្រើ sessions*

A **session** រក្សាទុកប្រវត្តិនៃការសន្ទនាមួយ។ គិតថាវាជាសៀវភៅកត់ត្រាដែល agent
រក្សាទុកនៅពេលអ្នកជជែក។ អ្នកបានស្គាល់ sessions ក្នុងផ្នែក Agent Sessions ខាងលើ៖

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

មិនចាំបាច់រៀបចំអ្វីបន្ថែមទេ។ Agent Framework រក្សាទុកសារនៅក្នុង session សម្រាប់
អ្នក ដោយប្រើ **អ្នកផ្តល់ប្រវត្តិ** (ដែលជាធាតុផ្សំសម្រាប់ផ្ទុក និងរក្សាទុកសារ)
ហៅថា `InMemoryHistoryProvider`។ សៀវភៅកត់ត្រានេះមានសុពលភាពតែពេលកម្មវិធីរបស់អ្នកកំពុងដំណើរការប៉ុណ្ណោះ។

*រក្សាទុកការសន្ទនាសម្រាប់ពេលក្រោយ*

ដើម្បីបន្តការសន្ទនាបន្ទាប់ពីកម្មវិធីរបស់អ្នកចាប់ផ្ដើមឡើងវិញ សូមរក្សាទុក session ហើយផ្ទុកវាឡើងវិញ។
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

agent អាចឆ្លើយថា «Lisbon» ពីព្រោះ session ដែលបានស្ដារឡើងវិញនៅតែរក្សាទុកសារ
ពីមុន។ ជាធម្មតា កម្មវិធីពិតប្រាកដនឹងរក្សាទុក session មួយសម្រាប់អ្នកប្រើម្នាក់ក្នុង database ជាជាង
រក្សាទុកក្នុងឯកសារមូលដ្ឋាន។

*អង្គចងចាំរយៈពេលវែងដោយប្រើ context providers*

ពេលខ្លះ agent គួរចងចាំព័ត៌មានមួយឆ្លងកាត់ *ការសន្ទនា* ផ្សេងៗគ្នា ដូចជា
កៅអីដែលអ្នកធ្វើដំណើរចូលចិត្ត។ **context provider** គ្រប់គ្រងរឿងនេះ។ វាជា class តូចមួយដែលមាន
hooks ពីរ ដែល Agent Framework ហៅរាល់ពេលដំណើរការ៖

• **`before_run`**: ដំណើរការមុនពេលហៅ model។ ប្រើវាដើម្បីបន្ថែមអ្វីដែល agent គួរចងចាំ ដូចជា «អ្នកធ្វើដំណើរនេះចូលចិត្តកៅអីក្បែរបង្អួច»។

• **`after_run`**: ដំណើរការបន្ទាប់ពី model ឆ្លើយតប។ ប្រើវាដើម្បីរកព័ត៌មានថ្មីៗដែលគួររក្សាទុក។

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

ការដំណើរការលើកទីពីរចាប់ផ្ដើម session ថ្មី ដូច្នេះវាមិនអាចមើលឃើញការសន្ទនាលើកទីមួយទេ។
agent នៅតែណែនាំកៅអីក្បែរបង្អួច ពីព្រោះ `before_run` បានបន្ថែមចំណូលចិត្តដែលបានរក្សាទុក
ទៅក្នុងសេចក្តីណែនាំរបស់វា។ Sessions នៅតែដំណើរការដូចពីមុនដែរ៖ Agent Framework បន្ថែម history provider ដែលមានស្រាប់របស់វា
ដោយស្វ័យប្រវត្តិ លុះត្រាតែអ្នកផ្ដល់ provider ផ្ទាល់ខ្លួន។

ឧទាហរណ៍នេះរក្សាទុកចំណូលចិត្តក្នុងអង្គចងចាំសម្រាប់អ្នកប្រើទាំងអស់ ដែលសមស្របសម្រាប់ការរៀន។
ក្នុងកម្មវិធីពិត អ្នកគួររក្សាទុកចំណូលចិត្តដាច់ដោយឡែកតាមអ្នកប្រើក្នុង database។ សេវាកម្មអង្គចងចាំដែលត្រៀមរួច អាចភ្ជាប់បាន
តាមរបៀបដូចគ្នា។ ឧទាហរណ៍ package ស្រេចចិត្ត `agent-framework-mem0` នេះ (ដែលជាកំណែ prerelease
នៅពេលសរសេរអត្ថបទនេះ) ផ្ដល់ `Mem0ContextProvider`ដែលរក្សាទុកអនុស្សាវរីយ៍ក្នុង
[Mem0](../13-agent-memory/README.md#mem0).

**ការសង្កេតតាមដាន Agent**

ការសង្កេតតាមដានមានសារៈសំខាន់សម្រាប់ការបង្កើតប្រព័ន្ធ agentic ដែលអាចទុកចិត្តបាន និងងាយស្រួលថែទាំ។ MAF រួមបញ្ចូលជាមួយ OpenTelemetry ដើម្បីផ្ដល់ tracing និង meters សម្រាប់ការសង្កេតតាមដានកាន់តែប្រសើរ។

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

### លំហូរការងារ

MAF ផ្ដល់លំហូរការងារដែលមានជំហានកំណត់ទុកជាមុនសម្រាប់បំពេញកិច្ចការ ហើយរួមបញ្ចូល AI agents ជាធាតុផ្សំក្នុងជំហានទាំងនោះ។

លំហូរការងារផ្សំឡើងពីធាតុផ្សំផ្សេងៗដែលអនុញ្ញាតឱ្យគ្រប់គ្រងលំហូរកាន់តែប្រសើរ។ លំហូរការងារក៏អនុញ្ញាតឱ្យមាន **ការសម្របសម្រួល multi-agent** និង **ការរក្សាទុកចំណុចត្រួតពិនិត្យ** ដើម្បីរក្សាទុកស្ថានភាពលំហូរការងារ។

ធាតុផ្សំស្នូលនៃលំហូរការងារមាន៖

**Executors**

Executors ទទួលសារបញ្ចូល អនុវត្តកិច្ចការដែលបានប្រគល់ឱ្យ ហើយបន្ទាប់មកបង្កើតសារលទ្ធផល។ វាជួយឱ្យលំហូរការងារឆ្ពោះទៅរកការបំពេញកិច្ចការធំ។ Executors អាចជា AI agent ឬតក្កវិជ្ជាផ្ទាល់ខ្លួន។

**Edges**

Edges ត្រូវបានប្រើដើម្បីកំណត់លំហូរសារក្នុងលំហូរការងារ។ វាអាចជា៖

*Direct Edges* - ការតភ្ជាប់សាមញ្ញពីមួយទៅមួយរវាង executors៖

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Conditional Edges* - ដំណើរការនៅពេលបំពេញលក្ខខណ្ឌជាក់លាក់។ ឧទាហរណ៍ នៅពេលបន្ទប់សណ្ឋាគារអស់ executor អាចណែនាំជម្រើសផ្សេងទៀត។

*Switch-case Edges* - បញ្ជូនសារទៅ executors ផ្សេងៗ ដោយផ្អែកលើលក្ខខណ្ឌដែលបានកំណត់។ ឧទាហរណ៍ ប្រសិនបើអតិថិជនធ្វើដំណើរមានសិទ្ធិអាទិភាព កិច្ចការរបស់ពួកគេនឹងត្រូវដោះស្រាយតាមរយៈលំហូរការងារផ្សេង។

*Fan-out Edges* - ផ្ញើសារមួយទៅកាន់គោលដៅច្រើន។

*Fan-in Edges* - ប្រមូលសារច្រើនពី executors ផ្សេងៗ ហើយផ្ញើទៅកាន់គោលដៅតែមួយ។

**ព្រឹត្តិការណ៍**

ដើម្បីផ្ដល់ភាពងាយស្រួលក្នុងការសង្កេតតាមដានលំហូរការងារ MAF ផ្ដល់ព្រឹត្តិការណ៍ដែលមានស្រាប់សម្រាប់ការប្រតិបត្តិ រួមមាន៖

- `WorkflowStartedEvent`  - ការប្រតិបត្តិលំហូរការងារចាប់ផ្ដើម
- `WorkflowOutputEvent` - លំហូរការងារបង្កើតលទ្ធផល
- `WorkflowErrorEvent` - លំហូរការងារជួបប្រទះកំហុស
- `ExecutorInvokeEvent`  - Executor ចាប់ផ្ដើមដំណើរការ
- `ExecutorCompleteEvent`  - Executor បញ្ចប់ដំណើរការ
- `RequestInfoEvent` - សំណើត្រូវបានផ្ញើ

## លំនាំ MAF កម្រិតខ្ពស់

ផ្នែកខាងលើគ្របដណ្តប់លើគោលគំនិតសំខាន់ៗរបស់ Microsoft Agent Framework។ នៅពេលអ្នកបង្កើត agents ស្មុគស្មាញជាងមុន ខាងក្រោមនេះជាលំនាំកម្រិតខ្ពស់មួយចំនួនដែលគួរពិចារណា៖

- **ការផ្សំ Middleware**: ភ្ជាប់ middleware handlers ច្រើនជាខ្សែបន្តគ្នា (ការកត់ត្រា ការផ្ទៀងផ្ទាត់សិទ្ធិ ការកំណត់អត្រា) ដោយប្រើ function និង chat middleware ដើម្បីគ្រប់គ្រងឥរិយាបថរបស់ agent យ៉ាងល្អិតល្អន់។
- **ការរក្សាទុកចំណុចត្រួតពិនិត្យលំហូរការងារ**: ប្រើព្រឹត្តិការណ៍លំហូរការងារ និង serialization ដើម្បីរក្សាទុក និងបន្តដំណើរការ agent ដែលដំណើរការយូរ។
- **ការជ្រើសរើស Tool ថាមវន្ត**: រួមបញ្ចូល RAG លើការពិពណ៌នា tools ជាមួយការចុះឈ្មោះ tool របស់ MAF ដើម្បីបង្ហាញតែ tools ដែលពាក់ព័ន្ធនឹងសំណួរនីមួយៗ។
- **ការប្រគល់បន្តរវាង Multi-Agent**: ប្រើ workflow edges និងការបញ្ជូនតាមលក្ខខណ្ឌ ដើម្បីសម្របសម្រួលការប្រគល់ការងាររវាង agents ជំនាញឯកទេស។

## ការបង្ហោះ LangChain / និង LangGraph Agents នៅលើ Microsoft Foundry

Microsoft Agent Framework គឺជា **ដែលអាចធ្វើអន្តរប្រតិបត្តិការជាមួយ framework ផ្សេងៗ** — អ្នកមិនត្រូវបានកំណត់ត្រឹមតែ agent ដែលសរសេរដោយប្រើ MAF ទេ។ ប្រសិនបើអ្នកមាន agent ដែលបានបង្កើតរួចដោយប្រើ **LangChain** ឬ **LangGraph**, អ្នកអាចដំណើរការវាជា **Microsoft Foundry hosted agent** ដើម្បីឱ្យ Foundry គ្រប់គ្រង runtime, sessions, scaling, identity និង protocol endpoints ជំនួសអ្នក ខណៈដែលតក្កវិជ្ជា agent របស់អ្នកនៅតែស្ថិតក្នុង LangGraph។

ការធ្វើនេះអាចធ្វើបានដោយប្រើ `langchain_azure_ai.agents.hosting` កញ្ចប់ ដែលបង្ហាញ compiled LangGraph graph តាមរយៈ protocols ដូចគ្នានឹងអ្វីដែល Foundry hosted agents ប្រើ។

**1. ដំឡើង hosting extra:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

កញ្ចប់ `hosting` extra នេះដំឡើងបណ្ណាល័យ protocol របស់ Foundry៖ `azure-ai-agentserver-responses` (ដែលត្រូវគ្នាជាមួយ OpenAI `/responses` endpoint) និង `azure-ai-agentserver-invocations` (ទូទៅ `/invocations` endpoint).

**2. ជ្រើសរើស hosting protocol:**

| Protocol | ថ្នាក់ Host | Endpoint | ប្រើនៅពេល |
|----------|-----------|----------|----------|
| **ការឆ្លើយតប** | `ResponsesHostServer` | `/responses` | អ្នកចង់បានការជជែកដែលត្រូវគ្នាជាមួយ OpenAI, streaming, ប្រវត្តិការឆ្លើយតប និងការភ្ជាប់សន្ទនាជាខ្សែស្រឡាយ — ជាជម្រើសលំនាំដើមដែលណែនាំសម្រាប់ conversational agents។ |
| **ការហៅប្រើ** | `InvocationsHostServer` | `/invocations` | អ្នកត្រូវការទម្រង់ JSON ផ្ទាល់ខ្លួន, endpoint ប្រភេទ webhook ឬដំណើរការដែលមិនមែនជាការសន្ទនា។ |

ដោយសារ **Responses API ជា API ចម្បងសម្រាប់ការអភិវឌ្ឍន៍បែប agent នៅក្នុង Foundry**, សូមចាប់ផ្តើមជាមួយ `ResponsesHostServer` សម្រាប់ agent ភាគច្រើន។

**3. កំណត់រចនាសម្ព័ន្ធអថេរបរិស្ថាន** (`az login` ជាមុនសិន ដើម្បីឱ្យ `DefaultAzureCredential` អាចផ្ទៀងផ្ទាត់អត្តសញ្ញាណបាន):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

នៅពេលក្រោយ ពេល agent ដំណើរការជា hosted agent ក្នុង Foundry វេទិកានឹងបញ្ចូល `FOUNDRY_PROJECT_ENDPOINT` ដោយស្វ័យប្រវត្តិ។

**4. បង្ហាញ LangGraph agent តាមរយៈ Responses protocol:**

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

ដំណើរការវាក្នុងមូលដ្ឋានដោយប្រើ `python main.py`, បន្ទាប់មកផ្ញើសំណើ Responses ទៅកាន់ `http://localhost:8088/responses`.

**អាកប្បកិរិយាសំខាន់ៗ:**

- **សន្ទនា**: អតិថិជនបន្តសន្ទនាដោយផ្ញើ `previous_response_id` ឬ `conversation` ID។ ប្រសិនបើ graph របស់អ្នកត្រូវបាន compile ដោយប្រើ LangGraph checkpointer នោះ Foundry នឹងភ្ជាប់ស្ថានភាពសន្ទនាទៅនឹង checkpoint (សូមប្រើ checkpointer ដែលរក្សាទុកបានជាអចិន្ត្រៃយ៍នៅក្នុង production; `MemorySaver` គឺគ្រប់គ្រាន់សម្រាប់ការសាកល្បងក្នុងមូលដ្ឋាន).
- **មនុស្សចូលរួមក្នុងដំណើរការ**: ប្រសិនបើ graph របស់អ្នកប្រើ LangGraph `interrupt()`, `ResponsesHostServer` នឹងបង្ហាញការផ្អាករង់ចាំជាធាតុ Responses `function_call` / `mcp_approval_request` ហើយអតិថិជនអាចបន្តដោយប្រើ `function_call_output` / `mcp_approval_response`.
- **ដាក់ពង្រាយទៅ Foundry**: ឧទាហរណ៍ក្នុងមូលដ្ឋាននេះ `ResponsesHostServer` ដោយខ្លួនវាផ្ទាល់ មិនមែនជាគំរូសម្រាប់ដាក់ពង្រាយទៅ Foundry ទេ។ សម្រាប់ការដាក់ពង្រាយជាក់ស្តែង សូមអនុវត្តតាម [មគ្គុទ្ទេសក៍ចាប់ផ្តើមរហ័សសម្រាប់ hosted agent](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)របស់វា ជ្រើសរើសផ្លូវ LangChain/LangGraph ហើយប្រើ [គំរូ Foundry hosted-agent ដែលមានការថែទាំ](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)។ ការដាក់ពង្រាយតម្រូវឱ្យមានតួនាទី **Foundry Project Manager** និងតម្រូវការជាមុនបន្ថែមសម្រាប់ project; សូមពិនិត្យមើលគំរូមុនពេលផ្តល់ធនធាន។

កំណែមូលដ្ឋានដែលអាចដំណើរការបាននៃឧទាហរណ៍នេះមាននៅក្នុង [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py)។ សម្រាប់ការណែនាំពេញលេញអំពីការបង្ហោះ LangGraph រួមទាំង Invocations protocol, គ្រោងការណ៍សំណើផ្ទាល់ខ្លួន និងការដោះស្រាយបញ្ហា សូមមើល [បង្ហោះ LangGraph agents ជា Foundry hosted agents](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## គំរូកូដ 

គំរូកូដសម្រាប់ Microsoft Agent Framework អាចរកឃើញនៅក្នុងឃ្លាំងនេះ ក្រោម `xx-python-agent-framework` និង `xx-dotnet-agent-framework` ឯកសារ។

## មានសំណួរបន្ថែមអំពី Microsoft Agent Framework ទេ?

ចូលរួមជាមួយ [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ដើម្បីជួបអ្នកសិក្សាផ្សេងទៀត ចូលរួមម៉ោងពិគ្រោះ និងទទួលបានចម្លើយចំពោះសំណួររបស់អ្នកអំពី AI Agents។
## មេរៀនមុន

[អង្គចងចាំសម្រាប់ AI Agents](../13-agent-memory/README.md)

## មេរៀនបន្ទាប់

[ការបង្កើត Computer Use Agents (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->