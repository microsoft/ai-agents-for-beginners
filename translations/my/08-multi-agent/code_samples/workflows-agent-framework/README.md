# Microsoft Agent Framework Workflow ဖြင့် Multi-Agent အက်ပလီကေးရှင်းများ တည်ဆောက်ခြင်း

ဤသင်ခန်းစာတွင် Microsoft Agent Framework ကို အသုံးပြု၍ multi-agent အက်ပလီကေးရှင်းများကို နားလည်ပြီး တည်ဆောက်ပုံကို လမ်းညွှန်ပေးပါမည်။ multi-agent စနစ်များ၏ အဓိကသဘောတရားများကို လေ့လာပြီး၊ framework ၏ Workflow အစိတ်အပိုင်း၏ ဗိသုကာဒီဇိုင်းကို နက်နက်ရှိုင်းရှိုင်း ကြည့်ရှုကာ၊ workflow ပုံစံအမျိုးမျိုးအတွက် Python နှင့် .NET နှစ်မျိုးလုံးမှ လက်တွေ့ဥပမာများကို လေ့လာသွားပါမည်။

### conditional workflow အတွက် Microsoft Foundry ကြိုတင်လိုအပ်ချက်များ

Lesson 8 conditional workflow အတွက် Responses API၊ structured output နှင့် နမူနာ၏ built-in tools များကို ပံ့ပိုးသည့် deployment ပါဝင်သော Foundry project တစ်ခု လိုအပ်ပါသည်။ ထို့အပြင် project နှင့် ချိတ်ဆက်ထားသော အခပေး **Grounding with Bing Search** အရင်းအမြစ်တစ်ခုလည်း လိုအပ်ပါသည်။ လက်မှတ်ထိုးဝင်ထားသော identity တွင် project အတွက် **Foundry User** အခွင့်အရေးနှင့် Bing connection ကို အသုံးပြုခွင့်ရှိရပါမည်။ connection ကို ဖန်တီးရန် သို့မဟုတ် ပြောင်းလဲရန် **Foundry Project Manager** ရှိသော project administrator ကို တောင်းဆိုပါ။ Azure တွင် sign-in ဝင်ခြင်းနှင့် connection စနစ်ထည့်သွင်းခြင်းအတွက် [Course Setup](../../../00-course-setup/README.md) ကို လိုက်နာပါ။

## 1\. Multi-Agent စနစ်များကို နားလည်ခြင်း

AI Agent ဆိုသည်မှာ စံ Large Language Model (LLM) တစ်ခု၏ စွမ်းဆောင်ရည်ထက် ကျော်လွန်သော စနစ်တစ်ခုဖြစ်သည်။ ၎င်းသည် ပတ်ဝန်းကျင်ကို သိမြင်နိုင်ပြီး၊ ဆုံးဖြတ်ချက်များချကာ၊ သတ်မှတ်ထားသော ပန်းတိုင်များကို ရရှိရန် လုပ်ဆောင်ချက်များကို လုပ်ဆောင်နိုင်သည်။ multi-agent စနစ်တစ်ခုတွင် အေးဂျင့်အများအပြားက ပူးပေါင်းဆောင်ရွက်ခြင်းဖြင့် အေးဂျင့်တစ်ခုတည်းက ကိုယ်တိုင်ဖြေရှင်းရန် ခက်ခဲမည့် သို့မဟုတ် မဖြစ်နိုင်မည့် ပြဿနာတစ်ခုကို ဖြေရှင်းကြသည်။

