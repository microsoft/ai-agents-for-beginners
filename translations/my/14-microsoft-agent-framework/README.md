# Microsoft Agent Framework ကို လေ့လာခြင်း

![Agent Framework](../../../translated_images/my/lesson-14-thumbnail.90df0065b9d234ee.webp)

### မိတ်ဆက်

ဤသင်ခန်းစာတွင် အောက်ပါတို့ကို လေ့လာပါမည်။

- Microsoft Agent Framework ကို နားလည်ခြင်း- အဓိကအင်္ဂါရပ်များနှင့် တန်ဖိုး  
- Microsoft Agent Framework ၏ အဓိကသဘောတရားများကို လေ့လာခြင်း
- အဆင့်မြင့် MAF ပုံစံများ- Workflows၊ Middleware နှင့် Memory

## သင်ယူမှုရည်မှန်းချက်များ

ဤသင်ခန်းစာကို ပြီးဆုံးသောအခါ အောက်ပါတို့ကို လုပ်ဆောင်နိုင်ပါမည်။

- Microsoft Agent Framework ကို အသုံးပြု၍ ထုတ်လုပ်မှုပတ်ဝန်းကျင်အတွက် အသင့်ဖြစ်သော AI Agent များ တည်ဆောက်ခြင်း
- သင်၏ Agentic အသုံးပြုမှုကိစ္စများတွင် Microsoft Agent Framework ၏ အဓိကအင်္ဂါရပ်များကို အသုံးချခြင်း
- Workflows၊ middleware နှင့် observability အပါအဝင် အဆင့်မြင့်ပုံစံများကို အသုံးပြုခြင်း

## ကုဒ်နမူနာများ 

ကုဒ်နမူနာများကို [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) ဤ repository အတွင်းရှိ `xx-python-agent-framework` နှင့် `xx-dotnet-agent-framework` ဖိုင်များတွင် တွေ့နိုင်ပါသည်။

## Microsoft Agent Framework ကို နားလည်ခြင်း

![Framework မိတ်ဆက်](../../../translated_images/my/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) သည် AI agent များ တည်ဆောက်ရန် Microsoft ၏ ပေါင်းစည်းထားသော framework ဖြစ်သည်။ ထုတ်လုပ်မှုပတ်ဝန်းကျင်နှင့် သုတေသနပတ်ဝန်းကျင်နှစ်မျိုးစလုံးတွင် တွေ့ရသော agent အသုံးပြုမှုကိစ္စ အမျိုးမျိုးကို ဖြေရှင်းနိုင်ရန် လိုက်လျောညီထွေရှိမှုကို ပေးစွမ်းပြီး၊ ၎င်းတို့တွင် အောက်ပါတို့ ပါဝင်သည်။

- **အစဉ်လိုက် Agent orchestration** အဆင့်လိုက် workflow များ လိုအပ်သည့် အခြေအနေများတွင်။
- **တစ်ပြိုင်နက်တည်း orchestration** Agent များက အလုပ်များကို တစ်ချိန်တည်း ပြီးမြောက်ရန် လိုအပ်သည့် အခြေအနေများတွင်။
- **အုပ်စုစကားဝိုင်း orchestration** Agent များက အလုပ်တစ်ခုတည်းတွင် အတူတကွ ပူးပေါင်းနိုင်သည့် အခြေအနေများတွင်။
- **လွှဲပြောင်းပေးသည့် Orchestration** လုပ်ငန်းခွဲများ ပြီးဆုံးသည်နှင့် Agent များက တစ်ဦးထံမှ တစ်ဦးသို့ အလုပ်ကို လွှဲပြောင်းပေးသည့် အခြေအနေများတွင်။
- **Magnetic Orchestration** မန်နေဂျာ agent တစ်ခုက အလုပ်စာရင်းကို ဖန်တီးပြင်ဆင်ပြီး အလုပ်ပြီးမြောက်စေရန် subagent များ၏ ညှိနှိုင်းဆောင်ရွက်မှုကို ကိုင်တွယ်သည့် အခြေအနေများတွင်။

AI Agent များကို ထုတ်လုပ်မှုပတ်ဝန်းကျင်တွင် အသုံးပြုနိုင်ရန် MAF တွင် အောက်ပါအင်္ဂါရပ်များလည်း ပါဝင်သည်။

