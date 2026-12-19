# Microsoft Agent Framework ကို လေ့လာခြင်း

![Agent Framework](../../../translated_images/my/lesson-14-thumbnail.90df0065b9d234ee.webp)

### မိတ်ဆက်

ဤသင်ခန်းစာတွင် အောက်ပါတို့ကို လေ့လာမည်-

- Microsoft Agent Framework ၏ အဓိကလုပ်ဆောင်ချက်များနှင့် တန်ဖိုးကို နားလည်ခြင်း  
- Microsoft Agent Framework ၏ အဓိကသဘောတရားများကို လေ့လာခြင်း
- အဆင့်မြင့် MAF ပုံစံများ- Workflows၊ Middleware နှင့် Memory

## သင်ယူမှုရည်မှန်းချက်များ

ဤသင်ခန်းစာကို ပြီးဆုံးသောအခါ အောက်ပါတို့ကို လုပ်ဆောင်နိုင်မည်-

- Microsoft Agent Framework ကို အသုံးပြု၍ ထုတ်လုပ်ရေးအတွက် အသင့်ဖြစ်သော AI အေးဂျင့်များ တည်ဆောက်ခြင်း
- သင်၏ Agentic အသုံးပြုမှုအခြေအနေများတွင် Microsoft Agent Framework ၏ အဓိကလုပ်ဆောင်ချက်များကို အသုံးချခြင်း
- Workflows၊ Middleware နှင့် Observability အပါအဝင် အဆင့်မြင့်ပုံစံများကို အသုံးပြုခြင်း

## ကုဒ်နမူနာများ 

အတွက် ကုဒ်နမူနာများကို [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) ဤ repository ရှိ `xx-python-agent-framework` နှင့် `xx-dotnet-agent-framework` ဖိုင်များအောက်တွင် တွေ့နိုင်သည်။

## Microsoft Agent Framework ကို နားလည်ခြင်း

![Framework မိတ်ဆက်](../../../translated_images/my/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) သည် AI အေးဂျင့်များ တည်ဆောက်ရန် Microsoft ၏ ပေါင်းစည်းထားသော framework ဖြစ်သည်။ ထုတ်လုပ်ရေးနှင့် သုတေသနပတ်ဝန်းကျင် နှစ်မျိုးစလုံးတွင် တွေ့ရသော ကျယ်ပြန့်သည့် agentic အသုံးပြုမှုအခြေအနေများကို ကိုင်တွယ်နိုင်ရန် လိုက်လျောညီထွေမှု ပေးစွမ်းပြီး၊ ဥပမာများမှာ-

- **အစဉ်လိုက် အေးဂျင့် စီမံညှိနှိုင်းမှု** အဆင့်ဆင့်လုပ်ဆောင်ရသော workflow များ လိုအပ်သည့် အခြေအနေများတွင်။
- **တစ်ပြိုင်နက်တည်း စီမံညှိနှိုင်းမှု** အေးဂျင့်များက တစ်ချိန်တည်းတွင် လုပ်ငန်းများကို ပြီးမြောက်ရန် လိုအပ်သည့် အခြေအနေများတွင်။
- **အုပ်စုချတ် စီမံညှိနှိုင်းမှု** အေးဂျင့်များက လုပ်ငန်းတစ်ခုတည်းအတွက် အတူတကွ ပူးပေါင်းလုပ်ဆောင်နိုင်သည့် အခြေအနေများတွင်။
- **လွှဲပြောင်းပေးသည့် စီမံညှိနှိုင်းမှု** လုပ်ငန်းခွဲများ ပြီးစီးသည့်အခါ အေးဂျင့်များက လုပ်ငန်းကို အချင်းချင်း လွှဲပြောင်းပေးသည့် အခြေအနေများတွင်။
- **Magnetic စီမံညှိနှိုင်းမှု** မန်နေဂျာအေးဂျင့်က လုပ်ငန်းစာရင်းတစ်ခုကို ဖန်တီး၊ ပြင်ဆင်ပြီး လုပ်ငန်းပြီးမြောက်ရန် အေးဂျင့်ခွဲများ၏ ညှိနှိုင်းမှုကို ကိုင်တွယ်သည့် အခြေအနေများတွင်။

AI အေးဂျင့်များကို ထုတ်လုပ်ရေးပတ်ဝန်းကျင်တွင် အသုံးပြုနိုင်ရန် MAF တွင် အောက်ပါလုပ်ဆောင်ချက်များလည်း ပါဝင်သည်-

