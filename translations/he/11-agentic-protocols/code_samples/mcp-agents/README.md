# בניית מערכות תקשורת בין סוכנים באמצעות MCP

> דוגמה זו משתמשת ב-MCP Python SDK 2.3.0 כדי להדגים Streamable HTTP, עדכוני התקדמות, בקשת קלט מאדם ומאגר אירועים בזיכרון. היא אינה שומרת הפעלות לקוח בין הפעלות מחדש של התהליך. לא נעשה שימוש בדגימה ביוזמת השרת; יש לחבר ספק מודל ישירות כאשר השרת זקוק לתוכן שנוצר על ידי מודל.

MCP מספק דרך תקנית למארחים להתחבר לכלים ולנתונים. דוגמה זו מתמקדת בדפוסי SDK עדכניים עבור Streamable HTTP, התראות התקדמות ובקשת קלט. להנחיות העדכניות בנושא שילוב עם Agent Framework, עיינו ב[מדריך ההעברה של MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x).

הלקוח העצמאי משתמש ב-`ClientSession` כדי להדגים ישירות קריאות חוזרות של התקדמות ובקשת קלט ברמת הפרוטוקול. הדבר נפרד מהזרקת הפעלה ברמה נמוכה לכלי MCP של Agent Framework; עבור כלי MCP המנוהלים על ידי המסגרת, השתמשו במחזור החיים ברמה הגבוהה של `mcp.Client` המתואר במדריך ההעברה.

## התפיסה המוטעית לגבי סוכנים וכלים

ככל שמפתחים נוספים בוחנים כלים בעלי התנהגות סוכנית (פועלים במשך זמן רב, עשויים לדרוש קלט נוסף במהלך הביצוע וכן הלאה), תפיסה מוטעית נפוצה היא ש-MCP אינו מתאים בעיקר מפני שדוגמאות מוקדמות של פרימיטיב הכלים שלו התמקדו בדפוסי בקשה-תגובה פשוטים.

כלי MCP יכולים לתמוך בהתנהגות סוכנית ממושכת כאשר המארח והשרת מממשים את תכונות הפרוטוקול הרלוונטיות:

- **הזרמה ותוצאות חלקיות**: עדכוני התקדמות בזמן אמת במהלך הביצוע
- **הפעלה חוזרת של אירועים**: שרת יכול לספק מאגר אירועים עבור תהליכי התחברות מחדש נתמכים; המאגר שבדוגמה זו נמצא בזיכרון ואינו עמיד.
- **עמידות**: משאבים מתמידים יכולים לשמור את מצב המשימה בין הפעלות מחדש של השרת כאשר הם מגובים באחסון עמיד.
- **ריבוי תורות**: בקשת קלט מאפשרת לשרת לבקש קלט מאדם. עבור תוכן שנוצר על ידי מודל, יש לקרוא ישירות לספק במקום להתחיל שילובי דגימה חדשים ביוזמת השרת.

ניתן לשלב תכונות אלה כדי לאפשר יישומים סוניים מורכבים ויישומי ריבוי סוכנים, שכולם נפרסים על גבי פרוטוקול MCP.

לצורך ההדגמה, נתייחס לסוכן כאל "כלי" הזמין בשרת MCP. הדבר מרמז על קיומו של יישום מארח שמממש לקוח MCP, יוצר הפעלה מול שרת MCP ויכול לקרוא לסוכן.

## מה הופך כלי MCP ל"סוני"?

לפני שנצלול למימוש, נגדיר אילו יכולות תשתית נדרשות כדי לתמוך בסוכנים שפועלים זמן רב.

> נגדיר סוכן כישות שיכולה לפעול באופן אוטונומי לאורך פרקי זמן ממושכים, וביכולתה לטפל במשימות מורכבות שעשויות לדרוש אינטראקציות מרובות או התאמות על סמך משוב בזמן אמת.

### 1. הזרמה ותוצאות חלקיות

דפוסי בקשה-תגובה מסורתיים אינם מתאימים למשימות ממושכות. סוכנים צריכים לספק:

- עדכוני התקדמות בזמן אמת
- תוצאות ביניים

**תמיכת MCP**: התראות על עדכוני משאבים מאפשרות להזרים תוצאות חלקיות, אם כי הדבר דורש תכנון זהיר כדי למנוע התנגשויות עם מודל הבקשה/תגובה 1:1 של JSON-RPC.

