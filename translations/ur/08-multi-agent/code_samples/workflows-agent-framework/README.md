# Microsoft Agent Framework Workflow کے ساتھ ملٹی ایجنٹ ایپلیکیشنز بنانا

یہ ٹیوٹوریل آپ کو Microsoft Agent Framework استعمال کرتے ہوئے ملٹی ایجنٹ ایپلیکیشنز کو سمجھنے اور بنانے میں رہنمائی فراہم کرے گا۔ ہم ملٹی ایجنٹ سسٹمز کے بنیادی تصورات کا جائزہ لیں گے، فریم ورک کے Workflow جزو کے آرکیٹیکچر کو تفصیل سے دیکھیں گے، اور مختلف ورک فلو پیٹرنز کے لیے Python اور .NET دونوں میں عملی مثالیں پیش کریں گے۔

### مشروط ورک فلو کے لیے Microsoft Foundry کے تقاضے

سبق 8 کے مشروط ورک فلو کے لیے ایک ایسا Foundry پروجیکٹ درکار ہے جس میں ایسی تعیناتی ہو جو Responses API، ساختہ آؤٹ پٹ، اور نمونے کے بلٹ اِن ٹولز کو سپورٹ کرتی ہو۔ اس کے علاوہ ایک بامعاوضہ **Bing Search کے ذریعے گراؤنڈنگ** وسیلہ بھی پروجیکٹ سے منسلک ہونا چاہیے۔ سائن اِن شدہ شناخت کے پاس پروجیکٹ پر **Foundry User** کردار اور Bing کنکشن استعمال کرنے کی اجازت ہونی چاہیے۔ کنکشن بنانے یا تبدیل کرنے کے لیے کسی ایسے پروجیکٹ منتظم سے کہیں جس کے پاس **Foundry Project Manager** کا کردار ہو۔ Azure میں سائن اِن اور کنکشن کی ترتیب کے لیے [کورس کی ترتیب](../../../00-course-setup/README.md) پر عمل کریں۔

## 1\. ملٹی ایجنٹ سسٹمز کو سمجھنا

AI ایجنٹ ایک ایسا نظام ہے جو معیاری بڑے لسانی ماڈل (LLM)کی صلاحیتوں سے آگے بڑھ کر کام کرتا ہے۔ یہ اپنے ماحول کا ادراک کر سکتا ہے، فیصلے کر سکتا ہے، اور مخصوص مقاصد کے حصول کے لیے اقدامات کر سکتا ہے۔ ملٹی ایجنٹ نظام میں ایسے کئی ایجنٹ شامل ہوتے ہیں جو کسی ایسے مسئلے کو حل کرنے کے لیے مل کر کام کرتے ہیں جسے ایک ایجنٹ کے لیے اکیلے حل کرنا مشکل یا ناممکن ہو۔

### عام اطلاقی منظرنامے

  * **پیچیدہ مسئلے کا حل**: کسی بڑے کام کو (مثلاً، کمپنی بھر کی تقریب کی منصوبہ بندی) جیسے چھوٹے ذیلی کاموں میں تقسیم کرنا، جنہیں خصوصی ایجنٹ انجام دیتے ہیں (مثلاً، بجٹ ایجنٹ، لاجسٹکس ایجنٹ، مارکیٹنگ ایجنٹ).
  * **ورچوئل معاونین**: ایک مرکزی معاون ایجنٹ، نظام الاوقات بنانے، تحقیق کرنے اور بکنگ جیسے کام دوسرے خصوصی ایجنٹوں کو سونپتا ہے۔
  * **خودکار مواد تخلیق**: ایک ایسا ورک فلو جس میں ایک ایجنٹ مواد کا ابتدائی مسودہ تیار کرتا ہے، دوسرا اس کی درستگی اور انداز کا جائزہ لیتا ہے، اور تیسرا اسے شائع کرتا ہے۔

### ملٹی ایجنٹ پیٹرنز

