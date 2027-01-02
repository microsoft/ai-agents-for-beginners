# MCP کے ساتھ ایجنٹ-سے-ایجنٹ مواصلاتی نظام بنانا

> یہ مثال MCP Python SDK 2.3.0 استعمال کرتے ہوئے Streamable HTTP، پیش رفت کی تازہ کاریوں، انسانی اِن پٹ کی درخواست، اور اِن میموری ایونٹ اسٹور کا مظاہرہ کرتی ہے۔ یہ عمل کے دوبارہ شروع ہونے کے بعد کلائنٹ سیشنز محفوظ نہیں رکھتی۔ سرور کی جانب سے sampling استعمال نہیں کی جاتی؛ جب سرور کو ماڈل سے تیار کردہ مواد درکار ہو تو براہِ راست کسی ماڈل فراہم کنندہ سے رابطہ کریں۔

MCP میزبانوں کو ٹولز اور ڈیٹا سے منسلک کرنے کا ایک معیاری طریقہ فراہم کرتا ہے۔ یہ نمونہ Streamable HTTP، پیش رفت کی اطلاعات، اور اِن پٹ کی درخواست کے لیے موجودہ SDK طریقوں پر توجہ دیتا ہے۔ Agent Framework انضمام سے متعلق موجودہ رہنمائی کے لیے دیکھیں [MCP SDK 2.x کی منتقلی کی گائیڈ](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

اسٹینڈ الون کلائنٹ استعمال کرتا ہے `ClientSession` پروٹوکول کی سطح پر پیش رفت اور اِن پٹ کی درخواست کے کال بیکس کا براہِ راست مظاہرہ کرنے کے لیے۔ یہ Agent Framework کے MCP ٹول میں نچلی سطح کا سیشن داخل کرنے سے الگ ہے؛ فریم ورک کے زیرِ انتظام MCP ٹولز کے لیے اعلیٰ سطح کا استعمال کریں `mcp.Client` لائف سائیکل، جس کی وضاحت منتقلی کی گائیڈ میں کی گئی ہے۔

## ایجنٹ/ٹول سے متعلق غلط فہمی

جیسے جیسے مزید ڈویلپر ایجنٹ جیسا رویہ رکھنے والے ٹولز کو آزما رہے ہیں (طویل عرصے تک چلتے ہیں، اور عمل کے دوران اضافی اِن پٹ کی ضرورت پڑ سکتی ہے، وغیرہ)، ایک عام غلط فہمی یہ ہے کہ MCP بنیادی طور پر اس لیے موزوں نہیں کہ اس کے ٹولز کے ابتدائی نمونوں میں سادہ درخواست-جواب کے طریقوں پر توجہ دی گئی تھی۔

MCP ٹولز طویل دورانیے کے ایجنٹ طرز کے کام کی معاونت کر سکتے ہیں، بشرطیکہ میزبان اور سرور متعلقہ پروٹوکول خصوصیات نافذ کریں:

- **اسٹریمنگ اور جزوی نتائج**: عمل کے دوران پیش رفت کی حقیقی وقت میں تازہ کاریاں
- **ایونٹس دوبارہ چلانا**: سرور معاونت یافتہ دوبارہ رابطے کے طریقوں کے لیے ایونٹ اسٹور فراہم کر سکتا ہے؛ اس نمونے کا اسٹور اِن میموری ہے اور پائیدار نہیں۔
- **پائیداری**: پائیدار اسٹوریج کی مدد سے مستقل وسائل کام کے سرور دوبارہ شروع ہونے کے بعد بھی اس کی حالت محفوظ رکھ سکتے ہیں۔
- **متعدد مراحل**: اِن پٹ کی درخواست سے سرور انسانی اِن پٹ طلب کر سکتا ہے۔ ماڈل سے تیار کردہ مواد کے لیے سرور کی جانب سے نئی sampling integrations شروع کرنے کے بجائے براہِ راست کسی فراہم کنندہ کو کال کریں۔

ان خصوصیات کو ملا کر پیچیدہ ایجنٹ اور متعدد ایجنٹوں پر مشتمل ایپلی کیشنز بنائی جا سکتی ہیں، جو سب MCP پروٹوکول پر تعینات ہوں۔

حوالے کے لیے، ہم ایجنٹ کو ایک ایسے "ٹول" کے طور پر بیان کریں گے جو MCP سرور پر دستیاب ہو۔ اس کا مطلب ہے کہ ایک میزبان ایپلی کیشن موجود ہے جو MCP کلائنٹ نافذ کرتی ہے؛ یہ کلائنٹ MCP سرور کے ساتھ سیشن قائم کر کے ایجنٹ کو کال کر سکتی ہے۔

## MCP ٹول کو "ایجنٹ جیسا" کیا بناتا ہے؟

نفاذ میں جانے سے پہلے، آئیے طے کریں کہ طویل عرصے تک چلنے والے ایجنٹس کی معاونت کے لیے کن بنیادی صلاحیتوں کی ضرورت ہے۔

> ہم ایجنٹ کو ایسی ہستی کے طور پر بیان کریں گے جو طویل مدت تک خودمختاری سے کام کر سکتی ہو اور پیچیدہ کام سنبھالنے کی صلاحیت رکھتی ہو، جن کے لیے متعدد تعاملات یا حقیقی وقت کے تاثرات کی بنیاد پر تبدیلیاں درکار ہو سکتی ہیں۔

### 1. اسٹریمنگ اور جزوی نتائج

روایتی درخواست-جواب کے طریقے طویل دورانیے کے کاموں کے لیے موزوں نہیں۔ ایجنٹس کو یہ فراہم کرنا چاہیے:

- پیش رفت کی حقیقی وقت میں تازہ کاریاں
- درمیانی نتائج

**MCP کی معاونت**: وسائل کی تازہ کاری کی اطلاعات جزوی نتائج کی اسٹریمنگ ممکن بناتی ہیں، تاہم JSON-RPC کے یک بہ یک درخواست/جواب کے ماڈل سے ٹکراؤ سے بچنے کے لیے محتاط ڈیزائن درکار ہے۔

| خصوصیت                    | استعمال کا طریقہ                                                                                                                                                                       | MCP کی معاونت                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| پیش رفت کی حقیقی وقت میں تازہ کاریاں | صارف کوڈبیس کی منتقلی کا کام دیتا ہے۔ ایجنٹ پیش رفت کی اسٹریمنگ کرتا ہے: "10% - انحصار کا تجزیہ... 25% - TypeScript فائلوں کی تبدیلی... 50% - امپورٹس کی تازہ کاری..."          | ✅ پیش رفت کی اطلاعات                                                                  |
| جزوی نتائج            | "ایک کتاب تیار کریں" کا کام جزوی نتائج کی اسٹریمنگ کرتا ہے، مثلاً 1) کہانی کے خاکے کے مراحل، 2) ابواب کی فہرست، 3) ہر باب مکمل ہونے پر۔ میزبان کسی بھی مرحلے پر جائزہ لے سکتا ہے، منسوخ کر سکتا ہے یا کام کا رخ بدل سکتا ہے۔ | ✅ اطلاعات کو جزوی نتائج شامل کرنے کے لیے "توسیع" دی جا سکتی ہے؛ PR 383، 776 کی تجاویز دیکھیں |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>شکل 1:</strong> یہ خاکہ دکھاتا ہے کہ طویل دورانیے کے کام کے دوران MCP ایجنٹ کس طرح میزبان ایپلی کیشن کو پیش رفت کی حقیقی وقت میں تازہ کاریاں اور جزوی نتائج بھیجتا ہے، جس سے صارف عمل کی نگرانی حقیقی وقت میں کر سکتا ہے۔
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

