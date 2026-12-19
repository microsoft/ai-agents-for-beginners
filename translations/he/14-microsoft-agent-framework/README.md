# היכרות עם Microsoft Agent Framework

![Agent Framework](../../../translated_images/he/lesson-14-thumbnail.90df0065b9d234ee.webp)

### מבוא

בשיעור הזה נעסוק בנושאים הבאים:

- הבנת Microsoft Agent Framework: תכונות מרכזיות וערך  
- היכרות עם המושגים המרכזיים של Microsoft Agent Framework
- תבניות מתקדמות של MAF: תהליכי עבודה, תווכה וזיכרון

## מטרות הלמידה

לאחר השלמת השיעור הזה תדעו כיצד:

- לבנות סוכני AI מוכנים לייצור באמצעות Microsoft Agent Framework
- להחיל את התכונות המרכזיות של Microsoft Agent Framework על תרחישי השימוש הסוכניים שלכם
- להשתמש בתבניות מתקדמות, כולל תהליכי עבודה, תווכה וצפיות

## דוגמאות קוד 

דוגמאות קוד של [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) זמינות במאגר הזה תחת הקבצים `xx-python-agent-framework` ו- `xx-dotnet-agent-framework` .

## הבנת Microsoft Agent Framework

![מבוא ל-Framework](../../../translated_images/he/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) הוא מסגרת העבודה המאוחדת של Microsoft לבניית סוכני AI. הוא מציע גמישות להתמודדות עם מגוון רחב של תרחישי שימוש סוכנית בסביבות ייצור ומחקר, לרבות:

- **תזמור סדרתי של סוכנים** בתרחישים שבהם נדרשים תהליכי עבודה שלב אחר שלב.
- **תזמור מקבילי** בתרחישים שבהם סוכנים צריכים להשלים משימות בו-זמנית.
- **תזמור של צ'אט קבוצתי** בתרחישים שבהם סוכנים יכולים לשתף פעולה במשימה אחת.
- **תזמור העברת משימות** בתרחישים שבהם סוכנים מעבירים את המשימה זה לזה עם השלמת משימות המשנה.
- **תזמור מגנטי** בתרחישים שבהם סוכן מנהל יוצר ומשנה רשימת משימות ומתאם את עבודתם של סוכני המשנה להשלמת המשימה.

כדי לספק סוכני AI בסביבת ייצור, MAF כולל גם תכונות עבור:

- **צפיות** באמצעות OpenTelemetry, כאשר כל פעולה של סוכן ה-AI — כולל הפעלת כלים, שלבי תזמור, זרימות הנמקה וניטור ביצועים דרך לוחות המחוונים של Microsoft Foundry — מתועדת.
- **אבטחה** באירוח סוכנים באופן מקורי ב-Microsoft Foundry, הכולל בקרות אבטחה כגון גישה מבוססת תפקידים, טיפול בנתונים פרטיים ובטיחות תוכן מובנית.
- **עמידות** מכיוון שניתן להשהות ולחדש שרשורים ותהליכי עבודה של סוכנים, וכן להתאושש משגיאות, וכך לאפשר תהליכים ממושכים יותר.
- **בקרה** מכיוון שנתמכים תהליכי עבודה הכוללים אדם בלולאה, שבהם משימות מסומנות ככאלה הדורשות אישור אנושי.

Microsoft Agent Framework מתמקדת גם בתאימות הדדית באמצעות:

- **אי-תלות בענן** - סוכנים יכולים לפעול במכולות, באופן מקומי ובמגוון עננים.
- **אי-תלות בספק** - ניתן ליצור סוכנים באמצעות ה-SDK המועדף עליכם, כולל Azure OpenAI ו-OpenAI
- **שילוב תקנים פתוחים** - סוכנים יכולים להשתמש בפרוטוקולים כגון Agent-to-Agent(A2A) ו-Model Context Protocol (MCP) כדי לגלות סוכנים וכלים אחרים ולהשתמש בהם.
- **תוספים ומחברים** - ניתן להתחבר לשירותי נתונים וזיכרון כגון Microsoft Fabric, SharePoint, Pinecone ו-Qdrant.

בואו נבחן כיצד התכונות האלה מיושמות בכמה מהמושגים המרכזיים של Microsoft Agent Framework.

