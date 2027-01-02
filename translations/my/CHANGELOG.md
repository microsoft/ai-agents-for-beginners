# ပြောင်းလဲမှုမှတ်တမ်း

ဤနေရာတွင် **AI Agents for Beginners** သင်တန်းနှင့်ပတ်သက်သော မှတ်သားဖွယ်ပြောင်းလဲမှုအားလုံးကို မှတ်တမ်းတင်ထားသည်။

## [Released] — 2026-12-07

### ထည့်သွင်းထားသည်

- **ကိုယ်ပိုင်အကောင့်ဖြင့် Azure သို့ ဝင်ရောက်ခြင်းဆိုင်ရာ လမ်းညွှန်ချက်** တွင် [Course Setup](./00-course-setup/README.md)tenant ရွေးချယ်ခြင်း၊ tenant ကို စိတ်ကြိုက်သတ်မှတ်ခြင်း၊ Foundry ပရောဂျက်သို့ ဝင်ရောက်ခြင်း၊ စနစ်ထည့်သွင်းမှုကို အတည်ပြုခြင်းနှင့် အထောက်အထားစိစစ်မှု ပြဿနာများကို ဖြေရှင်းခြင်းတို့ ပါဝင်သည်။
- **လုပ်ဆောင်အသုံးပြုနိုင်သော Foundry prompt-agent နှင့် Copilot harness နမူနာများ** Lesson 02 တွင် ထည့်သွင်းထားပြီး prompt၊ hosted နှင့် Microsoft ၏ အခြား agent အမျိုးအစားများကို နှိုင်းယှဉ်ဖော်ပြသည့် လမ်းညွှန်ချက်လည်း ပါဝင်သည်။
- **စိတ်ကြိုက်ထည့်သွင်းနိုင်သော အဝေးမှ A2A dependencies များ** တွင် [Lesson 11](./11-agentic-protocols/README.md)၌ ထည့်သွင်းထားပြီး၊ ၎င်း၏ workflow notebook တွင် process အတွင်း ပူးပေါင်းလုပ်ဆောင်မှုကို ပြသထားသောကြောင့် ပုံမှန်သင်တန်းတပ်ဆင်မှုမှ သီးခြားခွဲထားသည်။
- **Lesson 08 ရှိ တစ်ပြိုင်နက်လုပ်ဆောင်သော ခရီးစဉ်နမူနာကို ပြင်ဆင်ထားသည်** planner ကို သီးခြားအလုပ်လုပ်စေပြီး၊ streamed အဖြေတစ်ခုစီကို ၎င်း၏ executor ID ဖြင့် အမှတ်အသားပြုထားသည်။ ထို့အပြင် လမ်းညွှန်ချက်ကို notebook ၏ fan-out graph နှင့် ကိုက်ညီအောင် ပြင်ဆင်ကာ sequential dependency ကို မည်သည့်အခါတွင် အသုံးပြုရမည်ကို ရှင်းပြထားသည်။

### ပြောင်းလဲထားသည်