ملٹی ایجنٹ سسٹمز کو کئی پیٹرنز میں منظم کیا جا سکتا ہے، جو طے کرتے ہیں کہ وہ ایک دوسرے کے ساتھ کیسے تعامل کریں گے:

  * **ترتیبی**: ایجنٹ پہلے سے طے شدہ ترتیب میں کام کرتے ہیں، جیسے اسمبلی لائن۔ ایک ایجنٹ کا آؤٹ پٹ اگلے ایجنٹ کا اِن پٹ بن جاتا ہے۔
  * **ہم وقتی**: ایجنٹ کسی کام کے مختلف حصوں پر متوازی طور پر کام کرتے ہیں، اور آخر میں ان کے نتائج یکجا کیے جاتے ہیں۔
  * **مشروط**: ورک فلو ایجنٹ کے آؤٹ پٹ کی بنیاد پر مختلف راستے اختیار کرتا ہے، بالکل if-then-else بیان کی طرح۔

## 2\. Microsoft Agent Framework Workflow کا آرکیٹیکچر

Agent Framework کا ورک فلو سسٹم ایک جدید آرکیسٹریشن انجن ہے، جسے متعدد ایجنٹوں کے درمیان پیچیدہ تعاملات کا انتظام کرنے کے لیے بنایا گیا ہے۔ یہ گراف پر مبنی آرکیٹیکچر پر تشکیل دیا گیا ہے، جو ایک [Pregel طرز کا execution model](https://kowshik.github.io/JPregel/pregel_paper.pdf)استعمال کرتا ہے، جس میں عمل کاری ہم آہنگ مراحل میں ہوتی ہے جنہیں "supersteps" کہا جاتا ہے۔

### بنیادی اجزا

یہ آرکیٹیکچر تین اہم حصوں پر مشتمل ہے:

1.  **ایگزیکیوٹرز**: یہ عمل کاری کی بنیادی اکائیاں ہیں۔ ہماری مثالوں میں، ایک `Agent` ایگزیکیوٹر کی ایک قسم ہے۔ ہر ایگزیکیوٹر میں متعدد پیغام ہینڈلرز ہو سکتے ہیں، جو موصول ہونے والے پیغام کی قسم کے مطابق خودکار طور پر چلائے جاتے ہیں۔
2.  **کنارے**: یہ ان راستوں کا تعین کرتے ہیں جن پر پیغامات ایگزیکیوٹرز کے درمیان سفر کرتے ہیں۔ کناروں پر شرائط لگائی جا سکتی ہیں، جس سے ورک فلو گراف میں معلومات کو متحرک طور پر راستہ دینا ممکن ہوتا ہے۔
3.  **ورک فلو**: یہ جزو پورے عمل کی آرکیسٹریشن کرتا ہے اور ایگزیکیوٹرز، کناروں اور عمل درآمد کے مجموعی بہاؤ کا انتظام کرتا ہے۔ یہ یقینی بناتا ہے کہ پیغامات درست ترتیب سے پروسیس ہوں اور مشاہدے کے لیے ایونٹس کی اسٹریم فراہم کرتا ہے۔

*ورک فلو سسٹم کے بنیادی اجزا کی وضاحت کرنے والا خاکہ.*

یہ ساخت بنیادی پیٹرنز، مثلاً ترتیبی زنجیروں، fan-out،/متوازی عمل کاری کے لیے fan-in، اور مشروط بہاؤ کے لیے switch-case منطق کا استعمال کرتے ہوئے مضبوط اور قابلِ توسیع ایپلیکیشنز بنانے کی سہولت دیتی ہے۔

## 3\. عملی مثالیں اور کوڈ کا تجزیہ

اب آئیے دیکھتے ہیں کہ فریم ورک استعمال کرتے ہوئے مختلف ورک فلو پیٹرنز کیسے نافذ کیے جاتے ہیں۔ ہم ہر مثال کے لیے Python اور .NET دونوں کا کوڈ دیکھیں گے۔

### مثال 1: بنیادی ترتیبی ورک فلو

یہ سب سے سادہ پیٹرن ہے، جس میں ایک ایجنٹ کا آؤٹ پٹ براہِ راست دوسرے ایجنٹ کو بھیجا جاتا ہے۔ ہمارے منظرنامے میں ہوٹل کا ایک `FrontDesk` ایجنٹ شامل ہے جو سفر کی تجویز دیتا ہے، جس کا بعد میں ایک `Concierge` ایجنٹ جائزہ لیتا ہے۔

*بنیادی FrontDesk -\> Concierge ورک فلو کا خاکہ.*

#### منظرنامے کا پس منظر

ایک مسافر پیرس کے لیے کسی تجویز کی درخواست کرتا ہے۔

1.  دی `FrontDesk` ایجنٹ، جسے مختصر جواب دینے کے لیے ڈیزائن کیا گیا ہے، لوور میوزیم دیکھنے کی تجویز دیتا ہے۔
2.  دی `Concierge` ایجنٹ کو مستند تجربات کو ترجیح دینے کے لیے ڈیزائن کیا گیا ہے، اور اسے یہ تجویز موصول ہوتی ہے۔ وہ اس تجویز کا جائزہ لے کر رائے دیتا ہے اور کسی زیادہ مقامی اور کم سیاحتی متبادل کی تجویز پیش کرتا ہے۔

#### Python کے نفاذ کا تجزیہ

Python کی مثال میں، ہم پہلے دونوں ایجنٹس کی تعریف کرتے اور انہیں بناتے ہیں، جن میں سے ہر ایک کے لیے مخصوص ہدایات ہوتی ہیں۔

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

اس کے بعد، `WorkflowBuilder` گراف بنانے کے لیے استعمال ہوتا ہے۔ `front_desk_agent` ورک فلو شروع کرتا ہے اور اپنا جواب `reviewer_agent`کو بھیجتا ہے۔ جائزہ لینے والے کا جواب ورک فلو کا آؤٹ پٹ ہوتا ہے۔

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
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

#### .NET (C\#) کے نفاذ کا تجزیہ

.NET کا نفاذ بہت ملتی جلتی منطق پر عمل کرتا ہے۔ پہلے ایجنٹوں کے ناموں اور ہدایات کے لیے مستقل قدریں متعین کی جاتی ہیں۔

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

.NET کے ایجنٹس، Microsoft Foundry پروجیکٹ سے حاصل کردہ ماڈل پر مبنی Responses کلائنٹ استعمال کرتے ہیں۔ `WorkflowBuilder` فرنٹ ڈیسک کی تجویز کو جائزہ لینے والے تک پہنچاتا ہے۔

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

اس کے بعد صارف کے پیغام کے ساتھ ورک فلو چلایا جاتا ہے، اور نتائج کو اسٹریم کی صورت میں واپس بھیجا جاتا ہے۔

### مثال 2: کثیر مرحلوں والا ترتیبی ورک فلو

یہ پیٹرن بنیادی ترتیب کو بڑھا کر اس میں مزید ایجنٹس شامل کرتا ہے۔ یہ ان عملوں کے لیے موزوں ہے جن میں متعدد مراحل پر بہتری یا تبدیلی درکار ہو۔

#### منظرنامے کا پس منظر

ایک صارف کمرے کی تفصیل یا تصویر کی بنیاد پر فرنیچر کی قیمت کا تخمینہ مانگتا ہے۔

1.  **Sales-Agent**: فرنیچر کی اشیا کی شناخت کرتا ہے اور ایک فہرست بناتا ہے۔
2.  **Price-Agent**: اشیا کی فہرست لے کر قیمتوں کی تفصیلی تقسیم پیش کرتا ہے، جس میں بجٹ، درمیانی درجے اور پریمیم کے اختیارات شامل ہوتے ہیں۔
3.  **Quote-Agent**: قیمتوں والی فہرست وصول کرتا ہے اور اسے Markdown میں باضابطہ کوٹیشن دستاویز کی شکل دیتا ہے۔

*Sales -\> Price -\> Quote ورک فلو کا خاکہ.*

#### Python کے نفاذ کا تجزیہ

تین ایجنٹس متعین کیے جاتے ہیں، اور ہر ایک کا کردار مخصوص ہوتا ہے۔ ورک فلو میں زنجیر بنانے کے لیے `add_edge` استعمال ہوتا ہے: `sales_agent` -\> `price_agent` -\> `quote_agent`.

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

اِن پٹ کمرے کی متنی تفصیل ہے۔ ہر ایجنٹ اپنا جواب اگلے ایجنٹ کو بھیجتا ہے۔ کوٹیشن ایجنٹ کا جواب ورک فلو کا آؤٹ پٹ ہوتا ہے۔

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

#### .NET (C\#) کے نفاذ کا تجزیہ

.NET کی مثال Python والے ورژن سے مطابقت رکھتی ہے۔ تین ایجنٹس (`salesAgent`, `priceAgent`, `quoteAgent`) بنائے جاتے ہیں۔ `WorkflowBuilder` انہیں ترتیب وار جوڑتا ہے۔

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

صارف کا پیغام تصویر کے ڈیٹا (کو بائٹس کی صورت میں) اور متنی پرامپٹ کے ساتھ تشکیل دیا جاتا ہے۔ `InProcessExecution.RunStreamingAsync` طریقہ ورک فلو شروع کرتا ہے، اور آخری آؤٹ پٹ اسٹریم سے حاصل کیا جاتا ہے۔

### مثال 3: ہم وقتی ورک فلو

یہ پیٹرن اس وقت استعمال ہوتا ہے جب وقت بچانے کے لیے کام بیک وقت کیے جا سکتے ہوں۔ اس میں متعدد ایجنٹس کو "fan-out" کے ذریعے کام سونپا جاتا ہے اور نتائج یکجا کرنے کے لیے "fan-in" کیا جاتا ہے۔

#### منظرنامے کا پس منظر

ایک صارف سیئٹل کے سفر کی منصوبہ بندی کرنے کی درخواست کرتا ہے۔

1.  **تقسیم کار (Fan-Out)**: صارف کی درخواست بیک وقت دو ایجنٹس کو بھیجی جاتی ہے۔
2.  **Researcher-Agent**: دسمبر میں سیئٹل کے سفر کے لیے تفریحی مقامات، موسم اور اہم باتوں پر تحقیق کرتا ہے۔
3.  **Plan-Agent**: آزادانہ طور پر روز بہ روز سفر کا تفصیلی منصوبہ تیار کرتا ہے۔
4.  **یکجا کرنے والا (Fan-In)**: محقق اور منصوبہ ساز، دونوں کے آؤٹ پٹ جمع کرکے آخری نتیجے کے طور پر ایک ساتھ پیش کیے جاتے ہیں۔

*ہم وقتی Researcher اور Planner ورک فلو کا خاکہ.*

#### Python کے نفاذ کا تجزیہ

نوٹ بک ایک `InputDispatcher` ایگزیکیوٹر استعمال کرتی ہے تاکہ دونوں ایجنٹس کو ایک ہی درخواست بھیجی جا سکے۔ `WorkflowBuilder` پھر اس پیغام کو متعدد ایجنٹس میں تقسیم کرتا ہے اور دونوں ایجنٹس کو آؤٹ پٹ ایگزیکیوٹرز کے طور پر متعین کرتا ہے:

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

دونوں ایجنٹس کو اصل درخواست الگ الگ موصول ہوتی ہے۔ منصوبہ ساز اسی درخواست کی بنیاد پر سفری پروگرام تیار کرتا ہے؛ اس گراف میں وہ محقق کے جواب کو استعمال نہیں کر سکتا۔ ورک فلو کے آؤٹ پٹ ایونٹس کو اسٹریم کرکے ہر جواب کو اس کے `event.executor_id`کے ساتھ نشان زد کریں؛ تکمیل کی ترتیب مختلف ہو سکتی ہے، اس لیے جواب کی جگہ کی بنیاد پر معنی مت اخذ کریں۔

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

اگر منصوبہ ساز کو محقق کے نتائج استعمال کرنے ہوں، تو fan-out کے بجائے ترتیبی کنارہ استعمال کریں:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

ترتیبی گراف، منصوبہ ساز کے چلنے سے پہلے محقق کا آؤٹ پٹ اسے بھیجتا ہے۔ اس پیٹرن کے لیے [ترتیبی ورک فلو کی مثال](#case-2-multi-step-sequential-workflow) دیکھیں۔

#### .NET (C\#) کے نفاذ کا تجزیہ

.NET میں اس پیٹرن کے لیے زیادہ واضح تعریف درکار ہوتی ہے۔ حسبِ ضرورت ایگزیکیوٹرز (`ConcurrentStartExecutor` اور `ConcurrentAggregationExecutor`) fan-out اور fan-in کی منطق سنبھالنے کے لیے بنائے جاتے ہیں۔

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

اس کے بعد `WorkflowBuilder` استعمال کرتا ہے `AddFanOutEdge` اور `AddFanInBarrierEdge` تاکہ ان حسبِ ضرورت ایگزیکیوٹرز اور ایجنٹس کے ساتھ گراف بنایا جا سکے۔

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### مثال 4: مشروط ورک فلو

مشروط ورک فلو برانچنگ کی منطق متعارف کراتے ہیں، جس سے نظام درمیانی نتائج کی بنیاد پر مختلف راستے اختیار کر سکتا ہے۔

#### منظرنامے کا پس منظر

یہ ورک فلو ایک تکنیکی ٹیوٹوریل کی تخلیق اور اشاعت کو خودکار بناتا ہے۔

1.  **Evangelist-Agent**: دیے گئے خاکے اور URLs کی بنیاد پر ٹیوٹوریل کا مسودہ لکھتا ہے۔
2.  **ContentReviewer-Agent**: مسودے کا جائزہ لیتا ہے۔ یہ دیکھتا ہے کہ آیا الفاظ کی تعداد 200 سے زیادہ ہے۔
3.  **مشروط برانچ**:
      * **منظور ہونے پر (`Yes`)**: ورک فلو آگے بڑھتا ہے `Publisher-Agent`.
      * **مسترد ہونے پر (`No`)**: ورک فلو رک جاتا ہے اور مسترد کیے جانے کی وجہ آؤٹ پٹ کرتا ہے۔
4.  **Publisher-Agent**: اگر مسودہ منظور ہو جائے، تو یہ ایجنٹ مواد کو Markdown فائل میں محفوظ کرتا ہے۔

#### Python کے نفاذ کا تجزیہ

یہ مثال ایک حسبِ ضرورت فنکشن، `select_targets`کو مشروط منطق نافذ کرنے کے لیے استعمال کرتی ہے۔ یہ فنکشن `add_multi_selection_edge_group` کو دیا جاتا ہے اور ورک فلو کو اس `review_result` فیلڈ کی بنیاد پر سمت دیتا ہے جو جائزہ لینے والے کے آؤٹ پٹ میں ہوتا ہے۔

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

حسبِ ضرورت ایگزیکیوٹرز، مثلاً `to_reviewer_result` کو ایجنٹس کے JSON آؤٹ پٹ کو پارس کرکے مضبوط قسموں والے آبجیکٹس میں تبدیل کرنے کے لیے استعمال کیا جاتا ہے، جن کا انتخابی فنکشن جائزہ لے سکتا ہے۔

#### .NET (C\#) کے نفاذ کا تجزیہ

.NET میں مسودہ نگار پروجیکٹ کا Grounding with Bing Search کنکشن استعمال کرتا ہے۔ جائزہ لینے والے کا ساختہ جواب ایک `ReviewResult`بن جاتا ہے؛ قسم دار کنارہ جاتی شرائط، Code Interpreter ناشر یا نظرثانی کے نوٹس کا انتخاب کرتی ہیں۔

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

صرف `Yes` تک پہنچتا ہے `publishExecutor`; `No` نظرثانی کے لیے وجہ اور مسودہ واپس بھیجتا ہے۔ جائزہ لینے والا ایگزیکیوٹر کسی بھی دوسری قدر کو مسترد کر دیتا ہے۔

## نتیجہ

Microsoft Agent Framework Workflow پیچیدہ، ملٹی ایجنٹ سسٹمز کی آرکیسٹریشن کے لیے ایک مضبوط اور لچکدار بنیاد فراہم کرتا ہے۔ اس کے گراف پر مبنی آرکیٹیکچر اور بنیادی اجزا سے فائدہ اٹھا کر، ڈیولپرز Python اور .NET دونوں میں جدید ورک فلو ڈیزائن اور نافذ کر سکتے ہیں۔ چاہے آپ کی ایپلیکیشن کو سادہ ترتیبی عمل کاری، متوازی عمل درآمد، یا متحرک مشروط منطق درکار ہو، یہ فریم ورک طاقتور، قابلِ توسیع اور قسموں کے لحاظ سے محفوظ AI پر مبنی حل بنانے کے لیے درکار ٹولز فراہم کرتا ہے۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->