- **စောင့်ကြည့်လေ့လာနိုင်မှု** OpenTelemetry ကို အသုံးပြုခြင်းဖြင့် AI အေးဂျင့်၏ လုပ်ဆောင်ချက်တိုင်း၊ tool ခေါ်ယူမှု၊ စီမံညှိနှိုင်းမှုအဆင့်များ၊ ဆင်ခြင်တွေးခေါ်မှုစီးဆင်းပုံများနှင့် Microsoft Foundry dashboard များမှတစ်ဆင့် စွမ်းဆောင်ရည်စောင့်ကြည့်ခြင်းတို့ကို ကြည့်ရှုနိုင်သည်။
- **လုံခြုံရေး** အခန်းကဏ္ဍအခြေပြု ဝင်ရောက်ခွင့်၊ သီးသန့်ဒေတာကို ကိုင်တွယ်ခြင်းနှင့် တပ်ဆင်ပြီးသား အကြောင်းအရာဘေးကင်းရေးကဲ့သို့သော လုံခြုံရေးထိန်းချုပ်မှုများ ပါဝင်သည့် Microsoft Foundry တွင် အေးဂျင့်များကို တိုက်ရိုက်တင်ထားခြင်းဖြင့်။
- **တည်တံ့နိုင်မှု** အေးဂျင့် thread များနှင့် workflow များကို ခေတ္တရပ်၊ ပြန်စတင်နိုင်ပြီး အမှားများမှ ပြန်လည်နာလန်ထူနိုင်သောကြောင့် ပိုမိုကြာရှည်သည့် လုပ်ငန်းစဉ်များကို လုပ်ဆောင်နိုင်သည်။
- **ထိန်းချုပ်နိုင်မှု** လူသား၏ ခွင့်ပြုချက်လိုအပ်ကြောင်း လုပ်ငန်းများကို မှတ်သားထားနိုင်သည့် human-in-the-loop workflow များကို ပံ့ပိုးထားသည်။

Microsoft Agent Framework သည် အောက်ပါနည်းလမ်းများဖြင့် အပြန်အလှန် လိုက်ဖက်လုပ်ဆောင်နိုင်မှုကိုလည်း အလေးထားသည်-

- **Cloud အမျိုးအစားမရွေး အသုံးပြုနိုင်ခြင်း** အေးဂျင့်များကို container များ၊ on-premises ပတ်ဝန်းကျင်နှင့် မတူညီသော cloud အများအပြားတွင် လုပ်ဆောင်နိုင်သည်။
- **ပံ့ပိုးသူအမျိုးအစားမရွေး အသုံးပြုနိုင်ခြင်း** Azure OpenAI နှင့် OpenAI အပါအဝင် သင်နှစ်သက်ရာ SDK ဖြင့် အေးဂျင့်များကို ဖန်တီးနိုင်သည်။
- **ဖွင့်လှစ်စံနှုန်းများကို ပေါင်းစပ်အသုံးပြုခြင်း** အေးဂျင့်များသည် Agent-to-Agent ကဲ့သို့သော protocol များကို အသုံးပြုနိုင်သည်(A2A) နှင့် Model Context Protocol (MCP) တို့ဖြင့် အခြားအေးဂျင့်များနှင့် tool များကို ရှာဖွေကာ အသုံးပြုနိုင်သည်။
- **Plugin များနှင့် Connector များ** Microsoft Fabric၊ SharePoint၊ Pinecone နှင့် Qdrant ကဲ့သို့သော ဒေတာနှင့် memory ဝန်ဆောင်မှုများသို့ ချိတ်ဆက်နိုင်သည်။

Microsoft Agent Framework ၏ အဓိကသဘောတရားအချို့တွင် ဤလုပ်ဆောင်ချက်များကို မည်သို့အသုံးချထားသည်ကို ကြည့်ကြရအောင်။

သင်၏ Microsoft Agent Framework ကုဒ်ကို စက်တွင်းတွင် လုပ်ဆောင်ပါ၊ Microsoft Foundry တွင် hosted agent အဖြစ် ဖြန့်ချိပါ၊ သို့မဟုတ် Foundry prompt agent တစ်ခုနှင့် ချိတ်ဆက်ပါ။ Prompt agent ကို အသုံးပြုခြင်းဆိုသည်မှာ Foundry က ထိုအေးဂျင့်၏ စီမံညှိနှိုင်းမှုကို လုပ်ဆောင်ပေးခြင်းဖြစ်သည်။ Hosted agent အဖြစ် ဖြန့်ချိခြင်းဆိုသည်မှာ သင်၏ကုဒ်က စီမံညှိနှိုင်းမှုကို တာဝန်ယူပြီး Foundry က hosting ကို စီမံပေးခြင်းဖြစ်သည်။ ကြည့်ရှုရန် [သင်ခန်းစာ 02 တွင် Microsoft အေးဂျင့်အမျိုးအစားများကို တစ်ချက်ကြည့်ရန်](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) သင်ရွေးချယ်သော framework ကို runtime နှင့် hosting ရွေးချယ်မှုများမှ ခွဲခြားသိမြင်နိုင်သည်။

## Microsoft Agent Framework ၏ အဓိကသဘောတရားများ

### အေးဂျင့်များ

![Agent Framework](../../../translated_images/my/agent-components.410a06daf87b4fef.webp)

**အေးဂျင့်များ ဖန်တီးခြင်း**

