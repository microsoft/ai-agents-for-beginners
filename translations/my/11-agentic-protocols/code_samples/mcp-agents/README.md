# MCP ဖြင့် Agent-to-Agent ဆက်သွယ်ရေးစနစ်များ တည်ဆောက်ခြင်း

> ဤဥပမာတွင် Streamable HTTP၊ တိုးတက်မှုအခြေအနေ အသိပေးချက်များ၊ လူထံမှ အချက်အလက်တောင်းခံခြင်းနှင့် memory အတွင်းရှိ event store တို့ကို သရုပ်ပြရန် MCP Python SDK 2.3.0 ကို အသုံးပြုထားသည်။ လုပ်ငန်းစဉ် ပြန်လည်စတင်ပြီးနောက် client session များကို မသိမ်းဆည်းထားပါ။ Server က စတင်သော sampling ကို အသုံးမပြုပါ။ Server က model မှထုတ်ပေးသော အကြောင်းအရာ လိုအပ်သည့်အခါ model provider နှင့် တိုက်ရိုက်ချိတ်ဆက်ပါ။

MCP သည် host များအား tools နှင့် data များသို့ ချိတ်ဆက်ရန် စံနည်းလမ်းတစ်ခု ပံ့ပိုးပေးသည်။ ဤနမူနာသည် Streamable HTTP၊ တိုးတက်မှု အသိပေးချက်များနှင့် elicitation အတွက် လက်ရှိ SDK ပုံစံများကို အဓိကထားသည်။ လက်ရှိ Agent Framework ပေါင်းစည်းမှုဆိုင်ရာ လမ်းညွှန်ချက်များအတွက် [MCP SDK 2.x ပြောင်းရွှေ့မှုလမ်းညွှန်](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

သီးခြားလုပ်ဆောင်သော client သည် `ClientSession` ကို အသုံးပြုပြီး protocol အဆင့်ရှိ တိုးတက်မှုနှင့် elicitation callback များကို တိုက်ရိုက်သရုပ်ပြသည်။ ၎င်းသည် အဆင့်နိမ့် session တစ်ခုကို Agent Framework MCP tool ထဲသို့ ထည့်သွင်းခြင်းနှင့် သီးခြားဖြစ်သည်။ Framework က စီမံခန့်ခွဲသော MCP tool များအတွက် အဆင့်မြင့် `mcp.Client` ပြောင်းရွှေ့မှုလမ်းညွှန်တွင် ဖော်ပြထားသည့် lifecycle ကို အသုံးပြုပါ။

## Agent/Tool အယူအဆမှား

Agentic အပြုအမူရှိသော tool များကို ပိုမိုစူးစမ်းလာကြသည့် developer များအနေဖြင့် (အချိန်ကြာမြင့်စွာ လည်ပတ်နိုင်ခြင်း၊ လုပ်ဆောင်နေစဉ်အတွင်း နောက်ထပ်အချက်အလက်များ လိုအပ်နိုင်ခြင်း စသည်တို့)နှင့်အမျှ၊ tool များ၏ အစောပိုင်းနမူနာများသည် ရိုးရှင်းသော request-response ပုံစံများကိုသာ အဓိကထားခဲ့သောကြောင့် MCP သည် မသင့်လျော်ဟု ယူဆသည့် အယူအဆမှားတစ်ခု ပျံ့နှံ့နေသည်။

Host နှင့် server တို့က သက်ဆိုင်ရာ protocol အင်္ဂါရပ်များကို အကောင်အထည်ဖော်ပါက MCP tool များသည် အချိန်ကြာမြင့်စွာ လုပ်ဆောင်ရသော agent အပြုအမူကို ပံ့ပိုးနိုင်သည်။

- **Streaming နှင့် တစ်စိတ်တစ်ပိုင်းရလဒ်များ**: လုပ်ဆောင်နေစဉ် အချိန်နှင့်တစ်ပြေးညီ တိုးတက်မှုအသိပေးချက်များ
- **Event ပြန်ဖွင့်ခြင်း**: ပံ့ပိုးထားသော ပြန်လည်ချိတ်ဆက်မှု လုပ်ဆောင်စဉ်များအတွက် server က event store တစ်ခု ပံ့ပိုးနိုင်သည်။ ဤနမူနာ၏ store သည် memory အတွင်းသာရှိပြီး ရေရှည်မတည်မြဲပါ။
- **ရေရှည်တည်မြဲမှု**: ရေရှည်သိမ်းဆည်းနိုင်သော storage ဖြင့် ပံ့ပိုးထားသည့်အခါ persistent resource များက server ပြန်စတင်ပြီးနောက် task အခြေအနေကို ထိန်းသိမ်းနိုင်သည်။
- **အပြန်အလှန်အလှည့်များစွာ**: Elicitation သည် server ကို လူထံမှ အချက်အလက်တောင်းခံခွင့်ပေးသည်။ Model မှထုတ်ပေးသော အကြောင်းအရာအတွက် server က စတင်သော sampling ပေါင်းစည်းမှုအသစ်များ စတင်မည့်အစား provider ကို တိုက်ရိုက်ခေါ်ပါ။

ဤအင်္ဂါရပ်များကို ပေါင်းစပ်အသုံးပြုခြင်းဖြင့် MCP protocol ပေါ်တွင် အားလုံးကို တည်ဆောက်အသုံးချထားသော ရှုပ်ထွေးသည့် agentic နှင့် multi-agent application များကို ဖန်တီးနိုင်သည်။

ကိုးကားရန်အတွက် MCP server ပေါ်တွင် ရရှိနိုင်သော "tool" တစ်ခုကို agent ဟု ခေါ်ဆိုပါမည်။ ၎င်းတွင် MCP server နှင့် session တည်ဆောက်ပြီး agent ကို ခေါ်ယူနိုင်သော MCP client ကို အကောင်အထည်ဖော်ထားသည့် host application တစ်ခု ရှိသည်ဟု ဆိုလိုသည်။

## MCP Tool တစ်ခုကို "Agentic" ဖြစ်စေသည့်အရာမှာ အဘယ်နည်း။

အကောင်အထည်ဖော်မှုထဲသို့ မဝင်မီ အချိန်ကြာမြင့်စွာ လုပ်ဆောင်ရသော agent များကို ပံ့ပိုးရန် လိုအပ်သည့် အခြေခံအဆောက်အအုံစွမ်းရည်များကို သတ်မှတ်ကြပါစို့။

> Agent ကို အချိန်ကြာမြင့်စွာ ကိုယ်ပိုင်အုပ်ချုပ်စွာ လုပ်ဆောင်နိုင်သည့် အရာတစ်ခုအဖြစ် သတ်မှတ်ပါမည်။ ၎င်းသည် အပြန်အလှန်လုပ်ဆောင်မှုများစွာ လိုအပ်နိုင်သည့် သို့မဟုတ် အချိန်နှင့်တစ်ပြေးညီ တုံ့ပြန်ချက်အပေါ် အခြေခံ၍ ပြင်ဆင်မှုများ ပြုလုပ်ရနိုင်သည့် ရှုပ်ထွေးသော task များကို ကိုင်တွယ်နိုင်သည်။

### ၁။ Streaming နှင့် တစ်စိတ်တစ်ပိုင်းရလဒ်များ

ရိုးရာ request-response ပုံစံများသည် အချိန်ကြာမြင့်စွာ လုပ်ဆောင်ရသော task များအတွက် အလုပ်မဖြစ်ပါ။ Agent များသည် အောက်ပါတို့ကို ပံ့ပိုးရန် လိုအပ်သည်။

- အချိန်နှင့်တစ်ပြေးညီ တိုးတက်မှုအသိပေးချက်များ
- အလယ်အလတ်ရလဒ်များ

**MCP ပံ့ပိုးမှု**: Resource update အသိပေးချက်များက တစ်စိတ်တစ်ပိုင်းရလဒ်များကို streaming ဖြင့် ပေးပို့နိုင်စေသော်လည်း JSON-RPC ၏ 1:1 request/response ပုံစံနှင့် ပဋိပက္ခမဖြစ်စေရန် ဂရုတစိုက် ဒီဇိုင်းဆွဲရန် လိုအပ်သည်။

| အင်္ဂါရပ်                    | အသုံးပြုမှုအခြေအနေ                                                                                                                                                                       | MCP ပံ့ပိုးမှု                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| အချိန်နှင့်တစ်ပြေးညီ တိုးတက်မှုအသိပေးချက်များ | အသုံးပြုသူက codebase ပြောင်းရွှေ့ရေး task တစ်ခု တောင်းဆိုသည်။ Agent သည် တိုးတက်မှုကို streaming ဖြင့် ပြသသည်။ "၁၀% - မှီခိုမှုများကို ခွဲခြမ်းစိတ်ဖြာနေသည်... ၂၅% - TypeScript ဖိုင်များကို ပြောင်းလဲနေသည်... ၅၀% - imports များကို အပ်ဒိတ်လုပ်နေသည်..."          | ✅ တိုးတက်မှုအသိပေးချက်များ                                                                  |
| တစ်စိတ်တစ်ပိုင်းရလဒ်များ            | "စာအုပ်တစ်အုပ် ဖန်တီးရန်" task သည် တစ်စိတ်တစ်ပိုင်းရလဒ်များကို streaming ဖြင့် ပေးပို့သည်။ ဥပမာ၊ ၁) ဇာတ်လမ်းအကျဉ်းချုပ်၊ ၂) အခန်းစာရင်း၊ ၃) ပြီးစီးသည့်အခန်းတိုင်းကို ပေးပို့သည်။ Host သည် မည်သည့်အဆင့်တွင်မဆို စစ်ဆေးခြင်း၊ ပယ်ဖျက်ခြင်း သို့မဟုတ် လမ်းကြောင်းပြောင်းပေးခြင်း ပြုလုပ်နိုင်သည်။ | ✅ PR 383 နှင့် 776 ရှိ အဆိုပြုချက်များကို ကြည့်ပါ။ တစ်စိတ်တစ်ပိုင်းရလဒ်များ ပါဝင်စေရန် အသိပေးချက်များကို "တိုးချဲ့" နိုင်သည်။ |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>ပုံ ၁-</strong> ဤပုံတွင် MCP agent တစ်ခုက အချိန်ကြာမြင့်စွာ လုပ်ဆောင်ရသော task အတွင်း အချိန်နှင့်တစ်ပြေးညီ တိုးတက်မှုအသိပေးချက်များနှင့် တစ်စိတ်တစ်ပိုင်းရလဒ်များကို host application သို့ streaming ဖြင့် ပေးပို့ပုံကို ပြထားပြီး၊ အသုံးပြုသူသည် လုပ်ဆောင်မှုကို အချိန်နှင့်တစ်ပြေးညီ စောင့်ကြည့်နိုင်သည်။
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

