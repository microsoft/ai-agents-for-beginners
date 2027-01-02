# בחינת Microsoft Agent Framework

![מסגרת הסוכנים](../../../translated_images/he/lesson-14-thumbnail.90df0065b9d234ee.webp)

### מבוא

בשיעור הזה נעסוק בנושאים הבאים:

- הבנת Microsoft Agent Framework: תכונות מרכזיות וערך  
- בחינת המושגים המרכזיים של Microsoft Agent Framework
- תבניות MAF מתקדמות: תהליכי עבודה, תווכה וזיכרון

## מטרות הלמידה

לאחר השלמת השיעור הזה תדעו כיצד:

- לבנות סוכני AI מוכנים לייצור באמצעות Microsoft Agent Framework
- ליישם את התכונות המרכזיות של Microsoft Agent Framework בתרחישי השימוש הסוכניים שלכם
- להשתמש בתבניות מתקדמות, כולל תהליכי עבודה, תווכה ויכולת תצפית

## דוגמאות קוד 

דוגמאות קוד של [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) נמצאות במאגר הזה בקבצים `xx-python-agent-framework` ו-`xx-dotnet-agent-framework`.

## הבנת Microsoft Agent Framework

![מבוא למסגרת](../../../translated_images/he/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) היא מסגרת העבודה המאוחדת של Microsoft לבניית סוכני AI. היא מציעה גמישות להתמודדות עם מגוון רחב של תרחישי שימוש סוכניים הנפוצים בסביבות ייצור ומחקר, ובכלל זה:

- **תזמור סוכנים רציף** בתרחישים שבהם נחוצים תהליכי עבודה שלב אחר שלב.
- **תזמור מקבילי** בתרחישים שבהם סוכנים צריכים להשלים משימות בו-זמנית.
- **תזמור באמצעות צ'אט קבוצתי** בתרחישים שבהם סוכנים יכולים לשתף פעולה במשימה אחת.
- **תזמור העברה** בתרחישים שבהם סוכנים מעבירים את המשימה זה לזה עם השלמת משימות המשנה.
- **תזמור מגנטי** בתרחישים שבהם סוכן מנהל יוצר ומשנה רשימת משימות ומתאם בין סוכני המשנה כדי להשלים את המשימה.

כדי לספק סוכני AI בסביבת ייצור, MAF כוללת גם תכונות עבור:

- **יכולת תצפית** באמצעות OpenTelemetry, שבה כל פעולה של סוכן ה-AI — כולל הפעלת כלים, שלבי תזמור, תהליכי הסקה וניטור ביצועים — מוצגת דרך לוחות המחוונים של Microsoft Foundry.
- **אבטחה** באמצעות אירוח סוכנים באופן מקורי ב-Microsoft Foundry, הכולל בקרות אבטחה כגון גישה מבוססת תפקידים, טיפול בנתונים פרטיים ובטיחות תוכן מובנית.
- **עמידות** מכיוון שניתן להשהות, להמשיך ולשחזר ממצבים של שגיאה שרשורי סוכנים ותהליכי עבודה, וכך לאפשר תהליכים ממושכים יותר.
- **בקרה** באמצעות תמיכה בתהליכי עבודה עם אדם בלולאה, שבהם משימות מסומנות ככאלה שדורשות אישור אנושי.

Microsoft Agent Framework מתמקדת גם ביכולת פעולה הדדית באמצעות:

- **אי-תלות בענן** - סוכנים יכולים לפעול בקונטיינרים, באופן מקומי ובכמה שירותי ענן שונים.
- **אי-תלות בספק** - ניתן ליצור סוכנים באמצעות ה-SDK המועדף עליכם, כולל Azure OpenAI ו-OpenAI
- **שילוב תקנים פתוחים** - סוכנים יכולים להשתמש בפרוטוקולים כגון Agent-to-Agent(A2A) ו-Model Context Protocol (MCP) כדי לגלות סוכנים וכלים אחרים ולהשתמש בהם.
- **תוספים ומחברים** - ניתן ליצור חיבורים לשירותי נתונים וזיכרון כגון Microsoft Fabric, SharePoint, Pinecone ו-Qdrant.

נבחן כיצד מיישמים את התכונות האלה בכמה מהמושגים המרכזיים של Microsoft Agent Framework.