### အသုံးများသော အက်ပလီကေးရှင်းအခြေအနေများ

  * **ရှုပ်ထွေးသော ပြဿနာဖြေရှင်းခြင်း**: ကြီးမားသောလုပ်ငန်းတာဝန်တစ်ခု (ဥပမာ၊ ကုမ္ပဏီတစ်ခုလုံးအတွက် ပွဲတစ်ခု စီစဉ်ခြင်း) ကို အထူးပြုထားသော အေးဂျင့်များ (ဥပမာ၊ ဘတ်ဂျက်အေးဂျင့်၊ ထောက်ပံ့ပို့ဆောင်ရေးအေးဂျင့်၊ စျေးကွက်ရှာဖွေရေးအေးဂျင့်) က ကိုင်တွယ်သည့် လုပ်ငန်းငယ်များအဖြစ် ခွဲခြမ်းခြင်း။
  * **Virtual Assistant များ**: အဓိက assistant အေးဂျင့်တစ်ခုက အချိန်ဇယားဆွဲခြင်း၊ သုတေသနပြုခြင်းနှင့် ကြိုတင်မှာယူခြင်းကဲ့သို့သော အလုပ်များကို အခြားအထူးပြုအေးဂျင့်များထံ လွှဲအပ်ခြင်း။
  * **အလိုအလျောက် အကြောင်းအရာဖန်တီးခြင်း**: အေးဂျင့်တစ်ခုက အကြောင်းအရာမူကြမ်းရေးသားပြီး၊ နောက်တစ်ခုက တိကျမှုနှင့် လေသံကို စစ်ဆေးကာ၊ တတိယတစ်ခုက ထုတ်ဝေသည့် workflow တစ်ခု။

### Multi-Agent ပုံစံများ

multi-agent စနစ်များကို အပြန်အလှန်လုပ်ဆောင်ပုံကို သတ်မှတ်ပေးသော ပုံစံအမျိုးမျိုးဖြင့် ဖွဲ့စည်းနိုင်သည်-

  * **အစဉ်လိုက်**: အေးဂျင့်များသည် ထုတ်လုပ်ရေးလိုင်းတစ်ခုကဲ့သို့ ကြိုတင်သတ်မှတ်ထားသော အစီအစဉ်အတိုင်း အလုပ်လုပ်ကြသည်။ အေးဂျင့်တစ်ခု၏ အထွက်သည် နောက်တစ်ခု၏ အဝင်ဖြစ်လာသည်။
  * **တစ်ပြိုင်နက်တည်း**: အေးဂျင့်များသည် လုပ်ငန်းတစ်ခု၏ မတူညီသော အပိုင်းများကို အပြိုင်လုပ်ဆောင်ကြပြီး၊ အဆုံးတွင် ရလဒ်များကို စုစည်းကြသည်။
  * **အခြေအနေအလိုက်**: အေးဂျင့်တစ်ခု၏ အထွက်အပေါ်မူတည်၍ workflow သည် မတူညီသော လမ်းကြောင်းများအတိုင်း လုပ်ဆောင်သည်။ if-then-else ကြေညာချက်နှင့် ဆင်တူသည်။

## 2\. Microsoft Agent Framework Workflow ဗိသုကာဒီဇိုင်း

