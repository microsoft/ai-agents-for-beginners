# Agent အခြေခံစစ်ဆေးမှုများ

ဤဖိုလ်ဒါတွင် **smoke test ကတ်တလောက်များ** သင်တန်းတွင် သင်တည်ဆောက်သော agent များအတွက် ပါဝင်သည်။
Smoke test ဆိုသည်မှာ ကုန်ကျစရိတ်နည်းပြီး မြန်ဆန်သော စစ်ဆေးမှုတစ်ခုဖြစ်ကာ၊ **Microsoft Foundry တွင် host လုပ်၍ deploy လုပ်ထားသော
agent** ကို ချိတ်ဆက်အသုံးပြုနိုင်ခြင်း၊ တုံ့ပြန်ခြင်းနှင့် ၎င်း၏ အခြေခံအကျဆုံး prompt
မျှော်မှန်းချက်များကို လိုက်နာခြင်းတို့ကို စစ်ဆေးသည်။ ၎င်းသည် ပထမအဆင့် စစ်ဆေးမှုဖြစ်ပြီး — သင်ခန်းစာ ၁၀
တွင် သင်လေ့လာရမည့် အပြည့်အစုံသော အကဲဖြတ်မှု [Lesson 10](../10-ai-agents-production/README.md) နှင့်
[Lesson 16](../16-deploying-scalable-agents/README.md).

ကတ်တလောက်များကို [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action က [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
workflow မှတစ်ဆင့် အသုံးပြုသည်။

## အသုံးပြုနည်း

1. **သင်ခန်းစာ၏ agent ကို** Microsoft Foundry သို့ hosted agent အဖြစ် deploy လုပ်ပါ (ကြည့်ရန်
   deploy လုပ်သည့် workflow အတွက် Lesson 16 ကို ကြည့်ပါ)။ ထို့နောက် **agent အမည်** နှင့် သင့်
   **Foundry ပရောဂျက် endpoint ကို**.
2. ဤ repository secrets များကို ထည့်ပါ (Settings → Secrets and variables → Actions):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`။ Federated
   identity သည် deploy လုပ်ထားသော agent ကိုသာ ခေါ်ဆိုသည်။ ၎င်းကို **Foundry Agent Consumer**
   ကို agent scope တွင်၊ သို့မဟုတ် agent အများအပြားကို စမ်းသပ်လျှင် project scope တွင် သတ်မှတ်ပေးပါ။ ၎င်း
   developer ၏ **Foundry User** role ကို မလိုအပ်ပါ။ ကြည့်ရန် [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. မှ **Actions** တဘ်တွင် **Smoke-test hosted agents** ကို run ပြီး
   `tests_file` သင်ခန်းစာအတွက် သက်ဆိုင်ရာ `agent_name` ကို ရွေးကာ ကိုက်ညီသော
   `project_endpoint`.

## ကတ်တလောက် → သင်ခန်းစာ → agent အမည်

| ကတ်တလောက် | သင်ခန်းစာ | agent ကို deploy လုပ်သည့်ပုံစံ |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [01 – AI Agent များမိတ်ဆက်](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [04 – Tool အသုံးပြုခြင်း](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [05 – Agentic RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [16 – အရွယ်တိုးချဲ့နိုင်သော Agent များကို Deploy လုပ်ခြင်း](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## ဘယ်သင်ခန်းစာတွေမှာ smoke test တွေရှိသလဲ။

Smoke test များကို **agent တစ်ခုကို deploy လုပ်ပြီး** ၎င်း၏ စာသားတုံ့ပြန်ချက်များကို
သိထားပြီးသော အကြောင်းအရာများနှင့် တိုက်စစ်နိုင်သည့် သင်ခန်းစာများတွင်သာ အသုံးပြုသည်။ သဘောတရားဆိုင်ရာဖြစ်သော၊ ဒေသတွင်းတွင်သာ လုပ်ဆောင်သော၊
သို့မဟုတ် အဆုံးအဖြတ်မတည်ငြိမ်သော ဖန်တီးမှုရလဒ်များ ထုတ်ပေးသော သင်ခန်းစာများကို ရည်ရွယ်ချက်ရှိရှိ ချန်လှပ်ထားသည်။

- **သင်ခန်းစာ ၁၇ (ဒေသတွင်း AI Agent များဖန်တီးခြင်း)** သည် သင့် workstation ပေါ်တွင်သာ အပြည့်အဝ လုပ်ဆောင်ပြီး
  Foundry Local ကို အသုံးပြုသည်။ ထို့အပြင် **မ** Foundry Responses endpoint ကို ဖော်ထုတ်ပေးသောကြောင့် ဤ
  action ကို အသုံးမပြုနိုင်ပါ။ Notebook ကို ဒေသတွင်းတွင် run ခြင်းဖြင့် အတည်ပြုပါ။
- ဒီဇိုင်းပုံစံနှင့် သီအိုရီဆိုင်ရာ သင်ခန်းစာများသည် (02, 03, 06, 07, 09, 12) smoke test လုပ်ရန် deploy လုပ်နိုင်သော agent တစ်ခုတည်းကို
  မပေးထားပါ။

## ကတ်တလောက် schema (အမြန်ကိုးကားချက်)

ကတ်တလောက်တစ်ခုစီသည် ထိပ်တန်းအဆင့်တွင် `tests` array ပါဝင်သော JSON document တစ်ခုဖြစ်သည်။ အကြောင်းအရာတစ်ခုစီသည် POST တစ်ကြိမ်ပို့ပြီး
တုံ့ပြန်ချက်ကို စစ်ဆေးသည်။

| အကွက် | အဓိပ္ပာယ် |
|-------|---------|
| `id` | မှတ်တမ်းတွင် ပြသမည့် ထူးခြားသော step identifier။ |
| `description` | လူဖတ်ရလွယ်သော ရည်ရွယ်ချက်ဖော်ပြချက်။ |
| `prompt` | agent ထံပို့သော မက်ဆေ့ချ်။ |
| `assertions.status` | မျှော်မှန်းထားသော HTTP status (မူလတန်ဖိုး 200). |
| `assertions.contains_any` | တုံ့ပြန်ချက်တွင် ဤစာတန်းခွဲများအနက် တစ်ခုခုပါလျှင် အောင်မြင်သည်။ |
| `assertions.contains_all` | တုံ့ပြန်ချက်တွင် ဤစာတန်းခွဲအားလုံး ပါလျှင် အောင်မြင်သည်။ |
| `assertions.contains_none` | တုံ့ပြန်ချက်တွင် ဤစာတန်းခွဲများထဲမှ တစ်ခုမျှ မပါလျှင် အောင်မြင်သည်။ |
| `save_response_id_as` | နောက်ပိုင်း multi-turn အဆင့်အတွက် တုံ့ပြန်ချက် ID ကို သိမ်းဆည်းပါ။ |
| `use_previous_response_id` | သိမ်းဆည်းထားသော တုံ့ပြန်ချက် ID နှင့် ချိတ်ဆက်ပြီး ဤ turn ကို ပို့ပါ။ |

စစ်ဆေးချက်များသည် စာလုံးအကြီးအသေး မခွဲခြားဘဲ စာတန်းခွဲများ ပါဝင်မှုကို စစ်ဆေးသည်။ ကြည့်ရန်
[action ၏ စာရွက်စာတမ်းများ](https://github.com/marketplace/actions/ai-smoke-test) အတွက်
Foundry က စီမံခန့်ခွဲသော conversation resource များအပါအဝင် schema အပြည့်အစုံ။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->