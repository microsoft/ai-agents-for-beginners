# Microsoft Agent Framework ကို လေ့လာခြင်း

![Agent Framework](../../../translated_images/my/lesson-14-thumbnail.90df0065b9d234ee.webp)

### နိဒါန်း

ဤသင်ခန်းစာတွင် အောက်ပါတို့ကို လေ့လာပါမည်။

- Microsoft Agent Framework ကို နားလည်ခြင်း - အဓိကလုပ်ဆောင်ချက်များနှင့် တန်ဖိုး  
- Microsoft Agent Framework ၏ အဓိကသဘောတရားများကို လေ့လာခြင်း
- အဆင့်မြင့် MAF ပုံစံများ - Workflow၊ Middleware နှင့် Memory

## သင်ယူမှုရည်မှန်းချက်များ

ဤသင်ခန်းစာကို ပြီးမြောက်ပြီးနောက် အောက်ပါတို့ကို လုပ်ဆောင်နိုင်ပါမည်။

- Microsoft Agent Framework ကို အသုံးပြု၍ Production တွင် အသုံးပြုရန် အဆင်သင့်ဖြစ်သော AI Agent များကို တည်ဆောက်ခြင်း
- Microsoft Agent Framework ၏ အဓိကလုပ်ဆောင်ချက်များကို သင့် Agent အသုံးပြုမှုအခြေအနေများတွင် အသုံးချခြင်း
- Workflow၊ Middleware နှင့် စောင့်ကြည့်လေ့လာနိုင်မှုတို့အပါအဝင် အဆင့်မြင့်ပုံစံများကို အသုံးပြုခြင်း

## ကုဒ်နမူနာများ 

ဤ repository တွင် [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) အတွက် ကုဒ်နမူနာများကို `xx-python-agent-framework` နှင့် `xx-dotnet-agent-framework` ဖိုင်များတွင် တွေ့နိုင်ပါသည်။

## Microsoft Agent Framework ကို နားလည်ခြင်း

![Framework နိဒါန်း](../../../translated_images/my/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) သည် AI agent များ တည်ဆောက်ရန် Microsoft ၏ ပေါင်းစည်းထားသော framework ဖြစ်ပါသည်။ ၎င်းသည် production နှင့် သုတေသနပတ်ဝန်းကျင်များရှိ agent အသုံးပြုမှုအမျိုးမျိုးကို လိုက်လျောညီထွေ ဖြေရှင်းနိုင်ပြီး အောက်ပါတို့လည်း ပါဝင်ပါသည်။

- **အစဉ်လိုက် Agent ညှိနှိုင်းလုပ်ဆောင်မှု** ကို အဆင့်ဆင့်လုပ်ဆောင်သည့် workflow လိုအပ်သော အခြေအနေများတွင် အသုံးပြုသည်။
- **တစ်ပြိုင်နက် ညှိနှိုင်းလုပ်ဆောင်မှု** ကို agent များက အလုပ်များကို တစ်ချိန်တည်းတွင် ပြီးစီးရန် လိုအပ်သော အခြေအနေများတွင် အသုံးပြုသည်။
- **အုပ်စုလိုက် စကားပြော ညှိနှိုင်းလုပ်ဆောင်မှု** ကို agent များက အလုပ်တစ်ခုတည်းတွင် ပူးပေါင်းဆောင်ရွက်နိုင်သော အခြေအနေများတွင် အသုံးပြုသည်။
- **လွှဲပြောင်း ညှိနှိုင်းလုပ်ဆောင်မှု** ကို လုပ်ငန်းခွဲများ ပြီးစီးလာသည်နှင့်အမျှ agent များက အလုပ်ကို အချင်းချင်း လွှဲပြောင်းပေးသော အခြေအနေများတွင် အသုံးပြုသည်။
- **Magnetic ညှိနှိုင်းလုပ်ဆောင်မှု** ကို manager agent က အလုပ်စာရင်းတစ်ခု ဖန်တီးပြင်ဆင်ပြီး အလုပ်ပြီးစီးရန် subagent များကို ညှိနှိုင်းပေးသော အခြေအနေများတွင် အသုံးပြုသည်။

