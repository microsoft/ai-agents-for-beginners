# Microsoft Agent Framework ကို ရှာဖွေသုံးသပ်ခြင်း

![Agent Framework](../../../translated_images/my/lesson-14-thumbnail.90df0065b9d234ee.webp)

### နိဒါန်း

ဒီသင်ခန်းစာမှာ မိတ်ဆက်ပေးမယ့်အကြောင်းအရာများမှာ

- Microsoft Agent Framework ကို နားလည်ခြင်း: အဓိက လက္ခဏာများနှင့် တန်ဖိုးများ  
- Microsoft Agent Framework ၏ အဓိက အယူအဆများကို ရှာဖွေသုံးသပ်ခြင်း
- တိုးတက်သော MAF ဖော်မော်ဒယ်များ: အလုပ်လည်ပတ်မှုများ၊ မော်ဒျူလာများနှင့် မှတ်ဉာဏ်

## သင်ယူရမည့် ရည်မှန်းထားချက်များ

ဒီသင်ခန်းစာပြီးဆုံးတာနဲ့နောက်မှာ သင်လေ့လာနိုင်မယ့်အရာများကတော့

- Microsoft Agent Framework အသုံးပြုကာ ထုတ်လုပ်အသင့် AI Agents များ တည်ဆောက်နည်း
- Microsoft Agent Framework ၏ အဓိက လက္ခဏာများကို သင့်ရဲ့ Agentic အကောင်အထည်ဖော်မှုများတွင် အသုံးပြုနည်း
- အလုပ်လည်ပတ်မှုများ၊ မော်ဒျူလာများ၊ နှင့် စစ်ဆေးနိုင်မှုပြုလုပ်ခြင်းတို့ကို ပေါင်းစပ်အသုံးပြုခြင်း

## ကိုုဒ် နမူနာများ  

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) အတွက် ကိုုဒ် နမူနာများကို ဒီ repository ထဲမှာ `xx-python-agent-framework` နဲ့ `xx-dotnet-agent-framework` ဖိုင်တွေအောက်မှာ ကြည့်ရှုနိုင်ပါတယ်။

## Microsoft Agent Framework ကို နားလည်ခြင်း

![Framework Intro](../../../translated_images/my/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) သည် Microsoft ၏ ရေးဆွဲထားသော AI Agent များ ဖန်တီးရန် အမျိုးသားစံပြ ပလက်ဖောင်းဖြစ်သည်။ ၎င်းသည် ထုတ်လုပ်မှုနှင့် သုတေသနပတ်ဝန်းကျင်များတွင် တွေ့ရသည့် agentic အသုံးပြုမှုမျိုးစုံကို ဖြေရှင်းနိုင်မည့် အလွယ်တကူ လိုက်လျောညီထွေမှုနှင့် ပေါင်းစည်းမှု အားပေးပါသည်။ ၎င်းအပေါ်တွင်

- လုပ်ငန်းစဉ်အဆင့်အတိုင်း Agent များ စီမံခန့်ခွဲခြင်း (Sequential Agent orchestration)  
- Agent များ အချိန်တစ်ပြိုင်နက် လုပ်ဆောင်နိုင်ရန် အခြေအနေ (Concurrent orchestration)  
- Agent များ တစ်စုတစ်စည်းအဖြစ် တစ်ခုတည်းသော အလုပ်တစ်ခုကို ပူးပေါင်းလုပ်ဆောင်ခြင်း (Group chat orchestration)  
- Subtasks များပြီးဆုံးသော်လည်း အလုပ်ကို Agent တစ်ယောက်မှ တစ်ယောက်ထံ ရွှေ့ပြောင်းပေးခြင်း (Handoff Orchestration)  
- Manager Agent တစ်ယောက်က အလုပ်စာရင်းကို ဖန်တီး၊ ပြင်ဆင်ပြီး Subagents များကို ရှေ့ဆောင်လုပ်ဆောင်ခြင်း (Magnetic Orchestration)  

ထုတ်လုပ်မှုတွင် AI Agents များကို ပေးပို့ရာတွင် MAF တွင် ပါဝင်သော လက္ခဏာများမှာ