### ၂။ ပြန်လည်စတင်နိုင်မှု

Agent များသည် ကွန်ရက်ပြတ်တောက်မှုများကို သင့်လျော်စွာ ကိုင်တွယ်နိုင်ရမည်။

- ပြန်လည်ချိတ်ဆက်ခြင်း (client) ချိတ်ဆက်မှု ပြတ်တောက်ပြီးနောက်
- ယခင်ရပ်တန့်ခဲ့သည့်နေရာမှ ဆက်လက်လုပ်ဆောင်ခြင်း (မက်ဆေ့ချ်များ ပြန်လည်ပေးပို့ခြင်း)

**MCP ပံ့ပိုးမှု**: Server က event store တစ်ခု ပံ့ပိုးပါက Streamable HTTP သည် သိမ်းဆည်းထားသော event များကို ပြန်ဖွင့်ပေးနိုင်သည်။ ဤ repository ၏ `SimpleEventStore` သည် memory အတွင်းသာရှိသဖြင့် server ရပ်တန့်သည့်အခါ ၎င်း၏အကြောင်းအရာများ ပျောက်ဆုံးသွားသည်။ ဤနေရာရှိ SDK 2.x client နမူနာများသည် လက်ရှိချိတ်ဆက်မှုများကိုသာ ဖော်ပြထားပြီး client session ID များကို မသိမ်းဆည်းသလို ပြန်စတင်ပြီးနောက် client process ကို ပြန်လည်စတင်နိုင်ခြင်းလည်း မရှိပါ။

