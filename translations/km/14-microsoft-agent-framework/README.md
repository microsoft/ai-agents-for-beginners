# ការស្វែងយល់អំពី Microsoft Agent Framework

![Agent Framework](../../../translated_images/km/lesson-14-thumbnail.90df0065b9d234ee.webp)

### ការណែនាំ

មេរៀននេះនឹងគ្របដណ្តប់៖

- ការយល់ដឹងអំពី Microsoft Agent Framework: លក្ខណៈពិសេស និងតម្លៃ  
- ការស្វែងរកគំនិតសំខាន់ៗនៃ Microsoft Agent Framework
- ល្បាប់ MAF ជាន់ខ្ពស់: ស្វ័យប្រវត្តិកម្ម, Middleware, និង ការចងចាំ

## គោលបំណងការសិក្សា

បន្ទាប់ពីបញ្ចប់មេរៀននេះ អ្នកនឹងដឹងពីរបៀប៖

- កសាងនាវិក AI ដែលមានស្រាប់សម្រាប់ផលិតកម្មដោយប្រើ Microsoft Agent Framework
- អនុវត្តលក្ខណៈសំខាន់ៗនៃ Microsoft Agent Framework សម្រាប់ករណីប្រើប្រាស់ Agentic របស់អ្នក
- ប្រើល្បាប់ជាន់ខ្ពស់រួមមានស្វ័យប្រវត្តិកម្ម, middleware, និងការសង្កេតគ្រប់គ្រាន់

## សំណុំឧទាហរណ៍កូដ

សំណុំឧទាហរណ៍កូដសម្រាប់ [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) អាចរកឃើញក្នុងឃ្លាំងនេះនៅក្រោមឯកសារ `xx-python-agent-framework` និង `xx-dotnet-agent-framework`។

## ការយល់ដឹងអំពី Microsoft Agent Framework

![Framework Intro](../../../translated_images/km/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) គឺជាគ្រោងការសមាហរណៈរបស់ Microsoft សម្រាប់កសាងនាវិក AI។ វាបណ្តាលឲ្យមានភាពបត់បែនក្នុងការដោះស្រាយករណីប្រើប្រាស់ agentic ផ្សេងៗដែលមើលឃើញបានទាំងក្នុងផលិតកម្មនិងបរិយាកាសស្រាវជ្រាវ រួមមាន៖

- **ការគ្រប់គ្រងនាវិកជាលំដាប់** នៅក្នុងស្ថានការណ៍ដែលត្រូវការស្វ័យប្រវត្តិកម្មជាជំហ៊ានៗ។
- **ការគ្រប់គ្រងមានសម័យកាលជំរុញ** នៅក្នុងស្ថានការណ៍ដែលនាវិកត្រូវបានបញ្ចប់ភារកិច្ចនៅពេលដដែល។
- **ការគ្រប់គ្រងការសន្ទនាក្រុម** នៅក្នុងស្ថានការណ៍ដែលនាវិកអាចសហការគ្នាដើម្បីបំពេញភារកិច្ចមួយ។
- **ការគ្រប់គ្រងម្តងទៀត** នៅក្នុងស្ថានការណ៍ដែលនាវិកផ្ញើភារកិច្ចទៅឲ្យគ្នាបន្ទាប់ពីបានបញ្ចប់ផ្នែករង។
- **ការគ្រប់គ្រងតាមម៉ាញេទិច** នៅក្នុងស្ថានការណ៍ដែលនាវិកអ្នកគ្រប់គ្រងបង្កើត និងកែប្រែបញ្ជីភារកិច្ច ហើយដំណើរការការសម្របសម្រួលនាវិករងដើម្បីបញ្ចប់ភារកិច្ច។

ដើម្បីដឹកជញ្ជូននាវិក AI ក្នុងផលិតកម្ម MAF ត្រូវបានបញ្ចូលលក្ខណៈពិសេសសម្រាប់៖

