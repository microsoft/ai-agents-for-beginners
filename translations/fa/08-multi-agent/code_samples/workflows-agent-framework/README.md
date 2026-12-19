# ساخت برنامه‌های چندعاملی با Microsoft Agent Framework Workflow

این آموزش شما را با درک و ساخت برنامه‌های چندعاملی با استفاده از Microsoft Agent Framework آشنا می‌کند. مفاهیم اصلی سامانه‌های چندعاملی را بررسی می‌کنیم، به معماری مؤلفهٔ Workflow این چارچوب می‌پردازیم و برای الگوهای مختلف گردش‌کار، نمونه‌های عملی در Python و .NET را مرور می‌کنیم.

### پیش‌نیازهای Microsoft Foundry برای گردش‌کار شرطی

گردش‌کار شرطی درس ۸ به یک پروژهٔ Foundry با استقراری نیاز دارد که از Responses API، خروجی ساختاریافته و ابزارهای داخلی نمونه پشتیبانی کند. همچنین به یک منبع پولی **Grounding with Bing Search** متصل به پروژه نیاز دارد. هویت واردشده باید نقش **Foundry User** را در پروژه داشته باشد و مجاز به استفاده از اتصال Bing باشد. برای ایجاد یا تغییر اتصال، از مدیر پروژه‌ای که نقش **Foundry Project Manager** را دارد کمک بگیرید. برای ورود به Azure و راه‌اندازی اتصال، از [راه‌اندازی دوره](../../../00-course-setup/README.md) پیروی کنید.

## 1\. آشنایی با سامانه‌های چندعاملی

عامل هوش مصنوعی سامانه‌ای است که توانایی‌های یک مدل زبانی بزرگ استاندارد (LLM)را فراتر می‌برد. این عامل می‌تواند محیط خود را درک کند، تصمیم بگیرد و برای دستیابی به اهداف مشخص دست به اقدام بزند. سامانهٔ چندعاملی شامل چند عامل از این دست است که برای حل مسئله‌ای با هم همکاری می‌کنند؛ مسئله‌ای که حل آن برای یک عامل به‌تنهایی دشوار یا ناممکن است.

### سناریوهای رایج کاربرد

  * **حل مسئلهٔ پیچیده**: تقسیم یک کار بزرگ (برای مثال، برنامه‌ریزی یک رویداد در سراسر شرکت) به زیروظایف کوچک‌تری که عامل‌های تخصصی انجام می‌دهند (برای مثال، عامل بودجه، عامل تدارکات و عامل بازاریابی).
  * **دستیارهای مجازی**: یک عامل دستیار اصلی، وظایفی مانند زمان‌بندی، پژوهش و رزرو را به عامل‌های تخصصی دیگر واگذار می‌کند.
  * **تولید خودکار محتوا**: گردش‌کاری که در آن یک عامل پیش‌نویس محتوا را می‌نویسد، عامل دیگری دقت و لحن آن را بررسی می‌کند و عامل سوم آن را منتشر می‌کند.

### الگوهای چندعاملی

سامانه‌های چندعاملی را می‌توان در چند الگو سازمان‌دهی کرد که نحوهٔ تعامل آن‌ها را تعیین می‌کنند:

  * **ترتیبی**: عامل‌ها به ترتیبی ازپیش‌تعیین‌شده کار می‌کنند، مانند خط مونتاژ. خروجی یک عامل، ورودی عامل بعدی می‌شود.
  * **هم‌زمان**: عامل‌ها به‌صورت موازی روی بخش‌های مختلف یک کار کار می‌کنند و در پایان، نتایج آن‌ها با هم ادغام می‌شود.
  * **شرطی**: گردش‌کار بر اساس خروجی یک عامل مسیرهای متفاوتی را دنبال می‌کند؛ مشابه یک دستور if-then-else.

## 2\. معماری گردش‌کار Microsoft Agent Framework

سامانهٔ گردش‌کار Agent Framework یک موتور هماهنگ‌سازی پیشرفته است که برای مدیریت تعاملات پیچیده میان چند عامل طراحی شده است. این سامانه بر معماری مبتنی بر گراف استوار است و از [مدل اجرای به‌سبک Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf)استفاده می‌کند؛ در این مدل پردازش در گام‌های هماهنگ‌شده‌ای به نام «ابرگام» انجام می‌شود.

