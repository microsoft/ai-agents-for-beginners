# بناء تطبيقات متعددة الوكلاء باستخدام Microsoft Agent Framework Workflow

سيرشدك هذا الدرس إلى فهم التطبيقات متعددة الوكلاء وبنائها باستخدام Microsoft Agent Framework. سنستكشف المفاهيم الأساسية للأنظمة متعددة الوكلاء، ونتعمق في بنية مكوّن Workflow في إطار العمل، ونتناول أمثلة عملية باستخدام Python و.NET لأنماط سير العمل المختلفة.

### متطلبات Microsoft Foundry المسبقة لسير العمل الشرطي

يتطلب سير العمل الشرطي في الدرس 8 مشروع Foundry يتضمن عملية نشر تدعم Responses API والمخرجات المنظّمة والأدوات المضمّنة في العينة. كما يتطلب موردًا مدفوعًا من **Grounding with Bing Search** متصلًا بالمشروع. ويحتاج المستخدم الذي سجّل الدخول إلى **Foundry User** في المشروع، وإلى إذن استخدام اتصال Bing. اطلب من مسؤول المشروع الذي لديه **Foundry Project Manager** إنشاء الاتصال أو تغييره. اتبع [إعداد الدورة التدريبية](../../../00-course-setup/README.md) لتسجيل الدخول إلى Azure وإعداد الاتصال.

## 1\. فهم الأنظمة متعددة الوكلاء

وكيل الذكاء الاصطناعي هو نظام يتجاوز قدرات نموذج اللغة الكبير القياسي (LLM). إذ يمكنه استشعار بيئته واتخاذ القرارات وتنفيذ الإجراءات لتحقيق أهداف محددة. يتضمن النظام متعدد الوكلاء عدة وكلاء يتعاونون لحل مشكلة يصعب على وكيل واحد التعامل معها بمفرده أو يستحيل عليه ذلك.

### سيناريوهات التطبيقات الشائعة

  * **حل المشكلات المعقدة**: تقسيم مهمة كبيرة (مثل التخطيط لفعالية على مستوى الشركة) إلى مهام فرعية أصغر يتولاها وكلاء متخصصون (مثل وكيل للميزانية، ووكيل للخدمات اللوجستية، ووكيل للتسويق).
  * **المساعدون الافتراضيون**: وكيل مساعد أساسي يفوض مهام مثل جدولة المواعيد والبحث والحجز إلى وكلاء متخصصين آخرين.
  * **إنشاء المحتوى تلقائيًا**: سير عمل يصوغ فيه أحد الوكلاء المحتوى، ويراجعه وكيل آخر للتحقق من دقته ونبرته، ثم ينشره وكيل ثالث.

### أنماط الأنظمة متعددة الوكلاء

يمكن تنظيم الأنظمة متعددة الوكلاء وفق عدة أنماط تحدد كيفية تفاعلها:

  * **تسلسلي**: تعمل الوكلاء بترتيب محدد مسبقًا، مثل خط التجميع. ويصبح ناتج أحد الوكلاء مدخلًا للوكيل التالي.
  * **متزامن**: تعمل الوكلاء بالتوازي على أجزاء مختلفة من المهمة، ثم تُجمّع نتائجها في النهاية.
  * **شرطي**: يتبع سير العمل مسارات مختلفة استنادًا إلى ناتج أحد الوكلاء، على غرار عبارة if-then-else.

## 2\. بنية سير العمل في Microsoft Agent Framework

نظام سير العمل في Agent Framework هو محرك تنسيق متقدم مصمم لإدارة التفاعلات المعقدة بين عدة وكلاء. ويستند إلى بنية قائمة على الرسوم البيانية تستخدم [نموذج تنفيذ بأسلوب Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf)حيث تجري المعالجة في خطوات متزامنة تُسمى «الخطوات الفائقة».

### المكونات الأساسية

تتألف البنية من ثلاثة أجزاء رئيسية:

1.  **المنفّذات**: هذه هي وحدات المعالجة الأساسية. في أمثلتنا، يُعدّ `Agent` نوعًا من المنفّذات. ويمكن أن يكون لكل منفّذ عدة معالجات للرسائل، تُستدعى تلقائيًا بحسب نوع الرسالة المستلمة.
2.  **الحواف**: تحدد هذه مسار الرسائل بين المنفّذات. ويمكن أن تتضمن الحواف شروطًا تسمح بالتوجيه الديناميكي للمعلومات عبر رسم سير العمل البياني.
3.  **سير العمل**: ينسّق هذا المكوّن العملية بأكملها، إذ يدير المنفّذات والحواف وتدفق التنفيذ العام. كما يضمن معالجة الرسائل بالترتيب الصحيح، ويبث الأحداث لأغراض المراقبة.

*رسم توضيحي للمكونات الأساسية لنظام سير العمل.*

تتيح هذه البنية إنشاء تطبيقات متينة وقابلة للتوسع باستخدام أنماط أساسية مثل السلاسل التسلسلية، والتوزيع/والتجميع للمعالجة المتوازية، ومنطق switch-case للتدفقات الشرطية.