### 2. دوبارہ آغاز کی صلاحیت

ایجنٹس کو نیٹ ورک میں تعطل کو خوش اسلوبی سے سنبھالنا چاہیے:

- دوبارہ رابطہ قائم کریں، اگر (کلائنٹ) کا رابطہ منقطع ہو جائے
- وہیں سے جاری رکھیں جہاں کام رکا تھا (پیغام دوبارہ پہنچنے پر)

**MCP کی معاونت**: اگر سرور ایونٹ اسٹور فراہم کرے تو Streamable HTTP محفوظ شدہ ایونٹس دوبارہ چلا سکتا ہے۔ اس ریپوزٹری کا `SimpleEventStore` اِن میموری ہے، اس لیے سرور بند ہونے پر اس کا مواد ضائع ہو جاتا ہے۔ یہاں SDK 2.x کلائنٹ کی مثالیں فعال رابطوں کا احاطہ کرتی ہیں؛ یہ کلائنٹ سیشن آئی ڈیز محفوظ نہیں رکھتیں اور نہ ہی عمل دوبارہ شروع ہونے کے بعد کلائنٹ کو بحال کرتی ہیں۔

| خصوصیت      | استعمال کا طریقہ                                                                                                                                                   | MCP کی معاونت                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| ایونٹس دوبارہ چلانا | کلائنٹ سرور کے چلتے رہنے کے دوران دوبارہ رابطہ قائم کرتا ہے اور محفوظ شدہ ایونٹ آئی ڈی کے بعد کے ایونٹس طلب کرتا ہے۔ | ✅ ایونٹ اسٹور ترتیب دینے پر Streamable HTTP ایونٹس دوبارہ چلا سکتا ہے؛ یہ نمونہ اِن میموری اسٹوریج استعمال کرتا ہے۔ |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>شکل 2:</strong> یہ خاکہ سرور کی جانب سے ایونٹس دوبارہ چلانے کا طریقہ دکھاتا ہے۔ نمونے کا اِن میموری اسٹور سرور دوبارہ شروع ہونے کے بعد برقرار نہیں رہتا، اور اس کا کلائنٹ سیشن کی حالت محفوظ نہیں رکھتا۔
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

