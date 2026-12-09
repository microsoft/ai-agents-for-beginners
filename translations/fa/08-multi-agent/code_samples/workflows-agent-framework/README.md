# ساخت برنامه‌های چندعاملی با گردش‌کار Microsoft Agent Framework

این آموزش شما را در شناخت و ساخت برنامه‌های چندعاملی با استفاده از Microsoft Agent Framework راهنمایی می‌کند. مفاهیم اصلی سیستم‌های چندعاملی را بررسی می‌کنیم، به معماری مؤلفهٔ Workflow این چارچوب می‌پردازیم و نمونه‌های کاربردی را برای الگوهای مختلف گردش‌کار، هم در Python و هم در .NET مرور می‌کنیم.

### پیش‌نیازهای Microsoft Foundry برای گردش‌کار شرطی

گردش‌کار شرطی درس ۸ به یک پروژهٔ Foundry با استقراری نیاز دارد که از Responses API، خروجی ساختاریافته و ابزارهای داخلی نمونه پشتیبانی کند. همچنین به یک منبع پولی **Grounding with Bing Search** متصل به پروژه نیاز دارد. هویت واردشده باید در پروژه مجوز **Foundry User** داشته باشد و اجازهٔ استفاده از اتصال Bing را نیز داشته باشد. برای ایجاد یا تغییر اتصال، از مدیر پروژه‌ای که مجوز **Foundry Project Manager** دارد کمک بگیرید. برای ورود به Azure و راه‌اندازی اتصال، [راه‌اندازی دوره](../../../00-course-setup/README.md) را دنبال کنید.

## ۱\. آشنایی با سیستم‌های چندعاملی

عامل هوش مصنوعی سیستمی است که توانایی‌های یک مدل زبانی بزرگ (LLM) استاندارد را فراتر می‌برد. این عامل می‌تواند محیط خود را درک کند، تصمیم بگیرد و برای دستیابی به اهداف مشخص اقدام کند. در یک سیستم چندعاملی، چندین عامل با هم همکاری می‌کنند تا مسئله‌ای را حل کنند که رسیدگی به آن برای یک عامل به‌تنهایی دشوار یا ناممکن است.

### سناریوهای رایج کاربرد

  * **حل مسئله‌های پیچیده**: تقسیم یک کار بزرگ (برای مثال، برنامه‌ریزی یک رویداد سراسری در شرکت) به وظایف کوچک‌تر که به عامل‌های تخصصی سپرده می‌شوند (برای مثال، عامل بودجه، عامل تدارکات و عامل بازاریابی).
  * **دستیارهای مجازی**: یک عامل دستیار اصلی، کارهایی مانند زمان‌بندی، پژوهش و رزرو را به عامل‌های تخصصی دیگر واگذار می‌کند.
  * **تولید خودکار محتوا**: گردش‌کاری که در آن یک عامل پیش‌نویس محتوا را آماده می‌کند، عامل دیگری دقت و لحن آن را بررسی می‌کند و عامل سوم آن را منتشر می‌کند.

### الگوهای چندعاملی

سیستم‌های چندعاملی را می‌توان در چند الگو سازمان‌دهی کرد که شیوهٔ تعامل آن‌ها را تعیین می‌کنند:

  * **ترتیبی**: عامل‌ها با ترتیبی ازپیش‌تعیین‌شده، مانند خط مونتاژ، کار می‌کنند. خروجی یک عامل، ورودی عامل بعدی می‌شود.
  * **هم‌زمان**: عامل‌ها به‌طور موازی روی بخش‌های مختلف یک کار فعالیت می‌کنند و نتایجشان در پایان با هم ترکیب می‌شود.
  * **شرطی**: گردش‌کار بر اساس خروجی یک عامل مسیرهای متفاوتی را دنبال می‌کند؛ شبیه عبارت if-then-else.

## ۲\. معماری گردش‌کار Microsoft Agent Framework

سیستم گردش‌کار Agent Framework یک موتور ارکستراسیون پیشرفته است که برای مدیریت تعاملات پیچیده میان چندین عامل طراحی شده است. این سیستم بر معماری مبتنی بر گراف بنا شده و از [مدل اجرایی به سبک Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf) استفاده می‌کند؛ در این مدل، پردازش در گام‌های همگام‌شده‌ای به نام «گام‌های فراگیر» انجام می‌شود.

### مؤلفه‌های اصلی

