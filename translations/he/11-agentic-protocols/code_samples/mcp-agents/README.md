# בניית מערכות תקשורת בין סוכנים באמצעות MCP

> בדוגמה זו נעשה שימוש ב־MCP Python SDK 2.3.0 כדי להדגים Streamable HTTP, עדכוני התקדמות, בקשת קלט מאדם ומאגר אירועים בזיכרון. היא אינה שומרת הפעלות של לקוח בין הפעלות מחדש של התהליך. לא נעשה שימוש בדגימה ביוזמת השרת; חברו ספק מודלים ישירות כשהשרת זקוק לתוכן שנוצר באמצעות מודל.

MCP מספק דרך תקנית למארחים להתחבר לכלים ולנתונים. הדוגמה הזו מתמקדת בתבניות העדכניות של ה־SDK עבור Streamable HTTP, הודעות התקדמות ובקשת קלט. להנחיות העדכניות לשילוב עם Agent Framework, עיינו ב־ [מדריך ההגירה של MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

הלקוח העצמאי משתמש ב־ `ClientSession` כדי להדגים ישירות קריאות חוזרות להתקדמות ולבקשת קלט ברמת הפרוטוקול. הדבר נפרד מהזרקת הפעלה ברמה נמוכה לכלי MCP של Agent Framework; עבור כלי MCP שמנוהלים במסגרת, השתמשו במחזור החיים ברמה הגבוהה של `mcp.Client` המתואר במדריך ההגירה.

## הסוכן/ותפיסה שגויה לגבי כלים

ככל שמפתחים נוספים מתנסים בכלים בעלי התנהגויות סוכנית (פועלים לאורך זמן, עשויים לדרוש קלט נוסף באמצע הביצוע וכן הלאה), תפיסה שגויה נפוצה היא ש־MCP אינו מתאים בעיקר מפני שהדוגמאות המוקדמות לפרימיטיב הכלים שלו התמקדו בדפוסי בקשה-תגובה פשוטים.

כלי MCP יכולים לתמוך בהתנהגות סוכנית ממושכת כאשר המארח והשרת מממשים את תכונות הפרוטוקול הרלוונטיות:

- **הזרמה ותוצאות חלקיות**: עדכוני התקדמות בזמן אמת במהלך הביצוע
- **הפעלה מחדש של אירועים**: שרת יכול לספק מאגר אירועים עבור תהליכי התחברות מחדש נתמכים; המאגר בדוגמה זו נמצא בזיכרון ואינו עמיד.
- **עמידות**: משאבים מתמידים יכולים לשמור את מצב המשימה בין הפעלות מחדש של השרת, כאשר הם מגובים באחסון עמיד.
- **רב־שלביות**: בקשת קלט מאפשרת לשרת לבקש קלט מאדם. עבור תוכן שנוצר באמצעות מודל, יש לפנות ישירות לספק במקום להתחיל שילובי דגימה חדשים ביוזמת השרת.

אפשר להרכיב תכונות אלה כדי לאפשר יישומים סוכניתיים מורכבים ורב־סוכניתיים, כולם נפרסים על גבי פרוטוקול MCP.

לצורך הדיון, נתייחס לסוכן כאל "כלי" הזמין בשרת MCP. מכך משתמע שקיימת אפליקציית מארח שמממשת לקוח MCP, מקימה הפעלה עם שרת MCP ויכולה לקרוא לסוכן.

## מה הופך כלי MCP ל"סוכני"?

לפני שנצלול למימוש, נגדיר אילו יכולות תשתית נדרשות לתמיכה בסוכנים שפועלים לאורך זמן.

> נגדיר סוכן כישות המסוגלת לפעול באופן אוטונומי לאורך פרקי זמן ממושכים, ולטפל במשימות מורכבות שעשויות לדרוש אינטראקציות מרובות או התאמות על סמך משוב בזמן אמת.

### 1. הזרמה ותוצאות חלקיות

דפוסי בקשה-תגובה מסורתיים אינם מתאימים למשימות ארוכות. סוכנים צריכים לספק:

- עדכוני התקדמות בזמן אמת
- תוצאות ביניים

**תמיכת MCP**: הודעות על עדכוני משאבים מאפשרות הזרמה של תוצאות חלקיות, אך הדבר דורש תכנון קפדני כדי למנוע התנגשויות עם מודל הבקשה/תגובה של JSON-RPC ביחס 1:1.

| תכונה                    | תרחיש שימוש                                                                                                                                                                       | תמיכת MCP                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| עדכוני התקדמות בזמן אמת | משתמש מבקש משימת הסבת בסיס קוד. הסוכן מזרים עדכוני התקדמות: "10% - ניתוח תלויות... 25% - המרת קובצי TypeScript... 50% - עדכון ייבואים..."          | ✅ הודעות התקדמות                                                                  |
| תוצאות חלקיות            | משימת "יצירת ספר" מזרים תוצאות חלקיות, למשל: 1) מתווה העלילה, 2) רשימת פרקים, 3) כל פרק עם השלמתו. המארח יכול לבדוק, לבטל או לשנות כיוון בכל שלב. | ✅ ניתן "להרחיב" הודעות כך שיכללו תוצאות חלקיות; ראו הצעות ב־PR 383, 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>איור 1:</strong> תרשים זה ממחיש כיצד סוכן MCP מזרים עדכוני התקדמות בזמן אמת ותוצאות חלקיות לאפליקציית המארח במהלך משימה ארוכה, וכך מאפשר למשתמש לעקוב אחר הביצוע בזמן אמת.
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

