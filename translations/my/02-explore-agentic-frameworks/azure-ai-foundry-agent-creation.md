# Microsoft Foundry တွင် agent တစ်ခု ဖန်တီးပါ

ဤလေ့ကျင့်ခန်းတွင် Microsoft Foundry ပရောဂျက်တစ်ခု၌ prompt agent တစ်ခုကို ဖန်တီးပြီး စိတ်ကူးယဉ်လေကြောင်းခရီးစဉ်အချက်အလက်များဖြင့် စမ်းသပ်မည်ဖြစ်သည်။ Foundry သည် မော်ဒယ်ဗားရှင်း၊ ညွှန်ကြားချက်များနှင့် ကိရိယာများကို သိမ်းဆည်းပြီး၊ ၎င်းကို သင်ခေါ်ယူသည့်အခါ prompt-agent လုပ်ဆောင်မှုအဆင့်ဆင့်ကို လုပ်ဆောင်ပေးသည်။ ဤလေ့ကျင့်ခန်းသည် တကယ့်လေကြောင်းလိုင်းတစ်ခုနှင့် ချိတ်ဆက်ခြင်း သို့မဟုတ် လေယာဉ်လက်မှတ်ကြိုတင်မှာယူခြင်း မပြုပါ။

## လိုအပ်ချက်များ

- Azure စာရင်းသွင်းမှုတစ်ခုနှင့် chat မော်ဒယ်တစ်ခုကို ဖြန့်ကျက်ထားသော Microsoft Foundry ပရောဂျက်တစ်ခု။
- ပရောဂျက်တွင် **Foundry User** အခန်းကဏ္ဍကို သတ်မှတ်ထားရမည်။ ဝင်ရောက်ပြီး အသုံးပြုခွင့်ကို အတည်ပြုရန် [Course Setup](../00-course-setup/README.md) ကို လိုက်နာပါ။
- သင့်ပရောဂျက်၏ ဒေသတွင် အသုံးပြုနိုင်သော မော်ဒယ်ဖြန့်ကျက်မှုတစ်ခု။ မော်ဒယ်ကို ခေါ်ဆိုခြင်းအတွက် ကုန်ကျစရိတ်များ ကျသင့်နိုင်သည်။

## prompt agent တစ်ခု ဖန်တီးပါ