این معماری از سه بخش اصلی تشکیل شده است:

1.  **اجراکننده‌ها**: این‌ها واحدهای بنیادی پردازش هستند. در نمونه‌های ما، `Agent` نوعی اجراکننده است. هر اجراکننده می‌تواند چندین گردانندهٔ پیام داشته باشد که بر اساس نوع پیام دریافتی به‌طور خودکار فراخوانی می‌شوند.
2.  **یال‌ها**: این‌ها مسیر حرکت پیام‌ها میان اجراکننده‌ها را مشخص می‌کنند. یال‌ها می‌توانند شرط داشته باشند و به این ترتیب، مسیریابی پویای اطلاعات در گراف گردش‌کار را ممکن می‌کنند.
3.  **گردش‌کار**: این مؤلفه کل فرایند را هماهنگ می‌کند و اجراکننده‌ها، یال‌ها و جریان کلی اجرا را مدیریت می‌کند. همچنین اطمینان می‌دهد که پیام‌ها به‌ترتیب درست پردازش شوند و برای مشاهده‌پذیری، رویدادها را پخش می‌کند.

*نموداری که مؤلفه‌های اصلی سیستم گردش‌کار را نشان می‌دهد.*

این ساختار امکان ساخت برنامه‌های قدرتمند و مقیاس‌پذیر را با استفاده از الگوهای بنیادی مانند زنجیره‌های ترتیبی، انشعاب و تجمیع برای پردازش موازی و منطق switch-case برای جریان‌های شرطی فراهم می‌کند.

## ۳\. نمونه‌های کاربردی و تحلیل کد

اکنون بیایید بررسی کنیم که چگونه می‌توان با استفاده از این چارچوب، الگوهای مختلف گردش‌کار را پیاده‌سازی کرد. برای هر نمونه، کدهای Python و .NET را مرور می‌کنیم.

### نمونهٔ ۱: گردش‌کار ترتیبی پایه

این ساده‌ترین الگوست؛ خروجی یک عامل مستقیماً به عامل دیگری فرستاده می‌شود. در سناریوی ما، یک عامل `FrontDesk` هتل توصیه‌ای برای سفر ارائه می‌دهد و سپس یک عامل `Concierge` آن را بررسی می‌کند.

*نمودار گردش‌کار پایهٔ FrontDesk -\> Concierge.*

#### پیش‌زمینهٔ سناریو

مسافری در پاریس درخواست پیشنهاد می‌کند.

1.  عامل `FrontDesk` که برای کوتاه‌گویی طراحی شده است، پیشنهاد می‌کند از موزهٔ لوور بازدید شود.
2.  عامل `Concierge` که تجربه‌های اصیل را در اولویت قرار می‌دهد، این پیشنهاد را دریافت می‌کند. سپس آن را بررسی و بازخورد ارائه می‌دهد و گزینه‌ای محلی‌تر و کمتر توریستی را پیشنهاد می‌کند.

#### تحلیل پیاده‌سازی Python

در نمونهٔ Python، ابتدا دو عامل را تعریف و ایجاد می‌کنیم و به هرکدام دستورالعمل‌های مشخصی می‌دهیم.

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

سپس از `WorkflowBuilder` برای ساخت گراف استفاده می‌شود. `front_desk_agent` به‌عنوان نقطهٔ آغاز تعیین می‌شود و یالی ایجاد می‌شود تا خروجی آن به `reviewer_agent` وصل شود.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

در پایان، گردش‌کار با پیام اولیهٔ کاربر اجرا می‌شود.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### تحلیل پیاده‌سازی .NET (C\#)

پیاده‌سازی .NET از منطق بسیار مشابهی پیروی می‌کند. ابتدا ثابت‌هایی برای نام‌ها و دستورالعمل‌های عامل‌ها تعریف می‌شوند.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

عامل‌های .NET از یک کلاینت Responses متصل به مدل و متعلق به پروژهٔ Microsoft Foundry استفاده می‌کنند. `WorkflowBuilder` پیشنهاد پذیرش را به بازبین می‌فرستد.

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

سپس گردش‌کار با پیام کاربر اجرا می‌شود و نتایج به‌صورت جریانی بازگردانده می‌شوند.

### نمونهٔ ۲: گردش‌کار ترتیبی چندمرحله‌ای