- **စောင့်ကြည့်လေ့လာနိုင်မှု** OpenTelemetry ကို အသုံးပြုခြင်းဖြင့် AI Agent ၏ လုပ်ဆောင်ချက်တိုင်း—tool ခေါ်ယူမှု၊ orchestration အဆင့်များ၊ reasoning လုပ်ငန်းစဉ်များနှင့် Microsoft Foundry dashboard များမှတစ်ဆင့် စွမ်းဆောင်ရည်စောင့်ကြည့်ခြင်းအပါအဝင်။
- **လုံခြုံရေး** role-based access၊ သီးသန့်ဒေတာကို ကိုင်တွယ်မှုနှင့် ပါဝင်ပြီးသား အကြောင်းအရာလုံခြုံရေးတို့ကဲ့သို့ လုံခြုံရေးထိန်းချုပ်မှုများ ပါဝင်သည့် Microsoft Foundry တွင် agent များကို မူလအတိုင်း လက်ခံထားခြင်းဖြင့်။
- **ခံနိုင်ရည်ရှိမှု** Agent thread များနှင့် workflow များကို ခေတ္တရပ်တန့်ခြင်း၊ ပြန်လည်စတင်ခြင်းနှင့် အမှားများမှ ပြန်လည်ရယူခြင်းတို့ ပြုလုပ်နိုင်သောကြောင့် ရေရှည်လုပ်ဆောင်ရသည့် လုပ်ငန်းစဉ်များကို ဆောင်ရွက်နိုင်သည်။
- **ထိန်းချုပ်မှု** လူ၏ အတည်ပြုချက်လိုအပ်ကြောင်း အလုပ်များကို သတ်မှတ်မှတ်သားနိုင်သည့် human-in-the-loop workflow များကို ပံ့ပိုးထားသောကြောင့်။

Microsoft Agent Framework သည် အောက်ပါနည်းလမ်းများဖြင့် အပြန်အလှန်လုပ်ဆောင်နိုင်မှုကိုလည်း အလေးထားသည်။

- **Cloud အမျိုးအစားမရွေး အသုံးပြုနိုင်ခြင်း** - Agent များသည် container များ၊ ကိုယ်ပိုင်စက်ရုံတွင်းစနစ်များနှင့် မတူညီသော cloud အများအပြားတွင် လုပ်ဆောင်နိုင်သည်။
- **Provider အမျိုးအစားမရွေး အသုံးပြုနိုင်ခြင်း** - Azure OpenAI နှင့် OpenAI အပါအဝင် သင်နှစ်သက်ရာ SDK ဖြင့် Agent များကို ဖန်တီးနိုင်သည်။
- **ဖွင့်လှစ်စံနှုန်းများကို ပေါင်းစပ်အသုံးပြုခြင်း** - Agent များသည် Agent-to-Agent ကဲ့သို့သော protocol များကို(A2A) နှင့် Model Context Protocol (MCP) တို့ကို အသုံးပြု၍ အခြား agent များနှင့် tool များကို ရှာဖွေပြီး အသုံးပြုနိုင်သည်။
- **Plugin များနှင့် Connector များ** - Microsoft Fabric၊ SharePoint၊ Pinecone နှင့် Qdrant ကဲ့သို့သော ဒေတာနှင့် memory ဝန်ဆောင်မှုများသို့ ချိတ်ဆက်နိုင်သည်။

ဤအင်္ဂါရပ်များကို Microsoft Agent Framework ၏ အဓိကသဘောတရားအချို့တွင် မည်သို့အသုံးချထားသည်ကို ကြည့်ကြပါစို့။

Microsoft Agent Framework ကုဒ်ကို စက်တွင်းတွင် လုပ်ဆောင်နိုင်သည်၊ Microsoft Foundry တွင် hosted agent အဖြစ် တင်ပို့နိုင်သည်၊ သို့မဟုတ် Foundry prompt agent နှင့် ချိတ်ဆက်နိုင်သည်။ Prompt agent ကို အသုံးပြုပါက Foundry က ထို agent ၏ orchestration ကို လုပ်ဆောင်ပေးသည်။ Hosted agent အဖြစ် တင်ပို့ပါက သင့်ကုဒ်က orchestration ကို ထိန်းချုပ်ပြီး Foundry က hosting ကို စီမံပေးသည်။ ပြန်လည်ကြည့်ရှုပါ။ [သင်ခန်းစာ 02 တွင် Microsoft agent အမျိုးအစားများကို တစ်ချက်ကြည့်ခြင်း](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) သို့ ကြည့်၍ framework ရွေးချယ်မှုကို runtime နှင့် hosting ရွေးချယ်မှုများမှ သီးခြားခွဲခြားပါ။

## Microsoft Agent Framework ၏ အဓိကသဘောတရားများ

### Agent များ

![Agent Framework](../../../translated_images/my/agent-components.410a06daf87b4fef.webp)

**Agent များကို ဖန်တီးခြင်း**

Inference ဝန်ဆောင်မှုကို သတ်မှတ်ခြင်းဖြင့် Agent ကို ဖန်တီးသည်။ (LLM Provider)၊
AI Agent လိုက်နာရမည့် ညွှန်ကြားချက်များနှင့် သတ်မှတ်ပေးထားသော `name`.
သင်တန်းအတွက် လိုအပ်သော dependency များကို ထည့်သွင်းပြီး Microsoft Foundry ပရောဂျက်ကို ပြင်ဆင်သတ်မှတ်ပါ။
ကို အသုံးပြု၍ [သင်တန်း စတင်သတ်မှတ်မှု လမ်းညွှန်](../00-course-setup/README.md) ကို လိုက်နာပြီး
ဤဥပမာများကို မလုပ်ဆောင်မီ။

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

