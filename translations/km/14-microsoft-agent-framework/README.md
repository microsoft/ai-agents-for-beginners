# ស្វែងយល់អំពី Microsoft Agent Framework

![Agent Framework](../../../translated_images/km/lesson-14-thumbnail.90df0065b9d234ee.webp)

### សេចក្តីណែនាំ

មេរៀននេះនឹងគ្របដណ្តប់លើ៖

- ការយល់ដឹងអំពី Microsoft Agent Framework៖ មុខងារសំខាន់ៗ និងតម្លៃ  
- ការស្វែងយល់អំពីគោលគំនិតសំខាន់ៗនៃ Microsoft Agent Framework
- លំនាំ MAF កម្រិតខ្ពស់៖ លំហូរការងារ មីដលវែរ និងអង្គចងចាំ

## គោលដៅសិក្សា

បន្ទាប់ពីបញ្ចប់មេរៀននេះ អ្នកនឹងដឹងពីរបៀប៖

- បង្កើត AI Agent ដែលត្រៀមរួចជាស្រេចសម្រាប់ផលិតកម្ម ដោយប្រើ Microsoft Agent Framework
- អនុវត្តមុខងារស្នូលរបស់ Microsoft Agent Framework សម្រាប់ករណីប្រើប្រាស់ Agentic របស់អ្នក
- ប្រើលំនាំកម្រិតខ្ពស់ រួមមានលំហូរការងារ មីដលវែរ និងលទ្ធភាពសង្កេត

## ឧទាហរណ៍កូដ 

ឧទាហរណ៍កូដសម្រាប់ [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) អាចរកបាននៅក្នុងឃ្លាំងនេះ ក្រោមឯកសារ `xx-python-agent-framework` និង `xx-dotnet-agent-framework`។

## ការយល់ដឹងអំពី Microsoft Agent Framework

![ការណែនាំអំពី Framework](../../../translated_images/km/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) គឺជា framework រួមបញ្ចូលគ្នារបស់ Microsoft សម្រាប់បង្កើត AI agent។ វាផ្តល់ភាពបត់បែនក្នុងការដោះស្រាយករណីប្រើប្រាស់ agentic ដ៏ច្រើនប្រភេទដែលមាននៅក្នុងបរិស្ថានផលិតកម្ម និងស្រាវជ្រាវ រួមមាន៖

- **ការរៀបចំ Agent តាមលំដាប់លំដោយ** ក្នុងស្ថានភាពដែលត្រូវការលំហូរការងារមួយជំហានម្តងៗ។
- **ការរៀបចំការងារដំណាលគ្នា** ក្នុងស្ថានភាពដែល agent ត្រូវបំពេញកិច្ចការក្នុងពេលតែមួយ។
- **ការរៀបចំការជជែកជាក្រុម** ក្នុងស្ថានភាពដែល agent អាចសហការគ្នាលើកិច្ចការតែមួយ។
- **ការរៀបចំការប្រគល់ការងារ** ក្នុងស្ថានភាពដែល agent ប្រគល់ការងារឱ្យគ្នាទៅវិញទៅមក នៅពេលបញ្ចប់កិច្ចការរង។
- **ការរៀបចំតាមបែប Magnetic** ក្នុងស្ថានភាពដែល agent អ្នកគ្រប់គ្រងបង្កើត និងកែប្រែបញ្ជីកិច្ចការ ព្រមទាំងសម្របសម្រួល agent រងៗដើម្បីបំពេញកិច្ចការ។

ដើម្បីដាក់ឱ្យប្រើប្រាស់ AI Agent ក្នុងផលិតកម្ម MAF ក៏មានមុខងារសម្រាប់៖