| תכונה                    | תרחיש שימוש                                                                                                                                                                       | תמיכת MCP                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| עדכוני התקדמות בזמן אמת | המשתמש מבקש משימת העברת בסיס קוד. הסוכן מזרים עדכוני התקדמות: "10% - ניתוח התלויות... 25% - המרת קובצי TypeScript... 50% - עדכון הייבואים..."          | ✅ התראות התקדמות                                                                  |
| תוצאות חלקיות            | משימת "יצירת ספר" מזרים תוצאות חלקיות, לדוגמה: 1) מתווה עלילה, 2) רשימת פרקים, 3) כל פרק עם השלמתו. המארח יכול לבדוק, לבטל או לנתב מחדש בכל שלב. | ✅ אפשר "להרחיב" התראות כך שיכללו תוצאות חלקיות; ראו הצעות ב-PR 383, 776 |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>איור 1:</strong> תרשים זה ממחיש כיצד סוכן MCP מזרים עדכוני התקדמות בזמן אמת ותוצאות חלקיות ליישום המארח במהלך משימה ממושכת, וכך מאפשר למשתמש לעקוב אחר הביצוע בזמן אמת.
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

סוכנים צריכים להתמודד עם הפרעות רשת באופן חלק:

- התחברות מחדש לאחר ניתוק (של הלקוח)
- המשך מהמקום שבו הפסיקו (מסירה חוזרת של הודעות)

**תמיכת MCP**: Streamable HTTP יכול להפעיל מחדש אירועים שמורים כאשר השרת מספק מאגר אירועים. ה-`SimpleEventStore` במאגר זה נמצא בזיכרון, ולכן תוכנו אובד כשהשרת נעצר. דוגמאות הלקוח של SDK 2.x כאן מכסות חיבורים פעילים; הן אינן שומרות מזהי הפעלות של לקוח ואינן מחדשות תהליך לקוח לאחר הפעלה מחדש.

| תכונה      | תרחיש שימוש                                                                                                                                                   | תמיכת MCP                                                                |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| הפעלה חוזרת של אירועים | לקוח מתחבר מחדש כשהשרת עדיין פועל ומבקש אירועים לאחר מזהה אירוע שמור. | ✅ Streamable HTTP יכול להפעיל מחדש אירועים כשמוגדר מאגר אירועים; בדוגמה זו נעשה שימוש באחסון בזיכרון. |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>איור 2:</strong> תרשים זה מציג את דפוס ההפעלה החוזרת של אירועים בצד השרת. המאגר שבזיכרון של הדוגמה אינו שורד הפעלה מחדש של השרת, והלקוח שלה אינו שומר את מצב ההפעלה.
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

סוכנים שפועלים זמן רב זקוקים למצב מתמיד:

- התוצאות שורדות הפעלה מחדש של השרת
- ניתן לאחזר את המצב בערוץ נפרד
- מעקב אחר התקדמות בין הפעלות

**תמיכת MCP**: MCP תומך כעת בסוג החזרה של קישור למשאב עבור קריאות לכלים. כיום, דפוס אפשרי הוא לתכנן כלי שיוצר משאב ומחזיר מיד קישור למשאב. הכלי יכול להמשיך לטפל במשימה ברקע ולעדכן את המשאב. בתגובה, הלקוח יכול לבחור לסקור את מצב המשאב הזה כדי לקבל תוצאות חלקיות או מלאות (בהתאם לעדכוני המשאב שהשרת מספק), או להירשם למשאב כדי לקבל התראות על עדכונים.