### 3. پائیداری

طویل دورانیے کے ایجنٹس کو مستقل حالت درکار ہوتی ہے:

- نتائج سرور دوبارہ شروع ہونے کے بعد بھی محفوظ رہتے ہیں
- حالت کو الگ سے حاصل کیا جا سکتا ہے
- سیشنز کے دوران پیش رفت کی نگرانی

**MCP کی معاونت**: MCP اب ٹول کالز کے لیے Resource link کی واپسی کی قسم کی معاونت کرتا ہے۔ فی الحال ایک ممکنہ طریقہ یہ ہے کہ ایسا ٹول بنایا جائے جو ایک resource تخلیق کرے اور فوراً اس کا resource link واپس کرے۔ ٹول پس منظر میں کام جاری رکھ سکتا ہے اور resource کو تازہ کر سکتا ہے۔ اس کے بعد کلائنٹ، سرور کی فراہم کردہ resource تازہ کاریوں کی بنیاد پر جزوی یا مکمل نتائج حاصل کرنے کے لیے اس resource کی حالت بار بار دیکھنے کا انتخاب کر سکتا ہے (اس بات کے مطابق کہ سرور کون سی resource تازہ کاریاں فراہم کرتا ہے) یا تازہ کاریوں کی اطلاعات کے لیے resource کو سبسکرائب کر سکتا ہے۔