- **លទ្ធភាពសង្កេត** តាមរយៈការប្រើប្រាស់ OpenTelemetry ដែលអាចតាមដានរាល់សកម្មភាពរបស់ AI Agent រួមទាំងការហៅប្រើឧបករណ៍ ជំហានរៀបចំការងារ លំហូរនៃការវែកញែក និងការត្រួតពិនិត្យប្រសិទ្ធភាពតាមរយៈផ្ទាំងគ្រប់គ្រង Microsoft Foundry។
- **សុវត្ថិភាព** ដោយបង្ហោះ agent ជាដើមកំណើតនៅលើ Microsoft Foundry ដែលរួមមានការគ្រប់គ្រងសុវត្ថិភាពដូចជា ការចូលប្រើតាមតួនាទី ការគ្រប់គ្រងទិន្នន័យឯកជន និងសុវត្ថិភាពមាតិកាដែលមានស្រាប់។
- **ភាពធន់** ដោយសារ thread និងលំហូរការងាររបស់ Agent អាចផ្អាក បន្ត និងស្ដារឡើងវិញពីកំហុស ដែលអនុញ្ញាតឱ្យដំណើរការបានយូរជាងមុន។
- **ការគ្រប់គ្រង** ដោយគាំទ្រលំហូរការងារដែលមានមនុស្សចូលរួម ដែលកិច្ចការត្រូវបានសម្គាល់ថាត្រូវការការអនុម័តពីមនុស្ស។

Microsoft Agent Framework ក៏ផ្តោតលើភាពអាចធ្វើអន្តរប្រតិបត្តិការគ្នាបាន ដោយ៖

- **មិនពឹងផ្អែកលើ Cloud ណាមួយ** - Agent អាចដំណើរការក្នុង container នៅទីតាំងផ្ទាល់ និងលើ cloud ផ្សេងៗជាច្រើន។
- **មិនពឹងផ្អែកលើ Provider ណាមួយ** - Agent អាចបង្កើតតាមរយៈ SDK ដែលអ្នកចូលចិត្ត រួមមាន Azure OpenAI និង OpenAI
- **រួមបញ្ចូលស្តង់ដារបើកចំហ** - Agent អាចប្រើពិធីការដូចជា Agent-to-Agent(A2A) និង Model Context Protocol (MCP) ដើម្បីស្វែងរក និងប្រើ agent និងឧបករណ៍ផ្សេងទៀត។
- **កម្មវិធីជំនួយ និងឧបករណ៍តភ្ជាប់** - អាចតភ្ជាប់ទៅសេវាទិន្នន័យ និងអង្គចងចាំ ដូចជា Microsoft Fabric, SharePoint, Pinecone និង Qdrant។

តោះមើលរបៀបដែលមុខងារទាំងនេះត្រូវបានអនុវត្តចំពោះគោលគំនិតស្នូលមួយចំនួនរបស់ Microsoft Agent Framework។

ដំណើរការកូដ Microsoft Agent Framework របស់អ្នកក្នុងមូលដ្ឋាន ដាក់ពង្រាយវាទៅ Microsoft Foundry ជា agent ដែលបានបង្ហោះ ឬភ្ជាប់វាទៅ Foundry prompt agent។ ការប្រើ prompt agent មានន័យថា Foundry ដំណើរការការរៀបចំការងាររបស់ agent នោះ។ ការដាក់ពង្រាយជា agent ដែលបានបង្ហោះមានន័យថាកូដរបស់អ្នកគ្រប់គ្រងការរៀបចំការងារ ខណៈ Foundry គ្រប់គ្រងការបង្ហោះ។ សូមពិនិត្យ [ប្រភេទ agent របស់ Microsoft ដោយសង្ខេបក្នុងមេរៀន 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) ដើម្បីបែងចែកជម្រើស framework របស់អ្នកពីជម្រើស runtime និងការបង្ហោះ។

## គោលគំនិតសំខាន់ៗនៃ Microsoft Agent Framework

### Agent

![Agent Framework](../../../translated_images/km/agent-components.410a06daf87b4fef.webp)

**ការបង្កើត Agent**