הריצו את קוד Microsoft Agent Framework שלכם באופן מקומי, פרסו אותו ב-Microsoft Foundry כסוכן מתארח או חברו אותו לסוכן הנחיה של Foundry. שימוש בסוכן הנחיה פירושו ש-Foundry מפעילה את התזמור של אותו סוכן; פריסת סוכן מתארח פירושה שהקוד שלכם אחראי לתזמור, בעוד Foundry מנהלת את האירוח. עיינו ב-[סוגי הסוכנים של Microsoft במבט חטוף בשיעור 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) כדי להבחין בין בחירת המסגרת לבין בחירות זמן הריצה והאירוח.

## מושגים מרכזיים של Microsoft Agent Framework

### סוכנים

![מסגרת הסוכנים](../../../translated_images/he/agent-components.410a06daf87b4fef.webp)

**יצירת סוכנים**

יצירת סוכן נעשית באמצעות הגדרת שירות ההסקה (ספק LLM),
קבוצת הוראות שעל סוכן ה-AI לפעול לפיהן, ו-`name` מוקצה.
התקינו את התלויות של הקורס והגדירו את פרויקט Microsoft Foundry שלכם
באמצעות [מדריך הגדרת הקורס](../00-course-setup/README.md) לפני הרצת
הדוגמאות האלה.

```python
import os

from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()

client = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)
agent = client.as_agent(
    name="TripRecommender",
    instructions="Recommend destinations based on the traveler's preferences.",
)
```

לקבלת מידע על נקודת קצה עצמאית של Azure OpenAI, עיינו ב-[דוגמת Azure OpenAI של שיעור 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework כוללת גם שני לקוחות OpenAI. ההבדל ביניהם הוא באיזה
API הם משתמשים:

• **`OpenAIChatClient`**: משתמש ב-Responses API, ה-API החדש יותר שבו הקורס הזה משתמש עבור סוכנים וכלים.

• **`OpenAIChatCompletionClient`**: משתמש ב-Chat Completions API, ה-API הישן יותר של "שליחת הודעות וקבלת הודעה בחזרה", שעדיין משמש אפליקציות קיימות רבות.

בקורס הזה, שני הלקוחות מתחברים לפריסת מודל ב-Microsoft Foundry. מעבירים
להם את `azure_endpoint` ואת `credential`, באמצעות הערכים `AZURE_OPENAI_ENDPOINT` ו-
`AZURE_OPENAI_DEPLOYMENT` שב-[מדריך הגדרת הקורס](../00-course-setup/README.md):

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]
credential = AzureCliCredential()

responses_agent = OpenAIChatClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="WeatherBot", instructions="You are a helpful weather assistant.")
chat_agent = OpenAIChatCompletionClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