- **ការសង្កេតគ្រប់គ្រាន់** តាមរយៈការប្រើ OpenTelemetry ដែលពិចារណារបស់នាវិក AI រាល់សកម្មភាពរួមទាំងការហៅឧបករណ៍ ជំហានខណៈអ្នក​ដឹកនាំ បន្សំក្នុងបរិវេណនៃចរន្តហេតុផល និងការគ្រប់គ្រងកំណត់ត្រាតាម Microsoft Foundry dashboards។
- **សុវត្ថិភាព** ដោយការតាំងចិត្តនាវិកនៅលើ Microsoft Foundry ដែលរួមបញ្ចូលការគ្រប់គ្រងសុវត្ថិភាពដូចជា ការចូលប្រើតាមតួនាទី ការគ្រប់គ្រងទិន្នន័យឯកជន និងសុវត្ថិភាពមាតិកាដែលបានបញ្ចូលពីមុន។
- **ភាពធន់ខ្លាំង** ក្នុងនាមជាសូត្រនាវិក និង ស្វ័យប្រវត្តិកម្មអាចផ្អាក់ ធ្វើបន្ត និងស្ដារឡើងវិញពីកំហុស ដែលជួយអោយដំណើរការរយៈពេលវែង។
- **ការគ្រប់គ្រង** ដូចជាការខ្វល់ទុកចិត្តកម្មវិធីដែលមនុស្សចូលរួមនៅជុំវិញដែលភារកិច្ចត្រូវបានបញ្ចាក់ថាតម្រូវឲ្យមានការអនុម័តពីមនុស្ស។

Microsoft Agent Framework ក៏ផ្តោតលើការអាចប្រើប្រាស់រួមគ្នាតាមរយៈ៖

- **ការជ្រាបជ្រែកគ្នានៅពពក** - នាវិកអាចរត់នៅក្នុង containers, នៅលើ prem និងឆ្លងកាត់ជាច្រើនពពកផ្សេងៗ។
- **មិនពឹងផ្អែកលើអ្នកផ្គត់ផ្គង់** - នាវិកអាចត្រូវបានបង្កើតតាម SDK ដែលអ្នកចូលចិត្តរួមមាន Azure OpenAI និង OpenAI
- **ការវាយបញ្ចូលស្តង់ដារបើក** - នាវិកអាចប្រើពិធីការដូចជា Agent-to-Agent(A2A) និង Model Context Protocol (MCP) ដើម្បីស្វែងរក និងប្រើប្រាស់នាវិក និងឧបករណ៍ផ្សេងៗ។
- **ផ្ល្គីន និង តំណភាគខាងក្រោយ** - តំណភាគអាចត្រូវបានធ្វើជាមួយនឹងសេវាកម្មទិន្នន័យ និងចងចាំដូចជា Microsoft Fabric, SharePoint, Pinecone និង Qdrant។

តោះមកមើលរបៀបដែលលក្ខណៈទាំងនេះត្រូវបានអនុវត្តទៅលើគំនិតសំខាន់ៗមួយចំនួននៃ Microsoft Agent Framework។

រត់កូដ Microsoft Agent Framework របស់អ្នកនៅក្នុងតំបន់មួយក្រោមលីកាព្យ locally, បញ្ចូនវាទៅ Microsoft Foundry ជាពាក្យ ដែលតំណាងឲ្យនាវិក hosted, ឬភ្ជាប់វានឹងនាវិកបញ្ជី Foundry prompt agent។ ការប្រើនាវិកបញ្ជី prompt agent មានន័យថា Foundry ត្រូវរត់ការគ្រប់គ្រងនាវិកនោះ; ការបញ្ចូននាវិក hosted មានន័យថា កូដរបស់អ្នកគ្រប់គ្រងការគ្រប់គ្រង ខណៈ Foundry គ្រប់គ្រងការតាំងតាំង។ ពិនិត្យមើល [ប្រភេទនាវិក Microsoft ក្នុងមើលឃើញលឿននៅ Lesson 02](../../../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) ដើម្បីបែងចែកជម្រើស framework ពីជម្រើស runtime និង hosting របស់អ្នក។

## គំនិតសំខាន់ៗនៃ Microsoft Agent Framework

### នាវិក

![Agent Framework](../../../translated_images/km/agent-components.410a06daf87b4fef.webp)

**ការបង្កើតនាវិក**

