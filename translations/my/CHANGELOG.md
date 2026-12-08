# ပြောင်းလဲမှုမှတ်တမ်း

ဤဖိုင်တွင် **စတင်သူများအတွက် AI Agent များ** သင်တန်း၏ ထင်ရှားသော ပြောင်းလဲမှုအားလုံးကို မှတ်တမ်းတင်ထားသည်။

## [Released] — 2026-12-07

### ထည့်သွင်းထားသည်

- **ကိုယ်ပိုင်အကောင့်ဖြင့် Azure သို့ ဝင်ရောက်ရန် လမ်းညွှန်** တွင် [သင်တန်းတပ်ဆင်ခြင်း](./00-course-setup/README.md)တွင် tenant ရွေးချယ်ခြင်း၊ tenant ကို ရွေးချယ်ကန့်သတ်ရန် ရွေးချယ်နိုင်ခြင်း၊ Foundry ပရောဂျက်ဝင်ရောက်ခွင့်၊ တပ်ဆင်မှုအတည်ပြုခြင်းနှင့် အထောက်အထားစိစစ်မှု ပြဿနာဖြေရှင်းခြင်းတို့ ပါဝင်သည်။
- **အသုံးပြု၍ စမ်းသပ်နိုင်သော Foundry prompt-agent နှင့် Copilot harness နမူနာများ** Lesson 02 တွင် ထည့်သွင်းထားပြီး prompt၊ hosted နှင့် အခြား Microsoft agent အမျိုးအစားများကို နှိုင်းယှဉ်ဖော်ပြသည့် လမ်းညွှန်လည်း ပါဝင်သည်။
- **ရွေးချယ်နိုင်သော အဝေးမှ A2A မှီခိုမှုများ** တွင် [Lesson 11](./11-agentic-protocols/README.md)တွင် ထည့်သွင်းထားသည်။ ၎င်း၏ workflow notebook သည် process တစ်ခုတည်းအတွင်း ပူးပေါင်းလုပ်ဆောင်မှုကို ပြသသောကြောင့် ပုံမှန်သင်တန်းတပ်ဆင်မှုမှ သီးခြားခွဲထားသည်။
- **Lesson 08 ၏ တစ်ပြိုင်နက်တည်း လုပ်ဆောင်သော ခရီးစဉ်နမူနာကို ပြင်ဆင်ထားသည်** planner ကို သီးခြားအလုပ်လုပ်စေပြီး၊ တိုက်ရိုက်ထုတ်လွှင့်သည့် အဖြေတစ်ခုစီတွင် ၎င်းကို လုပ်ဆောင်သည့် executor ID ကို အမှတ်အသားပြုထားသည်။ လမ်းညွှန်ကို notebook ၏ fan-out graph နှင့် ကိုက်ညီအောင် ပြင်ဆင်ကာ sequential dependency ကို မည်သည့်အခါတွင် အသုံးပြုရမည်ကို ရှင်းပြထားသည်။

### ပြောင်းလဲထားသည်

