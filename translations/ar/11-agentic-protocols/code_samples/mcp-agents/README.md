# بناء أنظمة اتصال من وكيل إلى وكيل باستخدام MCP

> يستخدم هذا المثال MCP Python SDK 2.3.0 لتوضيح HTTP القابل للبث، وتحديثات التقدم، وطلب المدخلات من البشر، ومخزن أحداث داخل الذاكرة. لا يحتفظ بجلسات العميل بعد إعادة تشغيل العملية. ولا يستخدم أخذ العينات الذي يبدأه الخادم؛ لذا اتصل مباشرةً بموفّر نموذج عندما يحتاج الخادم إلى محتوى مولّد بواسطة نموذج.

يوفّر MCP طريقة قياسية تتيح للمضيفين الاتصال بالأدوات والبيانات. يركّز هذا المثال على أنماط SDK الحالية لـ HTTP القابل للبث، وإشعارات التقدم، وطلب المدخلات. للاطلاع على إرشادات التكامل الحالية مع Agent Framework، راجع [دليل الترحيل إلى MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

يستخدم العميل المستقل `ClientSession` لتوضيح استدعاءات التقدم وطلب المدخلات مباشرةً على مستوى البروتوكول. وهذا منفصل عن تمرير جلسة منخفضة المستوى إلى أداة MCP في Agent Framework؛ أما أدوات MCP التي يديرها إطار العمل، فاستخدم دورة الحياة عالية المستوى `mcp.Client` الموضحة في دليل الترحيل.

## الوكيل/مفهوم خاطئ حول الأدوات

مع استكشاف مزيد من المطورين للأدوات ذات السلوك الوكيلي (التي تعمل لفترات طويلة، وقد تتطلب مدخلات إضافية أثناء التنفيذ، وما إلى ذلك)، من المفاهيم الخاطئة الشائعة أن MCP غير ملائم أساسًا لأن الأمثلة المبكرة على الأدوات فيه ركزت على أنماط بسيطة للطلب والاستجابة.

يمكن لأدوات MCP دعم السلوك الوكيلي طويل الأمد عندما ينفّذ المضيف والخادم ميزات البروتوكول المناسبة:

- **البث والنتائج الجزئية**: تحديثات التقدم في الوقت الفعلي أثناء التنفيذ
- **إعادة تشغيل الأحداث**: يمكن للخادم توفير مخزن أحداث لتدفقات إعادة الاتصال المدعومة؛ مخزن هذا المثال موجود في الذاكرة وغير دائم.
- **الاستمرارية**: يمكن للموارد الدائمة الاحتفاظ بحالة المهمة عبر عمليات إعادة تشغيل الخادم عند استخدام تخزين دائم.
- **تفاعلات متعددة الأدوار**: يتيح طلب المدخلات للخادم طلب معلومات من البشر. ولإنشاء محتوى بواسطة نموذج، اتصل بموفّر مباشرةً بدلًا من بدء تكاملات جديدة لأخذ العينات من جانب الخادم.

يمكن تركيب هذه الميزات معًا لتمكين تطبيقات وكيليّة ومعقدة متعددة الوكلاء، ونشرها جميعًا باستخدام بروتوكول MCP.

للتوضيح، سنشير إلى الوكيل بوصفه «أداة» متاحة على خادم MCP. وهذا يعني وجود تطبيق مضيف ينفّذ عميل MCP، وينشئ جلسة مع خادم MCP، ويمكنه استدعاء الوكيل.

## ما الذي يجعل أداة MCP «وكيلية»؟

قبل الخوض في التنفيذ، لنحدّد إمكانات البنية التحتية اللازمة لدعم الوكلاء الذين يعملون لفترات طويلة.

> سنعرّف الوكيل بأنه كيان قادر على العمل باستقلالية لفترات ممتدة، والتعامل مع مهام معقدة قد تتطلب تفاعلات متعددة أو تعديلات استنادًا إلى ملاحظات آنية.

### 1. البث والنتائج الجزئية

لا تناسب أنماط الطلب والاستجابة التقليدية المهام طويلة الأمد. تحتاج الوكلاء إلى تقديم:

- تحديثات التقدم في الوقت الفعلي
- نتائج مرحلية

**دعم MCP**: تتيح إشعارات تحديث الموارد بث النتائج الجزئية، لكن ذلك يتطلب تصميمًا دقيقًا لتجنب التعارض مع نموذج الطلب/والاستجابة 1:1 في JSON-RPC.

| الميزة                    | حالة الاستخدام                                                                                                                                                                       | دعم MCP                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| تحديثات التقدم في الوقت الفعلي | يطلب المستخدم مهمة لترحيل قاعدة شيفرة. يبث الوكيل التقدم: «10% - تحليل التبعيات... 25% - تحويل ملفات TypeScript... 50% - تحديث الاستيرادات...»          | ✅ إشعارات التقدم                                                                  |
| النتائج الجزئية            | تبث مهمة «إنشاء كتاب» نتائج جزئية، مثل: 1) مخطط الحبكة، 2) قائمة الفصول، 3) كل فصل عند اكتماله. ويمكن للمضيف فحص التنفيذ أو إلغاؤه أو إعادة توجيهه في أي مرحلة. | ✅ يمكن «توسيع» الإشعارات لتضمين نتائج جزئية؛ راجع المقترحات في PR 383 و776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>الشكل 1:</strong> يوضح هذا المخطط كيف يبث وكيل MCP تحديثات التقدم في الوقت الفعلي والنتائج الجزئية إلى التطبيق المضيف أثناء مهمة طويلة الأمد، ما يتيح للمستخدم متابعة التنفيذ لحظة بلحظة.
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

