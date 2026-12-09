# Microsoft Agent Framework Workflow کے ساتھ ملٹی ایجنٹ ایپلی کیشنز بنانا

یہ ٹیوٹوریل Microsoft Agent Framework کا استعمال کرتے ہوئے ملٹی ایجنٹ ایپلی کیشنز کو سمجھنے اور بنانے میں آپ کی رہنمائی کرے گا۔ ہم ملٹی ایجنٹ سسٹمز کے بنیادی تصورات کا جائزہ لیں گے، فریم ورک کے Workflow جزو کے آرکیٹیکچر کو تفصیل سے سمجھیں گے، اور Python اور .NET دونوں میں مختلف ورک فلو پیٹرنز کی عملی مثالوں سے گزریں گے۔

### مشروط ورک فلو کے لیے Microsoft Foundry کے تقاضے

Lesson 8 کے مشروط ورک فلو کے لیے ایسا Foundry پروجیکٹ درکار ہے جس میں ایسی ڈیپلائمنٹ موجود ہو جو Responses API، structured output، اور نمونے کے built-in tools کو سپورٹ کرتی ہو۔ اس کے لیے ایک بامعاوضہ **Grounding with Bing Search** وسیلہ بھی درکار ہے جو پروجیکٹ سے منسلک ہو۔ سائن اِن شدہ شناخت کے پاس پروجیکٹ پر **Foundry User** کا کردار اور Bing کنکشن استعمال کرنے کی اجازت ہونی چاہیے۔ کنکشن بنانے یا تبدیل کرنے کے لیے **Foundry Project Manager** کے حامل پروجیکٹ ایڈمنسٹریٹر سے کہیں۔ Azure میں سائن اِن اور کنکشن سیٹ اپ کے لیے [کورس سیٹ اپ](../../../00-course-setup/README.md) کی پیروی کریں۔

## 1\. ملٹی ایجنٹ سسٹمز کو سمجھنا

AI ایجنٹ ایک ایسا نظام ہے جو معیاری Large Language Model (LLM) کی صلاحیتوں سے آگے بڑھ کر کام کرتا ہے۔ یہ اپنے ماحول کا ادراک کر سکتا ہے، فیصلے کر سکتا ہے اور مخصوص مقاصد حاصل کرنے کے لیے اقدامات کر سکتا ہے۔ ملٹی ایجنٹ سسٹم میں ایسے کئی ایجنٹ مسئلہ حل کرنے کے لیے تعاون کرتے ہیں جسے کسی ایک ایجنٹ کے لیے تنہا حل کرنا مشکل یا ناممکن ہو۔

### عام ایپلی کیشن کے منظرنامے

  * **پیچیدہ مسائل کا حل**: کسی بڑے کام (مثلاً کمپنی گیر تقریب کی منصوبہ بندی) کو چھوٹے ذیلی کاموں میں تقسیم کرنا، جنہیں مخصوص ایجنٹ سنبھالتے ہیں (مثلاً بجٹ ایجنٹ، لاجسٹکس ایجنٹ، مارکیٹنگ ایجنٹ)۔
  * **ورچوئل اسسٹنٹس**: ایک بنیادی اسسٹنٹ ایجنٹ، شیڈولنگ، تحقیق اور بکنگ جیسے کام دوسرے مخصوص ایجنٹس کو سونپتا ہے۔
  * **خودکار مواد کی تخلیق**: ایسا ورک فلو جس میں ایک ایجنٹ مواد کا مسودہ تیار کرتا ہے، دوسرا اس کی درستگی اور انداز کا جائزہ لیتا ہے، اور تیسرا اسے شائع کرتا ہے۔

### ملٹی ایجنٹ پیٹرنز

ملٹی ایجنٹ سسٹمز کو کئی پیٹرنز میں منظم کیا جا سکتا ہے، جو طے کرتے ہیں کہ وہ ایک دوسرے کے ساتھ کیسے تعامل کرتے ہیں:

  * **ترتیبی**: ایجنٹس پہلے سے طے شدہ ترتیب میں کام کرتے ہیں، جیسے اسمبلی لائن۔ ایک ایجنٹ کا آؤٹ پٹ اگلے ایجنٹ کا اِن پٹ بن جاتا ہے۔
  * **بیک وقت**: ایجنٹس کسی کام کے مختلف حصوں پر متوازی طور پر کام کرتے ہیں، اور ان کے نتائج کو آخر میں یکجا کیا جاتا ہے۔
  * **مشروط**: ورک فلو ایجنٹ کے آؤٹ پٹ کی بنیاد پر مختلف راستے اختیار کرتا ہے، بالکل if-then-else بیان کی طرح۔