### 2. יכולת חידוש

סוכנים חייבים להתמודד בצורה תקינה עם הפרעות ברשת:

- התחברות מחדש לאחר (שהלקוח) התנתק
- המשך מהמקום שבו הפסיקו (מסירה מחדש של הודעות)

**תמיכת MCP**: Streamable HTTP יכול להפעיל מחדש אירועים שמורים כאשר השרת מספק מאגר אירועים. המאגר של מאגר זה `SimpleEventStore` נמצא בזיכרון, ולכן תוכנו אובד כשהשרת נעצר. דוגמאות הלקוח של SDK 2.x כאן מכסות חיבורים פעילים; הן אינן שומרות מזהי הפעלה של לקוח ואינן מחדשות תהליך לקוח לאחר הפעלה מחדש.

| תכונה      | תרחיש שימוש                                                                                                                                                   | תמיכת MCP                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| הפעלה מחדש של אירועים | לקוח מתחבר מחדש בזמן שהשרת עדיין פועל ומבקש אירועים שאחרי מזהה אירוע שמור. | ✅ Streamable HTTP יכול להפעיל מחדש אירועים כאשר מוגדר מאגר אירועים; בדוגמה זו נעשה שימוש באחסון בזיכרון. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>איור 2:</strong> תרשים זה מציג את דפוס הפעלת האירועים מחדש בצד השרת. המאגר שבזיכרון בדוגמה אינו שורד הפעלה מחדש של השרת, והלקוח אינו שומר את מצב ההפעלה.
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

### 3. עמידות

סוכנים שפועלים לאורך זמן זקוקים למצב מתמיד:

- התוצאות נשמרות גם לאחר הפעלה מחדש של השרת
- ניתן לאחזר את המצב מחוץ לערוץ הרגיל
- מעקב אחר ההתקדמות בין הפעלות

**תמיכת MCP**: כעת MCP תומך בסוג החזרה של קישור למשאב עבור קריאות לכלים. כיום אפשר להשתמש בדפוס שבו כלי יוצר משאב ומחזיר מיד קישור אליו. הכלי יכול להמשיך לטפל במשימה ברקע ולעדכן את המשאב. בתגובה, הלקוח יכול לבחור לבדוק את מצב המשאב כדי לקבל תוצאות חלקיות או מלאות (בהתאם לעדכוני המשאב שהשרת מספק) או להירשם לקבלת הודעות על עדכוני המשאב.