- OpenTelemetry အသုံးပြု၍ Agent ၏ လုပ်ဆောင်ချက်တိုင်းကို ကြည့်ရှုနိုင်မှု (Observability) ပြုလုပ်ခြင်း၊ AI Agent ၏ ကိရိယာ ဖိတ်ခေါ်မှု၊ စီမံခန့်ခွဲမှု တစ်ဆင့်ဆင့်၊ သဘောထားစီးဆင်းမှု နှင့် Microsoft Foundry dashboards မွတဆင့် စွမ်းဆောင်ရည် ကြည့်ရှုခြင်း၊
- Microsoft Foundry တွင် ဂုဏ်သတင်းစောင့်ရှောက်မှု (Security) အတွက် native hosting ပြုလုပ်ခြင်း ၊ role-based access, private data handling နှင့် built-in content safety များ ပါရှိခြင်း၊
- Agent threads နှင့် workflows များကို ရပ်နား၊ ပြန်လည်ဆောင်ရွက် နိုင်ခြင်း၊ အမှားမှ ပြန်လည် ရယူ နိုင်မှု (Durability)၊
- အလုပ်များကို လူ့ပြည်သူ ထည့်သွင်း စနစ်ဖြင့်ထိန်းချုပ်နိုင်ခြင်း (Control)၊

Microsoft Agent Framework သည် ပလက်ဖောင်းဆက်သွယ်မှုကိုလည်း ဦးစားပေးထား၍

- Cloud ပလက်ဖောင်းမရွေး Agent များကို containers, on-premises, နှင့် အမျိုးမျိုးသော cloud ပလက်ဖောင်းပေါ်တွင် စိတ်တိုင်းကျ အသုံးပြုနိုင်ခြင်း၊
- သင့်ကြိုက်နှစ်သက်သည့် SDK များဖြင့် Agent များ ဖန်တီးနိုင်ခြင်း (Azure OpenAI နှင့် OpenAI ပါဝင်သည်)၊
- Open Standards များ ထည့်သွင်းအသုံးပြုနိုင်ခြင်း (Agent-to-Agent (A2A) နှင့် Model Context Protocol (MCP) သို့မဟုတ် အခြား Agent များနှင့် ကိရိယာများ အသုံးပြုနိုင်ခြင်း)၊
- Microsoft Fabric, SharePoint, Pinecone, Qdrant ကဲ့သို့ အချက်အလက်နှင့် မှတ်ဉာဏ် ဝန်ဆောင်မှုများသို့ Plugins နှင့် Connectors များဖြင့် ဆက်သွယ်နိုင်ခြင်း၊

ဒီလက္ခဏာများကို Microsoft Agent Framework ၏ အဓိက အယူအဆများထဲမှာ ဘယ်လို အသုံးပြုနေလဲ တင်ပြကြမယ်။

သင့် Microsoft Agent Framework ကုဒ်ကို ဒေသဆိုင်ရာ ပြေးဆွဲပါ၊ Microsoft Foundry တွင် hosted agent အဖြစ် တပ်ဆင်ပါ၊ သို့မဟုတ် Foundry prompt agent နှင့်ချိတ်ဆက်ပါ။ Prompt agent နဲ့ အသုံးပြုလျှင် Foundry သည် အဲ့ဒီ agent ရဲ့ ချုပ်ကိုင်မှုကို ဆောင်ရွက်ပေးသည်။ Hosted agent နဲ့ အသုံးပြုလျှင် သင့်ကုဒ်သည် ချုပ်ကိုင်မှုကို ကိုင်တွယ်ပြီး Foundry သည် hosting ကို စီမံခန့်ခွဲသည်။ သင့် framework ရွေးချယ်မှုကို runtime နှင့် hosting ရွေးချယ်မှုများမှ ခွဲခြားရန် [သင်ခန်းစာ 02 တွင် Microsoft agent အမျိုးအစားများ အနှစ်ချုပ်](../../../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) ကို ပြန်လည်ဆန်းစစ်ပါ။

## Microsoft Agent Framework ၏ အဓိက အယူအဆများ

### Agents များ

