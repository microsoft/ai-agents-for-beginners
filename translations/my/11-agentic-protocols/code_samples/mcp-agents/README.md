# MCP ဖြင့် Agent-to-Agent ဆက်သွယ်ရေးစနစ်များ တည်ဆောက်ခြင်း

> ဤဥပမာသည် Streamable HTTP၊ တိုးတက်မှုအခြေအနေ အပ်ဒိတ်များ၊ လူသားထံမှ အချက်အလက်တောင်းခံခြင်းနှင့် memory ထဲတွင်သာ သိမ်းဆည်းသော event store ကို သရုပ်ပြရန် MCP Python SDK 2.3.0 ကို အသုံးပြုထားသည်။ လုပ်ငန်းစဉ် ပြန်လည်စတင်ပြီးနောက် client session များကို မသိမ်းဆည်းထားပါ။ Server က စတင်သော sampling ကို အသုံးမပြုထားပါ။ Server က model မှ ထုတ်လုပ်ထားသော အကြောင်းအရာ လိုအပ်သည့်အခါ model provider ကို တိုက်ရိုက်ချိတ်ဆက်ပါ။

MCP သည် host များက tool များနှင့် data များသို့ ချိတ်ဆက်ရန် စံနည်းလမ်းတစ်ခုကို ပံ့ပိုးပေးသည်။ ဤနမူနာသည် Streamable HTTP၊ တိုးတက်မှု အသိပေးချက်များနှင့် လူသားထံမှ အချက်အလက်တောင်းခံခြင်းအတွက် လက်ရှိ SDK ပုံစံများကို အဓိကထားသည်။ လက်ရှိ Agent Framework ပေါင်းစည်းအသုံးပြုမှု လမ်းညွှန်ချက်များအတွက် [MCP SDK 2.x ရွှေ့ပြောင်းအသုံးပြုမှု လမ်းညွှန်](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x) ကို ကြည့်ပါ။

သီးခြား client သည် protocol အဆင့်ရှိ တိုးတက်မှုနှင့် လူသားထံမှ အချက်အလက်တောင်းခံမှု callback များကို တိုက်ရိုက်သရုပ်ပြရန် `ClientSession` ကို အသုံးပြုထားသည်။ ဤနည်းလမ်းသည် Agent Framework MCP tool တစ်ခုထဲသို့ အဆင့်နိမ့် session တစ်ခု ထည့်သွင်းခြင်းနှင့် သီးခြားဖြစ်သည်။ Framework က စီမံသည့် MCP tool များအတွက် ရွှေ့ပြောင်းအသုံးပြုမှု လမ်းညွှန်တွင် ဖော်ပြထားသော အဆင့်မြင့် `mcp.Client` lifecycle ကို အသုံးပြုပါ။

## Agent/Tool အယူအဆမှား

Agent ပုံစံအပြုအမူများ (အချိန်ကြာမြင့်စွာ လုပ်ဆောင်ခြင်း၊ လုပ်ဆောင်နေစဉ် အလယ်တွင် အပိုအချက်အလက် လိုအပ်နိုင်ခြင်း စသည်) ပါဝင်သော tool များကို developer များ ပိုမိုစူးစမ်းလာသည်နှင့်အမျှ၊ MCP tool primitive ၏ အစောပိုင်းဥပမာများသည် ရိုးရှင်းသော တောင်းဆိုမှု-တုံ့ပြန်မှုပုံစံများကိုသာ အဓိကထားခဲ့သောကြောင့် MCP သည် မသင့်လျော်ဟု ယူဆခြင်းမှာ အများတွေ့ရသော အယူအဆမှားတစ်ခုဖြစ်သည်။

Host နှင့် server က သက်ဆိုင်ရာ protocol အင်္ဂါရပ်များကို အကောင်အထည်ဖော်ပါက MCP tool များသည် အချိန်ကြာမြင့်စွာ လုပ်ဆောင်ရသော agent အပြုအမူများကို ပံ့ပိုးနိုင်သည်-

- **Streaming နှင့် တစ်စိတ်တစ်ပိုင်းရလဒ်များ**: လုပ်ဆောင်နေစဉ် အချိန်နှင့်တပြေးညီ တိုးတက်မှု အပ်ဒိတ်များ
- **Event ပြန်လည်ဖွင့်ခြင်း**: ပံ့ပိုးထားသော ပြန်လည်ချိတ်ဆက်မှု လုပ်ငန်းစဉ်များအတွက် server က event store ကို ပံ့ပိုးနိုင်သည်။ ဤနမူနာရှိ store သည် memory ထဲတွင်သာရှိပြီး တာရှည်သိမ်းဆည်းမထားပါ။
- **တာရှည်ခံမှု**: တာရှည်ခံသိုလှောင်မှုကို အသုံးပြုထားပါက အမြဲတမ်းသိမ်းဆည်းသော resource များသည် server ပြန်လည်စတင်ပြီးနောက်တွင်လည်း task အခြေအနေကို ထိန်းသိမ်းထားနိုင်သည်။
- **အလှည့်များစွာ ဆက်သွယ်မှု**: Elicitation သည် server က လူသားထံမှ အချက်အလက်တောင်းခံနိုင်စေသည်။ Model မှ ထုတ်လုပ်သော အကြောင်းအရာအတွက် server က စတင်သည့် sampling ပေါင်းစည်းမှုအသစ်များအစား provider ကို တိုက်ရိုက်ခေါ်ဆိုပါ။