### 2. إمكانية الاستئناف

يجب أن تتعامل الوكلاء مع انقطاعات الشبكة بسلاسة:

- إعادة الاتصال بعد (العميل) انقطاع الاتصال
- المتابعة من حيث توقفت (إعادة تسليم الرسالة)

**دعم MCP**: يمكن لـ HTTP القابل للبث إعادة تشغيل الأحداث المخزنة عندما يوفّر الخادم مخزن أحداث. أما `SimpleEventStore` هذا المستودع فهو مخزن موجود في الذاكرة، ولذلك تُفقد محتوياته عند توقف الخادم. وتغطي أمثلة عميل SDK 2.x هنا الاتصالات النشطة؛ لكنها لا تحفظ معرّفات جلسات العميل أو تستأنف عملية العميل بعد إعادة التشغيل.

| الميزة      | حالة الاستخدام                                                                                                                                                   | دعم MCP                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| إعادة تشغيل الأحداث | يعيد العميل الاتصال بينما لا يزال الخادم قيد التشغيل، ويطلب الأحداث التي تلي معرّف حدث مخزنًا. | ✅ يمكن لـ HTTP القابل للبث إعادة تشغيل الأحداث عند إعداد مخزن أحداث؛ يستخدم هذا المثال تخزينًا في الذاكرة. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>الشكل 2:</strong> يوضح هذا المخطط نمط إعادة تشغيل الأحداث من جانب الخادم. لا يصمد المخزن الموجود في الذاكرة في هذا المثال بعد إعادة تشغيل الخادم، كما أن العميل لا يحفظ حالة الجلسة.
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

### 3. الاستمرارية

تحتاج الوكلاء طويلة الأمد إلى حالة دائمة:

- بقاء النتائج بعد إعادة تشغيل الخادم
- إمكانية استرجاع الحالة خارج نطاق الاتصال
- تتبّع التقدم عبر الجلسات

**دعم MCP**: يدعم MCP الآن نوع الإرجاع رابط مورد لاستدعاءات الأدوات. ومن الأنماط الممكنة حاليًا تصميم أداة تنشئ موردًا وتُرجع رابطًا إليه فورًا. ويمكن للأداة مواصلة معالجة المهمة في الخلفية وتحديث المورد. ويمكن للعميل بدوره اختيار استقصاء حالة هذا المورد للحصول على نتائج جزئية أو كاملة (استنادًا إلى تحديثات الموارد التي يوفّرها الخادم) أو الاشتراك في المورد لتلقي إشعارات التحديث.

