# Microsoft Agent Framework Workflow ဖြင့် Multi-Agent အက်ပ်များ တည်ဆောက်ခြင်း

ဤသင်ခန်းစာတွင် Microsoft Agent Framework ကို အသုံးပြု၍ multi-agent အက်ပ်များကို နားလည်ပြီး တည်ဆောက်ပုံကို လမ်းညွှန်ပေးပါမည်။ multi-agent စနစ်များ၏ အဓိကအယူအဆများကို လေ့လာကာ framework ၏ Workflow အစိတ်အပိုင်းဆိုင်ရာ ဗိသုကာကို အသေးစိတ်ကြည့်ရှုပြီး မတူညီသော workflow ပုံစံများအတွက် Python နှင့် .NET နှစ်မျိုးလုံးရှိ လက်တွေ့ဥပမာများကို လိုက်လံလေ့လာပါမည်။

### အခြေအနေအလိုက် လုပ်ဆောင်သည့် workflow အတွက် Microsoft Foundry ကြိုတင်လိုအပ်ချက်များ

သင်ခန်းစာ ၈ ၏ အခြေအနေအလိုက် workflow အတွက် Responses API၊ structured output နှင့် နမူနာတွင် ပါဝင်ပြီးသား ကိရိယာများကို ပံ့ပိုးပေးသည့် deployment တစ်ခုရှိသော Foundry project လိုအပ်သည်။ ထို့အပြင် အခပေး **Bing Search ဖြင့် အချက်အလက်အခြေပြု ဖြေဆိုခြင်း** project နှင့် ချိတ်ဆက်ထားသော resource လည်း လိုအပ်သည်။ လက်မှတ်ထိုးဝင်ထားသည့် အထောက်အထားသည် project ပေါ်ရှိ **Foundry User** အခွင့်အရေးနှင့် Bing ချိတ်ဆက်မှုကို အသုံးပြုခွင့် လိုအပ်သည်။ ချိတ်ဆက်မှုကို ဖန်တီးရန် သို့မဟုတ် ပြောင်းလဲရန် **Foundry Project Manager** ခွင့်ပြုချက်ရှိသည့် project စီမံခန့်ခွဲသူကို တောင်းဆိုပါ။ Azure သို့ ဝင်ရောက်ခြင်းနှင့် ချိတ်ဆက်မှု စနစ်ထည့်သွင်းခြင်းအတွက် [သင်တန်း စနစ်ထည့်သွင်းမှု](../../../00-course-setup/README.md) ကို လိုက်နာပါ။

## 1\. Multi-Agent စနစ်များကို နားလည်ခြင်း

AI Agent ဆိုသည်မှာ ပုံမှန် Large Language Model တစ်ခု၏ စွမ်းဆောင်ရည်ထက် ကျော်လွန်လုပ်ဆောင်နိုင်သော စနစ်တစ်ခုဖြစ်သည် (LLM)။ ၎င်းသည် မိမိပတ်ဝန်းကျင်ကို သိမြင်နိုင်ခြင်း၊ ဆုံးဖြတ်ချက်ချနိုင်ခြင်းနှင့် သတ်မှတ်ထားသော ရည်မှန်းချက်များ ရရှိရန် လုပ်ဆောင်ချက်များ ပြုလုပ်နိုင်ခြင်းတို့ကို လုပ်ဆောင်နိုင်သည်။ multi-agent စနစ်တစ်ခုတွင် agent အများအပြား ပါဝင်ပူးပေါင်းကာ agent တစ်ခုတည်းဖြင့် ဖြေရှင်းရန် ခက်ခဲသော သို့မဟုတ် မဖြစ်နိုင်သော ပြဿနာများကို ဖြေရှင်းကြသည်။