## 3\. أمثلة عملية وتحليل الشيفرة

لنستكشف الآن كيفية تطبيق أنماط سير العمل المختلفة باستخدام إطار العمل. سنتناول شيفرة Python و.NET لكل مثال.

### الحالة 1: سير عمل تسلسلي أساسي

هذا أبسط الأنماط، إذ يُمرر ناتج أحد الوكلاء مباشرةً إلى وكيل آخر. ويتضمن سيناريو حالتنا فندقًا `FrontDesk` يقدّم توصية سفر، ثم يراجعها وكيل `Concierge` .

*رسم تخطيطي لسير عمل FrontDesk -\> Concierge الأساسي.*

#### خلفية السيناريو

يطلب مسافر توصية في باريس.

1.  يقترح وكيل `FrontDesk` ، المصمم للإيجاز، زيارة متحف اللوفر.
2.  يتلقى وكيل `Concierge` ، الذي يعطي الأولوية للتجارب الأصيلة، هذا الاقتراح. ويراجع التوصية ويقدم ملاحظاته، مقترحًا بديلًا محليًا أكثر وأقل جذبًا للسياح.

#### تحليل التنفيذ باستخدام Python

في مثال Python، نحدد الوكيلين وننشئهما أولًا، ولكل منهما تعليمات محددة.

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

بعد ذلك، يُستخدم `WorkflowBuilder` لبناء الرسم البياني. ويبدأ `front_desk_agent` سير العمل ويمرر استجابته إلى `reviewer_agent`. وتكون استجابة المراجع هي ناتج سير العمل.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

أخيرًا، يُنفّذ سير العمل باستخدام موجه المستخدم الأولي.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) تحليل التنفيذ

يتبع تنفيذ .NET منطقًا مشابهًا جدًا. أولًا، تُعرّف ثوابت لأسماء الوكلاء وتعليماتهم.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

تستخدم وكلاء .NET عميل Responses مشتركًا ومدعومًا بنموذج من مشروع Microsoft Foundry. `WorkflowBuilder` يوجّه توصية موظف الاستقبال إلى المراجع.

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

ثم يُشغّل سير العمل برسالة المستخدم، وتُبث النتائج مجددًا.

### الحالة 2: سير عمل تسلسلي متعدد الخطوات

يوسّع هذا النمط التسلسل الأساسي ليشمل مزيدًا من الوكلاء. وهو مثالي للعمليات التي تتطلب مراحل متعددة من التنقيح أو التحويل.

#### خلفية السيناريو

يطلب مستخدم عرض سعر للأثاث استنادًا إلى وصف أو صورة لغرفة معيشة.

1.  **وكيل المبيعات**: يحدد قطع الأثاث وينشئ قائمة بها.
2.  **وكيل التسعير**: يتلقى قائمة العناصر ويقدم تفصيلًا للأسعار، يتضمن خيارات اقتصادية ومتوسطة وفاخرة.
3.  **وكيل عرض السعر**: يتلقى القائمة المسعّرة ويحولها إلى مستند عرض سعر رسمي بتنسيق Markdown.

*رسم تخطيطي لسير عمل المبيعات -\> التسعير -\> عرض السعر.*

#### تحليل التنفيذ باستخدام Python

تُعرّف ثلاثة وكلاء، لكل منهم دور متخصص. ويُنشأ سير العمل باستخدام `add_edge` لإنشاء سلسلة: `sales_agent` -\> `price_agent` -\> `quote_agent`.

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

المدخل هو وصف نصي للغرفة. ويمرر كل وكيل استجابته إلى الوكيل التالي. وتكون استجابة وكيل عرض السعر ناتج سير العمل.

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

#### .NET (C\#) تحليل التنفيذ

يحاكي مثال .NET إصدار Python. ويُنشأ ثلاثة وكلاء (`salesAgent`, `priceAgent`, `quoteAgent`) . `WorkflowBuilder` يربطها بالتسلسل.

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

تُنشأ رسالة المستخدم باستخدام بيانات الصورة (بصيغة بايتات) وموجه النص. وتبدأ الطريقة `InProcessExecution.RunStreamingAsync` سير العمل، ويُلتقط الناتج النهائي من التدفق.

### الحالة 3: سير عمل متزامن

يُستخدم هذا النمط عندما يمكن تنفيذ المهام بالتزامن لتوفير الوقت. وهو يتضمن «توزيعًا» على عدة وكلاء و«تجميعًا» لضم النتائج.

#### خلفية السيناريو

يطلب مستخدم التخطيط لرحلة إلى سياتل.

1.  **الموزّع (التوزيع)**: يُرسل طلب المستخدم إلى وكيلين في الوقت نفسه.
2.  **وكيل البحث**: يبحث عن المعالم السياحية والطقس والاعتبارات المهمة لرحلة إلى سياتل في ديسمبر.
3.  **وكيل التخطيط**: يُعدّ بشكل مستقل برنامجًا مفصلًا للرحلة يومًا بيوم.
4.  **المجمّع (التجميع)**: تُجمع مخرجات وكيل البحث ومخطط الرحلة وتُعرض معًا بوصفها النتيجة النهائية.

