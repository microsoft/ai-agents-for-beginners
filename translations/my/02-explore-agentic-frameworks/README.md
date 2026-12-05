[![AI အေးဂျင့် ဖရိမ်ဝပ်များကို စူးစမ်းခြင်း](../../../translated_images/my/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(ဓာတ်ပုံပေါ်ကို နှိပ်ပြီး ဒီသင်ခန်းစာရဲ့ ဗီဒီယိုကို ကြည့်ရှုပါ)_

# AI အေးဂျင့် ဖရိမ်ဝပ်များကို စူးစမ်းပါ

AI အေးဂျင့် ဖရိမ်ဝပ်များဆိုသည်မှာ AI အေးဂျင့်များ ဖန်တီးခြင်း၊ ထုတ်ဝေခြင်းနှင့် စီမံခန့်ခွဲခြင်းကို လွယ်ကူစေဖို့ ရည်ရွယ်သည့် ဆော့ဖ်ဝဲ ပလက်ဖောင်းများဖြစ်သည်။ ဤဖရိမ်ဝပ်များက ဒေဗလပ်ပါများအား ကြိုတင်တည်ဆောက်ထားသော အစိတ်အပိုင်းများ၊ abstraction များနှင့် ကိရိယာများကို သုံး၍ ရှုပ်ထွေးသော AI များကို ပိုမိုလွယ်ကူစွာ ဖန်တီးနိုင်စေသည်။

ဤဖရိမ်ဝပ်များက ဒေဗလပ်ပါများအား သူတို့၏ အက်ပလီကေးရှင်းများ၏ အသီးသီး အချက်များကို အာရုံစိုက်ရန် ကူညီပေးပြီး AI အေးဂျင့် ဖန်တီးခြင်းတွင် ဖြစ်ပေါ်သော ရိုးရာဝေဖန်မှုများကို စံနမူနာများဖြင့် ဖြေရှင်းပေးသည်။ ၎င်းတို့သည် AI စနစ်များ တည်ဆောက်ရာတွင် တိုးချဲ့နိုင်မှု၊ ရရှိနိုင်မှုနှင့် ထိရောက်မှုများကို တိုးမြှင့်ပေးသည်။

## နိဒါန်း

ဒီသင်ခန်းစာတွင် ကွာခြားမှုများအား ဖော်ပြပါမည်-

- AI အေးဂျင့် ဖရိမ်ဝပ်များ ဆိုသည်မှာ ဘာလဲ၊ ဒေဗလပ်ပါများအား ဘာတွေ ပြုလုပ်နိုင်စေသလဲ?
- အဖွဲ့များက ဒီဖရိမ်ဝပ်များကို ဘယ်လို အသုံးပြုကာ သူတို့၏ အေးဂျင့်၏ စွမ်းဆောင်ရည်များကို အမြန် prototype, iterate နှင့် တိုးတက်အောင် ပြုလုပ်နိုင်သလဲ?
- Microsoft မှ ဖန်တီးထားသော ဖရိမ်းဝါ့ခ်နှင့် ကိရိယာများ (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> နှင့် <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>) ကြား အချက်ကွာခြားမှုများက ဘာတွေလဲ?
- ကျွန်တော့် ရှိပြီးသား Azure စနစ်ကိရိယာတွေကို တိုက်ရိုက် ပေါင်းစည်းနိုင်မလား၊ ဒါမှမဟုတ် အလိုအလျောက်ဖြေရှင်းချက်တွေပဲ လိုအပ်မလား?
- Microsoft Foundry Agent Service ဆိုတာ ဘာလဲ၊ ဒါကကျွန်တော့်ကို ဘယ်လို ကူညီပေးနေလဲ?
- မည်သည့် Microsoft အေးဂျင့်အမျိုးအစားတွေက သင့်လိုအပ်ချက်များနှင့် ကိုက်ညီပြီး Microsoft Copilot harness (ကြိုတင်ကြည့်ရှုခြင်း) က ဆော့ဖ်ဝဲအလုပ်ချိန်ကိုဘယ်လို ပြောင်းလဲပေးသလဲ?

## သင်ယူရမည့် ရည်မှန်းချက်များ

ဤသင်ခန်းစာရဲ့ ရည်မှန်းချက်များမှာ သင်ကို ကူညီပေးရန် ဖြစ်သည် -

- AI ဖရိမ်းဝါ့ခ်ရဲ့ အခန်းကဏ် AI ဖန်တီးမှု၌
- ပါတယ် အိမ်နည်းစနစ်ရှိ ဇာတ်ကောင်တွေ ရှာဖွေနိုင်ဖို့ AI ဖရိမ်းဝါ့ခ်တွေကို အသုံးပြုနည်း
- AI ဖရိမ်းဝါ့ခ်များက  ရရှိနိုင်သော အဓိက စွမ်းဆောင်ရည်များ
- Microsoft Agent Framework နဲ့ Microsoft Foundry Agent Service ရဲ့ ကွာခြားချက်များ
- မည်သူမှ အုပ်ချုပ်မှု နှင့် runtime ကို ကက်ဆာ၊ Microsoft agent မျိုးကွဲရွေးချယ်နည်း၊ နှင့် Microsoft Copilot harness ( ကြိုတင် ကြည့်ရှုခြင်း) ကို agent မျိုးကွဲမှ ခွဲခြားနားလည်ခြင်း

## AI Agent Frameworks ဆိုတာဘာလဲ၊ ဒါတွေက ဖန်တီးသူတွေကို ဘာတွေ ဒါဏ်းပေးသလဲ?

ရိုးရိုး AI Frameworks တွေက သင့် app တွေထဲ AI ပေါင်းစပ်ဖို့ ကူညီပေးနိုင်ပြီး ဒီ app တွေကို အောက်ပါအတိုင်း ပိုမိုကောင်းမွန်အောင်လုပ်ပေးနိုင်သည် -

- **ပုဂ္ဂိုလိကသိမ့်ဇ်နှင့် မျှဝေမှု**: AI က အသုံးပြုသူကျင့်စဉ်နဲ့ ဆန္ဒတွေကို ကြည့်ရှုဝေတာဝန်းခွဲခြားပြီး ပုဂ္ဂိုလိက အကြံပြုချက်များ၊ မီဒီယာများနှင့် အတွေ့အကြုံများ ပေးတယ်။
ဥပမာ- Netflix လို ရုပ်ရှင်/ဇာတ်လမ်းများ ကိုကြည့်ရှုမှတ်တမ်းအပေါ်မူတည်၍ စိတ်ဝင်စားစရာဇာတ်လမ်းများကို AI က တိုက်တွန်းပေးလေ့ရှိသည်၊ ယင်းက အသုံးပြုသူ ဂိတ်ဝင်စားမှုနှင့် စိတ်ကျေနပ်မှု တိုးတက်စေသည်။
- **အလိုအလျောက်လုပ်ဆောင်မှုနှင့် ထိရောက်မှု**: AI က ထပ်ခါထပ်ခါလုပ်ရသော အလုပ်များကို အလိုအလျောက် ပြုလုပ်ပြီး၊ လုပ်ငန်းစဉ်များကို စမ်းသပ်နှိုင်းယှဉ်ဆောင်ရွက်နိုင်ပြီး ထိရောက်မှု မြှင့်တင်ပေးသည်။
ဥပမာ- ဖောက်သည်ဝန်ဆောင်မှုပလက်ဖောင်းများမှာ AI အစွမ်းထက် ဘော့များကို သုံးပြီး မေးခွန်းများကို ဖြေရှင်းပေးကာ အဖြေစာတိုများ ပြန်လည်ပေးနိုင်ပြီး လူ့အစွမ်းထက် ဝန်ဆောင်မှုပေးသူများကို စာမေးမယ့်လုပ်ငန်းများမှ လွတ်မြောက်စေသည်။
- **အသုံးပြုသူ အတွေ့အကြုံ တိုးတက်မှု**: AI က အသံအသိအမှတ်ပြုခြင်း၊ သဘာဝဘာသာစကား အာရုံခံခြင်း၊ မျှော်မှန်းတန်းမဲ့ စာသားများ သုံးခြင်းကဲ့သို့သော ဉာဏ်မြောက်သော လုပ်ဆောင်ချက်များဖြင့် အသုံးပြုသူ အတွေ့အကြုံကို တိုးတက်စေသည်။
ဥပမာ- Siri နှင့် Google Assistant ကဲ့သို့သော အမှတ်တံဆိပ်များသည် အသံအမိန့်များကို နားလည်ပြီး ဖြေကြားပေးရန် AI ကို အသုံးပြု၍ အသုံးပြုသူများကို စက်ပစ္စည်းများနှင့် အလွယ်တကူ မျှဝေစေသည်။

### ဒါက အလွန်ကောင်းမယ် ဆိုတော့ AI Agent Framework လိုအပ်မှု ဘာလဲ?

AI Agent frameworks တွေဟာ AI framework ရဲ့ထက်ပိုပြီး တီထွင်ထားတာပါ။ ဒါတွေက ဉာဏ်ရှိသော agent များ ဖန်တီးပေးရန် ရည်ရွယ်ပြီး အသုံးပြုသူနှင့် အခြား agent များ၊ ပတ်ဝန်းကျင်နှင့် ဆက်သွယ် ဆောင်ရွက်နိုင်ပြီး ပိုမိုထူးခြားသော ရည်မှန်းချက်များကို ပြည့်မှီစေသည်။ ဤ agent များမှာ ကိုယ်ပိုင် အပြုအမူများ ပြသနိုင်ပြီး ဆုံးဖြတ်ချက်ချနိုင်သည်။ သို့ရာတွင် အခြေအနေများ ပြောင်းလဲလာမှုကို ကိုက်ညီလိုက်လျော သွားနိုင်သည်။ AI Agent Frameworks ရဲ့ အဓိက စွမ်းဆောင်ရည်အချို့ကို ကြည့်ကြရအောင် -

- **Agent များ ပူးပေါင်းဆောင်ရွက်ခြင်း နှင့် စည်းမှတ်မှု**: စုံလင်သော လုပ်ငန်းများကို ဖြေရှင်းနိုင်ရန် အများအပြား AI agent များကို ပူးတွဲ ဆောင်ရွက်၍ ဆက်သွယ်မှုနှင့် စည်းမှတ်မှု ကိရိယာများ ပေးစွမ်းသည်။
- **လုပ်ငန်းတိုင်း သက်ဆိုင်ရာ အလိုအလျောက်လုပ်ဆောင်မှုနှင့် စီမံခန့်ခွဲမှု**: အဆင့်မြင့် workflow များကို အလိုအလျောက်ပြုလုပ်ခြင်း၊ လုပ်ငန်း ဝေမျှခြင်းနှင့် တိုးတက်သောအလုပ်စီမံရေးကိန်းများကို ပံ့ပိုးပေးသည်။
- **အကြောင်းအရာ နားလည်မှုနှင့် သက်ဆိုင်မှုပြောင်းလဲမှု**: Agent များကို ပတ်ဝန်းကျင်အခြေအနေကို နားလည်နိုင်ခြင်း၊ ပြောင်းလဲမှုများကို ကိုက်ညီလိုက်လျော အသုံးပြုမှု ဆောင်ရွက်နိုင်စေသည်။

အကျုးချုပ်ကတော့ Agent များက သင့်အား ပို၍လုပ်ဆောင်ပေးနိုင်စေသလို အလိုအလျောက်လုပ်ဆောင်မှုကို မြှင့်တင်ပေးကာ ပတ်ဝန်းကျင်မှ သင်ယူ၍ တိုးတက်လာနိုင်သော ဉာဏ်ရှိစနစ်များ ဖန်တီးနိုင်စေသည်။

## Agent ၏ စွမ်းဆောင်ရည်များကို ဘယ်လို အမြန် prototype ဖန်တီး၊ ပုံစံပြန်ဆန်းစစ်ခြင်း၊ တိုးတက်အောင်လုပ်မလဲ?

ဒါဟာ လျင်မြန်စွာ ရွေ့လျားနေတဲ့ လောကဖြစ်ပေမယ့်၊ ပိုမိုမြန်မြန် prototype ဖန်တီးခြင်းနှင့် ပုံစံပြန်သစ်ခြင်းတွေအတွက် ပုံမှန်အသုံးပြုတဲ့ အရာတချို့ရှိသည်။ အထူးသဖြင့် module component များ၊ ပူးပေါင်းမှုကိရိယာများနှင့် အချိန်နဲ့ တပြေးညီ သင်ယူမှုများဖြစ်သည်။ မကြာခဏ ကြည့်လိုက်ပါအုံး -

- **Module အစိတ်အပိုင်းများ သုံးစွဲပါ။** AI SDK များတွင် AI နှင့် မှတ်ဉာဏ် ချိတ်ဆက်မှုများ၊ သဘာဝဘာသာစကား သို့မဟုတ် code plugins ဖြင့် ဖန်တီးထားသော function ခေါ်ဆိုမှုများ၊ prompt အတန်းလေးများ နှင့် အခြား component များ ပါဝင်သည်။
- **ပူးပေါင်းမှုကိရိယာများကို အသုံးချပါ။** အကြောင်းအရာများနှင့် တာဝန်များ သတ်မှတ်ပြီး agent များ ဒီဇိုင်းဆွဲကာ ပူးပေါင်းလုပ်ဆောင်မှုများ စမ်းသပ် အပြောင်းအလဲ လုပ်ဆောင်နိုင်ပါသည်။
- **အချိန်နဲ့ တပြေးညီ သင်ယူပါ။** Agent များ၏ လုပ်ဆောင်မှုများကို တုံ့ပြန်မှတ်ချက်များ ရယူပြီး တက်တူးတည်ဆဲ ပြင်ဆင်သွားနိုင်သည်။

### Module အစိတ်အပိုင်းများ အသုံးပြုခြင်း

Microsoft Agent Framework ကဲ့သို့သော SDK များတွင် AI ချိတ်ဆက်မှုများ၊ ကိရိယာ သတ်မှတ်ချက်များနှင့် agent စီမံခန့်ခွဲမှုများ အစိတ်အပိုင်း pre-built ပေးသည်။

**အသင်းများ အတွက် အသုံးပြုနိုင်သည့် နည်းလမ်း:** အသင်းများသည် အစိတ်အပိုင်းများကို အလျင်အမြန် စုပေါင်းဖန်တီးနိုင်ပြီး နမူနာပုံစံများကို ယူရင်း လျင်မြန်စွာ စမ်းသပ် ဆန်းစစ်ခြင်း ပြုလုပ်နိုင်သည်။

**လက်တွေ့တွင် ဘယ်လို လုပ်ဆောင်သည်:** အသုံးပြုသူ input မှ မှန်ကန်သော ပညာအချက်အလက်များ ချဉ်းကပ် ဖော်ထုတ်ရန် pre-built parser, ဒေတာ မွတ်ဉာဏ် module, နှင့် အသုံးပြုသူနှင့် ဆက်သွယ်ရန် prompt generator များကို အသုံးပြုနိုင်သည်။ အစိတ်အပိုင်းများကို သီးခြားတည်ဆောက်ရန် မလိုပါ။

**နမူနာ ကုဒ် စာသား**: Microsoft Agent Framework နှင့် `FoundryChatClient` ကို သုံးကာ အသုံးပြုသူ input ကို tool ခေါ်ဆိုမှုဖြင့် တုံ့ပြန်ရန် ဥပမာ တစ်ခုပြပါမည် -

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

ဤဥပမာတွင် သင့်အနေဖြင့် အသုံးပြုသူ input ထဲမှ ပြည်တွင်းရာထူး၊ တည်နေရာနှင့် အချိန်တို့ကို တိကျစွာဖော်ထုတ်ရန် pre-built parser ကို အနည်းငယ်အကျိုးရှိစွာအသုံးပြုပြီး လုပ်ဆောင်နည်းမြင့်မားသော အကြောင်းအရာအပေါ် အာရုံစိုက်မှုရှိသည်။

### ပူးပေါင်းလုပ်ဆောင်မှုကိရိယာများကို အသုံးချခြင်း

Microsoft Agent Framework ကဲ့သို့သော ဖရိမ်းဝါ့ခ်များသည် အများအပြား agent များကို ပူးပေါင်းလုပ်ဆောင်နိုင်သည့် နည်းပညာ ပံ့ပိုးပေးသည်။

**အသင်းများ အတွက် အသုံးပြုနည်း**: အသင်းများသည် သူတစ်ဖက်သူအား တာဝန် သတ်မှတ်၍ ပူးပေါင်းလုပ်ဆောင်မှု စမ်းသပ်၊ ပြင်ဆင်ကောင်းမွန်စေရန်။

**လက်တွေ့အရ လုပ်ဆောင်ပုံ**: တာဝန်စုံ agent အသီးသီး လုပ်ဆောင်နေစေနိုင်ပြီး ပူးပေါင်း ဆက်သွယ်၍ စုံလင်သော ရလဒ်ရရှိအောင် စီမံနိုင်ပါသည်၊ ဥပမာ အသုံးပြုသူ မေးခွန်း ဖြေဆိုရန်။

**နမူနာ ကုဒ် (Microsoft Agent Framework)**:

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

ယခင် ကုဒ်မှာ အများ agent များ ပါဝင်သော တာဝန်ကို အကောင်အထည်ဖော်နေကြောင်းမြင်ရသည်။ agent တစ်ဦးစီမှာ အထူးဖန်ဆင်းမှုယူထားကာ တာဝန် အောင်မြင်ရေးအတွက် စည်းညှိလုပ်ဆောင်ကြသည်။ 

### အချိန်နဲ့ တပြေးညီ သင်ယူခြင်း

ထိပ်တန်း ဖရိမ်းဝါ့ခ်များတွင် အချိန်နဲ့တပြေးညီ အခြေအနေ နားလည်မှုနှင့် သက်ဆိုင်မှု ပြောင်းလဲမှု စွမ်းရည်များ ပါဝင်သည်။

**အသင်းများ အတွက် အသုံးပြုနည်း**: အပြန်အလှန် သုံးသပ်မှတ်ချက် စနစ်များ တည်ဆောက်၍ agent များကို သင်ယူကာ သတ္တိပြုနှောင့်နှေးမှုများ ပြင်ဆင်ရာ မှတ်သားမှုကို တိုးတက်စေသည့် စက်မှုလုပ်ငန်းများ ဖန်တီးနိုင်သည်။

**လက်တွေ့ အကောင်အထည်ဖော်ပုံ**: Agent များသည် အသုံးပြုသူမှ တုံ့ပြန်ချက်များ၊ ပတ်ဝန်းကျင်ဒေတာနှင့် တာဝန်ရလဒ်များကို ဝေစု၍ သိမြင်မှုအခြေခံအား ပြန်လည်သွင်း၊ ဆုံးဖြတ်မှုအယ်လဂေါရစ်သမ်များကို ပြင်ဆင်ကာ ကောင်းမွန်မှုမြှင့်တင်သည်။

## Microsoft Agent Framework နဲ့ Microsoft Foundry Agent Service ကြား ရှိ ကွာခြားချက်များက ဘာတွေလဲ?

ဤနည်းလမ်းများကို နှိုင်းယှဉ်နိုင်သော နည်းစနစ်များစွာရှိပေမယ့် အောက်ပါ အဓိက ကွာခြားချက်များကို လေ့လာကြည့်ကြရအောင်။

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework သည် `FoundryChatClient` ဖြင့် AI agent များ ဖန်တီးရန် အဆင့်မြှင့် SDK တစ်ခုကို ပံ့ပိုးပေးသည်။ Azure OpenAI မော်ဒယ်များကို အသုံးပြု၍ အလိုအလျောက် ကိရိယာခေါ်ဆိုမှုများ၊ စကားပြောစီမံခန့်ခွဲမှုနှင့် Azure လက်မှတ်ဝန်ဆောင်မှုဖြင့် လုံခြုံရေး အဆင့်မြှင့်ထားသည်။

**အသုံးပြုမှုအမျိုးအစားများ**: ကိရိယာအသုံးပြုမှု၊ အဆင့်မြင့် workflow များ နှင့် စီးပွားရေး ပေါင်းသင်းမှုအတွက် လူသုံးလက်ကိုင် AI agent များ ဖန်တီးခြင်း။

Microsoft Agent Framework ရဲ့ အဓိက မှတ်ချက်များမှာ -

- **Agent များ**. `FoundryChatClient` ဖြင့် agent တစ်ခုဖန်တီးပြီး အမည်၊ အညွှန်းစာများနှင့် ကိရိယာများ သတ်မှတ်နိုင်သည်။ agent သည် -
  - **အသုံးပြုသူ စကား မက်ဆေ့ခ်ျများကို အစီအစဉ်တကျထုတ်ယူပြီး Azure OpenAI မော်ဒယ်ဖြင့် တုံ့ပြန်ချက်များ ပြန်လည်ပေးနိုင်သည်။**
  - **စကားပြော အတောအတွင်းအခြေအနေပေါ်မူတည်ပြီး ကိရိယာများကို အလိုအလျောက် ခေါ်ဆိုနိုင်သည်။**
  - **စကားပြောအခြေအနေကို မကြာခဏ ထိန်းသိမ်းနိုင်သည်။**

  အောက်မှာ agent တစ်ခု ဖန်တီးနည်း အတိုကောက် ကုဒ်ကို ပြထားသည်။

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

    response = await agent.run("Hello, World!")
    print(response)
    ```

- **ကိရိယာများ**. Framework သည် Python function အနေနဲ agent အလိုအလျောက် ခေါ်နိုင်သည့် ကိရိယာများ သတ်မှတ်ရာ ပံ့ပိုးပေးသည်။ agent ဖန်တီးစဉ်ကိရိယာများကို မှတ်ပုံတင်သည်။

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

- **အများ Agent ပူးပေါင်း ဆောင်ရွက်ခြင်း**. အမျိုးမျိုးသော အထူးပြု အေးဂျင့်များ ဖန်တီးပြီး သူတို့ကို ပူးပေါင်း စီမံနိင်သည်။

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

- **Azure Identity Integration**. ဖရေမ်းဝတ်ကာသည် ကီးမလိုအပ်သောလုံခြုံသောအတည်ပြုမှုအတွက် `AzureCliCredential` (သို့မဟုတ် `DefaultAzureCredential`) ကို အသုံးပြုသည်၊ API key များကို တိုက်ရိုက်စီမံခန့်ခွဲရန် လိုအပ်မှုကို ဖယ်ရှားပေးသည်။

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (ယခင်က Azure AI Agent Service ဟူ၍သိရှိကြသည်) သည် အေးဂျင့်များ ပြုလုပ်ခြင်း၊ ထုတ်လုပ်ခြင်းနှင့် တိုးချဲ့ခြင်းအတွက် စီမံခန့်ခွဲထားသော ပလက်ဖောင်းဖြစ်သည်။ ၎င်းသည် prompt အေးဂျင့်များ၊ အသံအခြေပြု prompt အေးဂျင့်များနှင့် အိမ်ရှင်ထားသော အေးဂျင့်များကို ထောက်ပံ့ပေးပြီး Microsoft Foundry မှ မော်ဒယ်များနှင့် ကိရိယာများကို ထောက်ပံ့ပေးသည်။

Foundry သည် ကိုယ်ပိုင်အတည်ပြုမှု၊ တိုးချဲ့နိုင်မှုနှင့် ကြည့်ရှုနိုင်မှုကို ပံ့ပိုးပေးသည်။ သင်၏အေးဂျင့်အမျိုးအစားရွေးချယ်မှုသည် Foundry မှ အုပ်ချုပ်မှုကို စီမံခန့်ခွဲပေးမည်သို့မဟုတ် သင့်အေးဂျင့်ကုဒ်ကို မိမိစီတန်းသွားမည်ကို ဆုံးဖြတ်သည်။

ဤသင်ရိုးမှာ Microsoft Agent Framework ကို Foundry Agent Service V2 နှင့်အတူ အသုံးပြုသည်။ Framework ကုဒ်ကို Foundry စီမံခန့်ခွဲသော အိမ်ရှင်ထားသော အေးဂျင့်အဖြစ် ထုတ်လွှင့်ပါ။

ကြိုမြင်ခွင့်အခြေအနေသည် တတ်နိုင်မှုပေါ်မူတည်သည်။ Microsoft Copilot harness (ကြိုမြင်) သည် ရွေးချယ်လမ်းညွှန် အချိန်ပြေးဖြစ်ပြီး ဝန်ဆောင်မှုတစ်ခုလုံး၏ အခြေအနေမဟုတ်ပါ။

အောက်ပါ SDK စနစ်နည်းများနှင့် thread/run အကြောင်းအရာများသည် အဟောင်း Agent Service API ကို ဖော်ပြထားပြီး သင်၏သင်တန်း V2 Responses API stack မဟုတ်ပါ။ ဖြေရှင်းချက်အတွက် ချိတ်ဆက်ထားသော [လက်ရှိ prompt-agent အတွင်းရေးအချက်အလက်](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents) ကို အသုံးပြုပါ။ အဟောင်း ဥပမာတွင် အသုံးပြုသူသတ်မှတ်ထားသော ကိရိယာဖြင့် အေးဂျင့်တစ်ခု ဖန်တီးသည်။

```python
import asyncio
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

# Define tool functions
def get_specials() -> str:
    """Provides a list of specials from the menu."""
    return """
    Special Soup: Clam Chowder
    Special Salad: Cobb Salad
    Special Drink: Chai Tea
    """

def get_item_price(menu_item: str) -> str:
    """Provides the price of the requested menu item."""
    return "$9.99"


async def main() -> None:
    credential = DefaultAzureCredential()
    project_client = AIProjectClient.from_connection_string(
        credential=credential,
        conn_str="your-connection-string",
    )

    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="Host",
        instructions="Answer questions about the menu.",
        tools=[get_specials, get_item_price],
    )

    thread = project_client.agents.create_thread()

    user_inputs = [
        "Hello",
        "What is the special soup?",
        "How much does that cost?",
        "Thank you",
    ]

    for user_input in user_inputs:
        print(f"# User: '{user_input}'")
        message = project_client.agents.create_message(
            thread_id=thread.id,
            role="user",
            content=user_input,
        )
        run = project_client.agents.create_and_process_run(
            thread_id=thread.id, agent_id=agent.id
        )
        messages = project_client.agents.list_messages(thread_id=thread.id)
        print(f"# Agent: {messages.data[0].content[0].text.value}")


if __name__ == "__main__":
    asyncio.run(main())
```

### အခြေခံအယူအဆများ

Microsoft Foundry Agent Service တွင် အောက်ပါ အခြေခံအယူအဆများ လက်ခံထားသည်။

- **အေးဂျင့်**။ Microsoft Foundry Agent Service သည် Microsoft Foundry နှင့် ပေါင်းစပ်ထားသည်။ Microsoft Foundry အတွင်း AI Agent တစ်ဦးသည် ရှာဖွေမှု (RAG) ဖြေရှင်းပေးခြင်း၊ လုပ်ဆောင်ချက်များ ဖော်ဆောင်ခြင်း သို့မဟုတ် လုံးဝ လုပ်ငန်းစဉ်များ အလိုအလျောက်ပြုလုပ်ပေးနိုင်သော "နားလည်သော" microservice တစ်ခုအဖြစ် လုပ်ဆောင်သည်။ ၎င်းသည် ဇာတ်ကောင် AI မော်ဒယ်များ၏ စွမ်းအားနှင့် အကောင်အထည်ဖော်ရန် လိုအပ်သော ကိရိယာများကို ပေါင်းစည်းပြီး အမှန်တကယ် ဒေတာရင်းမြစ်များအား အသုံးပြုနိုင်ရန် လုပ်ဆောင်သည်။ အေးဂျင့် ဥပမာတစ်ရပ်မှာ -

    ```python
    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="my-agent",
        instructions="You are helpful agent",
        tools=code_interpreter.definitions,
        tool_resources=code_interpreter.resources,
    )
    ```

    ဤဥပမာတွင် အေးဂျင့်ကို မော်ဒယ် `gpt-5-mini` နှင့် အမည် `my-agent`၊ ညွှန်ကြားချက် `You are helpful agent` တို့ဖြင့် ဖန်တီးထားသည်။ အေးဂျင့်သည် ကုဒ်အဓိပ္ပာယ်ဖတ်ခြင်း တာဝန်များ ဆောင်ရွက်ရန် ကိရိယာများနှင့် အရင်းအမြစ်များကို ပိုင်ဆိုင်ထားသည်။

- **Thread နှင့် မက်ဆေ့ခ်ျများ**။ Thread သည် အရေးပါတဲ့ အယူအဆတစ်ခုဖြစ်သည်။ ၎င်းသည် အေးဂျင့်နှင့် အသုံးပြုသူအကြား ဆက်သွယ်မှု သို့မဟုတ် အပြန်အလှန် အဖြေများကို ကိုယ်စားပြုသည်။ Thread များသည် စကားပြောပွဲ တိုးတက်မှုကို တွဲဖက်စောင့်ကြည့်ရန်၊ ပတ်ဝန်းကျင်သတင်းအချက်အလက်ကို သိမ်းဆည်းရန်နှင့် ဆက်သွယ်မှုအခြေအနေကို စီမံရန် အသုံးပြုနိုင်သည်။ Thread ဥပမာတစ်ခုမှာ -

    ```python
    thread = project_client.agents.create_thread()
    message = project_client.agents.create_message(
        thread_id=thread.id,
        role="user",
        content="Could you please create a bar chart for the operating profit using the following data and provide the file to me? Company A: $1.2 million, Company B: $2.5 million, Company C: $3.0 million, Company D: $1.8 million",
    )
    
    # Ask the agent to perform work on the thread
    run = project_client.agents.create_and_process_run(thread_id=thread.id, agent_id=agent.id)
    
    # Fetch and log all messages to see the agent's response
    messages = project_client.agents.list_messages(thread_id=thread.id)
    print(f"Messages: {messages}")
    ```

    အထက်ပါကုဒ်တွင် thread တစ်ခု ဖန်တီးထားသည်။ ထိုနောက် မက်ဆေ့ချျတစ်ခုကို thread သို့ ပို့သည်။ `create_and_process_run` ကို ခေါ်၍ thread ပေါ်တွင် အလုပ်ဆောင်ရန် အေးဂျင့်ကို မေတ္တာရပ်ခံသည်။ နောက်ဆုံးတွင် မက်ဆေ့ခ်ျများကို ဂရမ်စာရင်းထုတ်ပြီး အေးဂျင့်၏ တုံ့ပြန်ချက်ကို စစ်ဆေးသည်။ မက်ဆေ့ချ်များသည် အသုံးပြုသူနှင့်အေးဂျင့်အကြား စကားပြောမှုတိုးတက်မှုကို ပြသသည်။ ထို့အပွါ့ မက်ဆေ့ခ်ျများသည် စာသား၊ ပုံ၊ ဖိုင် စတာများမှာ မတူကွဲပြားသော အမျိုးအစားများဖြစ်နိုင်ကြောင်း နားလည်ဖြစ်ဖို့ လည်းအရေးကြီးသည်။ ၎င်းသည် အေးဂျင့်၏အလုပ်လုပ်မှုအဖြစ် ဥပမာပုံတစ်ပုံ သို့မဟုတ် စာသားတုံ့ပြန်ချက်တစ်ခု ဖြစ်လာနိုင်သည်။ တီထွင်သူတစ်ဦးအနေနှင့် ထိုသတင်းအချက်အလက်များကို တုံ့ပြန်ချက်ကို နောက်ပိုင်း ဆက်လက်ဖြေရှင်းရန် သို့မဟုတ် အသုံးပြုသူထံပြသရန် အသုံးပြုနိုင်သည်။

- **Microsoft Agent Framework နှင့် ပေါင်းစည်းသည်**။ Microsoft Foundry Agent Service သည် Microsoft Agent Framework နှင့် တပြိုင်နက်ပေါင်းစည်း၍ အေးဂျင့်များကို `FoundryChatClient` သုံး၍ တည်ဆောက်ပြီး Agent Service ဖြင့် ထုတ်လွှင့်နိုင်သော ပေါင်းစည်းထားသောစနစ်ဖြစ်သည်။

**အသုံးပြုမှု**: Microsoft Foundry Agent Service သည် လုံခြုံမှု၊ တိုးချဲ့မှုနှင့် ကိုက်ညီမှုရှိသော AI အေးဂျင့် ထုတ်လွှင့်မှုလိုအပ်သော ကုမ္ပဏီအသုံးချမှုများအတွက် ဒီဇိုင်းရေးဆွဲထားသည်။

## ဒီနည်းလမ်းတွေကြား ဘာကွာခြားချက်ရှိသလဲ?
 
ပေါင်းစပ်မှုရှိသလို တချို့မှာ ဒီဇိုင်း၊ စွမ်းဆောင်ရည်နှင့် ရည်ရွယ်ချက်အသုံးချမှုများတွင် အဓိကကွာခြားချက်များ ရှိသည်။
 
- **Microsoft Agent Framework (MAF)**: AI အေးဂျင့်များ တည်ဆောက်ရန် ပြင်ဆင်ပြီး SDK ဖြစ်သည်။ เครื่องมือခေါ်ဆိုမှု၊ စကားပြောသိမ်းဆည်းမှုနှင့် Azure အတည်ပြုအစိတ်အပိုင်းများ ပါဝင်သည့် API တစ်ခု ပေးသည်။
- **Microsoft Foundry Agent Service**: Microsoft Foundry တွင် အေးဂျင့်များအတွက် ပလက်ဖောင်းနှင့် ထုတ်လွှင့်စနစ်ဖြစ်သည်။ Azure OpenAI, Azure AI Search, Bing Search နှင့် ကုဒ်အကောင်အထည်ဖော်မှု ဝန်ဆောင်မှုများနှင့် BUILT-IN ချိတ်ဆက်မှု ပံ့ပိုးပေးသည်။
 
ဘာကိုရွေးချယ်ရမည်ဆိုတာ မသေချာသေးပါသလား?

### အသုံးပြုမှုအမျိုးအစားများ
 
အောက်ဖော်ပြထားသည့် ပြသာနာများအား ဖြေရှင်းနိုင်အောင် ကြိုးစားကြည့်အပ်သည်-
 
> Q: ကျွန်ုပ်သည် ထုတ်လုပ်မှု AI အေးဂျင့် app များ တည်ဆောက်နေပြီး လျင်မြန်စွာ စတင်လိုသည်
>

>A: Microsoft Agent Framework သည် ရွေးချယ်ရန် အကောင်းဆုံးဖြစ်သည်။ `FoundryChatClient` သုံး၍ ကိရိယာနှင့် ညွှန်ကြားချက်များဖြစ်သော အေးဂျင့်များကို နည်းနည်းကုဒ်သာဖြင့် သတ်မှတ်နိုင်သည့် ရိုးရှင်းပြီး Python စတိုင် API ပေးပါသည်။

>Q: ကျွန်ုပ်သည် Azure ပေါ်တွင် Search, ကုဒ်အကောင်အထည်ဖော်မှုများ အပါအဝင် ကုမ္ပဏီအဆင့် ထုတ်လွှင့်မှု လိုအပ်သည်
>
> A: Microsoft Foundry Agent Service သည် အကောင်းဆုံးရွေးချယ်မှုဖြစ်သည်။ မော်ဒယ်များစွာအတွက် BUILT-IN ပံ့ပိုးမှု၊ Azure AI Search, Bing Search နှင့် Azure Functions ပံ့ပိုးမှုနှင့်အတူ Foundry Portal တွင် အေးဂျင့်များ ဖန်တီးရန်နှင့် ကြီးမားစွာ ထုတ်လွှင့်ရန် အဆင်ပြေစေသည်။
 
> Q: ကျွန်ုပ် မေးခွန်းတွေ ရှုပ်သေးသလိုဖြစ်သည်၊ ရွေးချယ်စရာတစ်ခုပဲ ပြပေးပါ
>
> A: Microsoft Agent Framework ဖြင့် သင့်အေးဂျင့်များ တည်ဆောက်ခြင်းကို စတင်ပြီး ထုတ်လုပ်မှုတွင် ထုတ်လွှင့်၊ တိုးချဲ့ရန် Microsoft Foundry Agent Service ကို အသုံးပြုပါ။ ဤနည်းလမ်းသည် အေးဂျင့် အတွင်းရေးဆွဲမှုကို လျင်မြန်စွာ ပြုပြင်ပြောင်းလဲစေပြီး ကုမ္ပဏီအသုံးချမှုဖျော်ဖြေပေးရန် လမ်းညွှန်ချက် ရှိသည်။
 
အဓိက ကွာခြားချက်များကို ဇယားတစ်ခုတွင် အကျဉ်းချုပ်ကြည့်မည်-

| Framework | အာရုံစိုက်ရာ | အခြေခံအယူအဆ | အသုံးပြုမှုများ |
| --- | --- | --- | --- |
| Microsoft Agent Framework | ကိရိယာခေါ်ယူခြင်း ပါဝင်သည့် လွယ်ကူတိကျသည့် agent SDK | Agents, Tools, Azure Identity | AI agents တည်ဆောက်ခြင်း၊ ကိရိယာအသုံးပြုခြင်း၊ ရှေ့စဉ်လှုပ်ရှားမှုများလုပ်ဆောင်ခြင်း |
| Microsoft Foundry Agent Service | အသုံးပြုရလွယ်ကူသော မော်ဒယ်များ၊ စီးပွားရေးလုံခြုံမှု၊ ကုဒ်ပြုလုပ်ခြင်း၊ ကိရိယာခေါ်ယူခြင်း | မော်ဂျူးဖွဲ့စည်းမှု၊ ပူးပေါင်းဆောင်ရွက်မှု၊ လုပ်ငန်းချိန်ညှိခြင်း | လုံခြုံပြီး စွမ်းဆောင်ရည်မြင့်၊ ကိုက်ညီတည့်တဲ့ AI agent တပ်ဆင်မှု |

## Microsoft agent များကို တစ်ကြည့်သေချာကြည့်ခြင်း

Microsoft သည် agent များကို ပလက်ဖောင်းအလိုက် ခွဲခြားသည်၊ ထို့ကြောင့် တူညီသော စကားလုံးသည် မတူညီသောရွေးချယ်မှုများကို ဖော်ပြနိုင်သည်။ မေးခွန်းတစ်ခုနဲ့ စတင်ပါ - **နောက်ဆက်တွဲနှင့် runtime ကို ပိုင်ဆိုင်သူမှာ Microsoft ဒါမှမဟုတ် သင်လား?** နောက်ဆက်တြဲသည် နောက်တစ်ခုမှာဘယ်လိုလုပ်မလဲကိုဆုံးဖြတ်ခြင်းဖြစ်သည်။ မော်ဒယ်ခေါ်ဆိုခြင်း၊ ကိရိယာအသုံးပြုခြင်း၊ သို့မဟုတ်အလုပ်ကိုယ်စားပေးခြင်းတို့ပါဝင်သည်။ Runtime သည် ထိုအဆင့်များကို အကောင်အထည်ဖော်သော ပတ်ဝန်းကျင်ဖြစ်သည်။

အဲဒီမေးခွန်းကို အတိုးပါ agent အမျိုးအစားများနှင့် ခွဲခြားထားပါ။ ရည်မှန်းချက်အရ ခရီးသွားအကူအညီကသူ့ကိုတည်ဆောက်ဖို့ Microsoft platform များအမျိုးမျိုးကိုသုံးနိုင်သည်။ ဒီမှာ သင်တည်ဆောက်ပြုလုပ်နည်းနဲ့ အလုပ်သွားစေဖို့ ရွေးချယ်တာဖြစ်ပြီး ရည်မှန်းချက်မပြောင်းလဲပါ။ ပထမဆုံး agent ရဲ့အကောင်အထည်ဖော်မှုမှာ မည်မျှကိုပိုင်ဆိုင်ဖို့လိုသလဲဆိုတာဆုံးဖြတ်ပါ၊ နောက်တစ်ခုမှာ platform ရွေးချယ်စရာတွေ နှိုင်းယှဉ်ပါ။

### Microsoft 365 Copilot

သင့်အသုံးပြုသူများ Microsoft 365 Copilot မှာ အလုပ်လုပ်ပါက Copilot ရဲ့ engine ကို တိုးချဲ့ခြင်းနဲ့ ကိုယ်ပိုင် engine ပါသော agent ကို ချိတ်ဆက်ခြင်းကြားမှ ရွေးချယ်နိုင်သည်။ နှစ်ခုစလုံးမှာ လူတွေ အလုပ်လုပ်တဲ့နေရာမှာ agent ပါနိုင်သည်။ အရေးကြီးဆုံးကတော့ agent ရဲ့ မော်ဒယ်များနှင့် နောက်ဆက်တြဲကို ဘယ်သူထိန်းချုပ်မလဲဆိုတာဖြစ်သည်။

| အမျိုးအစား | အရာလည်း | ဘယ်သူ လည်ပတ်သလဲ | ဘာနဲ့ တည်ဆောက်မလဲ |
| --- | --- | --- | --- |
| စကားရပ်ကြေညာ agent | သင့်ညွှန်ပြချက်များ၊ အသိပညာ၊ လုပ်ဆောင်ချက်များကို Copilot ရဲ့ orchestrator နဲ့ မော်ဒယ်တွေသို့ ထည့်သွင်းသည်။ Microsoft 365 လုံခြုံရေး၊ ကိုက်ညီစေရေး နှင့် တာဝန်ရှိ AI လိုအပ်ချက်များကို ဆက်ခံသည်။ | Microsoft က Microsoft 365 အတွင်း engine ကို လည်ပတ်သည်။ ကိုယ်ပိုင် agent hosting မလိုပါ။ | Agent Builder သို့မဟုတ် Copilot Studio; Work IQ Dev Tools သည်လက်ရှိ အသုံးပြုရန် အကြံပြုထားသော pro-code အခြေအနေများဖြစ်သည်။ |
| ကိုယ်ပိုင် engine agent | မော်ဒယ်များ၊ နောက်ဆက်တြဲ၊ အသိပညာနှင့် ကျွမ်းကျင်မှုများကို ရွေးချယ်ပြီး အဆင့်ရှိ၊ လွတ်လပ်တဲ့ သို့မဟုတ် agent-to-agent အခြေအနေများအတွက် အသုံးပြုသည်။ | သင်ရွေးချယ်သော engine ကို Copilot built-in orchestrator အပြင်တွင် လည်ပတ်သည်။ ကိုယ်ပိုင်ဖြေရှင်းချက်များမှာ Microsoft 365 အပြင်တွင် hosting လုပ်ရမည်။ Copilot Studio သည် စီမံခန့်ခွဲမှု ရွေးချယ်မှုပါကမ်းလှမ်းသည်။ | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework |

Agent ကို ပြသပုံအပေါ်မူတည်ပြီးသာ မရွေးချယ်ပါနှင့်။ Teams ဒါမှမဟုတ် Outlook အတွေ့အကြုံ ရှိလည်း စကားရပ်ကြေညာ agent ဖြစ်ပြီမဟုတ်ပါ။ ကိုယ့်ရဲ့ မော်ဒယ်များနဲ့ နောက်ဆက်တြဲကို အဲ့ဒီအချိန်မှာလိုအပ်ရင် ကိုယ်ပိုင် engine agent ကို စဉ်းစားပါ။ ကိုယ်ပိုင် engine ရဲ့အတွက် သင့်ဖြေရှင်းချက်ဟာ လုံခြုံမှု၊ ကိုက်ညီမှု၊ တာဝန်ရှိ AI လိုအပ်ချက်တွေကို ဖြည့်ဆည်းထားဖို့တာဝန်ရှိပါသည်။

### Microsoft Foundry Agent Service

Azure တွင် Foundry Agent Service သည် ဖွဲ့စည်းမှုနဲ့ ကုဒ်ကြား ရွေးချယ်မှု တူညီလိုက်သည့် ရွေးခွဲမှုကို ပေးသည်။ ဖြေရှင်းချက် agent ရွေးပါက အညွှန်း၊ မော်ဒယ်နဲ့ ကိရိယာများ သင့်လိုအပ်ချက်များဖော်ပြသည်။ Hosted agent ကို အစီအစဉ်နှင့် နောက်ဆက်တြဲ လိုအပ်တဲ့ application များအတွက် ရွေးချယ်ပါ။

| အမျိုးအစား | အရာလည်း | ဘယ်သူ လည်ပတ်သလဲ | ဘယ်အခါ ရွေးချယ်မလဲ |
| --- | --- | --- | --- |
| ပြန်ကြားချက် agent | မော်ဒယ်၊ အညွှန်းနဲ့ ကိရိယာများ Version အလိုက် ဖွဲ့စည်းထားပြီး Responses API မှတဆင့် ခေါ်ယူသည်။ | Foundry က နောက်ဆက်တြဲနဲ့ runtime ကို လည်ပတ်သည်။ | နောက်ဆက်တြဲကုဒ်တင်ရန်မလိုဘဲ အမြန်ဆုံးလမ်းကြောင်းလိုချင်သောအခါ။ |
| အသံအခြေပြု ပြန်ကြားချက် agent | Voice Live မှတဆင့် ချိတ်ဆက်ထားသော real-time အသံ agent ဖြစ်သည်။ | Foundry က အသံနောက်ဆက်တြဲကို စီမံခန့်ခွဲသည်။ | အသံနောက်ဆက်တြဲကို hosting မလုပ်ပဲ စကားပြောဆက်သွယ်မှုလိုအပ်သောအခါ။ |
| Hosted agent | သင့်ကုဒ်နှင့် framework ကို container အတွင်းမှာ လည်ပတ်သည်၊ ဥပမာ Microsoft Agent Framework သို့မဟုတ် LangGraph ကဲ့သို့။ | သင်သည် agent သဘောတရားကို ပိုင်ဆိုင်ပြီး Foundry က endpoint, identity, scaling နှင့် observability ကို ဖြည့်ဆည်းပေးသည်။ | ကိုယ်ပိုင် framework, အခြေအနေ၊ middleware သို့မဟုတ် multi-agent နောက်ဆက်တြဲလိုအပ်သောအခါ။ ဒီလမ်းကြောင်းက သင်ခန်းစာရဲ့ Agent Framework code များ အတွက် deployment လမ်းကြောင်းဖြစ်သည်။ |

Foundry ကို ခေါ်တဲ့အခါ saved agent မလိုအပ်ပါ။ မော်ဒယ်၊ အညွှန်းနဲ့ ကိရိယာများကို တစ်ခါချင်းတောင်းဆိုမှုတိုင်းမှာ သင့် application က ပေးပို့တယ်ဆိုရင် Responses API ကို တိုက်ရိုက်ခေါ်ပါ။ ဒီရွေးချယ်မှုကို saved prompt agent နဲ့ သီးခြားထားပါ။ agent ဖေါ်ပြချက်ကို သင့် application မှာ သိမ်းထားပြီး Foundry agent resource version ထဲမှာ မရှိပါ။

> [!NOTE]
> Foundry စကားရပ်ကြေညာ workflows (preview) ကို ၂၀၂၆ ခုနှစ် ဒီဇင်ဘာ ၁ ရက်နေ့မှစ၍ ပယ်ဖျက်လိုက်သည်။ Microsoft Agent Framework နဲ့ code-based နောက်ဆက်တြဲကို အသုံးပြုပါ။ ဒီပယ်ဖျက်မှုက hosted agents များရှိ code-based နောက်ဆက်တြဲကို ထိခိုက်မှုမရှိပါ။ [workflow မိုလိုက်ခြင်း လမ်းညွှန်ချက်](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code) ကို ကြည့်ပါ။

### Microsoft Copilot harness — အသစ် agent အမျိုးအစားမဟုတ်သော runtime

harness ဆိုသည်မှာ agent loop ကို လည်ပတ်စေတဲ့ မော်ဒယ်အနီးတွင် engine ဖြစ်သည်။ **Microsoft Copilot harness (preview)** သည် runtime တွင် နောက်တစ်ဆင့်ကိုဆုံးဖြတ်ပြီး ကိရိယာများကို ခေါ်ယူသည်၊ ကျွမ်းကျင်မှုများကို အသုံးပြုသည်၊ sandbox တွင် ဖိုင်များနှင့် အလုပ်လုပ်သည်၊ အလုပ်များအား subagents များသို့ ကိုယ်စားပေးသည်။ Microsoft ကတော့ အဲဒီ loop နဲ့ sandbox ကို လည်ပတ်စေပြီး သင့်တွင် အသိပညာ၊ ကျွမ်းကျင်မှုနှင့် ကိရိယာများရှိသည်။

**Foundry (public preview)** တွင်၊ ၂၀၂၆ ခုနှစ် အောက်တိုဘာ ၂၈ ရက်နေ့က ကြေညာသည့် harness သည် prompt agents အတွက် လိုအပ်လျှင် runtime ဖြစ်သည်။ သင့် resource သည် prompt agent နေဆဲဖြစ်ပြီး Responses API ဖြင့် ဆက်သွယ်လျက်ရှိသည်။ ဒီ runtime ကို ရွေးချယ်ခြင်းက agent ကို hosted agent မဖြစ်အောင်ထားသည်။

ဒါတွင် ဖိုင်စနစ်၊ shell, web-fetch, subagent ကိရိယာများ ထည့်သွင်းပြီး MCP ကိရိယာများနှင့် `SKILL.md` ထည့်သွင်းထားသော reusable ကျွမ်းကျင်မှုများ ပါဝင်သည်။ တွေ့ဆုံဆွေးနွေးမှုတစ်ခုစီအတွက် sandboxed workspace သီးသန့် ရရှိသည်။ ဒီစိတ်ကူးကို [Lesson 12 ထဲရှိ context engineering](../12-context-engineering/README.md) နှင့်ချိတ်ဆက်ပါ - ကျွမ်းကျင်မှုများက agent ကို ပြန်လည်အသုံးပြုနိုင်သော လုပ်ထုံးလုပ်နည်းများနဲ့ အလုပ်တွေအတွက် ကြားနာထောက်ခံချက် ပေးသည်။

**Copilot Studio (ကြိုတင်ကြည့်ရှုမှု)** တွင်၊ harness သည် စံသတ်မှတ်ထားသော harness အတွက် အခြားရွေးချယ်မှုတစ်ခုဖြစ်သည်။ ပရောဂျက်အကြောင်းအရာ သရုပ်ဖော်ရေးသားခြင်းမပြုဘဲ ပုံမှန်ဘာသာစကားဖြင့် agent ကို ဖော်ပြပါ။ ကျွမ်းကျင်မှုများသည် prompt ကိရိယာများ၏ နေရာယူဖြစ်ပြီး၊ hooks များသည် ခေါင်းစဉ်များကို အစားထိုးပြီး၊ code interpreter ကို build-in ထားသည်။ memory (preview) သည် ယခင် အပြန်အလှန်ဆက်သွယ်မှုများမှ အကြောင်းအရာ ထည့်သွင်းပေးသည်။ memory အကြောင်း ထောက်ထားထားသော အတွေးအခေါ်များအတွက် [Lesson 13](../13-agent-memory/README.md) ကို ပြန်ကြည့်ပါ။ ဒီ agent များကို တည်ဆောက်၊ စမ်းသပ်၊ သောတမ်းလိုက် ချိန်ညှိအသုံးပြုမှုတို့သည် Copilot Credits ကို သုံးစွဲပြီ မူတည်သည်။

ကြိုတင်ကြည့်ရှုမှုနယ်နိမိတ်များကို ရွေးချယ်မည့်အခါ ကြည့်ပါ။ Foundry တွင် agent ကို ဖန်တီးရာတွင် သာ harness ကိုသာ ရွေးချယ်ရန် ရှိသည်။ ရှိပြီးသား agent ကို ပြောင်းရွှေ့၍ မရပါ၊ သင့်ကိုယ်ပိုင် မော်ဒယ်မောင်းကို မပံ့ပိုးပါ။ Copilot Studio တွင်လည်း ဖန်တီးရာတွင် ရွေးချယ်ရမည်ဖြစ်သော်လည်း၊ လက်ရှိ စာရွက်စာတမ်းသည် standard-harness agent မှ harness-powered agent သို့ ဖန်တီးခြင်းကိုပံ့ပိုးပြီး၊ ပြန်လည်ကြားပို့မှု မပံ့ပိုးပါ။ နှစ်ခုစလုံး ပလက်ဖောင်းတွင် မိုက်ဂရိတ်ရွေးချယ်မှု သဘောတူညီချက် မရှိကြောင်း မထင်မှတ်ပါနှင့်။ Microsoft မှ Foundry harness preview ကို ထုတ်လုပ်မှုအလုပ်များအတွက် အကြံပြုခြင်း မပြုပါ။

### ဘယ်ဟာကို ရွေးသင့်သလဲ?

> Q: ကိုယ့် agent က Teams သို့မဟုတ် Outlook အတွင်း ရှိပြီး Microsoft က အားလုံးကို အုပ်ချုပ်စေချင်တယ်။
>
> A: Microsoft 365 Copilot ရဲ့ အင်ဂျင်ကို သုံးတဲ့ declarative agent ကို ရွေးပါ။

> Q: Azure အတွင်း အမြန်ဆုံး အုပ်ချုပ်ခြင်းရှိတဲ့ agent လိုချင်တယ်။
>
> A: Foundry prompt agent နဲ့ စတင်ပါ။

> Q: ကိုယ့် prompt agent က multi-step ဖိုင်၊ ကိရိယာနဲ့ ကျွမ်းကျင်မှု လိုအပ်ပြီး ကြိုတင်ကြည့်ရှုမှု အဆင်ပြေတယ်။
>
> A: Microsoft Copilot harness (preview) ပါတဲ့ prompt agent ကို စဉ်းစားပါ။

> Q: ကိုယ့်ထိန်းချုပ်ရေး framework, state, middleware, ဒါမှမဟုတ် multi-agent စီမံမှုလိုတယ်။
>
> A: Foundry hosted agent ကို ရွေးပါ။

> Q: ကိုယ့်ကိုယ်ပိုင် မော်ဒယ်နဲ့ စီမံမှုလိုရာ၊ သုံးစွဲသူတွေက Microsoft 365 Copilot မှာ agent တွေ့ရှိတယ်။
>
> A: Custom engine agent ကို ရွေးပါ။

စံနမူနာချက် - **Microsoft က ဦးနှောက်ကို ထိန်းချုပ်ပေးပါစေမယ်ဆို declarative သို့ prompt agent, ကိုယ်ပိုင် ဦးနှောက်လိုလျှင် custom engine သို့ hosted agent** ကို ရွေးပါ။ ဒီမှာ "ဦးနှောက်" ဆိုသည်မှာ မော်ဒယ် ရွေးချယ်ခြင်းသာမက စီမံခန့်ခွဲမှုကို ဆိုလိုသည်။

### သိပ္ပံအကဲဖြတ်ချက်

**1. Microsoft Copilot harness က agent အသစ်လား?**

<details>
<summary>အဖြေ</summary>

မဟုတ်ပါ။ ဒါက runtime ရွေးချယ်မှုဖြစ်ပြီး၊ Foundry prompt agent သည် prompt agent အဖြစ်သာရှိနေပါသည်။
</details>

**2. Microsoft Agent Framework code ကို မည်သည့် Foundry agent အမျိုးအစား တပ်ဆင်သနည်း?**

<details>
<summary>အဖြေ</summary>

Hosted agent တစ်ခု ဖြစ်သည်။
</details>

**3. Copilot ၏ ကိုယ်ပိုင် စီမံသူကို အသုံးပြုသော Microsoft 365 agent အမျိုးအစား လာသည်?**

<details>
<summary>အဖြေ</summary>

Declarative agent တစ်ခု ဖြစ်သည်။
</details>

## ကိုယ့် ရှိပြီးသား Azure ecosystem ကိရိယာတွေကို တိုက်ရိုက် ပေါင်းစည်းနိုင်မလား၊ သီးခြားဖြေရှင်းချက်လိုအပ်မလား?

အဖြေမှာ ဟုတ်ပါတယ်၊ Microsoft Foundry Agent Service နှင့် အထူးသဖြင့် သင့်ရှိပြီးသား Azure ecosystem ကိရိယာများကို တိုက်ရိုက် ပေါင်းစည်းနိုင်ပါသည်၊ ဒါဟာ အခြား Azure ဝန်ဆောင်မှုများနှင့်ပေါင်းစည်းမှု အဆင်ပြေအောင် တည်ဆောက်ထားတာ ဖြစ်ပါတယ်။ ဥပမာအားဖြင့် Bing, Azure AI Search, နဲ့ Azure Functions တွေတို့ကို ပေါင်းစည်းနိုင်ပါသည်။ Microsoft Foundry နှင့်လည်း နက်ရှိုင်းအဆက်အသွယ်ရှိပါတယ်။

Microsoft Agent Framework သည် `FoundryChatClient` နဲ့ Azure identity မှတဆင့် Azure ဝန်ဆောင်မှုများနှင့်ထိတွေ့ပေါင်းစည်းနိုင်ကာ agent ကိရိယာများမှ တိုက်ရိုက် Azure ဝန်ဆောင်မှုများကို ခေါ်ယူနိုင်ပါသည်။

## သင်ကြိုက်နှစ်သက်မည့် နမူနာကုဒ်များ

- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## AI Agent Frameworks နှင့် ပတ်သက်၍ ထပ်မံမေးမြန်းလိုပါသလား?

အခြားသင်ကြားသူများနှင့်တွေ့ဆုံရန်၊ အလုပ်ချိန်များကိုတက်ရောက်ရန်နှင့် သင့် AI အေးဂျင့်များဆိုင်ရာမေးခွန်းများကိုဖြေဆိုဖို့ [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) သို့ဝင်ရောက်ပါ။

## ကိုးကားချက်များ

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework အကျဉ်းချုပ်</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">Microsoft 365 Copilot ၏ ကြေညာချက်နှင့် မိမိစိတ်ကြိုက် အင်ဂျင်အေးဂျင့်များနှိုင်းယှဥ်ခြင်း</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service အကျဉ်းချုပ်</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">Microsoft Foundry တွင် Prompt အေးဂျင့်များ</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">Prompt အေးဂျင့်များနှင့်အတူ Microsoft Copilot harness အသုံးပြုခြင်း (ကြိုရောက်ကြည့်ရှုသည့်အခြေအနေ)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">Foundry တွင် Microsoft Copilot harness ကြေညာချက် (၂၈ အောက်တိုဘာ ၂၀၂၆)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Copilot Studio တွင် Microsoft Copilot harness (ကြိုရောက်ကြည့်ရှုသည့်အခြေအနေ)</a>

## ယခင်သင်ခန်းစာ

[AI အေးဂျင့်များနှင့် အေးဂျင့် အသုံးပြုမှု ကိစ္စရပ်များ၏ နိဒါန်း](../01-intro-to-ai-agents/README.md)

## နောက်တစ်ခုပို့စာသင်ခန်းစာ

[အေးဂျင့်ဒီဇိုင်းနမူနာများကိုနားလည်ခြင်း](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->