اس طریقے کی ایک حد یہ ہے کہ resources کی حالت بار بار دیکھنے یا تازہ کاریوں کے لیے سبسکرائب کرنے سے وسائل استعمال ہو سکتے ہیں، جس کے پیمانے پر اثرات مرتب ہوتے ہیں۔ کمیونٹی کی ایک تجویز زیرِ غور ہے (جس میں #992) ویب ہُکس یا ٹرگرز شامل کرنے کے امکان کا جائزہ لیا جا رہا ہے، جنہیں سرور کلائنٹ کو اطلاع دینے کے لیے کال کر سکتا ہے/میزبان ایپلی کیشن کو تازہ کاریوں سے آگاہ کرنے کے لیے۔

| خصوصیت    | استعمال کا طریقہ                                                                                                                                        | MCP کی معاونت                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| پائیداری | ڈیٹا کی منتقلی کے کام کے دوران سرور کریش ہو جاتا ہے۔ نتائج اور پیش رفت دوبارہ آغاز کے بعد بھی محفوظ رہتے ہیں؛ کلائنٹ حالت دیکھ سکتا ہے اور مستقل resource سے کام جاری رکھ سکتا ہے۔ | ✅ مستقل اسٹوریج اور حالت کی اطلاعات کے ساتھ Resource links |

فی الحال ایک عام طریقہ یہ ہے کہ ایسا ٹول بنایا جائے جو ایک resource تخلیق کر کے فوراً اس کا resource link واپس کرے۔ ٹول پس منظر میں کام انجام دے سکتا ہے، پیش رفت کی تازہ کاریوں کے طور پر resource کی اطلاعات جاری کر سکتا ہے یا جزوی نتائج شامل کر سکتا ہے، اور حسبِ ضرورت resource میں موجود مواد کو تازہ کر سکتا ہے۔

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>شکل 3:</strong> یہ خاکہ دکھاتا ہے کہ MCP ایجنٹس طویل دورانیے کے کاموں کو سرور کے دوبارہ شروع ہونے کے بعد بھی جاری رکھنے کے لیے مستقل resources اور حالت کی اطلاعات کیسے استعمال کرتے ہیں، تاکہ کلائنٹس ناکامی کے بعد بھی پیش رفت دیکھ سکیں اور نتائج حاصل کر سکیں۔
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

### 4. متعدد مراحل پر مشتمل تعاملات

ایجنٹس کو اکثر عمل کے دوران اضافی اِن پٹ درکار ہوتا ہے:

- انسانی وضاحت یا منظوری
- پیچیدہ فیصلوں کے لیے AI کی معاونت
- پیرامیٹرز میں متحرک تبدیلی

**MCP کی معاونت**: اِن پٹ کی درخواست انسانی اِن پٹ کی معاونت کرتی ہے۔ Agent Framework کی منتقلی کی گائیڈ سرور کی جانب سے شروع کی جانے والی نئی sampling integrations کو فرسودہ قرار دیتی ہے؛ AI سے تیار کردہ مواد درکار ہو تو سرور سے براہِ راست ماڈل فراہم کنندہ کو کال کریں۔

| خصوصیت                 | استعمال کا طریقہ                                                                                                                                     | MCP کی معاونت                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| متعدد مراحل پر مشتمل تعاملات | سفر کی بکنگ کرنے والا ایجنٹ بکنگ مکمل کرنے سے پہلے صارف سے قیمت کی تصدیق طلب کرتا ہے۔ | ✅ انسانی اِن پٹ کے لیے درخواست |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>شکل 4:</strong> یہ خاکہ دکھاتا ہے کہ MCP سرور عمل کے دوران انسانی اِن پٹ کیسے طلب کر سکتا ہے؛ ماڈل کو کال کرنا ایپلی کیشن کے/فراہم کنندہ کی ذمہ داری ہے۔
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

## MCP پر طویل دورانیے کے ایجنٹس کا نفاذ - کوڈ کا جائزہ

یہ نمونہ Streamable HTTP کے ساتھ MCP Python SDK 2.3.0 استعمال کرتا ہے۔ یہ پیش رفت کی اطلاعات اور اِن پٹ کی درخواست کا مظاہرہ کرتا ہے؛ سرور میں ایونٹس دوبارہ چلانے کی وضاحت کے لیے اِن میموری ایونٹ اسٹور بھی شامل ہے۔ تعاملاتی کلائنٹ سیشن آئی ڈیز محفوظ نہیں رکھتا اور عمل دوبارہ شروع ہونے کے بعد بحال نہیں ہوتا۔

خاص طور پر، ہم دو بنیادی ایجنٹ ٹولز والا سرور نافذ کرتے ہیں:

- **سفر کا ایجنٹ** - اِن پٹ کی درخواست کے ذریعے قیمت کی تصدیق سمیت سفر کی بکنگ سروس کی نقل کرتا ہے
- **تحقیق کا ایجنٹ** - تحقیق کے عمل کی نقل کرتا ہے اور بتاتا ہے کہ وہ ذرائع یا ماڈل سے رجوع نہیں کرتا

دونوں ٹولز پیش رفت کی تازہ کاریوں کا مظاہرہ کرتے ہیں۔ سفر کا ٹول اِن پٹ کی درخواست کے ذریعے انسانی تصدیق بھی طلب کرتا ہے۔ تحقیق کا ٹول دانستہ طور پر سرور کی جانب سے شروع کی جانے والی sampling سے گریز کرتا ہے؛ پروڈکشن سرورز کو براہِ راست اپنے ماڈل فراہم کنندہ سے رابطہ کرنا چاہیے۔

### نفاذ کے اہم تصورات

مندرجہ ذیل حصوں میں ہر صلاحیت کے لیے سرور کی جانب سے ایجنٹ کا نفاذ اور کلائنٹ کی جانب سے میزبان کا طریقۂ کار دکھایا گیا ہے:

#### اسٹریمنگ اور پیش رفت کی تازہ کاریاں - کام کی حقیقی وقت میں حالت

اسٹریمنگ کے ذریعے ایجنٹس طویل دورانیے کے کاموں کے دوران پیش رفت کی حقیقی وقت میں تازہ کاریاں فراہم کر سکتے ہیں، جس سے صارفین کو کام کی حالت اور درمیانی نتائج سے باخبر رکھا جاتا ہے۔

**سرور کا نفاذ (ایجنٹ پیش رفت کی اطلاعات بھیجتا ہے):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**کلائنٹ کا نفاذ (میزبان پیش رفت کی تازہ کاریاں وصول کرتا ہے):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### اِن پٹ کی درخواست - صارف سے معلومات طلب کرنا

اِن پٹ کی درخواست کے ذریعے ایجنٹس عمل کے دوران صارف سے معلومات طلب کر سکتے ہیں۔ طویل دورانیے کے کاموں میں تصدیق، وضاحت یا منظوری کے لیے یہ ضروری ہے۔

**سرور کا نفاذ (ایجنٹ تصدیق طلب کرتا ہے):**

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

**کلائنٹ کا نفاذ (میزبان اِن پٹ کی درخواست کا کال بیک فراہم کرتا ہے):**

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

#### ماڈل کو کالز

اس نمونے میں تحقیق کا ٹول پروٹوکول کا مظاہرہ ہے، AI محقق نہیں: یہ پیش رفت کی نقل کرتا ہے اور واضح طور پر بتاتا ہے کہ اس نے ذرائع یا ماڈل سے رجوع نہیں کیا۔ جب سرور کو ماڈل سے تیار کردہ مواد درکار ہو تو اپنے ترتیب دیے گئے فراہم کنندہ کو براہِ راست کال کریں۔ Agent Framework کی موجودہ منتقلی کی گائیڈ سرور کی جانب سے شروع کی جانے والی نئی MCP sampling integrations کو فرسودہ قرار دیتی ہے۔

#### ایونٹ اسٹور کے ساتھ ایونٹس دوبارہ چلانا

سرور ایک `EventStore` کو `MCPServer.streamable_http_app` دیتا ہے تاکہ ٹرانسپورٹ محفوظ شدہ ایونٹس دوبارہ چلا سکے۔ `SimpleEventStore` اِن میموری ہے اور صرف سرور کے عمل کے دورانیے تک برقرار رہتا ہے۔ اس نمونے کے SDK 2.x کلائنٹس سیشن آئی ڈیز محفوظ نہیں رکھتے اور کلائنٹ کا عمل دوبارہ شروع ہونے کے بعد بحال نہیں ہوتے۔

**ایونٹ اسٹور کا نفاذ (سرور سیشن کی حالت برقرار رکھتا ہے):**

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

اگر میزبان ایپلی کیشن مطلوبہ ٹرانسپورٹ حالت محفوظ رکھتی ہو تو وہ دوبارہ رابطہ قائم کر کے ایونٹس دوبارہ چلانے کی درخواست کر سکتی ہے۔ یہ نمونہ دانستہ طور پر کلائنٹ کی جانب سے حالت کو محفوظ رکھنے کا نفاذ نہیں کرتا؛ پروڈکشن ایپلی کیشنز کو پرانے token-file طریقے کی نقل کرنے کے بجائے موجودہ SDK لائف سائیکل اور پائیدار کام کا اسٹور استعمال کرنا چاہیے۔

### کوڈ کی تنظیم

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>شکل 5:</strong> MCP پر مبنی ایجنٹ نظام کا خاکہ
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

**اہم فائلیں:**

- **`server/server.py`** - سفر کی تصدیق، نقلی تحقیق، پیش رفت کی تازہ کاریوں اور اختیاری ایونٹ اسٹوریج والا MCP سرور
- **`client/client.py`** - موجودہ Streamable HTTP، پیش رفت اور اِن پٹ کی درخواست والی APIs استعمال کرنے والا تعاملاتی MCP SDK 2.x کلائنٹ
- **`client/long_running_client.py`** - غیر تعاملاتی پیش رفت-اطلاعات کا مظاہرہ
- **`server/event_store.py`** - اِن میموری اور SQLite ایونٹ اسٹور کے نفاذ

## MCP پر متعدد ایجنٹس کے درمیان مواصلات تک توسیع

میزبان ایپلی کیشن کی ذہانت اور دائرۂ کار بڑھا کر اوپر دیے گئے نفاذ کو متعدد ایجنٹس کے نظاموں تک بڑھایا جا سکتا ہے:

- **ذہین کام کی تقسیم**: میزبان صارف کی پیچیدہ درخواستوں کا تجزیہ کرتا ہے اور انہیں مختلف خصوصی ایجنٹس کے لیے ذیلی کاموں میں تقسیم کرتا ہے
- **متعدد سرورز کے درمیان رابطہ کاری**: میزبان متعدد MCP سرورز سے رابطے برقرار رکھتا ہے، جن میں سے ہر ایک ایجنٹ کی مختلف صلاحیتیں فراہم کرتا ہے
- **کام کی حالت کا انتظام**: میزبان متعدد بیک وقت جاری ایجنٹ کاموں کی پیش رفت پر نظر رکھتا ہے اور انحصارات اور ترتیب کو سنبھالتا ہے
- **ناکامیوں سے نمٹنا اور دوبارہ کوششیں**: میزبان ناکامیوں کا انتظام کرتا ہے، دوبارہ کوشش کی منطق نافذ کرتا ہے، اور ایجنٹ دستیاب نہ ہوں تو کام دوسرے ایجنٹس کو منتقل کرتا ہے
- **نتائج کو یکجا کرنا**: میزبان متعدد ایجنٹس کے نتائج کو ملا کر مربوط حتمی نتائج تیار کرتا ہے

میزبان ایک سادہ کلائنٹ سے ذہین منتظم کی شکل اختیار کرتا ہے، جو اسی MCP پروٹوکول کی بنیاد برقرار رکھتے ہوئے تقسیم شدہ ایجنٹ صلاحیتوں میں رابطہ کاری کرتا ہے۔

## نتیجہ

MCP ٹولز میزبان کی ماڈل فراہم کنندہ سے متعلق ذمہ داریاں سنبھالے بغیر پیش رفت ظاہر کر سکتے ہیں اور صارف سے اِن پٹ طلب کر سکتے ہیں۔ کلائنٹ/اور سرور کی حالت واضح رکھیں، اور جب کسی کام کو عمل دوبارہ شروع ہونے کے بعد بھی برقرار رہنا ہو تو پائیدار اسٹوریج استعمال کریں۔

## آغاز کریں

کیا آپ اپنا agent2agent نظام بنانے کے لیے تیار ہیں؟ ان مراحل پر عمل کریں:

### 1. ڈیمو چلائیں

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**تعاملاتی موڈ میں دستیاب کمانڈز:**

- `travel_agent` - اِن پٹ کی درخواست کے ذریعے قیمت کی تصدیق کے ساتھ سفر بک کریں
- `research_agent` - تحقیق کے عمل کی نقل کریں (ذرائع یا ماڈل سے رجوع نہیں کیا جاتا)
- `list` - تمام دستیاب ٹولز دکھائیں
- `help` - کمانڈز کی تفصیلی مدد دکھائیں
- `quit` - کلائنٹ سے باہر نکلیں

مختصر پیش رفت ڈیمو کسی دوسرے ٹرمینل میں اس کمانڈ کے ساتھ چلائیں:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

سرور بند ہونے پر اِن میموری ایونٹ اسٹور ضائع ہو جاتا ہے۔ عمل دوبارہ شروع ہونے کے بعد یہ نمونہ کلائنٹ کو بحال نہیں کرتا۔

### 2. دریافت کریں اور وسعت دیں

- **مثالیں دیکھیں**: یہ دیکھیں [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **کمیونٹی میں شامل ہوں**: GitHub پر MCP مباحثوں میں حصہ لیں
- **تجربہ کریں**: ایک سادہ ٹول سے آغاز کریں اور پیش رفت کی اطلاعات، اِن پٹ کی درخواست، اور متعدد ایجنٹس کے درمیان رابطہ کاری شامل کریں

یہ اس بات کو ظاہر کرتا ہے کہ MCP کس طرح ٹولز پر مبنی سادگی برقرار رکھتے ہوئے ذہین ایجنٹ کے رویّوں کو ممکن بناتا ہے۔

مجموعی طور پر، MCP پروٹوکول کی وضاحت تیزی سے ارتقا پذیر ہے؛ قارئین کو تازہ ترین اپ ڈیٹس کے لیے سرکاری دستاویزات کی ویب سائٹ دیکھنے کی ترغیب دی جاتی ہے - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->