Agent Framework ၏ workflow စနစ်သည် အေးဂျင့်အများအပြားအကြား ရှုပ်ထွေးသော အပြန်အလှန်လုပ်ဆောင်မှုများကို စီမံခန့်ခွဲရန် ဒီဇိုင်းထုတ်ထားသော အဆင့်မြင့် orchestration engine တစ်ခုဖြစ်သည်။ ၎င်းကို [Pregel ပုံစံ execution model](https://kowshik.github.io/JPregel/pregel_paper.pdf) ကို အသုံးပြုသည့် ဂရပ်အခြေပြု ဗိသုကာဒီဇိုင်းပေါ်တွင် တည်ဆောက်ထားပြီး၊ လုပ်ဆောင်မှုများကို "superstep" ဟုခေါ်သော ထပ်တူညီစေထားသည့် အဆင့်များအလိုက် ဆောင်ရွက်သည်။

### အဓိကအစိတ်အပိုင်းများ

ဗိသုကာဒီဇိုင်းတွင် အဓိကအစိတ်အပိုင်း သုံးခု ပါဝင်သည်-

1.  **Executors**: ၎င်းတို့သည် အခြေခံလုပ်ဆောင်မှုယူနစ်များဖြစ်သည်။ ကျွန်ုပ်တို့၏ဥပမာများတွင် `Agent` သည် executor အမျိုးအစားတစ်ခုဖြစ်သည်။ executor တစ်ခုစီတွင် လက်ခံရရှိသော မက်ဆေ့ချ်အမျိုးအစားအပေါ်မူတည်၍ အလိုအလျောက်ခေါ်ယူသည့် message handler အများအပြား ရှိနိုင်သည်။
2.  **Edges**: ၎င်းတို့သည် executor များအကြား မက်ဆေ့ချ်များသွားလာသည့် လမ်းကြောင်းကို သတ်မှတ်ပေးသည်။ Edge များတွင် အခြေအနေများ ပါဝင်နိုင်သောကြောင့် workflow ဂရပ်တစ်လျှောက် အချက်အလက်များကို အဆင့်အလိုက် လမ်းကြောင်းပြောင်းပို့နိုင်သည်။
3.  **Workflow**: ဤအစိတ်အပိုင်းသည် လုပ်ငန်းစဉ်တစ်ခုလုံးကို orchestration လုပ်ပြီး executor များ၊ edge များနှင့် အကောင်အထည်ဖော်မှု၏ စီးဆင်းပုံတစ်ခုလုံးကို စီမံခန့်ခွဲသည်။ မက်ဆေ့ချ်များကို မှန်ကန်သောအစီအစဉ်အတိုင်း လုပ်ဆောင်ကြောင်း သေချာစေပြီး၊ စောင့်ကြည့်လေ့လာနိုင်ရန် event များကို ထုတ်လွှင့်ပေးသည်။

*workflow စနစ်၏ အဓိကအစိတ်အပိုင်းများကို ဖော်ပြသည့် ပုံကြမ်း။*

ဤဖွဲ့စည်းပုံသည် အစဉ်လိုက်ချိတ်ဆက်မှု၊ အပြိုင်လုပ်ဆောင်မှုအတွက် fan-out/fan-in နှင့် အခြေအနေအလိုက် စီးဆင်းမှုများအတွက် switch-case logic ကဲ့သို့သော အခြေခံပုံစံများကို အသုံးပြု၍ ခိုင်မာပြီး တိုးချဲ့နိုင်သော အက်ပလီကေးရှင်းများကို တည်ဆောက်နိုင်စေသည်။

## 3\. လက်တွေ့ဥပမာများနှင့် ကုဒ်ခွဲခြမ်းစိတ်ဖြာခြင်း

ယခု framework ကို အသုံးပြု၍ workflow ပုံစံအမျိုးမျိုးကို အကောင်အထည်ဖော်ပုံကို လေ့လာကြပါစို့။ ဥပမာတစ်ခုစီအတွက် Python နှင့် .NET ကုဒ်နှစ်မျိုးလုံးကို ကြည့်ရှုပါမည်။

### Case 1: အခြေခံ အစဉ်လိုက် Workflow

ဤသည်မှာ အရိုးရှင်းဆုံးပုံစံဖြစ်ပြီး၊ အေးဂျင့်တစ်ခု၏ အထွက်ကို နောက်အေးဂျင့်တစ်ခုထံ တိုက်ရိုက်ပေးပို့သည်။ ကျွန်ုပ်တို့၏အခြေအနေတွင် ခရီးသွားအကြံပြုချက်ပေးသည့် ဟိုတယ် `FrontDesk` အေးဂျင့်တစ်ခု ပါဝင်ပြီး၊ ထိုအကြံပြုချက်ကို `Concierge` အေးဂျင့်က ပြန်လည်သုံးသပ်သည်။

*အခြေခံ FrontDesk -\> Concierge workflow ၏ ပုံကြမ်း။*

#### အခြေအနေနောက်ခံ

ခရီးသွားတစ်ဦးက ပါရီမြို့ရှိ နေရာတစ်ခုကို အကြံပြုပေးရန် တောင်းဆိုသည်။

1.  အတိုချုံးဖြေဆိုရန် ဒီဇိုင်းထုတ်ထားသော `FrontDesk` အေးဂျင့်က Louvre Museum သို့ သွားရောက်လည်ပတ်ရန် အကြံပြုသည်။
2.  စစ်မှန်သော အတွေ့အကြုံများကို ဦးစားပေးသော `Concierge` အေးဂျင့်သည် ဤအကြံပြုချက်ကို လက်ခံရရှိသည်။ ၎င်းက အကြံပြုချက်ကို ပြန်လည်သုံးသပ်ပြီး ဒေသခံများပိုမိုသွားလာသည့်၊ ခရီးသွားများသိပ်မများသော အခြားရွေးချယ်စရာတစ်ခုကို အကြံပြုကာ အကြံပြုချက်ပေးသည်။

#### Python အကောင်အထည်ဖော်မှုကို ခွဲခြမ်းစိတ်ဖြာခြင်း

Python ဥပမာတွင် အရင်ဆုံး သတ်မှတ်ညွှန်ကြားချက်များပါဝင်သော အေးဂျင့်နှစ်ခုကို သတ်မှတ်ပြီး ဖန်တီးပါသည်။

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

ထို့နောက် ဂရပ်တည်ဆောက်ရန် `WorkflowBuilder` ကို အသုံးပြုသည်။ `front_desk_agent` ကို စတင်ရာနေရာအဖြစ် သတ်မှတ်ပြီး၊ ၎င်း၏အထွက်ကို `reviewer_agent` နှင့် ချိတ်ဆက်ရန် edge တစ်ခု ဖန်တီးသည်။

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

နောက်ဆုံးတွင် ကနဦးအသုံးပြုသူ prompt ဖြင့် workflow ကို အကောင်အထည်ဖော်သည်။

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) အကောင်အထည်ဖော်မှုကို ခွဲခြမ်းစိတ်ဖြာခြင်း