### အသုံးများသော အသုံးချမှု အခြေအနေများ

  * **ရှုပ်ထွေးသော ပြဿနာ ဖြေရှင်းခြင်း**: ကြီးမားသော လုပ်ငန်းတာဝန်တစ်ခုကို (ဥပမာ၊ ကုမ္ပဏီတစ်ခုလုံးအတွက် ပွဲတစ်ခု စီစဉ်ခြင်း) အထူးပြု agent များက ကိုင်တွယ်သည့် လုပ်ငန်းခွဲငယ်များအဖြစ် ခွဲခြမ်းခြင်း (ဥပမာ၊ ဘတ်ဂျက် agent၊ ထောက်ပံ့ပို့ဆောင်ရေး agent၊ စျေးကွက်ရှာဖွေရေး agent).
  * **အတုအယောင် အကူများ**: အဓိက assistant agent တစ်ခုက အချိန်ဇယားဆွဲခြင်း၊ သုတေသနပြုခြင်းနှင့် ကြိုတင်စာရင်းသွင်းခြင်းကဲ့သို့သော လုပ်ငန်းများကို အခြားအထူးပြု agent များထံ လွှဲပေးသည်။
  * **အကြောင်းအရာ အလိုအလျောက်ဖန်တီးခြင်း**: Agent တစ်ခုက အကြောင်းအရာမူကြမ်းရေးပြီး၊ နောက်တစ်ခုက မှန်ကန်မှုနှင့် ရေးဟန်ကို စစ်ဆေးကာ၊ တတိယတစ်ခုက ထုတ်ဝေသည့် workflow ဖြစ်သည်။

### Multi-Agent ပုံစံများ

Multi-agent စနစ်များကို အပြန်အလှန်လုပ်ဆောင်ပုံကို သတ်မှတ်ပေးသည့် ပုံစံအမျိုးမျိုးဖြင့် ဖွဲ့စည်းနိုင်သည်။

  * **အစဉ်လိုက်**: Agent များသည် ထုတ်လုပ်ရေးလိုင်းကဲ့သို့ ကြိုတင်သတ်မှတ်ထားသော အစီအစဉ်အတိုင်း လုပ်ဆောင်ကြသည်။ Agent တစ်ခု၏ ရလဒ်သည် နောက်တစ်ခုအတွက် ထည့်သွင်းချက် ဖြစ်လာသည်။
  * **တစ်ပြိုင်နက်**: Agent များသည် လုပ်ငန်းတစ်ခု၏ ကွဲပြားသော အပိုင်းများကို အပြိုင်လုပ်ဆောင်ပြီး အဆုံးတွင် ၎င်းတို့၏ ရလဒ်များကို စုစည်းသည်။
  * **အခြေအနေအလိုက်**: Workflow သည် if-then-else ကြေညာချက်နှင့် ဆင်တူစွာ agent တစ်ခု၏ ရလဒ်အပေါ် မူတည်၍ မတူညီသော လမ်းကြောင်းများကို လိုက်နာသည်။

## 2\. Microsoft Agent Framework Workflow ဗိသုကာ