ဤအင်္ဂါရပ်များကို ပေါင်းစပ်၍ MCP protocol ပေါ်တွင် အားလုံးတင်ထားသော ရှုပ်ထွေးသည့် agent ပုံစံနှင့် multi-agent အပလီကေးရှင်းများကို ဖန်တီးနိုင်သည်။

ကိုးကားရန်အတွက် agent ဟုခေါ်ရာတွင် MCP server ပေါ်တွင် ရရှိနိုင်သော "tool" တစ်ခုကို ဆိုလိုသည်။ ၎င်းသည် MCP server နှင့် session တစ်ခုတည်ဆောက်ပြီး agent ကို ခေါ်ဆိုနိုင်သည့် MCP client ကို အကောင်အထည်ဖော်ထားသော host အပလီကေးရှင်းတစ်ခု ရှိကြောင်း ဆိုလိုသည်။

## MCP Tool တစ်ခုကို "Agent ပုံစံ" ဖြစ်စေသည့်အရာ

အကောင်အထည်ဖော်ပုံကို မစတင်မီ အချိန်ကြာမြင့်စွာ လုပ်ဆောင်ရသော agent များကို ပံ့ပိုးရန် လိုအပ်သည့် အခြေခံအဆောက်အအုံ စွမ်းရည်များကို သတ်မှတ်ကြည့်ကြပါစို့။

> ရှုပ်ထွေးသော အလုပ်များကို ကိုင်တွယ်နိုင်ပြီး အချိန်နှင့်တပြေးညီ တုံ့ပြန်ချက်အပေါ် အခြေခံ၍ အပြန်အလှန်ဆက်သွယ်မှု သို့မဟုတ် ပြင်ဆင်မှုများစွာ လိုအပ်နိုင်သည့်အလုပ်များကို အချိန်ကြာမြင့်စွာ ကိုယ်ပိုင်အုပ်ချုပ်ခွင့်ဖြင့် လုပ်ဆောင်နိုင်သော အရာတစ်ခုကို agent ဟု သတ်မှတ်ပါမည်။

### 1. Streaming နှင့် တစ်စိတ်တစ်ပိုင်းရလဒ်များ

ရိုးရာ တောင်းဆိုမှု-တုံ့ပြန်မှုပုံစံများသည် အချိန်ကြာမြင့်စွာ လုပ်ဆောင်ရသော task များအတွက် အလုပ်မဖြစ်ပါ။ Agent များသည် အောက်ပါတို့ကို ပံ့ပိုးရန် လိုအပ်သည်-

- အချိန်နှင့်တပြေးညီ တိုးတက်မှု အပ်ဒိတ်များ
- ကြားဖြတ်ရလဒ်များ

**MCP ပံ့ပိုးမှု**: Resource အပ်ဒိတ် အသိပေးချက်များသည် တစ်စိတ်တစ်ပိုင်းရလဒ်များကို streaming ဖြင့် ပေးပို့နိုင်စေသည်။ သို့သော် JSON-RPC ၏ 1:1 တောင်းဆိုမှု/တုံ့ပြန်မှုပုံစံနှင့် ပဋိပက္ခမဖြစ်စေရန် သေချာစွာ ဒီဇိုင်းဆွဲရန် လိုအပ်သည်။

| အင်္ဂါရပ်                    | အသုံးပြုပုံ                                                                                                                                                                       | MCP ပံ့ပိုးမှု                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| အချိန်နှင့်တပြေးညီ တိုးတက်မှု အပ်ဒိတ်များ | အသုံးပြုသူက codebase ပြောင်းရွှေ့ခြင်း task တစ်ခု တောင်းဆိုသည်။ Agent က တိုးတက်မှုကို streaming ဖြင့် ပြသည်- "10% - dependency များကို ခွဲခြမ်းစိတ်ဖြာနေသည်... 25% - TypeScript ဖိုင်များကို ပြောင်းလဲနေသည်... 50% - import များကို အပ်ဒိတ်လုပ်နေသည်..." | ✅ တိုးတက်မှု အသိပေးချက်များ                                                                  |
| တစ်စိတ်တစ်ပိုင်းရလဒ်များ            | "စာအုပ်တစ်အုပ် ဖန်တီးရန်" task သည် ဥပမာအားဖြင့် 1) ဇာတ်လမ်းအကျဉ်း၊ 2) အခန်းစာရင်း၊ 3) ပြီးစီးသည့် အခန်းတစ်ခန်းစီ စသည့် တစ်စိတ်တစ်ပိုင်းရလဒ်များကို streaming ဖြင့် ပေးပို့သည်။ Host သည် မည်သည့်အဆင့်တွင်မဆို စစ်ဆေးခြင်း၊ ပယ်ဖျက်ခြင်း သို့မဟုတ် လမ်းကြောင်းပြောင်းခြင်း ပြုလုပ်နိုင်သည်။ | ✅ တစ်စိတ်တစ်ပိုင်းရလဒ်များ ပါဝင်စေရန် အသိပေးချက်များကို "တိုးချဲ့" နိုင်သည်။ PR 383, 776 ရှိ အဆိုပြုချက်များကို ကြည့်ပါ |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>ပုံ 1:</strong> ဤပုံတွင် MCP agent တစ်ခုက အချိန်ကြာမြင့်စွာ လုပ်ဆောင်ရသော task တစ်ခုအတွင်း အချိန်နှင့်တပြေးညီ တိုးတက်မှု အပ်ဒိတ်များနှင့် တစ်စိတ်တစ်ပိုင်းရလဒ်များကို host အပလီကေးရှင်းသို့ streaming ဖြင့် ပေးပို့ပုံကို ပြထားပြီး၊ အသုံးပြုသူအနေဖြင့် လုပ်ဆောင်မှုကို အချိန်နှင့်တပြေးညီ စောင့်ကြည့်နိုင်စေသည်။
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Host App<br/>(MCP Client)
    participant Server as MCP Server<br/>(Agent Tool)

    User->>Host: Start long task
    Host->>Server: Call agent_tool()

    loop Progress Updates
        Server-->>Host: Progress + partial results
        Host-->>User: Stream updates
    end

    Server-->>Host: ✅ Final result
    Host-->>User: Complete