ការបង្កើត agent ធ្វើឡើងដោយកំណត់សេវា inference (LLM Provider) សំណុំ
សេចក្តីណែនាំដែល AI Agent ត្រូវអនុវត្តតាម និង `name` ដែលបានកំណត់។
ដំឡើង dependency របស់វគ្គសិក្សា និងកំណត់រចនាសម្ព័ន្ធគម្រោង Microsoft Foundry របស់អ្នក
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

សម្រាប់ endpoint Azure OpenAI ដាច់ដោយឡែក សូមមើល [ឧទាហរណ៍ Azure OpenAI មេរៀនទី 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb)។
ប្រសិនបើអ្នកប្រើ OpenAI ផងដែរ សូមកំណត់ `OPENAI_API_KEY` ក្នុងបរិស្ថានរបស់អ្នក។ `OpenAIChatClient`
ប្រើ Responses API ហើយ `OpenAIChatCompletionClient` ប្រើ Chat Completions API។

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

សម្រាប់ endpoint Chat Completions ដែលឆបគ្នាជាមួយ OpenAI សូមបញ្ជាក់ base URL និង model របស់វា។
ឧទាហរណ៍ [MiniMax](https://platform.minimaxi.com/) នេះក៏ត្រូវការ `MINIMAX_API_KEY` ផងដែរ។

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

សម្រាប់ agent ពីចម្ងាយដែលប្រើពិធីការ A2A សូមមើល [ឧទាហរណ៍ A2A មេរៀនទី 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb)។

**ការដំណើរការ Agent**

ប្រើ `agent.run()` ដើម្បីទទួលបានការឆ្លើយតបពេញលេញ។ ដើម្បីទទួលការអាប់ដេតនៅពេលវាមកដល់
សូមធ្វើដំណើរតាម `agent.run(..., stream=True)`។

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

ការដំណើរការ agent នីមួយៗក៏អាចមានជម្រើសសម្រាប់កែតម្រូវប៉ារ៉ាម៉ែត្រដូចជា `max_tokens` ដែល agent ប្រើ `tools` ដែល agent អាចហៅប្រើបាន និងសូម្បីតែ `model` ផ្ទាល់ដែលប្រើសម្រាប់ agent។

វាមានប្រយោជន៍ក្នុងករណីដែលត្រូវការម៉ូដែល ឬឧបករណ៍ជាក់លាក់ ដើម្បីបំពេញកិច្ចការរបស់អ្នកប្រើ។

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

**សម័យ Agent**

ប្រើ `agent.create_session()` ហើយបញ្ជូន session ដដែលទៅការដំណើរការនីមួយៗ ដើម្បីរក្សា
ស្ថានភាពសន្ទនាឆ្លងកាត់វេននីមួយៗ។ ការដំណើរការដែលគ្មាន session មិនចែករំលែកបរិបទ
ជាមួយការដំណើរការបន្ទាប់ទេ។

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

បន្ទាប់មក អ្នកអាច serialize session ដើម្បីរក្សាទុកសម្រាប់ប្រើនៅពេលក្រោយ៖

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Agent Middleware**

Agent ធ្វើអន្តរកម្មជាមួយឧបករណ៍ និង LLM ដើម្បីបំពេញកិច្ចការរបស់អ្នកប្រើ។ ក្នុងស្ថានភាពខ្លះ យើងចង់ប្រតិបត្តិ ឬតាមដានសកម្មភាពនៅចន្លោះអន្តរកម្មទាំងនេះ។ Agent middleware អនុញ្ញាតឱ្យយើងធ្វើដូច្នេះតាមរយៈ៖

*Function Middleware*

Middleware នេះអនុញ្ញាតឱ្យយើងប្រតិបត្តិសកម្មភាពមួយនៅចន្លោះ agent និង function/tool ដែលវានឹងហៅប្រើ។ ឧទាហរណ៍មួយនៃការប្រើប្រាស់នេះ គឺនៅពេលអ្នកចង់កត់ត្រាការហៅ function។

នៅក្នុងកូដខាងក្រោម `next` កំណត់ថាតើត្រូវហៅ middleware បន្ទាប់ ឬ function ពិតប្រាកដ។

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

Middleware នេះអនុញ្ញាតឱ្យយើងប្រតិបត្តិ ឬកត់ត្រាសកម្មភាពនៅចន្លោះ agent និងសំណើទៅកាន់ LLM។

វាផ្ទុកព័ត៌មានសំខាន់ៗ ដូចជា `messages` ដែលកំពុងត្រូវបានផ្ញើទៅសេវា AI។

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

ដូចដែលបានរៀបរាប់ក្នុងមេរៀន `Agentic Memory` អង្គចងចាំជាធាតុសំខាន់ដែលអនុញ្ញាតឱ្យ agent ដំណើរការលើបរិបទផ្សេងៗគ្នា។ MAF ផ្តល់អង្គចងចាំច្រើនប្រភេទ៖

*ការផ្ទុកក្នុងអង្គចងចាំ*

នេះជាអង្គចងចាំដែលរក្សាទុកក្នុង session អំឡុងពេលដំណើរការកម្មវិធី។

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*សារដែលរក្សាទុកជាប់លាប់*

អង្គចងចាំនេះប្រើសម្រាប់រក្សាទុកប្រវត្តិសន្ទនាឆ្លងកាត់ session ផ្សេងៗ។ វាត្រូវបានកំណត់ដោយប្រើ `chat_message_store_factory` ៖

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

*អង្គចងចាំថាមវន្ត*

អង្គចងចាំនេះត្រូវបានបន្ថែមទៅបរិបទ មុនពេលដំណើរការ agent។ អង្គចងចាំទាំងនេះអាចរក្សាទុកក្នុងសេវាខាងក្រៅដូចជា mem0៖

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

**លទ្ធភាពសង្កេត Agent**

លទ្ធភាពសង្កេតមានសារៈសំខាន់សម្រាប់ការបង្កើតប្រព័ន្ធ agentic ដែលអាចទុកចិត្តបាន និងថែទាំបាន។ MAF រួមបញ្ចូលជាមួយ OpenTelemetry ដើម្បីផ្តល់ការតាមដាន និងម៉ែត្រសម្រាប់លទ្ធភាពសង្កេតកាន់តែប្រសើរ។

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

MAF ផ្តល់លំហូរការងារដែលមានជំហានកំណត់ជាមុនសម្រាប់បំពេញកិច្ចការ ហើយរួមបញ្ចូល AI agent ជាធាតុផ្សំនៅក្នុងជំហានទាំងនោះ។

លំហូរការងារត្រូវបានបង្កើតឡើងពីសមាសធាតុផ្សេងៗ ដែលអនុញ្ញាតឱ្យគ្រប់គ្រងលំហូរបញ្ជាបានកាន់តែប្រសើរ។ លំហូរការងារក៏អនុញ្ញាតឱ្យមាន **ការរៀបចំ Agent ច្រើន** និង **ការរក្សាទុកចំណុចត្រួតពិនិត្យ** ដើម្បីរក្សាទុកស្ថានភាពលំហូរការងារផងដែរ។

សមាសធាតុស្នូលនៃលំហូរការងារមាន៖

**Executor**

Executor ទទួលសារបញ្ចូល អនុវត្តកិច្ចការដែលបានកំណត់ឱ្យ ហើយបន្ទាប់មកបង្កើតសារលទ្ធផល។ វាជួយឱ្យលំហូរការងារបន្តឆ្ពោះទៅការបំពេញកិច្ចការធំទាំងមូល។ Executor អាចជា AI agent ឬតក្កវិជ្ជាផ្ទាល់ខ្លួន។

**គែម**

គែមត្រូវបានប្រើដើម្បីកំណត់លំហូរសារនៅក្នុងលំហូរការងារ។ វាអាចជា៖

*គែមផ្ទាល់* - ការតភ្ជាប់សាមញ្ញពីមួយទៅមួយរវាង executor៖

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*គែមតាមលក្ខខណ្ឌ* - ត្រូវបានធ្វើឱ្យសកម្មនៅពេលបំពេញលក្ខខណ្ឌជាក់លាក់។ ឧទាហរណ៍ នៅពេលបន្ទប់សណ្ឋាគារមិនមានទំនេរ executor អាចណែនាំជម្រើសផ្សេងទៀត។

*គែម Switch-case* - បញ្ជូនសារទៅកាន់ executor ផ្សេងៗ ដោយផ្អែកលើលក្ខខណ្ឌដែលបានកំណត់។ ឧទាហរណ៍ ប្រសិនបើអតិថិជនធ្វើដំណើរមានសិទ្ធិអាទិភាព កិច្ចការរបស់ពួកគេនឹងត្រូវដោះស្រាយតាមលំហូរការងារផ្សេងទៀត។

*គែម Fan-out* - ផ្ញើសារមួយទៅកាន់គោលដៅច្រើន។

*គែម Fan-in* - ប្រមូលសារច្រើនពី executor ផ្សេងៗ ហើយផ្ញើទៅកាន់គោលដៅតែមួយ។

**ព្រឹត្តិការណ៍**

ដើម្បីផ្តល់លទ្ធភាពសង្កេតលើលំហូរការងារបានកាន់តែប្រសើរ MAF ផ្តល់ព្រឹត្តិការណ៍ដែលមានស្រាប់សម្រាប់ការប្រតិបត្តិ រួមមាន៖

- `WorkflowStartedEvent`  - ការប្រតិបត្តិលំហូរការងារចាប់ផ្តើម
- `WorkflowOutputEvent` - លំហូរការងារបង្កើតលទ្ធផល
- `WorkflowErrorEvent` - លំហូរការងារជួបប្រទះកំហុស
- `ExecutorInvokeEvent`  - Executor ចាប់ផ្តើមដំណើរការ
- `ExecutorCompleteEvent`  - Executor បញ្ចប់ការដំណើរការ
- `RequestInfoEvent` - សំណើត្រូវបានផ្ញើ

## លំនាំ MAF កម្រិតខ្ពស់

ផ្នែកខាងលើបានគ្របដណ្តប់លើគោលគំនិតសំខាន់ៗរបស់ Microsoft Agent Framework។ នៅពេលអ្នកបង្កើត agent ដែលស្មុគស្មាញជាងមុន នេះគឺជាលំនាំកម្រិតខ្ពស់មួយចំនួនដែលគួរពិចារណា៖

- **ការផ្សំ Middleware**៖ ភ្ជាប់កម្មវិធីដោះស្រាយ middleware ច្រើន (ការកត់ត្រា ការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ ការកំណត់អត្រា) ដោយប្រើ function middleware និង chat middleware ដើម្បីគ្រប់គ្រងឥរិយាបថរបស់ agent យ៉ាងលម្អិត។
- **ការរក្សាទុកចំណុចត្រួតពិនិត្យលំហូរការងារ**៖ ប្រើព្រឹត្តិការណ៍លំហូរការងារ និង serialization ដើម្បីរក្សាទុក និងបន្តដំណើរការ agent ដែលដំណើរការយូរ។
- **ការជ្រើសរើសឧបករណ៍ថាមវន្ត**៖ ផ្សំ RAG លើការពិពណ៌នាឧបករណ៍ជាមួយការចុះឈ្មោះឧបករណ៍របស់ MAF ដើម្បីបង្ហាញតែឧបករណ៍ដែលពាក់ព័ន្ធនឹងសំណួរនីមួយៗ។
- **ការប្រគល់ការងាររវាង Agent ច្រើន**៖ ប្រើគែមលំហូរការងារ និងការបញ្ជូនតាមលក្ខខណ្ឌ ដើម្បីរៀបចំការប្រគល់ការងាររវាង agent ឯកទេស។

## ការបង្ហោះ Agent LangChain / LangGraph នៅលើ Microsoft Foundry

Microsoft Agent Framework **អាចធ្វើអន្តរប្រតិបត្តិការជាមួយ framework ផ្សេងៗបាន** — អ្នកមិនត្រូវបានកំណត់ត្រឹមតែ agent ដែលសរសេរដោយប្រើ MAF នោះទេ។ ប្រសិនបើអ្នកមាន agent ដែលបានបង្កើតដោយប្រើ **LangChain** ឬ **LangGraph** រួចហើយ អ្នកអាចដំណើរការវាជា **agent ដែលបានបង្ហោះលើ Microsoft Foundry** ដើម្បីឱ្យ Foundry គ្រប់គ្រង runtime, session, ការពង្រីកទំហំ, អត្តសញ្ញាណ និង protocol endpoint ជំនួសអ្នក ខណៈតក្កវិជ្ជា agent របស់អ្នកនៅតែស្ថិតក្នុង LangGraph។

វាធ្វើឡើងដោយប្រើកញ្ចប់ `langchain_azure_ai.agents.hosting` ដែលបង្ហាញក្រាហ្វ LangGraph ដែលបានចងក្រង តាមរយៈពិធីការដូចគ្នាដែល agent ដែលបានបង្ហោះលើ Foundry ប្រើ។

**1. ដំឡើង hosting extra៖**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

`hosting` extra ដំឡើងបណ្ណាល័យពិធីការ Foundry៖ `azure-ai-agentserver-responses` (endpoint `/responses` ដែលឆបគ្នាជាមួយ OpenAI) និង `azure-ai-agentserver-invocations` (endpoint `/invocations` ទូទៅ)។

**2. ជ្រើសរើសពិធីការបង្ហោះ៖**

| ពិធីការ | ថ្នាក់ Host | Endpoint | ប្រើនៅពេល |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | អ្នកចង់បានការជជែកដែលឆបគ្នាជាមួយ OpenAI ការផ្សាយទិន្នន័យជាបន្តបន្ទាប់ ប្រវត្តិការឆ្លើយតប និងការតភ្ជាប់សន្ទនា — ជាជម្រើសលំនាំដើមដែលណែនាំសម្រាប់ agent សន្ទនា។ |
| **Invocations** | `InvocationsHostServer` | `/invocations` | អ្នកត្រូវការទម្រង់ JSON ផ្ទាល់ខ្លួន endpoint បែប webhook ឬដំណើរការដែលមិនមែនជាការសន្ទនា។ |

ដោយសារ **Responses API គឺជា API ចម្បងសម្រាប់ការអភិវឌ្ឍបែប agent នៅក្នុង Foundry** សូមចាប់ផ្តើមដោយប្រើ `ResponsesHostServer` សម្រាប់ agent ភាគច្រើន។

**3. កំណត់អថេរបរិស្ថាន** (`az login` ជាមុន ដើម្បីឱ្យ `DefaultAzureCredential` អាចផ្ទៀងផ្ទាត់អត្តសញ្ញាណបាន)៖

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

នៅពេល agent ដំណើរការជា agent ដែលបានបង្ហោះក្នុង Foundry នៅពេលក្រោយ វេទិកានឹងបញ្ចូល `FOUNDRY_PROJECT_ENDPOINT` ដោយស្វ័យប្រវត្តិ។

**4. បង្ហាញ LangGraph agent តាមរយៈពិធីការ Responses៖**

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

ដំណើរការវាក្នុងមូលដ្ឋានដោយប្រើ `python main.py` បន្ទាប់មកផ្ញើសំណើ Responses ទៅកាន់ `http://localhost:8088/responses`។

**ឥរិយាបថសំខាន់ៗ៖**

- **ការសន្ទនា**៖ Client បន្តការសន្ទនាដោយបញ្ជូន `previous_response_id` ឬ ID `conversation`។ ប្រសិនបើក្រាហ្វរបស់អ្នកត្រូវបានចងក្រងដោយប្រើ LangGraph checkpointer នោះ Foundry ភ្ជាប់ស្ថានភាពសន្ទនាទៅនឹង checkpoint (ប្រើ checkpointer ដែលមានភាពធន់ក្នុងផលិតកម្ម; `MemorySaver` គឺសមស្របសម្រាប់ការសាកល្បងក្នុងមូលដ្ឋាន)។
- **មនុស្សចូលរួមក្នុងដំណើរការ**៖ ប្រសិនបើក្រាហ្វរបស់អ្នកប្រើ LangGraph `interrupt()` នោះ `ResponsesHostServer` បង្ហាញការផ្អាកដែលកំពុងរង់ចាំជាធាតុ Responses `function_call` / `mcp_approval_request` ហើយ client បន្តដោយប្រើ `function_call_output` / `mcp_approval_response` ដែលត្រូវគ្នា។
- **ដាក់ពង្រាយទៅ Foundry**៖ ឧទាហរណ៍ `ResponsesHostServer` ក្នុងមូលដ្ឋាននេះ មិនមែនជាគំរូសម្រាប់ដាក់ពង្រាយលើ Foundry ដោយខ្លួនវាទេ។ សម្រាប់ការដាក់ពង្រាយពិតប្រាកដ សូមអនុវត្តតាម [មគ្គុទ្ទេសក៍ចាប់ផ្តើមរហ័សសម្រាប់ agent ដែលបានបង្ហោះ](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent) បច្ចុប្បន្ន ជ្រើសរើសផ្លូវ LangChain/LangGraph ហើយប្រើ [គំរូ agent ដែលបានបង្ហោះលើ Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) ដែលត្រូវបានថែទាំ។ ការដាក់ពង្រាយតម្រូវឱ្យមានតួនាទី **Foundry Project Manager** និងតម្រូវការជាមុនបន្ថែមសម្រាប់គម្រោង។ សូមពិនិត្យគំរូមុនពេលផ្តល់ធនធាន។

កំណែដែលអាចដំណើរការក្នុងមូលដ្ឋាននៃឧទាហរណ៍នេះមាននៅក្នុង [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py)។ សម្រាប់ការណែនាំពេញលេញអំពីការបង្ហោះ LangGraph រួមទាំងពិធីការ Invocations ស្គីម៉ាសំណើផ្ទាល់ខ្លួន និងការដោះស្រាយបញ្ហា សូមមើល [បង្ហោះភ្នាក់ងារ LangGraph ជាភ្នាក់ងារដែលបង្ហោះលើ Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents)។

## គំរូកូដ

គំរូកូដសម្រាប់ Microsoft Agent Framework អាចរកឃើញនៅក្នុងឃ្លាំងនេះ ក្រោមឯកសារ `xx-python-agent-framework` និង `xx-dotnet-agent-framework`។

## មានសំណួរបន្ថែមអំពី Microsoft Agent Framework ដែរឬទេ?

ចូលរួមជាមួយ [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ដើម្បីជួបអ្នកសិក្សាផ្សេងទៀត ចូលរួមម៉ោងពិគ្រោះ និងទទួលបានចម្លើយចំពោះសំណួររបស់អ្នកអំពី AI Agents។
## មេរៀនមុន

[អង្គចងចាំសម្រាប់ AI Agents](../13-agent-memory/README.md)

## មេរៀនបន្ទាប់

[ការបង្កើតភ្នាក់ងារប្រើប្រាស់កុំព្យូទ័រ (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->