## 2\. Microsoft Agent Framework Workflow کا آرکیٹیکچر

Agent Framework کا ورک فلو سسٹم ایک جدید آرکیسٹریشن انجن ہے جو متعدد ایجنٹس کے درمیان پیچیدہ تعاملات کو منظم کرنے کے لیے بنایا گیا ہے۔ یہ گراف پر مبنی آرکیٹیکچر پر قائم ہے جو [Pregel طرز کا execution model](https://kowshik.github.io/JPregel/pregel_paper.pdf) استعمال کرتا ہے، جہاں پروسیسنگ ہم آہنگ مراحل میں ہوتی ہے جنہیں "supersteps" کہا جاتا ہے۔

### بنیادی اجزا

آرکیٹیکچر تین اہم حصوں پر مشتمل ہے:

1.  **ایگزیکیوٹرز**: یہ بنیادی پروسیسنگ یونٹس ہیں۔ ہماری مثالوں میں، `Agent` ایک قسم کا ایگزیکیوٹر ہے۔ ہر ایگزیکیوٹر میں متعدد میسج ہینڈلرز ہو سکتے ہیں، جو موصول ہونے والے پیغام کی قسم کے مطابق خودکار طور پر چلائے جاتے ہیں۔
2.  **ایجز**: یہ ایگزیکیوٹرز کے درمیان پیغامات کے راستے متعین کرتی ہیں۔ ایجز میں شرائط شامل ہو سکتی ہیں، جو ورک فلو گراف میں معلومات کی متحرک روٹنگ کی اجازت دیتی ہیں۔
3.  **Workflow**: یہ جزو پورے عمل کی آرکیسٹریشن کرتا ہے، ایگزیکیوٹرز، ایجز اور عمل کے مجموعی بہاؤ کا انتظام کرتا ہے۔ یہ یقینی بناتا ہے کہ پیغامات درست ترتیب میں پروسیس ہوں اور قابلِ مشاہدہ ہونے کے لیے ایونٹس کو اسٹریم کرتا ہے۔

*ورک فلو سسٹم کے بنیادی اجزا کا خاکہ۔*

یہ ساخت بنیادی پیٹرنز، جیسے ترتیبی زنجیروں، متوازی پروسیسنگ کے لیے fan-out/fan-in، اور مشروط بہاؤ کے لیے switch-case منطق کا استعمال کرتے ہوئے مضبوط اور قابلِ توسیع ایپلی کیشنز بنانے کی سہولت دیتی ہے۔

## 3\. عملی مثالیں اور کوڈ کا تجزیہ

اب، آئیے دیکھتے ہیں کہ فریم ورک کا استعمال کرتے ہوئے ورک فلو کے مختلف پیٹرنز کیسے نافذ کیے جائیں۔ ہم ہر مثال کے لیے Python اور .NET دونوں کا کوڈ دیکھیں گے۔

### مثال 1: بنیادی ترتیبی ورک فلو

یہ سب سے سادہ پیٹرن ہے، جس میں ایک ایجنٹ کا آؤٹ پٹ براہِ راست دوسرے ایجنٹ کو بھیجا جاتا ہے۔ ہمارے منظرنامے میں ہوٹل کا `FrontDesk` ایجنٹ سفر کی ایک تجویز دیتا ہے، جس کا پھر `Concierge` ایجنٹ جائزہ لیتا ہے۔

*بنیادی FrontDesk -\> Concierge ورک فلو کا خاکہ۔*

#### منظرنامے کا پس منظر

ایک مسافر پیرس میں گھومنے پھرنے کے لیے تجویز مانگتا ہے۔

1.  `FrontDesk` ایجنٹ، جسے مختصر جواب دینے کے لیے بنایا گیا ہے، لوور میوزیم دیکھنے کا مشورہ دیتا ہے۔
2.  `Concierge` ایجنٹ، جو مستند تجربات کو ترجیح دیتا ہے، یہ تجویز وصول کرتا ہے۔ وہ اس کا جائزہ لیتا ہے اور زیادہ مقامی اور کم سیاحتی متبادل تجویز کرتے ہوئے رائے دیتا ہے۔

#### Python نفاذ کا تجزیہ

Python کی مثال میں، ہم پہلے دونوں ایجنٹس کی تعریف کرتے اور انہیں بناتے ہیں، جن میں سے ہر ایک کے لیے مخصوص ہدایات ہیں۔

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

اس کے بعد، گراف بنانے کے لیے `WorkflowBuilder` استعمال کیا جاتا ہے۔ `front_desk_agent` کو نقطۂ آغاز مقرر کیا جاتا ہے، اور اس کے آؤٹ پٹ کو `reviewer_agent` سے جوڑنے کے لیے ایک ایج بنائی جاتی ہے۔

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

آخر میں، ابتدائی صارف پرامپٹ کے ساتھ ورک فلو چلایا جاتا ہے۔

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) نفاذ کا تجزیہ

