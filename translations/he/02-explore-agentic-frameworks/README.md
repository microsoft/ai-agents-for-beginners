[![סקירה של מסגרות עבודה לסוכני AI](../../../translated_images/he/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(לחצו על התמונה למעלה כדי לצפות בסרטון של השיעור)_

# סקירה של מסגרות עבודה לסוכני AI

מסגרות עבודה לסוכני AI הן פלטפורמות תוכנה שנועדו לפשט את היצירה, הפריסה והניהול של סוכני AI. מסגרות אלה מספקות למפתחים רכיבים, הפשטות וכלים מוכנים מראש, שמייעלים את הפיתוח של מערכות AI מורכבות.

מסגרות אלה עוזרות למפתחים להתמקד בהיבטים הייחודיים של היישומים שלהם באמצעות גישות אחידות לאתגרים נפוצים בפיתוח סוכני AI. הן משפרות את יכולת ההרחבה, הנגישות והיעילות של בניית מערכות AI.

## מבוא 

בשיעור הזה נעסוק בנושאים הבאים:

- מהן מסגרות עבודה לסוכני AI, ומה הן מאפשרות למפתחים להשיג?
- איך צוותים יכולים להשתמש בהן כדי ליצור במהירות אבטיפוס, לבצע איטרציות ולשפר את היכולות של הסוכן?
- מה ההבדלים בין המסגרות והכלים שיצרה Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> לבין <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- האם אפשר לשלב ישירות את הכלים הקיימים שלי בסביבת Azure, או שעליי להשתמש בפתרונות עצמאיים?
- מהו Microsoft Foundry Agent Service, ואיך הוא עוזר לי?
- אילו סוגי סוכנים של Microsoft מתאימים לצרכים שלכם, ואיך מעטפת Microsoft Copilot (בתצוגה מקדימה) משנה את סביבת הריצה?

## מטרות הלמידה

מטרות השיעור הן לעזור לכם להבין:

- תפקידן של מסגרות עבודה לסוכני AI בפיתוח AI.
- איך להשתמש במסגרות עבודה לסוכני AI כדי לבנות סוכנים חכמים.
- יכולות מרכזיות שמאפשרות מסגרות עבודה לסוכני AI.
- ההבדלים בין Microsoft Agent Framework לבין Microsoft Foundry Agent Service.
- איך לבחור סוגי סוכנים של Microsoft בהתאם לזהות הגורם שאחראי על התזמור ועל סביבת הריצה, וכיצד להבחין בין סוג סוכן לבין מעטפת Microsoft Copilot (בתצוגה מקדימה).

## מהן מסגרות עבודה לסוכני AI, ומה הן מאפשרות למפתחים לעשות?

מסגרות AI מסורתיות יכולות לעזור לכם לשלב AI ביישומים שלכם ולשפר אותם בדרכים הבאות:

- **התאמה אישית**: AI יכול לנתח התנהגות והעדפות של משתמשים כדי לספק המלצות, תוכן וחוויות מותאמים אישית.
דוגמה: שירותי סטרימינג כמו Netflix משתמשים ב-AI כדי להציע סרטים ותוכניות על סמך היסטוריית הצפייה, וכך לשפר את מעורבות המשתמשים ואת שביעות רצונם.
- **אוטומציה ויעילות**: AI יכול להפוך משימות חוזרות לאוטומטיות, לייעל תהליכי עבודה ולשפר את היעילות התפעולית.
דוגמה: אפליקציות לשירות לקוחות משתמשות בצ'אטבוטים מבוססי AI כדי לטפל בפניות נפוצות, לקצר את זמני התגובה ולפנות את הנציגים האנושיים לטיפול בבעיות מורכבות יותר.
- **שיפור חוויית המשתמש**: AI יכול לשפר את חוויית המשתמש הכוללת באמצעות תכונות חכמות כמו זיהוי דיבור, עיבוד שפה טבעית וטקסט חזוי.
דוגמה: עוזרים וירטואליים כמו Siri ו-Google Assistant משתמשים ב-AI כדי להבין פקודות קוליות ולהגיב להן, וכך להקל על המשתמשים לתקשר עם המכשירים שלהם.

### כל זה נשמע נהדר, נכון? אז למה אנחנו צריכים מסגרת עבודה לסוכני AI?

מסגרות עבודה לסוכני AI מציעות יותר ממסגרות AI בלבד. הן נועדו לאפשר יצירה של סוכנים חכמים שיכולים לתקשר עם משתמשים, עם סוכנים אחרים ועם הסביבה כדי להשיג מטרות מסוימות. סוכנים אלה יכולים להפגין התנהגות אוטונומית, לקבל החלטות ולהסתגל לתנאים משתנים. נבחן כמה מהיכולות המרכזיות שמאפשרות מסגרות עבודה לסוכני AI:

- **שיתוף פעולה ותיאום בין סוכנים**: מאפשרות ליצור כמה סוכני AI שיכולים לעבוד יחד, לתקשר ולתאם פעולות כדי לפתור משימות מורכבות.
- **אוטומציה וניהול משימות**: מספקות מנגנונים לאוטומציה של תהליכי עבודה מרובי שלבים, להאצלת משימות ולניהול דינמי של משימות בין סוכנים.
- **הבנה והסתגלות להקשר**: מציידות סוכנים ביכולת להבין את ההקשר, להסתגל לסביבות משתנות ולקבל החלטות על סמך מידע בזמן אמת.

לסיכום, סוכנים מאפשרים לכם לעשות יותר, לקחת את האוטומציה לשלב הבא וליצור מערכות חכמות יותר, שיכולות להסתגל לסביבה שלהן וללמוד ממנה.

## איך ליצור במהירות אבטיפוס, לבצע איטרציות ולשפר את היכולות של הסוכן?

התחום הזה מתפתח במהירות, אבל יש כמה דברים המשותפים לרוב מסגרות העבודה לסוכני AI, שיכולים לעזור לכם ליצור אבטיפוס ולבצע איטרציות במהירות: רכיבים מודולריים, כלים שיתופיים ולמידה בזמן אמת. בואו נבחן אותם:

- **השתמשו ברכיבים מודולריים**: ערכות SDK של AI מציעות רכיבים מוכנים מראש, כגון מחברי AI וזיכרון, קריאות לפונקציות באמצעות שפה טבעית או תוספי קוד, תבניות להנחיות ועוד.
- **היעזרו בכלים שיתופיים**: תכננו סוכנים בעלי תפקידים ומשימות מוגדרים, כדי שיוכלו לבדוק ולשפר תהליכי עבודה שיתופיים.
- **למדו בזמן אמת**: הטמיעו לולאות משוב שבהן הסוכנים לומדים מהאינטראקציות ומתאימים את התנהגותם באופן דינמי.

### השתמשו ברכיבים מודולריים

ערכות SDK כמו Microsoft Agent Framework מציעות רכיבים מוכנים מראש, כגון מחברי AI, הגדרות כלים וניהול סוכנים.

**איך צוותים יכולים להשתמש בהם**: צוותים יכולים להרכיב במהירות את הרכיבים האלה כדי ליצור אבטיפוס מתפקד בלי להתחיל מאפס, וכך לאפשר ניסוי ואיטרציה מהירים.

**איך זה עובד בפועל**: אפשר להשתמש במנתח מוכן מראש כדי לחלץ מידע מקלט המשתמש, במודול זיכרון לאחסון ולאחזור נתונים ובמחולל הנחיות לאינטראקציה עם משתמשים — והכול בלי לבנות את הרכיבים האלה מאפס.

**דוגמת קוד**. נבחן דוגמה לשימוש ב-Microsoft Agent Framework יחד עם `FoundryChatClient` כדי לגרום למודל להגיב לקלט המשתמש באמצעות קריאה לכלים:

``` python
# Microsoft Agent Framework Python Example

import asyncio
import os

from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential


# Define a sample tool function to book travel
@tool(approval_mode="never_require")
def book_flight(date: str, location: str) -> str:
    """Book travel given location and date."""
    return f"Travel was booked to {location} on {date}"


async def main():
    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="travel_agent",
        instructions="Help the user book travel. Use the book_flight tool when ready.",
        tools=[book_flight],
    )

    response = await agent.run("I'd like to go to New York on January 1, 2025")
    print(response)
    # Example output: Your flight to New York on January 1, 2025, has been successfully booked. Safe travels! ✈️🗽


if __name__ == "__main__":
    asyncio.run(main())
```

בדוגמה הזאת אפשר לראות איך להשתמש במנתח מוכן מראש כדי לחלץ מידע מרכזי מקלט המשתמש, כגון מוצא, יעד ותאריך של בקשה להזמנת טיסה. הגישה המודולרית הזאת מאפשרת לכם להתמקד בלוגיקה ברמה הגבוהה.

### היעזרו בכלים שיתופיים

מסגרות כמו Microsoft Agent Framework מקלות על יצירת כמה סוכנים שיכולים לעבוד יחד.

**איך צוותים יכולים להשתמש בהם**: צוותים יכולים לתכנן סוכנים בעלי תפקידים ומשימות מוגדרים, כדי שיוכלו לבדוק ולשפר תהליכי עבודה שיתופיים ולייעל את המערכת כולה.

**איך זה עובד בפועל**: אפשר ליצור צוות סוכנים שבו לכל סוכן יש תפקיד ייחודי, כגון אחזור נתונים, ניתוח או קבלת החלטות. הסוכנים יכולים לתקשר ולשתף מידע כדי להשיג מטרה משותפת, למשל לענות על שאלה של משתמש או להשלים משימה.

**דוגמת קוד (Microsoft Agent Framework)**:

```python
# Creating multiple agents that work together using the Microsoft Agent Framework

import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Data Retrieval Agent
agent_retrieve = provider.as_agent(
    name="dataretrieval",
    instructions="Retrieve relevant data using available tools.",
    tools=[retrieve_tool],
)

# Data Analysis Agent
agent_analyze = provider.as_agent(
    name="dataanalysis",
    instructions="Analyze the retrieved data and provide insights.",
    tools=[analyze_tool],
)

# Run agents in sequence on a task
retrieval_result = await agent_retrieve.run("Retrieve sales data for Q4")
analysis_result = await agent_analyze.run(f"Analyze this data: {retrieval_result}")
print(analysis_result)
```

בקוד הקודם אפשר לראות איך ליצור משימה שבה כמה סוכנים עובדים יחד כדי לנתח נתונים. כל סוכן מבצע תפקיד מסוים, והמשימה מתבצעת באמצעות תיאום בין הסוכנים להשגת התוצאה הרצויה. יצירת סוכנים ייעודיים בעלי תפקידים ייחודיים יכולה לשפר את יעילות המשימה ואת הביצועים.

### למדו בזמן אמת

מסגרות מתקדמות מספקות יכולות להבנה ולהסתגלות להקשר בזמן אמת.

**איך צוותים יכולים להשתמש בהן**: צוותים יכולים להטמיע לולאות משוב שבהן הסוכנים לומדים מהאינטראקציות ומתאימים את התנהגותם באופן דינמי, וכך משפרים ומעדנים את יכולותיהם ללא הרף.

**איך זה עובד בפועל**: סוכנים יכולים לנתח משוב משתמשים, נתונים סביבתיים ותוצאות של משימות כדי לעדכן את בסיס הידע שלהם, להתאים אלגוריתמים לקבלת החלטות ולשפר את הביצועים לאורך זמן. תהליך הלמידה האיטרטיבי הזה מאפשר לסוכנים להסתגל לתנאים משתנים ולהעדפות המשתמשים, וכך לשפר את יעילות המערכת כולה.

## מה ההבדלים בין Microsoft Agent Framework לבין Microsoft Foundry Agent Service?

יש דרכים רבות להשוות בין הגישות האלה, אבל נבחן כמה הבדלים מרכזיים בעיצוב, ביכולות ובתרחישי השימוש המיועדים שלהן:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework מספקת ערכות SDK לבניית סוכנים ותהליכי עבודה מרובי סוכנים. `FoundryChatClient` מחבר את היישום שלכם לפריסת מודל בפרויקט Foundry; הוא אינו יוצר או מפרסם סוכן המנוהל על ידי Foundry. הקוד והכלים פועלים בתהליך הקורא, וזהות Azure מספקת גישה ללא מפתח.

**תרחישי שימוש**: בניית סוכני AI המוכנים לייצור, עם שימוש בכלים, תהליכי עבודה מרובי שלבים ותרחישים של שילוב בארגון.

הנה כמה מושגים מרכזיים וחשובים של Microsoft Agent Framework:

- **סוכנים**. `FoundryChatClient` הוא לקוח המודל. קריאה ל- `provider.as_agent()` יוצרת סוכן של Agent Framework ביישום שלכם, שמוגדר עם שם, הוראות וכלים. הסוכן יכול:
  - **לעבד הודעות משתמשים** וליצור תגובות באמצעות פריסת מודל בפרויקט Foundry שלכם.
  - **לקרוא לכלים** באופן אוטומטי על סמך ההקשר של השיחה.
  - **להמשיך שיחה** כאשר היישום שלכם משתמש שוב באותו שרשור.

  הנה קטע קוד שמדגים כיצד ליצור סוכן:

    ```python
    import os
    from agent_framework.foundry import FoundryChatClient
    from azure.identity import AzureCliCredential

    provider = FoundryChatClient(
        project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
        model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
        credential=AzureCliCredential(),
    )
    agent = provider.as_agent(
        name="my_agent",
        instructions="You are a helpful assistant.",
    )

    thread = agent.get_new_thread()
    response = await agent.run("Hello, World!", thread=thread)
    print(response.text)

    follow_up = await agent.run("Can you expand on that?", thread=thread)
    print(follow_up.text)
    ```

- **כלים**. המסגרת תומכת בהגדרת כלים כפונקציות Python שהסוכן יכול להפעיל באופן אוטומטי. הכלים נרשמים בעת יצירת הסוכן:

    ```python
    def get_weather(location: str) -> str:
        """Get the current weather for a location."""
        return f"The weather in {location} is sunny, 72\u00b0F."

    agent = provider.as_agent(
        name="weather_agent",
        instructions="Help users check the weather.",
        tools=[get_weather],
    )
    ```

- **תיאום בין כמה סוכנים**. אפשר ליצור כמה סוכנים בעלי התמחויות שונות ולתאם ביניהם את העבודה:

    ```python
    planner = provider.as_agent(
        name="planner",
        instructions="Break down complex tasks into steps.",
    )

    executor = provider.as_agent(
        name="executor",
        instructions="Execute the planned steps using available tools.",
        tools=[execute_tool],
    )

    plan = await planner.run("Plan a trip to Paris")
    result = await executor.run(f"Execute this plan: {plan}")
    ```

- **שילוב עם זהות Azure**. המסגרת משתמשת ב- `AzureCliCredential` (או ב- `DefaultAzureCredential`) לאימות מאובטח ללא מפתח, וכך מבטלת את הצורך לנהל מפתחות API ישירות.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (לשעבר Azure AI Agent Service) הוא פלטפורמה מנוהלת לבנייה, לפריסה ולהרחבה של סוכנים. הוא תומך בסוכני הנחיה, בסוכני הנחיה מבוססי קול ובסוכנים מתארחים, באמצעות מודלים וכלים נתמכים מ-Microsoft Foundry.

Foundry מספק שירותי זהות, יכולת הרחבה וניטור. סוג הסוכן שתבחרו קובע אם Foundry ינהל את התזמור או יריץ את קוד הסוכן שלכם.

מחברת Python הראשית מריצה את הסוכן בליבת החישוב שלכם ושולחת בקשות אל Responses API של הפרויקט. כדי להריץ את הסוכן ב-Foundry במקום זאת, צרו סוכן הנחיה מנוהל, או פרסו את קוד המסגרת שלכם כסוכן מתארח.

### יצירת סוכן הנחיה מנוהל

בניגוד ל- `provider.as_agent()`, `project.agents.create_version()` שומר הגדרה עם ניהול גרסאות בפרויקט שלכם. הדוגמה הזאת משתמשת בתצורה מתוך [הגדרת הקורס](../00-course-setup/README.md). היא מציגה לעוזר תפריט שתי שאלות באותה שיחה, ולאחר מכן מסירה את השיחה ואת הגרסה שיצרה.

```python
import os
from uuid import uuid4

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import PromptAgentDefinition
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
tenant_id = os.getenv("AZURE_TENANT_ID", "").strip()
credential = AzureCliCredential(tenant_id=tenant_id) if tenant_id else AzureCliCredential()
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    agent = project.agents.create_version(
        agent_name=f"menu-host-{uuid4().hex[:8]}",
        definition=PromptAgentDefinition(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            instructions="Answer questions about today's menu: clam chowder, Cobb salad and chai tea.",
        ),
    )
    try:
        with project.get_openai_client(agent_name=agent.name) as client:
            conversation = client.conversations.create()
            try:
                for question in ("What is today's soup?", "Which drink goes with it?"):
                    reply = client.responses.create(
                        input=question,
                        conversation=conversation.id,
                    )
                    print(reply.output_text)
            finally:
                client.conversations.delete(conversation.id)
    finally:
        project.agents.delete(agent_name=agent.name)
```

### יצירת סוכן הנחיה עם מעטפת Microsoft Copilot (בתצוגה מקדימה)

המעטפת היא סביבת ריצה אופציונלית עבור **סוכן הנחיה חדש**, ולא סוג נוסף של סוכן. הריצו את [דוגמת היצירה וההפעלה של המעטפת](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) מתיקיית הבסיס של המאגר לאחר השלמת [הגדרת הקורס](../00-course-setup/README.md). היא משתמשת בנקודת הקצה של הפרויקט ובפריסת המודל ב- `.env`, יוצרת סוכן הנחיה בשם ייחודי, מפעילה אותו באמצעות לקוח Responses המשויך לסוכן, ולאחר מכן מוחקת את השיחה ואת הסוכן.

הדוגמה מבקשת מהמעטפת ליצור מסלול טיול בדיוני ולקרוא אותו בסביבת העבודה המבודדת שלה. כלי סביבת העבודה המובנים מופעלים כברירת מחדל, אבל הזמינות של מודלים וכלים תלויה באזור הפרויקט ובמדיניות השירות. הפרויקט זקוק לתפקיד **Foundry User**, והמודל חייב לתמוך בהסקה ובקריאה לכלים באזור שתומך במעטפת. תכונות תצוגה מקדימה עשויות להשתנות, ו-Microsoft אינה ממליצה להשתמש בתצוגה המקדימה של מעטפת Foundry בסביבת ייצור. המעטפת דורשת שיחה מפורשת ונקודת קצה המשויכת לסוכן; אל תחליפו אותן בנקודת הקצה של Responses ברמת הפרויקט או ב- `previous_response_id`.

### פריסת סוכן מתארח

סוכן מתארח מריץ את קוד המסגרת שלכם ב-Foundry. בניגוד לדוגמת סוכן ההנחיה שלמעלה, במסלול הזה אורזים ופורסים קוד יישום, ונדרשים לו תפקיד **Foundry Project Manager** של הפרויקט, מודל/תואם ותנאים מוקדמים לסוכן מתארח, כגון Application Insights. פעלו לפי [המדריך המהיר לסוכן מתארח](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) והדוגמה שלו ל- [Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) כדי לבצע תהליך עדכני מקצה לקצה של יצירה, פריסה, הפעלה וניקוי.

הקיים [Lesson 14 LangGraph Responses host](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) מדגים איך קוד של מסגרת יכול לספק את פרוטוקול Responses באופן מקומי; כשלעצמו, הוא אינו פריסה ב-Foundry. עיינו ב- [Lesson 16](../16-deploying-scalable-agents/README.md) לקבלת דפוסי פריסה לסביבת ייצור.

### מושגי יסוד

- **גרסת סוכן**: המודל, ההוראות והכלים המאוחסנים ב-Foundry. הפניה לסוכן לפי שמו מאפשרת לשירות להשתמש בהגדרה הזאת בכל תור בשיחה.
- **שיחה**: ההיסטוריה בצד השירות שמשותפת לשתי הקריאות. שימוש חוזר במזהה שלה מאפשר לעוזר התפריט להבין למה מתייחס הכינוי „זה”.
- **תגובה**: התוצאה של תור אחד, שעשויה לכלול טקסט וקריאות לכלים. קראו את `output_text` כדי לקבל תשובת טקסט.

עיינו ב- [המדריך המהיר לסוכני הנחיה של Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) למידע על מחזור החיים של השירות ולדוגמאות בשפות נוספות.

**תרחישי שימוש**: Microsoft Foundry Agent Service מיועד ליישומים ארגוניים שדורשים פריסה מאובטחת, ניתנת להרחבה וגמישה של סוכני AI.

## מה ההבדל בין הגישות האלה?
 
נראה שיש חפיפה ביניהן, אבל יש כמה הבדלים מרכזיים בעיצוב, ביכולות ובתרחישי השימוש המיועדים שלהן:
 
- **Microsoft Agent Framework (MAF)**: היא ערכת SDK מוכנה לייצור לבניית סוכני AI. היא מספקת API יעיל ליצירת סוכנים עם קריאה לכלים, ניהול שיחות ושילוב עם זהות Azure.
- **Microsoft Foundry Agent Service**: הוא פלטפורמה ושירות פריסה לסוכנים ב-Microsoft Foundry. הוא מציע קישוריות מובנית לשירותים כמו Azure OpenAI, Azure AI Search, Bing Search והרצת קוד.
 
עדיין לא בטוחים באיזה מהם לבחור?

### תרחישי שימוש
 
נבדוק אם נוכל לעזור לכם באמצעות סקירה של כמה תרחישי שימוש נפוצים:
 
> ש: אני בונה יישומי סוכני AI לסביבת ייצור ורוצה להתחיל במהירות
>

>ת: Microsoft Agent Framework היא בחירה מצוינת. היא מספקת API פשוט בסגנון Python באמצעות `FoundryChatClient` שמאפשר להגדיר סוכנים עם כלים והוראות באמצעות כמה שורות קוד בלבד.

>ש: אני זקוק לפריסה ברמה ארגונית עם שילובי Azure כמו Search והרצת קוד
>
> ת: Microsoft Foundry Agent Service היא הבחירה המתאימה ביותר. זהו שירות פלטפורמה שמספק יכולות מובנות לעבודה עם מודלים מרובים, Azure AI Search, Bing Search ו-Azure Functions. הוא מקל על בניית סוכנים ב-Foundry Portal ועל פריסתם בקנה מידה גדול.
 
> ש: אני עדיין מבולבל, פשוט תנו לי אפשרות אחת
>
> ת: התחילו עם Microsoft Agent Framework כדי לבנות את הסוכנים שלכם, ואז השתמשו ב-Microsoft Foundry Agent Service כשתצטרכו לפרוס אותם ולהגדיל את היקף השימוש בהם בסביבת ייצור. הגישה הזאת מאפשרת לכם לבצע איטרציות מהירות בלוגיקה של הסוכן, תוך שמירה על נתיב ברור לפריסה ארגונית.
 
נסכם את ההבדלים העיקריים בטבלה:

| מסגרת עבודה | מיקוד | מושגי ליבה | תרחישי שימוש |
| --- | --- | --- | --- |
| Microsoft Agent Framework | SDK יעיל לסוכנים עם קריאה לכלים | סוכנים, כלים, Azure Identity | בניית סוכני AI, שימוש בכלים, תהליכי עבודה מרובי שלבים |
| Microsoft Foundry Agent Service | מודלים גמישים, אבטחה ארגונית, יצירת קוד, קריאה לכלים | מודולריות, שיתוף פעולה, תזמור תהליכים | פריסה מאובטחת, ניתנת להרחבה וגמישה של סוכני AI |

## סוגי סוכנים של Microsoft במבט מהיר

Microsoft מסווגת סוכנים לפי פלטפורמה, ולכן אותה מילה עשויה לתאר אפשרויות שונות. התחילו בשאלה אחת: **מי אחראי על התזמור ועל סביבת הריצה — Microsoft או אתם?** תזמור פירושו להחליט מה יקרה בהמשך: לקרוא למודל, להשתמש בכלי או להאציל עבודה. סביבת הריצה היא הסביבה שמבצעת את השלבים האלה.

הפרידו את השאלה הזאת מסוגי הסוכנים המבוססים על התנהגות שנלמדו בשיעור 01. עוזר נסיעות מבוסס-מטרה עשוי להשתמש בכמה פלטפורמות שונות של Microsoft. כאן אתם בוחרים איך לבנות ולהפעיל אותו, ולא משנים את המטרה שלו. תחילה החליטו באיזו מידה אתם צריכים להיות אחראים לביצוע של הסוכן, ואז השוו בין אפשרויות הפלטפורמה.

### Microsoft 365 Copilot

אם המשתמשים שלכם עובדים ב-Microsoft 365 Copilot, בחרו בין הרחבת המנוע של Copilot עצמו לבין חיבור סוכן עם מנוע משלו. שתי הגישות יכולות להציב סוכן במקום שבו אנשים עובדים; ההבדל החשוב הוא מי שולט במודלים ובתזמור שלו.

| סוג | מה זה | מי מפעיל אותו | בנו באמצעות |
| --- | --- | --- | --- |
| סוכן הצהרתי | מוסיף את ההוראות, הידע והפעולות שלכם למתזמר ולמודלים של Copilot. יורש את דרישות האבטחה, התאימות וה-AI האחראי של Microsoft 365. | Microsoft מפעילה את המנוע ב-Microsoft 365. אין צורך באירוח נוסף של הסוכן. | Agent Builder או Copilot Studio; Work IQ Dev Tools היא ההמלצה הנוכחית לתרחישים נתמכים של פיתוח מקצועי באמצעות קוד. |
| סוכן עם מנוע מותאם אישית | מאפשר לכם לבחור מודלים, תזמור, ידע ומיומנויות עבור תרחישים מורכבים, אוטונומיים או בין-סוכניים. | המנוע שבחרתם פועל מחוץ לתזמור המובנה של Copilot. פתרונות מותאמים אישית מחייבים אירוח מחוץ ל-Microsoft 365; Copilot Studio מספקת אפשרות מנוהלת. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

אל תבחרו רק לפי היישום שבו הסוכן מופיע. חוויה ב-Teams או ב-Outlook אינה מעידה בהכרח שמדובר בסוכן הצהרתי. אם אתם צריכים מודלים ותזמור משלכם מאחורי החוויה הזאת, שקלו להשתמש בסוכן עם מנוע מותאם אישית. כשמשתמשים במנוע מותאם אישית, אתם גם אחראים לוודא שהפתרון שלכם עומד בדרישות האבטחה, התאימות וה-AI האחראי.

### Microsoft Foundry Agent Service

ב-Azure, Foundry Agent Service מציעה בחירה דומה בין הגדרה לתכנות. בחרו בסוכן מבוסס הנחיה כאשר ההוראות, המודל והכלים מתארים את מה שאתם צריכים. בחרו בסוכן מתארח כאשר היישום שלכם צריך לספק את מסגרת העבודה ואת התזמור.

| סוג | מה זה | מי מפעיל אותו | בחרו בו כאשר |
| --- | --- | --- | --- |
| סוכן מבוסס הנחיה | תצורה עם ניהול גרסאות של מודל, הוראות וכלים, שנקראת באמצעות Responses API. | Foundry מפעילה את התזמור ואת סביבת הריצה. | אתם רוצים את הדרך המהירה ביותר, בלי לפרוס קוד תזמור. |
| סוכן מבוסס הנחיה עם Microsoft Copilot harness (בתצוגה מקדימה) | אותו סוג של סוכן מבוסס הנחיה, עם סביבת ריצה מנוהלת ואופציונלית של harness. | Foundry מפעילה את ה-harness ואת סביבת העבודה המבודדת שלו. | אתם צריכים עבודה נתמכת מרובת שלבים עם קבצים, כלים או מיומנויות, ומקבלים את המגבלות של תצוגה מקדימה. |
| סוכן מבוסס הנחיה עם קול | סוכן קולי בזמן אמת שמחובר דרך Voice Live. | Foundry מנהלת את תזמור הקול. | אתם צריכים אינטראקציות קוליות בלי לארח את תזמור הקול. |
| סוכן מתארח | הקוד ומסגרת העבודה שלכם, כגון Microsoft Agent Framework או LangGraph, שפועלים במכולה. | אתם אחראים ללוגיקת הסוכן; Foundry מספקת את נקודת הקצה, הזהות, ההתרחבות האוטומטית והיכולת לצפות בפעילות. | אתם צריכים מסגרת עבודה, מצב, middleware או תזמור מרובה סוכנים משלכם. זהו נתיב הפריסה לקוד של Agent Framework בקורס. |

קריאה ל-Foundry אינה מחייבת סוכן שמור. קראו ישירות ל-Responses API אם היישום שלכם מספק את המודל, ההוראות והכלים בכל בקשה. הבחינו בין אפשרות זו לבין סוכן מבוסס הנחיה שמור: הגדרת הסוכן נמצאת ביישום שלכם, ולא במשאב סוכן של Foundry עם ניהול גרסאות.

> [!NOTE]
> תהליכי עבודה הצהרתיים של Foundry (בתצוגה מקדימה) הוצאו משימוש ב-1 בדצמבר 2026. השתמשו במקום זאת בתזמור מבוסס קוד עם Microsoft Agent Framework. הוצאה זו משימוש אינה משפיעה על תזמור מבוסס קוד בסוכנים מתארחים. עיינו ב- [הנחיות להעברת תהליכי עבודה](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — סביבת ריצה, לא סוג חדש של סוכן

Harness הוא המנוע שמקיף את המודל ומפעיל את לולאת הסוכן. ה- **Microsoft Copilot harness (בתצוגה מקדימה)** מחליט על הצעד הבא בזמן הריצה, קורא לכלים, מפעיל מיומנויות, עובד עם קבצים בסביבת ארגז חול ומאציל משימות לסוכני משנה. Microsoft מפעילה את הלולאה ואת סביבת ארגז החול; אתם מספקים את הידע, המיומנויות והכלים.

**ב-Foundry (תצוגה מקדימה ציבורית)**, הוכרז ב-28 באוקטובר 2026, וה-harness הוא סביבת ריצה אופציונלית לסוכנים מבוססי הנחיה. המשאב שלכם נשאר סוכן מבוסס הנחיה, ואתם עדיין מפעילים אותו באמצעות Responses API. בחירה בסביבת הריצה הזאת אינה הופכת את הסוכן שלכם לסוכן מתארח.

הוא מוסיף כלים מובנים למערכת קבצים, למעטפת, לאחזור מהאינטרנט ולסוכני משנה, לצד כלי MCP נתמכים ומיומנויות לשימוש חוזר שנארזות כתיקיות עם `SKILL.md`. כל שיחה מקבלת סביבת עבודה נפרדת ומבודדת בארגז חול. קשרו רעיון זה ל- [הנדסת הקשר בשיעור 12](../12-context-engineering/README.md): מיומנויות מספקות לסוכן נהלים לשימוש חוזר והקשר תומך לעבודה שלו.

**ב-Copilot Studio (בתצוגה מקדימה)**, ה-harness הוא חלופה ל-harness הרגיל. תארו את הסוכן בשפה טבעית במקום לכתוב נושאי שיחה מפורשים. מיומנויות מחליפות כלי הנחיה, hooks מחליפים נושאים, ומפרש הקוד מובנה. זיכרון (בתצוגה מקדימה) מוסיף הקשר מאינטראקציות קודמות; עיינו ב- [שיעור 13](../13-agent-memory/README.md) לקבלת מידע על מושגי הזיכרון הבסיסיים. בנייה, בדיקה, הערכה ושימוש בסוכנים האלה עשויים לצרוך Copilot Credits בחיוב לפי שימוש.

בדקו את המגבלות של התצוגה המקדימה לפני הבחירה בה. ב-Foundry, בחרו ב-harness רק בעת יצירת הסוכן; אי אפשר להחליף סוכן קיים, ושימוש במודל משלכם אינו נתמך. גם ב-Copilot Studio בוחרים בעת היצירה, אך התיעוד הנוכחי תומך ביצירת סוכן מבוסס harness מתוך סוכן עם harness רגיל; העברה בכיוון ההפוך אינה נתמכת. אל תניחו שאפשרויות ההעברה בשתי הפלטפורמות זהות. Microsoft אינה ממליצה להשתמש בתצוגה המקדימה של Foundry harness בעומסי עבודה בסביבת ייצור.

### במה כדאי לבחור?

> ש: הסוכן שלי נמצא ב-Teams או ב-Outlook, ואני רוצה ש-Microsoft תפעיל את הכול.
>
> ת: בחרו בסוכן הצהרתי שמשתמש במנוע של Microsoft 365 Copilot.

> ש: אני רוצה את הסוכן המפוקח המהיר ביותר ב-Azure.
>
> ת: התחילו עם סוכן מבוסס הנחיה של Foundry.

> ש: הסוכן שלי מבוסס ההנחיה זקוק לעבודה מרובת שלבים עם קבצים, כלים ומיומנויות, ותצוגה מקדימה מתאימה לי.
>
> ת: שקלו סוכן מבוסס הנחיה עם Microsoft Copilot harness (בתצוגה מקדימה).

> ש: אני צריך מסגרת עבודה, מצב, middleware או תזמור מרובה סוכנים משלי.
>
> ת: בחרו בסוכן מתארח של Foundry.

> ש: אני צריך מודלים ותזמור משלי, אבל המשתמשים פוגשים את הסוכן ב-Microsoft 365 Copilot.
>
> ת: בחרו בסוכן עם מנוע מותאם אישית.

כלל אצבע: **רוצים ש-Microsoft תפעיל את המוח? סוכן הצהרתי או סוכן מבוסס הנחיה. צריכים להיות אחראים למוח? סוכן עם מנוע מותאם אישית או סוכן מתארח.** כאן, „מוח” פירושו תזמור, ולא רק בחירת מודל.

### בדיקת ידע

**1. האם Microsoft Copilot harness הוא סוג חדש של סוכן?**

<details>
<summary>תשובה</summary>

לא. זו בחירה של סביבת ריצה; סוכן מבוסס הנחיה של Foundry נשאר סוכן מבוסס הנחיה.
</details>

**2. איזה סוג של סוכן Foundry פורס קוד של Microsoft Agent Framework?**

<details>
<summary>תשובה</summary>

סוכן מתארח.
</details>

**3. איזה סוג של סוכן Microsoft 365 משתמש במתזמר של Copilot עצמו?**

<details>
<summary>תשובה</summary>

סוכן הצהרתי.
</details>

## האם אפשר לשלב ישירות כלים קיימים מסביבת Azure שלי, או שצריך פתרונות עצמאיים?

התשובה היא כן: אפשר לשלב ישירות כלים קיימים מסביבת Azure שלכם, במיוחד עם Microsoft Foundry Agent Service, שנבנה לעבודה חלקה עם שירותי Azure אחרים. לדוגמה, אפשר לשלב את Bing, את Azure AI Search ואת Azure Functions. יש גם שילוב עמוק עם Microsoft Foundry.

Microsoft Agent Framework משתלבת גם עם שירותי Azure באמצעות `FoundryChatClient` ו-Azure identity, ומאפשרת לכם לקרוא לשירותי Azure ישירות מכלי הסוכן שלכם.

## קוד לדוגמה

עבור מחברת Foundry, השלימו את [הגדרת הקורס ובדיקות הכניסה](../00-course-setup/README.md#verify-your-setup). המחברת הנפרדת של Azure OpenAI קוראת ישירות למודל; הפעלה מוצלחת שלה אינה בודקת גישה לפרויקט Foundry שלכם.

- תרגיל בפורטל: [יצירת סוכן ב-Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [יצירה והפעלה של סוכן מבוסס הנחיה של Foundry עם Copilot harness (בתצוגה מקדימה)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [פריסת סוכן מתארח של Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## יש לכם עוד שאלות על מסגרות עבודה לסוכני AI?

הצטרפו ל- [Discord של Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) כדי לפגוש לומדים אחרים, להשתתף בשעות קבלה ולקבל תשובות לשאלות שלכם על סוכני AI.

## מקורות

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">סקירה כללית של Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">השוואה בין סוכנים הצהרתיים לסוכנים עם מנוע מותאם אישית ב-Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">סקירה כללית של Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">סוכנים מבוססי הנחיה ב-Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">פריסת סוכן מתארח</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">דוגמה לסוכן מתארח של Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">שימוש ב-Microsoft Copilot harness עם סוכנים מבוססי הנחיה (בתצוגה מקדימה)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">הכרזה על Microsoft Copilot harness ב-Foundry (28 באוקטובר 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness ב-Copilot Studio (בתצוגה מקדימה)</a>

## השיעור הקודם

[מבוא לסוכני AI ולתרחישי השימוש בהם](../01-intro-to-ai-agents/README.md)

## השיעור הבא

[הבנת דפוסי תכנון אג'נטיים](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->