![Agent Framework](../../../translated_images/my/agent-components.410a06daf87b4fef.webp)

**Agent များ ဖန်တီးခြင်း**

Agent ဖန်တီးခြင်းမှာ inference service (LLM Provider), Agent အသုံးပြုရန် ညွှန်ကြားချက်များနှင့် `name` တပ်ပေးခြင်းဖြင့် ပြုလုပ်သည်။
ဤနမူနာများကို ပြေးရန်မပြုမီ [သင်တန်း ဆက်တင်လမ်းညွှန်](../00-course-setup/README.md) ဖြင့် သင်တန်းပစ္စည်းများ ထည့်သွင်းတပ်ဆင်ပြီး သင့် Microsoft Foundry စီမံကိန်းကို ပြင်ဆင်ပါ။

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

ငြိမ်းစွတ် Azure OpenAI endpoint တစ်ခုအတွက် [သင်ခန်းစာ 2 Azure OpenAI နမူနာ](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) ကိုကြည့်ပါ။ OpenAI ကိုလည်း အသုံးပြုလျှင် သင့်ပတ်ဝန်းကျင်၌ `OPENAI_API_KEY` ကို သတ်မှတ်ပါ။ `OpenAIChatClient` သည် Responses API ကို အသုံးပြုသည်နှင့် `OpenAIChatCompletionClient` သည် Chat Completions API ကို အသုံးပြုသည်။

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