.NET کا نفاذ بھی بہت ملتی جلتی منطق کی پیروی کرتا ہے۔ پہلے، ایجنٹس کے ناموں اور ہدایات کے لیے مستقلات متعین کیے جاتے ہیں۔

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET کے ایجنٹس، Microsoft Foundry پروجیکٹ سے حاصل کردہ ایک ہی model-backed Responses کلائنٹ استعمال کرتے ہیں۔ `WorkflowBuilder`، فرنٹ ڈیسک کی تجویز کو جائزہ لینے والے ایجنٹ تک پہنچاتا ہے۔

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

اس کے بعد ورک فلو صارف کے پیغام کے ساتھ چلایا جاتا ہے اور نتائج اسٹریم کر کے واپس بھیجے جاتے ہیں۔

### مثال 2: متعدد مراحل پر مشتمل ترتیبی ورک فلو

یہ پیٹرن بنیادی ترتیب کو مزید ایجنٹس شامل کر کے وسعت دیتا ہے۔ یہ ایسے عمل کے لیے موزوں ہے جن میں بہتری یا تبدیلی کے متعدد مراحل درکار ہوں۔

#### منظرنامے کا پس منظر

ایک صارف کمرے کی تصویر فراہم کرتا ہے اور فرنیچر کی قیمت کا تخمینہ مانگتا ہے۔

1.  **سیلز ایجنٹ**: تصویر میں موجود فرنیچر کی اشیا کی شناخت کرتا ہے اور ایک فہرست بناتا ہے۔
2.  **قیمت ایجنٹ**: اشیا کی فہرست لے کر قیمتوں کی تفصیلی تقسیم فراہم کرتا ہے، جس میں کم بجٹ، درمیانی قیمت اور اعلیٰ درجے کے انتخاب شامل ہیں۔
3.  **کوٹیشن ایجنٹ**: قیمتوں والی فہرست وصول کرتا ہے اور اسے Markdown میں ایک باضابطہ کوٹیشن دستاویز کی شکل دیتا ہے۔

*Sales -\> Price -\> Quote ورک فلو کا خاکہ۔*

#### Python نفاذ کا تجزیہ

تین ایجنٹس متعین کیے جاتے ہیں، جن میں سے ہر ایک کا کردار مخصوص ہے۔ زنجیر بنانے کے لیے `add_edge` استعمال کرتے ہوئے ورک فلو تشکیل دیا جاتا ہے: `sales_agent` -\> `price_agent` -\> `quote_agent`۔

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

اِن پٹ ایک `ChatMessage` ہے جس میں متن اور تصویر کا URI دونوں شامل ہیں۔ فریم ورک ترتیب کے مطابق ہر ایجنٹ کا آؤٹ پٹ اگلے ایجنٹ تک پہنچاتا ہے، یہاں تک کہ آخری کوٹیشن تیار ہو جاتی ہے۔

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

#### .NET (C\#) نفاذ کا تجزیہ