.NET အကောင်အထည်ဖော်မှုသည် အလွန်ဆင်တူသော ယုတ္တိဗေဒကို လိုက်နာသည်။ ပထမဦးစွာ အေးဂျင့်များ၏ အမည်များနှင့် ညွှန်ကြားချက်များအတွက် constant များကို သတ်မှတ်သည်။

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET အေးဂျင့်များသည် Microsoft Foundry project မှ model-backed Responses client တစ်ခုကို မျှဝေသုံးစွဲသည်။ `WorkflowBuilder` သည် front desk ၏ အကြံပြုချက်ကို reviewer ထံ လမ်းကြောင်းပြောင်းပို့သည်။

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

ထို့နောက် အသုံးပြုသူ၏ မက်ဆေ့ချ်ဖြင့် workflow ကို လုပ်ဆောင်ပြီး ရလဒ်များကို stream အဖြစ် ပြန်ပို့သည်။

### Case 2: အဆင့်များစွာပါ အစဉ်လိုက် Workflow

ဤပုံစံသည် အေးဂျင့်များ ပိုမိုပါဝင်စေရန် အခြေခံအစဉ်လိုက်လုပ်ဆောင်မှုကို တိုးချဲ့ထားသည်။ အဆင့်များစွာဖြင့် ပြုပြင်မွမ်းမံခြင်း သို့မဟုတ် ပြောင်းလဲခြင်း လိုအပ်သော လုပ်ငန်းစဉ်များအတွက် သင့်တော်သည်။

#### အခြေအနေနောက်ခံ

အသုံးပြုသူတစ်ဦးက ဧည့်ခန်းပုံတစ်ပုံ ပေးပို့ပြီး ပရိဘောဂဈေးနှုန်းကို တောင်းဆိုသည်။

1.  **Sales-Agent**: ပုံထဲရှိ ပရိဘောဂပစ္စည်းများကို ခွဲခြားသတ်မှတ်ပြီး စာရင်းတစ်ခု ဖန်တီးသည်။
2.  **Price-Agent**: ပစ္စည်းစာရင်းကို လက်ခံပြီး ဘတ်ဂျက်၊ အလယ်အလတ်နှင့် ပရီမီယံ ရွေးချယ်စရာများအပါအဝင် အသေးစိတ်ဈေးနှုန်းခွဲခြမ်းချက်ကို ပေးသည်။
3.  **Quote-Agent**: ဈေးနှုန်းများထည့်သွင်းထားသော စာရင်းကို လက်ခံပြီး Markdown ဖြင့် တရားဝင်ဈေးနှုန်းကမ်းလှမ်းလွှာစာတမ်းအဖြစ် ပုံစံချသည်။

*Sales -\> Price -\> Quote workflow ၏ ပုံကြမ်း။*

#### Python အကောင်အထည်ဖော်မှုကို ခွဲခြမ်းစိတ်ဖြာခြင်း