*رسم تخطيطي لسير عمل متزامن لوكيلي البحث والتخطيط.*

#### تحليل التنفيذ باستخدام Python

يستخدم دفتر الملاحظات `InputDispatcher` لإرسال الطلب نفسه إلى كلا الوكيلين. `WorkflowBuilder` ثم يوزع تلك الرسالة ويحدد كلا الوكيلين كمنفّذين للمخرجات:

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

يتلقى كلا الوكيلين الطلب الأصلي بشكل مستقل. ويُعدّ المخطط برنامجًا للرحلة استنادًا إلى ذلك الطلب؛ ولا يمكنه استخدام استجابة وكيل البحث في هذا الرسم البياني. بث أحداث مخرجات سير العمل لتمييز كل إجابة باستخدام `event.executor_id`؛ فقد يختلف ترتيب الإكمال، لذا لا تستنتج معنى اعتمادًا على موضع الاستجابة.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

إذا كان على المخطط استخدام نتائج وكيل البحث، فاستخدم حافة تسلسلية بدلًا من التوزيع:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

يمرر الرسم البياني التسلسلي مخرجات وكيل البحث إلى المخطط قبل تشغيله. راجع [مثال سير العمل التسلسلي](#case-2-multi-step-sequential-workflow) للاطلاع على هذا النمط.

#### .NET (C\#) تحليل التنفيذ

في .NET، يتطلب هذا النمط تعريفًا أكثر صراحة. تُنشأ منفّذات مخصصة (`ConcurrentStartExecutor` و `ConcurrentAggregationExecutor`) للتعامل مع منطق التوزيع والتجميع.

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

ثم يستخدم `WorkflowBuilder` و `AddFanOutEdge` و `AddFanInBarrierEdge` لبناء الرسم البياني باستخدام هذه المنفّذات المخصصة والوكلاء.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### الحالة 4: سير عمل شرطي

تُدخل تدفقات العمل الشرطية منطق التفرع، ما يتيح للنظام اتباع مسارات مختلفة استنادًا إلى النتائج الوسيطة.

#### خلفية السيناريو

يؤتمت سير العمل هذا إنشاء درس تعليمي تقني ونشره.

1.  **وكيل التوعية التقنية**: يكتب مسودة الدرس التعليمي استنادًا إلى مخطط وروابط محددة.
2.  **وكيل مراجعة المحتوى**: يراجع المسودة ويتحقق مما إذا كان عدد كلماتها يتجاوز 200 كلمة.
3.  **فرع شرطي**:
      * **في حال الموافقة (`Yes`)**: يتابع سير العمل إلى `Publisher-Agent`.
      * **في حال الرفض (`No`)**: يتوقف سير العمل ويُخرج سبب الرفض.
4.  **وكيل النشر**: إذا تمت الموافقة على المسودة، يحفظ هذا الوكيل المحتوى في ملف Markdown.

#### تحليل التنفيذ باستخدام Python

يستخدم هذا المثال دالة مخصصة، `select_targets`، لتنفيذ المنطق الشرطي. وتُمرر هذه الدالة إلى `add_multi_selection_edge_group` وتوجّه سير العمل استنادًا إلى الحقل `review_result` من مخرجات المراجع.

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

تُستخدم منفّذات مخصصة مثل `to_reviewer_result` لتحليل مخرجات JSON من الوكلاء وتحويلها إلى كائنات ذات أنواع محددة بقوة، يمكن لدالة الاختيار فحصها.

#### .NET (C\#) تحليل التنفيذ

في .NET، يستخدم وكيل الصياغة اتصال Grounding with Bing Search الخاص بالمشروع. وتصبح الاستجابة المنظّمة للمراجع `ReviewResult`؛ وتحدد شروط الحواف ذات الأنواع المحددة ناشر Code Interpreter أو إشعار المراجعة.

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

فقط `Yes` يصل إلى `publishExecutor`; `No` يرسل السبب والمسودة مجددًا للمراجعة. ويرفض منفّذ المراجعة أي قيمة أخرى.

## الخلاصة

يوفر سير العمل في Microsoft Agent Framework أساسًا متينًا ومرنًا لتنسيق الأنظمة المعقدة متعددة الوكلاء. ومن خلال الاستفادة من بنيته القائمة على الرسوم البيانية ومكوناته الأساسية، يستطيع المطورون تصميم تدفقات عمل متقدمة وتنفيذها باستخدام Python و.NET. سواء كان تطبيقك يتطلب معالجة تسلسلية بسيطة أو تنفيذًا متوازيًا أو منطقًا شرطيًا ديناميكيًا، يوفر إطار العمل الأدوات اللازمة لبناء حلول قوية وقابلة للتوسع وآمنة من حيث الأنواع ومدعومة بالذكاء الاصطناعي.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->