.NET کی مثال Python والے ورژن سے مماثلت رکھتی ہے۔ تین ایجنٹس (`salesAgent`، `priceAgent`، `quoteAgent`) بنائے جاتے ہیں۔ `WorkflowBuilder` انہیں ترتیب وار جوڑتا ہے۔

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

صارف کا پیغام تصویر کے ڈیٹا (بائٹس کی صورت میں) اور متنی پرامپٹ، دونوں کے ساتھ تیار کیا جاتا ہے۔ `InProcessExecution.RunStreamingAsync` میتھڈ ورک فلو شروع کرتا ہے، اور آخری آؤٹ پٹ اسٹریم سے حاصل کیا جاتا ہے۔

### مثال 3: بیک وقت چلنے والا ورک فلو

یہ پیٹرن اس وقت استعمال ہوتا ہے جب وقت بچانے کے لیے کام بیک وقت انجام دیے جا سکتے ہوں۔ اس میں متعدد ایجنٹس کو "fan-out" کے ذریعے کام سونپنا اور نتائج یکجا کرنے کے لیے "fan-in" شامل ہے۔

#### منظرنامے کا پس منظر

ایک صارف سیئٹل کے سفر کی منصوبہ بندی کرنے کو کہتا ہے۔

1.  **ڈسپیچر (Fan-Out)**: صارف کی درخواست بیک وقت دو ایجنٹس کو بھیجی جاتی ہے۔
2.  **تحقیق کار ایجنٹ**: دسمبر میں سیئٹل کے سفر کے لیے مقامات، موسم اور اہم امور پر تحقیق کرتا ہے۔
3.  **منصوبہ ساز ایجنٹ**: آزادانہ طور پر دن بہ دن سفر کا ایک تفصیلی پروگرام بناتا ہے۔
4.  **یکجا کرنے والا (Fan-In)**: تحقیق کار اور منصوبہ ساز، دونوں کے آؤٹ پٹس جمع کیے جاتے ہیں اور حتمی نتیجے کے طور پر ایک ساتھ پیش کیے جاتے ہیں۔

*تحقیق کار اور منصوبہ ساز کے بیک وقت چلنے والے ورک فلو کا خاکہ۔*

#### Python نفاذ کا تجزیہ

نوٹ بک ایک ہی درخواست دونوں ایجنٹس کو بھیجنے کے لیے `InputDispatcher` ایگزیکیوٹر استعمال کرتی ہے۔ `WorkflowBuilder` پھر اس پیغام کو fan-out کرتا ہے اور دونوں ایجنٹس کو آؤٹ پٹ ایگزیکیوٹرز مقرر کرتا ہے:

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

دونوں ایجنٹس اصل درخواست الگ الگ وصول کرتے ہیں۔ منصوبہ ساز اس درخواست سے سفر کا پروگرام بناتا ہے؛ اس گراف میں وہ تحقیق کار کا جواب استعمال نہیں کر سکتا۔ ہر جواب کو اس کے `event.executor_id` کے ساتھ شناخت کرنے کے لیے ورک فلو کے آؤٹ پٹ ایونٹس اسٹریم کریں؛ تکمیل کی ترتیب مختلف ہو سکتی ہے، اس لیے جواب کی پوزیشن کی بنیاد پر کوئی مطلب اخذ نہ کریں۔

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

اگر منصوبہ ساز کے لیے تحقیق کار کے نتائج استعمال کرنا ضروری ہو، تو fan-out کی بجائے ایک ترتیبی ایج استعمال کریں:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