- **သင်တန်းအကျဉ်းချုပ်နှင့် သင်ယူမှုလမ်းညွှန်ကို ပြန်လည်ပြင်ဆင်ထားသည်** အဓိက README နှင့် [လေ့လာမှုလမ်းညွှန်](./STUDY_GUIDE.md)တွင် Foundry၊ တိုက်ရိုက် Azure OpenAI နှင့် local-provider လမ်းကြောင်းများကို ပိုမိုရှင်းလင်းစွာ ဖော်ပြထားပြီး သင်ခန်းစာအလိုက် ကြိုတင်လိုအပ်ချက်များသို့ လင့်ခ်ချိတ်ထားသည်။
- **Foundry ကို အသုံးပြုသည့် Python Agent Framework notebook များအတွက် အထောက်အထားစိစစ်မှုကို စံသတ်မှတ်ထားသည်** Azure CLI အထောက်အထားများကို အသုံးပြုကာ tenant ကို ရွေးချယ်သတ်မှတ်နိုင်ပြီး ကြိုတင်စစ်ဆေးမှုများမှ လုပ်ဆောင်နိုင်သော အကြံပြုချက်များကို ရရှိနိုင်သည်။ တိုက်ရိုက်အသုံးပြုနိုင်သော Azure ဆက်တင်များ သို့မဟုတ် အထောက်အထားများ မပါဝင်ပါ။
- **ပုံမှန် SDK မှီခိုမှုဗားရှင်းများကို အပ်ဒိတ်လုပ်ထားသည်** ထို့အပြင် ရွေးချယ်နိုင်သော A2A adapter နှင့် SDK ကို သီးခြားဖော်ပြထားသည် `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Lesson 11 MCP server ကို MCP SDK 2.x သို့ ပြောင်းရွှေ့ထားသည် `MCPServer` API**, တိုက်ရိုက်အသုံးပြုသော client ကို ပြန်လည်ပြင်ဆင်ထားပြီး `streamable_http_client`Chainlit demo ၏ MCP 1.x မှီခိုမှုအစုကို သီးခြားခွဲထားသည်။ protocol နမူနာတွင် ခေတ်မမီတော့သော server-initiated sampling သို့မဟုတ် logging notification များမပါဘဲ တိုးတက်မှုနှင့် elicitation ကို ပြသထားသည်။
- **smoke-test အတွက် ခွင့်ပြုချက်ဆိုင်ရာ လမ်းညွှန်ချက်ကို ပြင်ဆင်ထားသည်** developer ၏ Foundry User role အစား workload identity အတွက် Foundry Agent Consumer ကို အသုံးပြုရန်။

### အတည်ပြုခြင်းနှင့် ကန့်သတ်ချက်များ

- လက်ရှိ root နှင့် သီးခြားခွဲထားသော Chainlit မှီခိုမှုအစုများကို အောင်မြင်စွာ ဖြေရှင်းနိုင်ခဲ့သည် `pip install --dry-run`; ထုတ်ဝေထားသော package index များအရ သတ်မှတ်ထားသည့် Agent Framework၊ Azure နှင့် MCP ဗားရှင်းများသည် လက်ရှိနောက်ဆုံးဗားရှင်းများဖြစ်ကြောင်း အတည်ပြုနိုင်ခဲ့သည်။
- MCP event-store စမ်းသပ်မှု ခြောက်ခု အောင်မြင်ခဲ့သည်။ MCP SDK 2.3.0 ဖြင့် loopback integration ကို လုပ်ဆောင်ရာတွင် tools များကို စာရင်းပြုစုနိုင်ခဲ့ပြီး elicitation ကို လက်ခံကာ server tools သုံးခုလုံးကို လုပ်ဆောင်ခဲ့သည်။ progress callback များကိုလည်း လက်ခံရရှိခဲ့သည်။ Agent Framework Core 1.26.0 နှင့် local test agent များကို အသုံးပြု၍ တစ်ပြိုင်နက်တည်း လုပ်ဆောင်သည့် ခရီးစဉ် graph ကိုလည်း အောင်မြင်စွာ စမ်းသပ်နိုင်ခဲ့သည်။
- ယခင် live အတည်ပြုမှုတွင် အဓိက Python Agent Framework notebook ဆယ်ခုနှင့် Lesson 02 prompt-agent၊ harness နမူနာများကို စမ်းသပ်ခဲ့ပြီး အာရုံစိုက်ထားသော အထောက်အထားစိစစ်မှု စမ်းသပ်မှုငါးခု အောင်မြင်ခဲ့သည်။ ထိုစမ်းသပ်မှုများသည် လက်ရှိမှီခိုမှုများ ပြန်လည်အပ်ဒိတ်မလုပ်မီက ဖြစ်ပြီး ယခုသတ်မှတ်ထားသော ဗားရှင်းများဖြင့် notebook အားလုံး အောင်မြင်မည်ဟု အတည်မပြုနိုင်ပါ။
- ရွေးချယ်နိုင်သော A2A package နှစ်ခုသည် မှီခိုမှုစစ်ဆေးမှုနှင့် local client တည်ဆောက်မှုကို အောင်မြင်ခဲ့သည်။ အဝေးမှ A2A အပြန်အလှန်လုပ်ဆောင်နိုင်မှုကို မစမ်းသပ်ခဲ့ပါ။
- ကိုယ်ပိုင်အကောင့်ဖြင့် ဝင်ရောက်မှု၊ hosted Foundry လုပ်ဆောင်မှု၊ Azure ကို အသုံးပြုသည့် notebook လုပ်ဆောင်မှုများ၊ Lesson 08 Bing ချိတ်ဆက်မှု workflow နှင့် hosted-agent ဖြန့်ချိမှုတို့ကို live မစမ်းသပ်ခဲ့ပါ။ Lesson 08 workflow ကို local test agent များဖြင့် စမ်းသပ်ခဲ့သည်။
- တိုက်ရိုက်အသုံးပြုနိုင်သော ပရောဂျက်ဆက်တင်များ သို့မဟုတ် အထောက်အထားများ မထည့်သွင်းခဲ့သကဲ့သို့ ဘာသာပြန်ဖိုင်များကိုလည်း မပြောင်းလဲခဲ့ပါ။

## [Released] — 2026-12-02

### ထည့်သွင်းထားသည်

- **Microsoft agent အမျိုးအစားများ၏ ခြုံငုံသုံးသပ်ချက်** တွင် [Lesson 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance)- Microsoft 365 Copilot declarative/custom engine agent များနှင့် Microsoft Foundry prompt၊ အသံအခြေပြု prompt၊ hosted agent များအတွက် နှိုင်းယှဉ်ဇယားများ၊ Microsoft Copilot harness (အစမ်းသုံး) runtime လမ်းညွှန်၊ ရွေးချယ်မှုလမ်းညွှန်နှင့် အသိပညာစစ်ဆေးမေးခွန်း သုံးခု ပါဝင်သည်။
- **အပြန်အလှန်လင့်ခ်များ** မှ [Lesson 01](./01-intro-to-ai-agents/README.md), [Lesson 14](./14-microsoft-agent-framework/README.md)နှင့် [Lesson 16](./16-deploying-scalable-agents/README.md)အပြင် Lesson 12 နှင့် 13 ရှိ context engineering နှင့် memory အကြောင်းအရာများသို့ လင့်ခ်များ ပါဝင်သည်။

### ပြောင်းလဲထားသည်

- **Lesson 02 ဝန်ဆောင်မှုလမ်းညွှန်** ယခု Microsoft Foundry Agent Service ကို အသုံးပြုထားသည် (ယခင်က Azure AI Agent Service)ဖြစ်သည်။ အများပြည်သူသုံး အစမ်းဗားရှင်းဟု အားလုံးအပေါ် သတ်မှတ်ထားသော ဖော်ပြချက်ကို ဖယ်ရှားပြီး သင်တန်း၏ V2 stack ကို legacy thread/run SDK နမူနာများနှင့် ခွဲခြားကာ လက်ရှိစာရွက်စာတမ်းများသို့ လင့်ခ်ချိတ်ထားသည်။
- **Lesson 16 hosting လမ်းညွှန်** ယခု hosted agent တွင် orchestration ကို ကိုယ်တိုင်ထိန်းချုပ်ခြင်းနှင့် prompt agent တွင် Foundry က စီမံပေးသော orchestration ကို ခွဲခြားဖော်ပြထားသည်။ Microsoft Copilot harness အစမ်းဗားရှင်းကို production workload များအတွက် အကြံပြုထားခြင်းမရှိပါ။
- **လက်ရှိရင်းမြစ်များနှင့် ကိုက်ညီအောင် ပြင်ဆင်ချက်များ** ထောက်ပံ့ထားသော Microsoft 365 declarative-agent အခြေအနေများတွင် အကြံပြုသည့် pro-code လမ်းကြောင်းအဖြစ် Work IQ Dev Tools ကို ထည့်သွင်းထားပြီး standard-harness agent မှ harness-powered agent ဖန်တီးနိုင်သည့် Copilot Studio ၏ ရွေးချယ်စရာကိုလည်း ထည့်သွင်းထားသည်။

### မှတ်ချက်များနှင့် သိရှိထားသော ကန့်သတ်ချက်များ

- Foundry declarative workflow များ၏ (အစမ်းဗားရှင်းသည်) ရပ်ဆိုင်းသွားခဲ့ပြီး **၂၀၂၆ ခုနှစ် ဒီဇင်ဘာ ၁ ရက်တွင်**; ခြုံငုံသုံးသပ်ချက်တွင် Microsoft Agent Framework ၏ code-based orchestration နှင့် ပြောင်းရွှေ့ခြင်းဆိုင်ရာ လမ်းညွှန်ချက်များကို ဖော်ပြထားသည်။
- ရင်းမြစ်များကို စစ်ဆေးခဲ့သည့်ရက်မှာ **၂၀၂၆ ခုနှစ် ဒီဇင်ဘာ ၂ ရက်ဖြစ်သည်**. ကုဒ်နမူနာများ၊ notebook များ၊ မှီခိုမှုများနှင့် CI ကို မပြောင်းလဲထားပါ။ ပေါင်းစည်းပြီးနောက် ဘာသာပြန်ခြင်းနှင့် ဘာသာပြန်ထားသော ပုံများကို Co-op Translator ထံ ချန်ထားသည်။

## [Released] — 2026-07-14

ဤထုတ်ဝေမှုတွင် မကြာသေးမီက အသုံးမပြုရန် သတ်မှတ်လိုက်သော model နှစ်ခုကို သင်တန်းမှ ဖယ်ရှားပြီး ကျန်ရှိသော Lesson notebook များကို တည်ငြိမ်သော Microsoft Agent Framework API သို့ ပြောင်းရွှေ့ကာ Python notebook များကို အသုံးပြုနေသော Microsoft Foundry deployment ဖြင့် အတည်ပြုထားသည်။

### ပြောင်းလဲထားသည်

- **အသုံးမပြုရန် သတ်မှတ်ထားသော model များကို ဖယ်ရှားထားသည် (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** နှစ်ခုစလုံးဖြစ်သော `gpt-4.1` နှင့် `gpt-4.1-mini` ကို ယခု အသုံးမပြုတော့ရန် သတ်မှတ်ထားသည် (ထုတ်ပြန်ထားသည့် ရပ်ဆိုင်းမည့်ရက်မှာ **၂၀၂၆ ခုနှစ် အောက်တိုဘာ ၁၄ ရက်ဖြစ်သည်**)သင်တန်းအတွင်း ရည်ညွှန်းချက်အားလုံးကို အစားထိုးထားသည် (စာရွက်စာတမ်းများ၊ `.env.example`Python/.NET notebook နှင့် နမူနာများ) အသုံးမပြုရန် မသတ်မှတ်ထားသော `gpt-5-mini`ဖြင့်။ Lesson 16 ၏ model-routing နမူနာတွင်/အသေးစားနှင့် `gpt-5-nano` (အသေးစား) နှင့် `gpt-5-mini` (အကြီးစား)တို့ကို နှိုင်းယှဉ်ထားသည်။ ထည့်သွင်းထားသော ပြင်ပအဖွဲ့အစည်းဖိုင်များ ([15-browser-use/llms.txt](../../15-browser-use/llms.txt))၊ ယခင်က GitHub Models အကြောင်း ရေးသားထားသည့်စာသားနှင့် `azure-openai-to-responses` skill ၏ လုပ်ဆောင်နိုင်စွမ်း မှတ်စုများကို ရည်ရွယ်ချက်ရှိရှိ မပြောင်းလဲထားပါ။
- **Lesson 14 handoff notebook ကို တည်ငြိမ်သော API သို့ ပြောင်းရွှေ့ထားသည်.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) ယခု အသုံးပြုသည် `agent_framework.orchestrations.HandoffBuilder` ဖြင့် `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`အခြေပြု streaming ကို အသုံးပြုပြီး `FoundryChatClient` (1.0 မတိုင်မီ ဗားရှင်းမှ ဖယ်ရှားထားသော `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` သင်္ကေတများကို အစားထိုးထားသည်).
- **Lesson 14 human-in-the-loop notebook ကို တည်ငြိမ်သော API သို့ ပြောင်းရွှေ့ထားသည်.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) ယခု ခေတ္တရပ်ရန် အသုံးပြုသည် `ctx.request_info(...)` + `@response_handler` (ဖယ်ရှားထားသော `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`)ကို အစားထိုးကာ `WorkflowBuilder(start_executor=..., output_executors=[...])`ဖြင့် တည်ဆောက်ပြီး `default_options={"response_format": ...}`မှတစ်ဆင့် structured output ကို လုပ်ဆောင်ကာ notebook ကို လူမပါဘဲ လုပ်ဆောင်နိုင်ရန် ကြိုတင်ရေးသားထားသော အဖြေကို အသုံးပြုသည် (ပိတ်ဆို့စောင့်ဆိုင်းမှု မရှိပါ `input()`).
- **ပတ်ဝန်းကျင်ဆိုင်ရာ ဖွဲ့စည်းသတ်မှတ်မှု** ([.env.example](../../.env.example)): model deployment အမည်များကို ပြောင်းထားသည် `gpt-5-mini`; ထည့်သွင်းထားသည် `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (Lesson 16 routing) နှင့် ယခင်က မပါဝင်ခဲ့သော `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (Lesson 15 browser-use).
- **မှီခိုမှုများ** ([requirements.txt](../../requirements.txt)): ဗားရှင်းသတ်မှတ်ထားသည် `agent-framework`, `agent-framework-foundry`, နှင့် `agent-framework-openai` သို့ `~=1.10.0` တစ်သမတ်တည်းရှိပြီး အတည်ပြုထားသော အစုတစ်ခု ဖြစ်စေရန် (1.11.0 တွင် ဤသင်ခန်းစာများ အသုံးပြုသည့် API များနှင့်ပတ်သက်၍ စမ်းသပ်ဆဲ ပြောင်းလဲမှုကြီးများ ပါဝင်သည်).

### မှတ်ချက်များနှင့် သိရှိထားသော ကန့်သတ်ချက်များ

- **အသုံးပြုနေသော Microsoft Foundry ဖြင့် အတည်ပြုထားသည်.** Python notebook များကို headless ပုံစံဖြင့် လုပ်ဆောင်ခဲ့သည် `nbconvert` အသုံးပြုကာ Microsoft Foundry ပရောဂျက်တစ်ခုနှင့် `gpt-5-mini` (နှင့် `gpt-5-nano` Lesson 16 routing အတွက်)တို့ကို အသုံးပြု၍။ သင့်ပရောဂျက်တွင် အလားတူ အသုံးမပြုရန် မသတ်မှတ်ထားသော model များကို deploy လုပ်ပါ။ notebook များသည် deployment အမည်ကို ဤနေရာမှ ဖတ်ယူသည် `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **အချို့သင်ခန်းစာများအတွက် အပိုရင်းမြစ်များ လိုအပ်နေဆဲဖြစ်သည်.** Lesson 05 တွင် Azure AI Search လိုအပ်သည်။ Lesson 08 Bing-grounding workflow တွင် (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) Bing ချိတ်ဆက်မှုနှင့် Microsoft Foundry Agent Service hosted tools များ လိုအပ်သည်။ Lesson 13 တွင် (Cognee) နှင့် Lesson 17 တွင် (Foundry Local) တို့အတွက် ကိုယ်ပိုင် runtime များ လိုအပ်သည်။