အထူးပြုအခန်းကဏ္ဍတစ်ခုစီရှိသော အေးဂျင့်သုံးခုကို သတ်မှတ်ထားသည်။ ကွင်းဆက်တစ်ခု ဖန်တီးရန် `add_edge` ကို အသုံးပြုပြီး workflow ကို တည်ဆောက်သည်- `sales_agent` -\> `price_agent` -\> `quote_agent`။

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

အဝင်သည် စာသားနှင့် ပုံ URI နှစ်ခုလုံး ပါဝင်သော `ChatMessage` ဖြစ်သည်။ နောက်ဆုံးဈေးနှုန်းကမ်းလှမ်းလွှာကို ထုတ်ပေးသည်အထိ အေးဂျင့်တစ်ခုစီ၏ အထွက်ကို အစဉ်လိုက် နောက်အေးဂျင့်ထံ ပေးပို့ခြင်းကို framework က ကိုင်တွယ်ပေးသည်။

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# The user message contains both text and an image
message = ChatMessage(
        role=Role.USER,
        contents=[
            TextContent(text="Please find the relevant furniture..."),
            DataContent(uri=image_uri, media_type="image/png")
        ]
)

# Run the workflow
events = await workflow.run(message)
```

#### .NET (C\#) အကောင်အထည်ဖော်မှုကို ခွဲခြမ်းစိတ်ဖြာခြင်း

.NET ဥပမာသည် Python ဗားရှင်းနှင့် ဆင်တူသည်။ အေးဂျင့်သုံးခု (`salesAgent`, `priceAgent`, `quoteAgent`) ကို ဖန်တီးထားသည်။ `WorkflowBuilder` က ၎င်းတို့ကို အစဉ်လိုက် ချိတ်ဆက်ပေးသည်။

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

အသုံးပြုသူ၏ မက်ဆေ့ချ်ကို ပုံဒေတာ (bytes အဖြစ်) နှင့် စာသား prompt နှစ်မျိုးလုံးဖြင့် တည်ဆောက်ထားသည်။ `InProcessExecution.RunStreamingAsync` method က workflow ကို စတင်လုပ်ဆောင်စေပြီး၊ နောက်ဆုံးအထွက်ကို stream မှ ရယူသည်။

### Case 3: တစ်ပြိုင်နက်တည်း Workflow

အချိန်ကုန်သက်သာစေရန် လုပ်ငန်းများကို တစ်ပြိုင်နက်လုပ်ဆောင်နိုင်သည့်အခါ ဤပုံစံကို အသုံးပြုသည်။ ၎င်းတွင် အေးဂျင့်များစွာထံ "fan-out" လုပ်ပို့ခြင်းနှင့် ရလဒ်များကို စုစည်းရန် "fan-in" လုပ်ခြင်း ပါဝင်သည်။

#### အခြေအနေနောက်ခံ

အသုံးပြုသူတစ်ဦးက Seattle သို့ ခရီးစဉ်တစ်ခု စီစဉ်ပေးရန် တောင်းဆိုသည်။

1.  **Dispatcher (Fan-Out)**: အသုံးပြုသူ၏ တောင်းဆိုချက်ကို အေးဂျင့်နှစ်ခုထံ တစ်ချိန်တည်း ပေးပို့သည်။
2.  **Researcher-Agent**: ဒီဇင်ဘာလအတွင်း Seattle သို့ ခရီးသွားရန်အတွက် ဆွဲဆောင်မှုရှိသောနေရာများ၊ ရာသီဥတုနှင့် အဓိကစဉ်းစားရမည့်အချက်များကို သုတေသနပြုသည်။
3.  **Plan-Agent**: နေ့ရက်အလိုက် အသေးစိတ်ခရီးစဉ်အစီအစဉ်တစ်ခုကို သီးခြားဖန်တီးသည်။
4.  **Aggregator (Fan-In)**: သုတေသီနှင့် ခရီးစဉ်စီစဉ်သူတို့၏ အထွက်များကို စုစည်းကာ နောက်ဆုံးရလဒ်အဖြစ် အတူတကွ တင်ပြသည်။

*Researcher နှင့် Planner တို့၏ တစ်ပြိုင်နက်တည်း workflow ပုံကြမ်း။*

#### Python အကောင်အထည်ဖော်မှုကို ခွဲခြမ်းစိတ်ဖြာခြင်း

notebook သည် တူညီသောတောင်းဆိုချက်ကို အေးဂျင့်နှစ်ခုလုံးထံ ပေးပို့ရန် `InputDispatcher` executor ကို အသုံးပြုသည်။ ထို့နောက် `WorkflowBuilder` သည် ထိုမက်ဆေ့ချ်ကို fan-out လုပ်ပို့ပြီး အေးဂျင့်နှစ်ခုလုံးကို output executor များအဖြစ် သတ်မှတ်သည်-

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

အေးဂျင့်နှစ်ခုလုံးသည် မူရင်းတောင်းဆိုချက်ကို သီးခြားလက်ခံရရှိကြသည်။ planner သည် ထိုတောင်းဆိုချက်မှ ခရီးစဉ်အစီအစဉ်ကို ဖန်တီးသည်၊ ဤဂရပ်တွင် သုတေသီ၏ တုံ့ပြန်ချက်ကို အသုံးမပြုနိုင်ပါ။ အဖြေတစ်ခုစီကို ၎င်း၏ `event.executor_id` ဖြင့် အညွှန်းတပ်နိုင်ရန် workflow ၏ output event များကို stream လုပ်ပါ။ ပြီးဆုံးသည့်အစီအစဉ်သည် ကွဲပြားနိုင်သောကြောင့် တုံ့ပြန်ချက်၏ နေရာအထားအပေါ်မူတည်၍ အဓိပ္ပာယ်မသတ်မှတ်ပါနှင့်။

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

planner က သုတေသီ၏ တွေ့ရှိချက်များကို အသုံးပြုရမည်ဆိုပါက fan-out အစား အစဉ်လိုက် edge ကို အသုံးပြုပါ-

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

အစဉ်လိုက်ဂရပ်သည် planner မလုပ်ဆောင်မီ သုတေသီ၏ အထွက်ကို planner ထံ ပေးပို့သည်။ ဤပုံစံအတွက် [အစဉ်လိုက် workflow ဥပမာ](#case-2-multi-step-sequential-workflow) ကို ကြည့်ပါ။

#### .NET (C\#) အကောင်အထည်ဖော်မှုကို ခွဲခြမ်းစိတ်ဖြာခြင်း

.NET တွင် ဤပုံစံကို ပိုမိုရှင်းလင်းစွာ သတ်မှတ်ရန် လိုအပ်သည်။ fan-out နှင့် fan-in ယုတ္တိဗေဒကို ကိုင်တွယ်ရန် custom executor များ (`ConcurrentStartExecutor` နှင့် `ConcurrentAggregationExecutor`) ကို ဖန်တီးသည်။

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

ထို့နောက် `WorkflowBuilder` သည် ဤ custom executor များနှင့် အေးဂျင့်များပါဝင်သော ဂရပ်ကို တည်ဆောက်ရန် `AddFanOutEdge` နှင့် `AddFanInBarrierEdge` ကို အသုံးပြုသည်။

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Case 4: အခြေအနေအလိုက် Workflow

အခြေအနေအလိုက် workflow များတွင် branching logic ကို ထည့်သွင်းထားပြီး၊ အလယ်အလတ်ရလဒ်များအပေါ်မူတည်၍ စနစ်က မတူညီသော လမ်းကြောင်းများကို လိုက်နိုင်စေသည်။

#### အခြေအနေနောက်ခံ

ဤ workflow သည် နည်းပညာသင်ခန်းစာတစ်ခု ဖန်တီးခြင်းနှင့် ထုတ်ဝေခြင်းကို အလိုအလျောက် လုပ်ဆောင်ပေးသည်။

1.  **Evangelist-Agent**: ပေးထားသော အကြမ်းဖျဉ်းအစီအစဉ်နှင့် URL များအပေါ် အခြေခံ၍ သင်ခန်းစာမူကြမ်းတစ်ခု ရေးသားသည်။
2.  **ContentReviewer-Agent**: မူကြမ်းကို ပြန်လည်သုံးသပ်သည်။ စကားလုံးအရေအတွက်သည် စကားလုံး 200 ကျော်မကျော် စစ်ဆေးသည်။
3.  **အခြေအနေအလိုက် ခွဲထွက်မှု**:
      * **အတည်ပြုလျှင် (`Yes`)**: workflow သည် `Publisher-Agent` သို့ ဆက်လက်လုပ်ဆောင်သည်။
      * **ပယ်ချလျှင် (`No`)**: workflow ရပ်တန့်ပြီး ပယ်ချရသည့်အကြောင်းရင်းကို အထွက်ပေးသည်။
4.  **Publisher-Agent**: မူကြမ်းကို အတည်ပြုပါက ဤအေးဂျင့်သည် အကြောင်းအရာကို Markdown ဖိုင်တစ်ခုတွင် သိမ်းဆည်းသည်။

#### Python အကောင်အထည်ဖော်မှုကို ခွဲခြမ်းစိတ်ဖြာခြင်း

ဤဥပမာတွင် အခြေအနေအလိုက် ယုတ္တိဗေဒကို အကောင်အထည်ဖော်ရန် custom function တစ်ခုဖြစ်သော `select_targets` ကို အသုံးပြုသည်။ ဤ function ကို `add_multi_selection_edge_group` ထံ ပေးပို့ပြီး၊ reviewer ၏ အထွက်မှ `review_result` field ကို အခြေခံ၍ workflow ကို လမ်းညွှန်သည်။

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
    WorkflowBuilder()
        .set_start_executor(evangelist_agent)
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

`to_reviewer_result` ကဲ့သို့သော custom executor များကို အေးဂျင့်များထံမှ JSON အထွက်ကို ခွဲခြမ်းဖတ်ရှုပြီး selection function က စစ်ဆေးနိုင်သော strongly-typed object များအဖြစ် ပြောင်းလဲရန် အသုံးပြုသည်။

#### .NET (C\#) အကောင်အထည်ဖော်မှုကို ခွဲခြမ်းစိတ်ဖြာခြင်း

.NET တွင် မူကြမ်းရေးသူသည် project ၏ Grounding with Bing Search connection ကို အသုံးပြုသည်။ reviewer ၏ structured response သည် `ReviewResult` ဖြစ်လာပြီး၊ typed edge condition များက Code Interpreter publisher သို့မဟုတ် ပြင်ဆင်ရန်အကြောင်းကြားချက်ကို ရွေးချယ်သည်။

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

`Yes` တစ်ခုတည်းသာ `publishExecutor` သို့ ရောက်ရှိသည်။ `No` သည် ပြင်ဆင်ရန်အတွက် အကြောင်းရင်းနှင့် မူကြမ်းကို ပြန်ပို့သည်။ review executor သည် အခြားမည်သည့်တန်ဖိုးကိုမဆို ပယ်ချသည်။

## နိဂုံးချုပ်

Microsoft Agent Framework Workflow သည် ရှုပ်ထွေးသော multi-agent စနစ်များကို orchestration လုပ်ရန် ခိုင်မာပြီး လိုက်လျောညီထွေရှိသော အခြေခံအုတ်မြစ်ကို ပံ့ပိုးပေးသည်။ ၎င်း၏ ဂရပ်အခြေပြု ဗိသုကာဒီဇိုင်းနှင့် အဓိကအစိတ်အပိုင်းများကို အသုံးချခြင်းဖြင့် developer များသည် Python နှင့် .NET နှစ်မျိုးလုံးတွင် ရှုပ်ထွေးသော workflow များကို ဒီဇိုင်းရေးဆွဲပြီး အကောင်အထည်ဖော်နိုင်သည်။ သင့်အက်ပလီကေးရှင်းတွင် ရိုးရှင်းသော အစဉ်လိုက်လုပ်ဆောင်မှု၊ အပြိုင်လုပ်ဆောင်မှု သို့မဟုတ် အခြေအနေအလိုက် ပြောင်းလဲနိုင်သော ယုတ္တိဗေဒတို့အနက် မည်သည့်အရာ လိုအပ်သည်ဖြစ်စေ framework သည် အစွမ်းထက်ပြီး တိုးချဲ့နိုင်ကာ type-safe ဖြစ်သော AI-powered ဖြေရှင်းနည်းများကို တည်ဆောက်ရန် ကိရိယာများကို ပံ့ပိုးပေးသည်။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->