### اجزای اصلی

این معماری از سه بخش اصلی تشکیل شده است:

1.  **اجراکننده‌ها**: این‌ها واحدهای بنیادی پردازش هستند. در نمونه‌های ما، یک `Agent` نوعی اجراکننده است. هر اجراکننده می‌تواند چندین گردانندهٔ پیام داشته باشد که بر اساس نوع پیام دریافتی، به‌طور خودکار فراخوانی می‌شوند.
2.  **یال‌ها**: این‌ها مسیر حرکت پیام‌ها میان اجراکننده‌ها را مشخص می‌کنند. یال‌ها می‌توانند شرط داشته باشند و امکان مسیریابی پویای اطلاعات در گراف گردش‌کار را فراهم کنند.
3.  **گردش‌کار**: این مؤلفه کل فرایند را هماهنگ می‌کند و اجراکننده‌ها، یال‌ها و جریان کلی اجرا را مدیریت می‌کند. همچنین اطمینان می‌دهد که پیام‌ها به‌ترتیب درست پردازش شوند و رویدادها را برای مشاهده‌پذیری جریانی ارسال می‌کند.

*نموداری که اجزای اصلی سامانهٔ گردش‌کار را نشان می‌دهد.*

این ساختار امکان ساخت برنامه‌های مقاوم و مقیاس‌پذیر را با استفاده از الگوهای پایه‌ای مانند زنجیره‌های ترتیبی، پخش هم‌زمان/و تجمیع موازی، و منطق switch-case برای جریان‌های شرطی فراهم می‌کند.

## 3\. نمونه‌های عملی و تحلیل کد

اکنون بررسی می‌کنیم که چگونه می‌توان الگوهای مختلف گردش‌کار را با استفاده از این چارچوب پیاده‌سازی کرد. برای هر نمونه، کدهای Python و .NET را مرور می‌کنیم.

### مورد ۱: گردش‌کار ترتیبی ساده

این ساده‌ترین الگو است؛ خروجی یک عامل مستقیماً به عامل دیگری منتقل می‌شود. سناریوی ما شامل یک عامل هتل `FrontDesk` است که پیشنهاد سفر ارائه می‌دهد و سپس یک عامل `Concierge` آن را بررسی می‌کند.

*نمودار گردش‌کار پایهٔ پذیرش -\> دربان.*

#### پیش‌زمینهٔ سناریو

مسافری در پاریس درخواست پیشنهاد می‌کند.

1.  عامل `FrontDesk` که برای پاسخ‌گویی مختصر طراحی شده است، بازدید از موزهٔ لوور را پیشنهاد می‌دهد.
2.  عامل `Concierge` که تجربه‌های اصیل را در اولویت قرار می‌دهد، این پیشنهاد را دریافت می‌کند. سپس آن را بررسی می‌کند و با پیشنهاد گزینه‌ای محلی‌تر و کمتر گردشگری، بازخورد می‌دهد.

#### تحلیل پیاده‌سازی Python

در نمونهٔ Python، ابتدا دو عامل را تعریف و ایجاد می‌کنیم که هرکدام دستورالعمل‌های مشخصی دارند.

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

سپس از `WorkflowBuilder` برای ساخت گراف استفاده می‌شود. « `front_desk_agent` » گردش‌کار را آغاز می‌کند و پاسخ خود را به « `reviewer_agent`» می‌فرستد. پاسخ بازبین خروجی گردش‌کار است.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

در پایان، گردش‌کار با درخواست اولیهٔ کاربر اجرا می‌شود.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) تحلیل پیاده‌سازی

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

عامل‌های .NET از یک کلاینت Responses متصل به مدل و مشترک، متعلق به پروژهٔ Microsoft Foundry، استفاده می‌کنند. `WorkflowBuilder` پیشنهاد پذیرش را به بازبین هدایت می‌کند.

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

### مورد ۲: گردش‌کار ترتیبی چندمرحله‌ای

این الگو با افزودن عامل‌های بیشتر، توالی پایه را گسترش می‌دهد. برای فرایندهایی که به چند مرحلهٔ پالایش یا تبدیل نیاز دارند ایدئال است.

#### پیش‌زمینهٔ سناریو

