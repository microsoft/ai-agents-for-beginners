# အေးဂျင့် စမ်းသပ်မှုများ

## Notebook runner ဆုတ်ယုတ်မှု စစ်ဆေးချက်များ

လုပ်ဆောင်ရန် `python -m unittest discover -s tests -p test_validate_notebooks.py` ကို
PATH ထဲတွင်ရှိသော PowerShell ဖြင့်။ ဤ offline စစ်ဆေးမှုများတွင် stub interpreter နှင့် (`pwsh`) ယာယီ notebook များကို အသုံးပြုသည်။ ၎င်းတို့သည် notebook cell များကို မလုပ်ဆောင်သလို Azure အထောက်အထားများကိုလည်း မသုံးဘဲ
သင်တန်း၏ dependency များကိုလည်း မလိုအပ်ပါ။ လုပ်ဆောင်မှုအတွက်
ယုံကြည်စိတ်ချမှုနှင့် ရွေးချယ်မှုကို အတိအလင်းသတ်မှတ်ရန် လိုအပ်ကြောင်း၊
Python ကို ဘယ်တော့မှ မစတင်ကြောင်း စစ်ဆေးသည်။ တကယ့် notebook ကို လုပ်ဆောင်ခြင်း `-List` မှာ သီးခြားဖြစ်ပြီး runner နှင့် ရွေးချယ်ထားသော notebook များကို ဦးစွာစစ်ဆေးရန် လိုအပ်သည်။ ကြည့်ရန်
ကို
အတည်ပြုခြင်းလမ်းညွှန် [အတည်ပြုခြင်းလမ်းညွှန်](../.agents/skills/testing-course-samples/SKILL.md).

## Hosted agent smoke test များ

ဤဖိုင်တွဲတွင် **smoke-test ကတ်တလောက်များ** ပါဝင်ပြီး ၎င်းတို့သည် သင်တန်းတွင် သင်တည်ဆောက်သော agent များအတွက် ဖြစ်သည်။
Smoke test ဆိုသည်မှာ **ဖြန့်ချထားသော Microsoft Foundry hosted
agent** ကို ရောက်ရှိနိုင်ခြင်း၊ တုံ့ပြန်ခြင်းနှင့် ၎င်း၏ အခြေခံ prompt များကို လိုက်နာခြင်း ရှိမရှိကို စစ်ဆေးသည့်
ကုန်ကျစရိတ်နည်းပြီး မြန်ဆန်သော စစ်ဆေးမှုဖြစ်သည်။ ၎င်းသည် ပထမအဆင့် စစ်ဆေးချက်သာဖြစ်ပြီး — သင်လေ့လာမည့်
အပြည့်အစုံအကဲဖြတ်ရေး pipeline ကို အစားထိုးခြင်း [သင်ခန်းစာ ၁၀](../10-ai-agents-production/README.md) နှင့်
[သင်ခန်းစာ ၁၆](../16-deploying-scalable-agents/README.md).

