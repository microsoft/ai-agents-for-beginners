# بناء أنظمة التواصل بين الوكلاء باستخدام MCP

> يستخدم هذا المثال MCP Python SDK 2.3.0 لتوضيح Streamable HTTP، وتحديثات التقدم، وطلب المدخلات البشرية، ومخزن أحداث داخل الذاكرة. ولا يحتفظ بجلسات العميل عبر عمليات إعادة تشغيل العملية. ولا يُستخدم أخذ العينات الذي يبدأه الخادم؛ اتصل مباشرةً بموفّر نموذج عندما يحتاج الخادم إلى محتوى مُنشأ بواسطة نموذج.

يوفّر MCP طريقة قياسية للمضيفين للاتصال بالأدوات والبيانات. يركّز هذا المثال على الأنماط الحالية في SDK لاستخدام Streamable HTTP، وإشعارات التقدم، وطلب المدخلات. للاطلاع على إرشادات التكامل الحالية مع Agent Framework، راجع [دليل ترحيل MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

يستخدم العميل المستقل `ClientSession` لتوضيح عمليات رد الاتصال الخاصة بالتقدم وطلب المدخلات على مستوى البروتوكول مباشرةً. وهذا منفصل عن حقن جلسة منخفضة المستوى في أداة MCP ضمن Agent Framework؛ وبالنسبة إلى أدوات MCP التي يديرها إطار العمل، استخدم دورة الحياة عالية المستوى `mcp.Client` الموضحة في دليل الترحيل.

## مفهوم خاطئ حول الوكيل/الأداة

مع تزايد استكشاف المطورين للأدوات ذات السلوك الوكيلي (التي تعمل لفترات طويلة، وقد تتطلب مدخلات إضافية أثناء التنفيذ، وما إلى ذلك)، يشيع الاعتقاد خطأً بأن MCP غير مناسب، وذلك أساسًا لأن الأمثلة المبكرة على بدائية الأدوات فيه ركزت على أنماط بسيطة للطلب والاستجابة.

يمكن لأدوات MCP دعم سلوك الوكلاء طويل الأمد عندما ينفّذ المضيف والخادم ميزات البروتوكول ذات الصلة:

- **البث والنتائج الجزئية**: تحديثات تقدم آنية أثناء التنفيذ
- **إعادة تشغيل الأحداث**: يمكن للخادم توفير مخزن أحداث لتدفقات إعادة الاتصال المدعومة؛ ومخزن هذا المثال داخل الذاكرة وغير دائم.
- **الاستمرارية**: يمكن للموارد الدائمة الاحتفاظ بحالة المهمة عبر عمليات إعادة تشغيل الخادم عند تخزينها في مخزن دائم.
- **تعدد الأدوار**: يتيح طلب المدخلات للخادم طلب إدخال بشري. أما المحتوى المُنشأ بواسطة نموذج، فاتصل بموفّر مباشرةً بدلًا من بدء تكاملات جديدة لأخذ العينات من جهة الخادم.

يمكن تركيب هذه الميزات معًا لتمكين تطبيقات معقدة ذات طابع وكيلي ومتعددة الوكلاء، مع نشرها جميعًا باستخدام بروتوكول MCP.

للإشارة، سنستخدم مصطلح «وكيل» للدلالة على «أداة» متاحة على خادم MCP. وهذا يفترض وجود تطبيق مضيف ينفّذ عميل MCP ينشئ جلسة مع خادم MCP ويمكنه استدعاء الوكيل.

## ما الذي يجعل أداة MCP «ذات طابع وكيلي»؟

قبل الخوض في التنفيذ، لنحدّد إمكانات البنية التحتية اللازمة لدعم الوكلاء طويلي الأمد.

> سنعرّف الوكيل بأنه كيان قادر على العمل باستقلالية على مدى فترات طويلة، والتعامل مع مهام معقدة قد تتطلب تفاعلات متعددة أو تعديلات بناءً على ملاحظات آنية.

### 1. البث والنتائج الجزئية

لا تناسب أنماط الطلب والاستجابة التقليدية المهام طويلة الأمد. تحتاج الوكلاء إلى توفير ما يلي:

- تحديثات التقدم الآنية
- نتائج وسيطة

**دعم MCP**: تتيح إشعارات تحديث الموارد بث النتائج الجزئية، إلا أن ذلك يتطلب تصميمًا دقيقًا لتجنب التعارض مع نموذج الطلب/الاستجابة 1:1 في JSON-RPC.

| الميزة                    | حالة الاستخدام                                                                                                                                                                       | دعم MCP                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| تحديثات التقدم الآنية | يطلب المستخدم مهمة لترحيل قاعدة شيفرة. يبث الوكيل التقدم: "10% - تحليل التبعيات... 25% - تحويل ملفات TypeScript... 50% - تحديث عمليات الاستيراد..."          | ✅ إشعارات التقدم                                                                  |
| النتائج الجزئية            | تبث مهمة «إنشاء كتاب» نتائج جزئية، مثل: 1) مخطط الحبكة، 2) قائمة الفصول، 3) كل فصل عند اكتماله. يمكن للمضيف الفحص أو الإلغاء أو إعادة التوجيه في أي مرحلة. | ✅ يمكن «توسيع» الإشعارات لتتضمن نتائج جزئية؛ راجع المقترحات في PR 383 و776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>الشكل 1:</strong> يوضح هذا المخطط كيف يبث وكيل MCP تحديثات التقدم الآنية والنتائج الجزئية إلى التطبيق المضيف أثناء مهمة طويلة الأمد، ما يتيح للمستخدم متابعة التنفيذ في الوقت الفعلي.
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