OpenAI ကိုသင့်တော်သော Chat Completions endpoint အတွက် မူလ URL နှင့် မော်ဒယ်ကို သတ်မှတ်ပါ။ ဤ [MiniMax](https://platform.minimaxi.com/) နမူနာမှာ `MINIMAX_API_KEY` ကိုလည်း လိုအပ်သည်။

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A ပရိုတိုကောကို အသုံးပြုသည့် အဝေးမှ agent များအတွက် [သင်ခန်းစာ 11 A2A နမူနာ](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb) ကိုကြည့်ပါ။

**Agent များ လည်ပတ်ခြင်း**

စုံလင်သောတုံ့ပြန်မှုအတွက် `agent.run()` ကို အသုံးပြုပါ။ အပ်ဒိတ်များကို ရရှိသည့်အခါတိုင်း လက်ခံရရှိရန် `agent.run(..., stream=True)` ကို တစ်ခုချင်း iteration ပြုလုပ်ပါ။

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Agent တစ်ယောက်စီ run တစ်ခုမှာ `max_tokens` စသည့် parameters များ ကိုစိတ်ကြိုက်ပြင်ဆင်နိုင်ပြီး `tools` များ၊ အသုံးပြုမည့် `model` ကိုလည်းရွေးချယ်နိုင်သည်။

၎င်းသည် အသုံးပြုသူ၏ တာဝန်ကို ပြီးစီးရန် များနှင့်သင့်လျော်သော model သို့မဟုတ် ကိရိယာများလိုအပ်သောနေရာများတွင် အသုံးဝင်သည်။

**ကိရိယာများ (Tools)**

Agent ဖန်တီးတိုင်းသတ်မှတ်နိုင်သလို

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

agent run လုပ်တဲ့အချိန်မှာလည်း သတ်မှတ်နိုင်သည်။

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Agent ဆွေးနွေးပွဲများ**

စကားပြောပွဲအခြေအနေကို ကာကွယ်ထားရန် `agent.create_session()` ကို အသုံးပြုပြီး တစ်ခုတည်းသော session ကို လူတိုင်း run တွင် ပေးပို့ပါ။ session မပါသည့် run သည် နောက် run နှင့် context မျှဝေမည် မဟုတ်ပါ။

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

နောက်ပိုင်း အသုံးပြုရန် session ကို serialize (အစဉ်ပြောင်း) ပြုလုပ်နိုင်သည်။

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Agent Middleware**

Agents မှာ သုံးစွဲသူလုပ်ငန်းများ ပြီးစီးရန် tools နဲ့ LLMs တွေကို တွဲဖက်ဆက်သွယ်သည်။ အချို့ စိန်ခေါ်မှုများမှာ အလယ်က ဆက်သွယ်မှုများကို လုပ်ဆောင်ချင် ပါက Agent middleware မှ ကူညီပေးသည်။

*Function Middleware*

ဒီ middleware က agent နဲ့ function/tool များရဲ့ ခေါ်ဆိုမှုအကြား အရေးယူနိုင်စေသည်။ ဥပမာ function call မှတ်တမ်း တင်ရန် အသုံးပြုနိုင်ပါသည်။

အောက်က code မှာ `next` က နောက်တစ်ခု middleware ဒါမှမဟုတ် function ကိုခေါ် မလား ဖော်ပြနေသည်။

```python
async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[FunctionInvocationContext], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # အဆိုပြုလုပ်ခြင်းမပြုမီ: ဖွင့်လုပ်ငန်းမတိုင်မီ မှတ်တမ်းတင်ခြင်း
    print(f"[Function] Calling {context.function.name}")

    # နောက်တစ်ခု middleware သို့မဟုတ် ဖွင့်လုပ်ငန်းဆောင်ရွက်ခြင်းသို့ ဆက်လက်သွားရန်
    await next(context)

    # အဆိုပြုလုပ်ပြီးနောက်: ဖွင့်လုပ်ငန်းပြီးနောက် မှတ်တမ်းတင်ခြင်း
    print(f"[Function] {context.function.name} completed")
```

*Chat Middleware*

ဒီ middleware က agent နဲ့ LLM ရဲ့ စကားဝိုင်း request များအကြား အရေးယူမှု သို့မဟုတ် မှတ်တမ်းတင်မှုများပြုလုပ်နိုင်သည်။

အရေးကြီးအချက်အလက်များမှာ AI ဝန်ဆောင်မှုသို့ ပို့သည့် `messages` များ ဖြစ်သည်။

```python
async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[ChatContext], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # ကြိုတင်ပြုပြင်ခြင်း: AI ခေါ်ဆိုမှုမပြုမီ မှတ်တမ်းတင်ခြင်း
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # နောက်ထပ် middleware သို့မဟုတ် AI ဝန်ဆောင်မှုသို့ ဆက်လက်ဆောင်ရွက်ရန်
    await next(context)

    # နောက်တော်ပြုပြင်ခြင်း: AI ပြန်လည်တုံ့ပြန်မှုမပြီးဆုံးမှတ်တမ်းတင်ခြင်း
    print("[Chat] AI response received")

```

**Agent မှတ်ဉာဏ် (Memory)**

`Agentic Memory` သင်ခန်းစာအတိုင်း မှတ်ဉာဏ်သည် Agent ကို ကွဲပြားသော context များအတွင်း အလုပ်လုပ်နိုင်ရန် အရေးကြီးသော အစိတ်အပိုင်းဖြစ်သည်။ MAF က မှတ်ဉာဏ် အမျိုးအစား အမျိုးမျိုးပေးသည်။

*In-Memory Storage*

ဤသည်မှာ အပလီကေးရှင်း run အချိန်အတွင်း session များတွင် သိမ်းဆည်းထားသော မှတ်ဥာဏ်ဖြစ်သည်။

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Persistent Messages*

အစုံအလင် အစည်းအဝေးများတစ်လျှောက် စကားပြောမှတ်တမ်း သိမ်းဆည်းရန် အသုံးပြုသည်။ `chat_message_store_factory` ဖြင့် သတ်မှတ်သည်။

```python
from agent_framework import ChatMessageStore

# ကိုယ်ပိုင်ပို့စ်တာဆိုင်ကို ဖန်တီးပါ။
def create_message_store():
    return ChatMessageStore()

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a Travel assistant.",
    chat_message_store_factory=create_message_store
)

```

*Dynamic Memory*

Agent run မတိုင်ခင် context ထဲသို့ ထည့်သွင်းရမည့် Memory များဖြစ်သည်။ mem0 ကဲ့သို့သော external service များတွင် သိမ်းဆည်းနိုင်သည်။

```python
from agent_framework.mem0 import Mem0Provider

# ကြီးမားသော မေမရီ လုပ်ဆောင်ချက်များအတွက် Mem0 ကို အသုံးပြုခြင်း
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

**Agent Observability**

Observability သည် ယုံကြည်စိတ်ချရပြီး စောင့်ကြပ်ထိန်းသိမ်းနိုင်သော agentic system ဖန်တီးရာ အတွက် အရေးကြီးပါသည်။ MAF သည် OpenTelemetry နှင့် ပေါင်းစည်း၍ tracing နှင့် meter များ ပေးသည်။

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()
with tracer.start_as_current_span("my_custom_span"):
    # တစ်စုံတစ်ခုလုပ်ပါ
    pass
counter = meter.create_counter("my_custom_counter")
counter.add(1, {"key": "value"})
```

### အလုပ်လည်ပတ်မှု (Workflows)

MAF သည် အလုပ်တစ်ခု ပြီးစီးရန် သတ်မှတ်ထားသော အဆင့်လိုက်ခြင်းများ ဖြစ်ပြီး အဆိုပါ အဆင့်များတွင် AI Agent များ ပါဝင်သည်။

အလုပ်လည်ပတ်မှုများတွင် ထိန်းချုပ်မှုကောင်းမွန်စေရန် ကိရိယာ အမျိုးမျိုး ပါဝင်သည်။ Workflows သည် **multi-agent orchestration** နဲ့ **checkpointing** ကိုလည်း ပံ့ပိုးသည်။

အလုပ်လည်ပတ်မှု ၏ အဓိက အစိတ်အပိုင်းများကတော့

**Executors**

Executors သည် input message များရယူပြီး တာဝန်များကို လုပ်ဆောင်ကာ output message ထွက်ရှိစေသည်။ ဒီအလုပ်ကို အပြီးသတ် အလုပ်သို့ တစ်ဆင့်ခုတည်း ဖြတ်သန်းစေသည်။ Executor များမှာ AI Agent သို့မဟုတ် custom logic ဖြစ်နိုင်သည်။

**Edges**

Edges သည် အလုပ်လည်ပတ်မှုမှာ မက်ဆေ့ချ်များ လည်ပတ်မှု လမ်းကြောင်းဖော်ပြရန် အသုံးပြုသည်။ မျိုးကွဲကွဲရှိနိုင်သည်။

*Direct Edges* - Executors တစ်ခုမှ တစ်ခုသို့ရိုးရှင်းစွာ ချိတ်ဆက်ခြင်း

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Conditional Edges* - အခြေအနေ တစ်ခုဖြစ်ပြီးမှ ဖွင့်လှစ်သွားသည်။ ဥပမာ အခန်း မရရှိနိုင်သောအခါ နာက်ရွေးစရာတွဲအကြံပြုသွားသည်။

*Switch-case Edges* - သတ်မှတ်ထားသော အခြေအနေများအပေါ် မက်ဆေ့ချ်များကို executors များသို့ လမ်းညွှန်ပေးသည်။ ဥပမာ ခရီးသွားလူကြီးဌာနတွင် အရေးထားခြင်း ရှိပါက သက်ဆိုင်သော workflow အသစ်မှ စီမံကိန်း ရပြီးသည်။

*Fan-out Edges* - မက်ဆေ့ချ် တစ်ခုကို အရင်းအမြစ် များစွာသို့ ပို့သည်။

*Fan-in Edges* - executors များစွာထံမှ မက်ဆေ့ချ်များစုဆောင်းပြီး တစ်ခုသော အချက်သို့ ပို့သည်။

**Events**

အလုပ်လည်ပတ်မှုများ ထိရောက်စွာ ကြည့်ရှုနိုင်ရေးအတွက် MAF သည် အောက်ပါ အလုပ်လုပ်မှု event များကို ပေးပါသည်။

- `WorkflowStartedEvent` - Workflow အလုပ်စတင်သည်
- `WorkflowOutputEvent` - Workflow မှ ထွက်ရှိချက် ရှိသည်
- `WorkflowErrorEvent` - Workflow တွင် အမှားဖြစ်ပေါ်သွားသည်
- `ExecutorInvokeEvent` - Executor စတင်လုပ်ဆောင်နေသည်
- `ExecutorCompleteEvent` - Executor အလုပ်ပြီးပါပြီ
- `RequestInfoEvent` - တောင်းဆိုချက်တစ်ခု တင်ပြလိုက်သည်

## တိုးတက်သော MAF ဖော်မော်ဒယ်များ

အပေါ်က အပိုင်းများမှာ Microsoft Agent Framework ၏ အဓိက အယူအဆများကို ဆွေးနွေးထားသည်။ ပိုမိုဆန်းသစ်သော agent များ ဖန်တီးရာတွင် အောက်ပါ ဖော်မော်ဒယ်များကို စဉ်းစားပါ။

- **Middleware ပေါင်းစပ်ခြင်း** - middleware handler များ (logging, authentication, rate-limiting) ကို function နှင့် chat middleware အသုံးပြု၍ စနစ်တကျ ထိန်းချုပ်ခြင်း။
- **Workflow Checkpointing** - workflow event နှင့် serialization ကို အသုံးပြု၍ ရေရှည် လည်ပတ်မှုများ သိမ်းဆည်းခြင်းနှင့် ပြန်လည်ဆက်လက်လုပ်ဆောင်ခြင်း။
- **Dynamic Tool ရွေးချယ်ခြင်း** - RAG ပြီး tool ဖော်ပြချက်များနှင့် MAF tool စာရင်းမှ လိုအပ်သည့် ကိရိယာများသာ ဖော်ပြခြင်း။
- **Multi-Agent Handoff** - workflow edges နှင့် conditional routing ကို အသုံးပြုပြီး အထူးပြု agent များအကြား လှှဲပြောင်းဆက်သွယ်ခြင်း။

## LangChain / LangGraph Agents များကို Microsoft Foundry ပေါ်တွင် စီမံခန့်ခွဲခြင်း

Microsoft Agent Framework သည် **framework-interoperable** ဖြစ်ပြီး MAF ဖြင့်သာရေးသားထားသော agent များတွင် ကန့်သတ်ခြင်းမရှိပါ။ သင်မှာ **LangChain** သို့မဟုတ် **LangGraph** ဖြင့် ရေးသားပြီးသား agent ရှိပါက **Microsoft Foundry hosted agent** အဖြစ် ပြောင်းလဲအသုံးပြုနိုင်ပြီး Foundry မှ နောက်ခံ runtime, session, scaling, identity, နှင့် protocol endpoint များကို စီမံခန့်ခွဲပေးမည်ဖြစ်သည်၊ သင်၏ agent logic ကို LangGraph တွင် ဆက်လက်ထားရှိနိုင်ပါသည်။

`langchain_azure_ai.agents.hosting` package ကို အသုံးပြုပြီး Foundry hosted agent များ အသုံးပြုသည့် protocol များကို LangGraph graph ပုံစံဖြင့် ပြန့်ပွားစေသည်။

**၁။ Hosting extra ကို ထည့်သွင်းရန်**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

`hosting` extra သည် Foundry protocol libraries ဖြစ်သော `azure-ai-agentserver-responses` (OpenAI-compatible `/responses` endpoint) နှင့် `azure-ai-agentserver-invocations` (generic `/invocations` endpoint) များကို ထည့်သွင်းသည်။

**၂။ Hosting protocol ရွေးချယ်ရန်**

| Protocol | Host class | Endpoint | အသုံးပြုသင့်သောအခါ |
|----------|-----------|----------|-------------------------|
| **Responses** | `ResponsesHostServer` | `/responses` | OpenAI-compatible chat, streaming, response history, conversation threading များလိုအပ်သည့်အခါ၊ conversational agents အတွက် အကြံပြုထားသော default ဖြစ်သည်။ |
| **Invocations** | `InvocationsHostServer` | `/invocations` | custom JSON shape, webhook-style endpoint သို့မဟုတ် non-conversational processing လိုအပ်သောအခါ။ |

**Responses API သည် Foundry တွင် agent-style ဖွံ့ဖြိုးတိုးတက်မှုအတွက် အဓိက API ဖြစ်**သောကြောင့် အများဆုံး agent များအတွက် `ResponsesHostServer` ဖြင့် စတင်ပါ။

**၃။ ပတ်ဝန်းကျင် အပြောင်းအလဲများ ပြင်ဆင်ရန်** (`az login` လုပ်ပြီး `DefaultAzureCredential` မှ အတည်ပြုခြင်းအတွက်)

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Agent ကို Foundry hosted agent အဖြစ် run လုပ်တဲ့အခါ `FOUNDRY_PROJECT_ENDPOINT` ကို ပလက်ဖောင်းမှ အလိုအလျောက် ထည့်သွင်းပြီ ဖြစ်သည်။

**၄။ LangGraph agent ကို Responses protocol ဖြင့် ပြသရန်**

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

    # ChatOpenAI ဒီမှာ Foundry project ရဲ့ OpenAI ကိုက်ညီတဲ့ (Responses) endpoint ကို ပစ်မှတ်ထားပါတယ်။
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

ဒါကို တိုက်ရိုက် `python main.py` ဖြင့် run ပြီး `http://localhost:8088/responses` ထံ Responses request ပို့နိုင်ပါသည်။

**အဓိက အပြုအမူများ**

- **စကားဝိုင်းများ** - Clients များသည် `previous_response_id` သို့မဟုတ် `conversation` ID ထည့်ပေးကာ စကားဝိုင်းကို ဆက်လက်လုပ်ဆောင်သည်။ LangGraph checkpointer ဖြင့် graph ကို ကြိုတင် compile လုပ်ထားပါက Foundry သည် conversation state ကို checkpoint နှင့်ချိတ်ဆက်သည် (ထုတ်လုပ်မှုတွင် durable checkpointer ကို သုံးပါ၊ local စမ်းသပ်မှုတွင် `MemorySaver` သာလျှင် ပြေပါသည်)။
- **လူတစ်ဦးနှင့်အတူ ထိန်းချုပ်မှု** - LangGraph `interrupt()` ကို သုံးသော ကြိုတင် compile လုပ်ထားသည့် graph တွင် `ResponsesHostServer` သည် pending interrupt ကို Responses `function_call` / `mcp_approval_request` အဖြစ်ပြသပြီး clients များသည် သေချာသော `function_call_output` / `mcp_approval_response` ဖြင့် ပြန်လည်ဆက်လုပ်သည်။
- **Foundry တွင် ပြောင်းလဲ တင်သွင်းခြင်း** - Azure Developer CLI ကိုအသုံးပြုပါ (`azd ext install azure.ai.agents`, `azd ai agent init -m <manifest>`, `azd ai agent run` (local, Docker လိုအပ်သည်), နောက် `azd provision` နှင့် `azd deploy`)။ Hosted-agent သည် **Foundry Project Manager** အခန်းကဏ္ဍလိုအပ်သည်။

ဒီနမူနာအတွက် runnable version ကို [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) မှာ ကြည့်ရှုနိုင်သည်။ အပြည့်အစုံအတွက် (Invocations protocol, custom request schemas, troubleshooting) ကို [Host LangGraph agents as Foundry hosted agents](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents) မှ စုံစမ်းကြည့်ရှုနိုင်သည်။

## ကိုုဒ် နမူနာများ  

Microsoft Agent Framework အတွက် ကိုုဒ် နမူနာများကို ဒီ repository နက် `xx-python-agent-framework` နဲ့ `xx-dotnet-agent-framework` ဖိုင်တွေမှာ တွေ့နိုင်ပါသည်။

## Microsoft Agent Framework အကြောင်း စိတ်ဝင်စားစရာ ရှိသေးလား?

[Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) မှာ အခြားလေ့လာသူများနှင့် တွေ့ဆုံရန်၊ Office hours များတက်ရောက်ရန်နှင့် သင့် AI Agents နဲ့ပတ်သက်တဲ့ မေးခွန်းများကို ဖြေရှင်းနိုင်ပါသည်။
## ယခင်သင်ခန်းစာ

[AI Agents များအတွက် မှတ်ဉာဏ်](../13-agent-memory/README.md)

## နောက်တစ်ခန်းစာ

[ကွန်ပျူတာအသုံး Agents ဖန်တီးခြင်း (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->