من قيود هذا النهج أن استقصاء الموارد أو الاشتراك في تحديثاتها قد يستهلك الموارد، مع ما لذلك من تبعات عند التوسع. وهناك مقترح مجتمعي مفتوح (يتضمن #992) استكشاف إمكانية تضمين خطافات ويب أو مشغّلات يمكن للخادم استدعاؤها لإبلاغ العميل/والتطبيق المضيف بالتحديثات.

| الميزة    | حالة الاستخدام                                                                                                                                        | دعم MCP                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| الاستمرارية | يتعطل الخادم أثناء مهمة ترحيل البيانات. وتظل النتائج والتقدم محفوظين بعد إعادة التشغيل، ويمكن للعميل التحقق من الحالة ومواصلة العمل من المورد الدائم. | ✅ روابط الموارد مع تخزين دائم وإشعارات الحالة |

من الأنماط الشائعة حاليًا تصميم أداة تنشئ موردًا وتُرجع رابطًا إليه فورًا. ويمكن للأداة معالجة المهمة في الخلفية، وإصدار إشعارات الموارد التي تعمل كتحديثات للتقدم أو تتضمن نتائج جزئية، وتحديث محتوى المورد عند الحاجة.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>الشكل 3:</strong> يوضح هذا المخطط كيف تستخدم وكلاء MCP الموارد الدائمة وإشعارات الحالة لضمان استمرار المهام طويلة الأمد بعد إعادة تشغيل الخادم، ما يتيح للعملاء التحقق من التقدم واسترجاع النتائج حتى بعد حدوث أعطال.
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

### 4. التفاعلات متعددة الأدوار

غالبًا ما تحتاج الوكلاء إلى مدخلات إضافية أثناء التنفيذ:

- توضيح أو موافقة من شخص
- مساعدة الذكاء الاصطناعي في القرارات المعقدة
- تعديل المعلمات ديناميكيًا

**دعم MCP**: يتيح طلب المدخلات الحصول على معلومات من البشر. ويحذّر دليل الترحيل إلى Agent Framework من إنشاء تكاملات جديدة لأخذ العينات من جانب الخادم؛ لذا اتصل بموفّر النموذج مباشرةً من الخادم عند الحاجة إلى محتوى مولّد بالذكاء الاصطناعي.

| الميزة                 | حالة الاستخدام                                                                                                                                     | دعم MCP                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| التفاعلات متعددة الأدوار | يطلب وكيل حجز السفر من المستخدم تأكيد السعر قبل إتمام معاملة الحجز. | ✅ طلب المدخلات للحصول على معلومات من البشر |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>الشكل 4:</strong> يوضح هذا المخطط كيف يمكن لخادم MCP طلب مدخلات بشرية أثناء التنفيذ؛ وتظل استدعاءات النماذج من مسؤولية/موفّر التطبيق.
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

## تنفيذ وكلاء طويلة الأمد على MCP - نظرة عامة على الشيفرة

يستخدم هذا المثال MCP Python SDK 2.3.0 مع HTTP القابل للبث. ويوضح إشعارات التقدم وطلب المدخلات؛ كما يتضمن الخادم مخزن أحداث موجودًا في الذاكرة لتوضيح إعادة تشغيل الأحداث. ولا يحفظ العميل التفاعلي معرّفات الجلسات أو يستأنف العمل بعد إعادة تشغيل العملية.

على وجه التحديد، ننفّذ خادمًا يتضمن أداتين أساسيتين للوكلاء:

- **وكيل السفر** - يحاكي خدمة حجز سفر تتضمن تأكيد السعر عبر طلب المدخلات
- **وكيل البحث** - يحاكي سير عمل بحثيًا ويذكر أنه لا يستعلم عن المصادر أو عن نموذج

توضح كلتا الأداتين تحديثات التقدم. كما تطلب أداة السفر تأكيدًا بشريًا عبر طلب المدخلات. وتتجنب أداة البحث عمدًا أخذ العينات التي يبدأها الخادم؛ وينبغي لخوادم الإنتاج الاتصال بموفّر النموذج مباشرةً.

### مفاهيم التنفيذ الأساسية

توضح الأقسام التالية تنفيذ الوكيل على جانب الخادم ومعالجة المضيف على جانب العميل لكل إمكانية:

#### البث وتحديثات التقدم - حالة المهمة في الوقت الفعلي

يتيح البث للوكلاء تقديم تحديثات التقدم في الوقت الفعلي أثناء المهام طويلة الأمد، وإبقاء المستخدمين على اطلاع بحالة المهمة ونتائجها المرحلية.

**تنفيذ الخادم (يرسل الوكيل إشعارات التقدم):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**تنفيذ العميل (يتلقى المضيف تحديثات التقدم):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### طلب المدخلات - طلب معلومات من المستخدم

يتيح طلب المدخلات للوكلاء طلب معلومات من المستخدم أثناء التنفيذ. وهذا أساسي للتأكيدات أو الإيضاحات أو الموافقات خلال المهام طويلة الأمد.

**تنفيذ الخادم (يطلب الوكيل التأكيد):**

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

**تنفيذ العميل (يوفّر المضيف دالة رد لطلب المدخلات):**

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

#### استدعاءات النماذج

أداة البحث في هذا المثال عرض توضيحي للبروتوكول، وليست أداة بحث تعمل بالذكاء الاصطناعي: فهي تحاكي التقدم وتوضح صراحةً أنها لم تستعلم عن مصادر أو عن نموذج. عندما يحتاج الخادم إلى محتوى مولّد بواسطة نموذج، اتصل بالموفّر الذي أُعدّ له مباشرةً. ويحذّر دليل الترحيل الحالي إلى Agent Framework من إنشاء تكاملات جديدة لأخذ عينات MCP من جانب الخادم.

#### إعادة تشغيل الأحداث باستخدام مخزن أحداث

يمرر الخادم `EventStore` إلى `MCPServer.streamable_http_app` كي يتمكن النقل من إعادة تشغيل الأحداث المخزنة. `SimpleEventStore` موجود في الذاكرة ولا يستمر إلا طوال مدة تشغيل عملية الخادم. ولا تحفظ عملاء SDK 2.x في هذا المثال معرّفات الجلسات أو تستأنف العمل بعد إعادة تشغيل عملية العميل.

**تنفيذ مخزن الأحداث (يحتفظ الخادم بحالة الجلسة):**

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

يمكن للتطبيق المضيف إعادة الاتصال وطلب إعادة تشغيل الأحداث إذا احتفظ بحالة النقل المطلوبة. ولا ينفّذ هذا المثال عمدًا حفظ الحالة على جانب العميل؛ وينبغي لتطبيقات الإنتاج استخدام دورة حياة SDK الحالية ومخزن مهام دائم بدلًا من نسخ نمط قديم قائم على ملفات الرموز المميزة.

### تنظيم الشيفرة

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>الشكل 5:</strong> بنية نظام الوكلاء المستند إلى MCP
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

**الملفات الأساسية:**

- **`server/server.py`** - خادم MCP يتضمن تأكيدات السفر، ومحاكاة البحث، وتحديثات التقدم، وتخزين الأحداث اختياريًا
- **`client/client.py`** - عميل تفاعلي لـ MCP SDK 2.x يستخدم واجهات HTTP القابل للبث والتقدم وطلب المدخلات الحالية
- **`client/long_running_client.py`** - عرض توضيحي غير تفاعلي لإشعارات التقدم
- **`server/event_store.py`** - تطبيقات مخزن أحداث في الذاكرة وSQLite

## توسيع النظام ليشمل الاتصال بين عدة وكلاء عبر MCP

يمكن توسيع التنفيذ أعلاه ليشمل أنظمة متعددة الوكلاء من خلال تعزيز ذكاء التطبيق المضيف ونطاقه:

- **التقسيم الذكي للمهام**: يحلل المضيف طلبات المستخدم المعقدة ويجزئها إلى مهام فرعية لوكلاء متخصصين مختلفين
- **التنسيق بين خوادم متعددة**: يحافظ المضيف على اتصالات بخوادم MCP متعددة، يقدّم كل منها إمكانات مختلفة للوكلاء
- **إدارة حالة المهام**: يتتبع المضيف التقدم عبر مهام متعددة متزامنة للوكلاء، ويتولى إدارة التبعيات والتسلسل
- **المرونة وإعادة المحاولة**: يدير المضيف حالات الفشل، وينفّذ منطق إعادة المحاولة، ويعيد توجيه المهام عندما تصبح الوكلاء غير متاحة
- **تركيب النتائج**: يجمع المضيف مخرجات عدة وكلاء في نتائج نهائية متماسكة

يتطور المضيف من عميل بسيط إلى منسّق ذكي، ينسّق إمكانات الوكلاء الموزعة مع الحفاظ على أساس بروتوكول MCP نفسه.

## الخلاصة

يمكن لأدوات MCP إظهار التقدم وطلب مدخلات المستخدم دون تولّي مسؤوليات موفّر النماذج عن المضيف. اجعل حالة العميل/والخادم واضحة، واستخدم تخزينًا دائمًا عندما يلزم أن تصمد المهمة أمام إعادة تشغيل العمليات.

## البدء

هل أنت مستعد لبناء نظامك الخاص للاتصال بين الوكلاء؟ اتبع هذه الخطوات:

### 1. شغّل العرض التوضيحي

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**الأوامر المتاحة في الوضع التفاعلي:**

- `travel_agent` - حجز السفر مع تأكيد السعر عبر طلب المدخلات
- `research_agent` - محاكاة سير عمل بحثي (لا يجري الاستعلام عن مصادر أو نماذج)
- `list` - عرض جميع الأدوات المتاحة
- `help` - عرض تعليمات الأوامر بالتفصيل
- `quit` - إنهاء العميل

شغّل عرض التقدم القصير في نافذة طرفية أخرى باستخدام:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

يُفقد مخزن الأحداث الموجود في الذاكرة عند توقف الخادم. ولا يستأنف المثال عمل العميل بعد إعادة تشغيل العملية.

### 2. استكشف ووسّع

- **استكشف الأمثلة**: اطّلع على هذا المشروع [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **انضم إلى المجتمع**: شارك في نقاشات MCP على GitHub
- **جرّب**: ابدأ بأداة بسيطة، ثم أضف إشعارات التقدم وطلب المدخلات والتنسيق بين عدة وكلاء

يوضح هذا كيف يتيح بروتوكول MCP سلوكيات الوكلاء الذكية مع الحفاظ على البساطة القائمة على الأدوات.

بوجه عام، تتطور مواصفات بروتوكول MCP بسرعة؛ ويُشجَّع القارئ على مراجعة موقع الوثائق الرسمي للاطلاع على أحدث التحديثات - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->