## [Released] — 2026-07-13

ဤထုတ်ဝေမှုတွင် deployment အဆင့်ကို ပြည့်စုံစေမည့် သင်ခန်းစာအသစ်နှစ်ခုကို ထည့်သွင်းထားသည်။ agent များကို Microsoft Foundry ဖြင့် အရွယ်အစားချဲ့ထွင်ခြင်းမှ workstation တစ်လုံးတည်းပေါ်တွင် အသုံးပြုခြင်းအထိ ပါဝင်သည်။ ထို့အပြင် smoke-test pipeline၊ ပြန်လည်ပြင်ဆင်ထားသော သင်တန်းလမ်းညွှန်၊ သင်ယူသူများအတွက် ကျွမ်းကျင်မှုအသစ်များနှင့် အမှတ်တံဆိပ်ပုံစံအသစ်တို့လည်း ပါဝင်သည်။

### ထည့်သွင်းထားသည်

- **Lesson 16 — Microsoft Foundry ဖြင့် အရွယ်အစားချဲ့နိုင်သော Agent များ တည်ဆောက်ခြင်း.** သင်ခန်းစာအသစ် [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) နှင့် လုပ်ဆောင်နိုင်သော notebook [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) ထုတ်လုပ်ရေးအတွက် ဖောက်သည်ပံ့ပိုးရေး agent တစ်ခု တည်ဆောက်ခြင်း (tools၊ RAG၊ memory၊ model routing၊ တုံ့ပြန်မှု cache လုပ်ခြင်း၊ လူသား၏ အတည်ပြုချက်၊ အကဲဖြတ်မှုအဆင့်နှင့် OpenTelemetry tracing)အပြင် ဖွံ့ဖြိုးရေး/deployment/runtime အတွက် Mermaid ပုံများ၊ အသိပညာစစ်ဆေးမှု၊ လုပ်ငန်းတာဝန်နှင့် စိန်ခေါ်မှုတစ်ခု ပါဝင်သည်။
- **Lesson 17 — Foundry Local နှင့် Qwen ဖြင့် Local AI Agent များ ဖန်တီးခြင်း.** သင်ခန်းစာအသစ် [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) နှင့် notebook [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) စက်ပစ္စည်းပေါ်တွင်သာ အပြည့်အဝအလုပ်လုပ်သည့် အင်ဂျင်နီယာအကူတစ်ခု တည်ဆောက်ခြင်း (Foundry Local မှတစ်ဆင့် Qwen function calling၊ sandbox အတွင်းရှိ ဖိုင် tools၊ Chroma ပါသော local RAG၊ ရွေးချယ်နိုင်သော local MCP)အပြင် local သီးသန့် / local-RAG / tool-calling ပုံများ၊ အသိပညာစစ်ဆေးမှု၊ လုပ်ငန်းတာဝန်နှင့် စိန်ခေါ်မှုတစ်ခု ပါဝင်သည်။
- **Smoke-test pipeline.** အသစ် [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) workflow [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) ထို့အပြင် အောက်တွင် သင်ခန်းစာတစ်ခုစီအတွက် catalog များ [tests/](./tests/README.md) တွင် ပါဝင်သည်။ Lesson 01၊ 04၊ 05 နှင့် 16 ရှိ deploy လုပ်နိုင်သော agent များအတွက် ဖြစ်ပြီး catalog တစ်ခုစီကို ၎င်း၏ သင်ခန်းစာနှင့် hosted-agent အမည်တို့နှင့် ချိတ်ဆက်ပြသသော index README ပါဝင်သည်။ Lesson 16 တွင် "Smoke Test များဖြင့် Deploy လုပ်ထားသော Agent ကို အတည်ပြုခြင်း" အပိုင်းကို ထည့်သွင်းထားသည်။ Lesson 01/04/နှင့် 05 တွင်လည်း ရွေးချယ်နိုင်သော smoke-test လမ်းညွှန်တစ်ခု ပါဝင်သည်။
- **သင်ယူသူများအတွက် ကျွမ်းကျင်မှုများ.** အောက်တွင် Agent Skill အသစ်များ `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (တို့သည် Lesson 16 နှင့် 17 လမ်းညွှန်ချက်များကို package အဖြစ် ထည့်သွင်းပေးသည်)နှင့် [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (သည် notebook နမူနာများကို အသုံးပြုနေသော Microsoft Foundry ဖြင့် မည်သို့ အတည်ပြုရမည်ကို / Azure OpenAI တပ်ဆင်မှု).
- **Notebook အတည်ပြုမှု runner.** အသစ် [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) သည် Python notebook အားလုံးကို headless ပုံစံဖြင့် လုပ်ဆောင်ပေးသည် `nbconvert` နှင့် PASS/FAIL ရလဒ်ဇယားကို ပြသသည် (အပြင် `results.json`)။ ၎င်းသည် repo root နှင့် Python ကို အလိုအလျောက် ရှာဖွေသတ်မှတ်ပြီး သင်တန်းတွင် မပါဝင်သော notebook များကို ဖယ်ထုတ်သည် (`.venv`, `site-packages`, `translations`, skill template asset များ) နှင့် `.NET` notebook များကို ပုံမှန်အားဖြင့် ဖယ်ထုတ်ထားပြီး `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`ကိုလည်း ပံ့ပိုးပေးသည်၊ ထို့အပြင် `-Python`.
- **သင်တန်းလမ်းညွှန်.** Lesson 11–15 သို့ ယခင်/နှင့် နောက်သင်ခန်းစာ လင့်ခ်များကို ထည့်သွင်းထားသည် (ယခင်က ပျောက်နေခဲ့သော) ထို့ကြောင့် သင်တန်းတစ်ခုလုံးကို 00 → 18 အထိ နှစ်ဖက်စလုံးမှ ဆက်သွားနိုင်သည်။
- **ပုံငယ်အသစ်များ.** Lesson 16 နှင့် 17 အတွက် သင်ခန်းစာပုံငယ်များအပြင် repository ၏ လူမှုကွန်ရက်ပုံကိုလည်း ပြန်လည်ပြင်ဆင်ထားသည် [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (ယခု သင်ခန်းစာအသစ်နှစ်ခုနှင့် `aka.ms/ai-agents-beginners` URL).
- **မှီခိုမှုများ** ([requirements.txt](../../requirements.txt)): ထည့်သွင်းထားသည် `foundry-local-sdk` နှင့် `chromadb` Lesson 17 အတွက်။

### ပြောင်းလဲထားသည်

- **အဓိက [README.md](./README.md)** ရှိ သင်ခန်းစာဇယားတွင် Lesson 16 နှင့် 17 ကို ၎င်းတို့၏ အကြောင်းအရာများသို့ လင့်ခ်ချိတ်ထားသည် (ယခင်က "မကြာမီလာမည်" ဟု ဖော်ပြထားသည်); repository ပုံကို အဆင့်မြှင့်ထားသည် `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: သင်ခန်းစာအလိုက် လမ်းညွှန်နှင့် သင်ယူမှုလမ်းကြောင်းများတွင် Lesson 16 နှင့် 17 ကို ထည့်သွင်းထားပြီး "Deploy လုပ်ထားသော Agent များကို Smoke Test များဖြင့် အတည်ပြုခြင်း" အပိုင်းကိုလည်း ထည့်သွင်းထားသည်။
- **[AGENTS.md](./AGENTS.md)**: သင်ခန်းစာအရေအတွက်ကို အပ်ဒိတ်လုပ်ထားပြီး/ဖော်ပြချက် (00–18)တွင် smoke-test အတည်ပြုမှုအပိုင်းကို ထည့်သွင်းကာ Lesson 16/နှင့် 17 အတွက် နမူနာအမည်ပေးပုံများကို ထည့်သွင်းထားသည်။
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "ယခင်သင်ခန်းစာ" သည် ယခု Lesson 17 သို့ ညွှန်းသည် (ယခင်က Lesson 15 သို့ ညွှန်းခဲ့သည်)ဖြင့် သင်ခန်းစာအစဉ်တစ်ခုလုံးကို အဆုံးသတ်ထားသည်။
- **ကန့်ကွက်စာရင်းဝင်မဟုတ်သော မော်ဒယ်များကို ရည်ညွှန်းမှုများ စံသတ်မှတ်ထားသည်.** အားလုံးကို အစားထိုးခဲ့သည် `gpt-4o` / `gpt-4o-mini` သင်ရိုးတစ်လျှောက်ရှိ ရည်ညွှန်းမှုများ (စာရွက်စာတမ်းများ၊ `.env.example`၊ Python/.NET မှတ်စုစာအုပ်များနှင့် နမူနာများ) ဖြင့် `gpt-4.1-mini` — `gpt-4o` (ဗားရှင်းအားလုံး) ကို ၂၀၂၆ ခုနှစ်တွင် ရပ်ဆိုင်းတော့မည်ဖြစ်သည်။ သင်ခန်းစာ ၁၆ ၏ မော်ဒယ်လမ်းကြောင်းသတ်မှတ်မှုနမူနာတွင်/နှင့် ကွာခြားချက်ကြီးမားစေရန် `gpt-4.1-mini` (small) နှင့် `gpt-4.1` (large)ကို အသုံးပြုထားဆဲဖြစ်သည်။ ယခုအခါ Python မှတ်စုစာအုပ်များသည် မော်ဒယ်အမည်ကို ပတ်ဝန်းကျင်ကိန်းရှင်များမှ ရွေးချယ်သည် (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) မော်ဒယ်အမည်ကို ကုဒ်ထဲတွင် တိုက်ရိုက်သတ်မှတ်မည့်အစား။