این الگو با افزودن عامل‌های بیشتر، توالی پایه را گسترش می‌دهد. این الگو برای فرایندهایی مناسب است که به چند مرحله پالایش یا تبدیل نیاز دارند.

#### پیش‌زمینهٔ سناریو

کاربری تصویری از اتاق نشیمن ارائه می‌کند و درخواست برآورد قیمت مبلمان را دارد.

1.  **Sales-Agent**: اقلام مبلمان موجود در تصویر را شناسایی و فهرستی تهیه می‌کند.
2.  **Price-Agent**: فهرست اقلام را دریافت می‌کند و جزئیات قیمت را با گزینه‌های اقتصادی، میان‌رده و ممتاز ارائه می‌دهد.
3.  **Quote-Agent**: فهرست قیمت‌گذاری‌شده را دریافت و آن را در قالب یک سند رسمی پیش‌فاکتور Markdown تنظیم می‌کند.

*نمودار گردش‌کار Sales -\> Price -\> Quote.*

#### تحلیل پیاده‌سازی Python

سه عامل با نقش‌های تخصصی تعریف می‌شوند. گردش‌کار با استفاده از `add_edge` ساخته می‌شود تا زنجیره‌ای ایجاد کند: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

ورودی یک `ChatMessage` است که هم متن و هم URI تصویر را در بر می‌گیرد. چارچوب، خروجی هر عامل را به عامل بعدی در زنجیره منتقل می‌کند تا پیش‌فاکتور نهایی تولید شود.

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

#### تحلیل پیاده‌سازی .NET (C\#)

نمونهٔ .NET مشابه نسخهٔ Python است. سه عامل (`salesAgent`، `priceAgent`، `quoteAgent`) ایجاد می‌شوند. `WorkflowBuilder` آن‌ها را به‌صورت ترتیبی به هم پیوند می‌دهد.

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

پیام کاربر با داده‌های تصویر (به‌صورت بایت) و متن درخواست ساخته می‌شود. متد `InProcessExecution.RunStreamingAsync` گردش‌کار را آغاز می‌کند و خروجی نهایی از جریان دریافت می‌شود.

### نمونهٔ ۳: گردش‌کار هم‌زمان

این الگو زمانی استفاده می‌شود که بتوان کارها را هم‌زمان انجام داد تا در زمان صرفه‌جویی شود. در این الگو، درخواست به چند عامل «تکثیر و توزیع» می‌شود و سپس نتایج «تجمیع» می‌شوند.

#### پیش‌زمینهٔ سناریو

کاربری درخواست برنامه‌ریزی سفری به سیاتل را دارد.

1.  **Dispatcher (Fan-Out)**: درخواست کاربر هم‌زمان برای دو عامل فرستاده می‌شود.
2.  **Researcher-Agent**: دربارهٔ جاذبه‌ها، آب‌وهوا و نکات مهم سفر به سیاتل در ماه دسامبر پژوهش می‌کند.
3.  **Plan-Agent**: به‌طور مستقل برنامهٔ سفر روزبه‌روز و مفصلی تهیه می‌کند.
4.  **Aggregator (Fan-In)**: خروجی‌های پژوهشگر و برنامه‌ریز گردآوری می‌شوند و به‌عنوان نتیجهٔ نهایی در کنار هم ارائه می‌شوند.

*نمودار گردش‌کار هم‌زمان Researcher و Planner.*

#### تحلیل پیاده‌سازی Python

دفترچه از اجراکنندهٔ `InputDispatcher` استفاده می‌کند تا همان درخواست را برای هر دو عامل بفرستد. سپس `WorkflowBuilder` پیام را برای آن دو توزیع می‌کند و هر دو عامل را به‌عنوان اجراکنندهٔ خروجی تعیین می‌کند:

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

هر دو عامل درخواست اصلی را مستقل از یکدیگر دریافت می‌کنند. برنامه‌ریز بر اساس آن درخواست برنامهٔ سفر را تهیه می‌کند؛ در این گراف، نمی‌تواند از پاسخ پژوهشگر استفاده کند. رویدادهای خروجی گردش‌کار را به‌صورت جریانی دریافت کنید تا هر پاسخ را با `event.executor_id` مربوط به آن برچسب‌گذاری کنید؛ ترتیب تکمیل ممکن است متفاوت باشد، بنابراین بر اساس جایگاه پاسخ‌ها معنایی به آن‌ها نسبت ندهید.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

