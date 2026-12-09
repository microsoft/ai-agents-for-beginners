[![AI Agent Frameworks များကို လေ့လာခြင်း](../../../translated_images/my/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(ဤသင်ခန်းစာ၏ ဗီဒီယိုကို ကြည့်ရန် အပေါ်ကပုံကို နှိပ်ပါ)_

# AI Agent Frameworks များကို လေ့လာခြင်း

AI agent framework များသည် AI agent များကို ဖန်တီးခြင်း၊ အသုံးပြုခြင်းနှင့် စီမံခန့်ခွဲခြင်းတို့ကို ရိုးရှင်းစေရန် ဒီဇိုင်းထုတ်ထားသော ဆော့ဖ်ဝဲပလက်ဖောင်းများ ဖြစ်သည်။ ဤ framework များတွင် ကြိုတင်တည်ဆောက်ထားသော အစိတ်အပိုင်းများ၊ abstraction များနှင့် ကိရိယာများ ပါဝင်ပြီး ရှုပ်ထွေးသော AI စနစ်များ တည်ဆောက်ခြင်းကို ပိုမိုလွယ်ကူစေသည်။

ဤ framework များသည် AI agent တည်ဆောက်ရာတွင် ကြုံတွေ့ရလေ့ရှိသော စိန်ခေါ်မှုများအတွက် စံသတ်မှတ်ထားသည့် နည်းလမ်းများကို ပံ့ပိုးပေးခြင်းဖြင့် developer များကို ၎င်းတို့၏ application ၏ ထူးခြားသည့်အပိုင်းများအပေါ် အာရုံစိုက်နိုင်စေသည်။ ၎င်းတို့သည် AI စနစ်များ တည်ဆောက်ရာတွင် ချဲ့ထွင်နိုင်မှု၊ လက်လှမ်းမီနိုင်မှုနှင့် ထိရောက်မှုကို မြှင့်တင်ပေးသည်။

## မိတ်ဆက် 

ဤသင်ခန်းစာတွင် အောက်ပါတို့ကို လေ့လာမည်-

- AI Agent Framework များဆိုသည်မှာ အဘယ်နည်း၊ developer များအား မည်သည့်အရာများ လုပ်ဆောင်နိုင်စေသနည်း။
- အဖွဲ့များသည် agent ၏ စွမ်းဆောင်ရည်များကို လျင်မြန်စွာ နမူနာဖန်တီးခြင်း၊ အကြိမ်ကြိမ်ပြင်ဆင်ခြင်းနှင့် တိုးတက်ကောင်းမွန်စေခြင်းတို့အတွက် ၎င်းတို့ကို မည်သို့အသုံးပြုနိုင်သနည်း။
- Microsoft က ဖန်တီးထားသော framework များနှင့် ကိရိယာများ (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> နှင့် <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- ကျွန်ုပ်၏ လက်ရှိ Azure ဂေဟစနစ်မှ ကိရိယာများကို တိုက်ရိုက်ပေါင်းစည်းနိုင်ပါသလား၊ သို့မဟုတ် သီးခြားဖြေရှင်းချက်များ လိုအပ်ပါသလား။
- Microsoft Foundry Agent Service ဆိုသည်မှာ အဘယ်နည်း၊ ၎င်းက ကျွန်ုပ်ကို မည်သို့ကူညီပေးသနည်း။
- မည်သည့် Microsoft agent အမျိုးအစားများက သင့်လိုအပ်ချက်နှင့် ကိုက်ညီသနည်း၊ Microsoft Copilot harness ၏ (အစမ်းသုံးဗားရှင်း) သည် runtime ကို မည်သို့ပြောင်းလဲစေသနည်း။

## သင်ယူမှုရည်မှန်းချက်များ

ဤသင်ခန်းစာ၏ ရည်မှန်းချက်များမှာ အောက်ပါတို့ကို နားလည်စေရန် ကူညီပေးရန် ဖြစ်သည်-

- AI ဖွံ့ဖြိုးတည်ဆောက်မှုတွင် AI Agent Framework များ၏ အခန်းကဏ္ဍ။
- ဉာဏ်ရည်မြင့် agent များ တည်ဆောက်ရန် AI Agent Framework များကို မည်သို့အသုံးချရမည်။
- AI Agent Framework များက ပံ့ပိုးပေးသော အဓိကစွမ်းရည်များ။
- Microsoft Agent Framework နှင့် Microsoft Foundry Agent Service တို့၏ ကွာခြားချက်များ။
- Orchestration နှင့် runtime ကို မည်သူက ပိုင်ဆိုင်စီမံသည်ကို အခြေခံ၍ Microsoft agent အမျိုးအစားများကို မည်သို့ရွေးချယ်ရမည်၊ ထို့အပြင် agent အမျိုးအစားနှင့် Microsoft Copilot harness တို့ကို မည်သို့ခွဲခြားရမည်။ (အစမ်းသုံးဗားရှင်း).

## AI Agent Framework များဆိုသည်မှာ အဘယ်နည်း၊ developer များအား မည်သည့်အရာများ လုပ်ဆောင်နိုင်စေသနည်း။

ရိုးရာ AI Framework များသည် သင့်အက်ပ်များထဲသို့ AI ပေါင်းစည်းရန်နှင့် အောက်ပါနည်းလမ်းများဖြင့် ၎င်းတို့ကို ပိုမိုကောင်းမွန်စေရန် ကူညီနိုင်သည်-

- **စိတ်ကြိုက်ပြင်ဆင်ခြင်း**: AI သည် အသုံးပြုသူ၏ အပြုအမူနှင့် နှစ်သက်မှုများကို ဆန်းစစ်ကာ စိတ်ကြိုက်အကြံပြုချက်များ၊ အကြောင်းအရာများနှင့် အတွေ့အကြုံများကို ပေးနိုင်သည်။
ဥပမာ- Netflix ကဲ့သို့သော streaming ဝန်ဆောင်မှုများသည် ကြည့်ရှုခဲ့သည့်မှတ်တမ်းအပေါ် အခြေခံ၍ ရုပ်ရှင်နှင့် အစီအစဉ်များကို အကြံပြုပေးကာ အသုံးပြုသူ၏ ပါဝင်အသုံးပြုမှုနှင့် ကျေနပ်မှုကို မြှင့်တင်ပေးသည်။
- **အလိုအလျောက်လုပ်ဆောင်ခြင်းနှင့် ထိရောက်မှု**: AI သည် ထပ်ခါတလဲလဲ လုပ်ဆောင်ရသော အလုပ်များကို အလိုအလျောက်လုပ်ဆောင်နိုင်ပြီး လုပ်ငန်းစဉ်များကို ရိုးရှင်းစေကာ လုပ်ငန်းလည်ပတ်မှု ထိရောက်မှုကို မြှင့်တင်ပေးနိုင်သည်။
ဥပမာ- ဖောက်သည်ဝန်ဆောင်မှုအက်ပ်များသည် AI စွမ်းအင်သုံး chatbot များကို အသုံးပြု၍ ပုံမှန်မေးမြန်းချက်များကို ဖြေဆိုစေခြင်းဖြင့် တုံ့ပြန်ချိန်ကို လျှော့ချကာ လူသားအေးဂျင့်များကို ပိုမိုရှုပ်ထွေးသော ကိစ္စများအတွက် အချိန်ပေးနိုင်စေသည်။
- **အသုံးပြုသူအတွေ့အကြုံ ပိုမိုကောင်းမွန်စေခြင်း**: AI သည် အသံမှတ်မိခြင်း၊ သဘာဝဘာသာစကားကို လုပ်ဆောင်ခြင်းနှင့် ကြိုတင်ခန့်မှန်းစာသားကဲ့သို့ ဉာဏ်ရည်မြင့်လုပ်ဆောင်ချက်များကို ပံ့ပိုးခြင်းဖြင့် အသုံးပြုသူ၏ အလုံးစုံအတွေ့အကြုံကို မြှင့်တင်နိုင်သည်။
ဥပမာ- Siri နှင့် Google Assistant ကဲ့သို့သော virtual assistant များသည် အသံအမိန့်များကို နားလည်ပြီး တုံ့ပြန်ရန် AI ကို အသုံးပြုသဖြင့် အသုံးပြုသူများအနေဖြင့် ၎င်းတို့၏ စက်ပစ္စည်းများနှင့် အပြန်အလှန်ဆက်သွယ်ရန် ပိုမိုလွယ်ကူစေသည်။

### ဒါတွေအားလုံးက ကောင်းပါတယ်နော်။ ဒါဆို AI Agent Framework ကို ဘာကြောင့် လိုအပ်တာလဲ။

AI Agent framework များသည် AI framework သက်သက်ထက် ပိုမိုကျယ်ပြန့်သော အရာများဖြစ်သည်။ ၎င်းတို့သည် သတ်မှတ်ထားသော ရည်မှန်းချက်များ ပြည့်မီရန် အသုံးပြုသူများ၊ အခြား agent များနှင့် ပတ်ဝန်းကျင်တို့နှင့် အပြန်အလှန်ဆက်သွယ်နိုင်သော ဉာဏ်ရည်မြင့် agent များကို ဖန်တီးနိုင်စေရန် ဒီဇိုင်းထုတ်ထားသည်။ ထို agent များသည် ကိုယ်ပိုင်ဆုံးဖြတ်လုပ်ဆောင်နိုင်ခြင်း၊ ဆုံးဖြတ်ချက်ချနိုင်ခြင်းနှင့် ပြောင်းလဲနေသော အခြေအနေများနှင့် လိုက်လျောညီထွေဖြစ်အောင် ပြင်ဆင်နိုင်ခြင်းတို့ ရှိနိုင်သည်။ AI Agent Framework များက ပံ့ပိုးပေးသော အဓိကစွမ်းရည်အချို့ကို ကြည့်ကြရအောင်-

- **Agent များ ပူးပေါင်းဆောင်ရွက်ခြင်းနှင့် ညှိနှိုင်းခြင်း**: ရှုပ်ထွေးသော လုပ်ငန်းများကို ဖြေရှင်းရန် အတူတကွလုပ်ဆောင်၊ ဆက်သွယ်ပြီး ညှိနှိုင်းနိုင်သော AI agent အများအပြားကို ဖန်တီးနိုင်စေသည်။
- **လုပ်ငန်းတာဝန်များ အလိုအလျောက်လုပ်ဆောင်ခြင်းနှင့် စီမံခန့်ခွဲခြင်း**: အဆင့်များစွာပါသော လုပ်ငန်းစဉ်များကို အလိုအလျောက်လုပ်ဆောင်ရန်၊ လုပ်ငန်းတာဝန်များ လွှဲအပ်ရန်နှင့် agent များအကြား လုပ်ငန်းတာဝန်များကို ပြောင်းလဲညှိနှိုင်းစီမံရန် ယန္တရားများ ပံ့ပိုးပေးသည်။
- **အခြေအနေကို နားလည်ခြင်းနှင့် လိုက်လျောညီထွေပြောင်းလဲခြင်း**: အခြေအနေကို နားလည်ရန်၊ ပြောင်းလဲနေသော ပတ်ဝန်းကျင်များနှင့် လိုက်လျောညီထွေဖြစ်ရန်၊ အချိန်နှင့်တပြေးညီ အချက်အလက်များအပေါ် အခြေခံ၍ ဆုံးဖြတ်ချက်ချရန် agent များကို စွမ်းရည်ပေးသည်။

အကျဉ်းချုပ်အားဖြင့် agent များသည် ပိုမိုလုပ်ဆောင်နိုင်စေပြီး အလိုအလျောက်လုပ်ဆောင်မှုကို နောက်တစ်ဆင့်မြှင့်တင်ကာ ပတ်ဝန်းကျင်မှ လိုက်လျောညီထွေဖြစ်အောင် သင်ယူနိုင်သော ဉာဏ်ရည်မြင့်စနစ်များ ဖန်တီးနိုင်စေသည်။

## Agent ၏ စွမ်းဆောင်ရည်များကို မည်သို့ လျင်မြန်စွာ နမူနာဖန်တီး၊ အကြိမ်ကြိမ်ပြင်ဆင်ပြီး တိုးတက်ကောင်းမွန်စေနိုင်သနည်း။

ဤနယ်ပယ်သည် လျင်မြန်စွာပြောင်းလဲနေသော်လည်း AI Agent Framework အများစုတွင် တူညီသောအချက်များ ရှိပါသည်။ ၎င်းတို့က နမူနာများကို လျင်မြန်စွာ ဖန်တီးပြီး အကြိမ်ကြိမ်ပြင်ဆင်ရန် ကူညီပေးနိုင်သည်။ ထိုအချက်များမှာ မော်ဂျူးအစိတ်အပိုင်းများ၊ ပူးပေါင်းဆောင်ရွက်ရေးကိရိယာများနှင့် အချိန်နှင့်တပြေးညီ သင်ယူမှုတို့ ဖြစ်သည်။ ၎င်းတို့ကို အသေးစိတ်လေ့လာကြရအောင်-

- **မော်ဂျူးအစိတ်အပိုင်းများကို အသုံးပြုပါ**: AI SDK များတွင် AI နှင့် Memory ချိတ်ဆက်ကိရိယာများ၊ သဘာဝဘာသာစကား သို့မဟုတ် code plugin များဖြင့် function ခေါ်ယူခြင်း၊ prompt template များနှင့် အခြားအစိတ်အပိုင်းများကဲ့သို့ ကြိုတင်တည်ဆောက်ထားသော အစိတ်အပိုင်းများ ပါဝင်သည်။
- **ပူးပေါင်းဆောင်ရွက်ရေးကိရိယာများကို အသုံးချပါ**: သတ်မှတ်ထားသော အခန်းကဏ္ဍနှင့် လုပ်ငန်းတာဝန်များရှိသည့် agent များကို ဒီဇိုင်းဆွဲကာ ပူးပေါင်းလုပ်ဆောင်သည့် လုပ်ငန်းစဉ်များကို စမ်းသပ်ပြီး ပြုပြင်နိုင်စေသည်။
- **အချိန်နှင့်တပြေးညီ သင်ယူပါ**: Agent များသည် အပြန်အလှန်ဆက်သွယ်မှုများမှ သင်ယူပြီး ၎င်းတို့၏ အပြုအမူကို အချိန်နှင့်အမျှ ပြောင်းလဲနိုင်စေရန် တုံ့ပြန်ချက်လည်ပတ်မှုများကို အကောင်အထည်ဖော်ပါ။

### မော်ဂျူးအစိတ်အပိုင်းများကို အသုံးပြုပါ

Microsoft Agent Framework ကဲ့သို့သော SDK များတွင် AI ချိတ်ဆက်ကိရိယာများ၊ tool သတ်မှတ်ချက်များနှင့် agent စီမံခန့်ခွဲမှုတို့ကဲ့သို့ ကြိုတင်တည်ဆောက်ထားသော အစိတ်အပိုင်းများ ပါဝင်သည်။

**အဖွဲ့များက ၎င်းတို့ကို မည်သို့အသုံးပြုနိုင်သနည်း**: အဖွဲ့များသည် အစကနေ အားလုံးတည်ဆောက်စရာမလိုဘဲ အလုပ်လုပ်နိုင်သော နမူနာတစ်ခုကို ဖန်တီးရန် ဤအစိတ်အပိုင်းများကို လျင်မြန်စွာ ပေါင်းစပ်နိုင်ပြီး စမ်းသပ်မှုနှင့် အကြိမ်ကြိမ်ပြင်ဆင်မှုများကို လျင်မြန်စေသည်။

**လက်တွေ့တွင် မည်သို့အလုပ်လုပ်သနည်း**: အသုံးပြုသူထည့်သွင်းချက်မှ အချက်အလက်များကို ထုတ်ယူရန် ကြိုတင်တည်ဆောက်ထားသော parser၊ ဒေတာသိမ်းဆည်းပြီး ပြန်ရယူရန် memory module နှင့် အသုံးပြုသူများနှင့် အပြန်အလှန်ဆက်သွယ်ရန် prompt generator တို့ကို အသုံးပြုနိုင်သည်။ ဤအစိတ်အပိုင်းများကို အစကနေ တည်ဆောက်ရန် မလိုအပ်ပါ။

**နမူနာကုဒ်**. Microsoft Agent Framework ကို အသုံးပြုပုံ ဥပမာတစ်ခုကို ကြည့်ကြရအောင်။ `FoundryChatClient` tool calling ဖြင့် အသုံးပြုသူ၏ ထည့်သွင်းချက်ကို မော်ဒယ်က တုံ့ပြန်စေရန်:

``` python
# Microsoft Agent Framework Python Example

import asyncio
import os

from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential


# Define a sample tool function to book travel
@tool(approval_mode="never_require")
def book_flight(date: str, location: str) -> str:
    """Book travel given location and date."""
    return f"Travel was booked to {location} on {date}"


async def main():
    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="travel_agent",
        instructions="Help the user book travel. Use the book_flight tool when ready.",
        tools=[book_flight],
    )

    response = await agent.run("I'd like to go to New York on January 1, 2025")
    print(response)
    # Example output: Your flight to New York on January 1, 2025, has been successfully booked. Safe travels! ✈️🗽


if __name__ == "__main__":
    asyncio.run(main())
```

ဤဥပမာတွင် မြင်ရသည်မှာ အသုံးပြုသူထည့်သွင်းချက်မှ အဓိကအချက်အလက်များဖြစ်သော လေယာဉ်ခရီးစဉ် ကြိုတင်မှာယူမှု၏ ထွက်ခွာရာ၊ သွားမည့်နေရာနှင့် ရက်စွဲတို့ကို ထုတ်ယူရန် ကြိုတင်တည်ဆောက်ထားသော parser ကို မည်သို့အသုံးချနိုင်သည်ဆိုခြင်း ဖြစ်သည်။ ဤမော်ဂျူးပုံစံနည်းလမ်းကြောင့် အဆင့်မြင့် logic အပေါ် အာရုံစိုက်နိုင်သည်။

### ပူးပေါင်းဆောင်ရွက်ရေးကိရိယာများကို အသုံးချပါ

Microsoft Agent Framework ကဲ့သို့သော framework များသည် အတူတကွလုပ်ဆောင်နိုင်သည့် agent အများအပြား ဖန်တီးခြင်းကို လွယ်ကူစေသည်။

**အဖွဲ့များက ၎င်းတို့ကို မည်သို့အသုံးပြုနိုင်သနည်း**: အဖွဲ့များသည် သတ်မှတ်ထားသော အခန်းကဏ္ဍနှင့် လုပ်ငန်းတာဝန်များရှိသော agent များကို ဒီဇိုင်းဆွဲနိုင်ပြီး ပူးပေါင်းလုပ်ဆောင်သည့် လုပ်ငန်းစဉ်များကို စမ်းသပ်ပြုပြင်ကာ စနစ်တစ်ခုလုံး၏ ထိရောက်မှုကို မြှင့်တင်နိုင်သည်။

**လက်တွေ့တွင် မည်သို့အလုပ်လုပ်သနည်း**: ဒေတာရယူခြင်း၊ ဆန်းစစ်ခြင်း သို့မဟုတ် ဆုံးဖြတ်ချက်ချခြင်းကဲ့သို့ အထူးပြုလုပ်ဆောင်ချက်တစ်ခုစီရှိသည့် agent များပါဝင်သော အဖွဲ့တစ်ဖွဲ့ကို ဖန်တီးနိုင်သည်။ ဤ agent များသည် အသုံးပြုသူမေးခွန်းကို ဖြေဆိုခြင်း သို့မဟုတ် လုပ်ငန်းတာဝန်တစ်ခု ပြီးမြောက်ခြင်းကဲ့သို့ ဘုံရည်မှန်းချက်တစ်ခု အောင်မြင်ရန် ဆက်သွယ်ပြီး အချက်အလက်မျှဝေနိုင်သည်။

**နမူနာကုဒ် (Microsoft Agent Framework)**:

```python
# Creating multiple agents that work together using the Microsoft Agent Framework

import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Data Retrieval Agent
agent_retrieve = provider.as_agent(
    name="dataretrieval",
    instructions="Retrieve relevant data using available tools.",
    tools=[retrieve_tool],
)

# Data Analysis Agent
agent_analyze = provider.as_agent(
    name="dataanalysis",
    instructions="Analyze the retrieved data and provide insights.",
    tools=[analyze_tool],
)

# Run agents in sequence on a task
retrieval_result = await agent_retrieve.run("Retrieve sales data for Q4")
analysis_result = await agent_analyze.run(f"Analyze this data: {retrieval_result}")
print(analysis_result)
```

ယခင်ကုဒ်တွင် မြင်ရသည်မှာ ဒေတာကို ဆန်းစစ်ရန် agent အများအပြား ပူးပေါင်းလုပ်ဆောင်ရသော လုပ်ငန်းတာဝန်တစ်ခုကို မည်သို့ဖန်တီးနိုင်သည်ဆိုခြင်း ဖြစ်သည်။ Agent တစ်ခုစီသည် သတ်မှတ်ထားသော လုပ်ဆောင်ချက်တစ်ခုကို လုပ်ဆောင်ပြီး လိုချင်သောရလဒ်ရရှိရန် agent များကို ညှိနှိုင်းကာ လုပ်ငန်းတာဝန်ကို ဆောင်ရွက်သည်။ အထူးပြုအခန်းကဏ္ဍများရှိသော agent များကို သီးသန့်ဖန်တီးခြင်းဖြင့် လုပ်ငန်းတာဝန်၏ ထိရောက်မှုနှင့် စွမ်းဆောင်ရည်ကို မြှင့်တင်နိုင်သည်။

### အချိန်နှင့်တပြေးညီ သင်ယူပါ

အဆင့်မြင့် framework များသည် အခြေအနေကို အချိန်နှင့်တပြေးညီ နားလည်ပြီး လိုက်လျောညီထွေပြောင်းလဲနိုင်သည့် စွမ်းရည်များကို ပံ့ပိုးပေးသည်။

**အဖွဲ့များက ၎င်းတို့ကို မည်သို့အသုံးပြုနိုင်သနည်း**: အဖွဲ့များသည် agent များအား အပြန်အလှန်ဆက်သွယ်မှုများမှ သင်ယူစေပြီး အပြုအမူများကို အချိန်နှင့်အမျှ ပြောင်းလဲစေသည့် တုံ့ပြန်ချက်လည်ပတ်မှုများကို အကောင်အထည်ဖော်နိုင်သည်။ ထိုသို့ဖြင့် စွမ်းဆောင်ရည်များကို ဆက်လက်တိုးတက်ကောင်းမွန်စေပြီး ပြုပြင်မွမ်းမံနိုင်သည်။

**လက်တွေ့တွင် မည်သို့အလုပ်လုပ်သနည်း**: Agent များသည် အသုံးပြုသူ၏ တုံ့ပြန်ချက်၊ ပတ်ဝန်းကျင်ဆိုင်ရာ ဒေတာနှင့် လုပ်ငန်းတာဝန်ရလဒ်များကို ဆန်းစစ်ကာ ၎င်းတို့၏ အသိပညာအခြေခံကို အပ်ဒိတ်လုပ်နိုင်သည်၊ ဆုံးဖြတ်ချက်ချသည့် algorithm များကို ပြုပြင်နိုင်သည်၊ အချိန်ကြာလာသည်နှင့်အမျှ စွမ်းဆောင်ရည်ကို မြှင့်တင်နိုင်သည်။ ဤအကြိမ်ကြိမ်သင်ယူသည့် လုပ်ငန်းစဉ်ကြောင့် agent များသည် ပြောင်းလဲနေသော အခြေအနေများနှင့် အသုံးပြုသူ၏ နှစ်သက်မှုများနှင့် လိုက်လျောညီထွေဖြစ်အောင် ပြင်ဆင်နိုင်ပြီး စနစ်တစ်ခုလုံး၏ ထိရောက်မှုကို မြှင့်တင်ပေးသည်။

## Microsoft Agent Framework နှင့် Microsoft Foundry Agent Service တို့၏ ကွာခြားချက်များမှာ အဘယ်နည်း။

ဤနည်းလမ်းများကို နှိုင်းယှဉ်နိုင်သည့် နည်းလမ်းများစွာရှိသော်လည်း ဒီဇိုင်း၊ စွမ်းရည်နှင့် ရည်ရွယ်ထားသော အသုံးပြုမှုအခြေအနေများအရ အဓိကကွာခြားချက်အချို့ကို ကြည့်ကြရအောင်-

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework သည် agent များနှင့် agent အများအပြားပါဝင်သည့် လုပ်ငန်းစဉ်များ တည်ဆောက်ရန် SDK များကို ပံ့ပိုးပေးသည်။ `FoundryChatClient` သည် သင့်အက်ပ်ကို Foundry ပရောဂျက်တစ်ခုရှိ မော်ဒယ် deployment တစ်ခုနှင့် ချိတ်ဆက်ပေးသည်။ ၎င်းသည် Foundry က စီမံသော agent ကို ဖန်တီးခြင်း သို့မဟုတ် ထုတ်ဝေခြင်း မပြုပါ။ ကုဒ်နှင့် tool များသည် ခေါ်ယူသည့် process ထဲတွင် အလုပ်လုပ်ပြီး Azure identity က key မလိုသော ဝင်ရောက်အသုံးပြုမှုကို ပံ့ပိုးပေးသည်။

**အသုံးပြုမှုအခြေအနေများ**: Tool အသုံးပြုခြင်း၊ အဆင့်များစွာပါသော လုပ်ငန်းစဉ်များနှင့် လုပ်ငန်းသုံးစနစ်များနှင့် ပေါင်းစည်းခြင်းတို့ ပါဝင်သည့် ထုတ်လုပ်ရေးအတွက် အသင့်ဖြစ်သော AI agent များ တည်ဆောက်ခြင်း။

ဤသည်တို့မှာ Microsoft Agent Framework ၏ အရေးကြီးသော အဓိကသဘောတရားများ ဖြစ်သည်-

- **Agent များ**. `FoundryChatClient` သည် မော်ဒယ် client ဖြစ်သည်။ ၎င်းကို ခေါ်သုံးပါက `provider.as_agent()` သင့်အက်ပ်ထဲတွင် အမည်၊ ညွှန်ကြားချက်များနှင့် tool များ သတ်မှတ်ထားသော Agent Framework agent တစ်ခုကို ဖန်တီးပေးသည်။ Agent သည် အောက်ပါတို့ကို လုပ်ဆောင်နိုင်သည်-
  - **အသုံးပြုသူ၏ မက်ဆေ့ချ်များကို လုပ်ဆောင်ခြင်း** နှင့် Foundry ပရောဂျက်ရှိ မော်ဒယ် deployment ကို အသုံးပြု၍ တုံ့ပြန်ချက်များ ဖန်တီးခြင်း။
  - **Tool များကို ခေါ်ယူခြင်း** စကားဝိုင်း၏ အခြေအနေအပေါ် မူတည်၍ အလိုအလျောက်။
  - **စကားဝိုင်းကို ဆက်လက်လုပ်ဆောင်ခြင်း** သင့်အက်ပ်က thread တစ်ခုတည်းကို ပြန်လည်အသုံးပြုသောအခါ။

  Agent တစ်ခု ဖန်တီးပုံကို ပြသသော ကုဒ်အပိုင်းတစ်ခုမှာ အောက်ပါအတိုင်းဖြစ်သည်-

    ```python
    import os
    from agent_framework.foundry import FoundryChatClient
    from azure.identity import AzureCliCredential

    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="my_agent",
        instructions="You are a helpful assistant.",
    )

    thread = agent.get_new_thread()
    response = await agent.run("Hello, World!", thread=thread)
    print(response.text)

    follow_up = await agent.run("Can you expand on that?", thread=thread)
    print(follow_up.text)
    ```

- **Tool များ**. Framework သည် agent က အလိုအလျောက်ခေါ်ယူနိုင်သော Python function များအဖြစ် tool များကို သတ်မှတ်နိုင်စေသည်။ Agent ဖန်တီးချိန်တွင် tool များကို မှတ်ပုံတင်သည်-

    ```python
    def get_weather(location: str) -> str:
        """Get the current weather for a location."""
        return f"The weather in {location} is sunny, 72\u00b0F."

    agent = provider.as_agent(
        name="weather_agent",
        instructions="Help users check the weather.",
        tools=[get_weather],
    )
    ```

- **Agent အများအပြား ညှိနှိုင်းဆောင်ရွက်ခြင်း**. ကွဲပြားသော အထူးပြုမှုများရှိသည့် agent အများအပြားကို ဖန်တီးပြီး ၎င်းတို့၏ လုပ်ဆောင်မှုများကို ညှိနှိုင်းနိုင်သည်-

    ```python
    planner = provider.as_agent(
        name="planner",
        instructions="Break down complex tasks into steps.",
    )

    executor = provider.as_agent(
        name="executor",
        instructions="Execute the planned steps using available tools.",
        tools=[execute_tool],
    )

    plan = await planner.run("Plan a trip to Paris")
    result = await executor.run(f"Execute this plan: {plan}")
    ```

- **Azure Identity ပေါင်းစည်းမှု**. Framework သည် `AzureCliCredential` (သို့မဟုတ် `DefaultAzureCredential`) ကို အသုံးပြု၍ လုံခြုံပြီး key မလိုသော အထောက်အထားစိစစ်မှုကို ဆောင်ရွက်ကာ API key များကို တိုက်ရိုက်စီမံရန် လိုအပ်ချက်ကို ဖယ်ရှားပေးသည်။

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (ယခင်အမည်မှာ Azure AI Agent Service ဖြစ်သည်) သည် agent များကို တည်ဆောက်ခြင်း၊ အသုံးပြုခြင်းနှင့် အတိုင်းအတာချဲ့ထွင်ခြင်းအတွက် စီမံခန့်ခွဲပေးသော ပလက်ဖောင်းတစ်ခုဖြစ်သည်။ ၎င်းသည် Microsoft Foundry မှ ပံ့ပိုးထားသော မော်ဒယ်များနှင့် tool များဖြင့် prompt agent၊ အသံအခြေပြု prompt agent နှင့် hosted agent များကို ပံ့ပိုးပေးသည်။

Foundry သည် identity၊ အတိုင်းအတာချဲ့ထွင်မှုနှင့် စောင့်ကြည့်လေ့လာနိုင်မှုတို့ကို ပံ့ပိုးပေးသည်။ သင်ရွေးချယ်သည့် agent အမျိုးအစားအပေါ်မူတည်၍ Foundry က orchestration ကို စီမံမည် သို့မဟုတ် သင့်ကိုယ်ပိုင် agent ကုဒ်ကို လုပ်ဆောင်မည်ဖြစ်သည်။

အဓိက Python notebook သည် agent ကို သင့် kernel ထဲတွင် လုပ်ဆောင်ပြီး ပရောဂျက်၏ Responses API သို့ တောင်းဆိုချက်များ ပေးပို့သည်။ Agent ကို Foundry ထဲတွင် လုပ်ဆောင်လိုပါက စီမံခန့်ခွဲထားသော prompt agent တစ်ခု ဖန်တီးပါ၊ သို့မဟုတ် သင့် framework ကုဒ်ကို hosted agent အဖြစ် deploy လုပ်ပါ။

### စီမံခန့်ခွဲထားသော prompt agent တစ်ခု ဖန်တီးပါ

နှင့်မတူဘဲ `provider.as_agent()`, `project.agents.create_version()` သည် သင့်ပရောဂျက်တွင် ဗားရှင်းသတ်မှတ်ထားသော အဓိပ္ပာယ်ဖွင့်ဆိုချက်တစ်ခုကို သိမ်းဆည်းသည်။ ဤဥပမာသည် [သင်ခန်းစာပြင်ဆင်မှု](../00-course-setup/README.md)မှ configuration ကို အသုံးပြုသည်။ ၎င်းသည် menu assistant ကို စကားဝိုင်းတစ်ခုတည်းတွင် မေးခွန်းနှစ်ခုမေးပြီးနောက် ဖန်တီးထားသော စကားဝိုင်းနှင့် ဗားရှင်းကို ဖျက်ပစ်သည်။

```python
import os
from uuid import uuid4

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import PromptAgentDefinition
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
tenant_id = os.getenv("AZURE_TENANT_ID", "").strip()
credential = AzureCliCredential(tenant_id=tenant_id) if tenant_id else AzureCliCredential()
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    agent = project.agents.create_version(
        agent_name=f"menu-host-{uuid4().hex[:8]}",
        definition=PromptAgentDefinition(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            instructions="Answer questions about today's menu: clam chowder, Cobb salad and chai tea.",
        ),
    )
    try:
        with project.get_openai_client(agent_name=agent.name) as client:
            conversation = client.conversations.create()
            try:
                for question in ("What is today's soup?", "Which drink goes with it?"):
                    reply = client.responses.create(
                        input=question,
                        conversation=conversation.id,
                    )
                    print(reply.output_text)
            finally:
                client.conversations.delete(conversation.id)
    finally:
        project.agents.delete(agent_name=agent.name)
```

### Microsoft Copilot harness ဖြင့် prompt agent တစ်ခု ဖန်တီးပါ (အစမ်းသုံးဗားရှင်း)

Harness သည် အောက်ပါအရာအတွက် ရွေးချယ်နိုင်သော runtime တစ်ခုဖြစ်သည်- **prompt agent အသစ်**, ၎င်းသည် အခြား agent အမျိုးအစားတစ်ခု မဟုတ်ပါ။ [harness ဖန်တီးခြင်းနှင့် ခေါ်ယူခြင်း နမူနာ](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) ကို ပြီးမြောက်ပြီးနောက် repository ၏ root မှ လုပ်ဆောင်ပါ [သင်ခန်းစာပြင်ဆင်မှု](../00-course-setup/README.md)။ ၎င်းသည် ပရောဂျက် endpoint နှင့် မော်ဒယ် deployment ကို အသုံးပြု၍ `.env`ထူးခြားသောအမည်ရှိ prompt agent တစ်ခု ဖန်တီးကာ agent အတွက် သီးသန့် Responses client မှတစ်ဆင့် ခေါ်ယူပြီးနောက် စကားဝိုင်းနှင့် agent ကို ဖျက်ပစ်သည်။

နမူနာတွင် harness ကို သီးခြား workspace အတွင်း စိတ်ကူးယဉ်ခရီးစဉ်အစီအစဉ်တစ်ခု ဖန်တီးပြီး ဖတ်ခိုင်းထားသည်။ ထည့်သွင်းပါဝင်သော workspace tool များကို မူလအတိုင်း ဖွင့်ထားသော်လည်း မော်ဒယ်နှင့် tool များ ရရှိနိုင်မှုသည် ပရောဂျက်၏ ဒေသနှင့် ဝန်ဆောင်မှုမူဝါဒအပေါ် မူတည်သည်။ ပရောဂျက်တွင် **Foundry User**, လိုအပ်ပြီး၊ harness ကို ပံ့ပိုးသော ဒေသတစ်ခုတွင် မော်ဒယ်သည် reasoning နှင့် tool calling ကို ပံ့ပိုးရမည်။ အစမ်းသုံးလုပ်ဆောင်ချက်များသည် ပြောင်းလဲနိုင်ပြီး Microsoft သည် Foundry harness အစမ်းသုံးဗားရှင်းကို ထုတ်လုပ်ရေးအတွက် အသုံးပြုရန် အကြံပြုမထားပါ။ Harness သည် conversation တစ်ခုနှင့် agent သီးသန့် endpoint ကို အတိအလင်း သတ်မှတ်ပေးရန် လိုအပ်သည်။ ၎င်းအစား ပရောဂျက်အဆင့် Responses endpoint ကို မသုံးပါနှင့်၊ သို့မဟုတ် `previous_response_id`.

### Hosted agent တစ်ခုကို Deploy လုပ်ပါ

Hosted agent သည် သင့် framework ကုဒ်ကို Foundry တွင် လုပ်ဆောင်သည်။ အထက်ပါ prompt-agent ဥပမာနှင့် မတူဘဲ ဤနည်းလမ်းတွင် အက်ပ်ကုဒ်ကို package လုပ်ပြီး deploy လုပ်ရကာ အောက်ပါအရာများ လိုအပ်သည်- **Foundry Project Manager** အခန်းကဏ္ဍ၊ ကိုက်ညီသော ပရောဂျက်/မော်ဒယ်နှင့် Application Insights ကဲ့သို့ hosted agent အတွက် ကြိုတင်လိုအပ်ချက်များ။ လက်ရှိအသုံးပြုနိုင်သော အစမှအဆုံး ဖန်တီးခြင်း၊ deploy လုပ်ခြင်း၊ ခေါ်ယူခြင်းနှင့် ရှင်းလင်းခြင်း လုပ်ငန်းစဉ်အတွက် [hosted-agent အမြန်စတင်လမ်းညွှန်](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) နှင့် ၎င်း၏ [Microsoft Agent Framework Responses နမူနာ](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) ကို လိုက်နာပါ။

လက်ရှိရှိပြီးသား [သင်ခန်းစာ 14 LangGraph Responses host](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) သည် framework ကုဒ်က Responses protocol ကို စက်တွင်းတွင် မည်သို့ဝန်ဆောင်မှုပေးနိုင်ကြောင်း ပြသထားသည်။ သို့သော် ၎င်းတစ်ခုတည်းဖြင့် Foundry deployment မဖြစ်ပါ။ [သင်ခန်းစာ 16](../16-deploying-scalable-agents/README.md) တွင် ထုတ်လုပ်ရေး deployment ပုံစံများကို ကြည့်ပါ။

### အဓိကသဘောတရားများ

- **Agent ဗားရှင်း**: Foundry တွင် သိမ်းဆည်းထားသော မော်ဒယ်၊ ညွှန်ကြားချက်များနှင့် tool များ။ Agent ကို အမည်ဖြင့် ရည်ညွှန်းခြင်းက service အနေဖြင့် အကြိမ်တိုင်း ထိုသတ်မှတ်ချက်ကို အသုံးပြုစေသည်။
- **စကားဝိုင်း**: ခေါ်ဆိုမှုနှစ်ခုလုံးတွင် မျှဝေသုံးစွဲသော service ဘက်ရှိ မှတ်တမ်း။ ID တစ်ခုတည်းကို ပြန်လည်အသုံးပြုခြင်းဖြင့် menu assistant သည် “၎င်း” ဆိုသည်မှာ ဘာကိုရည်ညွှန်းကြောင်း နားလည်နိုင်သည်။
- **Response**: အလှည့်တစ်ခု၏ ရလဒ်ဖြစ်ပြီး စာသားနှင့် tool ခေါ်ယူမှုများ ပါဝင်နိုင်သည်။ စာသားအဖြေကို ရယူရန် `output_text` ကို ဖတ်ပါ။

ဝန်ဆောင်မှု၏ လုပ်ဆောင်ပုံနှင့် အခြားဘာသာစကားများရှိ ဥပမာများအတွက် [Microsoft Foundry prompt-agent အမြန်စတင်လမ်းညွှန်](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) ကို ကြည့်ပါ။

**အသုံးပြုမှုအခြေအနေများ**: Microsoft Foundry Agent Service သည် လုံခြုံ၊ ချဲ့ထွင်နိုင်ပြီး လိုက်လျောညီထွေရှိသော AI agent deployment လိုအပ်သည့် လုပ်ငန်းသုံးအက်ပ်များအတွက် ဒီဇိုင်းထုတ်ထားသည်။

## ဤနည်းလမ်းများအကြား ကွာခြားချက်မှာ အဘယ်နည်း။
 
နှစ်မျိုးစလုံးတွင် ထပ်နေမှုများရှိပုံရသော်လည်း ဒီဇိုင်း၊ စွမ်းရည်နှင့် ရည်ရွယ်ထားသော အသုံးပြုမှုအခြေအနေများအရ အဓိကကွာခြားချက်အချို့ ရှိသည်-
 
- **Microsoft Agent Framework (MAF)**: သည် AI agent များ တည်ဆောက်ရန် ထုတ်လုပ်ရေးအတွက် အသင့်ဖြစ်သော SDK ဖြစ်သည်။ Tool calling၊ စကားဝိုင်းစီမံခန့်ခွဲမှုနှင့် Azure identity ပေါင်းစည်းမှုတို့ပါဝင်သော agent များ ဖန်တီးရန် ရိုးရှင်းသော API ကို ပံ့ပိုးပေးသည်။
- **Microsoft Foundry Agent Service**: သည် agent များအတွက် Microsoft Foundry ပေါ်ရှိ ပလက်ဖောင်းနှင့် deployment ဝန်ဆောင်မှုဖြစ်သည်။ ၎င်းသည် Azure OpenAI၊ Azure AI Search၊ Bing Search နှင့် code execution ကဲ့သို့ ဝန်ဆောင်မှုများနှင့် ပါဝင်ပြီးသား ချိတ်ဆက်မှုများကို ပံ့ပိုးပေးသည်။
 
ဘယ်တစ်ခုကို ရွေးရမလဲ မသေချာသေးဘူးလား။

### အသုံးပြုမှုအခြေအနေများ
 
အသုံးများသော အခြေအနေအချို့ကို လေ့လာပြီး သင့်ကို ကူညီနိုင်မလား ကြည့်ကြရအောင်-
 
> မေး။ ထုတ်လုပ်ရေးအတွက် AI agent အက်ပ်များ တည်ဆောက်နေပြီး လျင်မြန်စွာ စတင်လိုပါသည်။
>

>ဖြေ။ Microsoft Agent Framework သည် ရွေးချယ်မှုကောင်းတစ်ခု ဖြစ်သည်။ ၎င်းတွင် `FoundryChatClient` မှတစ်ဆင့် agent များကို tool များနှင့် ညွှန်ကြားချက်များဖြင့် ကုဒ်လိုင်းအနည်းငယ်အတွင်း သတ်မှတ်နိုင်သော ရိုးရှင်းသည့် Python ပုံစံ API ပါဝင်သည်။

>မေး။ Search နှင့် code execution ကဲ့သို့ Azure ပေါင်းစည်းမှုများပါဝင်သည့် လုပ်ငန်းအဆင့် deployment လိုအပ်ပါသည်။
>
> A: Microsoft Foundry Agent Service က အသင့်ပါဝင်သော စွမ်းဆောင်ရည်များဖြင့် မော်ဒယ်များစွာ၊ Azure AI Search၊ Bing Search နှင့် Azure Functions တို့ကို ပံ့ပိုးပေးသည့် ပလက်ဖောင်းဝန်ဆောင်မှုဖြစ်သောကြောင့် အကောင်းဆုံးရွေးချယ်မှုဖြစ်သည်။ Foundry Portal တွင် သင့်အေးဂျင့်များကို တည်ဆောက်ပြီး အတိုင်းအတာဖြင့် အသုံးပြုရန် လွယ်ကူစေသည်။
 
> Q: ကျွန်တော်/ကျွန်မ ရှုပ်ထွေးနေတုန်းပဲ၊ ရွေးချယ်စရာတစ်ခုပဲ ပြောပါ
>
> A: Microsoft Agent Framework ဖြင့် သင့်အေးဂျင့်များကို စတင်တည်ဆောက်ပြီး ထုတ်လုပ်မှုပတ်ဝန်းကျင်တွင် ၎င်းတို့ကို အသုံးပြုရန်နှင့် အတိုင်းအတာချဲ့ရန် လိုအပ်လာသောအခါ Microsoft Foundry Agent Service ကို အသုံးပြုပါ။ ဤနည်းလမ်းဖြင့် သင့်အေးဂျင့်၏ လုပ်ဆောင်မှုယုတ္တိကို လျင်မြန်စွာ ပြင်ဆင်စမ်းသပ်နိုင်သည့်အပြင် လုပ်ငန်းသုံးအဆင့်သို့ အသုံးပြုနိုင်ရန် ရှင်းလင်းသောလမ်းကြောင်းတစ်ခုလည်း ရရှိစေသည်။
 
အဓိကကွာခြားချက်များကို ဇယားဖြင့် အနှစ်ချုပ်ကြည့်ကြပါစို့-

| Framework | အဓိကထားရာ | အဓိကသဘောတရားများ | အသုံးပြုမှုများ |
| --- | --- | --- | --- |
| Microsoft Agent Framework | ကိရိယာခေါ်ယူအသုံးပြုမှုပါဝင်သော ရိုးရှင်းသွက်လက်သည့် အေးဂျင့် SDK | Agents, Tools, Azure Identity | AI အေးဂျင့်များတည်ဆောက်ခြင်း၊ ကိရိယာအသုံးပြုခြင်း၊ အဆင့်များစွာပါဝင်သော လုပ်ငန်းစဉ်များ |
| Microsoft Foundry Agent Service | ပြောင်းလွယ်ပြင်လွယ်ရှိသော မော်ဒယ်များ၊ လုပ်ငန်းသုံးလုံခြုံရေး၊ ကုဒ်ထုတ်လုပ်ခြင်း၊ ကိရိယာခေါ်ယူအသုံးပြုခြင်း | မော်ဂျူလာဖွဲ့စည်းမှု၊ ပူးပေါင်းဆောင်ရွက်မှု၊ လုပ်ငန်းစဉ်စီမံခန့်ခွဲမှု | လုံခြုံပြီး အတိုင်းအတာချဲ့နိုင်ကာ ပြောင်းလွယ်ပြင်လွယ်ရှိသော AI အေးဂျင့်အသုံးပြုမှု |

## Microsoft အေးဂျင့်အမျိုးအစားများကို အကျဉ်းချုပ်ကြည့်ခြင်း

Microsoft သည် အေးဂျင့်များကို ပလက်ဖောင်းအလိုက် အမျိုးအစားခွဲခြားသဖြင့် စကားလုံးတစ်လုံးတည်းက ရွေးချယ်မှုအမျိုးမျိုးကို ရည်ညွှန်းနိုင်သည်။ မေးခွန်းတစ်ခုဖြင့် စတင်ပါ- **စီမံညွှန်ကြားမှုနှင့် လုပ်ဆောင်မှုပတ်ဝန်းကျင်ကို Microsoft က ပိုင်ဆိုင်သလား၊ သင်က ပိုင်ဆိုင်သလား။** စီမံညွှန်ကြားမှုဆိုသည်မှာ မော်ဒယ်ကို ခေါ်မလား၊ ကိရိယာကို အသုံးပြုမလား၊ အလုပ်ကို လွှဲအပ်မလား စသည်ဖြင့် နောက်တစ်ဆင့်တွင် ဘာလုပ်ရမည်ကို ဆုံးဖြတ်ခြင်းဖြစ်သည်။ လုပ်ဆောင်မှုပတ်ဝန်းကျင်ဆိုသည်မှာ ထိုအဆင့်များကို လုပ်ဆောင်ပေးသည့် ပတ်ဝန်းကျင်ဖြစ်သည်။

ဤမေးခွန်းကို သင်ခန်းစာ 01 တွင် ဆွေးနွေးခဲ့သော အပြုအမူအခြေပြု အေးဂျင့်အမျိုးအစားများနှင့် သီးခြားထားပါ။ ရည်မှန်းချက်အခြေပြု ခရီးသွားအကူအေးဂျင့်တစ်ခုသည် Microsoft ပလက်ဖောင်းအမျိုးမျိုးကို အသုံးပြုနိုင်သည်။ ဤနေရာတွင် သင်ရွေးချယ်နေသည်မှာ ၎င်းကို မည်သို့တည်ဆောက်ပြီး လုပ်ဆောင်မည်ဆိုခြင်းဖြစ်ပြီး ၎င်း၏ရည်မှန်းချက်ကို ပြောင်းလဲခြင်းမဟုတ်ပါ။ ပလက်ဖောင်းရွေးချယ်စရာများကို နှိုင်းယှဉ်မီ အေးဂျင့်၏ လုပ်ဆောင်မှုတွင် မည်မျှကို သင်ကိုယ်တိုင် ထိန်းချုပ်ပိုင်ဆိုင်ရန် လိုအပ်သည်ကို ဦးစွာဆုံးဖြတ်ပါ။

### Microsoft 365 Copilot

သင့်အသုံးပြုသူများသည် Microsoft 365 Copilot ကို အသုံးပြုပါက Copilot ၏ ကိုယ်ပိုင်အင်ဂျင်ကို တိုးချဲ့မလား၊ ကိုယ်ပိုင်အင်ဂျင်ရှိသော အေးဂျင့်တစ်ခုကို ချိတ်ဆက်မလား ရွေးချယ်ပါ။ နည်းလမ်းနှစ်မျိုးစလုံးဖြင့် လူများအလုပ်လုပ်နေသည့်နေရာတွင် အေးဂျင့်တစ်ခုကို အသုံးပြုနိုင်စေသော်လည်း အရေးကြီးသောကွာခြားချက်မှာ ၎င်း၏မော်ဒယ်များနှင့် စီမံညွှန်ကြားမှုကို မည်သူက ထိန်းချုပ်သနည်းဆိုခြင်းဖြစ်သည်။

| အမျိုးအစား | အမျိုးအစား၏ အဓိပ္ပာယ် | မည်သူက လုပ်ဆောင်သနည်း | တည်ဆောက်ရန် အသုံးပြုရန် |
| --- | --- | --- | --- |
| Declarative agent | သင့်ညွှန်ကြားချက်များ၊ အသိပညာနှင့် လုပ်ဆောင်ချက်များကို Copilot ၏ စီမံညွှန်ကြားမှုစနစ်နှင့် မော်ဒယ်များထဲသို့ ထည့်သွင်းပေးသည်။ Microsoft 365 ၏ လုံခြုံရေး၊ လိုက်နာမှုနှင့် Responsible AI လိုအပ်ချက်များကို အမွေဆက်ခံသည်။ | Microsoft က Microsoft 365 တွင် အင်ဂျင်ကို လုပ်ဆောင်ပေးသည်။ အေးဂျင့်ကို သီးခြားထပ်မံလက်ခံလုပ်ဆောင်ပေးရန် မလိုပါ။ | Agent Builder သို့မဟုတ် Copilot Studio; ပံ့ပိုးပေးထားသော pro-code အခြေအနေများအတွက် လက်ရှိအကြံပြုထားသည်မှာ Work IQ Dev Tools ဖြစ်သည်။ |
| Custom engine agent | ရှုပ်ထွေးသော၊ ကိုယ်တိုင်အုပ်ချုပ်လုပ်ဆောင်သော သို့မဟုတ် အေးဂျင့်အချင်းချင်း ဆက်သွယ်သည့် အခြေအနေများအတွက် မော်ဒယ်များ၊ စီမံညွှန်ကြားမှု၊ အသိပညာနှင့် ကျွမ်းကျင်မှုများကို သင်ရွေးချယ်နိုင်စေသည်။ | သင်ရွေးချယ်ထားသော အင်ဂျင်သည် Copilot ၏ ပါဝင်ပြီးသား စီမံညွှန်ကြားမှုစနစ်အပြင်ဘက်တွင် လုပ်ဆောင်သည်။ စိတ်ကြိုက်ဖြေရှင်းချက်များကို Microsoft 365 အပြင်ဘက်တွင် လက်ခံလုပ်ဆောင်ပေးရန် လိုအပ်သည်။ Copilot Studio က စီမံခန့်ခွဲပေးသော ရွေးချယ်မှုတစ်ခုကို ပေးသည်။ | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework။ |

အေးဂျင့်ပေါ်လာသည့် အက်ပ်ကိုသာကြည့်ပြီး မရွေးချယ်ပါနှင့်။ Teams သို့မဟုတ် Outlook အတွေ့အကြုံတစ်ခုဖြစ်သည်ဆိုခြင်းကြောင့် declarative agent ဖြစ်သည်ဟု အလိုအလျောက် မဆိုလိုပါ။ ထိုအတွေ့အကြုံနောက်ကွယ်တွင် သင့်ကိုယ်ပိုင်မော်ဒယ်များနှင့် စီမံညွှန်ကြားမှုကို လိုအပ်ပါက custom engine agent ကို စဉ်းစားပါ။ Custom engine ကို အသုံးပြုသည့်အခါ သင့်ဖြေရှင်းချက်သည် ၎င်း၏ လုံခြုံရေး၊ လိုက်နာမှုနှင့် Responsible AI လိုအပ်ချက်များနှင့် ကိုက်ညီကြောင်း သေချာစေရန်လည်း သင့်တွင် တာဝန်ရှိသည်။

### Microsoft Foundry Agent Service

Azure တွင် Foundry Agent Service ကလည်း ဖွဲ့စည်းသတ်မှတ်ခြင်းနှင့် ကုဒ်ရေးသားခြင်းတို့အကြား အလားတူရွေးချယ်မှုကို ပေးသည်။ သင့်လိုအပ်ချက်ကို ညွှန်ကြားချက်များ၊ မော်ဒယ်တစ်ခုနှင့် ကိရိယာများဖြင့် ဖော်ပြနိုင်ပါက prompt agent ကို ရွေးချယ်ပါ။ သင့်အက်ပ်က framework နှင့် စီမံညွှန်ကြားမှုကို ပံ့ပိုးပေးရန် လိုအပ်ပါက hosted agent ကို ရွေးချယ်ပါ။

| အမျိုးအစား | အမျိုးအစား၏ အဓိပ္ပာယ် | မည်သူက လုပ်ဆောင်သနည်း | ဤအခြေအနေတွင် ရွေးချယ်ပါ |
| --- | --- | --- | --- |
| Prompt agent | Responses API မှတစ်ဆင့် ခေါ်ယူအသုံးပြုသည့် မော်ဒယ်၊ ညွှန်ကြားချက်များနှင့် ကိရိယာများ၏ ဗားရှင်းထိန်းချုပ်ထားသော ဖွဲ့စည်းသတ်မှတ်မှုတစ်ခု။ | Foundry က စီမံညွှန်ကြားမှုနှင့် လုပ်ဆောင်မှုပတ်ဝန်းကျင်ကို လုပ်ဆောင်ပေးသည်။ | စီမံညွှန်ကြားမှုကုဒ်ကို အသုံးပြုရန်မလိုဘဲ အမြန်ဆုံးနည်းလမ်းကို လိုချင်ပါက။ |
| Microsoft Copilot harness ပါဝင်သော Prompt agent (preview) | စီမံခန့်ခွဲပေးသည့် harness လုပ်ဆောင်မှုပတ်ဝန်းကျင်ကို စိတ်ကြိုက်ရွေးချယ်နိုင်သော prompt-agent အမျိုးအစားတူ။ | Foundry က harness နှင့် ၎င်း၏ သီးခြားခွဲထားသော workspace ကို လုပ်ဆောင်ပေးသည်။ | ပံ့ပိုးထားသော အဆင့်များစွာပါဝင်သည့် ဖိုင်၊ ကိရိယာ သို့မဟုတ် ကျွမ်းကျင်မှုလုပ်ဆောင်မှုကို လိုအပ်ပြီး preview ကန့်သတ်ချက်များကို လက်ခံနိုင်ပါက။ |
| အသံအခြေပြု prompt agent | Voice Live မှတစ်ဆင့် ချိတ်ဆက်ထားသော အချိန်နှင့်တစ်ပြေးညီ အသံအေးဂျင့်။ | Foundry က အသံဆိုင်ရာ စီမံညွှန်ကြားမှုကို စီမံပေးသည်။ | အသံဆိုင်ရာ စီမံညွှန်ကြားမှုကို ကိုယ်တိုင်လက်ခံလုပ်ဆောင်ပေးစရာမလိုဘဲ စကားပြောအပြန်အလှန်ဆက်သွယ်မှုများ လိုအပ်ပါက။ |
| Hosted agent | ကွန်တိန်နာတစ်ခုတွင် လုပ်ဆောင်နေသော Microsoft Agent Framework သို့မဟုတ် LangGraph ကဲ့သို့သော သင့်ကုဒ်နှင့် framework။ | အေးဂျင့်၏ ယုတ္တိကို သင်ပိုင်ဆိုင်သည်။ Foundry က endpoint၊ အထောက်အထား၊ အတိုင်းအတာချဲ့ခြင်းနှင့် စောင့်ကြည့်လေ့လာနိုင်မှုတို့ကို ပံ့ပိုးပေးသည်။ | သင့်ကိုယ်ပိုင် framework၊ အခြေအနေ၊ middleware သို့မဟုတ် အေးဂျင့်များစွာပါဝင်သော စီမံညွှန်ကြားမှုကို လိုအပ်ပါက။ ဤသင်တန်း၏ Agent Framework ကုဒ်အတွက် အသုံးပြုရမည့် ဖြန့်ချိအသုံးပြုမှုလမ်းကြောင်းဖြစ်သည်။ |

Foundry ကို ခေါ်ယူအသုံးပြုရန် သိမ်းဆည်းထားသော အေးဂျင့်တစ်ခု မလိုအပ်ပါ။ သင့်အက်ပ်က တောင်းဆိုချက်တစ်ခုစီတွင် မော်ဒယ်၊ ညွှန်ကြားချက်များနှင့် ကိရိယာများကို ပံ့ပိုးပေးပါက Responses API ကို တိုက်ရိုက်ခေါ်ပါ။ ဤရွေးချယ်မှုကို သိမ်းဆည်းထားသော prompt agent နှင့် သီးခြားထားပါ- အေးဂျင့်၏ သတ်မှတ်ချက်သည် ဗားရှင်းထိန်းချုပ်ထားသော Foundry agent အရင်းအမြစ်တစ်ခုတွင်မဟုတ်ဘဲ သင့်အက်ပ်အတွင်းတွင် ရှိသည်။

> [!NOTE]
> Foundry declarative workflows (preview) ကို 2026 ခုနှစ် ဒီဇင်ဘာလ 1 ရက်နေ့တွင် ရပ်ဆိုင်းခဲ့သည်။ ၎င်းအစား Microsoft Agent Framework ဖြင့် ကုဒ်အခြေပြု စီမံညွှန်ကြားမှုကို အသုံးပြုပါ။ ဤရပ်ဆိုင်းမှုသည် hosted agents ရှိ ကုဒ်အခြေပြု စီမံညွှန်ကြားမှုကို မထိခိုက်ပါ။ [workflow ပြောင်းရွှေ့လမ်းညွှန်ချက်](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code) ကို ကြည့်ပါ။

### Microsoft Copilot harness — အေးဂျင့်အမျိုးအစားအသစ်မဟုတ်ဘဲ လုပ်ဆောင်မှုပတ်ဝန်းကျင်

Harness ဆိုသည်မှာ အေးဂျင့်၏ လုပ်ဆောင်မှုစက်ဝန်းကို လည်ပတ်စေသော မော်ဒယ်ပတ်လည်ရှိ အင်ဂျင်ဖြစ်သည်။ **Microsoft Copilot harness (preview)** သည် လုပ်ဆောင်နေစဉ် နောက်တစ်ဆင့်ကို ဆုံးဖြတ်ခြင်း၊ ကိရိယာများကို ခေါ်ယူခြင်း၊ ကျွမ်းကျင်မှုများကို အသုံးချခြင်း၊ sandbox အတွင်းရှိ ဖိုင်များနှင့် အလုပ်လုပ်ခြင်းနှင့် အလုပ်များကို အေးဂျင့်ခွဲများထံ လွှဲအပ်ခြင်းတို့ကို လုပ်ဆောင်သည်။ Microsoft က ထိုလုပ်ဆောင်မှုစက်ဝန်းနှင့် sandbox ကို လုပ်ဆောင်ပေးပြီး သင်က အသိပညာ၊ ကျွမ်းကျင်မှုများနှင့် ကိရိယာများကို ပံ့ပိုးပေးသည်။

**Foundry တွင် (အများပြည်သူ preview)** 2026 ခုနှစ် အောက်တိုဘာလ 28 ရက်နေ့တွင် ကြေညာခဲ့သည့် harness သည် prompt agents အတွက် စိတ်ကြိုက်ရွေးချယ်နိုင်သော လုပ်ဆောင်မှုပတ်ဝန်းကျင်ဖြစ်သည်။ သင့်အရင်းအမြစ်သည် prompt agent အဖြစ်ပင် ရှိနေပြီး ၎င်းကို Responses API မှတစ်ဆင့်ပင် ခေါ်ယူအသုံးပြုရသည်။ ဤလုပ်ဆောင်မှုပတ်ဝန်းကျင်ကို ရွေးချယ်ခြင်းကြောင့် သင့်အေးဂျင့်သည် hosted agent အဖြစ် ပြောင်းလဲသွားမည်မဟုတ်ပါ။

၎င်းတွင် `SKILL.md` ဖြင့် ဖိုဒါများအဖြစ် ထုပ်ပိုးထားသော ပြန်လည်အသုံးပြုနိုင်သည့် ကျွမ်းကျင်မှုများနှင့် ပံ့ပိုးပေးထားသော MCP ကိရိယာများအပြင် ဖိုင်စနစ်၊ shell၊ ဝဘ်မှ အချက်အလက်ရယူမှုနှင့် အေးဂျင့်ခွဲ ကိရိယာများလည်း ပါဝင်သည်။ စကားဝိုင်းတစ်ခုစီတွင် သီးခြား sandbox workspace တစ်ခု ရရှိသည်။ ဤအယူအဆကို [သင်ခန်းစာ 12 ရှိ context engineering](../12-context-engineering/README.md) နှင့် ချိတ်ဆက်ကြည့်ပါ- ကျွမ်းကျင်မှုများက အေးဂျင့်၏ အလုပ်အတွက် ပြန်လည်အသုံးပြုနိုင်သော လုပ်ထုံးလုပ်နည်းများနှင့် ပံ့ပိုးပေးသည့် အကြောင်းအရာများကို ပေးသည်။

**Copilot Studio တွင် (preview)** harness သည် ပုံမှန် harness အစားထိုးရွေးချယ်မှုတစ်ခုဖြစ်သည်။ စကားဝိုင်းခေါင်းစဉ်များကို အတိအကျရေးသားသတ်မှတ်မည့်အစား အေးဂျင့်ကို သဘာဝဘာသာစကားဖြင့် ဖော်ပြပါ။ ကျွမ်းကျင်မှုများက prompt tools များကို အစားထိုးပြီး hooks များက topics များကို အစားထိုးကာ code interpreter ကို ပါဝင်ပြီးသားအဖြစ် ပေးထားသည်။ Memory (preview) သည် ယခင်အပြန်အလှန်ဆက်သွယ်မှုများမှ အကြောင်းအရာများကို ထည့်သွင်းပေးသည်။ အခြေခံ memory သဘောတရားများကို သိရှိရန် [သင်ခန်းစာ 13](../13-agent-memory/README.md) ကို ကြည့်ပါ။ ဤအေးဂျင့်များကို တည်ဆောက်ခြင်း၊ စမ်းသပ်ခြင်း၊ အကဲဖြတ်ခြင်းနှင့် အသုံးပြုခြင်းတို့သည် အသုံးပြုမှုအခြေပြု ငွေတောင်းခံမှုမှတစ်ဆင့် Copilot Credits ကို သုံးစွဲနိုင်သည်။

၎င်းကို မရွေးချယ်မီ preview ကန့်သတ်ချက်များကို စစ်ဆေးပါ။ Foundry တွင် အေးဂျင့်ဖန်တီးသည့်အခါမှသာ harness ကို ရွေးချယ်နိုင်သည်။ ရှိပြီးသားအေးဂျင့်ကို ပြောင်း၍မရသကဲ့သို့ ကိုယ်ပိုင်မော်ဒယ်ယူဆောင်အသုံးပြုခြင်းကိုလည်း မပံ့ပိုးပါ။ Copilot Studio တွင်လည်း ဖန်တီးသည့်အခါ ရွေးချယ်ရသော်လည်း လက်ရှိစာရွက်စာတမ်းများအရ standard-harness agent မှ harness-powered agent တစ်ခုကို ဖန်တီးနိုင်သည်။ ပြန်လည်ပြောင်းရွှေ့ခြင်းကို မပံ့ပိုးပါ။ ပလက်ဖောင်းနှစ်ခုတွင် ပြောင်းရွှေ့မှုရွေးချယ်စရာများ တူညီသည်ဟု မယူဆပါနှင့်။ Microsoft သည် ထုတ်လုပ်မှုပတ်ဝန်းကျင်၏ အလုပ်ဝန်များအတွက် Foundry harness preview ကို အကြံပြုမထားပါ။

### ဘယ်ဟာကို ရွေးချယ်သင့်သလဲ။

> Q: ကျွန်ုပ်၏ အေးဂျင့်သည် Teams သို့မဟုတ် Outlook တွင် ရှိပြီး အရာအားလုံးကို Microsoft က လုပ်ဆောင်ပေးစေလိုသည်။
>
> A: Microsoft 365 Copilot ၏ အင်ဂျင်ကို အသုံးပြုသည့် declarative agent ကို ရွေးချယ်ပါ။

> Q: Azure တွင် စီမံခန့်ခွဲမှုစည်းမျဉ်းများနှင့် ကိုက်ညီသော အေးဂျင့်ကို အမြန်ဆုံးလိုချင်သည်။
>
> A: Foundry prompt agent ဖြင့် စတင်ပါ။

> Q: ကျွန်ုပ်၏ prompt agent သည် ဖိုင်များ၊ ကိရိယာများနှင့် ကျွမ်းကျင်မှုများကို အသုံးပြုသော အဆင့်များစွာပါဝင်သည့် လုပ်ဆောင်မှုကို လိုအပ်ပြီး preview ကို လက်ခံနိုင်သည်။
>
> A: Microsoft Copilot harness (preview) ပါဝင်သော prompt agent ကို စဉ်းစားပါ။

> Q: ကျွန်ုပ်၏ ကိုယ်ပိုင် framework၊ အခြေအနေ၊ middleware သို့မဟုတ် အေးဂျင့်များစွာပါဝင်သော စီမံညွှန်ကြားမှုကို လိုအပ်သည်။
>
> A: Foundry hosted agent ကို ရွေးချယ်ပါ။

> Q: ကျွန်ုပ်၏ကိုယ်ပိုင်မော်ဒယ်များနှင့် စီမံညွှန်ကြားမှုကို လိုအပ်သော်လည်း အသုံးပြုသူများသည် Microsoft 365 Copilot တွင် အေးဂျင့်နှင့် အပြန်အလှန်ဆက်သွယ်ကြသည်။
>
> A: Custom engine agent ကို ရွေးချယ်ပါ။

လက်တွေ့အသုံးဝင်သော စည်းမျဉ်း- **အဓိကဦးနှောက်ကို Microsoft က လုပ်ဆောင်စေလိုသလား။ Declarative သို့မဟုတ် prompt agent ကို ရွေးပါ။ အဓိကဦးနှောက်ကို ကိုယ်တိုင်ပိုင်ဆိုင်ထိန်းချုပ်ရန် လိုသလား။ Custom engine သို့မဟုတ် hosted agent ကို ရွေးပါ။** ဤနေရာတွင် “ဦးနှောက်” ဆိုသည်မှာ မော်ဒယ်ရွေးချယ်ခြင်းတစ်ခုတည်းမဟုတ်ဘဲ စီမံညွှန်ကြားမှုကို ဆိုလိုသည်။

### အသိပညာစစ်ဆေးခြင်း

**1. Microsoft Copilot harness သည် အေးဂျင့်အမျိုးအစားအသစ်တစ်ခုလား။**

<details>
<summary>အဖြေ</summary>

မဟုတ်ပါ။ ၎င်းသည် လုပ်ဆောင်မှုပတ်ဝန်းကျင်ရွေးချယ်မှုတစ်ခုဖြစ်ပြီး Foundry prompt agent သည် prompt agent အဖြစ်ပင် ရှိနေသည်။
</details>

**2. Microsoft Agent Framework ကုဒ်ကို မည်သည့် Foundry အေးဂျင့်အမျိုးအစားတွင် ဖြန့်ချိအသုံးပြုသနည်း။**

<details>
<summary>အဖြေ</summary>

Hosted agent။
</details>

**3. Copilot ၏ ကိုယ်ပိုင်စီမံညွှန်ကြားမှုစနစ်ကို မည်သည့် Microsoft 365 အေးဂျင့်အမျိုးအစားက အသုံးပြုသနည်း။**

<details>
<summary>အဖြေ</summary>

Declarative agent။
</details>

## ကျွန်ုပ်၏ ရှိပြီးသား Azure ecosystem ကိရိယာများကို တိုက်ရိုက်ပေါင်းစည်းနိုင်ပါသလား၊ သီးခြားဖြေရှင်းချက်များ လိုအပ်ပါသလား။

အဖြေမှာ ရပါတယ်၊ ရှိပြီးသား Azure ecosystem ကိရိယာများကို အထူးသဖြင့် Microsoft Foundry Agent Service နှင့် တိုက်ရိုက်ပေါင်းစည်းနိုင်သည်၊ အကြောင်းမှာ ၎င်းကို အခြား Azure ဝန်ဆောင်မှုများနှင့် ချောမွေ့စွာ အလုပ်လုပ်နိုင်ရန် တည်ဆောက်ထားသောကြောင့်ဖြစ်သည်။ ဥပမာ Bing၊ Azure AI Search နှင့် Azure Functions တို့ကို ပေါင်းစည်းနိုင်သည်။ Microsoft Foundry နှင့်လည်း နက်ရှိုင်းစွာ ပေါင်းစည်းထားသည်။

Microsoft Agent Framework သည် `FoundryChatClient` နှင့် Azure identity တို့မှတစ်ဆင့် Azure ဝန်ဆောင်မှုများနှင့်လည်း ပေါင်းစည်းနိုင်သဖြင့် သင့်အေးဂျင့်၏ ကိရိယာများမှ Azure ဝန်ဆောင်မှုများကို တိုက်ရိုက်ခေါ်ယူနိုင်သည်။

## နမူနာကုဒ်များ

Foundry notebook အတွက် [သင်တန်းပြင်ဆင်မှုနှင့် အကောင့်ဝင်ရောက်မှုစစ်ဆေးချက်များ](../00-course-setup/README.md#verify-your-setup) ကို ပြီးမြောက်အောင်လုပ်ပါ။ သီးခြား Azure OpenAI notebook သည် မော်ဒယ်တစ်ခုကို တိုက်ရိုက်ခေါ်ယူအသုံးပြုသည်။ ထိုနေရာတွင် အောင်မြင်စွာ လုပ်ဆောင်နိုင်ခြင်းသည် သင့် Foundry ပရောဂျက်သို့ ဝင်ရောက်ခွင့်ရှိမရှိကို စစ်ဆေးခြင်းမဟုတ်ပါ။

- Portal လေ့ကျင့်ခန်း- [Microsoft Foundry တွင် အေးဂျင့်တစ်ခု ဖန်တီးခြင်း](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Copilot harness (preview) ဖြင့် Foundry prompt agent တစ်ခု ဖန်တီးပြီး ခေါ်ယူအသုံးပြုခြင်း](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [Agent Framework hosted agent တစ်ခု ဖြန့်ချိအသုံးပြုခြင်း](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## AI Agent Frameworks အကြောင်း မေးခွန်းများ ထပ်ရှိပါသလား။

အခြားသင်ယူသူများနှင့် တွေ့ဆုံရန်၊ ရုံးချိန်မေးမြန်းဆွေးနွေးပွဲများ တက်ရောက်ရန်နှင့် AI Agents ဆိုင်ရာ မေးခွန်းများ၏ အဖြေများ ရယူရန် [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) သို့ ဝင်ရောက်ပါ။

## ကိုးကားချက်များ

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework အကျဉ်းချုပ်</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Microsoft 365 Copilot declarative နှင့် custom engine agents များကို နှိုင်းယှဉ်ခြင်း</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service အကျဉ်းချုပ်</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Microsoft Foundry ရှိ prompt agents</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">Hosted agent တစ်ခု ဖြန့်ချိအသုံးပြုခြင်း</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">Microsoft Agent Framework hosted-agent နမူနာ</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Prompt agents များနှင့် Microsoft Copilot harness ကို အသုံးပြုခြင်း (preview)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Foundry ရှိ Microsoft Copilot harness ကြေညာချက် (2026 ခုနှစ် အောက်တိုဘာလ 28 ရက်)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Copilot Studio ရှိ Microsoft Copilot harness (preview)</a>

## ယခင်သင်ခန်းစာ

[AI အေးဂျင့်များနှင့် အေးဂျင့်အသုံးပြုမှုအခြေအနေများ မိတ်ဆက်](../01-intro-to-ai-agents/README.md)

## နောက်သင်ခန်းစာ

[Agentic Design Patterns များကို နားလည်ခြင်း](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->