Production တွင် AI Agent များကို အသုံးချနိုင်ရန် MAF တွင် အောက်ပါလုပ်ဆောင်ချက်များလည်း ပါဝင်သည်။

- **စောင့်ကြည့်လေ့လာနိုင်မှု** ကို OpenTelemetry အသုံးပြု၍ ရရှိနိုင်ပြီး tool ခေါ်ယူမှု၊ ညှိနှိုင်းလုပ်ဆောင်မှုအဆင့်များ၊ ဆင်ခြင်စဉ်းစားမှု လမ်းကြောင်းများအပါအဝင် AI Agent ၏ လုပ်ဆောင်ချက်တိုင်းနှင့် စွမ်းဆောင်ရည်ကို Microsoft Foundry dashboard များမှ စောင့်ကြည့်နိုင်သည်။
- **လုံခြုံရေး** ကို အခန်းကဏ္ဍအလိုက် အသုံးပြုခွင့်၊ သီးသန့်ဒေတာ ကိုင်တွယ်မှုနှင့် ပါဝင်ပြီးသား အကြောင်းအရာလုံခြုံရေးကဲ့သို့သော ထိန်းချုပ်မှုများရှိသည့် Microsoft Foundry ပေါ်တွင် agent များကို တိုက်ရိုက် host လုပ်ခြင်းဖြင့် ရရှိနိုင်သည်။
- **တည်တံ့မှု** ရှိသောကြောင့် Agent thread နှင့် workflow များကို ခေတ္တရပ်ခြင်း၊ ပြန်စခြင်းနှင့် အမှားများမှ ပြန်လည်နာလန်ထူခြင်းတို့ ပြုလုပ်နိုင်ပြီး ကြာရှည်လုပ်ဆောင်ရသော လုပ်ငန်းစဉ်များကို ပံ့ပိုးပေးသည်။
- **ထိန်းချုပ်မှု** ကို လူ၏ အတည်ပြုချက်လိုအပ်ကြောင်း သတ်မှတ်ထားသော အလုပ်များပါဝင်သည့် လူပါဝင်ဆောင်ရွက်သော workflow များကို ပံ့ပိုးခြင်းဖြင့် ရရှိနိုင်သည်။

Microsoft Agent Framework သည် အောက်ပါနည်းလမ်းများဖြင့် အပြန်အလှန်လုပ်ဆောင်နိုင်မှုကိုလည်း အလေးထားသည်။

- **Cloud အမျိုးအစားနှင့် မသက်ဆိုင်ခြင်း** - Agent များကို container များ၊ မိမိပိုင်နေရာရှိ စနစ်များနှင့် cloud အမျိုးမျိုးတွင် လုပ်ဆောင်နိုင်သည်။
- **ဝန်ဆောင်မှုပေးသူနှင့် မသက်ဆိုင်ခြင်း** - Azure OpenAI နှင့် OpenAI အပါအဝင် သင်နှစ်သက်ရာ SDK ဖြင့် agent များကို ဖန်တီးနိုင်သည်။
- **ပွင့်လင်းစံနှုန်းများကို ပေါင်းစည်းခြင်း** - Agent များသည် Agent-to-Agent(A2A) နှင့် Model Context Protocol (MCP) ကဲ့သို့သော protocol များကို အသုံးပြု၍ အခြား agent နှင့် tool များကို ရှာဖွေအသုံးပြုနိုင်သည်။
- **Plugin များနှင့် Connector များ** - Microsoft Fabric၊ SharePoint၊ Pinecone နှင့် Qdrant ကဲ့သို့သော ဒေတာနှင့် memory ဝန်ဆောင်မှုများသို့ ချိတ်ဆက်နိုင်သည်။

ဤလုပ်ဆောင်ချက်များကို Microsoft Agent Framework ၏ အဓိကသဘောတရားအချို့တွင် မည်သို့အသုံးချထားသည်ကို ကြည့်ကြပါစို့။