אם אינכם בטוחים באיזה מהם לבחור, בחרו ב-`OpenAIChatClient`. הערך `model` הוא
שם הפריסה שלכם ב-Foundry, ולכן הוא פועל לפי
[לוח הזמנים להוצאה משימוש של מודלים ב-Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
ולא לפי לוח הזמנים של OpenAI.

עבור נקודת קצה של Chat Completions שתואמת ל-OpenAI, ציינו את כתובת ה-URL הבסיסית שלה ואת המודל.
דוגמת [MiniMax](https://platform.minimaxi.com/) הזאת דורשת גם את `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

לקבלת מידע על סוכנים מרוחקים המשתמשים בפרוטוקול A2A, עיינו ב-[דוגמת A2A של שיעור 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**הפעלת סוכנים**

השתמשו ב-`agent.run()` כדי לקבל תשובה מלאה. כדי לקבל עדכונים עם הגעתם,
עברו בלולאה על `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

לכל הפעלת סוכן ניתן להגדיר גם אפשרויות להתאמה אישית של פרמטרים, כגון `max_tokens` שבהם משתמש הסוכן, `tools` שהסוכן יכול לקרוא, ואפילו ה-`model` עצמו שמשמש את הסוכן.

הדבר שימושי במקרים שבהם דרושים מודלים או כלים מסוימים כדי להשלים את המשימה של המשתמש.

**כלים**

ניתן להגדיר כלים גם בעת הגדרת הסוכן:

```python
from typing import Annotated

from agent_framework import tool
from pydantic import Field


@tool
def get_attractions(
    location: Annotated[str, Field(description="The city to look up")],
) -> str:
    """Look up attractions in a small example directory."""
    attractions = {"seattle": "Pike Place Market and the Space Needle"}
    return attractions.get(location.strip().lower(), f"No attractions listed for {location}.")


agent_with_tools = client.as_agent(
    instructions="Use the directory to recommend attractions.",
    tools=[get_attractions],
)
```

וגם בעת הפעלת הסוכן:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**הפעלות סוכן**

השתמשו ב-`agent.create_session()` והעבירו את אותה הפעלה לכל הרצה כדי לשמור
את מצב השיחה בין תורות. הרצה ללא הפעלה אינה משתפת הקשר
עם הרצה מאוחרת יותר.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

לאחר מכן תוכלו לסדר את ההפעלה כדי לשמור אותה לשימוש מאוחר יותר:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**תווכה לסוכנים**

סוכנים מקיימים אינטראקציה עם כלים ועם מודלי LLM כדי להשלים את משימות המשתמש. בתרחישים מסוימים, נרצה לבצע פעולות או לעקוב אחריהן במהלך האינטראקציות האלה. תווכה לסוכנים מאפשרת לנו לעשות זאת באמצעות:

*תווכה לפונקציות*

תווכה זו מאפשרת לנו לבצע פעולה בין הסוכן לבין פונקציה או כלי שהוא עומד לקרוא להם. לדוגמה, אפשר להשתמש בה כדי לתעד את הקריאה לפונקציה.

בקוד שלהלן, `next` קובע אם יש לקרוא לתווכה הבאה או לפונקציה עצמה.

```python
from collections.abc import Awaitable, Callable

from agent_framework import FunctionInvocationContext


async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next()

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

*תווכת צ'אט*

תווכה זו מאפשרת לנו לבצע פעולה או לתעד אותה בין הסוכן לבין הבקשות שנשלחות ל-LLM.

היא מכילה מידע חשוב כגון ה-`messages` שנשלחים לשירות ה-AI.

```python
from collections.abc import Awaitable, Callable

from agent_framework import ChatContext


async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next()

    # Post-processing: Log when the AI call ends (a failed response also ends the call)
    if context.stream:
        # The caller reads the stream later, so log when it ends
        context.stream_result_hooks.append(lambda _: print("[Chat] AI call finished"))
    else:
        print("[Chat] AI call finished")

```

**זיכרון סוכנים**

בשיעור [זיכרון סוכנים](../13-agent-memory/README.md), ראיתם מדוע זיכרון חשוב:
הוא מאפשר לסוכן לזכור מה סיפרתם לו, כך שאינכם צריכים לחזור על עצמכם.
Microsoft Agent Framework מספקת שלושה אבני בניין לזיכרון, וכל אחד מהם
מתבסס על הקודם לו. אין צורך להשתמש בשלושתם בבת אחת. התחילו בהפעלות
והוסיפו את האחרים כשהסוכן שלכם זקוק להם.

*זיכרון לטווח קצר עם הפעלות*

**הפעלה** שומרת את ההיסטוריה של שיחה אחת. חשבו עליה כעל פנקס שהסוכן
מחזיק בזמן שאתם משוחחים. כבר הכרתם את ההפעלות בסעיף הפעלות סוכן שלמעלה:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

אין צורך להגדיר דבר נוסף. Agent Framework שומרת עבורכם את ההודעות בהפעלה
באמצעות **ספק היסטוריה** מובנה (רכיב שטוען ושומר הודעות)
בשם `InMemoryHistoryProvider`. הפנקס הזה נשמר רק כל עוד התוכנית שלכם פועלת.

*שמירת שיחה לשימוש מאוחר יותר*

כדי להמשיך שיחה אחרי שהאפליקציה מופעלת מחדש, שמרו את ההפעלה וטענו אותה שוב.
`to_dict()` ממיר את ההפעלה, כולל ההיסטוריה שלה, לנתונים פשוטים שאפשר לשמור כ-JSON:

```python
import json

from agent_framework import AgentSession

# Save the conversation, for example when the user closes the app.
with open("trip_session.json", "w", encoding="utf-8") as file:
    json.dump(session.to_dict(), file)

# Later, load it and carry on where you left off.
with open("trip_session.json", encoding="utf-8") as file:
    restored_session = AgentSession.from_dict(json.load(file))

response = await agent.run("Where am I going again?", session=restored_session)
print(response.text)
```

הסוכן יכול לענות "ליסבון" מכיוון שההפעלה ששוחזרה עדיין מכילה את ההודעות
הקודמות. אפליקציה אמיתית תשמור בדרך כלל הפעלה שמורה נפרדת לכל משתמש במסד נתונים,
ולא בקובץ מקומי.

*זיכרון לטווח ארוך עם ספקי הקשר*

לפעמים סוכן צריך לזכור עובדה גם בין שיחות *שונות*, למשל את המושב המועדף על
נוסע. **ספק הקשר** מטפל בכך. זו מחלקה קטנה עם שתי נקודות הרחבה ש-Agent Framework
קוראת להן בכל הרצה:

• **`before_run`**: מופעלת לפני הקריאה למודל. השתמשו בה כדי להוסיף את מה שהסוכן צריך לזכור, כמו "הנוסע הזה מעדיף מושב ליד החלון".

• **`after_run`**: מופעלת אחרי שהמודל משיב. השתמשו בה כדי לזהות עובדות חדשות שכדאי לשמור.

הנה ספק קטן שזוכר סוג אחד של העדפה:

```python
from agent_framework import ContextProvider


class TravelPreferences(ContextProvider):
    """Remembers seat preferences the traveler mentions."""

    def __init__(self) -> None:
        super().__init__(source_id="travel_preferences")
        self.preferences: set[str] = set()

    async def before_run(self, *, agent, session, context, state) -> None:
        # Tell the model what we already know before it answers.
        if self.preferences:
            context.extend_instructions(
                self.source_id,
                "Traveler preferences: " + ", ".join(sorted(self.preferences)),
            )

    async def after_run(self, *, agent, session, context, state) -> None:
        # Remember a preference if the traveler just mentioned one.
        for message in context.input_messages:
            if "window seat" in message.text.lower():
                self.preferences.add("prefers a window seat")
```

כדי להשתמש בו, העבירו את הספק ל-`as_agent()` יחד עם אותו `client` שיצרתם
בתחילת השיעור:

```python
agent = client.as_agent(
    name="TravelAgent",
    instructions="You are a friendly travel assistant.",
    context_providers=[TravelPreferences()],
)

await agent.run("I always book a window seat.", session=agent.create_session())

# A brand-new session has no shared history, but the provider still remembers.
response = await agent.run("Which seat should I choose?", session=agent.create_session())
print(response.text)
```

ההרצה השנייה מתחילה הפעלה חדשה, ולכן היא אינה יכולה לראות את השיחה הראשונה. הסוכן
עדיין מציע מושב ליד החלון, כי `before_run` הוסיף את ההעדפה השמורה
להוראות שלו. גם ההפעלות ממשיכות לפעול כבעבר: Agent Framework מוסיפה באופן אוטומטי את
ספק ההיסטוריה המובנה שלה, אלא אם תספקו ספק משלכם.

בדוגמה הזאת ההעדפות נשמרות בזיכרון עבור כל המשתמשים, וזה מתאים ללמידה.
באפליקציה אמיתית הייתם שומרים אותן במסד נתונים, בנפרד לכל משתמש. שירותי זיכרון מוכנים
מתחברים באותו אופן. לדוגמה, החבילה האופציונלית `agent-framework-mem0` (שהייתה בגרסת קדם-הפצה
בעת כתיבת הדברים) מספקת את `Mem0ContextProvider`, ששומר זיכרונות ב-
[Mem0](../13-agent-memory/README.md#mem0).

**יכולת תצפית בסוכנים**

יכולת תצפית חשובה לבניית מערכות סוכניות אמינות וניתנות לתחזוקה. MAF משתלבת עם OpenTelemetry כדי לספק מעקב ומדדים לשיפור יכולת התצפית.

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()
with tracer.start_as_current_span("my_custom_span"):
    # do something
    pass
counter = meter.create_counter("my_custom_counter")
counter.add(1, {"key": "value"})
```

### תהליכי עבודה

MAF מציעה תהליכי עבודה המורכבים משלבים מוגדרים מראש להשלמת משימה, וכוללים סוכני AI כרכיבים באותם שלבים.

תהליכי עבודה מורכבים מרכיבים שונים שמאפשרים שליטה טובה יותר בזרימת הבקרה. הם מאפשרים גם **תזמור רב-סוכני** ו**יצירת נקודות ביקורת** לשמירת מצבי תהליך העבודה.

רכיבי הליבה של תהליך עבודה הם:

**מבצעים**

מבצעים מקבלים הודעות קלט, מבצעים את המשימות שהוקצו להם ולאחר מכן מפיקים הודעת פלט. כך תהליך העבודה מתקדם לקראת השלמת המשימה הגדולה יותר. מבצעים יכולים להיות סוכני AI או לוגיקה מותאמת אישית.

**קשתות**

קשתות משמשות להגדרת זרימת ההודעות בתהליך עבודה. הן יכולות להיות:

*קשתות ישירות* - חיבורים פשוטים של אחד-לאחד בין מבצעים:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*קשתות מותנות* - מופעלות לאחר שהתנאי מסוים מתקיים. לדוגמה, כשחדרי המלון אינם זמינים, מבצע יכול להציע אפשרויות אחרות.

*קשתות בחירה* - מנתבות הודעות למבצעים שונים בהתאם לתנאים שהוגדרו. לדוגמה, אם ללקוח נסיעות יש גישת עדיפות, המשימות שלו יטופלו באמצעות תהליך עבודה אחר.

*קשתות הסתעפות* - שולחות הודעה אחת למספר יעדים.

*קשתות התכנסות* - אוספות הודעות ממבצעים שונים ושולחות אותן ליעד אחד.

**אירועים**

בדקו את `event.type` בכל `WorkflowEvent` כדי לראות מה קרה:

- `started` - ביצוע תהליך העבודה מתחיל
- `output` - תהליך העבודה מפיק פלט ב-`event.data`
- `failed` - תהליך העבודה מסתיים בשגיאה
- `executor_invoked` - מבצע מתחיל בעיבוד
- `executor_completed` - מבצע מסיים את העיבוד
- `request_info` - מבצע מבקש קלט. השתמשו ב-`event.request_id` כדי לשלוח את התשובה.

## תבניות MAF מתקדמות

הסעיפים שלמעלה מכסים את המושגים המרכזיים של Microsoft Agent Framework. ככל שתבנו סוכנים מורכבים יותר, כדאי לשקול את התבניות המתקדמות הבאות:

- **הרכבת תווכה**: שרשרו כמה מטפלי תווכה (רישום ביומן, אימות, הגבלת קצב) באמצעות תווכה לפונקציות ולצ'אט, כדי לשלוט בהתנהגות הסוכן ברמת פירוט גבוהה.
- **יצירת נקודות ביקורת בתהליכי עבודה**: השתמשו באירועי תהליך העבודה ובסידור נתונים כדי לשמור תהליכי סוכן ממושכים ולהמשיך אותם.
- **בחירת כלים דינמית**: שלבו RAG על תיאורי כלים עם רישום הכלים של MAF כדי להציג רק כלים רלוונטיים לכל שאילתה.
- **העברה בין סוכנים**: השתמשו בקשתות של תהליך העבודה ובניתוב מותנה כדי לתזמר העברות בין סוכנים מתמחים.

## אירוח סוכני LangChain / LangGraph ב-Microsoft Foundry

Microsoft Agent Framework הוא **תואם למסגרות עבודה** — אינכם מוגבלים לסוכנים שנכתבו באמצעות MAF. אם כבר יש לכם סוכן שנבנה באמצעות **LangChain** או **LangGraph**, תוכלו להריץ אותו בתור **סוכן מתארח של Microsoft Foundry**, כך ש-Foundry תנהל עבורכם את סביבת הריצה, ההפעלות, ההתאמה לעומס, הזהות ונקודות הקצה של הפרוטוקול, בעוד שהלוגיקה של הסוכן נשארת ב-LangGraph.

עושים זאת באמצעות החבילה `langchain_azure_ai.agents.hosting`, שחושפת גרף LangGraph שעבר הידור דרך אותם פרוטוקולים שבהם משתמשים סוכנים מתארחים של Foundry.

**1. התקינו את תוספת האירוח:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

תוספת `hosting` מתקינה את ספריות הפרוטוקול של Foundry: ‏`azure-ai-agentserver-responses` (נקודת הקצה `/responses` התואמת ל-OpenAI) ו-`azure-ai-agentserver-invocations` (נקודת הקצה הגנרית `/invocations`).

**2. בחרו פרוטוקול אירוח:**

| פרוטוקול | מחלקת מארח | נקודת קצה | מתי להשתמש |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | כשנדרשים לכם צ'אט תואם ל-OpenAI, הזרמת נתונים, היסטוריית תגובות ושרשור שיחות — ברירת המחדל המומלצת לסוכני שיחה. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | כשנדרשים לכם מבנה JSON מותאם אישית, נקודת קצה בסגנון webhook או עיבוד שאינו שיחתי. |

מכיוון ש-**Responses API הוא ה-API העיקרי לפיתוח בסגנון סוכנים ב-Foundry**, התחילו עם `ResponsesHostServer` עבור רוב הסוכנים.

**3. הגדירו משתני סביבה** (`az login` תחילה, כדי ש-`DefaultAzureCredential` יוכל לבצע אימות):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

כשהסוכן יפעל בהמשך כסוכן מתארח ב-Foundry, הפלטפורמה תזריק את `FOUNDRY_PROJECT_ENDPOINT` באופן אוטומטי.

**4. חשפו סוכן LangGraph באמצעות פרוטוקול Responses:**

```python
import os

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain_azure_ai.agents.hosting import ResponsesHostServer

_AZURE_AI_SCOPE = "https://ai.azure.com/.default"


def build_chat_model() -> ChatOpenAI:
    project_endpoint = os.environ["FOUNDRY_PROJECT_ENDPOINT"].rstrip("/")
    deployment = os.environ.get("FOUNDRY_MODEL_NAME", "gpt-5-mini")
    credential = DefaultAzureCredential()
    project = AIProjectClient(endpoint=project_endpoint, credential=credential)
    openai_client = project.get_openai_client()
    token_provider = get_bearer_token_provider(credential, _AZURE_AI_SCOPE)

    # ChatOpenAI here targets the Foundry project's OpenAI-compatible (Responses) endpoint.
    return ChatOpenAI(
        model=deployment,
        base_url=str(openai_client.base_url),
        api_key=token_provider,
    )


def main() -> None:
    graph = create_agent(build_chat_model(), tools=[])
    port = int(os.environ.get("PORT", "8088"))
    ResponsesHostServer(graph).run(port=port)


if __name__ == "__main__":
    main()
```

הריצו אותו באופן מקומי באמצעות `python main.py`, ולאחר מכן שלחו בקשת Responses אל `http://localhost:8088/responses`.

**התנהגויות מרכזיות:**

- **שיחות**: לקוחות ממשיכים שיחה באמצעות העברת `previous_response_id` או מזהה `conversation`. אם הגרף שלכם עבר הידור עם checkpointer של LangGraph, Foundry מקשרת את מצב השיחה לנקודת הביקורת (השתמשו ב-checkpointer עמיד בסביבת ייצור; `MemorySaver` מתאים לבדיקות מקומיות).
- **אדם בתהליך**: אם הגרף שלכם משתמש ב-`interrupt()` של LangGraph, ‏`ResponsesHostServer` מציג את ההפרעה הממתינה כפריט `function_call` / `mcp_approval_request` של Responses, והלקוחות ממשיכים עם `function_call_output` / `mcp_approval_response` תואם.
- **פריסה ב-Foundry**: דוגמת `ResponsesHostServer` המקומית הזו אינה, כשלעצמה, תבנית פריסה של Foundry. לפריסה בפועל, עקבו אחר [המדריך המהיר העדכני לסוכנים מתארחים](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), בחרו בנתיב LangChain/LangGraph והשתמשו ב-[דוגמת הסוכן המתארח של Foundry המתוחזקת](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). הפריסה דורשת את תפקיד **מנהל הפרויקט של Foundry** וכן דרישות מקדימות נוספות של הפרויקט; עיינו בתבנית לפני הקצאת המשאבים.

גרסה מקומית שניתן להריץ של הדוגמה הזו נמצאת בקובץ [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). להדרכה המלאה על אירוח LangGraph, כולל פרוטוקול Invocations, סכמות בקשה מותאמות אישית ופתרון בעיות, ראו [אירוח סוכני LangGraph כסוכנים מתארחים של Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## דוגמאות קוד 

דוגמאות קוד עבור Microsoft Agent Framework נמצאות במאגר הזה בקובצי `xx-python-agent-framework` ו-`xx-dotnet-agent-framework`.

## יש לכם שאלות נוספות על Microsoft Agent Framework?

הצטרפו ל-[Discord של Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) כדי לפגוש לומדים אחרים, להשתתף בשעות קבלה ולקבל תשובות לשאלות שלכם על סוכני AI.
## השיעור הקודם

[זיכרון עבור סוכני AI](../13-agent-memory/README.md)

## השיעור הבא

[בניית סוכנים לשימוש במחשב (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->