### မှတ်စုများနှင့် သိရှိထားသော ကန့်သတ်ချက်များ

- **ခွင့်ပြုချက် စမ်းသပ်စစ်ဆေးမှု.** Azure OIDC လျှို့ဝှက်ချက်များကို စီစဉ်သတ်မှတ်ပြီး (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) workload identity ကို သတ်မှတ်ပါ **Foundry Agent Consumer** စမ်းသပ်မည့် agent တစ်ခုစီတွင်၊ သို့မဟုတ် agent အများအပြားကို စမ်းသပ်ပါက project အဆင့်တွင် သတ်မှတ်ပါ။ workflow identity အတွက် developer ၏ **Foundry User** အခန်းကဏ္ဍ မလိုအပ်ပါ။ ကြည့်ပါ [စမ်းသပ်မှုများ/README.md](./tests/README.md).
- **သင်ခန်းစာ ၁၇ ကို စက်တွင်းတွင်သာ အသုံးပြုနိုင်သည်.** ၎င်းတွင် Foundry Responses endpoint မရှိသည့်အတွက် smoke-test လုပ်ဆောင်ချက်ကို အသုံးမပြုနိုင်ပါ။ သင့် workstation ပေါ်တွင် မှတ်စုစာအုပ်ကို run လုပ်ခြင်းဖြင့် စစ်ဆေးပါ။