သင်၏ Microsoft Agent Framework ကုဒ်ကို စက်တွင်း၌ လုပ်ဆောင်နိုင်သည်၊ Microsoft Foundry သို့ hosted agent အဖြစ် deploy လုပ်နိုင်သည် သို့မဟုတ် Foundry prompt agent နှင့် ချိတ်ဆက်နိုင်သည်။ Prompt agent ကို အသုံးပြုလျှင် Foundry က ထို agent ၏ ညှိနှိုင်းလုပ်ဆောင်မှုကို ဆောင်ရွက်သည်။ Hosted agent အဖြစ် deploy လုပ်လျှင် Foundry က hosting ကို စီမံပြီး သင့်ကုဒ်က ညှိနှိုင်းလုပ်ဆောင်မှုကို တာဝန်ယူသည်။ [သင်ခန်းစာ ၀၂ ရှိ Microsoft agent အမျိုးအစားများ အကျဉ်းချုပ်](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) ကို ပြန်လည်လေ့လာပြီး framework ရွေးချယ်မှုကို runtime နှင့် hosting ရွေးချယ်မှုများမှ ခွဲခြားပါ။

## Microsoft Agent Framework ၏ အဓိကသဘောတရားများ

### Agent များ

![Agent Framework](../../../translated_images/my/agent-components.410a06daf87b4fef.webp)

**Agent များ ဖန်တီးခြင်း**

Agent တစ်ခု ဖန်တီးရန် inference ဝန်ဆောင်မှု (LLM ဝန်ဆောင်မှုပေးသူ)၊
AI Agent က လိုက်နာရမည့် ညွှန်ကြားချက်များနှင့် သတ်မှတ်ပေးထားသော အောက်ပါတို့ကို သတ်မှတ်ရသည်။ `name`.
ဤနမူနာများကို မလုပ်ဆောင်မီ သင်တန်းအတွက် လိုအပ်သော dependency များကို ထည့်သွင်းပြီး Microsoft Foundry project ကို
အောက်ပါ [သင်တန်းပြင်ဆင်မှုလမ်းညွှန်](../00-course-setup/README.md) ကို အသုံးပြု၍ စီစဉ်သတ်မှတ်ပါ။
ထို့နောက် ဤနမူနာများကို လုပ်ဆောင်နိုင်ပါသည်။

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