အေးဂျင့်ဖန်တီးရန် inference ဝန်ဆောင်မှုကို သတ်မှတ်ခြင်း (LLM ပံ့ပိုးသူ)၊
AI အေးဂျင့် လိုက်နာရမည့် ညွှန်ကြားချက်များနှင့် သတ်မှတ်ပေးထားသော `name`.
သင်ခန်းစာအတွက် လိုအပ်သော dependency များကို ထည့်သွင်းပြီး Microsoft Foundry ပရောဂျက်ကို ပြင်ဆင်သတ်မှတ်ပါ
ကို အသုံးပြု၍ [သင်ခန်းစာ ပြင်ဆင်သတ်မှတ်မှု လမ်းညွှန်](../00-course-setup/README.md) မလုပ်ဆောင်မီ
ဤနမူနာများကို။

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

သီးခြား Azure OpenAI endpoint အတွက် [သင်ခန်းစာ 2 ၏ Azure OpenAI နမူနာ](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework တွင် OpenAI client နှစ်မျိုးလည်း ပါဝင်သည်။ ၎င်းတို့၏ ကွာခြားချက်မှာ ခေါ်ဆိုသည့်
API ဖြစ်သည်-

• **`OpenAIChatClient`**: ဤသင်ခန်းစာတွင် အေးဂျင့်များနှင့် tool များအတွက် အသုံးပြုသည့် ပိုမိုသစ်လွင်သော Responses API ကို အသုံးပြုသည်။

• **`OpenAIChatCompletionClient`**: ယခင်က အသုံးပြုခဲ့သော “စာတိုပို့၊ စာတိုပြန်ရ” ပုံစံ API ဖြစ်သည့် Chat Completions API ကို အသုံးပြုသည်။ ရှိပြီးသား app အများအပြားက ၎င်းကို ဆက်လက်အသုံးပြုနေဆဲဖြစ်သည်။

ဤသင်ခန်းစာတွင် client နှစ်မျိုးစလုံးသည် Microsoft Foundry ရှိ model deployment တစ်ခုနှင့် ချိတ်ဆက်သည်။ သင်သည်
၎င်းတို့ထံသို့ `azure_endpoint` နှင့် `credential`ကို ပေးပို့ပြီး၊ `AZURE_OPENAI_ENDPOINT` နှင့်
`AZURE_OPENAI_DEPLOYMENT` တန်ဖိုးများကို [သင်ခန်းစာ ပြင်ဆင်သတ်မှတ်မှု လမ်းညွှန်](../00-course-setup/README.md):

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

မည်သည့်တစ်ခုကို ရွေးရမည် မသေချာပါက `OpenAIChatClient`ကို ရွေးပါ။ `model` တန်ဖိုးသည်
သင်၏ Foundry deployment ၏ အမည်ဖြစ်သဖြင့်၊ ၎င်းသည်
[Foundry model အနားပေးမှု အချိန်ဇယား](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
ကို လိုက်နာပြီး OpenAI ၏ အချိန်ဇယားကို မလိုက်နာပါ။

OpenAI နှင့် ကိုက်ညီသော Chat Completions endpoint အတွက် ၎င်း၏ base URL နှင့် model ကို သတ်မှတ်ပါ။
ဤ [MiniMax](https://platform.minimaxi.com/) နမူနာအတွက်လည်း လိုအပ်သည် `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

A2A protocol ကို အသုံးပြုသည့် အဝေးမှအေးဂျင့်များအတွက် [သင်ခန်းစာ 11 ၏ A2A နမူနာ](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**အေးဂျင့်များကို လုပ်ဆောင်ခြင်း**

ကို အသုံးပြုပါ `agent.run()` တုံ့ပြန်မှုအပြည့်အစုံ ရရှိရန်။ ရောက်လာသည့်အတိုင်း အပ်ဒိတ်များကို လက်ခံရန်
အပေါ် ထပ်ခါတလဲလဲ လုပ်ဆောင်ပါ `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

အေးဂျင့်လုပ်ဆောင်မှုတစ်ခုစီတွင် အောက်ပါကဲ့သို့သော ပါရာမီတာများကို ပြင်ဆင်ရန် ရွေးချယ်စရာများလည်း ရှိနိုင်သည်- `max_tokens` အေးဂျင့်က အသုံးပြုမည့် `tools` ထိုအေးဂျင့် ခေါ်ဆိုနိုင်သည့် `model` အေးဂျင့်အတွက် အသုံးပြုမည့်

အသုံးပြုသူ၏ လုပ်ငန်းကို ပြီးမြောက်စေရန် သတ်မှတ်ထားသော model သို့မဟုတ် tool များ လိုအပ်သည့် အခြေအနေများတွင် ၎င်းသည် အသုံးဝင်သည်။

**Tool များ**

အေးဂျင့်ကို သတ်မှတ်သည့်အခါတွင်လည်း tool များကို သတ်မှတ်နိုင်သည်-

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

အေးဂျင့်ကို လုပ်ဆောင်သည့်အခါတွင်လည်း သတ်မှတ်နိုင်သည်-

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**အေးဂျင့်စက်ရှင်များ**

ကို အသုံးပြုပြီး `agent.create_session()` လုပ်ဆောင်မှုတိုင်းတွင် စက်ရှင်တစ်ခုတည်းကို ပေးပို့ကာ
အလှည့်များတစ်လျှောက် စကားဝိုင်းအခြေအနေကို ထိန်းသိမ်းထားပါ။ စက်ရှင်မပါဘဲ လုပ်ဆောင်ပါက နောက်ပိုင်းလုပ်ဆောင်မှုနှင့် အကြောင်းအရာကို မျှဝေမည်မဟုတ်ပါ။
။

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

ထို့နောက် စက်ရှင်ကို အမှတ်စဉ်ပြောင်း၍ နောင်တွင် အသုံးပြုရန် သိမ်းဆည်းနိုင်သည်-

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**အေးဂျင့် Middleware**

အေးဂျင့်များသည် အသုံးပြုသူ၏ လုပ်ငန်းများကို ပြီးမြောက်ရန် tool များနှင့် LLM များနှင့် အပြန်အလှန်လုပ်ဆောင်သည်။ အချို့အခြေအနေများတွင် ဤအပြန်အလှန်လုပ်ဆောင်မှုများအကြား လုပ်ဆောင်ချက်တစ်ခုကို လုပ်ဆောင်ရန် သို့မဟုတ် မှတ်တမ်းတင်ရန် လိုအပ်သည်။ အေးဂျင့် middleware က အောက်ပါနည်းလမ်းများဖြင့် ၎င်းကို လုပ်ဆောင်နိုင်စေသည်-

*Function Middleware*

ဤ middleware သည် အေးဂျင့်နှင့် ၎င်းခေါ်ဆိုမည့် function/tool အကြားတွင် လုပ်ဆောင်ချက်တစ်ခုကို လုပ်ဆောင်နိုင်စေသည်။ ဥပမာအားဖြင့် function ခေါ်ဆိုမှုကို မှတ်တမ်းတင်လိုသည့်အခါ အသုံးပြုနိုင်သည်။

အောက်ပါကုဒ်တွင် `next` နောက် middleware ကို ခေါ်မည်၊ သို့မဟုတ် တကယ့် function ကို ခေါ်မည်ဆိုသည်ကို သတ်မှတ်ပေးသည်။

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

ဤ middleware သည် အေးဂျင့်နှင့် LLM သို့ ပေးပို့သည့် တောင်းဆိုမှုများအကြား လုပ်ဆောင်ချက်တစ်ခုကို လုပ်ဆောင်ရန် သို့မဟုတ် မှတ်တမ်းတင်ရန် ခွင့်ပြုသည်။

ဤအရာတွင် အရေးကြီးသော အချက်အလက်များ ပါဝင်သည်၊ ဥပမာ `messages` AI ဝန်ဆောင်မှုသို့ ပေးပို့နေသော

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

**အေးဂျင့် Memory**

အပိုင်းတွင် [အေးဂျင့် Memory သင်ခန်းစာ](../13-agent-memory/README.md)memory က အရေးကြီးသည့်အကြောင်းရင်းကို သင်လေ့လာခဲ့သည်-
၎င်းက အေးဂျင့်ကို သင်ပြောထားသည့်အရာများ မှတ်မိစေသောကြောင့် သင်ထပ်ခါထပ်ခါ ပြောစရာမလိုတော့ပါ။
Microsoft Agent Framework တွင် memory အတွက် အခြေခံအစိတ်အပိုင်း သုံးခုရှိပြီး တစ်ခုစီသည်
ယခင်တစ်ခုအပေါ် အခြေခံထားသည်။ သုံးခုလုံးကို တစ်ပြိုင်နက် အသုံးပြုရန် မလိုပါ။ စက်ရှင်များဖြင့် စတင်ပြီး
သင့်အေးဂျင့် လိုအပ်လာသည့်အခါ အခြားအစိတ်အပိုင်းများကို ထည့်ပါ။

*စက်ရှင်များဖြင့် ကာလတို memory*

စကားဝိုင်းတစ်ခု၏ မှတ်တမ်းကို **စက်ရှင်** တစ်ခုက ထိန်းသိမ်းထားသည်။ သင်စကားပြောနေစဉ် အေးဂျင့်သုံးသည့် မှတ်စုစာအုပ်တစ်အုပ်လို စဉ်းစားကြည့်ပါ။
အထက်ပါ အေးဂျင့်စက်ရှင်များ အပိုင်းတွင် စက်ရှင်များကို တွေ့ခဲ့ပြီးဖြစ်သည်-

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

ထပ်မံပြင်ဆင်သတ်မှတ်ရန် မလိုပါ။ Agent Framework သည် စက်ရှင်ထဲရှိ စာတိုများကို သင့်အတွက်
တပ်ဆင်ပြီးသား **မှတ်တမ်းပံ့ပိုးသူ** (ဖြင့် သိမ်းဆည်းပေးသည်။ ၎င်းသည် စာတိုများကို တင်ယူပြီး သိမ်းဆည်းပေးသည့် အစိတ်အပိုင်းဖြစ်သည်။)
အမည်မှာ `InMemoryHistoryProvider`ဖြစ်သည်။ ဤမှတ်စုစာအုပ်သည် သင့်ပရိုဂရမ် လုပ်ဆောင်နေသည့်အချိန်အထိသာ ရှိနေမည်။

*စကားဝိုင်းတစ်ခုကို နောက်မှအသုံးပြုရန် သိမ်းဆည်းခြင်း*

သင့် app ပြန်လည်စတင်ပြီးနောက် စကားဝိုင်းကို ဆက်လုပ်ရန် စက်ရှင်ကို သိမ်းဆည်းပြီး ပြန်လည်တင်ယူပါ။
`to_dict()` စက်ရှင်နှင့် ၎င်း၏မှတ်တမ်းအပါအဝင် အရာအားလုံးကို JSON အဖြစ် သိမ်းဆည်းနိုင်သည့် ရိုးရိုးဒေတာအဖြစ် ပြောင်းပေးသည်-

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

ပြန်လည်ရယူထားသော စက်ရှင်တွင် အရင်က
စာတိုများ ကျန်ရှိနေသေးသောကြောင့် အေးဂျင့်က “Lisbon” ဟု ဖြေနိုင်သည်။ တကယ့် app တစ်ခုတွင် အများအားဖြင့် သိမ်းထားသော စက်ရှင်တစ်ခုစီကို အသုံးပြုသူတစ်ဦးစီအတွက် ဒေတာဘေ့စ်တွင် သိမ်းဆည်းမည်ဖြစ်ပြီး၊
local ဖိုင်တွင် သိမ်းဆည်းမည်မဟုတ်ပါ။

*Context provider များဖြင့် ရေရှည် memory*

တစ်ခါတစ်ရံ အေးဂျင့်တစ်ခုသည် စကားဝိုင်း *မတူညီသည့်* အကြားတွင် အချက်အလက်တစ်ခုကို မှတ်မိထားသင့်သည်၊ ဥပမာ
ခရီးသွားတစ်ဦး၏ အနှစ်သက်ဆုံးထိုင်ခုံဖြစ်သည်။ **Context provider** က ၎င်းကို ကိုင်တွယ်ပေးသည်။ ၎င်းသည် အေးဂျင့်လုပ်ဆောင်မှုတိုင်းတွင် Agent Framework က ခေါ်ဆိုသည့်
hook နှစ်ခုပါဝင်သော class အသေးစားတစ်ခုဖြစ်သည်-

• **`before_run`**: Model ကို မခေါ်မီ လုပ်ဆောင်သည်။ “ဤခရီးသွားသည် ပြတင်းပေါက်ဘက်ထိုင်ခုံကို နှစ်သက်သည်” ကဲ့သို့ အေးဂျင့် မှတ်မိထားသင့်သည့် အရာကို ထည့်ရန် အသုံးပြုပါ။

• **`after_run`**: Model က ပြန်ဖြေပြီးနောက် လုပ်ဆောင်သည်။ သိမ်းဆည်းထားသင့်သည့် အချက်အလက်အသစ်များကို ရှာဖွေရန် အသုံးပြုပါ။

နှစ်သက်မှုအမျိုးအစားတစ်ခုကို မှတ်မိထားသည့် provider အသေးစားတစ်ခုမှာ အောက်ပါအတိုင်းဖြစ်သည်-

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

၎င်းကို အသုံးပြုရန် provider ကို `as_agent()` နှင့် သင်ဖန်တီးထားသည့် `client` တူညီသော
ဤသင်ခန်းစာ၏အစတွင် ပေးခဲ့သည့်အရာနှင့်အတူ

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

ပေးပို့ပါ-
ဒုတိယလုပ်ဆောင်မှုသည် စက်ရှင်အသစ်ဖြင့် စတင်သဖြင့် ပထမစကားဝိုင်းကို မမြင်နိုင်ပါ။ သို့သော် `before_run` သိမ်းဆည်းထားသော နှစ်သက်မှုကို
ညွှန်ကြားချက်များထဲသို့ ထည့်ပေးထားသောကြောင့် အေးဂျင့်သည် ပြတင်းပေါက်ဘက်ထိုင်ခုံကို အကြံပြုနေဆဲဖြစ်သည်။ စက်ရှင်များလည်း ယခင်အတိုင်း ဆက်လက်အလုပ်လုပ်သည်- သင်ကိုယ်တိုင် မပေးထားပါက Agent Framework သည် ၎င်း၏
တပ်ဆင်ပြီးသား မှတ်တမ်းပံ့ပိုးသူကို အလိုအလျောက် ထည့်ပေးသည်။

ဤဥပမာတွင် အသုံးပြုသူအားလုံးအတွက် နှစ်သက်မှုများကို memory ထဲတွင် သိမ်းထားသည်။ သင်ယူရန်အတွက်တော့ အဆင်ပြေသည်။
တကယ့် app တစ်ခုတွင် ၎င်းတို့ကို ဒေတာဘေ့စ်၌ အသုံးပြုသူတစ်ဦးစီအလိုက် သိမ်းဆည်းသင့်သည်။ အဆင်သင့်အသုံးပြုနိုင်သော memory ဝန်ဆောင်မှုများကိုလည်း အလားတူ ချိတ်ဆက်နိုင်သည်။ ဥပမာ၊ ရွေးချယ်နိုင်သော
သည် `agent-framework-mem0` package (စာရေးသားချိန်တွင်
ကြိုတင်ထုတ်ဝေမှုအဆင့်ဖြစ်သည်) ကို ပံ့ပိုးပေးသည် `Mem0ContextProvider`၊ ၎င်းသည် memory များကို
[Mem0](../13-agent-memory/README.md#mem0).

**တွင် သိမ်းဆည်းသည်။**

ယုံကြည်စိတ်ချရပြီး ထိန်းသိမ်းပြုပြင်ရလွယ်ကူသော agentic စနစ်များ တည်ဆောက်ရန် Observability သည် အရေးကြီးသည်။ ပိုမိုကောင်းမွန်စွာ စောင့်ကြည့်လေ့လာနိုင်ရန် MAF သည် tracing နှင့် meter များ ပံ့ပိုးပေးဖို့ OpenTelemetry နှင့် ပေါင်းစပ်ထားသည်။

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

MAF တွင် လုပ်ငန်းတစ်ခု ပြီးမြောက်ရန် ကြိုတင်သတ်မှတ်ထားသော အဆင့်များပါဝင်သည့် workflow များရှိပြီး၊ ထိုအဆင့်များအတွင်း AI အေးဂျင့်များကို အစိတ်အပိုင်းများအဖြစ် ထည့်သွင်းနိုင်သည်။

Workflow များကို လုပ်ငန်းစဉ်စီးဆင်းမှုကို ပိုမိုကောင်းမွန်စွာ ထိန်းချုပ်ခွင့်ပေးသည့် အစိတ်အပိုင်းအမျိုးမျိုးဖြင့် ဖွဲ့စည်းထားသည်။ Workflow များသည် **အေးဂျင့်အများအပြား စီမံညှိနှိုင်းမှု** နှင့် **checkpointing** တို့ကိုလည်း ပံ့ပိုးပြီး workflow အခြေအနေများကို သိမ်းဆည်းနိုင်သည်။

Workflow တစ်ခု၏ အဓိကအစိတ်အပိုင်းများမှာ-

**Executor များ**

Executor များသည် ထည့်သွင်းစာတိုကို လက်ခံပြီး သတ်မှတ်ပေးထားသော လုပ်ငန်းများကို ဆောင်ရွက်ကာ ထွက်ရှိစာတိုကို ထုတ်ပေးသည်။ ၎င်းသည် ပိုမိုကြီးမားသော လုပ်ငန်းကို ပြီးမြောက်စေရန် workflow ကို ရှေ့ဆက်စေသည်။ Executor များသည် AI အေးဂျင့် သို့မဟုတ် စိတ်ကြိုက် logic ဖြစ်နိုင်သည်။

**Edge များ**

Workflow တစ်ခုအတွင်း စာတိုများ စီးဆင်းမည့်ပုံကို သတ်မှတ်ရန် Edge များကို အသုံးပြုသည်။ ၎င်းတို့မှာ-

*တိုက်ရိုက် Edge များ* Executor များအကြား တစ်ခုမှတစ်ခုသို့ ရိုးရှင်းစွာ ချိတ်ဆက်မှုများ-

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*အခြေအနေအလိုက် Edge များ* သတ်မှတ်ထားသော အခြေအနေတစ်ခု ပြည့်မီသည့်အခါ အသက်ဝင်သည်။ ဥပမာ ဟိုတယ်အခန်းများ မရနိုင်သည့်အခါ executor တစ်ခုက အခြားရွေးချယ်စရာများကို အကြံပြုနိုင်သည်။

*Switch-case Edge များ* သတ်မှတ်ထားသော အခြေအနေများအပေါ် မူတည်၍ စာတိုများကို မတူညီသော executor များထံ လမ်းကြောင်းပြောင်းပေးသည်။ ဥပမာ၊ ခရီးသွားဖောက်သည်တစ်ဦးတွင် ဦးစားပေးခွင့်ရှိပါက ၎င်းတို့၏လုပ်ငန်းများကို အခြား workflow တစ်ခုမှတစ်ဆင့် ကိုင်တွယ်နိုင်သည်။

*Fan-out Edge များ* စာတိုတစ်ခုကို ပစ်မှတ်အများအပြားထံ ပေးပို့သည်။

*Fan-in Edge များ* မတူညီသော executor များထံမှ စာတိုအများအပြားကို စုဆောင်းပြီး ပစ်မှတ်တစ်ခုထံ ပေးပို့သည်။

**ဖြစ်ရပ်များ**

Workflow များကို ပိုမိုကောင်းမွန်စွာ စောင့်ကြည့်လေ့လာနိုင်ရန် MAF တွင် လုပ်ဆောင်မှုဆိုင်ရာ တပ်ဆင်ပြီးသား event များ ပါဝင်သည်၊ ဥပမာ-

- `WorkflowStartedEvent`  Workflow လုပ်ဆောင်မှု စတင်သည်
- `WorkflowOutputEvent` Workflow က ရလဒ်တစ်ခု ထုတ်ပေးသည်
- `WorkflowErrorEvent` Workflow တွင် အမှားတစ်ခု ဖြစ်ပေါ်သည်
- `ExecutorInvokeEvent`  Executor က လုပ်ဆောင်မှု စတင်သည်
- `ExecutorCompleteEvent`  Executor က လုပ်ဆောင်မှု ပြီးဆုံးသည်
- `RequestInfoEvent` တောင်းဆိုမှုတစ်ခု ထုတ်ပေးသည်

## အဆင့်မြင့် MAF ပုံစံများ

အထက်ပါအပိုင်းများတွင် Microsoft Agent Framework ၏ အဓိကသဘောတရားများကို ဖော်ပြခဲ့သည်။ ပိုမိုရှုပ်ထွေးသော အေးဂျင့်များကို တည်ဆောက်လာသည်နှင့်အမျှ အောက်ပါအဆင့်မြင့်ပုံစံများကို စဉ်းစားနိုင်သည်-

- **Middleware ပေါင်းစပ်အသုံးပြုခြင်း**: Middleware handler အများအပြားကို အစဉ်လိုက် ချိတ်ဆက်ပါ (မှတ်တမ်းတင်ခြင်း၊ အထောက်အထားစစ်ဆေးခြင်း၊ နှုန်းကန့်သတ်ခြင်း) အေးဂျင့်၏ အပြုအမူကို အသေးစိတ်ထိန်းချုပ်ရန် function နှင့် chat middleware ကို အသုံးပြုပါ။
- **Workflow Checkpointing**: ကြာရှည်လုပ်ဆောင်ရသော အေးဂျင့်လုပ်ငန်းစဉ်များကို သိမ်းဆည်းပြီး ပြန်လည်စတင်ရန် workflow event များနှင့် serialization ကို အသုံးပြုပါ။
- **Tool ကို အခြေအနေအလိုက် ရွေးချယ်ခြင်း**: မေးခွန်းတစ်ခုစီအတွက် သက်ဆိုင်ရာ tool များကိုသာ ပြသရန် tool ဖော်ပြချက်များပေါ်တွင် RAG ကို MAF ၏ tool မှတ်ပုံတင်ခြင်းနှင့် ပေါင်းစပ်ပါ။
- **အေးဂျင့်အများအပြားအကြား လွှဲပြောင်းခြင်း**: အထူးပြုအေးဂျင့်များအကြား လုပ်ငန်းလွှဲပြောင်းမှုများကို စီမံညှိနှိုင်းရန် workflow edge များနှင့် အခြေအနေအလိုက် လမ်းကြောင်းသတ်မှတ်မှုကို အသုံးပြုပါ။

## LangChain ကို Hosting လုပ်ခြင်း / Microsoft Foundry ပေါ်ရှိ LangGraph အေးဂျင့်များ

Microsoft Agent Framework သည် **framework များအကြား အပြန်အလှန်အသုံးပြုနိုင်ပြီး** — MAF ဖြင့်ရေးသားထားသော agent များကိုသာ အသုံးပြုရမည်ဟု ကန့်သတ်မထားပါ။ သင့်တွင် **LangChain** သို့မဟုတ် **LangGraph**, ဖြင့် တည်ဆောက်ထားပြီးသား agent တစ်ခုရှိပါက ၎င်းကို **Microsoft Foundry hosted agent** အဖြစ် run လုပ်နိုင်သည်။ ထို့ကြောင့် Foundry က runtime၊ sessions၊ scaling၊ identity နှင့် protocol endpoints များကို သင့်အတွက် စီမံပေးနေစဉ် agent logic ကို LangGraph ထဲတွင်ပင် ဆက်ထားနိုင်သည်။

ဤလုပ်ဆောင်ချက်ကို `langchain_azure_ai.agents.hosting` ပက်ကေ့ချ်ဖြင့် ပြုလုပ်ပြီး ၎င်းသည် Foundry hosted agents များ အသုံးပြုသည့် protocol များအတိုင်း compiled LangGraph graph ကို ဖော်ထုတ်ပေးသည်။

**၁။ hosting အတွက် လိုအပ်သော အပိုပက်ကေ့ချ်ကို ထည့်သွင်းပါ:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

ဤ `hosting` အပိုပက်ကေ့ချ်သည် Foundry protocol libraries များကို ထည့်သွင်းပေးသည်- `azure-ai-agentserver-responses` (OpenAI နှင့် ကိုက်ညီသော `/responses` endpoint) နှင့် `azure-ai-agentserver-invocations` (အထွေထွေသုံး `/invocations` endpoint).

**၂။ hosting protocol တစ်ခုကို ရွေးချယ်ပါ:**

| Protocol | Host class | Endpoint | အသုံးပြုရန်အခြေအနေ |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | OpenAI နှင့် ကိုက်ညီသော chat၊ streaming၊ response history နှင့် conversation threading ကို လိုအပ်သည့်အခါ — စကားပြော agent များအတွက် အကြံပြုထားသော မူလရွေးချယ်မှုဖြစ်သည်။ |
| **Invocations** | `InvocationsHostServer` | `/invocations` | စိတ်ကြိုက် JSON ပုံစံ၊ webhook ပုံစံ endpoint သို့မဟုတ် စကားပြောဆိုမှုမဟုတ်သော processing ကို လိုအပ်သည့်အခါ။ |

Foundry တွင် agent ပုံစံဖန်တီးမှုအတွက် အဓိက API သည် **Responses API ဖြစ်သောကြောင့် agent အများစုအတွက်**, ဖြင့် စတင်ပါ။ `ResponsesHostServer` ကို အသုံးပြုပါ။

**၃။ ပတ်ဝန်းကျင် ကိန်းရှင်များကို ပြင်ဆင်သတ်မှတ်ပါ** (`az login` အရင်ဆုံး `DefaultAzureCredential` စစ်မှန်ကြောင်း အတည်ပြုနိုင်ရန်):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

နောက်ပိုင်းတွင် agent ကို Foundry ရှိ hosted agent အဖြစ် run သောအခါ platform က `FOUNDRY_PROJECT_ENDPOINT` ကို အလိုအလျောက် ထည့်သွင်းပေးသည်။

**၄။ LangGraph agent ကို Responses protocol မှတစ်ဆင့် ဖော်ထုတ်ပါ:**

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

၎င်းကို ဒေသတွင်းတွင် run လုပ်ရန် `python main.py`ပြီးနောက် Responses request တစ်ခုကို `http://localhost:8088/responses`.

**အဓိက လုပ်ဆောင်ပုံများ:**

- **Conversations**: Clients များသည် `previous_response_id` သို့မဟုတ် `conversation` ID ကို ပေးပို့ခြင်းဖြင့် conversation တစ်ခုကို ဆက်လက်လုပ်ဆောင်နိုင်သည်။ သင့် graph ကို LangGraph checkpointer ဖြင့် compile လုပ်ထားပါက Foundry သည် conversation state ကို checkpoint နှင့် ချိတ်ဆက်သတ်မှတ်သည် (ထုတ်လုပ်မှုပတ်ဝန်းကျင်တွင် အမြဲတမ်းသိမ်းဆည်းနိုင်သော checkpointer ကို အသုံးပြုပါ။ `MemorySaver` သည် ဒေသတွင်း စမ်းသပ်မှုအတွက် အဆင်ပြေသည်။).
- **လုပ်ဆောင်မှုအတွင်း လူပါဝင်စစ်ဆေးခြင်း**: သင့် graph တွင် LangGraph `interrupt()`, `ResponsesHostServer` ကို အသုံးပြုပါက ဆိုင်းငံ့နေသော interrupt ကို Responses `function_call` / `mcp_approval_request` item အဖြစ် ဖော်ပြပေးပြီး client များသည် ကိုက်ညီသော `function_call_output` / `mcp_approval_response`.
- **Foundry သို့ deploy လုပ်ခြင်း**: ဤဒေသတွင်း `ResponsesHostServer` ဥပမာသည် ၎င်းတစ်ခုတည်းဖြင့် Foundry deployment template မဟုတ်ပါ။ အမှန်တကယ် deploy လုပ်ရန် လက်ရှိ [hosted-agent quickstart](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent)ကို လိုက်နာပြီး ၎င်း၏ LangChain/LangGraph လမ်းကြောင်းကို ရွေးကာ ထိန်းသိမ်းပြုပြင်ထားသော [Foundry hosted-agent sample](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)ကို အသုံးပြုပါ။ Deployment ပြုလုပ်ရန် **Foundry Project Manager** role နှင့် အခြား project ကြိုတင်လိုအပ်ချက်များ လိုအပ်သည်။ အရင်းအမြစ်များ မတည်ဆောက်မီ template ကို ပြန်လည်သုံးသပ်ပါ။

ဤဥပမာ၏ ဒေသတွင်းတွင် run လုပ်နိုင်သော ဗားရှင်းကို [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py)တွင် တွေ့နိုင်သည်။ Invocations protocol၊ စိတ်ကြိုက် request schema များနှင့် ပြဿနာဖြေရှင်းခြင်းတို့ ပါဝင်သော LangGraph hosting လမ်းညွှန်အပြည့်အစုံကို [LangGraph agent များကို Foundry hosted agents အဖြစ် host လုပ်ခြင်း](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## ကုဒ်နမူနာများ 

Microsoft Agent Framework အတွက် ကုဒ်နမူနာများကို ဤ repository အတွင်းရှိ `xx-python-agent-framework` နှင့် `xx-dotnet-agent-framework` ဖိုင်များတွင် တွေ့နိုင်သည်။

## Microsoft Agent Framework နှင့်ပတ်သက်၍ မေးစရာများ ရှိသေးပါသလား။

ပါဝင်ရန် [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) သို့ ဝင်ရောက်ပြီး အခြားလေ့လာသူများနှင့် တွေ့ဆုံပါ၊ office hours များကို တက်ရောက်ပါ၊ သင်၏ AI Agents ဆိုင်ရာ မေးခွန်းများအတွက် အဖြေများ ရယူပါ။
## ယခင်သင်ခန်းစာ

[AI Agents အတွက် Memory](../13-agent-memory/README.md)

## နောက်သင်ခန်းစာ

[Computer Use Agents တည်ဆောက်ခြင်း (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->