ការបង្កើតនាវិកត្រូវបានធ្វើឡើងដោយកំណត់សេវាកម្មពន្យល់ (LLM Provider), 
ការណែនាំមួយសម្រាប់នាវិក AI តាមដាន ហើយអាចបង្កើត `name` មួយបាន។ 
តំឡើងការគាំទ្រមេរៀន និងកំណត់គម្រោង Microsoft Foundry របស់អ្នក 
ដោយប្រើមគ្គុទេសក៍ [ការតំឡើងមេរៀន](../00-course-setup/README.md) មុនពេលរត់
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

សម្រាប់ចំណុចចុងបម្លែង Azure OpenAI ដាច់ដោយឡែក សូមមើល [Lesson 2 Azure OpenAI sample](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb)។
ប្រសិនបើអ្នកក៏ប្រើ OpenAI ផងដែរ សូមកំណត់ `OPENAI_API_KEY` ក្នុងបរិច្ឆេទរបស់អ្នក។ `OpenAIChatClient`
ប្រើ API Responses ហើយ `OpenAIChatCompletionClient` ប្រើ API Chat Completions។

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

សម្រាប់ចំណុចចុងបម្លែង Chat Completions ដែលត្រូវបានគាំទ្រី OpenAI ជាក់ស្តែង សូមបញ្ជាក់ URL មូលដ្ឋាន និងម៉ូឌែលរបស់វា។
ឧទាហរណ៍ [MiniMax](https://platform.minimaxi.com/) នេះក៏ត្រូវការផងដែរ `MINIMAX_API_KEY`។

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

សម្រាប់ភ្នាក់ងារឆ្ងាយប្រើប្រព័ន្ធ A2A សូមមើល [Lesson 11 A2A sample](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb)។

**ការប្រតិបត្តិភ្នាក់ងារ**

ប្រើ `agent.run()` សម្រាប់ចម្លើយពេញលេញ។ ដើម្បីទទួលបានការអាប់ដេតពេលវេលាដូចដែលវាពេញលេញ,
អ្នកត្រូវធ្វើការបង្វិលលើ `agent.run(..., stream=True)`។

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

ការប្រតិបត្ដិភ្នាក់ងារ អាចមានជម្រើសសម្រាប់ប្ដូរពម្រងខ្លួនដូចជា `max_tokens` ដែលប្រើដោយភ្នាក់ងារ, `tools` ដែលភ្នាក់ងារនោះអាចហៅបាន, និងសូម្បីតែ `model` ឯង ដែលប្រើសម្រាប់ភ្នាក់ងារ។

នេះមានប្រយោជន៍ក្នុងករណីដែលត្រូវការម៉ូឌែលឬឧបករណ៍ជាក់លាក់សម្រាប់បញ្ចប់ភារកិច្ចរបស់អ្នកប្រើប្រាស់។

**ឧបករណ៍**

ឧបករណ៍អាចត្រូវបានអភិបាលទាំងពេលកំណត់ភ្នាក់ងារ:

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

ហើយផងដែរ ពេលកំពុងដំណើរការភ្នាក់ងារ:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**សម័យភ្នាក់ងារ**

ប្រើ `agent.create_session()` ហើយបញ្ជូនសម័យដូចគ្នាទៅការប្រតិបត្តិគ្រប់ក្នុងដំណើរការដើម្បីរក្សា
អវិជ្ជមាននៃការសន្ទនារវាងដំណើរការជារៀងរាល់ពេល។ ការប្រតិបត្តិមិនមានសម័យមួយមិនចែករំលែកបរិបទ
ជាមួយដំណើរការជាថ្មីក្រោយមក។

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

អ្នកអាចធ្វើការserialize សម័យដើម្បីរក្សាទុកសម្រាប់ប្រើប្រាស់បន្ថែមបាន:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**មធ្យោបាយភ្នាក់ងារ**

ភ្នាក់ងារបានជួបប្រទៈជាមួយឧបករណ៍ និង LLMs ដើម្បីបញ្ចប់ភារកិច្ចរបស់អ្នកប្រើ។ ក្នុងស្ថានការណ៍ខ្លះ យើងចង់អនុវត្ត ឬតាមដាននៅរវាងបរិវេណទាំងនេះ។ មធ្យោបាយភ្នាក់ងារអនុញ្ញាតឱ្យយើងធ្វើដូច្នោះបានតាមរយៈ៖

*មធ្យោបាយមុខងារ*

មធ្យោបាយនេះអនុញ្ញាតឱ្យយើងអនុវត្តសកម្មភាពនៅពីរវាងភ្នាក់ងារ និងមុខងារ / ឧបករណ៍ដែលវានឹងហៅ។ ឧទាហរណ៍នៅពេលអ្នកចង់ធ្វើការចំណាំលើការហៅមុខងារ។

នៅក្នុងកូដខាងក្រោម `next` កំណត់ថាត្រូវហៅមធ្យោបាយបន្ទាប់ឬមុខងារពិតប្រាកដ។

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

*មធ្យោបាយជជែក*

មធ្យោបាយនេះអនុញ្ញាតឱ្យយើងអនុវត្ត ឬចំណាំសកម្មភាពនៅពេលដែលភ្នាក់ងារ និងការស្នើសុំរវាង LLM។

វាផ្ទុកព័ត៌មានសំខាន់ដូចជា `messages` ដែលត្រូវបានផ្ញើទៅសេវា AI។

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

**ការចងចាំភ្នាក់ងារ**

ដូចដែលបានរាយការណ៍នៅក្នុងមេរៀន `Agentic Memory`, ការចងចាំជាអង្គធាតុសំខាន់សម្រាប់អនុញ្ញាតឱ្យភ្នាក់ងារធ្វើការជាមួយបរិបទខុសគ្នា។ MAF មានការផ្តល់ជូនមុខងារចងចាំជាច្រើនប្រភេទៈ

*ការផ្ទុកក្នុងចងចាំក្នុង*

នេះគឺជាចងចាំដែលបានរក្សាទុកក្នុងសម័យនៅពេលរត់កម្មវិធី។

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*សារៈចងចាំតទៅតាម*

ការចងចាំនេះប្រើនៅពេលរក្សាប្រវត្តិសន្ទនា​ក្នុងការឆ្លើយតបរវាងសម័យផ្សេងៗ។ វាត្រូវបានកំណត់ដោយ​ដោយ​ប្រើ `chat_message_store_factory` ៖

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

*ការចងចាំឌីណាមិច*

ការចងចាំនេះត្រូវបានបន្ថែមចូលក្នុងបរិបទមុនពេលភ្នាក់ងាររត់។ ចងចាំទាំងនេះអាចរក្សាទុកក្នុងសេវាកម្មខាងក្រៅដូចជា mem0 ៖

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

**ការត្រួតពិនិត្យភ្នាក់ងារ**

ការត្រួតពិនិត្យមានសារៈសំខាន់សម្រាប់ការបង្កើតប្រព័ន្ធភ្នាក់ងារដែលទុកចិត្តបាន និងងាយស្រួលថែរក្សា។ MAF បញ្ចូលជាមួយ OpenTelemetry ដើម្បីផ្តល់ការតាមដាន និងម៉ែត្រសម្រាប់ការត្រួតពិនិត្យប្រសើរឡើង។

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

### យុទ្ធសាស្រ្តការងារ

MAF ផ្តល់នូវយុទ្ធសាស្រ្តការងារដែលជាជំហានដែលបានកំណត់ជាមុនសម្រាប់បញ្ចប់ភារកិច្ច ហើយបញ្ចូលភ្នាក់ងារ AI ជា​គ្រឿងផ្សំ​ក្នុងជំហានទាំងនោះ។

យុទ្ធសាស្រ្តការងារបង្កើតពីគ្រឿងផ្សំខុសៗគ្នាដែលអនុញ្ញាតឱ្យមានការគ្រប់គ្រងស្ទើរមានប្រសិទ្ធភាព។ យុទ្ធសាស្រ្តការងារជួយអនុញ្ញាតឱ្យមាន **ការរៀបចំភ្នាក់ងារច្រើន** និង **ការសន្សំបន្ទុកចំណុចត្រួតពិនិត្យ** សម្រាប់រក្សាស្ថានភាពយុទ្ធសាស្រ្តការងារ។

គ្រឿងផ្សំមូលដ្ឋាននៃយុទ្ធសាស្រ្តការងារមាន៖

**អ្នកអនុវត្ត**

អ្នកអនុវត្តទទួលសារបញ្ចូល ធ្វើភារកិច្ចដែលបានផ្ដល់ ហើយបង្កើតសារបញ្ចូល។ នេះធ្វើឱ្យយុទ្ធសាស្រ្តការងាររីកចម្រើនទៅទិសមុខបញ្ចប់ភារកិច្ចធំទូលាយ។ អ្នកអនុវត្តអាចជាភ្នាក់ងារ AI ឬត្រឹមត្រូវដោយប្លុករបស់អ្នក។

**គំនូសអង្កត់ផ្ចិត**

គំនូសអង្កត់ផ្ចិតត្រូវបានប្រើសម្រាប់កំណត់ហេតុបញ្ចូលសារនៅក្នុងយុទ្ធសាស្រ្តការងារ។ ដូចជា៖

*គំនូសអង្កត់ផ្ចិតផ្ទាល់* - ការតភ្ជាប់មួយ-ទៅ-មួយសាមញ្ញរវាងអ្នកអនុវត្ត៖

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*គំនូសអង្កត់ផ្ចិតលើសទំហំ* - ត្រូវបានផ្គូផ្គងបន្ទាប់ពីលក្ខខណ្ឌជាក់លាក់ត្រូវបានបំពេញ។ ឧទាហរណ៍ ប្រសិនបើបន្ទប់សណ្ឋាគារមិនមាននៅ, អ្នកអនុវត្តអាចណែនាំជម្រើសផ្សេងៗ។

*គំនូសអង្កត់ផ្ចិតប្តូរដំណើរ* - ផ្ញើសារទៅអ្នកអនុវត្តផ្សេងៗមួយឡាមក្នុងលក្ខខណ្ឌដែលបានកំណត់។ ឧទាហរណ៍ ប្រសិនបើអតិថិជនទេសចរមានសិទិ្ធចូលដំណើរការប្រកួតប្រជែង ហើយភារកិច្ចរបស់ពួកគេនឹងត្រូវគ្រប់គ្រងតាមយុទ្ធសាស្រ្តការងារផ្សេងទៀត។

*គំនូសអង្កត់ផ្ចិតផ្សា* - ផ្ញើសារមួយទៅគោលដៅជាច្រើន។

*គំនូសអង្កត់ផ្ចិតមក* - ប្រមូលសារជាច្រើនពីអ្នកអនុវត្តខុសៗគ្នា ហើយផ្ញើទៅគោលដៅមួយ។

**ព្រឹត្តិការណ៍**

ដើម្បីផ្តល់ភាពងាយស្រួលក្នុងការត្រួតពិនិត្យយុទ្ធសាស្រ្តការងារ MAF ផ្តល់ក្ដារព្រឹត្តិការណ៍កំណត់ទុកសម្រាប់ការអនុវត្ត រួមមាន៖

- `WorkflowStartedEvent`  - ការអនុវត្តយុទ្ធសាស្រ្តការងារចាប់ផ្តើម
- `WorkflowOutputEvent` - យុទ្ធសាស្រ្តការងារបង្កើតផលប័ត្រ
- `WorkflowErrorEvent` - យុទ្ធសាស្រ្តការងារប្រឈមមុខកំហុស
- `ExecutorInvokeEvent`  - អ្នកអនុវត្តចាប់ផ្តើមដំណើរការ
- `ExecutorCompleteEvent`  - អ្នកអនុវត្តបញ្ចប់ដំណើរការ
- `RequestInfoEvent` - មានសំណើរត្រូវបានបញ្ចេញ

## រូបមន្ត MAF របស់ជាន់ខ្ពស់

ប្រធានបទខាងលើគ្របដណ្ដប់ពីយល់ដឹងសំខាន់នៃ Microsoft Agent Framework។ នៅពេលអ្នកបង្កើតភ្នាក់ងារច្រើនរាងកាយជាងមុន សូមពិចារណារូបមន្តជាន់ខ្ពស់ទាំងនេះ៖

- **ការរួមបញ្ចូល Middleware**: ចងខ្សែដៃអ្នកចម្អិនមធ្យោបាយផ្សេងៗ (logging, auth, rate-limiting) ដោយប្រើមធ្យោបាយមុខងារ និងមធ្យោបាយជជែកសម្រាប់គ្រប់គ្រងលំអិតលើឥរិយាបថភ្នាក់ងារ។
- **ការសន្សំ Checkpointing ក្នុង Workflow**: ប្រើព្រឹត្តិការណ៍ និងការតភ្ជាប់ស៊េរីលីអីសេសុនពីយុទ្ធសាស្រ្តការងារសម្រាប់រក្សា និងបន្តដំណើរការ​ភ្នាក់ងារដែលដំណើរការយូរយល់។
- **ជ្រើសរើសឧបករណ៍ឌីណាមិច**: បង្កើត RAG លើពិពណ៌នាឧបករណ៍ជាមួយការចុះឈ្មោះឧបករណ៍របស់ MAF សម្រាប់បង្ហាញតែឧបករណ៍ដែលពាក់ព័ន្ធប៉ុណ្ណោះក្នុងនិន្នាការ។
- **ការផ្ទេរភ្នាក់ងារច្រើនជួរ**: ប្រើគំនូសអង្កត់ផ្ចិតក្នុងយុទ្ធសាស្រ្តការងារ និងការបណ្តេញតាមលក្ខខណ្ឌសម្រាប់រៀបចំការផ្ទេរវាងភ្នាក់ងារជាចំណុចជំនាញ។

## ធ្វើ​ការ​ចូលរួម​ផ្ទុក LangChain / LangGraph Agents នៅលើ Microsoft Foundry

Microsoft Agent Framework គឺ **អាចប្រើរួមនឹងមូលដ្ឋានផ្សេងៗបាន** — អ្នកមិនត្រូវបានដាក់កំណត់ត្រឹមភ្នាក់ងារដែលចុះសរសេរជាមួយ MAF តែប៉ុណ្ណោះទេ។ ប្រសិនបើអ្នកមានភ្នាក់ងារដែលបានសម្អាតជាមួយ **LangChain** ឬ **LangGraph** អ្នកអាចដំណើរការវាជាភ្នាក់ងារដែលចតនៅលើ **Microsoft Foundry** ដើម្បីឲ្យ Foundry គ្រប់គ្រង runtime, សម័យ, ការពង្រីក, សម្គាល់អត្តសញ្ញាណ និងចំណុចបត់គន្លងដោយស្វ័យប្រវត្តិ ខណៈដែលហ lógica ភ្នាក់ងាររបស់អ្នកនៅក្នុង LangGraph។

នេះធ្វើបានដោយកញ្ចប់ `langchain_azure_ai.agents.hosting` ដែលបង្ហាញឱ្យឃើញខ្សែ LangGraph បញ្ជាក់រួចជាស្រេចលើប្រព័ន្ធដែលភ្នាក់ងារចតនៅផ្ទះប្រើ។

**1. ដំឡើង extra ផ្នែកនៃការផ្ទុក៖**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Extra `hosting` នេះដំឡើងបណ្ណាល័យប្រព័ន្ធ Foundry: `azure-ai-agentserver-responses` (ចំណុចបត់គន្លង `/responses` ដែលគាំទ្រដោយ OpenAI) និង `azure-ai-agentserver-invocations` (ចំណុចបត់គន្លង `/invocations` ទូទៅ)។

**2. ជ្រើសប្រព័ន្ធផ្ទុក៖**

| ប្រព័ន្ធ | ថ្នាក់ម៉ាស៊ីនម៉ាស៊ីន | ចំណុចបត់គន្លង | ប្រើនៅពេល |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | អ្នកចង់បានជជែកដែលសមរម្យនឹង OpenAI, ផ្ទុកបន្ត, ប្រវត្តិការឆ្លើយតប, និងពិធីការសន្ទនា — ជាជម្រើសផ្តល់អនុសាសន៍សម្រាប់ភ្នាក់ងារជជែក។ |
| **Invocations** | `InvocationsHostServer` | `/invocations` | អ្នកត្រូវការរូបរាង JSON ផ្ទាល់ខ្លួន, ចំណុចបត់គន្លងស្ទីល webhook, ឬការកំណត់មិនមែនជាជជែក។ |

ព្រោះ **Responses API គឺជាប្រព័ន្ធ API សំខាន់សម្រាប់ការអភិវឌ្ឍនៅ Foundry សម្រាប់ភ្នាក់ងារស្ទីល agent**, ចាប់ផ្តើមជាមួយ `ResponsesHostServer` សម្រាប់ភ្នាក់ងារច្រើន។

**3. កំណត់អថេរបរិយាកាស** (`az login` ជាដំបូងដើម្បីឱ្យ `DefaultAzureCredential` អាចផ្ទៀងផ្ទាត់អត្តសញ្ញាណបាន):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

នៅពេលដែលភ្នាក់ងាររត់ជាភ្នាក់ងារចតនៅ Foundry កម្មវិធីនាំចូល `FOUNDRY_PROJECT_ENDPOINT` ដោយស្វ័យប្រវត្តិ។

**4. បង្ហាញភ្នាក់ងារ LangGraph លើប្រព័ន្ធ Responses៖**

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

រត់វាទៅក្នុងតំបន់ក្រៅជាមួយ `python main.py`, បន្ទាប់មកផ្ញើសំណើ Responses ទៅ `http://localhost:8088/responses`។

**អាកប្បកិរិយាសំខាន់ៗ៖**

- **សន្ទនា**: អតិថិជនបន្តការសន្ទនា ដោយផ្ញើ `previous_response_id` ឬ ID `conversation`។ ប្រសិនបើក្រាហ្វរបស់អ្នកត្រូវបានសម្រួលជាមួយប្រព័ន្ធថតត្រួត LangGraph, Foundry នឹងចងស្ថានភាពសន្ទនាទៅកាន់ចំណុចត្រួតពិនិត្យ(ប្រើចំណុចត្រួតពិនិត្យដែលប្រសើរនៅផលិតកម្ម; `MemorySaver` គឺល្អសម្រាប់ការធ្វើតេស្តក្នុងតំបន់កាលពីមុន)។
- **មនុស្សក្នុងខ្សែ**: ប្រសិនបើក្រាហ្វរបស់អ្នកប្រើ LangGraph `interrupt()`, `ResponsesHostServer` បង្ហាញការបញ្ឈប់ដំបូងជាការស្នើសុំ Responses `function_call` / `mcp_approval_request` ហើយអតិថិជនបន្តជាមួយ `function_call_output` / `mcp_approval_response` ដែលតំណាងគ្នា។
- **បង្ហោះទៅ Foundry**: ប្រើ Azure Developer CLI — `azd ext install azure.ai.agents`, `azd ai agent init -m <manifest>`, `azd ai agent run` (មូលដ្ឋានមូល), បន្ទាប់មក `azd provision` និង `azd deploy`។ ការបង្ហោះភ្នាក់ងារចតទាមទារតួនាទី **Foundry Project Manager**។

កំណត់ជាកូដរត់នៃឧទាហរណ៍នេះមាននៅក្នុង [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py)។ សូមមើលការបង្រៀនពេញលេញ (ប្រព័ន្ធ Invocations, រូបរាងសំណើផ្ទាល់ខ្លួន និងការដោះស្រាយកំហុស) សម្រាប់ [Host LangGraph agents as Foundry hosted agents](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents)។

## ឧទាហរណ៍កូដ 

ឧទាហរណ៍កូដសម្រាប់ Microsoft Agent Framework អាចរកបាននៅក្នុងឃ្លាំងនេះក្រោមឯកសារ `xx-python-agent-framework` និង `xx-dotnet-agent-framework`។

## មានសំណួរបន្ថែមអំពី Microsoft Agent Framework ទេ?

ចូលរួម [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ដើម្បីជួបជាមួយអ្នករៀនផ្សេងទៀត ចូលរួមម៉ោងការិយាល័យ និងទទួលបានចំលើយសំណួរអំពី AI Agents របស់អ្នក។
## មេរៀនមុន

[អង្គចងចាំសម្រាប់ AI Agents](../13-agent-memory/README.md)

## មេរៀនបន្ទាប់

[ការបង្កើតអាជ្ញាធរប្រើកុំព្យូទ័រ (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->