| အင်္ဂါရပ်      | အသုံးပြုမှုအခြေအနေ                                                                                                                                                   | MCP ပံ့ပိုးမှု                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Event ပြန်ဖွင့်ခြင်း | Server ဆက်လက်လည်ပတ်နေစဉ် client တစ်ခု ပြန်လည်ချိတ်ဆက်ပြီး သိမ်းဆည်းထားသော event ID တစ်ခုနောက်ပိုင်းရှိ event များကို တောင်းဆိုသည်။ | ✅ Event store ကို သတ်မှတ်ထားပါက Streamable HTTP သည် event များကို ပြန်ဖွင့်ပေးနိုင်သည်။ ဤနမူနာတွင် memory အတွင်းရှိ storage ကို အသုံးပြုထားသည်။ |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>ပုံ ၂-</strong> ဤပုံတွင် server ဘက်ရှိ event ပြန်ဖွင့်သည့်ပုံစံကို ပြထားသည်။ နမူနာ၏ memory အတွင်းရှိ store သည် server ပြန်စတင်သည့်အခါ မကျန်ရှိသလို client ကလည်း session အခြေအနေကို မသိမ်းဆည်းထားပါ။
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

### ၃။ ရေရှည်တည်မြဲမှု

အချိန်ကြာမြင့်စွာ လုပ်ဆောင်ရသော agent များသည် အမြဲတမ်းသိမ်းဆည်းထားနိုင်သည့် အခြေအနေလိုအပ်သည်။