ကတ်တလောက်များကို [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
GitHub Action က [`.github/workflows/smoke-test.yml`](../../../.github/workflows/smoke-test.yml)
workflow မှတစ်ဆင့် အသုံးပြုသည်။

## လုပ်ဆောင်ပုံ

1. **သင်ခန်းစာ၏ agent ကို ဖြန့်ချထားပါ** Microsoft Foundry တွင် hosted agent အဖြစ် (ကို ကြည့်ပါ
   ဖြန့်ချထားမှု workflow အတွက် သင်ခန်းစာ ၁၆)။ မှတ်သားထားပါ **agent အမည်** နှင့် သင့်
   **Foundry project endpoint ကို**.
2. ဤ repository secret များကို ထည့်ပါ (Settings → Secrets and variables → Actions တွင်):
   `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`။ federated
   identity သည် ဖြန့်ချထားသော agent ကိုသာ ခေါ်ယူသည်။ သတ်မှတ်ပေးပါ **Foundry Agent Consumer အခန်းကဏ္ဍကို**
   agent အဆင့်တွင် သို့မဟုတ် agent အများအပြားကို စမ်းသပ်ပါက project အဆင့်တွင် သတ်မှတ်ပါ။ ၎င်းသည်
   developer ၏ **Foundry User အခန်းကဏ္ဍကို** မလိုအပ်ပါ။ ကြည့်ရန် [Foundry RBAC](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry).
3. ဘေးရှိ **Actions** တဘ်မှ run လုပ်ပါ **Hosted agent များကို smoke test လုပ်ရန်** ကိုရွေးချယ်ပြီး
   `tests_file` သင်ခန်းစာအတွက် သက်ဆိုင်ရာ `agent_name` နှင့်
   `project_endpoint`.

## ကတ်တလောက် → သင်ခန်းစာ → agent အမည်

| ကတ်တလောက် | သင်ခန်းစာ | Agent ကို ဖြန့်ချထားရန် |
|---------|--------|-----------------|
| [`lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json) | [၀၁ – AI Agent များအကြောင်း မိတ်ဆက်](../01-intro-to-ai-agents/README.md) | `TravelAgent` |
| [`lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json) | [၀၄ – Tool အသုံးပြုခြင်း](../04-tool-use/README.md) | `TravelToolAgent` |
| [`lesson-05-smoke-tests.json`](../../../tests/lesson-05-smoke-tests.json) | [၀၅ – Agentic RAG](../05-agentic-rag/README.md) | `TravelRAGAgent` |
| [`lesson-16-smoke-tests.json`](../../../tests/lesson-16-smoke-tests.json) | [၁၆ – အရွယ်အစားချဲ့နိုင်သော Agent များကို ဖြန့်ချထားခြင်း](../16-deploying-scalable-agents/README.md) | `ContosoSupportAgent` |

## ဘယ်သင်ခန်းစာများတွင် smoke test များ ပါဝင်သနည်း။

Smoke test များသည် **စာသားအဖြေများကို** သိရှိပြီးသား အကြောင်းအရာများနှင့် နှိုင်းယှဉ်စစ်ဆေးနိုင်သော agent ကို
ဖြန့်ချထားသည့် သင်ခန်းစာများအတွက် ဖြစ်သည်။ သဘောတရားပိုင်းသာဖြစ်သော၊ စက်တွင်းတွင်သာ လုပ်ဆောင်သော
သို့မဟုတ် ကြိုတင်ခန့်မှန်းမရသော ဖန်တီးမှုရလဒ်များ ထုတ်ပေးသော သင်ခန်းစာများကို ရည်ရွယ်ချက်ရှိရှိ ချန်လှပ်ထားသည်။

- **သင်ခန်းစာ ၁၇ (စက်တွင်း AI Agent များ ဖန်တီးခြင်း)** သည် သင့် workstation ပေါ်တွင်သာ အပြည့်အဝ
  လုပ်ဆောင်ပြီး Foundry Local ကို အသုံးပြုကာ **မ** Foundry Responses endpoint ကို ဖော်ထုတ်ပေးသောကြောင့် ဤ
  action နှင့် မသက်ဆိုင်ပါ။ Notebook ကို စက်တွင်းတွင် လုပ်ဆောင်ခြင်းဖြင့် အတည်ပြုပါ။
- ဒီဇိုင်းပုံစံနှင့် သီအိုရီဆိုင်ရာ သင်ခန်းစာများတွင် (02, 03, 06, 07, 09, 12) smoke test လုပ်ရန် ဖြန့်ချထားနိုင်သော agent တစ်ခုတည်း
  မပါဝင်ပါ။

## ကတ်တလောက် schema (အမြန်ကိုးကားချက်)

ကတ်တလောက်တစ်ခုစီသည် အပေါ်ဆုံးအဆင့်တွင် `tests` array တစ်ခုပါဝင်သော JSON စာရွက်စာတမ်းဖြစ်သည်။ entry တစ်ခုစီသည်
prompt တစ်ခုကို POST လုပ်ပြီး အဖြေကို စစ်ဆေးသည်။

| အကွက် | အဓိပ္ပာယ် |
|-------|---------|
| `id` | မှတ်တမ်းတွင် ဖော်ပြသော ထူးခြားသည့် အဆင့်အမှတ်အသား။ |
| `description` | လူဖတ်ရှုနိုင်သော ရည်ရွယ်ချက်။ |
| `prompt` | agent ထံ ပေးပို့သော မက်ဆေ့ချ်။ |
| `assertions.status` | မျှော်မှန်းထားသော HTTP အခြေအနေကုဒ် (ပုံမှန်တန်ဖိုးမှာ 200 ဖြစ်သည်). |
| `assertions.contains_any` | အဖြေတွင် ဤစာကြောင်းခွဲများအနက် တစ်ခုခု ပါဝင်လျှင် အောင်မြင်သည်။ |
| `assertions.contains_all` | အဖြေတွင် စာကြောင်းခွဲအားလုံး ပါဝင်လျှင် အောင်မြင်သည်။ |
| `assertions.contains_none` | အဖြေတွင် ဤစာကြောင်းခွဲများထဲမှ တစ်ခုမျှ မပါဝင်လျှင် အောင်မြင်သည်။ |
| `save_response_id_as` | နောက်ပိုင်း multi-turn အဆင့်အတွက် အဖြေ ID ကို သိမ်းဆည်းသည်။ |
| `use_previous_response_id` | သိမ်းဆည်းထားသော အဖြေ ID နှင့် ချိတ်ဆက်၍ ဤအလှည့်ကို ပေးပို့သည်။ |

စစ်ဆေးချက်များသည် စာလုံးအကြီးအသေးကို မခွဲခြားသော စာကြောင်းခွဲစစ်ဆေးမှုများဖြစ်သည်။ ကြည့်ရန်
[action စာရွက်စာတမ်း](https://github.com/marketplace/actions/ai-smoke-test) အပြည့်အစုံအတွက်
Foundry က စီမံခန့်ခွဲသော စကားဝိုင်းရင်းမြစ်များအပါအဝင် schema အပြည့်အစုံကို ကြည့်ပါ။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->