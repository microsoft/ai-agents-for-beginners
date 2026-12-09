# بناء تطبيقات متعددة الوكلاء باستخدام سير عمل Microsoft Agent Framework

سيرشدك هذا البرنامج التعليمي إلى فهم التطبيقات متعددة الوكلاء وبنائها باستخدام Microsoft Agent Framework. سنستكشف المفاهيم الأساسية للأنظمة متعددة الوكلاء، ونتعمق في بنية مكوّن Workflow في إطار العمل، ونتناول أمثلة عملية في كل من Python و.NET لأنماط سير العمل المختلفة.

### متطلبات Microsoft Foundry الأساسية لسير العمل الشرطي

يتطلب سير العمل الشرطي في الدرس 8 مشروع Foundry يتضمن عملية نشر تدعم Responses API والإخراج المنظم والأدوات المضمّنة في العينة. كما يتطلب مورد **Grounding with Bing Search** مدفوعًا ومتصلًا بالمشروع. يجب أن تتمتع الهوية التي سجلت الدخول بها بدور **Foundry User** في المشروع وبإذن استخدام اتصال Bing. اطلب من مسؤول المشروع الذي لديه دور **Foundry Project Manager** إنشاء الاتصال أو تغييره. اتبع [إعداد الدورة التدريبية](../../../00-course-setup/README.md) لإعداد تسجيل الدخول إلى Azure والاتصال.

## 1\. فهم الأنظمة متعددة الوكلاء

وكيل الذكاء الاصطناعي هو نظام يتجاوز قدرات نموذج اللغة الكبير (LLM) القياسي. يمكنه إدراك بيئته واتخاذ القرارات والإجراءات لتحقيق أهداف محددة. يتضمن النظام متعدد الوكلاء عدة وكلاء يتعاونون لحل مشكلة يصعب على وكيل واحد التعامل معها بمفرده أو يستحيل عليه ذلك.

### سيناريوهات التطبيق الشائعة

  * **حل المشكلات المعقدة**: تقسيم مهمة كبيرة (مثل التخطيط لفعالية على مستوى الشركة) إلى مهام فرعية أصغر تتولاها وكلاء متخصصون (مثل وكيل للميزانية، ووكيل للخدمات اللوجستية، ووكيل للتسويق).
  * **المساعدون الافتراضيون**: وكيل مساعد أساسي يفوض مهامًا مثل الجدولة والبحث والحجز إلى وكلاء متخصصين آخرين.
  * **إنشاء المحتوى آليًا**: سير عمل يصوغ فيه أحد الوكلاء المحتوى، ويراجعه وكيل آخر للتحقق من الدقة والنبرة، ثم ينشره وكيل ثالث.

### أنماط الأنظمة متعددة الوكلاء

يمكن تنظيم الأنظمة متعددة الوكلاء وفق عدة أنماط تحدد طريقة تفاعلها:

  * **تسلسلي**: يعمل الوكلاء بترتيب محدد مسبقًا، مثل خط التجميع. يصبح ناتج أحد الوكلاء مدخلًا للوكيل التالي.
  * **متزامن**: يعمل الوكلاء بالتوازي على أجزاء مختلفة من المهمة، ثم تُجمع نتائجهم في النهاية.
  * **شرطي**: يتبع سير العمل مسارات مختلفة استنادًا إلى ناتج أحد الوكلاء، على غرار عبارة if-then-else.

## 2\. بنية سير العمل في Microsoft Agent Framework

نظام سير العمل في Agent Framework هو محرك تنسيق متقدم مصمم لإدارة التفاعلات المعقدة بين عدة وكلاء. وهو مبني على بنية قائمة على الرسم البياني تستخدم [نموذج تنفيذ بأسلوب Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf)، حيث تتم المعالجة ضمن خطوات متزامنة تُسمى «الخطوات الفائقة».

### المكوّنات الأساسية

تتكون البنية من ثلاثة أجزاء رئيسية:

1.  **المنفذات**: هذه هي وحدات المعالجة الأساسية. في أمثلتنا، يُعد `Agent` نوعًا من المنفذات. يمكن أن يكون لكل منفذ عدة معالجات للرسائل تُستدعى تلقائيًا استنادًا إلى نوع الرسالة المستلمة.
2.  **الحواف**: تحدد هذه المسار الذي تسلكه الرسائل بين المنفذات. يمكن أن تتضمن الحواف شروطًا، مما يسمح بالتوجيه الديناميكي للمعلومات عبر الرسم البياني لسير العمل.
3.  **سير العمل**: ينسق هذا المكوّن العملية بأكملها، ويدير المنفذات والحواف والتدفق العام للتنفيذ. ويضمن معالجة الرسائل بالترتيب الصحيح، كما يبث الأحداث لمراقبة سير العمل.

*رسم تخطيطي يوضح المكوّنات الأساسية لنظام سير العمل.*