သီးခြား Azure OpenAI endpoint အတွက် [သင်ခန်းစာ 2 Azure OpenAI နမူနာ](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

ကို ကြည့်ပါ။ Agent Framework တွင် OpenAI client နှစ်မျိုးလည်း ပါဝင်သည်။ ၎င်းတို့၏ ကွာခြားချက်မှာ ခေါ်ဆိုသည့်
API ဖြစ်သည်။

• **`OpenAIChatClient`**: Responses API ကို အသုံးပြုသည်။ ဤသင်တန်းတွင် agent များနှင့် tool များအတွက် အသုံးပြုသည့် ပိုသစ်သော API ဖြစ်သည်။

• **`OpenAIChatCompletionClient`**: Chat Completions API ကို အသုံးပြုသည်။ “စာတိုများပို့ပြီး စာတစ်စောင်ပြန်လက်ခံခြင်း” ပုံစံရှိသည့်၊ ရှိပြီးသား app အများအပြားက ဆက်လက်အသုံးပြုနေသော API အဟောင်းဖြစ်သည်။

ဤသင်တန်းတွင် client နှစ်မျိုးစလုံးသည် Microsoft Foundry ရှိ model deployment တစ်ခုနှင့် ချိတ်ဆက်သည်။
၎င်းတို့ထံ `azure_endpoint` နှင့် `credential`တို့ကို ပေးပို့ပါ။ `AZURE_OPENAI_ENDPOINT` နှင့်
`AZURE_OPENAI_DEPLOYMENT` တို့၏ တန်ဖိုးများကို [သင်တန်း စတင်သတ်မှတ်မှု လမ်းညွှန်](../00-course-setup/README.md):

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

ဘယ်တစ်ခုကို ရွေးရမည် မသေချာပါက `OpenAIChatClient`ကို ရွေးပါ။ `model` တန်ဖိုးသည်
သင်၏ Foundry deployment ၏ အမည်ဖြစ်သောကြောင့်
[Foundry model အနားယူမှု အချိန်ဇယား](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
ကို လိုက်နာပြီး OpenAI ၏ အချိန်ဇယားကို မလိုက်နာပါ။

OpenAI နှင့် တွဲဖက်အသုံးပြုနိုင်သော Chat Completions endpoint အတွက် ၎င်း၏ base URL နှင့် model ကို သတ်မှတ်ပါ။
ဤ [MiniMax](https://platform.minimaxi.com/) ဥပမာတွင်လည်း အောက်ပါတို့ လိုအပ်သည်။ `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A protocol ကို အသုံးပြုသည့် အဝေးရှိ agent များအတွက် [သင်ခန်းစာ 11 A2A နမူနာ](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Agent များကို လုပ်ဆောင်ခြင်း**

တုံ့ပြန်မှုအပြည့်အစုံ ရယူရန် `agent.run()` ကို အသုံးပြုပါ။ ရောက်လာသည်နှင့် အပ်ဒိတ်များကို လက်ခံရယူရန်
ကို ထပ်ခါတလဲလဲ လှည့်ပတ်လုပ်ဆောင်ပါ။ `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Agent လုပ်ဆောင်မှုတစ်ခုစီတွင် အောက်ပါကဲ့သို့သော ပါရာမီတာများကို စိတ်ကြိုက်ပြင်ဆင်နိုင်သည့် ရွေးချယ်စရာများလည်း ပါဝင်နိုင်သည်။ `max_tokens` Agent က အသုံးပြုသည့် `tools` ထို agent ခေါ်ဆိုနိုင်သည့် `model` နှင့် agent အတွက် အသုံးပြုသည့်

တို့ဖြစ်သည်။ အသုံးပြုသူ၏ အလုပ်ကို ပြီးမြောက်ရန် သတ်မှတ်ထားသော model သို့မဟုတ် tool များ လိုအပ်သည့်အခါ ဤအရာသည် အသုံးဝင်သည်။

**Tool များ**

Agent ကို သတ်မှတ်သည့်အခါတွင်လည်း tool များကို သတ်မှတ်နိုင်သည်။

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

Agent ကို လုပ်ဆောင်သည့်အခါတွင်လည်း သတ်မှတ်နိုင်သည်။

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Agent Session များ**

ကို အသုံးပြုပြီး `agent.create_session()` လုပ်ဆောင်မှုတစ်ခုစီတွင် session တစ်ခုတည်းကို ဖြတ်သန်းပေးကာ
အလှည့်အပြောင်းများတစ်လျှောက် စကားဝိုင်းအခြေအနေကို ထိန်းသိမ်းပါ။ Session မပါဘဲ လုပ်ဆောင်ပါက နောက်ပိုင်းလုပ်ဆောင်မှုနှင့် အကြောင်းအရာကို မျှဝေမည်မဟုတ်ပါ။
။

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

ထို့နောက် session ကို နောင်အသုံးပြုရန် သိမ်းဆည်းနိုင်သည်။

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Agent Middleware**

Agent များသည် အသုံးပြုသူ၏ အလုပ်များကို ပြီးမြောက်ရန် tool များနှင့် LLM များနှင့် အပြန်အလှန်လုပ်ဆောင်သည်။ အချို့အခြေအနေများတွင် ဤအပြန်အလှန်လုပ်ဆောင်မှုကြားတွင် လုပ်ဆောင်မှုတစ်ခု လုပ်ဆောင်ရန် သို့မဟုတ် ခြေရာခံရန် လိုအပ်နိုင်သည်။ Agent middleware က အောက်ပါတို့မှတစ်ဆင့် ထိုသို့လုပ်ဆောင်နိုင်စေသည်။

*Function Middleware*

ဤ middleware သည် agent နှင့် ၎င်းခေါ်ဆိုမည့် function/tool ကြားတွင် လုပ်ဆောင်ချက်တစ်ခုကို လုပ်ဆောင်ခွင့်ပေးသည်။ ဥပမာအားဖြင့် function ခေါ်ဆိုမှုကို မှတ်တမ်းတင်လိုသည့်အခါ ၎င်းကို အသုံးပြုနိုင်သည်။

အောက်ပါကုဒ်တွင် `next` နောက် middleware ကို ခေါ်မည်လား၊ သို့မဟုတ် တကယ့် function ကို ခေါ်မည်လားဆိုသည်ကို သတ်မှတ်သည်။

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

ဤ middleware သည် agent နှင့် LLM ထံသို့ ပေးပို့သည့် တောင်းဆိုမှုများကြားတွင် လုပ်ဆောင်ချက်တစ်ခု လုပ်ဆောင်ရန် သို့မဟုတ် မှတ်တမ်းတင်ရန် ခွင့်ပြုသည်။

ဤတွင် အရေးကြီးသော အချက်အလက်များဖြစ်သည့် `messages` AI ဝန်ဆောင်မှုသို့ ပေးပို့နေသော အချက်အလက်များ ပါဝင်သည်။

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

တွင် [Agent Memory သင်ခန်းစာ](../13-agent-memory/README.md)ကို လေ့လာခဲ့ရာ memory သည် အရေးကြီးသည်။
၎င်းသည် agent ကို သင်ပြောထားသည့်အရာများကို မှတ်မိစေပြီး ထပ်ခါတလဲလဲ ပြောစရာမလိုစေပါ။
Microsoft Agent Framework တွင် memory အတွက် အခြေခံအစိတ်အပိုင်း သုံးမျိုးရှိပြီး တစ်ခုစီသည်
ယခင်တစ်ခုအပေါ် အခြေခံတည်ဆောက်ထားသည်။ သုံးခုလုံးကို တစ်ပြိုင်နက်သုံးရန် မလိုပါ။ Session များမှ စတင်ပြီး
သင့် agent လိုအပ်လာသောအခါ အခြားအစိတ်အပိုင်းများကို ထပ်ထည့်ပါ။

*Session များဖြင့် ရေတိုမှတ်ဉာဏ်*

A **session** တစ်ခုသည် စကားဝိုင်းတစ်ခု၏ မှတ်တမ်းကို သိမ်းထားသည်။ Agent က
စကားပြောနေစဉ် သိမ်းထားသည့် မှတ်စုစာအုပ်တစ်အုပ်လို စဉ်းစားပါ။ အထက်ပါ Agent Session များအပိုင်းတွင် session များကို လေ့လာခဲ့သည်။

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

ထပ်ဆောင်းပြင်ဆင်မှု မလိုအပ်ပါ။ Agent Framework သည် session အတွင်းရှိ စာတိုများကို
ပါဝင်ပြီးသား **မှတ်တမ်းပေးသူ** (စာတိုများကို ဖွင့်ယူပြီး သိမ်းဆည်းပေးသည့် အစိတ်အပိုင်း)
ဟုခေါ်သော `InMemoryHistoryProvider`ကို အသုံးပြု၍ သင့်အတွက် ထိန်းသိမ်းပေးသည်။ ဤမှတ်စုစာအုပ်သည် သင့်ပရိုဂရမ် လုပ်ဆောင်နေသရွေ့သာ ရှိသည်။

*စကားဝိုင်းကို နောင်အတွက် သိမ်းဆည်းခြင်း*

App ကို ပြန်စတင်ပြီးနောက် စကားဝိုင်းကို ဆက်လက်လုပ်ဆောင်ရန် session ကို သိမ်းဆည်းပြီး ပြန်ဖွင့်ပါ။
`to_dict()` session ကို ၎င်း၏ မှတ်တမ်းအပါအဝင် JSON အဖြစ် သိမ်းဆည်းနိုင်သော ရိုးရိုးဒေတာအဖြစ် ပြောင်းပေးသည်။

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

ပြန်လည်ရယူထားသော session တွင် ယခင်
စာတိုများ ကျန်ရှိနေသေးသောကြောင့် agent သည် “Lisbon” ဟု ဖြေနိုင်သည်။ တကယ့် app တစ်ခုတွင် ပုံမှန်အားဖြင့် session တစ်ခုစီကို ဒေသတွင်းဖိုင်တွင် သိမ်းမည့်အစား
ဒေတာဘေ့စ်တစ်ခုအတွင်း အသုံးပြုသူတစ်ဦးစီအတွက် သိမ်းဆည်းထားလေ့ရှိသည်။

*Context provider များဖြင့် ရေရှည်မှတ်ဉာဏ်*

တစ်ခါတစ်ရံ agent တစ်ခုသည် *မတူညီသော* စကားဝိုင်းများတစ်လျှောက် အချက်အလက်တစ်ခုကို မှတ်မိထားသင့်သည်။ ဥပမာ
ခရီးသွားတစ်ဦး၏ နှစ်သက်ရာထိုင်ခုံဖြစ်သည်။ **context provider** တစ်ခုက ၎င်းကို ကိုင်တွယ်ပေးသည်။ ၎င်းသည်
Agent Framework က လုပ်ဆောင်မှုတိုင်းတွင် ခေါ်ဆိုသည့် hook နှစ်ခုပါသော class အသေးစားတစ်ခုဖြစ်သည်။

• **`before_run`**: Model ကို မခေါ်မီ လုပ်ဆောင်သည်။ “ဤခရီးသွားသည် ပြတင်းပေါက်ဘက်ထိုင်ခုံကို နှစ်သက်သည်” ကဲ့သို့ agent မှတ်မိထားစေလိုသည့်အရာကို ထည့်ရန် အသုံးပြုပါ။

• **`after_run`**: Model က ပြန်ဖြေပြီးနောက် လုပ်ဆောင်သည်။ သိမ်းဆည်းထားသင့်သော အချက်အလက်အသစ်များကို ရှာဖွေရန် အသုံးပြုပါ။

အကြိုက်တစ်မျိုးကို မှတ်မိနိုင်သည့် provider အသေးစားတစ်ခုကို ဤတွင် ဖော်ပြထားသည်။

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

၎င်းကို အသုံးပြုရန် provider ကို `as_agent()` သင်ခန်းစာ၏ `client` အစတွင် ဖန်တီးခဲ့သော
နှင့်အတူ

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

ပေးပို့ပါ။ ဒုတိယအကြိမ် လုပ်ဆောင်မှုသည် session အသစ်တစ်ခုဖြင့် စတင်သောကြောင့် ပထမစကားဝိုင်းကို မမြင်နိုင်ပါ။ သို့သော်
agent သည် ပြတင်းပေါက်ဘက်ထိုင်ခုံကို ဆက်လက်အကြံပြုနိုင်သည်။ အကြောင်းမှာ `before_run` က သိမ်းဆည်းထားသော အကြိုက်ကို
၎င်း၏ ညွှန်ကြားချက်များထဲသို့ ထည့်သွင်းပေးသောကြောင့်ဖြစ်သည်။ Session များသည် ယခင်အတိုင်းပင် ဆက်လက်လုပ်ဆောင်သည်။ သင်ကိုယ်တိုင် မပေးထားလျှင် Agent Framework သည်
ပါဝင်ပြီးသား မှတ်တမ်းပေးသူကို အလိုအလျောက် ထည့်သွင်းပေးသည်။

ဤဥပမာတွင် အသုံးပြုသူအားလုံး၏ အကြိုက်များကို memory ထဲတွင် သိမ်းထားသည်။ သင်ယူလေ့လာရန်အတွက်တော့ အဆင်ပြေသည်။
တကယ့် app တစ်ခုတွင် အသုံးပြုသူတစ်ဦးစီအလိုက် ဒေတာဘေ့စ်ထဲတွင် သိမ်းဆည်းမည်ဖြစ်သည်။ အသင့်သုံး memory ဝန်ဆောင်မှုများကိုလည်း အလားတူ ချိတ်ဆက်နိုင်သည်။ ဥပမာ၊ ရွေးချယ်အသုံးပြုနိုင်သော
package `agent-framework-mem0` သည် (စာရေးချိန်တွင် ကြိုတင်ထုတ်ဝေမှုဖြစ်ပြီး
ရေးသားချိန်၌) ကို ပံ့ပိုးပေးသည်။ ၎င်းသည် memory များကို `Mem0ContextProvider`တွင် သိမ်းဆည်းသည်။
[Mem0](../13-agent-memory/README.md#mem0).

**Agent များကို စောင့်ကြည့်လေ့လာနိုင်မှု**

ယုံကြည်စိတ်ချရပြီး ထိန်းသိမ်းပြုပြင်ရလွယ်ကူသော agentic စနစ်များ တည်ဆောက်ရာတွင် စောင့်ကြည့်လေ့လာနိုင်မှုသည် အရေးကြီးသည်။ ပိုမိုကောင်းမွန်စွာ စောင့်ကြည့်လေ့လာနိုင်ရန် MAF သည် tracing နှင့် meter များ ပံ့ပိုးပေးသည့် OpenTelemetry နှင့် ပေါင်းစပ်ထားသည်။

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

MAF တွင် အလုပ်တစ်ခုကို ပြီးမြောက်စေရန် ကြိုတင်သတ်မှတ်ထားသော အဆင့်များပါဝင်သည့် workflow များရှိပြီး၊ ထိုအဆင့်များတွင် AI agent များကို အစိတ်အပိုင်းများအဖြစ် ထည့်သွင်းထားသည်။

Workflow များကို လုပ်ဆောင်မှုစီးဆင်းမှုကို ပိုမိုကောင်းမွန်စွာ ထိန်းချုပ်နိုင်စေသည့် အစိတ်အပိုင်းအမျိုးမျိုးဖြင့် ဖွဲ့စည်းထားသည်။ Workflow များက အောက်ပါတို့ကိုလည်း လုပ်ဆောင်နိုင်စေသည်။ **multi-agent orchestration** နှင့် **checkpointing** တို့ကို အသုံးပြု၍ workflow အခြေအနေများကို သိမ်းဆည်းခြင်း။

Workflow တစ်ခု၏ အဓိကအစိတ်အပိုင်းများမှာ အောက်ပါတို့ဖြစ်သည်။

**Executor များ**

Executor များသည် အဝင်စာတိုများကို လက်ခံပြီး ၎င်းတို့အတွက် သတ်မှတ်ထားသော အလုပ်များကို လုပ်ဆောင်ကာ အထွက်စာတိုတစ်ခုကို ထုတ်ပေးသည်။ ၎င်းက ပိုမိုကြီးမားသော အလုပ်တစ်ခုကို ပြီးမြောက်ရန် workflow ကို ရှေ့ဆက်စေသည်။ Executor များသည် AI agent သို့မဟုတ် စိတ်ကြိုက် logic ဖြစ်နိုင်သည်။

**Edge များ**

Edge များကို workflow တစ်ခုအတွင်း စာတိုများ စီးဆင်းမည့်လမ်းကြောင်းကို သတ်မှတ်ရန် အသုံးပြုသည်။ ၎င်းတို့မှာ အောက်ပါအမျိုးအစားများ ဖြစ်နိုင်သည်။

*တိုက်ရိုက် Edge များ* - Executor များအကြား တစ်ခုမှတစ်ခုသို့ ရိုးရှင်းစွာ ချိတ်ဆက်မှုများ။

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*အခြေအနေအလိုက် Edge များ* - သတ်မှတ်ထားသော အခြေအနေတစ်ခု ပြည့်မီပြီးနောက် အသက်ဝင်သည်။ ဥပမာ ဟိုတယ်အခန်းများ မရနိုင်သည့်အခါ executor တစ်ခုက အခြားရွေးချယ်စရာများကို အကြံပြုနိုင်သည်။

*Switch-case Edge များ* - သတ်မှတ်ထားသော အခြေအနေများအပေါ် မူတည်၍ စာတိုများကို မတူညီသော executor များထံ လမ်းကြောင်းခွဲပို့သည်။ ဥပမာ၊ ဦးစားပေးဝင်ရောက်ခွင့်ရှိသော ခရီးသွားဖောက်သည်တစ်ဦး၏ အလုပ်များကို အခြား workflow တစ်ခုမှတစ်ဆင့် ကိုင်တွယ်မည်ဆိုပါက။

*Fan-out Edge များ* - စာတိုတစ်ခုကို ပစ်မှတ်အများအပြားထံ ပေးပို့သည်။

*Fan-in Edge များ* - မတူညီသော executor များထံမှ စာတိုအများအပြားကို စုစည်းပြီး ပစ်မှတ်တစ်ခုထံ ပေးပို့သည်။

**Event များ**

တစ်ခုစီရှိ `event.type` ကို စစ်ဆေးပြီး `WorkflowEvent` ဖြစ်ပျက်ခဲ့သည်ကို ကြည့်ပါ။

- `started` - Workflow လုပ်ဆောင်မှု စတင်သည်။
- `output` - Workflow သည် အထွက်တစ်ခုကို ထုတ်ပေးသည်။ `event.data`
- `failed` - Workflow သည် အမှားတစ်ခုဖြင့် ရပ်တန့်သည်။
- `executor_invoked` - Executor တစ်ခုသည် လုပ်ဆောင်မှုကို စတင်သည်။
- `executor_completed` - Executor တစ်ခုသည် လုပ်ဆောင်မှုကို ပြီးဆုံးသည်။
- `request_info` - Executor တစ်ခုသည် အချက်အလက်ထည့်သွင်းရန် တောင်းဆိုသည်။ အဖြေကို ပေးပို့ရန် `event.request_id` ကို အသုံးပြုပါ။

## အဆင့်မြင့် MAF ပုံစံများ

အထက်ပါအပိုင်းများတွင် Microsoft Agent Framework ၏ အဓိကသဘောတရားများကို ဖော်ပြထားသည်။ ပိုမိုရှုပ်ထွေးသော agent များ တည်ဆောက်လာသည်နှင့်အမျှ အောက်ပါအဆင့်မြင့်ပုံစံများကို ထည့်သွင်းစဉ်းစားပါ။

- **Middleware များကို ပေါင်းစပ်ခြင်း**: Middleware handler အများအပြားကို ချိတ်ဆက်ပါ။ (မှတ်တမ်းတင်ခြင်း၊ အထောက်အထားစစ်ဆေးခြင်း၊ နှုန်းကန့်သတ်ခြင်း) တို့ကို function middleware နှင့် chat middleware တို့ဖြင့် အသုံးပြုပြီး agent ၏ အပြုအမူကို အသေးစိတ်ထိန်းချုပ်ပါ။
- **Workflow Checkpointing**: ကြာရှည်လုပ်ဆောင်ရသည့် agent လုပ်ငန်းစဉ်များကို သိမ်းဆည်းပြီး ပြန်လည်စတင်ရန် workflow event များနှင့် serialization ကို အသုံးပြုပါ။
- **Tool ကို အပြောင်းအလဲရှိစွာ ရွေးချယ်ခြင်း**: မေးမြန်းမှုတစ်ခုစီအတွက် သက်ဆိုင်ရာ tool များကိုသာ ဖော်ပြရန် tool ဖော်ပြချက်များအပေါ် RAG နှင့် MAF ၏ tool မှတ်ပုံတင်ခြင်းကို ပေါင်းစပ်ပါ။
- **Agent အများအပြားအကြား လွှဲပြောင်းခြင်း**: အထူးပြု agent များအကြား လွှဲပြောင်းမှုများကို စီမံရန် workflow edge များနှင့် အခြေအနေအလိုက် လမ်းကြောင်းခွဲခြင်းကို အသုံးပြုပါ။

## LangChain ကို Hosting လုပ်ခြင်း / Microsoft Foundry ပေါ်ရှိ LangGraph Agent များ

Microsoft Agent Framework သည် **ဖရိမ်ဝေါ့ခ်များအကြား အပြန်အလှန်အသုံးပြုနိုင်သော** ဖြစ်သောကြောင့် MAF ဖြင့်ရေးသားထားသော agent များကိုသာ အသုံးပြုရန် ကန့်သတ်ထားခြင်းမရှိပါ။ သင့်တွင် **LangChain** သို့မဟုတ် **LangGraph**, ဖြင့် တည်ဆောက်ထားသော agent တစ်ခုရှိပြီးသားဆိုလျှင် ၎င်းကို **Microsoft Foundry တွင် လက်ခံဆောင်ရွက်ပေးသော agent** အဖြစ် လုပ်ဆောင်နိုင်ပါသည်။ ထိုအခါ သင့် agent ၏ logic ကို LangGraph တွင်ပင် ထားရှိနိုင်ပြီး runtime၊ session များ၊ scaling၊ identity နှင့် protocol endpoint များကို Foundry က သင့်အတွက် စီမံပေးမည်ဖြစ်သည်။

ဤသို့ပြုလုပ်ရန် `langchain_azure_ai.agents.hosting` ပက်ကေ့ဂျ်ကို အသုံးပြုသည်။ ၎င်းက Foundry တွင် လက်ခံဆောင်ရွက်ပေးသော agent များ အသုံးပြုသည့် တူညီသော protocol များမှတစ်ဆင့် compiled LangGraph graph ကို ဖော်ထုတ်ပေးသည်။

**၁။ hosting အပိုပစ္စည်းကို ထည့်သွင်းပါ:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

ဤ `hosting` အပိုပစ္စည်းသည် Foundry protocol library များကို ထည့်သွင်းပေးသည်။ `azure-ai-agentserver-responses` (OpenAI နှင့် ကိုက်ညီသော `/responses` endpoint) နှင့် `azure-ai-agentserver-invocations` (ယေဘုယျသုံး `/invocations` endpoint).

**၂။ hosting protocol ကို ရွေးချယ်ပါ:**

| Protocol | Host class | Endpoint | အသုံးပြုရန်အချိန် |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | OpenAI နှင့် ကိုက်ညီသော chat၊ streaming၊ response history နှင့် conversation thread များကို လိုအပ်ပါက အသုံးပြုပါ — စကားပြောအခြေပြု agent များအတွက် အကြံပြုထားသော မူလရွေးချယ်မှုဖြစ်သည်။ |
| **Invocations** | `InvocationsHostServer` | `/invocations` | စိတ်ကြိုက် JSON ပုံစံ၊ webhook ပုံစံ endpoint သို့မဟုတ် စကားပြောခြင်းမဟုတ်သော လုပ်ဆောင်မှုများ လိုအပ်ပါက အသုံးပြုပါ။ |

အကြောင်းမှာ **Responses API သည် Foundry တွင် agent ပုံစံဖွံ့ဖြိုးတည်ဆောက်မှုအတွက် အဓိက API ဖြစ်သောကြောင့်**, အများစုသော agent များအတွက် `ResponsesHostServer` ဖြင့် စတင်ပါ။

**၃။ ပတ်ဝန်းကျင်ပြောင်းလဲကိန်းများကို သတ်မှတ်ပါ** (`az login` ဦးစွာ `DefaultAzureCredential` အထောက်အထားစိစစ်မှု ပြုလုပ်နိုင်စေရန်):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

နောက်ပိုင်းတွင် agent သည် Foundry ရှိ လက်ခံဆောင်ရွက်ပေးသော agent အဖြစ် လုပ်ဆောင်သည့်အခါ platform က `FOUNDRY_PROJECT_ENDPOINT` ကို အလိုအလျောက် ထည့်သွင်းပေးသည်။

**၄။ Responses protocol မှတစ်ဆင့် LangGraph agent ကို ဖော်ထုတ်ပါ:**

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

၎င်းကို စက်တွင်းတွင် `python main.py`ဖြင့် လုပ်ဆောင်ပြီးနောက် `http://localhost:8088/responses`.

**သို့ Responses တောင်းဆိုချက်တစ်ခု ပေးပို့ပါ။:**

- **Conversation များ**: Client များသည် `previous_response_id` သို့မဟုတ် `conversation` ID ကို ပေးပို့ခြင်းဖြင့် conversation တစ်ခုကို ဆက်လက်လုပ်ဆောင်နိုင်သည်။ သင့် graph ကို LangGraph checkpointer ဖြင့် compile လုပ်ထားပါက Foundry သည် conversation state ကို checkpoint နှင့် ချိတ်ဆက်ပေးသည်။ (ထုတ်လုပ်မှုလုပ်ငန်းများတွင် တည်မြဲသော checkpointer ကို အသုံးပြုပါ။ `MemorySaver` စက်တွင်း စမ်းသပ်မှုအတွက် သင့်လျော်သည်။).
- **လုပ်ဆောင်နေစဉ် လူ၏ဝင်ရောက်စွက်ဖက်မှု**: သင့် graph တွင် LangGraph ကို အသုံးပြုထားပါက `interrupt()`, `ResponsesHostServer` ဆိုင်းငံ့နေသော interrupt ကို Responses `function_call` / `mcp_approval_request` item အဖြစ် ဖော်ပြပေးပြီး၊ client များသည် ကိုက်ညီသော `function_call_output` / `mcp_approval_response`.
- **ဖြင့် ပြန်လည်စတင်နိုင်သည်။**: ဤစက်တွင်း `ResponsesHostServer` ဥပမာသည် တစ်ခုတည်းဖြင့် Foundry deployment template မဟုတ်ပါ။ အမှန်တကယ် deploy လုပ်ရန် လက်ရှိ [လက်ခံဆောင်ရွက်ပေးသော agent အမြန်စတင်လမ်းညွှန်](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)ကို လိုက်နာပါ၊ ၎င်း၏ LangChain/LangGraph လမ်းကြောင်းကို ရွေးချယ်ပြီး ထိန်းသိမ်းပြုပြင်ထားသော [Foundry hosted-agent နမူနာ](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)ကို အသုံးပြုပါ။ Deployment အတွက် **Foundry Project Manager** role နှင့် အခြား project ကြိုတင်လိုအပ်ချက်များ လိုအပ်သည်။ အရင်းအမြစ်များ မစီမံမီ template ကို ပြန်လည်သုံးသပ်ပါ။

ဤဥပမာ၏ စက်တွင်းတွင် လုပ်ဆောင်နိုင်သော ဗားရှင်းကို [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py)တွင် ရရှိနိုင်သည်။ Invocations protocol၊ စိတ်ကြိုက်တောင်းဆိုမှုပုံစံများနှင့် ပြဿနာဖြေရှင်းခြင်းအပါအဝင် LangGraph hosting လမ်းညွှန်အပြည့်အစုံအတွက် [LangGraph agent များကို Foundry တွင် လက်ခံဆောင်ရွက်ပေးသော agent များအဖြစ် လက်ခံဆောင်ရွက်ပေးခြင်း](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## ကုဒ်နမူနာများ 

Microsoft Agent Framework အတွက် ကုဒ်နမူနာများကို ဤ repository အတွင်း `xx-python-agent-framework` နှင့် `xx-dotnet-agent-framework` ဖိုင်များတွင် တွေ့နိုင်သည်။

## Microsoft Agent Framework နှင့်ပတ်သက်၍ မေးခွန်းများ ထပ်မံရှိပါသလား။

အခြားသင်ယူသူများနှင့် တွေ့ဆုံရန်၊ office hour များတွင် ပါဝင်ရန်နှင့် သင်၏ AI Agent များဆိုင်ရာ မေးခွန်းများအတွက် အဖြေများရယူရန် [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) သို့ ဝင်ရောက်ပါ။
## ယခင်သင်ခန်းစာ

[AI Agent များအတွက် Memory](../13-agent-memory/README.md)

## နောက်သင်ခန်းစာ

[Computer Use Agent များ တည်ဆောက်ခြင်း (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->