- Server ပြန်စတင်သော်လည်း ရလဒ်များ မပျောက်ဆုံးခြင်း
- အခြေအနေကို အခြားနည်းလမ်းဖြင့် ရယူနိုင်ခြင်း
- Session များတစ်လျှောက် တိုးတက်မှုကို ခြေရာခံနိုင်ခြင်း

**MCP ပံ့ပိုးမှု**: MCP သည် ယခုအခါ tool ခေါ်ဆိုမှုများအတွက် Resource link ပြန်ပေးသည့်အမျိုးအစားကို ပံ့ပိုးထားသည်။ လက်ရှိတွင် ဖြစ်နိုင်သည့်ပုံစံတစ်ခုမှာ resource တစ်ခု ဖန်တီးပြီး resource link ကို ချက်ချင်းပြန်ပေးသည့် tool တစ်ခုကို ဒီဇိုင်းဆွဲခြင်းဖြစ်သည်။ ထို့နောက် tool သည် နောက်ကွယ်တွင် task ကို ဆက်လက်လုပ်ဆောင်ပြီး resource ကို အပ်ဒိတ်လုပ်နိုင်သည်။ Client သည် server ပေးသည့် resource update များအပေါ် အခြေခံ၍ တစ်စိတ်တစ်ပိုင်း သို့မဟုတ် အပြည့်အစုံရလဒ်များ ရယူရန် ဤ resource ၏အခြေအနေကို ထပ်ခါတလဲလဲ စစ်ဆေးနိုင်သည် (server က ပေးသည့် resource update များအပေါ် မူတည်၍) သို့မဟုတ် update အသိပေးချက်များအတွက် resource ကို subscribe လုပ်နိုင်သည်။