```

### 2. ပြန်လည်စတင်လုပ်ဆောင်နိုင်မှု

Agent များသည် ကွန်ရက်ပြတ်တောက်မှုများကို သင့်တင့်စွာ ကိုင်တွယ်နိုင်ရမည်-

- (client) ချိတ်ဆက်မှု ပြတ်တောက်ပြီးနောက် ပြန်လည်ချိတ်ဆက်ခြင်း
- ရပ်တန့်ခဲ့သည့်နေရာမှ ဆက်လက်လုပ်ဆောင်ခြင်း (မက်ဆေ့ချ် ပြန်လည်ပို့ဆောင်ခြင်း)

**MCP ပံ့ပိုးမှု**: Server က event store တစ်ခုကို ပံ့ပိုးထားပါက Streamable HTTP သည် သိမ်းဆည်းထားသော event များကို ပြန်လည်ဖွင့်ပေးနိုင်သည်။ ဤ repository ရှိ `SimpleEventStore` သည် memory ထဲတွင်သာရှိသဖြင့် server ရပ်သွားသည့်အခါ ၎င်း၏အကြောင်းအရာများ ပျောက်ဆုံးသွားသည်။ ဤနေရာရှိ SDK 2.x client ဥပမာများသည် လက်ရှိချိတ်ဆက်မှုများကို ကိုင်တွယ်ပြသသော်လည်း client session ID များကို သိမ်းဆည်းခြင်း သို့မဟုတ် ပြန်လည်စတင်ပြီးနောက် client လုပ်ငန်းစဉ်ကို ပြန်လည်လုပ်ဆောင်ခြင်း မပြုပါ။

| အင်္ဂါရပ်      | အသုံးပြုပုံ                                                                                                                                                   | MCP ပံ့ပိုးမှု                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Event ပြန်ဖွင့်ခြင်း | Server အလုပ်လုပ်နေဆဲအချိန်တွင် client က ပြန်လည်ချိတ်ဆက်ပြီး သိမ်းဆည်းထားသော event ID တစ်ခုနောက်ပိုင်းရှိ event များကို တောင်းဆိုသည်။ | ✅ Event store ကို ပြင်ဆင်ထားပါက Streamable HTTP သည် event များကို ပြန်ဖွင့်နိုင်သည်။ ဤနမူနာတွင် memory ထဲရှိ သိုလှောင်မှုကို အသုံးပြုထားသည်။ |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>ပုံ 2:</strong> ဤပုံတွင် server ဘက်မှ event ပြန်ဖွင့်သည့်ပုံစံကို ပြထားသည်။ နမူနာ၏ memory ထဲရှိ store သည် server ပြန်လည်စတင်သည့်အခါ မကျန်ရှိတော့ဘဲ၊ client သည်လည်း session အခြေအနေကို သိမ်းဆည်းမထားပါ။
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Host App<br/>(MCP Client)
    participant Server as MCP Server<br/>(Agent Tool)
    participant Store as Event Store

    User->>Host: Start task
    Host->>Server: Call tool [session: abc123]
    Server->>Store: Save events

    Note over Host,Server: 💥 Connection lost

    Host->>Server: Reconnect [session: abc123]
    Store-->>Server: Replay events
    Server-->>Host: Catch up + continue
    Host-->>User: ✅ Complete
```

### 3. တာရှည်ခံမှု

အချိန်ကြာမြင့်စွာ လုပ်ဆောင်ရသော agent များသည် အမြဲတမ်းသိမ်းဆည်းထားသော အခြေအနေ လိုအပ်သည်-

- ရလဒ်များသည် server ပြန်လည်စတင်ပြီးနောက်တွင်လည်း ကျန်ရှိနေခြင်း
- အခြေအနေကို out-of-band နည်းလမ်းဖြင့် ရယူနိုင်ခြင်း
- session များတစ်လျှောက် တိုးတက်မှုကို ခြေရာခံနိုင်ခြင်း