מגבלה אחת כאן היא שסקירת משאבים או הרשמה לקבלת עדכונים עלולות לצרוך משאבים, עם השלכות בקנה מידה גדול. קיימת הצעה קהילתית פתוחה (כולל #992) הבוחנת את האפשרות לכלול webhooks או טריגרים שהשרת יכול להפעיל כדי להודיע ללקוח/ליישום המארח על עדכונים.

| תכונה    | תרחיש שימוש                                                                                                                                        | תמיכת MCP                                                        |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| עמידות | השרת קורס במהלך משימת העברת נתונים. התוצאות וההתקדמות שורדות את ההפעלה מחדש, והלקוח יכול לבדוק את המצב ולהמשיך מהמשאב המתמיד. | ✅ קישורי משאבים עם אחסון מתמיד והתראות מצב |

כיום, דפוס נפוץ הוא לתכנן כלי שיוצר משאב ומחזיר מיד קישור למשאב. הכלי יכול לטפל במשימה ברקע, להפיק התראות משאבים המשמשות כעדכוני התקדמות או כוללות תוצאות חלקיות, ולעדכן את התוכן במשאב לפי הצורך.

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>איור 3:</strong> תרשים זה מדגים כיצד סוכני MCP משתמשים במשאבים מתמידים ובהתראות מצב כדי להבטיח שמשימות ממושכות ישרדו הפעלה מחדש של השרת, ולאפשר ללקוחות לבדוק את ההתקדמות ולאחזר תוצאות גם לאחר כשלים.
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

### 4. אינטראקציות מרובות תורות

סוכנים זקוקים לעיתים קרובות לקלט נוסף במהלך הביצוע:

- הבהרה או אישור מאדם
- סיוע של AI בהחלטות מורכבות
- התאמת פרמטרים דינמית

**תמיכת MCP**: בקשת קלט תומכת בקבלת קלט מאדם. מדריך ההעברה של Agent Framework מוציא משימוש שילובי דגימה חדשים ביוזמת השרת; כאשר נדרש תוכן שנוצר על ידי AI, יש לקרוא ישירות לספק המודל מהשרת.

| תכונה                 | תרחיש שימוש                                                                                                                                     | תמיכת MCP                                           |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| אינטראקציות מרובות תורות | סוכן הזמנת נסיעות מבקש מהמשתמש לאשר את המחיר לפני השלמת עסקת ההזמנה. | ✅ בקשת קלט מאדם |

<div align="center" style="font-style: italic; font-size: 0.95em; margin-bottom: 0.5em;">
<strong>איור 4:</strong> תרשים זה מתאר כיצד שרת MCP יכול לבקש קלט מאדם במהלך הביצוע; קריאות למודל נותרות באחריות היישום/הספק.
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

## מימוש סוכנים ממושכים ב-MCP - סקירת קוד

דוגמה זו משתמשת ב-MCP Python SDK 2.3.0 עם Streamable HTTP. היא מדגימה התראות התקדמות ובקשת קלט; השרת כולל גם מאגר אירועים בזיכרון להמחשת הפעלה חוזרת של אירועים. הלקוח האינטראקטיבי אינו שומר מזהי הפעלות ואינו מחדש את הפעולה לאחר הפעלה מחדש של התהליך.

באופן ספציפי, אנו מממשים שרת עם שני כלי סוכן עיקריים:

- **סוכן נסיעות** - מדמה שירות להזמנת נסיעות עם אישור מחיר באמצעות בקשת קלט
- **סוכן מחקר** - מדמה תהליך עבודה מחקרי ומדווח שאינו מבצע שאילתות למקורות או למודל

שני הכלים מדגימים עדכוני התקדמות. כלי הנסיעות גם מבקש אישור מאדם באמצעות בקשת קלט. כלי המחקר נמנע במכוון מדגימה ביוזמת השרת; שרתי ייצור צריכים לקרוא ישירות לספק המודל שלהם.

### מושגים מרכזיים במימוש

הסעיפים הבאים מציגים מימוש של סוכן בצד השרת וטיפול של המארח בצד הלקוח עבור כל יכולת:

#### הזרמה ועדכוני התקדמות - מצב משימה בזמן אמת

הזרמה מאפשרת לסוכנים לספק עדכוני התקדמות בזמן אמת במהלך משימות ממושכות, וכך להשאיר את המשתמשים מעודכנים לגבי מצב המשימה ותוצאות הביניים.

**מימוש השרת (הסוכן שולח התראות התקדמות):**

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

#### בקשת קלט - בקשת קלט מהמשתמש

בקשת קלט מאפשרת לסוכנים לבקש קלט מהמשתמש במהלך הביצוע. הדבר חיוני לקבלת אישורים, הבהרות או אישורי פעולה במהלך משימות ממושכות.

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

**מימוש הלקוח (המארח מספק קריאה חוזרת לבקשת קלט):**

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

כלי המחקר בדוגמה זו הוא הדגמת פרוטוקול, ולא חוקר AI: הוא מדמה התקדמות ומדווח במפורש שלא ביצע שאילתות למקורות או למודל. כאשר שרת זקוק לתוכן שנוצר על ידי מודל, יש לקרוא ישירות לספק שהוגדר עבורו. מדריך ההעברה העדכני של Agent Framework מוציא משימוש שילובי דגימה חדשים של MCP ביוזמת השרת.

#### הפעלה חוזרת של אירועים באמצעות מאגר אירועים

השרת מעביר `EventStore` אל `MCPServer.streamable_http_app` כדי שהשינוע יוכל להפעיל מחדש אירועים שמורים. `SimpleEventStore` נמצא בזיכרון וזמין רק במשך חיי תהליך השרת. לקוחות SDK 2.x שבדוגמה זו אינם שומרים מזהי הפעלות ואינם מתחדשים לאחר הפעלה מחדש של תהליך לקוח.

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

יישום המארח יכול להתחבר מחדש ולבקש הפעלה חוזרת כאשר הוא שומר את מצב השינוע הנדרש. דוגמה זו אינה מממשת בכוונה התמדה של מצב בצד הלקוח; יישומי ייצור צריכים להשתמש במחזור החיים העדכני של ה-SDK ובמאגר משימות עמיד, במקום להעתיק דפוס מיושן של קובצי אסימונים.

### ארגון הקוד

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
- **`client/client.py`** - לקוח אינטראקטיבי של MCP SDK 2.x עם ממשקי API עדכניים של Streamable HTTP, התקדמות ובקשת קלט
- **`client/long_running_client.py`** - הדגמה לא אינטראקטיבית של התראות התקדמות
- **`server/event_store.py`** - מימושים של מאגרי אירועים בזיכרון וב-SQLite

## הרחבה לתקשורת בין סוכנים מרובים ב-MCP

ניתן להרחיב את המימוש שלעיל למערכות מרובות סוכנים באמצעות הרחבת היכולות וההיקף של יישום המארח:

- **פירוק משימות חכם**: המארח מנתח בקשות משתמש מורכבות ומפרק אותן לתת-משימות עבור סוכנים מומחים שונים
- **תיאום בין שרתים מרובים**: המארח מתחזק חיבורים למספר שרתי MCP, שכל אחד מהם חושף יכולות סוכן שונות
- **ניהול מצב משימות**: המארח עוקב אחר ההתקדמות של כמה משימות סוכן מקבילות, ומטפל בתלויות וברצף הביצוע
- **עמידות בפני כשלים וניסיונות חוזרים**: המארח מנהל כשלים, מממש לוגיקת ניסיונות חוזרים ומנתב מחדש משימות כאשר סוכנים אינם זמינים
- **סינתזה של תוצאות**: המארח משלב פלטים ממספר סוכנים לתוצאות סופיות קוהרנטיות

המארח מתפתח מלקוח פשוט למתזמר חכם, המתאם יכולות של סוכנים מבוזרים תוך שמירה על אותה תשתית של פרוטוקול MCP.

## מסקנה

כלי MCP יכולים לחשוף התקדמות ולבקש קלט מהמשתמש מבלי לקחת על עצמם את האחריות של המארח לספק המודל. שמרו על מצב הלקוח/השרת מפורש, והשתמשו באחסון עמיד כאשר משימה צריכה לשרוד הפעלות מחדש של התהליך.

## תחילת העבודה

מוכנים לבנות מערכת משלכם לתקשורת בין סוכנים? פעלו לפי השלבים הבאים:

### 1. הרצת ההדגמה

```bash
# Start the server with an in-memory event store
python -m server.server --port 8006

# In another terminal, run the interactive client
python -m client.client --url http://127.0.0.1:8006/mcp
```

**פקודות זמינות במצב אינטראקטיבי:**

- `travel_agent` - הזמנת נסיעה עם אישור מחיר באמצעות בקשת קלט
- `research_agent` - הדמיית תהליך עבודה מחקרי (לא מתבצעות שאילתות למקורות או למודל)
- `list` - הצגת כל הכלים הזמינים
- `help` - הצגת עזרה מפורטת לגבי הפקודות
- `quit` - יציאה מהלקוח

הריצו את הדגמת ההתקדמות הקצרה בחלון מסוף אחר באמצעות:

```bash
python -m client.long_running_client --url http://127.0.0.1:8006/mcp
```

מאגר האירועים שבזיכרון אובד כשהשרת נעצר. הדוגמה אינה מחדשת לקוח לאחר הפעלה מחדש של התהליך.

### 2. עיון והרחבה

- **עיינו בדוגמאות**: בדקו את [mcp-agents](https://github.com/victordibia/ai-tutorials/tree/main/MCP%20Agents)
- **הצטרפו לקהילה**: השתתפו בדיונים על MCP ב-GitHub
- **התנסו**: התחילו מכלי פשוט והוסיפו התראות התקדמות, בקשת קלט ותיאום בין סוכנים מרובים

הדבר מדגים כיצד MCP מאפשר התנהגויות של סוכנים חכמים תוך שמירה על פשטות המבוססת על כלים.

בסך הכול, מפרט פרוטוקול MCP מתפתח במהירות; מומלץ לקוראים לעיין באתר התיעוד הרשמי לקבלת העדכונים העדכניים ביותר - https://modelcontextprotocol.io/introduction

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->