ဤနေရာတွင် ကန့်သတ်ချက်တစ်ခုမှာ resource များကို polling လုပ်ခြင်း သို့မဟုတ် update များအတွက် subscribe လုပ်ခြင်းသည် စကေးကြီးလာသည့်အခါ သက်ရောက်မှုရှိနိုင်သော resource များကို အသုံးပြုနိုင်ခြင်းဖြစ်သည်။ ရပ်ရွာအဖွဲ့၏ အဆိုပြုချက်တစ်ခု ဖွင့်ထားပြီး (၎င်းတွင် #992) server က client ကို အသိပေးရန် ခေါ်ဆိုနိုင်သည့် webhook များ သို့မဟုတ် trigger များ ထည့်သွင်းနိုင်ခြေကို စူးစမ်းလေ့လာထားသည်/အပ်ဒိတ်များအကြောင်း host application ကို အသိပေးရန်။

| အင်္ဂါရပ်    | အသုံးပြုမှုအခြေအနေ                                                                                                                                        | MCP ပံ့ပိုးမှု                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| ရေရှည်တည်မြဲမှု | ဒေတာပြောင်းရွှေ့ရေး task လုပ်နေစဉ် server ပျက်သွားသည်။ ရလဒ်များနှင့် တိုးတက်မှုသည် ပြန်စတင်ပြီးနောက်လည်း ကျန်ရှိပြီး client သည် အခြေအနေကို စစ်ဆေးကာ persistent resource မှ ဆက်လက်လုပ်ဆောင်နိုင်သည်။ | ✅ Persistent storage နှင့် အခြေအနေအသိပေးချက်များပါဝင်သော Resource link များ |

လက်ရှိတွင် အများသုံးပုံစံတစ်ခုမှာ resource တစ်ခု ဖန်တီးပြီး resource link ကို ချက်ချင်းပြန်ပေးသည့် tool တစ်ခုကို ဒီဇိုင်းဆွဲခြင်းဖြစ်သည်။ ထို tool သည် နောက်ကွယ်တွင် task ကို လုပ်ဆောင်နိုင်ပြီး တိုးတက်မှုအသိပေးချက်အဖြစ် အသုံးဝင်သော resource အသိပေးချက်များ ပေးပို့ခြင်း သို့မဟုတ် တစ်စိတ်တစ်ပိုင်းရလဒ်များ ထည့်သွင်းခြင်းတို့ကို ပြုလုပ်ကာ လိုအပ်သလို resource အတွင်းရှိ အကြောင်းအရာကို အပ်ဒိတ်လုပ်နိုင်သည်။

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>ပုံ ၃-</strong> ဤပုံတွင် MCP agent များက အချိန်ကြာမြင့်စွာ လုပ်ဆောင်ရသော task များကို server ပြန်စတင်ပြီးနောက်လည်း ဆက်လက်တည်ရှိစေရန် persistent resource များနှင့် အခြေအနေအသိပေးချက်များကို အသုံးပြုပုံကို ပြထားသည်။ ထို့ကြောင့် ချို့ယွင်းမှုဖြစ်ပြီးနောက်တွင်ပင် client များသည် တိုးတက်မှုကို စစ်ဆေးပြီး ရလဒ်များကို ရယူနိုင်သည်။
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

### ၄။ အပြန်အလှန်အလှည့်များစွာဖြင့် လုပ်ဆောင်ခြင်း

Agent များသည် လုပ်ဆောင်နေစဉ်အတွင်း အပိုအချက်အလက်များကို မကြာခဏ လိုအပ်သည်။

- လူထံမှ ရှင်းလင်းချက် သို့မဟုတ် အတည်ပြုချက်
- ရှုပ်ထွေးသော ဆုံးဖြတ်ချက်များအတွက် AI အကူအညီ
- ပါရာမီတာများကို အခြေအနေနှင့်အညီ ပြင်ဆင်ခြင်း

**MCP ပံ့ပိုးမှု**: Elicitation သည် လူထံမှ အချက်အလက်ရယူမှုကို ပံ့ပိုးသည်။ Agent Framework ပြောင်းရွှေ့မှုလမ်းညွှန်တွင် server က စတင်သော sampling ပေါင်းစည်းမှုအသစ်များကို မသုံးရန် ဖော်ပြထားသည်။ AI မှထုတ်ပေးသော အကြောင်းအရာ လိုအပ်သည့်အခါ server မှ model provider ကို တိုက်ရိုက်ခေါ်ပါ။

| အင်္ဂါရပ်                 | အသုံးပြုမှုအခြေအနေ                                                                                                                                     | MCP ပံ့ပိုးမှု                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| အပြန်အလှန်အလှည့်များစွာဖြင့် လုပ်ဆောင်ခြင်း | ခရီးသွားဘွတ်ကင် agent သည် ဘွတ်ကင်လုပ်ငန်းစဉ်ကို မပြီးမီ အသုံးပြုသူထံမှ ဈေးနှုန်းအတည်ပြုချက်ကို တောင်းခံသည်။ | ✅ လူထံမှ အချက်အလက်ရယူရန် Elicitation |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>ပုံ ၄-</strong> ဤပုံတွင် MCP server တစ်ခုက လုပ်ဆောင်နေစဉ်အတွင်း လူထံမှ အချက်အလက် တောင်းခံနိုင်ပုံကို ဖော်ပြထားသည်။ Model ခေါ်ဆိုမှုများသည် application/provider ၏ တာဝန်အဖြစ် ဆက်လက်ရှိနေသည်။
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

## MCP ပေါ်တွင် အချိန်ကြာမြင့်စွာ လုပ်ဆောင်ရသော Agent များကို အကောင်အထည်ဖော်ခြင်း - Code ခြုံငုံသုံးသပ်ချက်

ဤနမူနာတွင် Streamable HTTP ဖြင့် MCP Python SDK 2.3.0 ကို အသုံးပြုထားသည်။ ၎င်းသည် တိုးတက်မှုအသိပေးချက်များနှင့် elicitation ကို သရုပ်ပြပြီး event ပြန်ဖွင့်ခြင်းကို ပြသရန် server တွင် memory အတွင်းရှိ event store တစ်ခုလည်း ပါဝင်သည်။ အပြန်အလှန်လုပ်ဆောင်နိုင်သော client သည် session ID များကို မသိမ်းဆည်းသလို process ပြန်စတင်ပြီးနောက် ပြန်လည်စတင်နိုင်ခြင်းလည်း မရှိပါ။

အထူးသဖြင့် အဓိက agent tool နှစ်ခုပါဝင်သည့် server တစ်ခုကို အကောင်အထည်ဖော်ထားသည်။

- **ခရီးသွား Agent** - Elicitation ဖြင့် ဈေးနှုန်းအတည်ပြုသည့် ခရီးသွားဘွတ်ကင်ဝန်ဆောင်မှုကို အတုယူပြသသည်
- **သုတေသန Agent** - သုတေသနလုပ်ငန်းစဉ်ကို အတုယူပြသပြီး ရင်းမြစ်များ သို့မဟုတ် model ကို မမေးမြန်းကြောင်း ဖော်ပြသည်

Tool နှစ်ခုစလုံးသည် တိုးတက်မှုအသိပေးချက်များကို သရုပ်ပြသည်။ ခရီးသွား tool သည် elicitation မှတစ်ဆင့် လူထံမှ အတည်ပြုချက်ကိုလည်း တောင်းခံသည်။ သုတေသန tool သည် server က စတင်သော sampling ကို ရည်ရွယ်ချက်ရှိရှိ ရှောင်ကြဉ်ထားသည်။ ထုတ်လုပ်ရေးသုံး server များသည် ၎င်းတို့၏ model provider ကို တိုက်ရိုက်ခေါ်သင့်သည်။

### အကောင်အထည်ဖော်မှုဆိုင်ရာ အဓိကအယူအဆများ

အောက်ပါအပိုင်းများတွင် စွမ်းရည်တစ်ခုစီအတွက် server ဘက်ရှိ agent အကောင်အထည်ဖော်မှုနှင့် client ဘက်ရှိ host ကိုင်တွယ်ပုံကို ဖော်ပြထားသည်။

#### Streaming နှင့် တိုးတက်မှုအသိပေးချက်များ - အချိန်နှင့်တစ်ပြေးညီ Task အခြေအနေ

Streaming သည် အချိန်ကြာမြင့်စွာ လုပ်ဆောင်ရသော task များအတွင်း အချိန်နှင့်တစ်ပြေးညီ တိုးတက်မှုအသိပေးချက်များ ပေးနိုင်စေသည်။ ထို့ကြောင့် အသုံးပြုသူများသည် task အခြေအနေနှင့် အလယ်အလတ်ရလဒ်များကို သိရှိနိုင်သည်။

**Server အကောင်အထည်ဖော်မှု (agent က တိုးတက်မှုအသိပေးချက်များ ပေးပို့သည်):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**Client အကောင်အထည်ဖော်မှု (host က တိုးတက်မှုအသိပေးချက်များကို လက်ခံရရှိသည်):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### Elicitation - အသုံးပြုသူထံမှ အချက်အလက်တောင်းခံခြင်း

Elicitation သည် လုပ်ဆောင်နေစဉ်အတွင်း အသုံးပြုသူထံမှ အချက်အလက်တောင်းခံနိုင်စေသည်။ အချိန်ကြာမြင့်စွာ လုပ်ဆောင်ရသော task များအတွင်း အတည်ပြုချက်၊ ရှင်းလင်းချက် သို့မဟုတ် ခွင့်ပြုချက်ရယူရန် ဤအချက်သည် မရှိမဖြစ်လိုအပ်သည်။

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

**Client အကောင်အထည်ဖော်မှု (host က elicitation callback ကို ပံ့ပိုးပေးသည်):**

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

ဤနမူနာရှိ သုတေသန tool သည် protocol သရုပ်ပြမှုသာဖြစ်ပြီး AI သုတေသီ မဟုတ်ပါ။ ၎င်းသည် တိုးတက်မှုကို အတုယူပြသပြီး ရင်းမြစ်များ သို့မဟုတ် model ကို မမေးမြန်းခဲ့ကြောင်း အတိအလင်း ဖော်ပြသည်။ Server တစ်ခုက model မှထုတ်ပေးသော အကြောင်းအရာ လိုအပ်သည့်အခါ ၎င်းတွင် သတ်မှတ်ထားသော provider ကို တိုက်ရိုက်ခေါ်ပါ။ လက်ရှိ Agent Framework ပြောင်းရွှေ့မှုလမ်းညွှန်တွင် server က စတင်သော MCP sampling ပေါင်းစည်းမှုအသစ်များကို မသုံးရန် ဖော်ပြထားသည်။

#### Event store ဖြင့် Event ပြန်ဖွင့်ခြင်း

Server သည် `EventStore` ကို `MCPServer.streamable_http_app` သို့ ပေးပို့သဖြင့် transport သည် သိမ်းဆည်းထားသော event များကို ပြန်ဖွင့်နိုင်သည်။ `SimpleEventStore` သည် memory အတွင်းသာရှိပြီး server process လည်ပတ်နေသည့် ကာလအတွင်းသာ တည်ရှိသည်။ ဤနမူနာရှိ SDK 2.x client များသည် session ID များကို မသိမ်းဆည်းသလို client process ပြန်စတင်ပြီးနောက်လည်း ပြန်လည်စတင်နိုင်ခြင်း မရှိပါ။

**Event Store အကောင်အထည်ဖော်မှု (server က session အခြေအနေကို ထိန်းသိမ်းထားသည်):**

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

လိုအပ်သော transport အခြေအနေကို ထိန်းသိမ်းထားပါက host application သည် ပြန်လည်ချိတ်ဆက်ပြီး event များ ပြန်ဖွင့်ပေးရန် တောင်းဆိုနိုင်သည်။ ဤနမူနာတွင် client ဘက်ရှိ အခြေအနေကို အမြဲတမ်းသိမ်းဆည်းခြင်းကို ရည်ရွယ်ချက်ရှိရှိ ထည့်သွင်းမထားပါ။ ထုတ်လုပ်ရေးသုံး application များသည် ယခင် token-file ပုံစံကို ကူးယူမည့်အစား လက်ရှိ SDK lifecycle နှင့် ရေရှည်သိမ်းဆည်းနိုင်သော task store ကို အသုံးပြုသင့်သည်။

### Code ဖွဲ့စည်းပုံ

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>ပုံ ၅-</strong> MCP အခြေပြု agent စနစ်တည်ဆောက်ပုံ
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

**အဓိကဖိုင်များ:**

- **`server/server.py`** - ခရီးသွားအတည်ပြုချက်၊ အတုယူထားသော သုတေသန၊ တိုးတက်မှုအသိပေးချက်များနှင့် ရွေးချယ်နိုင်သော event သိုလှောင်မှုပါဝင်သည့် MCP server
- **`client/client.py`** - လက်ရှိ Streamable HTTP၊ တိုးတက်မှုနှင့် elicitation API များပါဝင်သည့် အပြန်အလှန်လုပ်ဆောင်နိုင်သော MCP SDK 2.x client
- **`client/long_running_client.py`** - အပြန်အလှန်မလုပ်ဆောင်သော တိုးတက်မှုအသိပေးချက် သရုပ်ပြမှု
- **`server/event_store.py`** - Memory အတွင်းနှင့် SQLite event store အကောင်အထည်ဖော်မှုများ

## MCP ပေါ်ရှိ Multi-Agent ဆက်သွယ်ရေးသို့ တိုးချဲ့ခြင်း

အထက်ပါအကောင်အထည်ဖော်မှုကို host application ၏ ဉာဏ်ရည်နှင့် လုပ်ဆောင်နိုင်သည့် နယ်ပယ်ကို မြှင့်တင်ခြင်းဖြင့် multi-agent စနစ်များသို့ တိုးချဲ့နိုင်သည်။

- **ဉာဏ်ရည်ရှိသော Task ခွဲခြမ်းခြင်း**: Host သည် ရှုပ်ထွေးသော အသုံးပြုသူတောင်းဆိုချက်များကို ခွဲခြမ်းစိတ်ဖြာပြီး အထူးပြု agent များအတွက် task ခွဲငယ်များအဖြစ် ခွဲထုတ်သည်
- **Server များစွာအကြား ညှိနှိုင်းဆောင်ရွက်ခြင်း**: Host သည် မတူညီသော agent စွမ်းရည်များကို ဖော်ထုတ်ပေးသည့် MCP server များစွာနှင့် ချိတ်ဆက်မှုများကို ထိန်းသိမ်းထားသည်
- **Task အခြေအနေ စီမံခန့်ခွဲမှု**: Host သည် တစ်ပြိုင်နက်လုပ်ဆောင်နေသော agent task များစွာ၏ တိုးတက်မှုကို ခြေရာခံပြီး မှီခိုမှုများနှင့် အစီအစဉ်များကို ကိုင်တွယ်သည်
- **ခံနိုင်ရည်ရှိမှုနှင့် ထပ်မံကြိုးစားမှုများ**: Host သည် ချို့ယွင်းမှုများကို စီမံခန့်ခွဲခြင်း၊ ထပ်မံကြိုးစားသည့် ယုတ္တိကို အကောင်အထည်ဖော်ခြင်းနှင့် agent များ မရရှိနိုင်သည့်အခါ task များကို အခြားလမ်းကြောင်းသို့ ပြောင်းပေးခြင်းတို့ ပြုလုပ်သည်
- **ရလဒ်များ ပေါင်းစပ်ခြင်း**: Host သည် agent များစွာထံမှ ထွက်လာသောရလဒ်များကို ပေါင်းစပ်ပြီး အဓိပ္ပာယ်ပြည့်စုံသည့် နောက်ဆုံးရလဒ်များအဖြစ် ပြုလုပ်သည်

Host သည် ရိုးရိုး client အဆင့်မှ ဉာဏ်ရည်ရှိသော orchestrator အဆင့်သို့ တိုးတက်လာပြီး တူညီသော MCP protocol အခြေခံကို ထိန်းသိမ်းထားရင်း ဖြန့်ဝေထားသော agent စွမ်းရည်များကို ညှိနှိုင်းဆောင်ရွက်သည်။

## နိဂုံးချုပ်

MCP tool များသည် တိုးတက်မှုကို ဖော်ပြနိုင်ပြီး အသုံးပြုသူထံမှ အချက်အလက် တောင်းခံနိုင်သော်လည်း host ၏ model-provider ဆိုင်ရာ တာဝန်များကို လွှဲပြောင်းရယူခြင်း မရှိပါ။ Client/နှင့် server အခြေအနေကို ရှင်းလင်းစွာ သတ်မှတ်ထားပြီး task တစ်ခုသည် process ပြန်စတင်ပြီးနောက်လည်း ဆက်လက်တည်ရှိရန် လိုအပ်ပါက ရေရှည်သိမ်းဆည်းနိုင်သော storage ကို အသုံးပြုပါ။

## စတင်အသုံးပြုခြင်း

ကိုယ်ပိုင် agent2agent စနစ်ကို တည်ဆောက်ရန် အသင့်ဖြစ်ပြီလား။ အောက်ပါအဆင့်များအတိုင်း လုပ်ဆောင်ပါ။

### ၁။ Demo ကို လုပ်ဆောင်ပါ

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**အပြန်အလှန်လုပ်ဆောင်နိုင်သော mode တွင် ရရှိနိုင်သည့် command များ:**

- `travel_agent` - Elicitation ဖြင့် ဈေးနှုန်းအတည်ပြုကာ ခရီးသွားဘွတ်ကင်လုပ်ရန်
- `research_agent` - သုတေသနလုပ်ငန်းစဉ်ကို အတုယူပြရန် (ရင်းမြစ်များ သို့မဟုတ် model ကို မမေးမြန်းပါ)
- `list` - ရရှိနိုင်သည့် tool အားလုံးကို ပြရန်
- `help` - command အကူအညီအသေးစိတ်ကို ပြရန်
- `quit` - Client မှ ထွက်ရန်

အခြား terminal တစ်ခုတွင် အောက်ပါအတိုင်း တိုးတက်မှုသရုပ်ပြမှုတိုကို လုပ်ဆောင်ပါ။

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

Server ရပ်သွားသည့်အခါ memory အတွင်းရှိ event store ပျောက်ဆုံးသွားသည်။ Process ပြန်စတင်ပြီးနောက် client ကို ဤနမူနာက ပြန်လည်စတင်ပေးမည် မဟုတ်ပါ။

### ၂။ စူးစမ်းလေ့လာပြီး တိုးချဲ့ပါ

- **ဥပမာများကို စူးစမ်းလေ့လာပါ**: ဤ [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **ကို ကြည့်ရှုပါ**: GitHub ရှိ MCP ဆွေးနွေးမှုများတွင် ပါဝင်ဆင်နွှဲပါ
- **စမ်းသပ်ကြည့်ပါ**: ရိုးရှင်းသော tool တစ်ခုဖြင့် စတင်ပြီး တိုးတက်မှုအသိပေးချက်များ၊ elicitation နှင့် multi-agent ညှိနှိုင်းဆောင်ရွက်မှုတို့ကို ထည့်သွင်းပါ

ဤအချက်က MCP သည် ကိရိယာများကို အခြေခံသည့် ရိုးရှင်းမှုကို ထိန်းသိမ်းထားစဉ် ဉာဏ်ရည်မြင့် agent အပြုအမူများကို မည်သို့ ပံ့ပိုးပေးကြောင်း ပြသသည်။

ယေဘုယျအားဖြင့် MCP ပရိုတိုကော သတ်မှတ်ချက်သည် လျင်မြန်စွာ ပြောင်းလဲတိုးတက်နေသည်။ နောက်ဆုံးရ အပ်ဒိတ်များအတွက် တရားဝင်စာရွက်စာတမ်း ဝဘ်ဆိုက်ကို ပြန်လည်ကြည့်ရှုရန် စာဖတ်သူအား တိုက်တွန်းပါသည် - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->