**MCP ပံ့ပိုးမှု**: MCP သည် ယခုအခါ tool ခေါ်ဆိုမှုများအတွက် Resource link return type ကို ပံ့ပိုးထားသည်။ ယနေ့ခေတ်တွင် အသုံးပြုနိုင်သောပုံစံတစ်ခုမှာ resource တစ်ခုဖန်တီးပြီး resource link ကို ချက်ချင်းပြန်ပေးသည့် tool တစ်ခုကို ဒီဇိုင်းဆွဲခြင်းဖြစ်သည်။ Tool သည် နောက်ကွယ်တွင် task ကို ဆက်လက်လုပ်ဆောင်ပြီး resource ကို အပ်ဒိတ်လုပ်နိုင်သည်။ ထို့နောက် client သည် တစ်စိတ်တစ်ပိုင်း သို့မဟုတ် အပြည့်အစုံရလဒ်များ ရယူရန် (server က ပေးသည့် resource အပ်ဒိတ်များအပေါ် မူတည်၍) ဤ resource ၏အခြေအနေကို စစ်ဆေးနိုင်သလို၊ အပ်ဒိတ် အသိပေးချက်များအတွက် resource ကို subscribe လုပ်နိုင်သည်။

ဤနေရာတွင် ကန့်သတ်ချက်တစ်ခုမှာ resource များကို စစ်ဆေးခြင်း သို့မဟုတ် အပ်ဒိတ်များအတွက် subscribe လုပ်ခြင်းသည် အတိုင်းအတာကြီးမားလာသည့်အခါ သက်ရောက်မှုရှိသော အရင်းအမြစ်များကို သုံးစွဲနိုင်ခြင်းဖြစ်သည်။ Server က client/host အပလီကေးရှင်းကို အပ်ဒိတ်များအကြောင်း အသိပေးရန် ခေါ်ဆိုနိုင်သည့် webhook များ သို့မဟုတ် trigger များ ထည့်သွင်းနိုင်ခြေကို စူးစမ်းလေ့လာသော အသိုင်းအဝိုင်း၏ အဆိုပြုချက်တစ်ခု (#992 အပါအဝင်) ရှိနေသည်။

| အင်္ဂါရပ်    | အသုံးပြုပုံ                                                                                                                                        | MCP ပံ့ပိုးမှု                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| တာရှည်ခံမှု | Data ပြောင်းရွှေ့မှု task တစ်ခုအတွင်း server ပျက်ကျသည်။ ရလဒ်များနှင့် တိုးတက်မှုသည် ပြန်လည်စတင်ပြီးနောက်တွင်လည်း ကျန်ရှိနေပြီး client သည် အခြေအနေကို စစ်ဆေးကာ အမြဲတမ်းသိမ်းဆည်းထားသော resource မှ ဆက်လက်လုပ်ဆောင်နိုင်သည်။ | ✅ အမြဲတမ်းသိမ်းဆည်းမှုနှင့် အခြေအနေ အသိပေးချက်များပါသော Resource link များ |

ယနေ့ခေတ်တွင် အသုံးများသောပုံစံတစ်ခုမှာ resource တစ်ခုဖန်တီးပြီး resource link ကို ချက်ချင်းပြန်ပေးသည့် tool တစ်ခုကို ဒီဇိုင်းဆွဲခြင်းဖြစ်သည်။ Tool သည် နောက်ကွယ်တွင် task ကို လုပ်ဆောင်နိုင်ပြီး တိုးတက်မှု အပ်ဒိတ်များအဖြစ် အသုံးဝင်သည့် သို့မဟုတ် တစ်စိတ်တစ်ပိုင်းရလဒ်များ ပါဝင်သည့် resource အသိပေးချက်များကို ထုတ်ပေးကာ လိုအပ်သလို resource အတွင်းရှိ အကြောင်းအရာကို အပ်ဒိတ်လုပ်နိုင်သည်။

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>ပုံ 3:</strong> MCP agent များသည် အမြဲတမ်းသိမ်းဆည်းထားသော resource များနှင့် အခြေအနေ အသိပေးချက်များကို အသုံးပြု၍ အချိန်ကြာမြင့်စွာ လုပ်ဆောင်ရသော task များကို server ပြန်လည်စတင်ပြီးနောက်တွင်လည်း ဆက်လက်ရှိစေပုံကို ဤပုံက သရုပ်ပြထားသည်။ ထို့ကြောင့် ပျက်ကွက်မှုများ ဖြစ်ပွားပြီးနောက်တွင်လည်း client များသည် တိုးတက်မှုကို စစ်ဆေးပြီး ရလဒ်များကို ရယူနိုင်သည်။
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Host App<br/>(MCP Client)
    participant Server as MCP Server<br/>(Agent Tool)
    participant DB as Persistent Storage

    User->>Host: Start task
    Host->>Server: Call tool
    Server->>DB: Create resource + updates
    Server-->>Host: 🔗 Resource link

    Note over Server: 💥 Server restart

    User->>Host: Check status
    Host->>Server: Get resource
    Server->>DB: Load state
    Server-->>Host: Current progress
    Server->>DB: Complete + notify
    Host-->>User: ✅ Complete
```

### 4. အလှည့်များစွာ ပါဝင်သော အပြန်အလှန်ဆက်သွယ်မှုများ

Agent များသည် လုပ်ဆောင်နေစဉ် အလယ်တွင် အပိုအချက်အလက် လိုအပ်လေ့ရှိသည်-

- လူသားထံမှ ရှင်းလင်းချက် သို့မဟုတ် အတည်ပြုချက်
- ရှုပ်ထွေးသော ဆုံးဖြတ်ချက်များအတွက် AI အကူအညီ
- ပါရာမီတာများကို အခြေအနေအလိုက် ပြင်ဆင်ခြင်း

**MCP ပံ့ပိုးမှု**: Elicitation သည် လူသားထံမှ အချက်အလက်ရယူခြင်းကို ပံ့ပိုးပေးသည်။ Agent Framework ရွှေ့ပြောင်းအသုံးပြုမှု လမ်းညွှန်တွင် server က စတင်သည့် sampling ပေါင်းစည်းမှုအသစ်များကို ရပ်ဆိုင်းရန် သတ်မှတ်ထားသည်။ AI မှ ထုတ်လုပ်သော အကြောင်းအရာ လိုအပ်ပါက server မှ model provider ကို တိုက်ရိုက်ခေါ်ဆိုပါ။

| အင်္ဂါရပ်                 | အသုံးပြုပုံ                                                                                                                                     | MCP ပံ့ပိုးမှု                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| အလှည့်များစွာ ပါဝင်သော အပြန်အလှန်ဆက်သွယ်မှုများ | ခရီးစဉ် booking agent တစ်ခုသည် booking လုပ်ငန်းစဉ်ကို မပြီးမြောက်မီ ဈေးနှုန်းကို အသုံးပြုသူထံ အတည်ပြုခိုင်းသည်။ | ✅ လူသားထံမှ အချက်အလက်ရယူရန် Elicitation |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>ပုံ 4:</strong> MCP server တစ်ခုသည် လုပ်ဆောင်နေစဉ် အလယ်တွင် လူသားထံမှ အချက်အလက်တောင်းခံနိုင်ပုံကို ဤပုံက ဖော်ပြထားသည်။ Model ခေါ်ဆိုမှုများသည် အပလီကေးရှင်း/provider ၏ တာဝန်အဖြစ် ဆက်လက်ရှိနေသည်။
</div>

```mermaid
sequenceDiagram
    participant User
    participant Host as Host App<br/>(MCP Client)
    participant Server as MCP Server<br/>(Agent Tool)

    User->>Host: Book flight
    Host->>Server: Call travel_agent

    Server->>Host: Elicitation: "Confirm $500?"
    Note over Host: Elicitation callback (if available)
    Host->>User: 💰 Confirm price?
    User->>Host: "Yes"
    Host->>Server: Confirmed

    Server->>Host: ✅ Flight booked
```

## MCP တွင် အချိန်ကြာမြင့်စွာ လုပ်ဆောင်ရသော Agent များကို အကောင်အထည်ဖော်ခြင်း - Code အကျဉ်းချုပ်

ဤနမူနာသည် Streamable HTTP နှင့်အတူ MCP Python SDK 2.3.0 ကို အသုံးပြုထားသည်။ ၎င်းသည် တိုးတက်မှု အသိပေးချက်များနှင့် elicitation ကို သရုပ်ပြထားပြီး၊ event ပြန်ဖွင့်ခြင်းကို ရှင်းပြရန် server တွင် memory ထဲရှိ event store ကိုလည်း ထည့်သွင်းထားသည်။ အပြန်အလှန်လုပ်ဆောင်နိုင်သော client သည် session ID များကို သိမ်းဆည်းခြင်း သို့မဟုတ် လုပ်ငန်းစဉ် ပြန်လည်စတင်ပြီးနောက် ပြန်လည်လုပ်ဆောင်ခြင်း မပြုပါ။

အထူးသဖြင့် အဓိက agent tool နှစ်ခုပါဝင်သော server တစ်ခုကို အကောင်အထည်ဖော်ထားသည်-

- **ခရီးသွား Agent** - Elicitation မှတစ်ဆင့် ဈေးနှုန်းအတည်ပြုမှု ပါဝင်သော ခရီးစဉ် booking ဝန်ဆောင်မှုတစ်ခုကို အတုယူပြသည်
- **သုတေသန Agent** - သုတေသနလုပ်ငန်းစဉ်တစ်ခုကို အတုယူပြပြီး ရင်းမြစ်များ သို့မဟုတ် model ကို မမေးမြန်းထားကြောင်း အစီရင်ခံသည်

Tool နှစ်ခုစလုံးသည် တိုးတက်မှု အပ်ဒိတ်များကို သရုပ်ပြသည်။ ခရီးသွား tool သည် elicitation မှတစ်ဆင့် လူသားထံမှ အတည်ပြုချက်ကိုလည်း တောင်းခံသည်။ သုတေသန tool သည် server က စတင်သည့် sampling ကို ရည်ရွယ်ချက်ရှိရှိ ရှောင်ရှားထားသည်။ ထုတ်လုပ်ရေး server များသည် ၎င်းတို့၏ model provider ကို တိုက်ရိုက်ခေါ်ဆိုသင့်သည်။

### အဓိက အကောင်အထည်ဖော်မှု အယူအဆများ

အောက်ပါအပိုင်းများတွင် စွမ်းရည်တစ်ခုစီအတွက် server ဘက်ရှိ agent အကောင်အထည်ဖော်မှုနှင့် client ဘက်ရှိ host ကိုင်တွယ်မှုကို ပြထားသည်-

#### Streaming နှင့် တိုးတက်မှု အပ်ဒိတ်များ - အချိန်နှင့်တပြေးညီ Task အခြေအနေ

Streaming သည် အချိန်ကြာမြင့်စွာ လုပ်ဆောင်ရသော task များအတွင်း အချိန်နှင့်တပြေးညီ တိုးတက်မှု အပ်ဒိတ်များကို agent များ ပေးနိုင်စေပြီး၊ အသုံးပြုသူများကို task အခြေအနေနှင့် ကြားဖြတ်ရလဒ်များအကြောင်း အသိပေးထားနိုင်သည်။

**Server အကောင်အထည်ဖော်မှု (agent က တိုးတက်မှု အသိပေးချက်များ ပေးပို့သည်):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**Client အကောင်အထည်ဖော်မှု (host က တိုးတက်မှု အပ်ဒိတ်များကို လက်ခံရယူသည်):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### Elicitation - အသုံးပြုသူထံမှ အချက်အလက်တောင်းခံခြင်း

Elicitation သည် လုပ်ဆောင်နေစဉ် အလယ်တွင် အသုံးပြုသူထံမှ အချက်အလက်တောင်းခံနိုင်စေသည်။ အချိန်ကြာမြင့်စွာ လုပ်ဆောင်ရသော task များအတွင်း အတည်ပြုချက်များ၊ ရှင်းလင်းချက်များ သို့မဟုတ် သဘောတူညီချက်များ ရယူရန် အရေးကြီးသည်။

**Server အကောင်အထည်ဖော်မှု (agent က အတည်ပြုချက် တောင်းခံသည်):**

```python
# From server/server.py - Travel agent requesting price confirmation
elicit_result = await ctx.elicit(
    message=f"Please confirm the estimated price of $1200 for your trip to {destination}",
    schema=PriceConfirmationSchema,
)

if elicit_result.action == "accept":
    # Continue with booking
    logger.info("User confirmed price: %s", elicit_result.data)
elif elicit_result.action == "decline":
    # Cancel the booking
    booking_cancelled = True
```

**Client အကောင်အထည်ဖော်မှု (host က elicitation callback ကို ပေးသည်):**

```python
# From client/client.py - Client handling elicitation requests
async def elicitation_callback(context, params):
    console.print(f"💬 Server is asking for confirmation:")
    console.print(f"   {params.message}")

    response = console.input("Do you accept? (y/n): ").strip().lower()

    if response in ['y', 'yes']:
        return types.ElicitResult(
            action="accept",
            content={"confirm": True, "notes": "Confirmed by user"}
        )
    else:
        return types.ElicitResult(action="decline")

# Register the callback when creating the session
async with ClientSession(
    read_stream, write_stream,
    elicitation_callback=elicitation_callback
) as session:
```

#### Model ခေါ်ဆိုမှုများ

ဤနမူနာရှိ သုတေသန tool သည် protocol သရုပ်ပြမှုတစ်ခုသာဖြစ်ပြီး AI သုတေသီ မဟုတ်ပါ။ ၎င်းသည် တိုးတက်မှုကို အတုယူပြပြီး ရင်းမြစ်များ သို့မဟုတ် model ကို မမေးမြန်းခဲ့ကြောင်း ရှင်းလင်းစွာ အစီရင်ခံသည်။ Server တစ်ခုတွင် model မှ ထုတ်လုပ်သော အကြောင်းအရာ လိုအပ်ပါက ပြင်ဆင်သတ်မှတ်ထားသော provider ကို တိုက်ရိုက်ခေါ်ဆိုပါ။ လက်ရှိ Agent Framework ရွှေ့ပြောင်းအသုံးပြုမှု လမ်းညွှန်တွင် server က စတင်သည့် MCP sampling ပေါင်းစည်းမှုအသစ်များကို ရပ်ဆိုင်းရန် သတ်မှတ်ထားသည်။

#### Event store ဖြင့် Event ပြန်ဖွင့်ခြင်း

သယ်ယူပို့ဆောင်ရေးစနစ်က သိမ်းဆည်းထားသော event များကို ပြန်ဖွင့်နိုင်ရန် server သည် `EventStore` ကို `MCPServer.streamable_http_app` ထံ ပေးပို့သည်။ `SimpleEventStore` သည် memory ထဲတွင်သာရှိပြီး server လုပ်ငန်းစဉ် သက်တမ်းတစ်လျှောက်သာ တည်ရှိသည်။ ဤနမူနာရှိ SDK 2.x client များသည် session ID များကို သိမ်းဆည်းခြင်း သို့မဟုတ် client လုပ်ငန်းစဉ် ပြန်လည်စတင်ပြီးနောက် ပြန်လည်လုပ်ဆောင်ခြင်း မပြုပါ။

**Event Store အကောင်အထည်ဖော်မှု (server က session အခြေအနေကို ထိန်းသိမ်းသည်):**

```python
# From server/event_store.py - Simple in-memory event store
class SimpleEventStore(EventStore):
    def __init__(self):
        self._events: list[tuple[StreamId, EventId, JSONRPCMessage]] = []
        self._event_id_counter = 0

    async def store_event(self, stream_id: StreamId, message: JSONRPCMessage) -> EventId:
        """Store an event and return its ID."""
        self._event_id_counter += 1
        event_id = str(self._event_id_counter)
        self._events.append((stream_id, event_id, message))
        return event_id

    async def replay_events_after(self, last_event_id: EventId, send_callback: EventCallback) -> StreamId | None:
        """Replay events after the specified ID for resumption."""
        start_index = None
        stream_id = None
        for index, (event_stream_id, event_id, _) in enumerate(self._events):
            if event_id == last_event_id:
                start_index = index + 1
                stream_id = event_stream_id
                break

        if start_index is None:
            return None

        # Replay only later events from the session's original stream.
        for event_stream_id, event_id, message in self._events[start_index:]:
            if event_stream_id != stream_id:
                continue
            await send_callback(EventMessage(message, event_id))

        return stream_id

# From server/server.py - Passing the event store to MCPServer
def create_server_app(event_store: EventStore | None = None) -> Starlette:
    server = ResumableServer()
    return server.streamable_http_app(
        event_store=event_store,
        json_response=False,
        transport_security=security_settings,
    )

# Usage: Initialize with event store
event_store = SimpleEventStore()
app = create_server_app(event_store)
```

လိုအပ်သော သယ်ယူပို့ဆောင်ရေးအခြေအနေကို ထိန်းသိမ်းထားပါက host အပလီကေးရှင်းသည် ပြန်လည်ချိတ်ဆက်ပြီး ပြန်ဖွင့်ပေးရန် တောင်းဆိုနိုင်သည်။ ဤနမူနာတွင် client ဘက်ရှိ အခြေအနေ သိမ်းဆည်းမှုကို ရည်ရွယ်ချက်ရှိရှိ အကောင်အထည်မဖော်ထားပါ။ ထုတ်လုပ်ရေးအပလီကေးရှင်းများသည် ရှေးဟောင်း token-file ပုံစံကို ကူးယူမည့်အစား လက်ရှိ SDK lifecycle နှင့် တာရှည်ခံသော task store ကို အသုံးပြုသင့်သည်။

### Code ဖွဲ့စည်းပုံ

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>ပုံ 5:</strong> MCP အခြေပြု agent စနစ်၏ ဗိသုကာပုံစံ
</div>

```mermaid
graph LR
    User([User]) -->|"Task"| Host["Host<br/>(MCP Client)"]
    Host -->|list tools| Server[MCP Server]
    Server -->|Exposes| AgentsTools[Agents as Tools]
    AgentsTools -->|Task| AgentA[Travel Agent]
    AgentsTools -->|Task| AgentB[Research Agent]

    Host -->|Monitors| StateUpdates[Progress & State Updates]
    Server -->|Publishes| StateUpdates

    class User user;
    class AgentA,AgentB agent;
    class Host,Server,StateUpdates core;
```

**အဓိက ဖိုင်များ:**

- **`server/server.py`** - ခရီးသွား အတည်ပြုချက်၊ အတုယူထားသော သုတေသန၊ တိုးတက်မှု အပ်ဒိတ်များနှင့် ရွေးချယ်နိုင်သော event သိုလှောင်မှု ပါဝင်သည့် MCP server
- **`client/client.py`** - လက်ရှိ Streamable HTTP၊ တိုးတက်မှုနှင့် elicitation API များပါဝင်သော အပြန်အလှန်လုပ်ဆောင်နိုင်သည့် MCP SDK 2.x client
- **`client/long_running_client.py`** - အပြန်အလှန်လုပ်ဆောင်မှုမပါသော တိုးတက်မှု အသိပေးချက် သရုပ်ပြမှု
- **`server/event_store.py`** - Memory ထဲရှိနှင့် SQLite event store အကောင်အထည်ဖော်မှုများ

## MCP တွင် Multi-Agent ဆက်သွယ်ရေးသို့ တိုးချဲ့ခြင်း

အထက်ပါ အကောင်အထည်ဖော်မှုကို host အပလီကေးရှင်း၏ ဉာဏ်ရည်နှင့် လုပ်ဆောင်နိုင်သည့် အတိုင်းအတာကို မြှင့်တင်ခြင်းဖြင့် multi-agent စနစ်များသို့ တိုးချဲ့နိုင်သည်-

- **အသိဉာဏ်ရှိသော Task ခွဲခြမ်းခြင်း**: Host သည် ရှုပ်ထွေးသော အသုံးပြုသူတောင်းဆိုမှုများကို ခွဲခြမ်းစိတ်ဖြာပြီး အထူးပြု agent များအတွက် အလုပ်ခွဲများအဖြစ် ခွဲထုတ်သည်
- **Server များစွာ ညှိနှိုင်းဆောင်ရွက်ခြင်း**: Host သည် agent စွမ်းရည်အမျိုးမျိုးကို ပံ့ပိုးပေးသော MCP server များစွာနှင့် ချိတ်ဆက်မှုများကို ထိန်းသိမ်းသည်
- **Task အခြေအနေ စီမံခန့်ခွဲမှု**: Host သည် တစ်ပြိုင်နက် လုပ်ဆောင်နေသော agent task များစွာ၏ တိုးတက်မှုကို ခြေရာခံပြီး မှီခိုမှုများနှင့် အစီအစဉ်အတိုင်း လုပ်ဆောင်မှုများကို ကိုင်တွယ်သည်
- **ကြံ့ကြံ့ခံနိုင်မှုနှင့် ပြန်လည်ကြိုးစားမှုများ**: Host သည် ပျက်ကွက်မှုများကို စီမံပြီး ပြန်လည်ကြိုးစားမှု ယုတ္တိကို အကောင်အထည်ဖော်ကာ agent များ မရရှိနိုင်သည့်အခါ task များကို အခြားလမ်းကြောင်းသို့ ပြောင်းပေးသည်
- **ရလဒ်များ ပေါင်းစပ်ခြင်း**: Host သည် agent များစွာထံမှ ရရှိသော output များကို ပေါင်းစပ်၍ အဓိပ္ပာယ်ညီညွတ်သော နောက်ဆုံးရလဒ်များအဖြစ် ဖန်တီးသည်

Host သည် ရိုးရှင်းသော client အဆင့်မှ ဉာဏ်ရည်ရှိသော စီမံညှိနှိုင်းသူအဖြစ် ပြောင်းလဲလာပြီး၊ တူညီသော MCP protocol အခြေခံကို ထိန်းသိမ်းထားစဉ် ဖြန့်ဝေထားသော agent စွမ်းရည်များကို ညှိနှိုင်းဆောင်ရွက်သည်။

## နိဂုံးချုပ်

MCP tool များသည် host ၏ model-provider တာဝန်များကို လွှဲယူခြင်းမပြုဘဲ တိုးတက်မှုကို ပြသနိုင်ပြီး အသုံးပြုသူထံမှ အချက်အလက်တောင်းခံနိုင်သည်။ Client/server အခြေအနေကို ရှင်းလင်းစွာ သတ်မှတ်ထားပြီး task တစ်ခုသည် လုပ်ငန်းစဉ် ပြန်လည်စတင်ပြီးနောက်တွင်လည်း ဆက်လက်ရှိရန် လိုအပ်ပါက တာရှည်ခံသော သိုလှောင်မှုကို အသုံးပြုပါ။

## စတင်အသုံးပြုခြင်း

ကိုယ်ပိုင် agent2agent စနစ်ကို တည်ဆောက်ရန် အသင့်ဖြစ်ပြီလား။ အောက်ပါအဆင့်များကို လိုက်နာပါ-

### 1. Demo ကို လုပ်ဆောင်ပါ

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**အပြန်အလှန်လုပ်ဆောင်နိုင်သော mode တွင် ရရှိနိုင်သည့် command များ:**

- `travel_agent` - Elicitation မှတစ်ဆင့် ဈေးနှုန်းအတည်ပြုချက်နှင့်အတူ ခရီးစဉ်ကို booking လုပ်ပါ
- `research_agent` - သုတေသနလုပ်ငန်းစဉ်ကို အတုယူပြပါ (ရင်းမြစ်များ သို့မဟုတ် model ကို မမေးမြန်းပါ)
- `list` - ရရှိနိုင်သော tool အားလုံးကို ပြပါ
- `help` - command အကူအညီ အသေးစိတ်ကို ပြပါ
- `quit` - client မှ ထွက်ပါ

အခြား terminal တစ်ခုတွင် တိုးတက်မှု demo အတိုကို အောက်ပါအတိုင်း လုပ်ဆောင်ပါ-

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

Server ရပ်သွားသည့်အခါ memory ထဲရှိ event store ပျောက်ဆုံးသွားသည်။ လုပ်ငန်းစဉ် ပြန်လည်စတင်ပြီးနောက် client ကို ပြန်လည်လုပ်ဆောင်နိုင်ခြင်း မရှိပါ။

### 2. စူးစမ်းလေ့လာပြီး တိုးချဲ့ပါ

- **ဥပမာများကို စူးစမ်းလေ့လာပါ**: ဤ [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents) ကို ကြည့်ပါ
- **အသိုင်းအဝိုင်းတွင် ပါဝင်ပါ**: GitHub ရှိ MCP ဆွေးနွေးမှုများတွင် ပါဝင်ပါ
- **စမ်းသပ်ကြည့်ပါ**: ရိုးရှင်းသော tool တစ်ခုဖြင့် စတင်ပြီး တိုးတက်မှု အသိပေးချက်များ၊ elicitation နှင့် multi-agent ညှိနှိုင်းဆောင်ရွက်မှုတို့ကို ထည့်ပါ

ဤအရာက MCP သည် ကိရိယာအခြေပြု ရိုးရှင်းမှုကို ထိန်းသိမ်းထားစဉ် ဉာဏ်ရည်မြင့် အေးဂျင့်အပြုအမူများကို မည်သို့ဖြစ်မြောက်စေသည်ကို ပြသသည်။

ယေဘုယျအားဖြင့် MCP ပရိုတိုကော သတ်မှတ်ချက်သည် လျင်မြန်စွာ ပြောင်းလဲတိုးတက်နေသည်။ နောက်ဆုံးရ အပ်ဒိတ်များအတွက် တရားဝင်စာရွက်စာတမ်း ဝဘ်ဆိုက်ကို ပြန်လည်ကြည့်ရှုရန် စာဖတ်သူအား တိုက်တွန်းထားသည် - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->