מגבלה אחת כאן היא שבדיקת משאבים או הרשמה לקבלת עדכונים עלולות לצרוך משאבים, עם השלכות בקנה מידה גדול. קיימת הצעה קהילתית פתוחה (הכוללת #992) בחינת האפשרות לכלול webhooks או גורמים מפעילים שהשרת יכול לקרוא להם כדי להודיע ללקוח/אפליקציית המארח על עדכונים.

| תכונה    | תרחיש שימוש                                                                                                                                        | תמיכת MCP                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| עמידות | השרת קורס במהלך משימת העברת נתונים. התוצאות וההתקדמות נשמרות לאחר ההפעלה מחדש, והלקוח יכול לבדוק את המצב ולהמשיך מתוך משאב מתמיד. | ✅ קישורים למשאבים עם אחסון מתמיד והודעות מצב |

כיום, דפוס נפוץ הוא לתכנן כלי שיוצר משאב ומחזיר מיד קישור אליו. הכלי יכול לטפל במשימה ברקע, לשלוח הודעות על המשאב המשמשות לעדכוני התקדמות או כוללות תוצאות חלקיות, ולעדכן את תוכן המשאב לפי הצורך.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>איור 3:</strong> תרשים זה מדגים כיצד סוכני MCP משתמשים במשאבים מתמידים ובהודעות מצב כדי לוודא שמשימות ארוכות שורדות הפעלות מחדש של השרת, וכך מאפשרים ללקוחות לבדוק את ההתקדמות ולאחזר תוצאות גם לאחר תקלות.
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

### 4. אינטראקציות רב־שלביות

סוכנים זקוקים לעיתים קרובות לקלט נוסף באמצע הביצוע:

- הבהרה או אישור מאדם
- סיוע של בינה מלאכותית בהחלטות מורכבות
- התאמה דינמית של פרמטרים

**תמיכת MCP**: בקשת קלט תומכת בקבלת קלט מאדם. מדריך ההגירה של Agent Framework מסמן שילובים חדשים של דגימה ביוזמת השרת כהוצאה משימוש; יש לקרוא ישירות לספק המודלים מהשרת כשנדרש תוכן שנוצר באמצעות בינה מלאכותית.

| תכונה                 | תרחיש שימוש                                                                                                                                     | תמיכת MCP                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| אינטראקציות רב־שלביות | סוכן להזמנת נסיעות מבקש מהמשתמש לאשר את המחיר לפני השלמת עסקת ההזמנה. | ✅ בקשת קלט לקבלת קלט מאדם |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>איור 4:</strong> תרשים זה מציג כיצד שרת MCP יכול לבקש קלט מאדם באמצע הביצוע; קריאות למודל נותרות באחריות ספק/האפליקציה.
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

## מימוש סוכנים ארוכי־טווח ב־MCP — סקירת הקוד

בדוגמה זו נעשה שימוש ב־MCP Python SDK 2.3.0 עם Streamable HTTP. היא מדגימה הודעות התקדמות ובקשת קלט; השרת כולל גם מאגר אירועים בזיכרון להמחשת הפעלה מחדש של אירועים. הלקוח האינטראקטיבי אינו שומר מזהי הפעלה ואינו מתחדש לאחר הפעלה מחדש של התהליך.

באופן ספציפי, אנו מממשים שרת עם שני כלי סוכן עיקריים:

- **סוכן נסיעות** - מדמה שירות הזמנת נסיעות עם אישור מחיר באמצעות בקשת קלט
- **סוכן מחקר** - מדמה תהליך מחקר ומדווח שהוא אינו מבצע שאילתות למקורות או למודל

שני הכלים מדגימים עדכוני התקדמות. כלי הנסיעות מבקש גם אישור אנושי באמצעות בקשת קלט. כלי המחקר נמנע בכוונה מדגימה ביוזמת השרת; שרתי ייצור צריכים לקרוא ישירות לספק המודלים שלהם.

### מושגי מימוש מרכזיים

הסעיפים הבאים מציגים מימוש סוכן בצד השרת וטיפול של המארח בצד הלקוח עבור כל יכולת:

#### הזרמה ועדכוני התקדמות — מצב המשימה בזמן אמת

הזרמה מאפשרת לסוכנים לספק עדכוני התקדמות בזמן אמת במהלך משימות ארוכות, וליידע את המשתמשים על מצב המשימה ועל תוצאות ביניים.

**מימוש השרת (הסוכן שולח הודעות התקדמות):**

```python
# From server/server.py - Travel agent sending progress updates
for i, step in enumerate(steps):
    await ctx.report_progress(i * 25, 100, step)
    await anyio.sleep(2)  # Simulate work
```

**מימוש הלקוח (המארח מקבל עדכוני התקדמות):**

```python
async def progress_callback(progress, total, message):
    print(f"{progress}/{total}: {message}")

result = await session.call_tool(
    "long_running_agent",
    progress_callback=progress_callback,
)
```

#### בקשת קלט — בקשת קלט מהמשתמש

בקשת קלט מאפשרת לסוכנים לבקש קלט מהמשתמש באמצע הביצוע. הדבר חיוני לקבלת אישורים, הבהרות או הסכמות במהלך משימות ארוכות.

**מימוש השרת (הסוכן מבקש אישור):**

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

**מימוש הלקוח (המארח מספק פונקציית callback לבקשת קלט):**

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

#### קריאות למודל

כלי המחקר בדוגמה זו הוא הדגמת פרוטוקול, ולא חוקר מבוסס בינה מלאכותית: הוא מדמה התקדמות ומדווח במפורש שלא ביצע שאילתות למקורות או למודל. כאשר שרת זקוק לתוכן שנוצר באמצעות מודל, עליו לקרוא ישירות לספק שהוגדר עבורו. מדריך ההגירה העדכני של Agent Framework מסמן שילובים חדשים של דגימת MCP ביוזמת השרת כהוצאה משימוש.

#### הפעלה מחדש של אירועים באמצעות מאגר אירועים

השרת מעביר `EventStore` אל `MCPServer.streamable_http_app` כדי שהשכבת התעבורה תוכל להפעיל מחדש אירועים שמורים. `SimpleEventStore` נמצא בזיכרון וקיים רק כל עוד תהליך השרת פועל. לקוחות SDK 2.x שבדוגמה זו אינם שומרים מזהי הפעלה ואינם מתחדשים לאחר הפעלה מחדש של תהליך הלקוח.

**מימוש מאגר האירועים (השרת מחזיק את מצב ההפעלה):**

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

אפליקציית המארח יכולה להתחבר מחדש ולבקש הפעלה מחדש כאשר נשמר אצלה מצב התעבורה הנדרש. בדוגמה זו לא ממומש בכוונה שימור מצב בצד הלקוח; אפליקציות ייצור צריכות להשתמש במחזור החיים העדכני של ה־SDK ובמאגר משימות עמיד, ולא להעתיק דפוס מיושן של קובץ אסימון.

### מבנה הקוד

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>איור 5:</strong> ארכיטקטורת מערכת סוכנים מבוססת MCP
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

**קבצים מרכזיים:**

- **`server/server.py`** - שרת MCP עם אישור נסיעות, מחקר מדומה, עדכוני התקדמות ואחסון אירועים אופציונלי
- **`client/client.py`** - לקוח אינטראקטיבי של MCP SDK 2.x עם ממשקי ה־API העדכניים של Streamable HTTP, התקדמות ובקשת קלט
- **`client/long_running_client.py`** - הדגמת הודעות התקדמות שאינה אינטראקטיבית
- **`server/event_store.py`** - מימושים של מאגר אירועים בזיכרון וב־SQLite

## הרחבה לתקשורת רב־סוכנית ב־MCP

ניתן להרחיב את המימוש שלמעלה למערכות רב־סוכנית באמצעות שיפור האינטליגנציה וההיקף של אפליקציית המארח:

- **פירוק מושכל של משימות**: המארח מנתח בקשות משתמש מורכבות ומפרק אותן למשימות משנה עבור סוכנים מתמחים שונים
- **תיאום בין שרתים מרובים**: המארח מתחזק חיבורים למספר שרתי MCP, שכל אחד מהם חושף יכולות סוכן שונות
- **ניהול מצב משימות**: המארח עוקב אחר ההתקדמות של כמה משימות סוכן מקבילות ומטפל בתלויות וברצף הביצוע
- **עמידות וניסיונות חוזרים**: המארח מנהל תקלות, מממש לוגיקת ניסיונות חוזרים ומנתב מחדש משימות כאשר סוכנים אינם זמינים
- **סינתזה של תוצאות**: המארח משלב פלטים מכמה סוכנים לתוצאות סופיות קוהרנטיות

המארח מתפתח מלקוח פשוט למתזמר חכם, המתאם בין יכולות סוכנים מבוזרות תוך שמירה על אותה תשתית של פרוטוקול MCP.

## סיכום

כלי MCP יכולים לחשוף התקדמות ולבקש קלט מהמשתמש בלי ליטול על עצמם את האחריות של המארח/לספק המודלים. יש להגדיר במפורש את מצב השרת, ולהשתמש באחסון עמיד כאשר משימה צריכה לשרוד הפעלה מחדש של תהליך.

## תחילת העבודה

מוכנים לבנות מערכת משלכם לתקשורת בין סוכנים? בצעו את השלבים הבאים:

### 1. הרצת ההדגמה

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**פקודות זמינות במצב אינטראקטיבי:**

- `travel_agent` - הזמנת נסיעות עם אישור מחיר באמצעות בקשת קלט
- `research_agent` - הדמיית תהליך מחקר (לא מתבצעות שאילתות למקורות או למודל)
- `list` - הצגת כל הכלים הזמינים
- `help` - הצגת עזרה מפורטת לפקודות
- `quit` - יציאה מהלקוח

הריצו את הדגמת ההתקדמות הקצרה במסוף אחר באמצעות:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

מאגר האירועים שבזיכרון אובד כשהשרת נעצר. הדוגמה אינה מחדשת לקוח לאחר הפעלה מחדש של תהליך.

### 2. חקירה והרחבה

- **עיינו בדוגמאות**: בדקו את [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **הצטרפו לקהילה**: השתתפו בדיונים על MCP ב־GitHub
- **התנסו**: התחילו בכלי פשוט והוסיפו הודעות התקדמות, בקשת קלט ותיאום רב־סוכני

הדבר מדגים כיצד MCP מאפשר התנהגויות של סוכנים חכמים תוך שמירה על פשטות המבוססת על כלים.

באופן כללי, מפרט פרוטוקול MCP מתפתח במהירות; מומלץ לקוראים לעיין באתר התיעוד הרשמי לקבלת העדכונים האחרונים - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->