- **သင်တန်းအကျဉ်းချုပ်နှင့် သင်ယူမှုလမ်းညွှန်ချက်များကို ပြန်လည်ပြင်ဆင်ထားသည်** ပင်မ README နှင့် [Study Guide](./STUDY_GUIDE.md)တွင် Foundry၊ တိုက်ရိုက် Azure OpenAI နှင့် local-provider အသုံးပြုနည်းများကို ရှင်းလင်းဖော်ပြကာ သင်ခန်းစာတစ်ခုချင်းစီ၏ ကြိုတင်လိုအပ်ချက်များသို့ လင့်ခ်ချိတ်ထားသည်။
- **Foundry ကို အသုံးပြုသည့် Python Agent Framework notebook များအတွက် အထောက်အထားစိစစ်မှုကို စံသတ်မှတ်ထားသည်** Azure CLI အထောက်အထားများကို အသုံးပြုရန်၊ tenant ကို စိတ်ကြိုက်သတ်မှတ်နိုင်ရန်နှင့် လုပ်ဆောင်နိုင်သော ကြိုတင်စစ်ဆေးမှုများ ပါဝင်ရန် ပြင်ဆင်ထားသည်။ တိုက်ရိုက်အသုံးပြုနိုင်သော Azure ဆက်တင်များ သို့မဟုတ် အထောက်အထားများ မပါဝင်ပါ။
- **မူလ SDK dependency pin များကို အပ်ဒိတ်လုပ်ထားသည်** နှင့် ရွေးချယ်နိုင်သော A2A adapter နှင့် SDK ကို သီးခြားဖော်ပြထားသည် `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Lesson 11 MCP server ကို MCP SDK 2.x သို့ ပြောင်းရွှေ့ထားသည် `MCPServer` API**, ၎င်း၏ တိုက်ရိုက် client ကို ပြန်လည်ပြင်ဆင်ထားပြီး `streamable_http_client`၊ Chainlit demo ၏ MCP 1.x dependency အစုကို သီးခြားခွဲထားသည်။ protocol နမူနာတွင် အသုံးမပြုတော့သော server-initiated sampling သို့မဟုတ် logging notification များမပါဘဲ တိုးတက်မှုနှင့် elicitation ကို ပြသထားသည်။
- **smoke-test အတွက် ခွင့်ပြုချက်ဆိုင်ရာ လမ်းညွှန်ချက်ကို ပြင်ဆင်ထားသည်** developer ၏ Foundry User role အစား workload identity အတွက် Foundry Agent Consumer ကို အသုံးပြုရန်။

### အတည်ပြုစစ်ဆေးမှုနှင့် ကန့်သတ်ချက်များ

- လက်ရှိ root နှင့် သီးခြားခွဲထားသော Chainlit dependency အစုများကို အောင်မြင်စွာ ဖြေရှင်းနိုင်ခဲ့သည် `pip install --dry-run`; ထုတ်ဝေထားသော package index များတွင် pin လုပ်ထားသည့် Agent Framework၊ Azure နှင့် MCP ဗားရှင်းများသည် နောက်ဆုံးပေါ်ဖြစ်ကြောင်း အတည်ပြုနိုင်ခဲ့သည်။
- MCP event-store စမ်းသပ်မှု ခြောက်ခု အောင်မြင်ခဲ့သည်။ MCP SDK 2.3.0 တွင် loopback ပေါင်းစည်းစမ်းသပ်မှုအရ tools များကို စာရင်းပြုစုနိုင်ခဲ့ပြီး elicitation ကို လက်ခံကာ server tool သုံးခုလုံးကို လုပ်ဆောင်နိုင်ခဲ့သည်။ ထို့အပြင် progress callback များကို လက်ခံရရှိခဲ့ပြီး Agent Framework Core 1.26.0 တွင် local test agent များဖြင့် တစ်ပြိုင်နက်လုပ်ဆောင်သော ခရီးစဉ် graph ကိုလည်း အောင်မြင်စွာ စမ်းသပ်နိုင်ခဲ့သည်။
- အစောပိုင်း live အတည်ပြုစစ်ဆေးမှုတွင် Python Agent Framework အဓိက notebook ဆယ်ခုနှင့် Lesson 02 ရှိ prompt-agent နှင့် harness နမူနာများကို စမ်းသပ်ခဲ့ပြီး အထူးပြု authentication စမ်းသပ်မှု ငါးခု အောင်မြင်ခဲ့သည်။ ၎င်းသည် လက်ရှိ dependency များကို ပြန်လည်အပ်ဒိတ်မလုပ်မီက ဖြစ်ပြီး လက်ရှိ pin များဖြင့် notebook အားလုံး အောင်မြင်ကြောင်း အတည်မပြုနိုင်ပါ။
- ရွေးချယ်နိုင်သော A2A package အတွဲသည် dependency စစ်ဆေးမှုများနှင့် local client တည်ဆောက်မှုကို အောင်မြင်ခဲ့သည်။ အဝေးမှ A2A အပြန်အလှန်လုပ်ဆောင်နိုင်မှုကို မစမ်းသပ်ခဲ့ပါ။
- ကိုယ်ပိုင်အကောင့်ဖြင့် ဝင်ရောက်ခြင်း၊ hosted Foundry ကို လုပ်ဆောင်ခြင်း၊ Azure ကို အသုံးပြုသည့် notebook များ၊ Lesson 08 ၏ Bing ချိတ်ဆက်မှု workflow နှင့် hosted-agent တင်ဖြန့်ခြင်းတို့ကို တိုက်ရိုက်မစမ်းသပ်ခဲ့ပါ။ Lesson 08 workflow ကို local test agent များဖြင့် စမ်းသပ်ခဲ့သည်။
- တိုက်ရိုက်အသုံးပြုနိုင်သော ပရောဂျက်ဆက်တင်များ သို့မဟုတ် အထောက်အထားများကို ထည့်သွင်းမထားသကဲ့သို့ ဘာသာပြန်ဖိုင်များကိုလည်း မပြောင်းလဲခဲ့ပါ။

## [Released] — 2026-12-02

### ထည့်သွင်းထားသည်

- **Microsoft agent အမျိုးအစားများ၏ ခြုံငုံသုံးသပ်ချက်** တွင် [Lesson 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance)၊ Microsoft 365 Copilot declarative/custom engine agent များနှင့် Microsoft Foundry prompt၊ voice-based prompt နှင့် hosted agent များကို နှိုင်းယှဉ်သည့် ဇယားများ၊ Microsoft Copilot harness (အစမ်းသုံး) runtime လမ်းညွှန်ချက်၊ ရွေးချယ်မှုလမ်းညွှန်နှင့် အသိပညာစစ်ဆေးမေးခွန်း သုံးခု ပါဝင်သည်။
- **အပြန်အလှန်လင့်ခ်များ** မှ [Lesson 01](./01-intro-to-ai-agents/README.md), [Lesson 14](./14-microsoft-agent-framework/README.md)နှင့် [Lesson 16](./16-deploying-scalable-agents/README.md)တို့အပြင် Lesson 12 နှင့် 13 ရှိ context engineering နှင့် memory အကြောင်းအရာများသို့လည်း လင့်ခ်များ ထည့်ထားသည်။

### ပြောင်းလဲထားသည်

- **Lesson 02 ရှိ service လမ်းညွှန်ချက်ကို** Microsoft Foundry Agent Service ကို အသုံးပြုရန် ပြင်ဆင်ထားသည် (ယခင်က Azure AI Agent Service ဟုခေါ်သည်)၊ အများပြည်သူသုံး preview ဖြစ်သည်ဟု အထွေထွေဖော်ပြထားမှုကို ဖယ်ရှားပြီး သင်တန်း၏ V2 stack ကို legacy thread/run SDK နမူနာများနှင့် ခွဲခြားကာ လက်ရှိစာရွက်စာတမ်းများသို့ လင့်ခ်ချိတ်ထားသည်။
- **Lesson 16 ၏ hosting လမ်းညွှန်ချက်တွင်** hosted agent အတွင်း ကိုယ်တိုင် orchestration လုပ်ခြင်းနှင့် prompt agent အတွင်း Foundry က စီမံသည့် orchestration ကို ယခုအခါ ခွဲခြားဖော်ပြထားသည်။ Microsoft Copilot harness preview ကို production workload များအတွက် အကြံပြုမထားပါ။
- **လက်ရှိရင်းမြစ်နှင့် ကိုက်ညီအောင် ပြင်ဆင်ချက်များ** ထောက်ပံ့ထားသော Microsoft 365 declarative-agent အခြေအနေများအတွက် အကြံပြုထားသည့် pro-code နည်းလမ်းအဖြစ် Work IQ Dev Tools ကို ထည့်သွင်းထားပြီး Copilot Studio တွင် standard-harness agent မှ harness-powered agent တစ်ခု ဖန်တီးနိုင်သည့် ရွေးချယ်စရာကိုလည်း ထည့်သွင်းထားသည်။

### မှတ်စုများနှင့် သိရှိထားသော ကန့်သတ်ချက်များ

- Foundry declarative workflow များ၏ (အစမ်းသုံးဗားရှင်း) ကို အနားပေးခဲ့သည် **၂၀၂၆ ခုနှစ် ဒီဇင်ဘာ ၁ ရက်**; ခြုံငုံသုံးသပ်ချက်တွင် Microsoft Agent Framework ၏ code-based orchestration နှင့် ပြောင်းရွှေ့ခြင်းဆိုင်ရာ လမ်းညွှန်ချက်များကို ရည်ညွှန်းထားသည်။
- ရင်းမြစ်များကို စစ်ဆေးခဲ့သည့်နေ့ **၂၀၂၆ ခုနှစ် ဒီဇင်ဘာ ၂ ရက်**. Code နမူနာများ၊ notebook များ၊ dependency များနှင့် CI ကို မပြောင်းလဲထားပါ။ ဘာသာပြန်များနှင့် ဘာသာပြန်ထားသော ပုံများကို merge လုပ်ပြီးနောက် Co-op Translator အတွက် ချန်ထားသည်။

## [Released] — 2026-07-14

ဤထုတ်ဝေမှုတွင် မကြာသေးမီက အသုံးမပြုရန် သတ်မှတ်ထားသည့် model နှစ်ခုကို သင်တန်းမှ ဖယ်ရှားကာ ကျန်ရှိသော Lesson notebook များကို တည်ငြိမ်သော Microsoft Agent Framework API သို့ ပြောင်းရွှေ့ပြီး Python notebook များကို တိုက်ရိုက် Microsoft Foundry deployment တစ်ခုနှင့် စစ်ဆေးအတည်ပြုထားသည်။

### ပြောင်းလဲထားသည်

- **အသုံးမပြုရန် သတ်မှတ်ထားသော model များကို ဖယ်ရှားထားသည် (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** နှင့် `gpt-4.1` နှစ်ခုစလုံးကို ယခုအခါ အသုံးမပြုရန် သတ်မှတ်ထားသည် `gpt-4.1-mini` ဖြစ်သည် (ထုတ်ပြန်ထားသော အနားပေးမည့်ရက် **၂၀၂၆ ခုနှစ် အောက်တိုဘာ ၁၄ ရက်**)။ သင်တန်းတွင် ဖော်ပြထားသမျှကို အစားထိုးထားသည် (docs၊ `.env.example`၊ Python/.NET notebook များနှင့် နမူနာများကို) အသုံးမပြုရန် သတ်မှတ်ထားခြင်းမရှိသော `gpt-5-mini`သို့ ပြောင်းထားသည်။ Lesson 16 ၏ model-routing နမူနာတွင်/နှင့် `gpt-5-nano` (small) တို့ကို အသုံးပြု၍ `gpt-5-mini` (large)နှိုင်းယှဉ်မှုငယ်တစ်ခုကို ထိန်းသိမ်းထားသည်။ ထည့်သွင်းထားသော ပြင်ပအဖွဲ့အစည်းဖိုင်များဖြစ်သည့် ([15-browser-use/llms.txt](../../15-browser-use/llms.txt))၊ သမိုင်းဝင် GitHub Models စာသားနှင့် `azure-openai-to-responses` skill ၏ စွမ်းဆောင်ရည်မှတ်စုများကို ရည်ရွယ်ချက်ရှိရှိ မပြောင်းလဲဘဲ ချန်ထားသည်။
- **Lesson 14 handoff notebook ကို တည်ငြိမ်သော API သို့ ပြောင်းရွှေ့ထားသည်.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) ယခုအခါ `agent_framework.orchestrations.HandoffBuilder` ကို အသုံးပြုထားပြီး `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`အခြေခံ streaming နှင့် `FoundryChatClient` (ဖယ်ရှားထားသော pre-1.0 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` သင်္ကေတများကို အစားထိုးထားသည်).
- **Lesson 14 human-in-the-loop notebook ကို တည်ငြိမ်သော API သို့ ပြောင်းရွှေ့ထားသည်.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) ယခုအခါ ခေတ္တရပ်နားရန် `ctx.request_info(...)` + `@response_handler` (ဖယ်ရှားထားသော `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`)ကို အစားထိုးကာ `WorkflowBuilder(start_executor=..., output_executors=[...])`ဖြင့် တည်ဆောက်ပြီး `default_options={"response_format": ...}`မှတစ်ဆင့် ဖွဲ့စည်းထားသော output ကို ကိုင်တွယ်ကာ notebook ကို လူမပါဘဲ လုပ်ဆောင်နိုင်ရန် ကြိုတင်ရေးသားထားသော အဖြေကို အသုံးပြုထားသည် (ပိတ်ဆို့စောင့်ဆိုင်းခြင်း မရှိ `input()`).
- **ပတ်ဝန်းကျင်ဖွဲ့စည်းမှု** ([.env.example](../../.env.example))တွင် model deployment အမည်များကို ပြောင်းထားသည် `gpt-5-mini`; ထည့်သွင်းထားသည် `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (Lesson 16 routing) နှင့် ယခင်က ပျောက်နေခဲ့သော `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (Lesson 15 browser-use).
- **Dependencies** ([requirements.txt](../../requirements.txt)): pin လုပ်ထားသည် `agent-framework`, `agent-framework-foundry`နှင့် `agent-framework-openai` သို့ `~=1.10.0` တစ်သမတ်တည်းရှိပြီး အတည်ပြုထားသော အစုတစ်ခုအဖြစ် (1.11.0 တွင် ဤသင်ခန်းစာများ အသုံးပြုသည့် interface များအပေါ် စမ်းသပ်ဆဲ ပြောင်းလဲမှုများ ပါဝင်သည်).