הריצו את קוד Microsoft Agent Framework שלכם באופן מקומי, פרסו אותו ב-Microsoft Foundry כסוכן מתארח, או חברו אותו לסוכן הנחיה של Foundry. שימוש בסוכן הנחיה פירושו ש-Foundry מפעילה את תזמור הסוכן; פריסת סוכן מתארח פירושה שהקוד שלכם אחראי לתזמור, בעוד Foundry מנהלת את האירוח. עיינו ב- [סוגי סוכני Microsoft במבט חטוף בשיעור 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) כדי להבחין בין בחירת המסגרת לבין הבחירות שלכם לגבי סביבת הריצה והאירוח.

## המושגים המרכזיים של Microsoft Agent Framework

### סוכנים

![Agent Framework](../../../translated_images/he/agent-components.410a06daf87b4fef.webp)

**יצירת סוכנים**

יצירת סוכן מתבצעת באמצעות הגדרת שירות ההסקה (ספק LLM), קבוצת
הוראות שעל סוכן ה-AI לפעול לפיהן, ו- `name`.
התקינו את התלויות של הקורס והגדירו את פרויקט Microsoft Foundry שלכם
באמצעות [מדריך ההגדרה של הקורס](../00-course-setup/README.md) לפני הרצת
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

לנקודת קצה עצמאית של Azure OpenAI, עיינו ב- [דוגמת Azure OpenAI של שיעור 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Agent Framework כולל גם שני לקוחות OpenAI. ההבדל ביניהם הוא ה-
API שבו הם משתמשים:

• **`OpenAIChatClient`**: משתמש ב-Responses API, ה-API החדש יותר שבו הקורס הזה משתמש עבור סוכנים וכלים.

• **`OpenAIChatCompletionClient`**: משתמש ב-Chat Completions API, ה-API הישן יותר של "שליחת הודעות וקבלת הודעה בחזרה", שבו עדיין משתמשות אפליקציות קיימות רבות.

בקורס הזה, שני הלקוחות מתחברים לפריסת מודל ב-Microsoft Foundry. מעבירים להם
את `azure_endpoint` ו- `credential`, באמצעות הערכים של `AZURE_OPENAI_ENDPOINT` ו-
`AZURE_OPENAI_DEPLOYMENT` מתוך [מדריך ההגדרה של הקורס](../00-course-setup/README.md):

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

אם אינכם בטוחים באיזה מהם לבחור, בחרו ב- `OpenAIChatClient`. הערך של `model` הוא
שם הפריסה שלכם ב-Foundry, ולכן הוא פועל לפי
[לוח הזמנים להוצאה משימוש של מודלים ב-Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
ולא של OpenAI.

עבור נקודת קצה תואמת OpenAI מסוג Chat Completions, ציינו את כתובת ה-URL הבסיסית ואת המודל שלה.
דוגמת [MiniMax](https://platform.minimaxi.com/) הזאת דורשת גם `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

לסוכנים מרוחקים המשתמשים בפרוטוקול A2A, עיינו ב- [דוגמת A2A של שיעור 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**הרצת סוכנים**

השתמשו ב- `agent.run()` כדי לקבל תגובה מלאה. כדי לקבל עדכונים עם הגעתם,
בצעו איטרציה על `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

ניתן גם להעביר לכל הרצת סוכן אפשרויות להתאמת פרמטרים כגון `max_tokens` שבהם הסוכן משתמש, `tools` שהסוכן יכול להפעיל, ואפילו את ה- `model` עצמו המשמש את הסוכן.

אפשרות זו שימושית במקרים שבהם נדרשים מודלים או כלים מסוימים להשלמת משימת המשתמש.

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

השתמשו ב- `agent.create_session()` והעבירו את אותה הפעלה לכל הרצה כדי לשמור על
מצב השיחה בין התורות. הרצה ללא הפעלה אינה משתפת הקשר
עם הרצה מאוחרת יותר.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

לאחר מכן ניתן לסדר את ההפעלה ולשמור אותה לשימוש מאוחר יותר:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**תווכה לסוכנים**

סוכנים מקיימים אינטראקציה עם כלים ועם LLMs כדי להשלים את משימות המשתמש. בתרחישים מסוימים, אנחנו רוצים לבצע פעולות או לעקוב אחריהן במהלך האינטראקציות האלה. תווכה לסוכנים מאפשרת לעשות זאת באמצעות:

*תווכה לפונקציות*

תווכה זו מאפשרת לבצע פעולה בין הסוכן לבין פונקציה/שהוא עומד לקרוא לה. למשל, אפשר להשתמש בה כדי לתעד קריאה לפונקציה.

בקוד שלהלן `next` מגדיר אם יש לקרוא לתווכה הבאה או לפונקציה עצמה.

```python
async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[FunctionInvocationContext], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next(context)

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

*תווכה לצ'אט*

תווכה זו מאפשרת לבצע פעולה או לתעד אותה בין הסוכן לבין הבקשות שנשלחות ל-LLM.

היא מכילה מידע חשוב כגון ה- `messages` שנשלחות לשירות ה-AI.

```python
async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[ChatContext], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next(context)

    # Post-processing: Log after AI response
    print("[Chat] AI response received")

```

**זיכרון של סוכנים**

בשיעור [זיכרון סוכנים](../13-agent-memory/README.md), ראיתם מדוע זיכרון חשוב:
הוא מאפשר לסוכן לזכור מה סיפרתם לו, כך שלא תצטרכו לחזור על עצמכם.
Microsoft Agent Framework מספקת שלושה אבני בניין לזיכרון, וכל אחת מהן
נבנית על גבי הקודמת. אין צורך להשתמש בשלושתן בבת אחת. התחילו בהפעלות,
והוסיפו את האחרות כשהסוכן שלכם יזדקק להן.

*זיכרון לטווח קצר באמצעות הפעלות*

אובייקט **הפעלה** מכיל את ההיסטוריה של שיחה אחת. חשבו עליו כעל פנקס שהסוכן
שומר בזמן השיחה. הכרתם הפעלות בסעיף הפעלות סוכן שלמעלה:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

אין צורך בהגדרה נוספת. Agent Framework שומרת עבורכם את ההודעות בהפעלה
באמצעות רכיב מובנה של **ספק היסטוריה** (רכיב שטוען הודעות ושומר אותן)
שנקרא `InMemoryHistoryProvider`. הפנקס הזה נשמר רק כל עוד התוכנית פועלת.

*שמירת שיחה לשימוש מאוחר יותר*

כדי להמשיך שיחה לאחר הפעלה מחדש של האפליקציה, שמרו את ההפעלה וטענו אותה שוב.
`to_dict()` הופך את ההפעלה, כולל ההיסטוריה שלה, לנתונים פשוטים שאפשר לשמור כ-JSON:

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

הסוכן יכול להשיב "ליסבון" משום שההפעלה ששוחזרה עדיין מכילה את ההודעות
הקודמות. בדרך כלל, אפליקציה אמיתית תשמור כל הפעלה בנפרד עבור כל משתמש במסד נתונים, ולא
בקובץ מקומי.

*זיכרון לטווח ארוך באמצעות ספקי הקשר*

לפעמים הסוכן צריך לזכור עובדה בין *שיחות* שונות, כגון המושב המועדף על
נוסע. רכיב **ספק הקשר** מטפל בכך. זוהי מחלקה קטנה עם
שתי פעולות קריאה ש-Agent Framework מפעילה בכל הרצה:

• **`before_run`**: מופעלת לפני קריאת המודל. השתמשו בה כדי להוסיף את מה שהסוכן צריך לזכור, למשל: "הנוסע הזה מעדיף מושב ליד החלון".

• **`after_run`**: מופעלת לאחר שהמודל משיב. השתמשו בה כדי לזהות עובדות חדשות שכדאי לשמור.

הנה ספק פשוט שזוכר סוג אחד של העדפה:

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

כדי להשתמש בו, העבירו את הספק אל `as_agent()` עם אותו `client` שיצרתם ב-
תחילת השיעור:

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

ההרצה השנייה מתחילה בהפעלה חדשה, ולכן אינה יכולה לראות את השיחה הראשונה. עם זאת,
הסוכן עדיין מציע מושב ליד החלון, משום ש- `before_run` הוסיפה את ההעדפה השמורה
להוראות שלו. גם ההפעלות ממשיכות לפעול כרגיל: Agent Framework מוסיפה את ספק ההיסטוריה
המובנה שלה באופן אוטומטי, אלא אם תספקו ספק משלכם.

בדוגמה הזאת ההעדפות נשמרות בזיכרון עבור כל המשתמשים, וזה בסדר לצורכי למידה.
באפליקציה אמיתית, תשמרו אותן במסד נתונים בנפרד לכל משתמש. שירותי זיכרון מוכנים מתחברים
באותו אופן. לדוגמה, החבילה האופציונלית `agent-framework-mem0` החבילה (גרסת קדם-הפצה
נכון למועד כתיבת הדברים) מספקת `Mem0ContextProvider`, ששומר זיכרונות ב-
[Mem0](../13-agent-memory/README.md#mem0).

**צפיות של סוכנים**

צפיות חשובה לבניית מערכות סוכנית אמינות וניתנות לתחזוקה. MAF משתלבת עם OpenTelemetry כדי לספק מעקב ומדדים לשיפור הצפיות.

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

MAF מציעה תהליכי עבודה המורכבים משלבים מוגדרים מראש להשלמת משימה, וכוללים סוכני AI כרכיבים בשלבים האלה.

תהליכי עבודה מורכבים מרכיבים שונים המאפשרים שליטה טובה יותר בזרימת הבקרה. תהליכי העבודה מאפשרים גם **תזמור של כמה סוכנים** ו- **יצירת נקודות ביקורת** לשמירת מצבי תהליך העבודה.

הרכיבים המרכזיים של תהליך עבודה הם:

**מבצעים**

מבצעים מקבלים הודעות קלט, מבצעים את המשימות שהוקצו להם, ולאחר מכן מפיקים הודעת פלט. כך תהליך העבודה מתקדם לעבר השלמת המשימה הכוללת. המבצעים יכולים להיות סוכני AI או לוגיקה מותאמת אישית.

**קשתות**

קשתות משמשות להגדרת זרימת ההודעות בתהליך עבודה. הן יכולות להיות:

*קשתות ישירות* - חיבורים פשוטים של אחד לאחד בין מבצעים:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*קשתות מותנות* - מופעלות לאחר שמתקיים תנאי מסוים. לדוגמה, כאשר אין חדרים פנויים במלונות, מבצע יכול להציע אפשרויות אחרות.

*קשתות מסוג Switch-case* - מנתבות הודעות למבצעים שונים בהתאם לתנאים מוגדרים. לדוגמה, אם ללקוח הנוסע יש גישה בעדיפות, המשימות שלו יטופלו באמצעות תהליך עבודה אחר.

*קשתות פיצול* - שולחות הודעה אחת למספר יעדים.

*קשתות איחוד* - אוספות הודעות ממספר מבצעים שונים ושולחות אותן ליעד אחד.

**אירועים**

כדי לספק צפיות טובה יותר בתהליכי העבודה, MAF מציעה אירועים מובנים עבור ההרצה, כולל:

- `WorkflowStartedEvent`  - תחילת הרצת תהליך עבודה
- `WorkflowOutputEvent` - תהליך העבודה מפיק פלט
- `WorkflowErrorEvent` - תהליך העבודה נתקל בשגיאה
- `ExecutorInvokeEvent`  - מבצע מתחיל בעיבוד
- `ExecutorCompleteEvent`  - מבצע מסיים בעיבוד
- `RequestInfoEvent` - נשלחת בקשה

## תבניות MAF מתקדמות

הסעיפים שלמעלה מכסים את המושגים המרכזיים של Microsoft Agent Framework. כשתבנו סוכנים מורכבים יותר, כדאי לשקול את התבניות המתקדמות הבאות:

- **הרכבת תווכה**: שרשרו כמה מטפלי תווכה (רישום ביומן, אימות, הגבלת קצב) באמצעות תווכה לפונקציות ולצ'אט, לשליטה מדויקת בהתנהגות הסוכן.
- **יצירת נקודות ביקורת בתהליכי עבודה**: השתמשו באירועי תהליך עבודה ובסידור נתונים כדי לשמור תהליכי סוכנים ממושכים ולחדש אותם.
- **בחירת כלים דינמית**: שלבו RAG על תיאורי הכלים עם רישום הכלים של MAF כדי להציג רק כלים רלוונטיים לכל שאילתה.
- **העברת משימות בין סוכנים**: השתמשו בקשתות של תהליכי עבודה ובניתוב מותנה כדי לתזמר העברת משימות בין סוכנים ייעודיים.

## אירוח סוכני LangChain / ו-LangGraph ב-Microsoft Foundry

Microsoft Agent Framework הוא **תואם למסגרות אחרות** — אינך מוגבל לסוכנים שנכתבו באמצעות MAF. אם כבר יש לך סוכן שנבנה באמצעות **LangChain** או **LangGraph**, אפשר להפעיל אותו בתור **סוכן מתארח ב-Microsoft Foundry** כך ש-Foundry תנהל עבורך את סביבת הריצה, ההפעלות, ההתאמה להיקף, הזהות ונקודות הקצה של הפרוטוקולים, בעוד שהלוגיקה של הסוכן שלך נשארת ב-LangGraph.

הדבר נעשה באמצעות חבילת `langchain_azure_ai.agents.hosting` שחושפת גרף LangGraph מקומפל דרך אותם פרוטוקולים שבהם משתמשים סוכנים מתארחים ב-Foundry.

**1. התקנת תוספת האירוח:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

תוספת `hosting` מתקינה את ספריות הפרוטוקול של Foundry: `azure-ai-agentserver-responses` (נקודת הקצה התואמת ל-OpenAI `/responses` נקודת קצה) ו `azure-ai-agentserver-invocations` (נקודת הקצה הגנרית `/invocations` נקודת קצה).

**2. בחירת פרוטוקול אירוח:**

| פרוטוקול | מחלקת מארח | נקודת קצה | מתי להשתמש |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | כשרוצים צ'אט תואם ל-OpenAI, הזרמת נתונים, היסטוריית תגובות ושרשור שיחות — ברירת המחדל המומלצת לסוכנים שיחתיים. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | כשנדרשים מבנה JSON מותאם אישית, נקודת קצה בסגנון webhook או עיבוד שאינו שיחתי. |

מכיוון ש- **Responses API הוא ה-API העיקרי לפיתוח בסגנון סוכנים ב-Foundry**, התחל עם `ResponsesHostServer` עבור רוב הסוכנים.

**3. הגדרת משתני סביבה** (`az login` תחילה, כדי ש- `DefaultAzureCredential` יוכל לבצע אימות):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

כאשר הסוכן יפעל בהמשך כסוכן מתארח ב-Foundry, הפלטפורמה תזריק `FOUNDRY_PROJECT_ENDPOINT` באופן אוטומטי.

**4. חשיפת סוכן LangGraph באמצעות פרוטוקול Responses:**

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

אפשר להריץ אותו באופן מקומי באמצעות `python main.py`, ואז לשלוח בקשת Responses אל `http://localhost:8088/responses`.

**התנהגויות חשובות:**

- **שיחות**: הלקוחות ממשיכים שיחה על ידי העברת `previous_response_id` או `conversation` מזהה. אם הגרף שלך מקומפל עם מנגנון checkpointer של LangGraph, Foundry מקשרת את מצב השיחה לנקודת הביקורת (יש להשתמש במנגנון checkpointer עמיד בסביבת ייצור; `MemorySaver` מתאים לבדיקות מקומיות).
- **אדם בתהליך**: אם הגרף שלך משתמש ב- `interrupt()`, `ResponsesHostServer` LangGraph, הממשק מציג את ההפסקה הממתינה כפריט מסוג Responses `function_call` / `mcp_approval_request` והלקוחות ממשיכים באמצעות פריט תואם מסוג `function_call_output` / `mcp_approval_response`.
- **פריסה ב-Foundry**: הדוגמה המקומית הזו `ResponsesHostServer` אינה כשלעצמה תבנית פריסה ל-Foundry. לפריסה בפועל, פעל לפי המדריך העדכני להתחלה מהירה של סוכן מתארח [מדריך התחלה מהירה לסוכן מתארח](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), בחר במסלול LangChain שלו/במסלול LangGraph, והשתמש בדוגמה המתוחזקת של [סוכן מתארח ב-Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). הפריסה דורשת את התפקיד **מנהל הפרויקט של Foundry** ותנאים מקדימים נוספים לפרויקט; יש לעיין בתבנית לפני הקצאת משאבים.

גרסה מקומית שאפשר להריץ של הדוגמה הזו נמצאת ב- [דוגמאות קוד/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). למדריך המלא לאירוח LangGraph, כולל פרוטוקול Invocations, סכמות בקשות מותאמות אישית ופתרון בעיות, ראו [אירוח סוכני LangGraph כסוכנים מתארחים ב-Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## דוגמאות קוד 

אפשר למצוא דוגמאות קוד עבור Microsoft Agent Framework במאגר הזה, בתיקייה `xx-python-agent-framework` וב `xx-dotnet-agent-framework` קבצים.

## יש לכם שאלות נוספות על Microsoft Agent Framework?

הצטרפו אל [שרת Discord של Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) כדי לפגוש לומדים אחרים, להשתתף בשעות קבלה ולקבל תשובות לשאלות שלכם על סוכני AI.
## השיעור הקודם

[זיכרון לסוכני AI](../13-agent-memory/README.md)

## השיעור הבא

[בניית סוכנים לשליטה במחשב (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->