تتيح هذه البنية إنشاء تطبيقات متينة وقابلة للتوسع باستخدام أنماط أساسية مثل السلاسل التسلسلية، والتوزيع والتجميع للمعالجة المتوازية، ومنطق switch-case للتدفقات الشرطية.

## 3\. أمثلة عملية وتحليل الشيفرة البرمجية

لنستكشف الآن كيفية تنفيذ أنماط سير العمل المختلفة باستخدام إطار العمل. سنتناول شيفرات Python و.NET لكل مثال.

### الحالة 1: سير عمل تسلسلي أساسي

هذا أبسط الأنماط، حيث يُمرر ناتج أحد الوكلاء مباشرةً إلى وكيل آخر. يتضمن السيناريو وكيل `FrontDesk` في فندق يقدم توصية سفر، ثم يراجعها وكيل `Concierge`.

*رسم تخطيطي لسير العمل الأساسي FrontDesk -\> Concierge.*

#### خلفية السيناريو

يطلب مسافر توصية في باريس.

1.  يقترح وكيل `FrontDesk`، المصمم للإيجاز، زيارة متحف اللوفر.
2.  يتلقى وكيل `Concierge`، الذي يعطي الأولوية للتجارب الأصيلة، هذا الاقتراح. ويراجع التوصية ويقدم ملاحظاته، مقترحًا بديلًا محليًا أكثر وأقل استقطابًا للسياح.

#### تحليل تنفيذ Python

في مثال Python، نعرّف الوكيلين وننشئهما أولًا، مع تعليمات محددة لكل منهما.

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

بعد ذلك، يُستخدم `WorkflowBuilder` لإنشاء الرسم البياني. ويُعيّن `front_desk_agent` كنقطة البداية، كما تُنشأ حافة لربط ناتجه بـ `reviewer_agent`.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

أخيرًا، يُنفذ سير العمل باستخدام مطالبة المستخدم الأولية.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### تحليل تنفيذ .NET (C\#)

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

تشترك وكلاء .NET في عميل Responses يستند إلى نموذج من مشروع Microsoft Foundry. يوجه `WorkflowBuilder` توصية مكتب الاستقبال إلى المراجع.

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

ثم يُشغّل سير العمل باستخدام رسالة المستخدم، وتُبث النتائج إليه.

### الحالة 2: سير عمل تسلسلي متعدد الخطوات

يوسع هذا النمط التسلسل الأساسي ليشمل مزيدًا من الوكلاء. وهو مثالي للعمليات التي تتطلب مراحل متعددة من التنقيح أو التحويل.

#### خلفية السيناريو

يقدم مستخدم صورة لغرفة معيشة ويطلب عرض سعر للأثاث.

1.  **وكيل المبيعات**: يحدد قطع الأثاث في الصورة وينشئ قائمة بها.
2.  **وكيل الأسعار**: يأخذ قائمة القطع ويقدم تفصيلًا للأسعار، يتضمن خيارات اقتصادية ومتوسطة وفاخرة.
3.  **وكيل عرض الأسعار**: يستلم القائمة المسعّرة وينسقها في مستند عرض أسعار رسمي بصيغة Markdown.

*رسم تخطيطي لسير العمل المبيعات -\> الأسعار -\> عرض الأسعار.*

#### تحليل تنفيذ Python

تُعرّف ثلاثة وكلاء، لكل منهم دور متخصص. ويُنشأ سير العمل باستخدام `add_edge` لإنشاء سلسلة: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

المدخل هو `ChatMessage` يتضمن نصًا ومعرّف URI للصورة. ويتولى إطار العمل تمرير ناتج كل وكيل إلى الوكيل التالي في التسلسل إلى أن يُنشأ عرض السعر النهائي.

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

#### تحليل تنفيذ .NET (C\#)

يحاكي مثال .NET إصدار Python. تُنشأ ثلاثة وكلاء (`salesAgent` و`priceAgent` و`quoteAgent`). ويربطهم `WorkflowBuilder` بالتتابع.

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

تُنشأ رسالة المستخدم وتتضمن بيانات الصورة (بصيغة بايتات) ومطالبة نصية. تبدأ الطريقة `InProcessExecution.RunStreamingAsync` سير العمل، ويُلتقط الناتج النهائي من التدفق.

### الحالة 3: سير عمل متزامن

يُستخدم هذا النمط عندما يمكن تنفيذ المهام في الوقت نفسه لتوفير الوقت. ويتضمن «توزيعًا» على عدة وكلاء و«تجميعًا» لضم النتائج.

#### خلفية السيناريو

يطلب مستخدم التخطيط لرحلة إلى سياتل.

1.  **الموزع (التوزيع)**: يُرسل طلب المستخدم إلى وكيلين في الوقت نفسه.
2.  **وكيل البحث**: يبحث عن المعالم السياحية والطقس والاعتبارات المهمة لرحلة إلى سياتل في ديسمبر.
3.  **وكيل التخطيط**: ينشئ بشكل مستقل برنامج رحلة مفصلًا يومًا بيوم.
4.  **المجمّع (التجميع)**: تُجمع مخرجات وكيل البحث ووكيل التخطيط وتُعرض معًا بوصفها النتيجة النهائية.