اگر برنامه‌ریز باید از یافته‌های پژوهشگر استفاده کند، به‌جای توزیع هم‌زمان از یک یال ترتیبی استفاده کنید:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

گراف ترتیبی، خروجی پژوهشگر را پیش از اجراشدن برنامه‌ریز به او می‌فرستد. برای مشاهدهٔ این الگو، به [نمونهٔ گردش‌کار ترتیبی](#case-2-multi-step-sequential-workflow) مراجعه کنید.

#### تحلیل پیاده‌سازی .NET (C\#)

در .NET، این الگو به تعریفی صریح‌تر نیاز دارد. اجراکننده‌های سفارشی (`ConcurrentStartExecutor` و `ConcurrentAggregationExecutor`) برای مدیریت منطق توزیع و تجمیع ایجاد می‌شوند.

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

سپس `WorkflowBuilder` با استفاده از `AddFanOutEdge` و `AddFanInBarrierEdge`، گراف را با این اجراکننده‌های سفارشی و عامل‌ها می‌سازد.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### نمونهٔ ۴: گردش‌کار شرطی

گردش‌کارهای شرطی منطق شاخه‌بندی را به کار می‌گیرند و به سیستم اجازه می‌دهند بر اساس نتایج میانی مسیرهای متفاوتی را طی کند.

#### پیش‌زمینهٔ سناریو

این گردش‌کار، ایجاد و انتشار یک آموزش فنی را خودکار می‌کند.

1.  **Evangelist-Agent**: بر اساس طرح کلی و URLهای ارائه‌شده، پیش‌نویس آموزش را می‌نویسد.
2.  **ContentReviewer-Agent**: پیش‌نویس را بررسی می‌کند و می‌سنجد که آیا تعداد واژه‌ها بیش از ۲۰۰ است یا خیر.
3.  **شاخهٔ شرطی**:
      * **در صورت تأیید (`Yes`)**: گردش‌کار به `Publisher-Agent` ادامه می‌یابد.
      * **در صورت رد (`No`)**: گردش‌کار متوقف می‌شود و دلیل رد را به‌عنوان خروجی ارائه می‌دهد.
4.  **Publisher-Agent**: اگر پیش‌نویس تأیید شود، این عامل محتوا را در یک فایل Markdown ذخیره می‌کند.

#### تحلیل پیاده‌سازی Python

این نمونه برای پیاده‌سازی منطق شرطی از تابع سفارشی `select_targets` استفاده می‌کند. این تابع به `add_multi_selection_edge_group` داده می‌شود و گردش‌کار را بر اساس فیلد `review_result` در خروجی بازبین هدایت می‌کند.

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

اجراکننده‌های سفارشی مانند `to_reviewer_result` برای تجزیهٔ خروجی JSON عامل‌ها و تبدیل آن به اشیای دارای نوع مشخص استفاده می‌شوند تا تابع انتخاب بتواند آن‌ها را بررسی کند.

#### تحلیل پیاده‌سازی .NET (C\#)

در .NET، نویسنده از اتصال Grounding with Bing Search پروژه استفاده می‌کند. پاسخ ساختاریافتهٔ بازبین به یک `ReviewResult` تبدیل می‌شود؛ شرط‌های یالِ نوع‌دار، ناشر Code Interpreter یا اعلان بازبینی را انتخاب می‌کنند.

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

فقط `Yes` به `publishExecutor` می‌رسد؛ `No` دلیل و پیش‌نویس را برای بازبینی بازمی‌فرستد. اجراکنندهٔ بازبینی هر مقدار دیگری را رد می‌کند.

## جمع‌بندی

Microsoft Agent Framework Workflow بنیانی قدرتمند و انعطاف‌پذیر برای ارکستراسیون سیستم‌های پیچیدهٔ چندعاملی فراهم می‌کند. توسعه‌دهندگان با بهره‌گیری از معماری مبتنی بر گراف و مؤلفه‌های اصلی آن می‌توانند گردش‌کارهای پیشرفته‌ای را هم در Python و هم در .NET طراحی و پیاده‌سازی کنند. چه برنامهٔ شما به پردازش ترتیبی ساده، اجرای موازی یا منطق شرطی پویا نیاز داشته باشد، این چارچوب ابزارهای لازم برای ساخت راهکارهای قدرتمند، مقیاس‌پذیر و ایمن از نظر نوع را فراهم می‌کند.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->