- إعادة الاتصال بعد انقطاع اتصال العميل
- المتابعة من حيث توقفت (إعادة تسليم الرسائل)

**دعم MCP**: يمكن لـ Streamable HTTP إعادة تشغيل الأحداث المخزنة عندما يوفّر الخادم مخزن أحداث. إن `SimpleEventStore` في هذا المستودع موجود في الذاكرة، لذا تُفقد محتوياته عند توقف الخادم. تغطي أمثلة العميل باستخدام SDK 2.x هنا الاتصالات النشطة؛ لكنها لا تحتفظ بمعرّفات جلسات العميل ولا تستأنف عملية العميل بعد إعادة تشغيلها.

| الميزة      | حالة الاستخدام                                                                                                                                                   | دعم MCP                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| إعادة تشغيل الأحداث | يعيد العميل الاتصال بينما لا يزال الخادم قيد التشغيل، ويطلب الأحداث التي تلي معرّف حدث مخزّنًا. | ✅ يمكن لـ Streamable HTTP إعادة تشغيل الأحداث عند إعداد مخزن للأحداث؛ يستخدم هذا المثال تخزينًا داخل الذاكرة. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>الشكل 2:</strong> يوضح هذا المخطط نمط إعادة تشغيل الأحداث من جهة الخادم. لا يبقى مخزن هذا المثال الموجود في الذاكرة بعد إعادة تشغيل الخادم، كما أن العميل لا يحتفظ بحالة الجلسة.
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

**دعم MCP**: يدعم MCP الآن نوع إرجاع رابط مورد لاستدعاءات الأدوات. ومن الأنماط الممكنة اليوم تصميم أداة تنشئ موردًا وتعيد رابطًا إليه فورًا. ويمكن للأداة مواصلة معالجة المهمة في الخلفية وتحديث المورد. وفي المقابل، يمكن للعميل اختيار استطلاع حالة هذا المورد للحصول على نتائج جزئية أو كاملة (استنادًا إلى تحديثات المورد التي يوفرها الخادم)، أو الاشتراك في المورد لتلقي إشعارات التحديث.