*رسم تخطيطي لسير العمل المتزامن لوكيلي البحث والتخطيط.*

#### تحليل تنفيذ Python

يستخدم دفتر الملاحظات منفذ `InputDispatcher` لإرسال الطلب نفسه إلى كلا الوكيلين. ثم يوزع `WorkflowBuilder` الرسالة ويحدد الوكيلين كمنفذي إخراج:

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

يتلقى كلا الوكيلين الطلب الأصلي بشكل مستقل. ينشئ المخطط برنامج رحلة استنادًا إلى ذلك الطلب؛ ولا يمكنه استخدام رد وكيل البحث في هذا الرسم البياني. بث أحداث مخرجات سير العمل لتسمية كل إجابة باستخدام `event.executor_id`؛ فقد يختلف ترتيب الإكمال، لذا لا تستنتج دلالة من موضع الرد.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

إذا كان على المخطط استخدام نتائج بحث وكيل البحث، فاستخدم حافة تسلسلية بدلًا من التوزيع:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

يمرر الرسم البياني التسلسلي ناتج وكيل البحث إلى المخطط قبل تشغيله. راجع [مثال سير العمل التسلسلي](#case-2-multi-step-sequential-workflow) للاطلاع على هذا النمط.

#### تحليل تنفيذ .NET (C\#)

في .NET، يتطلب هذا النمط تعريفًا أكثر صراحة. تُنشأ منفذات مخصصة (`ConcurrentStartExecutor` و`ConcurrentAggregationExecutor`) للتعامل مع منطق التوزيع والتجميع.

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

ثم يستخدم `WorkflowBuilder` كلًا من `AddFanOutEdge` و`AddFanInBarrierEdge` لإنشاء الرسم البياني باستخدام هذه المنفذات المخصصة والوكلاء.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### الحالة 4: سير عمل شرطي

تقدم تدفقات العمل الشرطية منطق التفرع، مما يسمح للنظام باتباع مسارات مختلفة استنادًا إلى النتائج الوسيطة.

#### خلفية السيناريو

يعمل سير العمل هذا على أتمتة إنشاء برنامج تعليمي تقني ونشره.

1.  **وكيل التوعية التقنية**: يكتب مسودة البرنامج التعليمي استنادًا إلى مخطط تفصيلي وعناوين URL محددة.
2.  **وكيل مراجعة المحتوى**: يراجع المسودة ويتحقق مما إذا كان عدد كلماتها يزيد على 200 كلمة.
3.  **التفرع الشرطي**:
      * **إذا تمت الموافقة (`Yes`)**: ينتقل سير العمل إلى `Publisher-Agent`.
      * **إذا رُفضت (`No`)**: يتوقف سير العمل ويُخرج سبب الرفض.
4.  **وكيل النشر**: إذا تمت الموافقة على المسودة، يحفظ هذا الوكيل المحتوى في ملف Markdown.

#### تحليل تنفيذ Python

يستخدم هذا المثال دالة مخصصة، `select_targets`، لتنفيذ المنطق الشرطي. وتُمرر هذه الدالة إلى `add_multi_selection_edge_group` وتوجّه سير العمل استنادًا إلى الحقل `review_result` من ناتج المراجع.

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

تُستخدم منفذات مخصصة مثل `to_reviewer_result` لتحليل ناتج JSON من الوكلاء وتحويله إلى كائنات ذات أنواع محددة بقوة يمكن لدالة الاختيار فحصها.

#### تحليل تنفيذ .NET (C\#)

في .NET، يستخدم كاتب المسودة اتصال Grounding with Bing Search الخاص بالمشروع. ويصبح الرد المنظم للمراجع `ReviewResult`؛ وتحدد شروط الحواف ذات الأنواع الناشر Code Interpreter أو إشعار المراجعة.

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

يصل `Yes` وحده إلى `publishExecutor`؛ ويرسل `No` السبب والمسودة للمراجعة. ويرفض منفذ المراجعة أي قيمة أخرى.

## الخلاصة

يوفر Microsoft Agent Framework Workflow أساسًا متينًا ومرنًا لتنسيق الأنظمة المعقدة متعددة الوكلاء. وبالاستفادة من بنيته القائمة على الرسم البياني ومكوّناته الأساسية، يستطيع المطورون تصميم تدفقات عمل متطورة وتنفيذها في كل من Python و.NET. سواء كان تطبيقك يتطلب معالجة تسلسلية بسيطة أو تنفيذًا متوازيًا أو منطقًا شرطيًا ديناميكيًا، يوفر إطار العمل الأدوات اللازمة لبناء حلول قوية وقابلة للتوسع وآمنة من حيث الأنواع ومدعومة بالذكاء الاصطناعي.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->