کاربر بر اساس توضیح یا تصویر یک اتاق نشیمن، درخواست برآورد قیمت مبلمان می‌کند.

1.  **عامل فروش**: اقلام مبلمان را شناسایی می‌کند و فهرستی می‌سازد.
2.  **عامل قیمت‌گذاری**: فهرست اقلام را دریافت می‌کند و جزئیات قیمت را با گزینه‌های اقتصادی، میان‌رده و ممتاز ارائه می‌دهد.
3.  **عامل پیش‌فاکتور**: فهرست قیمت‌گذاری‌شده را دریافت می‌کند و آن را در قالب یک سند رسمی پیش‌فاکتور با Markdown تنظیم می‌کند.

*نمودار گردش‌کار فروش -\> قیمت‌گذاری -\> پیش‌فاکتور.*

#### تحلیل پیاده‌سازی Python

سه عامل تعریف می‌شوند که هرکدام نقشی تخصصی دارند. گردش‌کار با استفاده از `add_edge` برای ایجاد زنجیره ساخته می‌شود: `sales_agent` -\> `price_agent` -\> `quote_agent`.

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

ورودی، توضیح متنی اتاق است. هر عامل پاسخ خود را به عامل بعدی می‌فرستد. پاسخ عامل پیش‌فاکتور، خروجی گردش‌کار است.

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

#### .NET (C\#) تحلیل پیاده‌سازی

نمونهٔ .NET نسخهٔ Python را بازتاب می‌دهد. سه عامل (`salesAgent`, `priceAgent`, `quoteAgent`) ایجاد می‌شوند. « `WorkflowBuilder` » آن‌ها را به‌صورت ترتیبی به هم متصل می‌کند.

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

پیام کاربر هم با دادهٔ تصویر (به‌صورت بایت) و هم با درخواست متنی ساخته می‌شود. متد « `InProcessExecution.RunStreamingAsync` » گردش‌کار را آغاز می‌کند و خروجی نهایی از جریان دریافت می‌شود.

### مورد ۳: گردش‌کار هم‌زمان

این الگو زمانی به کار می‌رود که بتوان کارها را هم‌زمان انجام داد تا در زمان صرفه‌جویی شود. در آن، درخواست به چند عامل «پخش» می‌شود و سپس نتایج برای تجمیع به یک‌جا «گردآوری» می‌شوند.

#### پیش‌زمینهٔ سناریو

کاربر درخواست برنامه‌ریزی سفر به سیاتل را مطرح می‌کند.

1.  **توزیع‌کننده (پخش هم‌زمان)**: درخواست کاربر هم‌زمان برای دو عامل فرستاده می‌شود.
2.  **عامل پژوهشگر**: جاذبه‌ها، آب‌وهوا و نکات مهم سفر به سیاتل در ماه دسامبر را بررسی می‌کند.
3.  **عامل برنامه‌ریز**: به‌طور مستقل برنامهٔ سفر روزبه‌روز و مفصلی تهیه می‌کند.
4.  **تجمیع‌کننده (گردآوری هم‌زمان)**: خروجی‌های پژوهشگر و برنامه‌ریز جمع‌آوری و با هم به‌عنوان نتیجهٔ نهایی ارائه می‌شوند.

*نمودار گردش‌کار هم‌زمان پژوهشگر و برنامه‌ریز.*

#### تحلیل پیاده‌سازی Python

دفترچه از یک `InputDispatcher` برای فرستادن درخواست یکسان به هر دو عامل استفاده می‌کند. `WorkflowBuilder` سپس آن پیام را برای هر دو عامل پخش می‌کند و هر دو را به‌عنوان اجراکنندهٔ خروجی تعیین می‌کند:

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

هر دو عامل درخواست اصلی را مستقل از یکدیگر دریافت می‌کنند. برنامه‌ریز بر اساس آن درخواست، برنامهٔ سفر تهیه می‌کند؛ در این گراف نمی‌تواند از پاسخ پژوهشگر استفاده کند. رویدادهای خروجی گردش‌کار را به‌صورت جریانی دریافت کنید تا هر پاسخ را با « `event.executor_id`» مشخص کنید؛ ترتیب تکمیل ممکن است متفاوت باشد، بنابراین بر اساس جایگاه پاسخ‌ها معنایی برای آن‌ها در نظر نگیرید.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