ترتیبی گراف، منصوبہ ساز کے چلنے سے پہلے تحقیق کار کا آؤٹ پٹ اسے بھیجتا ہے۔ اس پیٹرن کے لیے [ترتیبی ورک فلو کی مثال](#case-2-multi-step-sequential-workflow) دیکھیں۔

#### .NET (C\#) نفاذ کا تجزیہ

.NET میں، اس پیٹرن کے لیے زیادہ واضح تعریف درکار ہے۔ fan-out اور fan-in کی منطق سنبھالنے کے لیے حسبِ ضرورت ایگزیکیوٹرز (`ConcurrentStartExecutor` اور `ConcurrentAggregationExecutor`) بنائے جاتے ہیں۔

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

اس کے بعد `WorkflowBuilder`، ان حسبِ ضرورت ایگزیکیوٹرز اور ایجنٹس کے ساتھ گراف بنانے کے لیے `AddFanOutEdge` اور `AddFanInBarrierEdge` استعمال کرتا ہے۔

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### مثال 4: مشروط ورک فلو

مشروط ورک فلو شاخ دار منطق متعارف کراتے ہیں، جس سے نظام درمیانی نتائج کی بنیاد پر مختلف راستے اختیار کر سکتا ہے۔

#### منظرنامے کا پس منظر

یہ ورک فلو ایک تکنیکی ٹیوٹوریل کی تخلیق اور اشاعت کو خودکار بناتا ہے۔

1.  **ایونجلسٹ ایجنٹ**: دیے گئے خاکے اور URLs کی بنیاد پر ٹیوٹوریل کا مسودہ لکھتا ہے۔
2.  **مواد کا جائزہ لینے والا ایجنٹ**: مسودے کا جائزہ لیتا ہے۔ یہ دیکھتا ہے کہ آیا الفاظ کی تعداد 200 سے زیادہ ہے۔
3.  **مشروط شاخ**:
      * **منظور ہونے پر (`Yes`)**: ورک فلو `Publisher-Agent` کی طرف آگے بڑھتا ہے۔
      * **مسترد ہونے پر (`No`)**: ورک فلو رک جاتا ہے اور مسترد کیے جانے کی وجہ آؤٹ پٹ کرتا ہے۔
4.  **پبلشر ایجنٹ**: اگر مسودہ منظور ہو جائے، تو یہ ایجنٹ مواد کو Markdown فائل میں محفوظ کرتا ہے۔

#### Python نفاذ کا تجزیہ

یہ مثال مشروط منطق نافذ کرنے کے لیے ایک حسبِ ضرورت فنکشن، `select_targets`، استعمال کرتی ہے۔ یہ فنکشن `add_multi_selection_edge_group` کو دیا جاتا ہے اور جائزہ لینے والے کے آؤٹ پٹ میں موجود `review_result` فیلڈ کی بنیاد پر ورک فلو کی سمت متعین کرتا ہے۔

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

`to_reviewer_result` جیسے حسبِ ضرورت ایگزیکیوٹرز ایجنٹس کے JSON آؤٹ پٹ کو پارس کرنے اور اسے مضبوط قسم کے آبجیکٹس میں تبدیل کرنے کے لیے استعمال ہوتے ہیں، جن کا انتخابی فنکشن معائنہ کر سکتا ہے۔

#### .NET (C\#) نفاذ کا تجزیہ

.NET میں، مسودہ نگار ایک پروجیکٹ کے Grounding with Bing Search کنکشن کا استعمال کرتا ہے۔ جائزہ لینے والے کا structured response ایک `ReviewResult` بن جاتا ہے؛ ٹائپ شدہ ایج کی شرائط Code Interpreter پبلشر یا نظرِ ثانی کے نوٹس کا انتخاب کرتی ہیں۔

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

صرف `Yes`، `publishExecutor` تک پہنچتا ہے؛ `No` نظرِ ثانی کے لیے وجہ اور مسودہ واپس بھیجتا ہے۔ جائزہ لینے والا ایگزیکیوٹر کسی بھی دوسری قدر کو مسترد کر دیتا ہے۔

## نتیجہ

Microsoft Agent Framework Workflow پیچیدہ ملٹی ایجنٹ سسٹمز کی آرکیسٹریشن کے لیے ایک مضبوط اور لچک دار بنیاد فراہم کرتا ہے۔ اس کے گراف پر مبنی آرکیٹیکچر اور بنیادی اجزا سے فائدہ اٹھا کر، ڈویلپرز Python اور .NET دونوں میں جدید ورک فلو ڈیزائن اور نافذ کر سکتے ہیں۔ چاہے آپ کی ایپلی کیشن کو سادہ ترتیبی پروسیسنگ، متوازی عمل درآمد، یا متحرک مشروط منطق درکار ہو، یہ فریم ورک طاقتور، قابلِ توسیع اور type-safe، AI سے تقویت یافتہ حل بنانے کے لیے درکار ٹولز فراہم کرتا ہے۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->