من قيود هذا النهج أن استطلاع الموارد أو الاشتراك في تحديثاتها قد يستهلك موارد، مع ما يترتب على ذلك من آثار عند التوسع. هناك مقترح مجتمعي مفتوح (يشمل #992) يستكشف إمكانية تضمين خطافات ويب أو مشغّلات يمكن للخادم استدعاؤها لإخطار تطبيق العميل/المضيف بالتحديثات.

| الميزة    | حالة الاستخدام                                                                                                                                        | دعم MCP                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| الاستمرارية | يتعطل الخادم أثناء مهمة ترحيل البيانات. تبقى النتائج والتقدم بعد إعادة التشغيل، ويمكن للعميل التحقق من الحالة ومتابعة العمل من مورد دائم. | ✅ روابط الموارد مع التخزين الدائم وإشعارات الحالة |

من الأنماط الشائعة اليوم تصميم أداة تنشئ موردًا وتعيد رابطًا إليه فورًا. ويمكن للأداة معالجة المهمة في الخلفية، وإصدار إشعارات بالموارد تُستخدم كتحديثات للتقدم أو تتضمن نتائج جزئية، وتحديث محتوى المورد حسب الحاجة.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>الشكل 3:</strong> يوضح هذا المخطط كيفية استخدام وكلاء MCP للموارد الدائمة وإشعارات الحالة لضمان استمرار المهام طويلة الأمد بعد إعادة تشغيل الخادم، ما يسمح للعملاء بالتحقق من التقدم واسترجاع النتائج حتى بعد الأعطال.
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

- توضيح أو موافقة بشرية
- مساعدة الذكاء الاصطناعي في القرارات المعقدة
- تعديل المعلمات ديناميكيًا

**دعم MCP**: يتيح طلب المدخلات الحصول على إدخال بشري. ويوصي دليل ترحيل Agent Framework بعدم إضافة تكاملات جديدة لأخذ العينات التي يبدأها الخادم؛ استدعِ موفّر النموذج مباشرةً من الخادم عند الحاجة إلى محتوى مُنشأ بالذكاء الاصطناعي.

| الميزة                 | حالة الاستخدام                                                                                                                                     | دعم MCP                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| التفاعلات متعددة الأدوار | يطلب وكيل حجز السفر من المستخدم تأكيد السعر قبل إتمام معاملة الحجز. | ✅ طلب المدخلات لإدخال بشري |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>الشكل 4:</strong> يصوّر هذا المخطط كيف يمكن لخادم MCP طلب إدخال بشري أثناء التنفيذ؛ وتظل استدعاءات النماذج من مسؤولية التطبيق/الموفّر.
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

يستخدم هذا المثال MCP Python SDK 2.3.0 مع Streamable HTTP. ويوضح إشعارات التقدم وطلب المدخلات؛ كما يتضمن الخادم مخزن أحداث داخل الذاكرة لتوضيح إعادة تشغيل الأحداث. ولا يحتفظ العميل التفاعلي بمعرّفات الجلسات ولا يستأنف العمل بعد إعادة تشغيل العملية.

تحديدًا، ننفّذ خادمًا يتضمن أداتَي وكيل أساسيتين:

- **وكيل السفر** - يحاكي خدمة حجز سفر تتضمن تأكيد السعر عبر طلب المدخلات
- **وكيل البحث** - يحاكي سير عمل بحثيًا، ويوضح أنه لا يستعلم من المصادر أو من نموذج

توضح كلتا الأداتين تحديثات التقدم. كما تطلب أداة السفر تأكيدًا بشريًا عبر طلب المدخلات. وتتجنب أداة البحث عمدًا أخذ العينات الذي يبدأه الخادم؛ وينبغي لخوادم الإنتاج استدعاء موفّر النموذج مباشرةً.

### مفاهيم التنفيذ الرئيسية

تعرض الأقسام التالية تنفيذ الوكيل من جهة الخادم ومعالجة المضيف من جهة العميل لكل قدرة:

#### البث وتحديثات التقدم - حالة المهمة الآنية

يتيح البث للوكلاء تقديم تحديثات آنية للتقدم أثناء المهام طويلة الأمد، ما يبقي المستخدمين على اطلاع بحالة المهمة ونتائجها الوسيطة.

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

#### طلب المدخلات - طلب إدخال المستخدم

يتيح طلب المدخلات للوكلاء طلب إدخال المستخدم أثناء التنفيذ. وهذا ضروري للحصول على التأكيدات أو التوضيحات أو الموافقات أثناء المهام طويلة الأمد.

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

**تنفيذ العميل (يوفر المضيف استدعاءً لطلب المدخلات):**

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

أداة البحث في هذا المثال هي عرض توضيحي للبروتوكول، وليست أداة بحث بالذكاء الاصطناعي: فهي تحاكي التقدم وتوضح صراحةً أنها لم تستعلم من المصادر أو من نموذج. عندما يحتاج الخادم إلى محتوى مُنشأ بواسطة نموذج، استدعِ الموفّر الذي تم إعداده مباشرةً. ويوصي دليل الترحيل الحالي لـ Agent Framework بعدم إضافة تكاملات جديدة لأخذ العينات من MCP التي يبدأها الخادم.

#### إعادة تشغيل الأحداث باستخدام مخزن أحداث

يمرّر الخادم `EventStore` إلى `MCPServer.streamable_http_app` كي يتمكن النقل من إعادة تشغيل الأحداث المخزنة. أما `SimpleEventStore` فهو موجود في الذاكرة ولا يدوم إلا طوال مدة تشغيل عملية الخادم. ولا تحتفظ عملاء SDK 2.x في هذا المثال بمعرّفات الجلسات ولا تستأنف العمل بعد إعادة تشغيل عملية العميل.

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

يمكن لتطبيق المضيف إعادة الاتصال وطلب إعادة تشغيل الأحداث عندما يحتفظ بحالة النقل المطلوبة. لا ينفّذ هذا المثال عمدًا استمرارية الحالة من جهة العميل؛ وينبغي لتطبيقات الإنتاج استخدام دورة حياة SDK الحالية ومخزن مهام دائم بدلًا من نسخ نمط قديم يعتمد على ملفات الرموز المميزة.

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

**الملفات الرئيسية:**

- **`server/server.py`** - خادم MCP يتضمن تأكيد السفر، ومحاكاة البحث، وتحديثات التقدم، وتخزينًا اختياريًا للأحداث
- **`client/client.py`** - عميل تفاعلي لـ MCP SDK 2.x يستخدم واجهات Streamable HTTP والتقدم وطلب المدخلات الحالية
- **`client/long_running_client.py`** - عرض توضيحي غير تفاعلي لإشعارات التقدم
- **`server/event_store.py`** - تنفيذان لمخزن الأحداث: داخل الذاكرة وباستخدام SQLite

## التوسع إلى التواصل بين وكلاء متعددين باستخدام MCP

يمكن توسيع التنفيذ أعلاه ليشمل أنظمة متعددة الوكلاء عبر تعزيز ذكاء التطبيق المضيف ونطاقه:

- **التقسيم الذكي للمهام**: يحلل المضيف طلبات المستخدم المعقدة ويقسمها إلى مهام فرعية لوكلاء متخصصين مختلفين
- **التنسيق بين خوادم متعددة**: يحتفظ المضيف باتصالات مع خوادم MCP متعددة، يعرض كل منها قدرات مختلفة للوكلاء
- **إدارة حالة المهام**: يتتبع المضيف التقدم عبر مهام متعددة ومتزامنة للوكلاء، مع معالجة التبعيات وتسلسل التنفيذ
- **المرونة وإعادة المحاولة**: يدير المضيف حالات الفشل، وينفّذ منطق إعادة المحاولة، ويعيد توجيه المهام عند تعذّر الوصول إلى الوكلاء
- **تركيب النتائج**: يدمج المضيف مخرجات الوكلاء المتعددين في نتائج نهائية متماسكة

يتطور المضيف من عميل بسيط إلى منسّق ذكي، ينسّق قدرات الوكلاء الموزعة مع الحفاظ على أساس بروتوكول MCP نفسه.

## الخلاصة

يمكن لأدوات MCP عرض التقدم وطلب إدخال المستخدم دون تولّي مسؤوليات موفّر النماذج لدى المضيف. اجعل حالة العميل/الخادم واضحة، واستخدم تخزينًا دائمًا عندما يلزم أن تستمر المهمة بعد إعادة تشغيل العملية.

## البدء

هل أنت مستعد لبناء نظامك الخاص للتواصل بين الوكلاء؟ اتبع هذه الخطوات:

### 1. تشغيل العرض التوضيحي

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**الأوامر المتاحة في الوضع التفاعلي:**

- `travel_agent` - حجز سفر مع تأكيد السعر عبر طلب المدخلات
- `research_agent` - محاكاة سير عمل بحثي (لا يجري الاستعلام من مصادر أو نموذج)
- `list` - عرض جميع الأدوات المتاحة
- `help` - عرض تعليمات مفصلة للأوامر
- `quit` - إنهاء العميل

شغّل عرض التقدم القصير في نافذة طرفية أخرى باستخدام:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

يُفقد مخزن الأحداث الموجود في الذاكرة عند توقف الخادم. ولا يستأنف هذا المثال عمل العميل بعد إعادة تشغيل العملية.

### 2. الاستكشاف والتوسيع

- **استكشف الأمثلة**: اطّلع على [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **انضم إلى المجتمع**: شارك في نقاشات MCP على GitHub
- **جرّب بنفسك**: ابدأ بأداة بسيطة، ثم أضف إشعارات التقدم وطلب المدخلات والتنسيق بين عدة وكلاء

يوضح هذا كيف يتيح MCP سلوكيات الوكلاء الذكية مع الحفاظ على بساطة الأدوات.

عمومًا، يتطور مواصفات بروتوكول MCP بسرعة؛ ويُشجَّع القارئ على مراجعة موقع الوثائق الرسمي للاطلاع على أحدث التحديثات - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->