### မှတ်စုများနှင့် သိရှိထားသော ကန့်သတ်ချက်များ

- **တိုက်ရိုက် Microsoft Foundry နှင့် စမ်းသပ်အတည်ပြုထားသည်.** Python notebook များကို headless ပုံစံဖြင့် လုပ်ဆောင်ခဲ့သည် `nbconvert` ကို အသုံးပြု၍ Microsoft Foundry ပရောဂျက်တစ်ခုနှင့် `gpt-5-mini` (နှင့် `gpt-5-nano` တို့ကို Lesson 16 routing အတွက် အသုံးပြုခဲ့သည်)။ သင့်ကိုယ်ပိုင်ပရောဂျက်တွင် အလားတူ အသုံးမပြုရန် သတ်မှတ်ထားခြင်းမရှိသော model များကို deploy လုပ်ပါ။ notebook များသည် deployment အမည်ကို `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **သင်ခန်းစာအချို့အတွက် အပိုအရင်းအမြစ်များ လိုအပ်နေဆဲ.** Lesson 05 တွင် Azure AI Search လိုအပ်သည်။ Lesson 08 ရှိ Bing-grounding workflow (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) တွင် Bing ချိတ်ဆက်မှုနှင့် Microsoft Foundry Agent Service hosted tool များ လိုအပ်သည်။ Lesson 13 (Cognee) နှင့် Lesson 17 (Foundry Local) တို့တွင် သီးခြား runtime များ လိုအပ်သည်။

## [Released] — 2026-07-13

ဤထုတ်ဝေမှုတွင် deployment အဆင့်ဆင့်ကို ပြည့်စုံစေမည့် သင်ခန်းစာအသစ်နှစ်ခု—agent များကို Microsoft Foundry ဖြင့် ချဲ့ထွင်ခြင်းနှင့် workstation တစ်လုံးတည်းအထိ ချုံ့ချခြင်း—အပြင် smoke-test pipeline၊ သင်တန်းလမ်းညွှန်ချက်အသစ်များ၊ သင်ယူသူများအတွက် ကျွမ်းကျင်မှုအသစ်များနှင့် အမှတ်တံဆိပ်ပုံစံ အပ်ဒိတ်များကို ထည့်သွင်းထားသည်။

### ထည့်သွင်းထားသည်

- **Lesson 16 — Microsoft Foundry ဖြင့် ချဲ့ထွင်နိုင်သော Agent များ တင်ဖြန့်ခြင်း.** သင်ခန်းစာအသစ် [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) နှင့် လုပ်ဆောင်အသုံးပြုနိုင်သော notebook [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) ထုတ်လုပ်ရေးအတွက် ဖောက်သည်ပံ့ပိုးရေး agent တစ်ခု တည်ဆောက်ခြင်း (tools၊ RAG၊ memory၊ model routing၊ response caching၊ လူသား၏ အတည်ပြုချက်၊ အကဲဖြတ်မှုအဆင့်နှင့် OpenTelemetry tracing တို့ ပါဝင်သည်)၊ ဖွံ့ဖြိုးရေး/deployment/runtime Mermaid diagram များ၊ အသိပညာစစ်ဆေးမှု၊ လုပ်ငန်းတာဝန်နှင့် စိန်ခေါ်မှုတို့ ပါဝင်သည်။
- **Lesson 17 — Foundry Local နှင့် Qwen ဖြင့် Local AI Agent များ ဖန်တီးခြင်း.** သင်ခန်းစာအသစ် [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) နှင့် notebook [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) စက်ပေါ်တွင်သာ အပြည့်အဝ လုပ်ဆောင်သည့် အင်ဂျင်နီယာအကူတစ်ခု တည်ဆောက်ခြင်း (Foundry Local မှတစ်ဆင့် Qwen function calling၊ sandbox အတွင်းရှိ file tool များ၊ Chroma ဖြင့် local RAG၊ ရွေးချယ်နိုင်သော local MCP)၊ local သီးသန့် / local-RAG / tool-calling diagram များ၊ အသိပညာစစ်ဆေးမှု၊ လုပ်ငန်းတာဝန်နှင့် စိန်ခေါ်မှုတို့ ပါဝင်သည်။
- **Smoke-test pipeline.** အသစ် [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) workflow [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) အပြင် သင်ခန်းစာ 01၊ 04၊ 05 နှင့် 16 ရှိ deploy လုပ်နိုင်သော agent များအတွက် သင်ခန်းစာတစ်ခုချင်းစီအလိုက် catalog များ [tests/](./tests/README.md) အောက်တွင် ထည့်သွင်းထားသည်။ catalog တစ်ခုစီကို သက်ဆိုင်ရာသင်ခန်းစာနှင့် hosted-agent အမည်တို့နှင့် ချိတ်ဆက်ပြသသည့် index README လည်း ပါဝင်သည်။ Lesson 16 တွင် “Smoke Test များဖြင့် Deploy လုပ်ထားသော Agent ကို အတည်ပြုခြင်း” အပိုင်းကို ထည့်သွင်းထားပြီး Lesson 01/04/နှင့် 05 တွင် ရွေးချယ်နိုင်သော smoke-test ရည်ညွှန်းချက်ကို ထည့်သွင်းထားသည်။
- **သင်ယူသူများအတွက် ကျွမ်းကျင်မှုများ.** အောက်တွင် Agent Skills အသစ်များ `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (တို့က Lesson 16 နှင့် 17 လမ်းညွှန်ချက်များကို package အဖြစ် စုစည်းပေးထားသည်)နှင့် [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (က notebook နမူနာများကို တိုက်ရိုက် Microsoft Foundry နှင့် မည်သို့ အတည်ပြုစစ်ဆေးရမည်ကို ဖော်ပြသည် / Azure OpenAI စနစ်ထည့်သွင်းမှု).
- **Notebook အတည်ပြုစစ်ဆေးရေး runner.** အသစ် [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) သည် Python notebook တစ်ခုချင်းစီကို headless ပုံစံဖြင့် လုပ်ဆောင်သည် `nbconvert` နှင့် PASS/FAIL ဇယားကို ထုတ်ပြသည် (အပြင် `results.json`)ပါဝင်သည်။ repository ၏ root နှင့် Python ကို အလိုအလျောက် ရှာဖွေသတ်မှတ်ပြီး သင်တန်းနှင့်မသက်ဆိုင်သော notebook များကို ဖယ်ထုတ်သည် (`.venv`, `site-packages`, `translations`၊ skill template ပိုင်ဆိုင်မှုများ) နှင့် `.NET` ကို ပုံမှန်အားဖြင့် ဖယ်ထုတ်ကာ `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`နှင့် `-Python`.
- **သင်တန်းလမ်းညွှန်ချက်.** Lesson 11–15 အတွက် ယခင်/နှင့် နောက်သင်ခန်းစာသို့ သွားရန် လင့်ခ်များကို ထည့်သွင်းထားသည် (မပါဝင်ခဲ့သော) ထို့ကြောင့် သင်တန်းတစ်ခုလုံးကို နှစ်ဘက်စလုံးမှ 00 → 18 အစဉ်အတိုင်း ဆက်သွားနိုင်သည်။
- **ပုံငယ်အသစ်များ.** Lesson 16 နှင့် 17 အတွက် သင်ခန်းစာပုံငယ်များနှင့် repository ၏ လူမှုကွန်ရက်ပုံကို ပြန်လည်ပြင်ဆင်ထားသည် [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (ယခုအခါ သင်ခန်းစာအသစ်နှစ်ခုနှင့် `aka.ms/ai-agents-beginners` URL ကို ကြော်ငြာဖော်ပြထားသည်).
- **Dependencies** ([requirements.txt](../../requirements.txt)): ထည့်သွင်းထားသည် `foundry-local-sdk` နှင့် `chromadb` Lesson 17 အတွက်။

### ပြောင်းလဲထားသည်

- **ပင်မ [README.md](./README.md)** ရှိ သင်ခန်းစာဇယားတွင် Lesson 16 နှင့် 17 တို့၏ အကြောင်းအရာများသို့ လင့်ခ်ချိတ်ထားသည် (ယခင်က “မကြာမီလာမည်” ဟု ဖော်ပြထားသည်); repository ပုံကို `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: တွင် သင်ခန်းစာတစ်ခုချင်းစီအလိုက် လမ်းညွှန်နှင့် သင်ယူမှုလမ်းကြောင်းများ၌ Lesson 16 နှင့် 17 ကို ထည့်သွင်းထားပြီး “Deploy လုပ်ထားသော Agent များကို Smoke Test များဖြင့် အတည်ပြုခြင်း” အပိုင်းကိုလည်း ထည့်သွင်းထားသည်။
- **[AGENTS.md](./AGENTS.md)**: တွင် သင်ခန်းစာအရေအတွက်ကို အပ်ဒိတ်လုပ်ထားပြီး/ဖော်ပြချက် (00–18)၊ smoke-test အတည်ပြုစစ်ဆေးမှုအပိုင်းနှင့် Lesson 16/17 အတွက် နမူနာအမည်ပေးပုံ ဥပမာများကို ထည့်သွင်းထားသည်။
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "ယခင်သင်ခန်းစာ” သည် ယခု Lesson 17 သို့ ညွှန်ပြထားသည် (ယခင်က Lesson 15 ဖြစ်သည်)၊ သင်ခန်းစာအစဉ်ကို အဆုံးထိ ဆက်စပ်ပေးထားသည်။
- **မပံ့ပိုးတော့မည့် မော်ဒယ်များမဟုတ်သော မော်ဒယ်များအတွက် ရည်ညွှန်းချက်များကို စံသတ်မှတ်ခဲ့သည်.** အားလုံးကို အစားထိုးခဲ့သည် `gpt-4o` / `gpt-4o-mini` သင်ရိုးတစ်လျှောက်ရှိ ရည်ညွှန်းချက်များ (စာရွက်စာတမ်းများ၊ `.env.example`၊ Python/.NET notebooks နှင့် နမူနာများ) ဖြင့် `gpt-4.1-mini` — `gpt-4o` (ဗားရှင်းအားလုံး) ကို 2026 ခုနှစ်တွင် ရပ်ဆိုင်းတော့မည်ဖြစ်သည်။ Lesson 16 ၏ မော်ဒယ်လမ်းကြောင်းရွေးချယ်မှု နမူနာတွင် အသေးစားနှင့်/အကြီးစား ကွာခြားချက်ကို `gpt-4.1-mini` (အသေးစား) နှင့် `gpt-4.1` (အကြီးစား)တို့ကို ဆက်လက်အသုံးပြုထားသည်။ Python notebooks များသည် ယခုအခါ မော်ဒယ်အမည်ကို ကုဒ်ထဲတွင် တိုက်ရိုက်သတ်မှတ်မည့်အစား ပတ်ဝန်းကျင်ကိန်းရှင်များမှ မော်ဒယ်ကို ရွေးချယ်သည် (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) ။

### မှတ်စုများနှင့် သိရှိထားသော ကန့်သတ်ချက်များ

- **ခွင့်ပြုချက် စမ်းသပ်စစ်ဆေးခြင်း.** Azure OIDC လျှို့ဝှက်ချက်များကို စီစဉ်သတ်မှတ်ပါ (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) နှင့် workload identity ကို သတ်မှတ်ပေးပါ **Foundry Agent Consumer** စမ်းသပ်မည့် agent တစ်ခုစီတွင်၊ သို့မဟုတ် agent အများအပြားကို စမ်းသပ်သည့်အခါ project အဆင့်တွင် သတ်မှတ်ပါ။ Workflow identity သည် developer ၏ **Foundry User** အခန်းကဏ္ဍ မလိုအပ်ပါ။ ကြည့်ရန် [စမ်းသပ်မှုများ/README.md](./tests/README.md).
- **Lesson 17 ကို စက်တွင်းတွင်သာ အသုံးပြုနိုင်သည်.** ၎င်းတွင် Foundry Responses endpoint မရှိသဖြင့် smoke-test လုပ်ဆောင်ချက်နှင့် မသက်ဆိုင်ပါ။ သင့် workstation ပေါ်တွင် notebook ကို ဖွင့်ခြင်းဖြင့် စစ်ဆေးပါ။

## [Released] — 2026-07-06

ဤထုတ်ဝေမှုသည် သင်ရိုးကို **Azure OpenAI Responses API**, သို့ ပြောင်းရွှေ့ပြီး ထုတ်ကုန်အမည်များကို **Microsoft Foundry** နှင့် **Microsoft Agent Framework (MAF)**, တို့အဖြစ် စံသတ်မှတ်ကာ GitHub Models ကို ရပ်ဆိုင်း၊ SDK ဗားရှင်းများကို အပ်ဒိတ်လုပ်ပြီး စက်တွင်းမော်ဒယ်များနှင့် Foundry ပေါ်တွင် အခြား framework များကို လက်ခံအသုံးပြုခြင်းဆိုင်ရာ အကြောင်းအရာအသစ်များကို ထည့်သွင်းထားသည်။

### ထည့်သွင်းထားသည်

- **ရွှေ့ပြောင်းခြင်းဆိုင်ရာ ကျွမ်းကျင်မှု** ကို ထည့်သွင်းထားသည် — [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (ကို [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) အောက်တွင် `.agents/skills/`၎င်း၏ ကိုးကားချက်များနှင့် scanner script အပါအဝင်။
- **Foundry Local (မော်ဒယ်များကို စက်ပေါ်တွင် လုပ်ဆောင်ခြင်း)** — [00-course-setup/README.md](./00-course-setup/README.md) တွင် ထည့်သွင်းတပ်ဆင်ပုံ၊ (`winget` / `brew`), `foundry model run`၊ `foundry-local-sdk`နှင့် ချိတ်ဆက်အသုံးပြုပုံတို့ကို ဖော်ပြထားသည့် “အစားထိုး Provider: Foundry Local” အပိုင်းအသစ် `FoundryLocalManager` Microsoft Agent Framework နှင့် `OpenAIChatClient`.
- **LangChain ကို လက်ခံအသုံးပြုခြင်း / Microsoft Foundry ပေါ်ရှိ LangGraph agent များ** — အပိုင်းအသစ်ကို [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) တွင် ထည့်သွင်းထားပြီး၊ လုပ်ဆောင်နိုင်သော နမူနာတစ်ခု [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) ကို `langchain-azure-ai[hosting]` နှင့် `ResponsesHostServer` (protocol `/responses` တို့ကို အသုံးပြု၍)အခြေခံထားသည် [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — [15-browser-use/README.md](./15-browser-use/README.md) တွင် Opal ကို လုပ်ငန်းသုံး ကွန်ပျူတာအသုံးပြု agent အဖြစ် သတ်မှတ်ပြီး သင်ရိုး၏ သဘောတရားများနှင့် ချိတ်ဆက်ဖော်ပြထားသည့် “လက်တွေ့ကမ္ဘာ ဥပမာ: Microsoft Project Opal” အပိုင်းအသစ် (လူပါဝင်စစ်ဆေးသည့် လုပ်ငန်းစဉ်၊ ယုံကြည်မှု/လုံခြုံရေး၊ အစီအစဉ်ချခြင်း၊ Skills).
- **ဒုတိယ Lesson 02 Python နမူနာ** — ထည့်သွင်းထားသည် [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (“ပြောင်းလဲထားသည်” ကို ကြည့်ပါ — ယခင် Semantic Kernel notebook မှ ရွှေ့ပြောင်းထားသည်) ထို့အပြင် သင်ခန်းစာ README တွင် လင့်ခ်ထည့်ထားသည်။
- **မော်ဒယ်များနှင့် Provider များ** အပိုင်းကို ထည့်သွင်းထားသည် [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### ပြောင်းလဲထားသည်

- **Chat Completions → Responses API (Python).** မော်ဒယ်ကို တိုက်ရိုက်ခေါ်ဆိုသည့် နမူနာများကို Chat Completions မှ Responses API သို့ ပြောင်းရွှေ့ထားသည် (`client.responses.create(input=..., store=False)`, `resp.output_text`)ကို အသုံးပြု၍ `OpenAI` တည်ငြိမ်သော Azure OpenAI `/openai/v1/` endpoint (မပါဘဲ `api_version`)ဖြစ်သည်။ သက်ရောက်မှုရှိသော နမူနာများမှာ-
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — function ခေါ်ဆိုမှု လုပ်ငန်းစဉ်အပြည့်အစုံ (tool schema ကို Responses ပုံစံသို့ ပြောင်းလဲထားပြီး၊ tool ရလဒ်များကို `function_call_output`, `max_output_tokens`အဖြစ် ပြန်ပေးသည် စသည်တို့။).
- **GitHub Models → Azure OpenAI.** GitHub Models ကို ရပ်ဆိုင်းတော့မည် (ဖြစ်ပြီး **2026 ခုနှစ် ဇူလိုင်လတွင်**) ရပ်ဆိုင်းတော့မည်ဖြစ်ကာ Responses API ကို မပံ့ပိုးပါ။ GitHub Models ကို အသုံးပြုသည့် ကုဒ်လမ်းကြောင်းအားလုံးကို Azure OpenAI သို့ ပြောင်းလဲထားသည် / Python နှင့် .NET နမူနာများတွင် Microsoft Foundry ကို အသုံးပြုထားသည်-
  - Python: Lesson 08 workflow notebooks (`01`–`03`)၊ Lesson 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + တွဲဖက်ပါရှိသော `.md` စာရွက်စာတမ်းများနှင့် Lesson 08 dotNET workflow notebooks/`.md` (`01`–`03`) ယခု အသုံးပြုသည် `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` နှင့် `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** ယခင် `02-semantic-kernel.ipynb` ကို Azure OpenAI နှင့် Microsoft Agent Framework ကို အသုံးပြုရန် ပြန်လည်ရေးသားထားသည် (Responses API) ဟု အမည်ပြောင်းထားသည် `02-python-agent-framework-azure-openai.ipynb`.
- **စံသတ်မှတ်အသုံးပြုခြင်း `FoundryChatClient` + `as_agent`.** ကို ရည်ညွှန်းထားသော README နှင့် notebook ကုဒ်များ `AzureAIProjectAgentProvider` ကို Lesson 01 နှင့် framework ၏ ကိုယ်ပိုင်နမူနာများတွင် အသုံးပြုသည့် စံပုံစံအတိုင်း စံသတ်မှတ်ထားသည်- `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` နှင့် `provider.as_agent(...)`။ Lesson 02–14 ၏ README နှင့် notebook များတစ်လျှောက် အပ်ဒိတ်လုပ်ထားသည် (ဥပမာ၊ Lesson 13 memory၊ Lesson 14 notebook အားလုံး၊ `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **ထုတ်ကုန်အမည်များ.** အင်္ဂလိပ်အကြောင်းအရာတစ်လျှောက် အမည်များကို ပြောင်းလဲထားသည်-
  - “Azure AI Foundry” / “Azure AI Studio” → **Microsoft Foundry**
  - “Azure AI Agent Service” → **Microsoft Foundry Agent Service**
  - (မပြောင်းလဲပါ- “Azure OpenAI”, “Azure AI Search”, “Azure AI Inference” နှင့် ပတ်ဝန်းကျင်ကိန်းရှင်အမည်များ။)
- **မှီခိုမှုများ** ([requirements.txt](../../requirements.txt)):
  - ဗားရှင်းကို သတ်မှတ်ထားသည် `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - ဗားရှင်းကို သတ်မှတ်ထားသည် `openai>=1.108.1` (Responses API အတွက် အနည်းဆုံးလိုအပ်သော).
  - ဖယ်ရှားထားသည် `azure-ai-inference` (ရွှေ့ပြောင်းထားသော GitHub Models နမူနာများတွင်သာ အသုံးပြုခဲ့သည်).
- **ပတ်ဝန်းကျင်ဖွဲ့စည်းပုံ** ([.env.example](../../.env.example)): GitHub Models ကိန်းရှင်များကို ဖယ်ရှားထားသည် (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); ထည့်သွင်းထားသည် `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`နှင့် ရွေးချယ်နိုင်သော `AZURE_OPENAI_API_KEY`; Microsoft Foundry အမည်သတ်မှတ်ချက်သို့ အပ်ဒိတ်လုပ်ထားသည်။
- **စာရွက်စာတမ်းများ** — အပ်ဒိတ်လုပ်ထားသည် [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)နှင့် [STUDY_GUIDE.md](./STUDY_GUIDE.md) အထက်ပါအချက်များအတွက် (စနစ်ထည့်သွင်းမှုဆိုင်ရာ ပတ်ဝန်းကျင်ကိန်းရှင်များ၊ အတည်ပြုစစ်ဆေးမှု snippet၊ provider လမ်းညွှန်ချက်၊ အမည်သတ်မှတ်ချက်များ).

### ဖယ်ရှားထားသည်

- စနစ်ထည့်သွင်းမှုစာရွက်စာတမ်းများမှ GitHub Models စတင်အသုံးပြုမှုအဆင့်များနှင့် ပတ်ဝန်းကျင်ကိန်းရှင်များ (Azure OpenAI ဖြင့် အစားထိုးထားသည် / Microsoft Foundry).

### လုံခြုံရေး / ကိုယ်ရေးလုံခြုံမှု (အများပြည်သူမျှဝေမှုအတွက် ရှင်းလင်းခြင်း)

- အမှန်တကယ်အသုံးပြုခဲ့သော **Azure subscription ID**, resource-group / resource အမည်များနှင့် Bing connection ID အပြင် developer ၏ **စက်တွင်းဖိုင်လမ်းကြောင်းများနှင့် အသုံးပြုသူအမည်များ**, အောက်ပါတို့တွင်-
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- ခြေရာခံထားသော အင်္ဂလိပ်အကြောင်းအရာများတွင် API key၊ token၊ subscription ID သို့မဟုတ် ကိုယ်ရေးလမ်းကြောင်းများ မကျန်ရှိကြောင်း အတည်ပြုခဲ့သည် (ကျန်ရှိနေသော `GITHUB_TOKEN` ကိုးကားချက်များမှာ workflow များရှိ GitHub Actions token နှင့် Lesson 11 စနစ်ထည့်သွင်းမှုရှိ GitHub MCP server PAT တို့ဖြစ်သည် — နှစ်ခုစလုံးသည် တရားဝင်အသုံးပြုမှုများဖြစ်ပြီး GitHub Models နှင့် မသက်ဆိုင်ပါ).

### မှတ်စုများနှင့် သိရှိထားသော ကန့်သတ်ချက်များ

- **မလုပ်ဆောင်ရသေး/မတည်ဆောက်ရသေး.** ဤပညာရေးဆိုင်ရာ နမူနာများကို API/အမည်သတ်မှတ်မှု မှန်ကန်စေရန် အပ်ဒိတ်လုပ်ထားသော်လည်း တိုက်ရိုက် Azure resource များနှင့် မစမ်းသပ်ရသေးသကဲ့သို့ ဤပတ်ဝန်းကျင်တွင် .NET နမူနာများကိုလည်း မတည်ဆောက်ရသေးပါ။ သင့်ကိုယ်ပိုင် Microsoft Foundry / Azure OpenAI deployment နှင့် စမ်းသပ်အတည်ပြုပါ။
- **မော်ဒယ် deployment သည် Responses API ကို ပံ့ပိုးရမည်.** ကဲ့သို့သော deployment ကို အသုံးပြုပါ `gpt-4.1-mini`, `gpt-4.1`၊ သို့မဟုတ် `gpt-5.x` မော်ဒယ်ကို အသုံးပြုပါ။ မော်ဒယ်အဟောင်းများသည် Responses ၏ အဓိကလုပ်ဆောင်ချက်များကို ပံ့ပိုးသော်လည်း လုပ်ဆောင်ချက်အားလုံးကို မပံ့ပိုးပါ။
- **Agent-framework ဗားရှင်း.** နမူနာများသည် နောက်ဆုံးထွက် MAF (`>=1.10.0`)ကို အသုံးပြုထားသည်။ Agent ဖန်တီးရန် စံခေါ်ဆိုမှုမှာ `client.as_agent(...)`ဖြစ်သည်။ API များကို framework ၏ ထုတ်ဝေထားသော စာရွက်စာတမ်းများနှင့် ထည့်သွင်းထားသော build တစ်ခုဖြင့် စစ်ဆေးအတည်ပြုထားသည်။ အခြားဗားရှင်းတစ်ခုကို သတ်မှတ်အသုံးပြုပါက method ရရှိနိုင်မှုကို အတည်ပြုပါ (`as_agent` နှင့် နှိုင်းယှဉ်၍ `create_agent`).
- **Lesson 08 workflow notebook 04** ရည်ရွယ်ချက်ရှိရှိ ဆက်လက်အသုံးပြုထားသည် `AzureAIAgentClient` (မှ `agent-framework-azure-ai`) အကြောင်းမှာ ၎င်းသည် Microsoft Foundry Agent Service ၏ hosted tools များကို အသုံးပြုသောကြောင့်ဖြစ်သည် (Bing grounding၊ code interpreter); ၎င်းသည် Responses ကို အခြေခံထားပြီးဖြစ်သည်။
- **..NET ၏ မူလ deployment.** Lesson 08 dotNET workflow နမူနာနှစ်ခုတွင် ယခင်က မော်ဒယ်တစ်ခုကို သီးသန့်သတ်မှတ်ထားသော်လည်း ယခုအခါ မူလအဖြစ် `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`)ကို အသုံးပြုသည်။ နမူနာတစ်ခုသည် multimodal/vision input ကို အသုံးပြုပါက `AZURE_OPENAI_DEPLOYMENT` ကို သင့်လျော်သော မော်ဒယ်တစ်ခုအဖြစ် သတ်မှတ်ပါ။
- **Foundry Local** သည် OpenAI နှင့် ကိုက်ညီသော **Chat Completions** endpoint ကို ပံ့ပိုးပြီး စက်တွင်းဖွံ့ဖြိုးတိုးတက်ရေးအတွက် ရည်ရွယ်ထားသည်။ Azure OpenAI / Microsoft Foundry ကို အသုံးပြု၍ Responses API ၏ လုပ်ဆောင်ချက်အစုံအလင်ကို ရယူပါ။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->