Agent Framework ၏ workflow စနစ်သည် agent အများအပြားအကြား ရှုပ်ထွေးသော အပြန်အလှန်လုပ်ဆောင်မှုများကို စီမံခန့်ခွဲရန် ရည်ရွယ်သည့် အဆင့်မြင့် orchestration အင်ဂျင်တစ်ခုဖြစ်သည်။ ၎င်းကို [Pregel ပုံစံ လုပ်ဆောင်မှုပုံစံ](https://kowshik.github.io/JPregel/pregel_paper.pdf)ကို အသုံးပြုထားသည့် ဂရပ်အခြေပြု ဗိသုကာပေါ်တွင် တည်ဆောက်ထားပြီး လုပ်ဆောင်မှုများကို “superstep” ဟုခေါ်သည့် အချိန်ကိုက်အဆင့်များဖြင့် ပြုလုပ်သည်။

### အဓိက အစိတ်အပိုင်းများ

ဗိသုကာတွင် အဓိကအပိုင်း သုံးပိုင်း ပါဝင်သည်။

1.  **Executor များ**: ၎င်းတို့သည် အခြေခံလုပ်ဆောင်မှုယူနစ်များဖြစ်သည်။ ကျွန်ုပ်တို့၏ ဥပမာများတွင် `Agent` သည် executor အမျိုးအစားတစ်ခုဖြစ်သည်။ Executor တစ်ခုစီတွင် လက်ခံရရှိသည့် မက်ဆေ့ချ်အမျိုးအစားအပေါ် မူတည်၍ အလိုအလျောက်ခေါ်ယူသည့် မက်ဆေ့ချ်ကိုင်တွယ်သူ အများအပြား ရှိနိုင်သည်။
2.  **Edge များ**: ၎င်းတို့သည် executor များအကြား မက်ဆေ့ချ်များ သွားလာသည့် လမ်းကြောင်းကို သတ်မှတ်ပေးသည်။ Edge များတွင် အခြေအနေများ ထည့်သွင်းနိုင်သဖြင့် workflow ဂရပ်တစ်လျှောက် အချက်အလက်များကို အခြေအနေအလိုက် လမ်းကြောင်းပြောင်းနိုင်သည်။
3.  **Workflow**: ဤအစိတ်အပိုင်းသည် executor များ၊ edge များနှင့် လုပ်ဆောင်မှုစီးဆင်းပုံတစ်ခုလုံးကို စီမံခန့်ခွဲကာ လုပ်ငန်းစဉ်တစ်ခုလုံးကို ညှိနှိုင်းဆောင်ရွက်ပေးသည်။ မက်ဆေ့ချ်များကို မှန်ကန်သော အစီအစဉ်အတိုင်း စီမံဆောင်ရွက်ကြောင်း သေချာစေပြီး စောင့်ကြည့်လေ့လာနိုင်ရန် event များကို ထုတ်လွှင့်ပေးသည်။

*workflow စနစ်၏ အဓိကအစိတ်အပိုင်းများကို ဖော်ပြထားသည့် ပုံ.*

ဤဖွဲ့စည်းပုံဖြင့် အစဉ်လိုက်ချိတ်ဆက်မှု၊ fan-out ကဲ့သို့သော အခြေခံပုံစံများကို အသုံးပြုပြီး ခိုင်မာပြီး တိုးချဲ့နိုင်သော အက်ပ်များကို တည်ဆောက်နိုင်သည်။/အပြိုင်လုပ်ဆောင်မှုအတွက် fan-in နှင့် အခြေအနေအလိုက် စီးဆင်းမှုများအတွက် switch-case ယုတ္တိတို့ကိုလည်း အသုံးပြုနိုင်သည်။

## 3\. လက်တွေ့ဥပမာများနှင့် ကုဒ်လေ့လာဆန်းစစ်ခြင်း

ယခု framework ကို အသုံးပြု၍ workflow ပုံစံအမျိုးမျိုးကို မည်သို့အကောင်အထည်ဖော်နိုင်သည်ကို လေ့လာကြည့်ကြပါစို့။ ဥပမာတစ်ခုစီအတွက် Python နှင့် .NET ကုဒ်နှစ်မျိုးလုံးကို ကြည့်ရှုပါမည်။

### ဖြစ်ရပ် ၁៖ အခြေခံ အစဉ်လိုက် Workflow

ဤသည်မှာ အရိုးရှင်းဆုံးပုံစံဖြစ်ပြီး agent တစ်ခု၏ ရလဒ်ကို အခြားတစ်ခုထံ တိုက်ရိုက်ပေးပို့သည်။ ကျွန်ုပ်တို့၏ အခြေအနေတွင် ဟိုတယ် `FrontDesk` agent တစ်ခုက ခရီးသွားအကြံပြုချက်တစ်ခု ပေးပြီးနောက် ၎င်းကို `Concierge` agent က ပြန်လည်သုံးသပ်သည်။

*အခြေခံ FrontDesk -\> Concierge workflow ၏ ပုံ.*

#### အခြေအနေနောက်ခံ

ခရီးသွားတစ်ဦးက ပါရီတွင် သွားရောက်လည်ပတ်ရန် အကြံပြုချက်တစ်ခု တောင်းသည်။

1.  The `FrontDesk` agent သည် တိုတိုတုတ်တုတ် ဖြေဆိုရန် ဒီဇိုင်းထုတ်ထားပြီး Louvre ပြတိုက်သို့ သွားရောက်ရန် အကြံပြုသည်။
2.  The `Concierge` agent သည် စစ်မှန်သော အတွေ့အကြုံများကို ဦးစားပေးပြီး ဤအကြံပြုချက်ကို လက်ခံရရှိသည်။ ၎င်းက အကြံပြုချက်ကို သုံးသပ်ပြီး ဒေသခံဆန်ကာ ခရီးသွားများ အများအပြားမရှိသည့် အခြားရွေးချယ်စရာတစ်ခုကို အကြံပြုသည်။

#### Python အကောင်အထည်ဖော်မှု လေ့လာဆန်းစစ်ခြင်း

Python ဥပမာတွင် ဦးစွာ agent နှစ်ခုကို သတ်မှတ်ဖန်တီးပြီး တစ်ခုစီအတွက် သီးခြားညွှန်ကြားချက်များ ပေးထားသည်။

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

# Define agent roles and instructions
REVIEWER_NAME = "Concierge"
REVIEWER_INSTRUCTIONS = """
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...
    """

FRONTDESK_NAME = "FrontDesk"
FRONTDESK_INSTRUCTIONS = """
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...
    """

# Create agent instances
reviewer_agent = chat_client.as_agent(
    instructions=(REVIEWER_INSTRUCTIONS),
    name=REVIEWER_NAME,
)

front_desk_agent = chat_client.as_agent(
    instructions=(FRONTDESK_INSTRUCTIONS),
    name=FRONTDESK_NAME,
)
```

ထို့နောက် `WorkflowBuilder` ကို အသုံးပြု၍ ဂရပ်ကို တည်ဆောက်သည်။ `front_desk_agent` သည် workflow ကို စတင်ကာ ၎င်း၏ တုံ့ပြန်ချက်ကို `reviewer_agent`ထံ ပေးပို့သည်။ သုံးသပ်သူ၏ တုံ့ပြန်ချက်သည် workflow ၏ ရလဒ်ဖြစ်သည်။

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

နောက်ဆုံးတွင် အသုံးပြုသူ၏ ကနဦး prompt ဖြင့် workflow ကို လုပ်ဆောင်သည်။

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) အကောင်အထည်ဖော်မှု လေ့လာဆန်းစစ်ခြင်း

.NET အကောင်အထည်ဖော်မှုတွင် အလွန်ဆင်တူသော ယုတ္တိကို လိုက်နာသည်။ ဦးစွာ agent များ၏ အမည်နှင့် ညွှန်ကြားချက်များအတွက် ကိန်းသေများကို သတ်မှတ်သည်။

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET agent များသည် Microsoft Foundry project မှ model-backed Responses client တစ်ခုကို မျှဝေအသုံးပြုကြသည်။ `WorkflowBuilder` သည် front desk ၏ အကြံပြုချက်ကို သုံးသပ်သူထံ လမ်းကြောင်းပို့ပေးသည်။

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

// Create AIAgent instances
var chatClient = project.ProjectOpenAIClient.GetProjectResponsesClientForModel(deployment).AsIChatClient(deployment);
AIAgent reviewerAgent = chatClient.AsAIAgent(
    name:ReviewerAgentName,instructions:ReviewerAgentInstructions);
AIAgent frontDeskAgent = chatClient.AsAIAgent(
    name:FrontDeskAgentName,instructions:FrontDeskAgentInstructions);

// Build the workflow
var workflow = new WorkflowBuilder(frontDeskAgent)
            .AddEdge(frontDeskAgent, reviewerAgent)
            .Build();
```

ထို့နောက် workflow ကို အသုံးပြုသူ၏ မက်ဆေ့ချ်ဖြင့် လုပ်ဆောင်ပြီး ရလဒ်များကို stream အဖြစ် ပြန်ပို့ပေးသည်။

### ဖြစ်ရပ် ၂៖ အဆင့်များစွာပါ အစဉ်လိုက် Workflow

ဤပုံစံသည် အခြေခံအစဉ်လိုက်လုပ်ဆောင်မှုတွင် agent များ ထပ်မံထည့်သွင်းထားသည်။ အဆင့်များစွာဖြင့် ပြုပြင်မွမ်းမံရန် သို့မဟုတ် ပြောင်းလဲရန် လိုအပ်သည့် လုပ်ငန်းစဉ်များအတွက် သင့်လျော်သည်။

#### အခြေအနေနောက်ခံ

အသုံးပြုသူတစ်ဦးက ဧည့်ခန်း၏ ဖော်ပြချက် သို့မဟုတ် ပုံကို အခြေခံ၍ ပရိဘောဂဈေးနှုန်းတောင်းခံသည်။

1.  **Sales-Agent**: ပရိဘောဂပစ္စည်းများကို ဖော်ထုတ်ပြီး စာရင်းတစ်ခု ပြုစုသည်။
2.  **Price-Agent**: ပစ္စည်းစာရင်းကို လက်ခံကာ ဘတ်ဂျက်၊ အလယ်အလတ်တန်းနှင့် အမြင့်စားရွေးချယ်စရာများ အပါအဝင် အသေးစိတ်ဈေးနှုန်း ခွဲခြမ်းချက်ကို ပေးသည်။
3.  **Quote-Agent**: ဈေးနှုန်းပါသော စာရင်းကို လက်ခံပြီး Markdown ဖြင့် တရားဝင်ဈေးနှုန်းကမ်းလှမ်းချက် စာရွက်စာတမ်းအဖြစ် ပုံစံချသည်။

*Sales -\> Price -\> Quote workflow ၏ ပုံ.*

#### Python အကောင်အထည်ဖော်မှု လေ့လာဆန်းစစ်ခြင်း

အထူးပြုအခန်းကဏ္ဍတစ်ခုစီရှိသည့် agent သုံးခုကို သတ်မှတ်ထားသည်။ Workflow ကို `add_edge` အသုံးပြု၍ အဆင့်ဆင့်ချိတ်ဆက်ထားသော လုပ်ငန်းစဉ်တစ်ခု တည်ဆောက်သည်။ `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = (
    WorkflowBuilder(start_executor=sales_agent, output_from=[quote_agent])
    .add_edge(sales_agent, price_agent)
    .add_edge(price_agent, quote_agent)
    .build()
)
```

ထည့်သွင်းချက်မှာ အခန်း၏ စာသားဖော်ပြချက်ဖြစ်သည်။ Agent တစ်ခုစီသည် ၎င်း၏ တုံ့ပြန်ချက်ကို နောက် agent ထံ ပေးပို့သည်။ Quote agent ၏ တုံ့ပြန်ချက်သည် workflow ၏ ရလဒ်ဖြစ်သည်။

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

message = (
    "I am furnishing a modern living room and want pieces that fit a warm, "
    "inviting style: a comfortable three-seat sofa, two accent armchairs, a "
    "wooden coffee table, a TV stand, a floor lamp, and a soft area rug. "
    "Please find appropriate furniture and give the corresponding price for "
    "each piece, then produce a final purchase quote."
)

# Run the workflow
events = await workflow.run(message)
```

#### .NET (C\#) အကောင်အထည်ဖော်မှု လေ့လာဆန်းစစ်ခြင်း

.NET ဥပမာသည် Python ဗားရှင်းနှင့် ဆင်တူသည်။ Agent သုံးခုကို (`salesAgent`, `priceAgent`, `quoteAgent`) ဖန်တီးထားသည်။ `WorkflowBuilder` သည် ၎င်းတို့ကို အစဉ်လိုက် ချိတ်ဆက်ပေးသည်။

```csharp
// 02.dotnet-agent-framework-workflow-ghmodel-sequential.ipynb

// Create agent instances
AIAgent salesAgent = chatClient.AsAIAgent(name: SalesAgentName, instructions: SalesAgentInstructions);
AIAgent priceAgent = chatClient.AsAIAgent(name: PriceAgentName, instructions: PriceAgentInstructions);
AIAgent quoteAgent = chatClient.AsAIAgent(name: QuoteAgentName, instructions: QuoteAgentInstructions);

// Build the workflow by adding edges sequentially
var workflow = new WorkflowBuilder(salesAgent)
            .AddEdge(salesAgent, priceAgent)
            .AddEdge(priceAgent, quoteAgent)
            .Build();
```

အသုံးပြုသူ၏ မက်ဆေ့ချ်ကို ပုံဒေတာ (ကို bytes အဖြစ်) နှင့် စာသား prompt နှစ်မျိုးလုံးဖြင့် တည်ဆောက်ထားသည်။ `InProcessExecution.RunStreamingAsync` နည်းလမ်းက workflow ကို စတင်လုပ်ဆောင်စေပြီး နောက်ဆုံးရလဒ်ကို stream မှ ရယူသည်။

### ဖြစ်ရပ် ၃៖ တစ်ပြိုင်နက် Workflow

အချိန်ကုန်သက်သာစေရန် လုပ်ငန်းများကို တစ်ပြိုင်နက် လုပ်ဆောင်နိုင်သည့်အခါ ဤပုံစံကို အသုံးပြုသည်။ Agent အများအပြားထံ “fan-out” လုပ်ပြီး ရလဒ်များကို စုစည်းရန် “fan-in” လုပ်ဆောင်မှု ပါဝင်သည်။

#### အခြေအနေနောက်ခံ

အသုံးပြုသူတစ်ဦးက Seattle သို့ ခရီးသွားရန် စီစဉ်ပေးရန် တောင်းဆိုသည်။

1.  **Dispatcher (Fan-Out)**: အသုံးပြုသူ၏ တောင်းဆိုချက်ကို agent နှစ်ခုထံ တစ်ချိန်တည်း ပေးပို့သည်။
2.  **Researcher-Agent**: ဒီဇင်ဘာလတွင် Seattle သို့ ခရီးသွားရန်အတွက် လည်ပတ်စရာနေရာများ၊ ရာသီဥတုနှင့် အရေးကြီးစဉ်းစားရမည့်အချက်များကို သုတေသနပြုသည်။
3.  **Plan-Agent**: တစ်နေ့ချင်းစီအတွက် အသေးစိတ်ခရီးစဉ်ကို သီးခြားဖန်တီးသည်။
4.  **Aggregator (Fan-In)**: သုတေသီနှင့် ခရီးစဉ်စီစဉ်သူ နှစ်ဦးစလုံး၏ ရလဒ်များကို စုဆောင်းပြီး နောက်ဆုံးရလဒ်အဖြစ် အတူတကွ တင်ပြသည်။

*တစ်ပြိုင်နက်လုပ်ဆောင်သော Researcher နှင့် Planner workflow ၏ ပုံ.*

#### Python အကောင်အထည်ဖော်မှု လေ့လာဆန်းစစ်ခြင်း

notebook သည် `InputDispatcher` executor တစ်ခုကို အသုံးပြုပြီး တောင်းဆိုချက်တစ်ခုတည်းကို agent နှစ်ခုလုံးထံ ပေးပို့သည်။ `WorkflowBuilder` ထို့နောက် ထိုမက်ဆေ့ချ်ကို fan-out လုပ်ကာ agent နှစ်ခုလုံးကို output executor များအဖြစ် သတ်မှတ်သည်။

```python
# 03.python-agent-framework-workflow-ghmodel-concurrent.ipynb

class InputDispatcher(Executor):
    @handler
    async def forward(self, text: str, ctx: WorkflowContext[str]) -> None:
        await ctx.send_message(text)

dispatcher = InputDispatcher(id="dispatcher")
agents = [research_agent, plan_agent]
workflow = (
    WorkflowBuilder(start_executor=dispatcher, output_executors=agents)
    .add_fan_out_edges(dispatcher, agents)
    .build()
)
```

Agent နှစ်ခုလုံးသည် မူရင်းတောင်းဆိုချက်ကို သီးခြားစီ လက်ခံရရှိသည်။ Planner သည် ထိုတောင်းဆိုချက်မှ ခရီးစဉ်တစ်ခု ဖန်တီးသော်လည်း ဤဂရပ်တွင် သုတေသီ၏ တုံ့ပြန်ချက်ကို အသုံးမပြုနိုင်ပါ။ အဖြေတစ်ခုစီကို ၎င်း၏ `event.executor_id`ဖြင့် သတ်မှတ်နိုင်ရန် workflow ၏ output event များကို stream လုပ်ပါ။ ပြီးစီးသည့် အစီအစဉ်သည် ပြောင်းလဲနိုင်သောကြောင့် တုံ့ပြန်ချက်၏ အစဉ်နေရာပေါ် မူတည်ပြီး အဓိပ္ပာယ်မသတ်မှတ်ပါနှင့်။

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Planner သည် သုတေသီ၏ တွေ့ရှိချက်များကို အသုံးပြုရန် လိုအပ်ပါက fan-out အစား အစဉ်လိုက် edge ကို အသုံးပြုပါ။

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

အစဉ်လိုက်ဂရပ်သည် Planner မလုပ်ဆောင်မီ သုတေသီ၏ ရလဒ်ကို Planner ထံ ပေးပို့သည်။ ပုံစံအတွက် [အစဉ်လိုက် workflow ဥပမာ](#case-2-multi-step-sequential-workflow) ကို ကြည့်ပါ။

#### .NET (C\#) အကောင်အထည်ဖော်မှု လေ့လာဆန်းစစ်ခြင်း

.NET တွင် ဤပုံစံအတွက် ပိုမိုရှင်းလင်းစွာ သတ်မှတ်ရန် လိုအပ်သည်။ စိတ်ကြိုက် executor များ (`ConcurrentStartExecutor` နှင့် `ConcurrentAggregationExecutor`) ကို ဖန်တီး၍ fan-out နှင့် fan-in ယုတ္တိကို ကိုင်တွယ်သည်။

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

// Custom executor to broadcast the message to all agents
public class ConcurrentStartExecutor() : ...
{
    public override async ValueTask HandleAsync(string message, IWorkflowContext context, CancellationToken cancellationToken = default)
    {
        // Send message to all connected agents
        await context.SendMessageAsync(new ChatMessage(ChatRole.User, message));
        // Send a token to start processing
        await context.SendMessageAsync(new TurnToken(emitEvents: true));
    }
}

// Custom executor to collect results
public class ConcurrentAggregationExecutor() : ...
{
    private readonly List<ChatMessage> _messages = [];
    public override async ValueTask HandleAsync(ChatMessage message, IWorkflowContext context, CancellationToken cancellationToken = default)
    {
        this._messages.Add(message);
        // Once both agents have responded, yield the final output
        if (this._messages.Count == 2)
        {
            ...
            await context.YieldOutputAsync(formattedMessages);
        }
    }
}
```

The `WorkflowBuilder` သည် ထို့နောက် `AddFanOutEdge` နှင့် `AddFanInBarrierEdge` ကို အသုံးပြုပြီး ဤစိတ်ကြိုက် executor များနှင့် agent များပါဝင်သော ဂရပ်ကို တည်ဆောက်သည်။

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### ဖြစ်ရပ် ၄៖ အခြေအနေအလိုက် Workflow

အခြေအနေအလိုက် workflow များသည် လမ်းခွဲယုတ္တိကို ထည့်သွင်းပေးပြီး အလယ်အလတ်ရလဒ်များအပေါ် မူတည်ကာ စနစ်ကို မတူညီသော လမ်းကြောင်းများအတိုင်း လုပ်ဆောင်စေသည်။

#### အခြေအနေနောက်ခံ

ဤ workflow သည် နည်းပညာဆိုင်ရာ သင်ခန်းစာတစ်ခု ဖန်တီးခြင်းနှင့် ထုတ်ဝေခြင်းကို အလိုအလျောက်လုပ်ဆောင်သည်။

1.  **Evangelist-Agent**: ပေးထားသော အကြမ်းဖျဉ်းနှင့် URL များအပေါ် အခြေခံ၍ သင်ခန်းစာမူကြမ်းကို ရေးသားသည်။
2.  **ContentReviewer-Agent**: မူကြမ်းကို စစ်ဆေးသည်။ စကားလုံးရေ ၂၀၀ ကျော်ရှိမရှိ စစ်ဆေးသည်။
3.  **အခြေအနေအလိုက် ခွဲထွက်ခြင်း**:
      * **အတည်ပြုပါက (`Yes`)**: Workflow သည် `Publisher-Agent`.
      * **ပယ်ချပါက (`No`)**: workflow ရပ်တန့်ပြီး ပယ်ချရသည့် အကြောင်းရင်းကို ထုတ်ပေးသည်။
4.  **Publisher-Agent**: မူကြမ်းကို အတည်ပြုပါက ဤ agent သည် အကြောင်းအရာကို Markdown ဖိုင်တစ်ခုထဲ သိမ်းဆည်းသည်။

#### Python အကောင်အထည်ဖော်မှု လေ့လာဆန်းစစ်ခြင်း

ဤဥပမာတွင် စိတ်ကြိုက် function တစ်ခုဖြစ်သော `select_targets`ကို အသုံးပြုပြီး အခြေအနေအလိုက် ယုတ္တိကို အကောင်အထည်ဖော်သည်။ ဤ function ကို `add_multi_selection_edge_group` ထံ ပေးပို့ပြီး `review_result` သုံးသပ်သူ၏ ရလဒ်ထဲရှိ field အပေါ် မူတည်၍ workflow ကို လမ်းကြောင်းညွှန်ပေးသည်။

```python
# 04.python-agent-framework-workflow-aifoundry-condition.ipynb

# This function determines the next step based on the review result
def select_targets(review: ReviewResult, target_ids: list[str]) -> list[str]:
    handle_review_id, save_draft_id = target_ids
    if review.review_result == "Yes":
        # If approved, proceed to the 'save_draft' executor
        return [save_draft_id]
    else:
        # If rejected, proceed to the 'handle_review' executor to report failure
        return [handle_review_id]

# The workflow builder uses the selection function for routing
workflow = (
    WorkflowBuilder(
        start_executor=evangelist_agent,
        output_from=[handle_review, publisher_agent],
    )
        .add_edge(evangelist_agent, reviewer_agent)
        .add_edge(reviewer_agent, to_reviewer_result)
        # The multi-selection edge implements the conditional logic
        .add_multi_selection_edge_group(
            to_reviewer_result,
            [handle_review, save_draft],
            selection_func=select_targets,
        )
        .add_edge(save_draft, publisher_agent)
        .build()
)
```

ကဲ့သို့သော စိတ်ကြိုက် executor များကို `to_reviewer_result` အသုံးပြုပြီး agent များ၏ JSON ရလဒ်ကို ခွဲခြမ်းကာ ရွေးချယ်မှု function က စစ်ဆေးနိုင်သည့် ခိုင်မာသော အမျိုးအစားသတ်မှတ်ထားသော object များအဖြစ် ပြောင်းလဲသည်။

#### .NET (C\#) အကောင်အထည်ဖော်မှု လေ့လာဆန်းစစ်ခြင်း

.NET တွင် မူကြမ်းရေးသူသည် project ၏ Grounding with Bing Search ချိတ်ဆက်မှုကို အသုံးပြုသည်။ သုံးသပ်သူ၏ ဖွဲ့စည်းပုံသတ်မှတ်ထားသော တုံ့ပြန်ချက်သည် `ReviewResult`ဖြစ်လာပြီး အမျိုးအစားသတ်မှတ်ထားသော edge အခြေအနေများက Code Interpreter ဖြင့် ထုတ်ဝေသူ သို့မဟုတ် ပြင်ဆင်ရန် အသိပေးချက်ကို ရွေးချယ်သည်။

```csharp
// 04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb

// The workflow is built with conditional edges
var workflow = new WorkflowBuilder(draftExecutor)
            .AddEdge(draftExecutor, contentReviewerExecutor)
            // Add an edge to the publisher only if the review result is "Yes"
            .AddEdge<ReviewResult>(contentReviewerExecutor, publishExecutor, review => review?.Result == "Yes")
            // Add an edge to the reviewer feedback executor if the result is "No"
            .AddEdge<ReviewResult>(contentReviewerExecutor, sendReviewerExecutor, review => review?.Result == "No")
            .WithOutputFrom(publishExecutor, sendReviewerExecutor)
            .Build();
```

သာလျှင် `Yes` သို့ ရောက်ရှိသည် `publishExecutor`; `No` က ပြင်ဆင်ရန်အတွက် အကြောင်းရင်းနှင့် မူကြမ်းကို ပြန်ပို့သည်။ သုံးသပ်သူ executor သည် အခြားတန်ဖိုးအားလုံးကို ပယ်ချသည်။

## နိဂုံးချုပ်

Microsoft Agent Framework Workflow သည် ရှုပ်ထွေးသော multi-agent စနစ်များကို orchestration လုပ်ရန် ခိုင်မာပြီး လိုက်လျောညီထွေရှိသော အခြေခံအုတ်မြစ်ကို ပေးသည်။ ၎င်း၏ ဂရပ်အခြေပြု ဗိသုကာနှင့် အဓိကအစိတ်အပိုင်းများကို အသုံးချခြင်းဖြင့် developer များသည် Python နှင့် .NET နှစ်မျိုးလုံးတွင် အဆင့်မြင့် workflow များကို ဒီဇိုင်းဆွဲ၍ အကောင်အထည်ဖော်နိုင်သည်။ သင့်အက်ပ်တွင် ရိုးရှင်းသော အစဉ်လိုက်လုပ်ဆောင်မှု၊ အပြိုင်လုပ်ဆောင်မှု သို့မဟုတ် အခြေအနေအလိုက် ပြောင်းလဲသည့် ယုတ္တိလိုအပ်သည်ဖြစ်စေ framework သည် အစွမ်းထက်ပြီး တိုးချဲ့နိုင်ကာ အမျိုးအစားလုံခြုံသော AI ဖြေရှင်းချက်များ တည်ဆောက်ရန် ကိရိယာများကို ပေးထားသည်။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->