اگر برنامه‌ریز باید از یافته‌های پژوهشگر استفاده کند، به‌جای پخش هم‌زمان از یک یال ترتیبی استفاده کنید:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

گراف ترتیبی خروجی پژوهشگر را پیش از اجرای برنامه‌ریز به او منتقل می‌کند. برای آشنایی با این الگو، نمونهٔ [گردش‌کار ترتیبی](#case-2-multi-step-sequential-workflow) را ببینید.

#### .NET (C\#) تحلیل پیاده‌سازی

در .NET، این الگو به تعریف صریح‌تری نیاز دارد. اجراکننده‌های سفارشی (`ConcurrentStartExecutor` و `ConcurrentAggregationExecutor`) برای پیاده‌سازی منطق پخش و گردآوری ساخته می‌شوند.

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

سپس `WorkflowBuilder` از « `AddFanOutEdge` » و « `AddFanInBarrierEdge` » برای ساخت گراف با این اجراکننده‌های سفارشی و عامل‌ها استفاده می‌کند.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### مورد ۴: گردش‌کار شرطی

گردش‌کارهای شرطی منطق انشعابی را وارد می‌کنند و به سامانه اجازه می‌دهند بر اساس نتایج میانی مسیرهای متفاوتی را طی کند.

#### پیش‌زمینهٔ سناریو

این گردش‌کار، ایجاد و انتشار یک آموزش فنی را خودکار می‌کند.

1.  **عامل مروج فناوری**: بر اساس طرح کلی و نشانی‌های اینترنتی داده‌شده، پیش‌نویس آموزش را می‌نویسد.
2.  **عامل بازبین محتوا**: پیش‌نویس را بررسی می‌کند و می‌سنجد که آیا شمار واژه‌ها بیش از ۲۰۰ است یا نه.
3.  **شاخهٔ شرطی**:
      * **در صورت تأیید (`Yes`)**: گردش‌کار به `Publisher-Agent`.
      * **در صورت رد (`No`)**: گردش‌کار متوقف می‌شود و دلیل رد را خروجی می‌دهد.
4.  **عامل ناشر**: اگر پیش‌نویس تأیید شود، این عامل محتوا را در یک فایل Markdown ذخیره می‌کند.

#### تحلیل پیاده‌سازی Python

این نمونه از یک تابع سفارشی، `select_targets`، برای پیاده‌سازی منطق شرطی استفاده می‌کند. این تابع به « `add_multi_selection_edge_group` » داده می‌شود و گردش‌کار را بر اساس فیلد « `review_result` » در خروجی بازبین هدایت می‌کند.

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

اجراکننده‌های سفارشی مانند `to_reviewer_result` برای تجزیهٔ خروجی JSON عامل‌ها و تبدیل آن به اشیای با نوع مشخص استفاده می‌شوند تا تابع انتخاب بتواند آن‌ها را بررسی کند.

#### .NET (C\#) تحلیل پیاده‌سازی

در .NET، نویسنده از اتصال Grounding with Bing Search پروژه استفاده می‌کند. پاسخ ساختاریافتهٔ بازبین به یک `ReviewResult`تبدیل می‌شود؛ شرط‌های یالِ نوع‌دار، ناشر Code Interpreter یا اعلان بازنگری را انتخاب می‌کنند.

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

فقط `Yes` به `publishExecutor`; `No` می‌رسد و دلیل و پیش‌نویس را برای بازنگری بازمی‌گرداند. اجراکنندهٔ بازبینی هر مقدار دیگری را رد می‌کند.

## جمع‌بندی

Microsoft Agent Framework Workflow بنیانی نیرومند و انعطاف‌پذیر برای هماهنگ‌سازی سامانه‌های پیچیدهٔ چندعاملی فراهم می‌کند. توسعه‌دهندگان با بهره‌گیری از معماری مبتنی بر گراف و اجزای اصلی آن می‌توانند گردش‌کارهای پیشرفته‌ای را در Python و .NET طراحی و پیاده‌سازی کنند. این چارچوب چه برای پردازش ترتیبی ساده، چه برای اجرای موازی و چه برای منطق شرطی پویا، ابزارهایی برای ساخت راهکارهای هوش مصنوعی توانمند، مقیاس‌پذیر و ایمن از نظر نوع داده ارائه می‌دهد.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->