သီးခြား Azure OpenAI endpoint အတွက် အောက်ပါနမူနာကို ကြည့်ပါ။ [သင်ခန်းစာ ၂ ရှိ Azure OpenAI နမူနာ](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
OpenAI ကိုလည်း အသုံးပြုပါက `OPENAI_API_KEY` ကို သင့်ပတ်ဝန်းကျင်တွင် သတ်မှတ်ပါ။ `OpenAIChatClient`
သည် Responses API ကို အသုံးပြုပြီး `OpenAIChatCompletionClient` သည် Chat Completions API ကို အသုံးပြုသည်။

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

OpenAI နှင့် ကိုက်ညီသော Chat Completions endpoint အတွက် ၎င်း၏ base URL နှင့် model ကို သတ်မှတ်ပါ။
ဤ [MiniMax](https://platform.minimaxi.com/) နမူနာတွင် အောက်ပါတို့လည်း လိုအပ်သည်။ `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A protocol ကို အသုံးပြုသော remote agent များအတွက် အောက်ပါနမူနာကို ကြည့်ပါ။ [သင်ခန်းစာ ၁၁ ရှိ A2A နမူနာ](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Agent များကို လုပ်ဆောင်ခြင်း**

ပြည့်စုံသော တုံ့ပြန်ချက်ရရန် `agent.run()` ကို အသုံးပြုပါ။ Update များကို ရောက်လာသည်နှင့် လက်ခံရရှိရန်
အောက်ပါတို့ကို အစဉ်လိုက် ထုတ်ယူပါ။ `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Agent ကို လုပ်ဆောင်သည့်အကြိမ်တိုင်းတွင် agent က အသုံးပြုသော `max_tokens` ၊ ထို agent က ခေါ်ယူနိုင်သော `tools` နှင့် agent အတွက် အသုံးပြုသည့် `model` ကိုယ်တိုင်ကဲ့သို့ parameter များကို စိတ်ကြိုက်ပြင်ဆင်ရန် ရွေးချယ်စရာများလည်း ရှိနိုင်သည်။

အသုံးပြုသူ၏ အလုပ်ကို ပြီးစီးရန် သီးခြား model သို့မဟုတ် tool များ လိုအပ်သော အခြေအနေများတွင် ၎င်းသည် အသုံးဝင်သည်။

**Tool များ**

Agent ကို သတ်မှတ်ချိန်တွင် tool များကို သတ်မှတ်နိုင်သကဲ့သို့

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

agent ကို လုပ်ဆောင်ချိန်တွင်လည်း သတ်မှတ်နိုင်သည်။

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Agent Session များ**

အောက်ပါတို့ကို အသုံးပြုပြီး `agent.create_session()` လုပ်ဆောင်မှုအကြိမ်တိုင်းသို့ session တစ်ခုတည်းကို ပေးပို့ခြင်းဖြင့်
အလှည့်အပြောင်းများတစ်လျှောက် စကားပြောအခြေအနေကို ထိန်းသိမ်းပါ။ Session မပါဘဲ လုပ်ဆောင်သည့်အကြိမ်သည်
နောက်ပိုင်း လုပ်ဆောင်သည့်အကြိမ်နှင့် context ကို မျှဝေပါ။

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

ထို့နောက် နောက်မှအသုံးပြုရန် session ကို သိမ်းဆည်းနိုင်အောင် serialize လုပ်နိုင်သည်။

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Agent Middleware**

Agent များသည် အသုံးပြုသူ၏ အလုပ်များကို ပြီးစီးရန် tool များနှင့် LLM များဖြင့် အပြန်အလှန်လုပ်ဆောင်သည်။ အချို့အခြေအနေများတွင် ထိုအပြန်အလှန်လုပ်ဆောင်မှုများကြား၌ လုပ်ဆောင်ချက်တစ်ခုကို ဆောင်ရွက်ရန် သို့မဟုတ် ခြေရာခံရန် လိုအပ်သည်။ Agent middleware က အောက်ပါနည်းလမ်းများဖြင့် ထိုသို့လုပ်ဆောင်နိုင်စေသည်။

*Function Middleware*

ဤ middleware သည် agent နှင့် ၎င်းက ခေါ်ယူမည့် function/tool ကြားတွင် လုပ်ဆောင်ချက်တစ်ခု ဆောင်ရွက်နိုင်စေသည်။ ဥပမာအားဖြင့် function ခေါ်ယူမှုကို မှတ်တမ်းတင်လိုသောအခါ အသုံးပြုနိုင်သည်။

အောက်ပါကုဒ်တွင် `next` က နောက် middleware သို့မဟုတ် အမှန်တကယ် function ကို ခေါ်မည်လားဆိုသည်ကို သတ်မှတ်သည်။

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

ဤ middleware သည် agent နှင့် LLM သို့ ပေးပို့သော request များကြားတွင် လုပ်ဆောင်ချက်တစ်ခုကို ဆောင်ရွက်ရန် သို့မဟုတ် မှတ်တမ်းတင်ရန် ခွင့်ပြုသည်။

၎င်းတွင် AI ဝန်ဆောင်မှုသို့ ပေးပို့နေသော `messages` ကဲ့သို့ အရေးကြီးသည့် အချက်အလက်များ ပါဝင်သည်။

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

**Agent Memory**

အောက်ပါ `Agentic Memory` သင်ခန်းစာတွင် ဖော်ပြခဲ့သည့်အတိုင်း memory သည် agent ကို context အမျိုးမျိုးတွင် လုပ်ဆောင်နိုင်စေသော အရေးကြီးသည့် အစိတ်အပိုင်းတစ်ခုဖြစ်သည်။ MAF တွင် memory အမျိုးအစားများစွာ ရှိသည်။

*In-Memory Storage*

၎င်းသည် အပလီကေးရှင်း လုပ်ဆောင်နေစဉ် session များတွင် သိမ်းဆည်းထားသော memory ဖြစ်သည်။

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Persistent Messages*

ဤ memory ကို session အမျိုးမျိုးတစ်လျှောက် စကားပြောမှတ်တမ်း သိမ်းဆည်းရာတွင် အသုံးပြုသည်။ ၎င်းကို အောက်ပါတို့ဖြင့် သတ်မှတ်သည်။ `chat_message_store_factory` :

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

*Dynamic Memory*

Agent များကို မလုပ်ဆောင်မီ ဤ memory ကို context ထဲသို့ ထည့်သွင်းသည်။ ဤ memory များကို mem0 ကဲ့သို့သော ပြင်ပဝန်ဆောင်မှုများတွင် သိမ်းဆည်းနိုင်သည်။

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

**Agent ကို စောင့်ကြည့်လေ့လာနိုင်မှု**

စောင့်ကြည့်လေ့လာနိုင်မှုသည် ယုံကြည်စိတ်ချရပြီး ထိန်းသိမ်းရလွယ်ကူသော agent စနစ်များ တည်ဆောက်ရန် အရေးကြီးသည်။ MAF သည် ပိုမိုကောင်းမွန်စွာ စောင့်ကြည့်လေ့လာနိုင်ရန် tracing နှင့် meter များ ပံ့ပိုးပေးသည့် OpenTelemetry နှင့် ပေါင်းစည်းထားသည်။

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

### Workflow များ

MAF တွင် အလုပ်တစ်ခု ပြီးစီးရန် ကြိုတင်သတ်မှတ်ထားသော အဆင့်များပါဝင်ပြီး ထိုအဆင့်များတွင် AI agent များကို အစိတ်အပိုင်းများအဖြစ် အသုံးပြုသည့် workflow များ ရှိသည်။

Workflow များကို လုပ်ဆောင်မှုစီးဆင်းပုံ ပိုမိုကောင်းမွန်စွာ ထိန်းချုပ်နိုင်စေသည့် အစိတ်အပိုင်းအမျိုးမျိုးဖြင့် ဖွဲ့စည်းထားသည်။ Workflow များသည် **agent များစွာကို ညှိနှိုင်းလုပ်ဆောင်ခြင်း** နှင့် workflow အခြေအနေများ သိမ်းဆည်းရန် **checkpoint ထားခြင်း** တို့ကိုလည်း ပံ့ပိုးသည်။

Workflow တစ်ခု၏ အဓိကအစိတ်အပိုင်းများမှာ အောက်ပါအတိုင်းဖြစ်သည်။

**Executor များ**

Executor များသည် input message များကို လက်ခံကာ သတ်မှတ်ပေးထားသော အလုပ်များကို လုပ်ဆောင်ပြီး output message တစ်ခု ထုတ်ပေးသည်။ ၎င်းက ပိုမိုကြီးမားသော အလုပ်ပြီးစီးရန် workflow ကို ရှေ့ဆက်စေသည်။ Executor များသည် AI agent သို့မဟုတ် စိတ်ကြိုက် logic ဖြစ်နိုင်သည်။

**Edge များ**

Edge များကို workflow တစ်ခုအတွင်း message များ၏ စီးဆင်းပုံ သတ်မှတ်ရန် အသုံးပြုသည်။ အောက်ပါအမျိုးအစားများ ရှိနိုင်သည်။

*Direct Edge များ* - Executor များကြား ရိုးရှင်းသော တစ်ခုချင်းချိတ်ဆက်မှုများ။

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Conditional Edge များ* - သတ်မှတ်ထားသော အခြေအနေတစ်ခု ပြည့်မီပြီးနောက် အသက်ဝင်သည်။ ဥပမာ ဟိုတယ်အခန်းများ မရနိုင်သည့်အခါ executor တစ်ခုက အခြားရွေးချယ်စရာများကို အကြံပြုနိုင်သည်။

*Switch-case Edge များ* - သတ်မှတ်ထားသော အခြေအနေများအပေါ် မူတည်၍ message များကို မတူညီသော executor များထံ ပို့ဆောင်သည်။ ဥပမာ ခရီးသွားဖောက်သည်တစ်ဦးတွင် ဦးစားပေးခွင့်ရှိလျှင် ၎င်း၏အလုပ်များကို အခြား workflow တစ်ခုမှ ဆောင်ရွက်ပေးသည်။

*Fan-out Edge များ* - Message တစ်ခုကို ပစ်မှတ်များစွာထံ ပို့သည်။

*Fan-in Edge များ* - Executor အမျိုးမျိုးမှ message များစွာကို စုစည်းပြီး ပစ်မှတ်တစ်ခုထံ ပို့သည်။

**Event များ**

Workflow များကို ပိုမိုကောင်းမွန်စွာ စောင့်ကြည့်လေ့လာနိုင်ရန် MAF တွင် လုပ်ဆောင်မှုအတွက် ပါဝင်ပြီးသား event များရှိပြီး အောက်ပါတို့လည်း ပါဝင်သည်။

- `WorkflowStartedEvent`  - Workflow စတင်လုပ်ဆောင်သည်
- `WorkflowOutputEvent` - Workflow က output တစ်ခု ထုတ်ပေးသည်
- `WorkflowErrorEvent` - Workflow တွင် အမှားတစ်ခု ဖြစ်ပေါ်သည်
- `ExecutorInvokeEvent`  - Executor စတင်ဆောင်ရွက်သည်
- `ExecutorCompleteEvent`  - Executor က ဆောင်ရွက်မှုပြီးဆုံးသည်
- `RequestInfoEvent` - Request တစ်ခု ထုတ်ပေးသည်

## အဆင့်မြင့် MAF ပုံစံများ

အထက်ပါကဏ္ဍများတွင် Microsoft Agent Framework ၏ အဓိကသဘောတရားများကို ဖော်ပြထားသည်။ ပိုမိုရှုပ်ထွေးသော agent များ တည်ဆောက်ရာတွင် ထည့်သွင်းစဉ်းစားရန် အဆင့်မြင့်ပုံစံအချို့မှာ အောက်ပါအတိုင်းဖြစ်သည်။

- **Middleware များ ပေါင်းစပ်ခြင်း**: Middleware handler များစွာကို (မှတ်တမ်းတင်ခြင်း၊ အထောက်အထားစစ်ခြင်း၊ နှုန်းကန့်သတ်ခြင်း) ဆက်တိုက်ချိတ်ဆက်ပြီး function နှင့် chat middleware ကို အသုံးပြု၍ agent ၏ အပြုအမူကို အသေးစိတ်ထိန်းချုပ်ပါ။
- **Workflow Checkpoint ထားခြင်း**: ကြာရှည်လုပ်ဆောင်ရသော agent လုပ်ငန်းစဉ်များကို သိမ်းဆည်း၍ ပြန်လည်စတင်ရန် workflow event များနှင့် serialization ကို အသုံးပြုပါ။
- **Tool များကို အခြေအနေအလိုက် ရွေးချယ်ခြင်း**: မေးမြန်းချက်တစ်ခုစီအတွက် သက်ဆိုင်ရာ tool များကိုသာ ပြသရန် tool ဖော်ပြချက်များအပေါ် RAG အသုံးပြုခြင်းကို MAF ၏ tool မှတ်ပုံတင်ခြင်းနှင့် ပေါင်းစပ်ပါ။
- **Agent များစွာအကြား လွှဲပြောင်းခြင်း**: အထူးပြု agent များကြား လွှဲပြောင်းမှုများကို ညှိနှိုင်းရန် workflow edge များနှင့် အခြေအနေအလိုက် လမ်းကြောင်းပို့ဆောင်ခြင်းကို အသုံးပြုပါ။

## LangChain ကို Host လုပ်ခြင်း / Microsoft Foundry ပေါ်တွင် LangGraph Agent များကို Host လုပ်ခြင်း

Microsoft Agent Framework သည် **framework များအကြား အပြန်အလှန်လုပ်ဆောင်နိုင်သည်** — MAF ဖြင့် ရေးသားထားသော agent များကိုသာ အသုံးပြုရန် မကန့်သတ်ထားပါ။ သင့်တွင် **LangChain** သို့မဟုတ် **LangGraph**, ဖြင့် တည်ဆောက်ထားသော agent ရှိပြီးသားဖြစ်ပါက ၎င်းကို **Microsoft Foundry hosted agent** အဖြစ် လုပ်ဆောင်နိုင်သည်။ ထို့ကြောင့် သင့် agent logic သည် LangGraph တွင် ဆက်ရှိနေစဉ် Foundry က runtime၊ session များ၊ scaling၊ identity နှင့် protocol endpoint များကို သင့်အတွက် စီမံပေးသည်။

၎င်းကို `langchain_azure_ai.agents.hosting` package ဖြင့် လုပ်ဆောင်ပြီး compile လုပ်ထားသော LangGraph graph ကို Foundry hosted agent များ အသုံးပြုသည့် protocol များအတိုင်း အသုံးပြုနိုင်စေသည်။

**၁။ Hosting extra ကို ထည့်သွင်းပါ:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

အောက်ပါ `hosting` extra သည် Foundry protocol library များကို ထည့်သွင်းပေးသည်။ `azure-ai-agentserver-responses` (OpenAI နှင့် ကိုက်ညီသော `/responses` endpoint) နှင့် `azure-ai-agentserver-invocations` (ယေဘုယျ `/invocations` endpoint).

**၂။ Hosting protocol တစ်ခု ရွေးချယ်ပါ:**

| Protocol | Host class | Endpoint | အသုံးပြုရန် အခြေအနေ |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | OpenAI နှင့် ကိုက်ညီသော chat၊ streaming၊ response history နှင့် conversation threading တို့ကို လိုချင်သည့်အခါ အသုံးပြုပါ။ စကားပြော agent များအတွက် အကြံပြုထားသော မူလရွေးချယ်မှုဖြစ်သည်။ |
| **Invocations** | `InvocationsHostServer` | `/invocations` | စိတ်ကြိုက် JSON ပုံစံ၊ webhook ပုံစံ endpoint သို့မဟုတ် စကားပြောမဟုတ်သော လုပ်ဆောင်မှု လိုအပ်သည့်အခါ အသုံးပြုပါ။ |

Foundry တွင် **Responses API သည် agent ပုံစံ ဖွံ့ဖြိုးရေးအတွက် အဓိက API ဖြစ်သောကြောင့်**, agent အများစုအတွက် `ResponsesHostServer` ဖြင့် စတင်ပါ။

**၃။ Environment variable များကို စီစဉ်သတ်မှတ်ပါ** (`az login` ကို အရင်လုပ်ပါ၊ သို့မှသာ `DefaultAzureCredential` က အထောက်အထားစစ်ဆေးနိုင်မည်):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

နောက်ပိုင်း agent ကို Foundry တွင် hosted agent အဖြစ် လုပ်ဆောင်သည့်အခါ platform က `FOUNDRY_PROJECT_ENDPOINT` ကို အလိုအလျောက် ထည့်ပေးသည်။

**၄။ LangGraph agent ကို Responses protocol မှတစ်ဆင့် အသုံးပြုနိုင်စေပါ:**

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

၎င်းကို စက်တွင်း၌ အောက်ပါတို့ဖြင့် လုပ်ဆောင်ပါ။ `python main.py`၊ ထို့နောက် Responses request ကို အောက်ပါနေရာသို့ ပို့ပါ။ `http://localhost:8088/responses`.

**အဓိကအပြုအမူများ:**

- **စကားပြောဆိုမှုများ**: Client များသည် `previous_response_id` သို့မဟုတ် `conversation` ID ကို ပေးပို့ခြင်းဖြင့် စကားပြောဆိုမှုကို ဆက်လက်လုပ်ဆောင်သည်။ သင့် graph ကို LangGraph checkpointer ဖြင့် compile လုပ်ထားပါက Foundry သည် စကားပြောအခြေအနေကို checkpoint နှင့် ချိတ်ဆက်သတ်မှတ်သည်။ (production တွင် တည်တံ့သော checkpointer ကို အသုံးပြုပါ။ `MemorySaver` သည် စက်တွင်းစမ်းသပ်မှုအတွက် သင့်တော်သည်).
- **လူပါဝင်ဆောင်ရွက်မှု**: သင့် graph သည် LangGraph ကို အသုံးပြုပါက `interrupt()`, `ResponsesHostServer` က ဆိုင်းငံ့ထားသော interrupt ကို Responses ၏ `function_call` / `mcp_approval_request` item အဖြစ် ဖော်ပြပေးပြီး client များက ကိုက်ညီသော အောက်ပါတို့ဖြင့် ပြန်လည်စတင်သည်။ `function_call_output` / `mcp_approval_response`.
- **Foundry သို့ Deploy လုပ်ခြင်း**: ဤစက်တွင်း `ResponsesHostServer` နမူနာတစ်ခုတည်းသည် Foundry deployment template မဟုတ်ပါ။ အမှန်တကယ် deploy လုပ်ရန် လက်ရှိ [hosted-agent quickstart](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)ကို လိုက်နာပြီး ၎င်း၏ LangChain/LangGraph လမ်းကြောင်းကို ရွေးချယ်ကာ ထိန်းသိမ်းမွမ်းမံထားသော [Foundry hosted-agent နမူနာ](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)ကို အသုံးပြုပါ။ Deploy လုပ်ရန် **Foundry Project Manager** အခန်းကဏ္ဍနှင့် အခြား project လိုအပ်ချက်များ လိုအပ်သည်။ အရင်းအမြစ်များ မပြင်ဆင်မီ template ကို ပြန်လည်စစ်ဆေးပါ။

ဤဥပမာ၏ စက်တွင်းတွင် လုပ်ဆောင်နိုင်သော ဗားရှင်းကို [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) တွင် ရရှိနိုင်ပါသည်။ Invocations protocol၊ စိတ်ကြိုက် request schema များနှင့် ပြဿနာဖြေရှင်းခြင်းအပါအဝင် LangGraph hosting လမ်းညွှန်အပြည့်အစုံအတွက် [LangGraph agent များကို Foundry hosted agent များအဖြစ် Host လုပ်ခြင်း](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents) ကို ကြည့်ပါ။

## ကုဒ်နမူနာများ 

Microsoft Agent Framework အတွက် ကုဒ်နမူနာများကို ဤ repository ရှိ `xx-python-agent-framework` နှင့် `xx-dotnet-agent-framework` ဖိုင်များတွင် ရှာတွေ့နိုင်ပါသည်။

## Microsoft Agent Framework အကြောင်း မေးစရာများ ရှိပါသလား။

အခြားသင်ယူသူများနှင့် တွေ့ဆုံရန်၊ ရုံးချိန်အစီအစဉ်များတွင် ပါဝင်ရန်နှင့် AI Agent များအကြောင်း သင့်မေးခွန်းများကို ဖြေကြားပေးစေရန် [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) သို့ ဝင်ရောက်ပါ။
## ယခင်သင်ခန်းစာ

[AI Agent များအတွက် မှတ်ဉာဏ်](../13-agent-memory/README.md)

## နောက်သင်ခန်းစာ

[ကွန်ပျူတာအသုံးပြုမှု Agent များ (CUA) တည်ဆောက်ခြင်း](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->