1. ဖွင့်ပြီး [Microsoft Foundry](https://ai.azure.com) သင့်ပရောဂျက်ကို ရွေးပါ။
2. ပရောဂျက်ပင်မစာမျက်နှာရှိ **Build an agent**, အောက်တွင် **Create an agent**.
3. ကဲ့သို့သော ထူးခြားသည့် agent အမည်တစ်ခု ထည့်ပါ `flight-assistant-demo`.
4. ဖြန့်ကျက်ထားသော မော်ဒယ်တစ်ခုကို ရွေးပါ။
5. အောက်ပါကဲ့သို့သော ညွှန်ကြားချက်များကို ထည့်ပါ-

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. ကို ရွေးပြီး **Create** ကိုနှိပ်၍ agent ကစားကွင်းကို ဖွင့်ပါ။ တောင်းဆိုလာပါက agent သတ်မှတ်ချက်ကို ပြန်လည်စစ်ဆေးပြီး သိမ်းဆည်းပါ။

## အပြန်အလှန်ဆက်သွယ်မှု အလှည့်များစွာပါသော စကားဝိုင်းကို စမ်းသပ်ပါ

1. မေးပါ- `What time does Northstar 204 depart?`
2. ထပ်ဆင့်မေးခွန်းတစ်ခု မေးပါ- `Which cities does it connect?`
3. agent သည် စိတ်ကူးယဉ်ညွှန်ကြားချက်များမှ အဖြေပေးပြီး၊ တူညီသောစကားဝိုင်းအတွင်း ထပ်ဆင့်မေးခွန်းကို နားလည်ကြောင်း အတည်ပြုပါ။

agent တွင် အချိန်နှင့်တစ်ပြေးညီ လေယာဉ်ခရီးစဉ်အချက်အလက် မရှိပါ။ ၎င်း၏အဖြေများသည် ညွှန်ကြားချက်များကို အခြေခံထားသော prompt agent ၏ လုပ်ဆောင်ပုံကို ပြသရန်သာဖြစ်ပြီး ခရီးသွားအချက်အလက်များ မဟုတ်ပါ။

## Microsoft Copilot harness အစမ်းသုံးဗားရှင်းကို စမ်းကြည့်ပါ

Microsoft Copilot harness သည် **prompt agent အသစ်တစ်ခု**, အတွက် ရွေးချယ်နိုင်သော runtime တစ်ခုဖြစ်ပြီး သီးခြား agent အမျိုးအစားတစ်ခု မဟုတ်ပါ။ Portal တွင် စမ်းကြည့်ရန် အခြား prompt agent တစ်ခုကို ဖန်တီးပြီး **Use the Microsoft Copilot harness** ကို ဖန်တီးစဉ် ရွေးပါ။ လက်ရှိအစမ်းသုံးဗားရှင်းတွင် ရှိပြီးသား agent တစ်ခုကို ဤ runtime သို့ ပြောင်း၍မရပါ။

ပရောဂျက်သည် ပံ့ပိုးထားသော ဒေသတစ်ခုတွင် ရှိရမည်ဖြစ်ပြီး reasoning နှင့် tool calling ကို ပံ့ပိုးသော မော်ဒယ်တစ်ခု ရှိရမည်။ ဝန်ဆောင်မှုနှင့် အဖွဲ့အစည်းမူဝါဒများအပေါ် မူတည်၍ ဤအစမ်းသုံးဗားရှင်းတွင် သီးခြားထားသော workspace ကိရိယာများကို မူလအတိုင်း ဖွင့်ပေးထားသည်။ စိတ်ကူးယဉ်ဒေတာဖြင့် စမ်းသပ်ပါ၊ [Copilot harness လမ်းညွှန်](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)ရှိ အစမ်းသုံးဗားရှင်း၏ ကန့်သတ်ချက်များကို စစ်ဆေးပါ၊ ထို့အပြင် ဤအစမ်းသုံးဗားရှင်းကို ထုတ်လုပ်ရေးလုပ်ငန်းများအတွက် မသုံးပါနှင့်။

SDK နည်းလမ်းအတွက် လက်တွေ့လုပ်ဆောင်နိုင်သော [prompt-agent harness နမူနာ](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)ကို ကြည့်ပါ။ ၎င်းသည် ထူးခြားသောအမည်ရှိ agent တစ်ခုကို ဖန်တီးကာ agent အတွက် သီးသန့်သတ်မှတ်ထားသော Responses endpoint မှတစ်ဆင့် ခေါ်ယူပြီး စကားဝိုင်းနှင့် agent ကို ဖယ်ရှားပေးသည်။

## ကိုယ်ပိုင်ကုဒ် လိုအပ်ပါက hosted agent ကို ရွေးပါ

hosted agent သည် ဖြန့်ကျက်မှုနည်းလမ်းတစ်မျိုးဖြစ်သည်။ သင်က အက်ပ်ကုဒ်နှင့် framework ကို ပံ့ပိုးပေးပြီး Foundry က ရရှိလာသော ဝန်ဆောင်မှုကို လုပ်ဆောင်ပေးသည်။ ဖြန့်ကျက်ရန် ပရောဂျက်ခွင့်ပြုချက်များနှင့် ဝန်ဆောင်မှုတပ်ဆင်မှု ထပ်မံလိုအပ်သည်။ prompt-agent သတ်မှတ်ချက်တစ်ခု သို့မဟုတ် ဒေသတွင်း `ResponsesHostServer` တစ်ခုတည်းဖြင့် ကုဒ်ကို ဖြန့်ကျက်မပေးနိုင်ပါ။

လက်ရှိ [hosted-agent အမြန်စတင်လမ်းညွှန်](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) နှင့် ၎င်း၏ [Microsoft Agent Framework Responses နမူနာ](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)ကို လိုက်နာပါ။ ၎င်းတွင် ပရောဂျက်ခွင့်ပြုချက်များ၊ မော်ဒယ်နှင့် tracing လိုအပ်ချက်များ၊ ဖြန့်ကျက်ခြင်း၊ ခေါ်ယူအသုံးပြုခြင်းနှင့် ရှင်းလင်းဖယ်ရှားခြင်းတို့ကို မှတ်တမ်းတင်ထားသည်။ ဒေသတွင်း framework agent များနှင့် ဖြန့်ကျက်ထားသော agent များအကြား ကွာခြားချက်အတွက် [သင်ခန်းစာ 16](../16-deploying-scalable-agents/README.md).

## ရှင်းလင်းဖယ်ရှားပါ

မလိုအပ်တော့ပါက သင်ဖန်တီးခဲ့သော သရုပ်ပြ agent ကိုသာ ဖျက်ပါ။ အခြားသင်ခန်းစာများ သို့မဟုတ် သင်ယူသူများက အသုံးပြုနေပါက မျှဝေထားသော ပရောဂျက်နှင့် မော်ဒယ်ဖြန့်ကျက်မှုကို မဖျက်ပါနှင့်။ SDK harness နမူနာသည် ၎င်းဖန်တီးခဲ့သော ဗားရှင်းနှင့် စကားဝိုင်းကို အလိုအလျောက် ဖယ်ရှားပေးသည်။

## ထပ်မံဖတ်ရှုရန်

- [prompt agent တစ်ခု ဖန်တီးပါ](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Microsoft Foundry ရှိ prompt agent များ](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [prompt agent များနှင့်အတူ Microsoft Copilot harness ကို အသုံးပြုပါ (အစမ်းသုံးဗားရှင်း)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [hosted agent တစ်ခုကို ဖြန့်ကျက်ပါ](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Foundry အခန်းကဏ္ဍအခြေပြု ဝင်ရောက်ခွင့်ထိန်းချုပ်မှု](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->