## [Released] — 2026-07-06

ဤထုတ်ဝေမှုတွင် သင်ရိုးကို **Azure OpenAI Responses API**, သို့ ပြောင်းရွှေ့ပြီး ထုတ်ကုန်အမည်များကို **Microsoft Foundry** နှင့် **Microsoft Agent Framework (MAF)**, ဟု စံသတ်မှတ်ထားသည်။ ထို့အပြင် GitHub Models ကို ရပ်ဆိုင်းပြီး SDK ဗားရှင်းများကို အပ်ဒိတ်လုပ်ကာ စက်တွင်းမော်ဒယ်များနှင့် Foundry ပေါ်တွင် အခြား framework များကို hosting လုပ်ခြင်းဆိုင်ရာ အကြောင်းအရာအသစ်များ ထည့်သွင်းထားသည်။

### ထည့်သွင်းထားသည်

- **ရွှေ့ပြောင်းခြင်းဆိုင်ရာ skill** ထည့်သွင်းထားသော [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (ကို [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) အောက်တွင် `.agents/skills/`၎င်း၏ ကိုးကားချက်များနှင့် scanner script အပါအဝင်။
- **Foundry Local (စက်ပစ္စည်းပေါ်တွင် မော်ဒယ်များကို run လုပ်ခြင်း)** ကဏ္ဍအသစ် — [00-course-setup/README.md](./00-course-setup/README.md) ထည့်သွင်းပုံကို ရှင်းပြထားပြီး (`winget` / `brew`), `foundry model run`၊ `foundry-local-sdk`နှင့် Microsoft Agent Framework နှင့် ချိတ်ဆက်ပုံကို `FoundryLocalManager` မှတစ်ဆင့် ဖော်ပြထားသည် `OpenAIChatClient`.
- **Microsoft Foundry ပေါ်တွင် LangChain / နှင့် LangGraph agent များကို hosting လုပ်ခြင်း** ကဏ္ဍအသစ်ကို [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) တွင် ထည့်သွင်းထားပြီး၊ run လုပ်နိုင်သော နမူနာတစ်ခုလည်း ပါဝင်သည် [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) ကို အသုံးပြုပြီး `langchain-azure-ai[hosting]` နှင့် `ResponsesHostServer` (ဖြစ်သော `/responses` protocol)ကို အသုံးပြုထားသည်။ အခြေခံရင်းမြစ်မှာ [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** ကဏ္ဍအသစ် — “လက်တွေ့အသုံးပြုမှု ဥပမာ- Microsoft Project Opal” ကို [15-browser-use/README.md](./15-browser-use/README.md) တွင် ထည့်သွင်းထားပြီး Opal ကို လုပ်ငန်းသုံး computer-use agent အဖြစ် ဖော်ပြကာ သင်ရိုးပါ အယူအဆများနှင့် ဆက်စပ်ပြထားသည် (လူက ပါဝင်ထိန်းချုပ်မှု၊ ယုံကြည်မှု/လုံခြုံရေး၊ အစီအစဉ်ချမှတ်မှု၊ Skills).
- **သင်ခန်းစာ ၀၂ ၏ ဒုတိယ Python နမူနာ** ထည့်သွင်းထားသည် [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (“ပြောင်းလဲထားသည်” ကိုကြည့်ပါ — ယခင် Semantic Kernel မှတ်စုစာအုပ်မှ ပြောင်းရွှေ့ထားသည်) ထို့အပြင် သင်ခန်းစာ၏ README တွင် လင့်ခ်ထည့်ထားသည်။
- **မော်ဒယ်များနှင့် ပံ့ပိုးသူများ** ကဏ္ဍကို ထည့်သွင်းထားသည် [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### ပြောင်းလဲထားသည်

- **Chat Completions → Responses API (Python).** မော်ဒယ်ကို တိုက်ရိုက်ခေါ်သည့် နမူနာများကို Chat Completions မှ Responses API သို့ ပြောင်းရွှေ့ထားသည် (`client.responses.create(input=..., store=False)`, `resp.output_text`)အသုံးပြု၍ `OpenAI` တည်ငြိမ်သော Azure OpenAI `/openai/v1/` endpoint (မဟုတ်ပါ `api_version`)။ ထိခိုက်သည့် နမူနာများမှာ-
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — function ခေါ်ယူခြင်းဆိုင်ရာ လမ်းညွှန်ချက်အပြည့်အစုံ (tool schema ကို Responses format သို့ ပြောင်းထားပြီး tool ရလဒ်များကို `function_call_output`, `max_output_tokens`အဖြစ် ပြန်ပို့သည် စသည်တို့။).
- **GitHub Models → Azure OpenAI.** GitHub Models ကို ကန့်ကွက်စာရင်းသွင်းထားသည် (၂၀၂၆ ခုနှစ် ဇူလိုင်လတွင် ရပ်ဆိုင်းတော့မည် **၂၀၂၆ ခုနှစ် ဇူလိုင်လ**) ဖြစ်ပြီး Responses API ကို မပံ့ပိုးပါ။ GitHub Models ကို အသုံးပြုသော ကုဒ်လမ်းကြောင်းအားလုံးကို Azure OpenAI သို့ ပြောင်းလဲထားသည် / Python နှင့် .NET နမူနာများတစ်လျှောက် Microsoft Foundry ကို အသုံးပြုထားသည်-
  - Python- သင်ခန်းစာ ၀၈ workflow မှတ်စုစာအုပ်များ (`01`–`03`)၊ သင်ခန်းစာ ၁၄ (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET- `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` နှင့် တွဲဖက်ပါရှိသော `.md` စာရွက်စာတမ်းများ၊ သင်ခန်းစာ ၀၈ ၏ dotNET workflow မှတ်စုစာအုပ်များ/`.md` (`01`–`03`) ယခု အသုံးပြုသည် `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` နှင့် `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** ယခင် `02-semantic-kernel.ipynb` ကို Azure OpenAI နှင့် Microsoft Agent Framework ကို အသုံးပြုရန် ပြန်လည်ရေးသားထားသည် (Responses API) ဟု အမည်ပြောင်းထားသည် `02-python-agent-framework-azure-openai.ipynb`.
- **စံသတ်မှတ်အသုံးပြုထားသည် `FoundryChatClient` + `as_agent`.** ကို ရည်ညွှန်းထားသော README နှင့် မှတ်စုစာအုပ်ကုဒ်များကို `AzureAIProjectAgentProvider` သင်ခန်းစာ ၀၁ နှင့် framework ၏ ကိုယ်ပိုင်နမူနာများတွင် အသုံးပြုသော တရားဝင်ပုံစံအတိုင်း စံသတ်မှတ်ထားသည်- `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` နှင့် `provider.as_agent(...)`။ သင်ခန်းစာ ၀၂–၁၄ ၏ README များနှင့် မှတ်စုစာအုပ်များတစ်လျှောက် အပ်ဒိတ်လုပ်ထားသည် (ဥပမာ၊ သင်ခန်းစာ ၁၃ ၏ memory၊ သင်ခန်းစာ ၁၄ ၏ မှတ်စုစာအုပ်အားလုံး၊ `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **ထုတ်ကုန်အမည်များ.** အင်္ဂလိပ်အကြောင်းအရာတစ်လျှောက် အမည်များကို ပြောင်းလဲထားသည်-
  - “Azure AI Foundry” / “Azure AI Studio” → **Microsoft Foundry**
  - “Azure AI Agent Service” → **Microsoft Foundry Agent Service**
  - (“Azure OpenAI”, “Azure AI Search”, “Azure AI Inference” နှင့် ပတ်ဝန်းကျင်ကိန်းရှင်အမည်များကို မပြောင်းလဲထားပါ။)
- **မူတည်ရာများ** ([requirements.txt](../../requirements.txt)):
  - ဗားရှင်းကို သတ်မှတ်ထားသည် `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - ဗားရှင်းကို သတ်မှတ်ထားသည် `openai>=1.108.1` (Responses API အတွက် အနည်းဆုံးလိုအပ်သော ဗားရှင်း).
  - ဖယ်ရှားထားသည် `azure-ai-inference` (၎င်းကို GitHub Models နမူနာများ ပြောင်းရွှေ့ရာတွင်သာ အသုံးပြုခဲ့သည်).
- **ပတ်ဝန်းကျင်ဆိုင်ရာ စီစဉ်သတ်မှတ်မှု** ([.env.example](../../.env.example))- GitHub Models ကိန်းရှင်များကို ဖယ်ရှားထားသည် (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); ထည့်သွင်းထားသည် `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`နှင့် ရွေးချယ်နိုင်သော `AZURE_OPENAI_API_KEY`; Microsoft Foundry အမည်သတ်မှတ်ပုံသို့ အပ်ဒိတ်လုပ်ထားသည်။
- **စာရွက်စာတမ်းများ** — အပ်ဒိတ်လုပ်ထားသည် [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)နှင့် [STUDY_GUIDE.md](./STUDY_GUIDE.md) အထက်ပါ (စီစဉ်သတ်မှတ်မှု ပတ်ဝန်းကျင်ကိန်းရှင်များ၊ အတည်ပြုစစ်ဆေးမှုအတိုအထွာ၊ ပံ့ပိုးသူဆိုင်ရာ လမ်းညွှန်ချက်နှင့် အမည်သတ်မှတ်ပုံအတွက်).

### ဖယ်ရှားထားသည်

- တပ်ဆင်မှုဆိုင်ရာ စာရွက်စာတမ်းများမှ GitHub Models စတင်အသုံးပြုမှု အဆင့်များနှင့် ပတ်ဝန်းကျင်ကိန်းရှင်များ (Azure OpenAI က အစားထိုးအသုံးပြုသော / Microsoft Foundry).

### လုံခြုံရေး / ကိုယ်ရေးအချက်အလက် လုံခြုံမှု (အများပြည်သူနှင့် မျှဝေနိုင်မှုဆိုင်ရာ သန့်ရှင်းရေး)

- အမှန်တကယ် **Azure စာရင်းသွင်းမှု ID**, ရင်းမြစ်အုပ်စု / ရင်းမြစ်အမည်များနှင့် Bing ချိတ်ဆက်မှု ID အပြင် developer ၏ **စက်တွင်းဖိုင်လမ်းကြောင်းများနှင့် အသုံးပြုသူအမည်များ**, အောက်ပါတို့တွင် ပါဝင်ခဲ့သည့် Jupyter မှတ်စုစာအုပ်များ၏ လုပ်ဆောင်မှုရလဒ်များကို ရှင်းလင်းဖယ်ရှားခဲ့သည်-
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- ခြေရာခံထားသော အင်္ဂလိပ်အကြောင်းအရာများတွင် API key၊ token၊ စာရင်းသွင်းမှု ID သို့မဟုတ် ကိုယ်ရေးကိုယ်တာလမ်းကြောင်းများ မကျန်တော့ကြောင်း အတည်ပြုထားသည် (အဆိုပါ `GITHUB_TOKEN` ကျန်ရှိနေသော ရည်ညွှန်းချက်များမှာ workflow များရှိ GitHub Actions token နှင့် သင်ခန်းစာ ၁၁ တပ်ဆင်မှုရှိ GitHub MCP server PAT တို့ဖြစ်ပြီး၊ နှစ်ခုစလုံးသည် တရားဝင်အသုံးပြုမှုဖြစ်ကာ GitHub Models နှင့် မသက်ဆိုင်ပါ).

### မှတ်စုများနှင့် သိရှိထားသော ကန့်သတ်ချက်များ

- **မလုပ်ဆောင်ရသေးပါ/မစုစည်းရသေးပါ.** ဤသည်တို့မှာ API/နှင့် အမည်သတ်မှတ်မှု မှန်ကန်စေရန် အပ်ဒိတ်လုပ်ထားသော ပညာရေးဆိုင်ရာ နမူနာများဖြစ်သည်။ တိုက်ရိုက် Azure ရင်းမြစ်များနှင့် ချိတ်ဆက်၍ run မလုပ်ရသေးသလို .NET နမူနာများကိုလည်း ဤပတ်ဝန်းကျင်တွင် compile မလုပ်ရသေးပါ။ သင့်ကိုယ်ပိုင် Microsoft Foundry / Azure OpenAI deployment နှင့် စမ်းသပ်အတည်ပြုပါ။
- **မော်ဒယ် deployment သည် Responses API ကို ပံ့ပိုးရမည်.** ကဲ့သို့သော deployment ကို အသုံးပြုပါ `gpt-4.1-mini`, `gpt-4.1`သို့မဟုတ် `gpt-5.x` မော်ဒယ်။ မော်ဒယ်ဟောင်းများသည် Responses ၏ အဓိကလုပ်ဆောင်ချက်များကို ပံ့ပိုးသော်လည်း အင်္ဂါရပ်အားလုံးကို မပံ့ပိုးပါ။
- **Agent framework ဗားရှင်း.** နမူနာများသည် နောက်ဆုံးပေါ် MAF ကို ရည်ရွယ်အသုံးပြုထားသည် (`>=1.10.0`)။ agent ဖန်တီးရန် တရားဝင်ခေါ်ဆိုမှုပုံစံမှာ `client.as_agent(...)`ဖြစ်သည်။ API များကို framework ၏ ထုတ်ပြန်ထားသော စာရွက်စာတမ်းများနှင့် ထည့်သွင်းထားသော build ကို အခြေခံ၍ အတည်ပြုထားသည်။ အခြားဗားရှင်းကို သတ်မှတ်အသုံးပြုပါက method ရရှိနိုင်မှုကို စစ်ဆေးပါ (`as_agent` နှင့် နှိုင်းယှဉ်၍ `create_agent`).
- **သင်ခန်းစာ ၀၈ workflow မှတ်စုစာအုပ် ၀၄** ရည်ရွယ်ချက်ရှိရှိ ဆက်လက်အသုံးပြုထားသည် `AzureAIAgentClient` (မှ `agent-framework-azure-ai`) အကြောင်းမှာ ၎င်းသည် Microsoft Foundry Agent Service တွင် hosting လုပ်ထားသော tools များကို အသုံးပြုသောကြောင့်ဖြစ်သည် (Bing grounding၊ code interpreter); ၎င်းသည် Responses ကို အခြေခံထားပြီးဖြစ်သည်။
- **.NET မူရင်း deployment.** သင်ခန်းစာ ၀၈ ၏ dotNET workflow နမူနာနှစ်ခုတွင် ယခင်က သတ်မှတ်ထားသော မော်ဒယ်တစ်ခုကို တိုက်ရိုက်အသုံးပြုခဲ့သော်လည်း ယခုအခါ မူရင်းအနေဖြင့် `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`)ကို အသုံးပြုထားသည်။ နမူနာတစ်ခုတွင် multimodal/vision ထည့်သွင်းမှု လိုအပ်ပါက `AZURE_OPENAI_DEPLOYMENT` ကို သင့်လျော်သော မော်ဒယ်အဖြစ် သတ်မှတ်ပါ။
- **Foundry Local** သည် OpenAI-compatible **Chat Completions** endpoint ကို ပံ့ပိုးပြီး စက်တွင်းဖွံ့ဖြိုးရေးအတွက် ရည်ရွယ်ထားသည်။ Azure OpenAI ကို အသုံးပြုပါ / Responses API ၏ လုပ်ဆောင်ချက်အစုံအလင်အတွက် Microsoft Foundry ကို အသုံးပြုပါ။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->