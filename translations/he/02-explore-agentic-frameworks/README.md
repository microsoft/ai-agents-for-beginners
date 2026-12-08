[![בחינת מסגרות עבודה לסוכני AI](../../../translated_images/he/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(לחצו על התמונה למעלה כדי לצפות בסרטון של השיעור)_

# בחינת מסגרות עבודה לסוכני AI

מסגרות עבודה לסוכני AI הן פלטפורמות תוכנה שנועדו לפשט את היצירה, הפריסה והניהול של סוכני AI. מסגרות אלה מספקות למפתחים רכיבים, הפשטות וכלים מוכנים מראש, שמייעלים את הפיתוח של מערכות AI מורכבות.

מסגרות אלה עוזרות למפתחים להתמקד בהיבטים הייחודיים של היישומים שלהם, באמצעות גישות תקניות לאתגרים נפוצים בפיתוח סוכני AI. הן משפרות את יכולת ההרחבה, הנגישות והיעילות של בניית מערכות AI.

## מבוא 

השיעור הזה יעסוק בנושאים הבאים:

- מהן מסגרות עבודה לסוכני AI ומה הן מאפשרות למפתחים להשיג?
- כיצד צוותים יכולים להשתמש בהן כדי ליצור במהירות אבטיפוס, לבצע איטרציות ולשפר את היכולות של הסוכן שלהם?
- מהם ההבדלים בין המסגרות והכלים שיצרה Microsoft (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> ו-<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- האם אפשר לשלב ישירות כלים קיימים מהמערכת האקולוגית של Azure, או שצריך פתרונות עצמאיים?
- מהו Microsoft Foundry Agent Service וכיצד הוא עוזר לי?
- אילו סוגי סוכנים של Microsoft מתאימים לצרכים שלכם, וכיצד רתמת Microsoft Copilot (גרסת תצוגה מקדימה) משנה את סביבת זמן הריצה?

## מטרות למידה

מטרות השיעור הן לעזור לכם להבין:

- מה תפקידן של מסגרות עבודה לסוכני AI בפיתוח AI.
- כיצד לנצל מסגרות עבודה לסוכני AI כדי לבנות סוכנים חכמים.
- אילו יכולות מרכזיות מתאפשרות בזכות מסגרות עבודה לסוכני AI.
- מהם ההבדלים בין Microsoft Agent Framework לבין Microsoft Foundry Agent Service.
- כיצד לבחור סוגי סוכנים של Microsoft לפי הגורם שאחראי על התזמור ועל סביבת זמן הריצה, ולהבחין בין סוג סוכן לבין רתמת Microsoft Copilot (גרסת תצוגה מקדימה).

## מהן מסגרות עבודה לסוכני AI ומה הן מאפשרות למפתחים לעשות?

מסגרות AI מסורתיות יכולות לעזור לכם לשלב AI ביישומים שלכם ולשפר אותם בדרכים הבאות:

- **התאמה אישית**: AI יכול לנתח התנהגות והעדפות של משתמשים כדי לספק המלצות, תוכן וחוויות מותאמים אישית.
דוגמה: שירותי סטרימינג כמו Netflix משתמשים ב-AI כדי להציע סרטים ותוכניות על סמך היסטוריית הצפייה, וכך לשפר את מעורבות המשתמשים ואת שביעות רצונם.
- **אוטומציה ויעילות**: AI יכול להפוך משימות חוזרות לאוטומטיות, לייעל תהליכי עבודה ולשפר את היעילות התפעולית.
דוגמה: אפליקציות לשירות לקוחות משתמשות בצ'אטבוטים מבוססי AI כדי לטפל בפניות נפוצות, לקצר את זמני התגובה ולפנות נציגים אנושיים לטיפול בבעיות מורכבות יותר.
- **שיפור חוויית המשתמש**: AI יכול לשפר את חוויית המשתמש הכוללת באמצעות תכונות חכמות, כגון זיהוי קול, עיבוד שפה טבעית והשלמת טקסט חזויה.
דוגמה: עוזרים וירטואליים כמו Siri ו-Google Assistant משתמשים ב-AI כדי להבין פקודות קוליות ולהגיב להן, וכך מקלים על המשתמשים לתקשר עם המכשירים שלהם.

### נשמע מצוין, נכון? אז למה אנחנו צריכים מסגרת עבודה לסוכני AI?

מסגרות עבודה לסוכני AI מציעות יותר ממסגרות AI בלבד. הן נועדו לאפשר יצירה של סוכנים חכמים שיכולים לתקשר עם משתמשים, עם סוכנים אחרים ועם הסביבה כדי להשיג מטרות ספציפיות. סוכנים אלה יכולים להפגין התנהגות אוטונומית, לקבל החלטות ולהסתגל לתנאים משתנים. בואו נבחן כמה מהיכולות המרכזיות שמתאפשרות בזכות מסגרות עבודה לסוכני AI:

- **שיתוף פעולה ותיאום בין סוכנים**: מאפשרים ליצור סוכני AI רבים שיכולים לעבוד יחד, לתקשר ולתאם את פעולותיהם כדי לפתור משימות מורכבות.
- **אוטומציה וניהול משימות**: מספקים מנגנונים לאוטומציה של תהליכי עבודה מרובי שלבים, להאצלת משימות ולניהול דינמי של משימות בין סוכנים.
- **הבנת הקשר והסתגלות**: מציידים סוכנים ביכולת להבין את ההקשר, להסתגל לסביבות משתנות ולקבל החלטות על סמך מידע בזמן אמת.

לסיכום, סוכנים מאפשרים לכם לעשות יותר, לקדם את האוטומציה לשלב הבא וליצור מערכות חכמות יותר שיכולות להסתגל לסביבה שלהן וללמוד ממנה.

## כיצד ליצור במהירות אבטיפוס, לבצע איטרציות ולשפר את יכולות הסוכן?

התחום הזה מתפתח במהירות, אבל יש כמה דברים המשותפים לרוב מסגרות העבודה לסוכני AI, ויכולים לעזור לכם ליצור במהירות אבטיפוס ולבצע איטרציות, ובכלל זה רכיבים מודולריים, כלים שיתופיים ולמידה בזמן אמת. בואו נבחן אותם:

- **השתמשו ברכיבים מודולריים**: ערכות SDK של AI מציעות רכיבים מוכנים מראש, כגון מחברי AI וזיכרון, קריאות לפונקציות באמצעות שפה טבעית או תוספי קוד, תבניות הנחיה ועוד.
- **נצלו כלים שיתופיים**: תכננו סוכנים בעלי תפקידים ומשימות מוגדרים, כדי שיוכלו לבדוק ולשפר תהליכי עבודה שיתופיים.
- **למדו בזמן אמת**: יישמו לולאות משוב שבהן סוכנים לומדים מתוך אינטראקציות ומתאימים את התנהגותם באופן דינמי.

### השתמשו ברכיבים מודולריים

ערכות SDK כמו Microsoft Agent Framework מציעות רכיבים מוכנים מראש, כגון מחברי AI, הגדרות כלים וניהול סוכנים.

**כיצד צוותים יכולים להשתמש בהם**: צוותים יכולים להרכיב במהירות את הרכיבים האלה כדי ליצור אבטיפוס פונקציונלי בלי להתחיל מאפס, וכך לאפשר ניסויים ואיטרציות מהירים.

**איך זה עובד בפועל**: אפשר להשתמש במנתח מוכן מראש כדי לחלץ מידע מקלט של משתמש, במודול זיכרון כדי לאחסן נתונים ולאחזר אותם, ובמחולל הנחיות כדי לתקשר עם משתמשים, וכל זאת בלי לבנות את הרכיבים האלה מאפס.

**קוד לדוגמה**. בואו נבחן דוגמה לאופן שבו אפשר להשתמש ב-Microsoft Agent Framework עם `FoundryChatClient` כדי שהמודל יגיב לקלט משתמש באמצעות קריאות לכלים:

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

הדוגמה הזו מראה כיצד אפשר לנצל מנתח מוכן מראש כדי לחלץ פרטים מרכזיים מקלט של משתמש, כגון מוצא, יעד ותאריך של בקשה להזמנת טיסה. הגישה המודולרית הזו מאפשרת לכם להתמקד בלוגיקה ברמה גבוהה.

### נצלו כלים שיתופיים

מסגרות כמו Microsoft Agent Framework מאפשרות ליצור סוכנים רבים שיכולים לעבוד יחד.

**כיצד צוותים יכולים להשתמש בהם**: צוותים יכולים לתכנן סוכנים בעלי תפקידים ומשימות מוגדרים, כדי שיוכלו לבדוק ולשפר תהליכי עבודה שיתופיים ולייעל את המערכת כולה.

**איך זה עובד בפועל**: אפשר ליצור צוות של סוכנים, שבו לכל סוכן תפקיד מיוחד, כגון אחזור נתונים, ניתוח או קבלת החלטות. הסוכנים האלה יכולים לתקשר ולשתף מידע כדי להשיג מטרה משותפת, כמו מענה לשאילתת משתמש או השלמת משימה.

**קוד לדוגמה (Microsoft Agent Framework)**:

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

הקוד הקודם מראה כיצד אפשר ליצור משימה שבה כמה סוכנים עובדים יחד כדי לנתח נתונים. כל סוכן מבצע תפקיד מסוים, והמשימה מתבצעת באמצעות תיאום בין הסוכנים כדי להשיג את התוצאה הרצויה. יצירת סוכנים ייעודיים בעלי תפקידים מיוחדים יכולה לשפר את יעילות המשימות ואת הביצועים.

### למדו בזמן אמת

מסגרות מתקדמות מספקות יכולות להבנת הקשר ולהסתגלות בזמן אמת.

**כיצד צוותים יכולים להשתמש בהן**: צוותים יכולים ליישם לולאות משוב שבהן סוכנים לומדים מתוך אינטראקציות ומתאימים את התנהגותם באופן דינמי, וכך משפרים ומחדדים את יכולותיהם באופן מתמשך.

**איך זה עובד בפועל**: סוכנים יכולים לנתח משוב ממשתמשים, נתונים מהסביבה ותוצאות משימות, כדי לעדכן את בסיס הידע שלהם, להתאים אלגוריתמים לקבלת החלטות ולשפר ביצועים לאורך זמן. תהליך הלמידה האיטרטיבי הזה מאפשר לסוכנים להסתגל לתנאים משתנים ולהעדפות המשתמשים, ובכך לשפר את יעילות המערכת כולה.

## מהם ההבדלים בין Microsoft Agent Framework לבין Microsoft Foundry Agent Service?

יש דרכים רבות להשוות בין הגישות האלה, אבל בואו נבחן כמה הבדלים מרכזיים מבחינת התכנון, היכולות ותרחישי השימוש המיועדים שלהן:

## Microsoft Agent Framework (MAF)

Microsoft Agent Framework מספק ערכות SDK לבניית סוכנים ותהליכי עבודה מרובי סוכנים. `FoundryChatClient` מחבר את היישום שלכם לפריסת מודל בפרויקט Foundry; הוא אינו יוצר או מפרסם סוכן המנוהל על ידי Foundry. הקוד והכלים פועלים בתהליך הקורא, וזהות Azure מספקת גישה ללא מפתחות.

**תרחישי שימוש**: בניית סוכני AI מוכנים לייצור, עם שימוש בכלים, תהליכי עבודה מרובי שלבים ותרחישי שילוב ארגוניים.

הנה כמה מושגים מרכזיים וחשובים של Microsoft Agent Framework:

- **סוכנים**. `FoundryChatClient` הוא לקוח המודל. קריאה ל-`provider.as_agent()` יוצרת ביישום שלכם סוכן של Agent Framework, שמוגדר באמצעות שם, הוראות וכלים. הסוכן יכול:
  - **לעבד הודעות משתמש** וליצור תגובות באמצעות פריסת מודל בפרויקט Foundry שלכם.
  - **להפעיל כלים** באופן אוטומטי על סמך הקשר השיחה.
  - **להמשיך שיחה** כאשר היישום שלכם משתמש שוב באותו שרשור.

  הנה קטע קוד שמראה כיצד ליצור סוכן:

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

- **כלים**. המסגרת תומכת בהגדרת כלים כפונקציות Python שהסוכן יכול להפעיל באופן אוטומטי. רושמים כלים בעת יצירת הסוכן:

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

- **תיאום בין מספר סוכנים**. אפשר ליצור כמה סוכנים בעלי תחומי התמחות שונים ולתאם את עבודתם:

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

- **שילוב עם Azure Identity**. המסגרת משתמשת ב-`AzureCliCredential` (או ב-`DefaultAzureCredential`) לצורך אימות מאובטח ללא מפתחות, וכך מבטלת את הצורך לנהל מפתחות API ישירות.

## Microsoft Foundry Agent Service

Microsoft Foundry Agent Service (לשעבר Azure AI Agent Service) היא פלטפורמה מנוהלת לבנייה, לפריסה ולהרחבה של סוכנים. היא תומכת בסוכני הנחיות, בסוכני הנחיות מבוססי קול ובסוכנים מתארחים, עם מודלים וכלים נתמכים של Microsoft Foundry.

Foundry מספקת זהות, יכולת הרחבה ותצפיתיות. הבחירה בסוג הסוכן קובעת אם Foundry מנהלת את התזמור או מריצה את קוד הסוכן שלכם.

מחברת Jupyter Notebook הראשית של Python מריצה את הסוכן בליבת החישוב שלכם ושולחת בקשות ל-Responses API של הפרויקט. כדי להריץ את הסוכן ב-Foundry במקום זאת, צרו סוכן הנחיות מנוהל או פרסו את קוד המסגרת שלכם כסוכן מתארח.

### יצירת סוכן הנחיות מנוהל

בניגוד ל-`provider.as_agent()`, ‏`project.agents.create_version()` שומרת בפרויקט שלכם הגדרה עם גרסאות. הדוגמה הזו משתמשת בתצורה מתוך [הגדרת הקורס](../00-course-setup/README.md). היא מציגה לעוזר תפריט שתי שאלות באותה שיחה, ואז מסירה את השיחה ואת הגרסה שיצרה.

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

### יצירת סוכן הנחיות עם רתמת Microsoft Copilot (גרסת תצוגה מקדימה)

הרתמה היא סביבת זמן ריצה אופציונלית עבור **סוכן הנחיות חדש**, ולא סוג נוסף של סוכן. הריצו את [הדוגמה ליצירה ולהפעלה של הרתמה](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py) מספריית השורש של המאגר לאחר השלמת [הגדרת הקורס](../00-course-setup/README.md). היא משתמשת בנקודת הקצה של הפרויקט ובפריסת המודל שב-`.env`, יוצרת סוכן הנחיות בעל שם ייחודי, מפעילה אותו דרך לקוח Responses שמותאם לסוכן, ואז מוחקת את השיחה ואת הסוכן.

הדוגמה מבקשת מהרתמה ליצור מסלול טיול בדיוני בסביבת העבודה המבודדת שלה ולקרוא אותו. כלי סביבת העבודה המובנים מופעלים כברירת מחדל, אך זמינות המודלים והכלים תלויה באזור הפרויקט ובמדיניות השירות. הפרויקט זקוק לתפקיד **Foundry User**, והמודל חייב לתמוך בהסקה ובקריאות לכלים באזור שתומך ברתמה. תכונות בתצוגה מקדימה עשויות להשתנות, ו-Microsoft אינה ממליצה להשתמש ברתמת Foundry שבגרסת התצוגה המקדימה בסביבת ייצור. הרתמה דורשת שיחה מפורשת ואת נקודת הקצה המותאמת לסוכן; אל תחליפו אותה בנקודת הקצה Responses ברמת הפרויקט או ב-`previous_response_id`.

### פריסת סוכן מתארח

סוכן מתארח מריץ את קוד המסגרת שלכם ב-Foundry. בניגוד לדוגמת סוכן ההנחיות שלמעלה, גישה זו אורזת ופורסת קוד יישום ודורשת את התפקיד **Foundry Project Manager**, פרויקט/מודל תואם ודרישות מקדימות לסוכן מתארח, כגון Application Insights. פעלו לפי [המדריך המהיר לסוכן מתארח](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) ולפי [דוגמת Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) שלו כדי לבצע תהליך עדכני מקצה לקצה של יצירה, פריסה, הפעלה וניקוי.

הדוגמה הקיימת של [מארח LangGraph Responses בשיעור 14](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) מדגימה כיצד קוד מסגרת יכול לספק את פרוטוקול Responses באופן מקומי; כשלעצמה, היא אינה פריסה ל-Foundry. ראו את [שיעור 16](../16-deploying-scalable-agents/README.md) כדי ללמוד על דפוסי פריסה לסביבת ייצור.

### מושגי יסוד

- **גרסת סוכן**: המודל, ההוראות והכלים המאוחסנים ב-Foundry. הפניה לסוכן לפי שמו מאפשרת לשירות להשתמש בהגדרה הזו בכל תור.
- **שיחה**: ההיסטוריה שבצד השירות המשותפת לשתי הקריאות. שימוש חוזר במזהה שלה מאפשר לעוזר התפריט להבין למה מתייחסת המילה "זה".
- **תגובה**: התוצאה של תור אחד, שיכולה לכלול טקסט וקריאות לכלים. קראו את `output_text` כדי לקבל תשובת טקסט.

עיינו ב[מדריך המהיר של Microsoft Foundry לסוכני הנחיות](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) כדי ללמוד על מחזור החיים של השירות ולראות דוגמאות בשפות אחרות.

**תרחישי שימוש**: Microsoft Foundry Agent Service נועד ליישומים ארגוניים שדורשים פריסה מאובטחת, ניתנת להרחבה וגמישה של סוכני AI.

## מה ההבדל בין הגישות האלה?
 
אכן נראה שיש ביניהן חפיפה, אבל יש כמה הבדלים מרכזיים מבחינת התכנון, היכולות ותרחישי השימוש המיועדים שלהן:
 
- **Microsoft Agent Framework (MAF)**: היא ערכת SDK מוכנה לייצור לבניית סוכני AI. היא מספקת API פשוט ליצירת סוכנים עם קריאות לכלים, ניהול שיחות ושילוב עם Azure Identity.
- **Microsoft Foundry Agent Service**: היא פלטפורמה ושירות פריסה לסוכנים ב-Microsoft Foundry. היא מציעה קישוריות מובנית לשירותים כמו Azure OpenAI, Azure AI Search, Bing Search והפעלת קוד.
 
עדיין לא בטוחים באיזו לבחור?

### תרחישי שימוש
 
בואו נראה אם נוכל לעזור לכם, בעזרת כמה תרחישי שימוש נפוצים:
 
> שאלה: אני בונה יישומי סוכני AI לסביבת ייצור ורוצה להתחיל במהירות
>

> תשובה: Microsoft Agent Framework היא בחירה מצוינת. היא מספקת API פשוט בסגנון Python באמצעות `FoundryChatClient`, שמאפשר להגדיר סוכנים עם כלים והוראות באמצעות שורות קוד מעטות בלבד.

> שאלה: אני זקוק לפריסה ברמה ארגונית עם שילובים של Azure, כמו Search והפעלת קוד
>
> ש: Microsoft Foundry Agent Service היא ההתאמה הטובה ביותר. זהו שירות פלטפורמה המספק יכולות מובנות עבור מודלים מרובים, Azure AI Search, Bing Search ו-Azure Functions. הוא מקל על בניית הסוכנים שלכם ב-Foundry Portal ועל פריסתם בהיקף נרחב.
 
> ש: אני עדיין מבולבל, פשוט תנו לי אפשרות אחת
>
> ת: התחילו עם Microsoft Agent Framework כדי לבנות את הסוכנים שלכם, ואז השתמשו ב-Microsoft Foundry Agent Service כשתצטרכו לפרוס אותם ולהרחיב את היקפם בסביבת ייצור. הגישה הזו מאפשרת לכם לבצע איטרציות מהירות בלוגיקה של הסוכן, תוך שמירה על נתיב ברור לפריסה ארגונית.
 
נסכם את ההבדלים העיקריים בטבלה:

| Framework | מיקוד | מושגי ליבה | מקרי שימוש |
| --- | --- | --- | --- |
| Microsoft Agent Framework | ערכת SDK יעילה לסוכנים עם קריאות לכלים | Agents, Tools, Azure Identity | בניית סוכני AI, שימוש בכלים, תהליכי עבודה מרובי שלבים |
| Microsoft Foundry Agent Service | מודלים גמישים, אבטחה ארגונית, יצירת קוד, קריאה לכלים | מודולריות, שיתוף פעולה, תזמור תהליכים | פריסה מאובטחת, ניתנת להרחבה וגמישה של סוכני AI |

## סוגי הסוכנים של Microsoft במבט חטוף

Microsoft מסווגת סוכנים לפי פלטפורמה, ולכן אותה מילה עשויה לתאר אפשרויות שונות. התחילו בשאלה אחת: **מי אחראי על התזמור ועל סביבת הריצה — Microsoft או אתם?** תזמור פירושו להחליט מה קורה בשלב הבא: לקרוא למודל, להשתמש בכלי או להאציל עבודה. סביבת הריצה היא הסביבה שמבצעת את השלבים האלה.

הפרידו את השאלה הזו מסוגי הסוכנים המבוססים על התנהגות שבשיעור 01. עוזר נסיעות מונחה-מטרה עשוי להשתמש בכמה פלטפורמות שונות של Microsoft. כאן אתם בוחרים כיצד לבנות ולהפעיל אותו, ולא משנים את המטרה שלו. תחילה החליטו באיזה היקף אתם צריכים להיות אחראים לביצוע הסוכן, ואז השוו בין אפשרויות הפלטפורמה.

### Microsoft 365 Copilot

אם המשתמשים שלכם עובדים ב-Microsoft 365 Copilot, בחרו בין הרחבת המנוע של Copilot עצמו לבין חיבור סוכן עם מנוע משלו. שתי הגישות יכולות להציב סוכן במקום שבו אנשים עובדים; ההבדל החשוב הוא מי שולט במודלים ובתזמור שלו.

| סוג | מה זה | מי מפעיל אותו | בנו באמצעות |
| --- | --- | --- | --- |
| סוכן הצהרתי | מוסיף את ההוראות, הידע והפעולות שלכם למתזמר ולמודלים של Copilot. יורש את דרישות האבטחה, התאימות וה-AI האחראי של Microsoft 365. | Microsoft מפעילה את המנוע ב-Microsoft 365. אין צורך באירוח נוסף של סוכנים. | Agent Builder או Copilot Studio; Work IQ Dev Tools היא ההמלצה העדכנית לתרחישים נתמכים של פיתוח מקצועי באמצעות קוד. |
| סוכן מנוע מותאם אישית | מאפשר לבחור מודלים, תזמור, ידע ומיומנויות עבור תרחישים מורכבים, אוטונומיים או של תקשורת בין סוכנים. | המנוע שבחרתם פועל מחוץ לתזמור המובנה של Copilot. פתרונות מותאמים אישית דורשים אירוח מחוץ ל-Microsoft 365; Copilot Studio מספק אפשרות מנוהלת. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

אל תבחרו רק לפי היישום שבו הסוכן מופיע. חוויית שימוש ב-Teams או ב-Outlook לא מעידה אוטומטית שמדובר בסוכן הצהרתי. אם אתם צריכים מודלים ותזמור משלכם מאחורי החוויה הזו, שקלו במקום זאת סוכן מנוע מותאם אישית. כשמשתמשים במנוע מותאם אישית, אתם גם אחראים לוודא שהפתרון עומד בדרישות האבטחה, התאימות וה-AI האחראי שלו.

### Microsoft Foundry Agent Service

ב-Azure, Foundry Agent Service מציע בחירה דומה בין הגדרה לבין קוד. בחרו סוכן הנחיה כשההוראות, המודל והכלים מתארים את מה שאתם צריכים. בחרו סוכן מתארח כשהיישום שלכם צריך לספק את המסגרת ואת התזמור.

| סוג | מה זה | מי מפעיל אותו | בחרו בו כאשר |
| --- | --- | --- | --- |
| סוכן הנחיה | תצורה מנוהלת בגרסאות של מודל, הוראות וכלים, המופעלת באמצעות Responses API. | Foundry מפעיל את התזמור ואת סביבת הריצה. | אתם רוצים את הדרך המהירה ביותר בלי לפרוס קוד תזמור. |
| סוכן הנחיה עם Microsoft Copilot harness (תצוגה מקדימה) | אותו סוג של סוכן הנחיה, עם סביבת ריצה אופציונלית ומנוהלת של harness. | Foundry מפעיל את ה-harness ואת סביבת העבודה המבודדת שלו. | אתם צריכים תמיכה בעבודה מרובת שלבים עם קבצים, כלים או מיומנויות, ומקבלים את מגבלות התצוגה המקדימה. |
| סוכן הנחיה מבוסס קול | סוכן קולי בזמן אמת שמחובר באמצעות Voice Live. | Foundry מנהל את תזמור הקול. | אתם צריכים אינטראקציות מדוברות בלי לארח את תזמור הקול. |
| סוכן מתארח | הקוד והמסגרת שלכם, כגון Microsoft Agent Framework או LangGraph, פועלים במכולה. | אתם אחראים ללוגיקת הסוכן; Foundry מספק את נקודת הקצה, הזהות, יכולת ההרחבה ואת יכולת הצפייה. | אתם צריכים מסגרת, מצב, תווכה או תזמור של כמה סוכנים משלכם. זהו נתיב הפריסה לקוד של Agent Framework בקורס. |

אין צורך לשמור סוכן כדי לבצע קריאה ל-Foundry. בצעו קריאה ישירה ל-Responses API אם היישום שלכם מספק את המודל, ההוראות והכלים בכל בקשה. הבחינו בין אפשרות זו לבין סוכן הנחיה שמור: הגדרת הסוכן נמצאת ביישום שלכם ולא במשאב סוכן של Foundry שמנוהל בגרסאות.

> [!NOTE]
> תהליכי העבודה ההצהרתיים של Foundry (תצוגה מקדימה) יצאו משימוש ב-1 בדצמבר 2026. השתמשו בתזמור מבוסס קוד עם Microsoft Agent Framework במקום זאת. הוצאה זו משימוש אינה משפיעה על תזמור מבוסס קוד בסוכנים מתארחים. ראו את [הנחיות ההעברה של תהליכי עבודה](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### Microsoft Copilot harness — סביבת ריצה, לא סוג סוכן חדש

Harness הוא המנוע שסביב המודל ומפעיל את לולאת הסוכן. **Microsoft Copilot harness (תצוגה מקדימה)** מחליט בזמן הריצה על השלב הבא, קורא לכלים, מחיל מיומנויות, עובד עם קבצים בסביבת ארגז חול ומאציל משימות לסוכני משנה. Microsoft מפעילה את הלולאה ואת סביבת ארגז החול; אתם מספקים את הידע, המיומנויות והכלים.

**ב-Foundry (תצוגה מקדימה ציבורית)**, שהוכרזה ב-28 באוקטובר 2026, ה-harness היא סביבת ריצה אופציונלית עבור סוכני הנחיה. המשאב שלכם נשאר סוכן הנחיה, ואתם עדיין מפעילים אותו באמצעות Responses API. בחירה בסביבת הריצה הזו אינה הופכת את הסוכן שלכם לסוכן מתארח.

היא מוסיפה כלים מובנים למערכת קבצים, למעטפת, לאחזור מהאינטרנט ולסוכני משנה, לצד כלי MCP נתמכים ומיומנויות לשימוש חוזר הארוזות כתיקיות עם `SKILL.md`. כל שיחה מקבלת סביבת עבודה נפרדת המבודדת בארגז חול. קשרו את הרעיון הזה ל[הנדסת הקשר בשיעור 12](../12-context-engineering/README.md): מיומנויות מספקות לסוכן נהלים לשימוש חוזר והקשר תומך לעבודתו.

**ב-Copilot Studio (תצוגה מקדימה)**, ה-harness היא חלופה ל-harness הרגילה. תארו את הסוכן בשפה טבעית במקום לכתוב נושאי שיחה מפורשים. מיומנויות מחליפות כלי הנחיה, hooks מחליפים נושאים, ומפרש קוד מובנה. זיכרון (תצוגה מקדימה) מוסיף הקשר מאינטראקציות קודמות; עיינו ב[שיעור 13](../13-agent-memory/README.md) לקבלת מושגי היסוד של הזיכרון. בנייה, בדיקה, הערכה ושימוש בסוכנים האלה עשויים לצרוך Copilot Credits באמצעות חיוב לפי שימוש.

בדקו את מגבלות התצוגה המקדימה לפני שתבחרו בה. ב-Foundry, בחרו ב-harness רק בעת יצירת הסוכן; אי אפשר לעבור אליה בסוכן קיים, ושימוש במודל משלכם אינו נתמך. גם ב-Copilot Studio בוחרים בעת היצירה, אך התיעוד הנוכחי תומך ביצירת סוכן המופעל באמצעות harness מסוכן עם harness רגילה; מעבר חזרה אינו נתמך. אל תניחו שלשתי הפלטפורמות יש אפשרויות העברה זהות. Microsoft אינה ממליצה על תצוגת התצוגה המקדימה של Foundry harness לעומסי עבודה בסביבת ייצור.

### באיזו אפשרות עליי לבחור?

> ש: הסוכן שלי נמצא ב-Teams או ב-Outlook, ואני רוצה ש-Microsoft תפעיל את הכול.
>
> ת: בחרו סוכן הצהרתי שמשתמש במנוע של Microsoft 365 Copilot.

> ש: אני רוצה את הסוכן המפוקח המהיר ביותר ב-Azure.
>
> ת: התחילו עם סוכן הנחיה של Foundry.

> ש: סוכן ההנחיה שלי זקוק לעבודה מרובת שלבים עם קבצים, כלים ומיומנויות, ותצוגה מקדימה מתאימה לי.
>
> ת: שקלו סוכן הנחיה עם Microsoft Copilot harness (תצוגה מקדימה).

> ש: אני צריך מסגרת, מצב, תווכה או תזמור של כמה סוכנים משלי.
>
> ת: בחרו סוכן מתארח של Foundry.

> ש: אני צריך מודלים ותזמור משלי, אבל המשתמשים פוגשים את הסוכן ב-Microsoft 365 Copilot.
>
> ת: בחרו סוכן מנוע מותאם אישית.

כלל אצבע: **רוצים ש-Microsoft תפעיל את המוח? סוכן הצהרתי או סוכן הנחיה. צריכים להיות אחראים למוח? מנוע מותאם אישית או סוכן מתארח.** כאן, "מוח" פירושו תזמור, ולא רק בחירת מודל.

### בדיקת ידע

**1. האם Microsoft Copilot harness הוא סוג חדש של סוכן?**

<details>
<summary>תשובה</summary>

לא. זו בחירה של סביבת ריצה; סוכן הנחיה של Foundry נשאר סוכן הנחיה.
</details>

**2. איזה סוג סוכן של Foundry פורס קוד של Microsoft Agent Framework?**

<details>
<summary>תשובה</summary>

סוכן מתארח.
</details>

**3. איזה סוג סוכן של Microsoft 365 משתמש במתזמר של Copilot עצמו?**

<details>
<summary>תשובה</summary>

סוכן הצהרתי.
</details>

## האם אפשר לשלב ישירות את כלי המערכת האקולוגית הקיימים שלי של Azure, או שאני צריך פתרונות עצמאיים?

התשובה היא כן, אפשר לשלב ישירות את כלי המערכת האקולוגית הקיימים שלכם של Azure, במיוחד עם Microsoft Foundry Agent Service, מכיוון שהוא נבנה לעבודה חלקה עם שירותי Azure אחרים. לדוגמה, תוכלו לשלב את Bing, את Azure AI Search ואת Azure Functions. יש גם שילוב עמוק עם Microsoft Foundry.

Microsoft Agent Framework משתלבת גם עם שירותי Azure באמצעות `FoundryChatClient` וזהות Azure, ומאפשרת לכם לקרוא לשירותי Azure ישירות מכלי הסוכן שלכם.

## קודים לדוגמה

עבור מחברת Foundry, השלימו את [הגדרת הקורס ובדיקות הכניסה](../00-course-setup/README.md#verify-your-setup). מחברת Azure OpenAI הנפרדת קוראת ישירות למודל; הרצה מוצלחת שלה אינה בודקת את הגישה לפרויקט Foundry שלכם.

- תרגיל בפורטל: [יצירת סוכן ב-Microsoft Foundry](./azure-ai-foundry-agent-creation.md)
- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [יצירה והפעלה של סוכן הנחיה של Foundry עם Copilot harness (תצוגה מקדימה)](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)
- Python: [פריסת סוכן Agent Framework מתארח](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## יש לכם שאלות נוספות על מסגרות לסוכני AI?

הצטרפו ל-[Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) כדי להכיר לומדים אחרים, להשתתף בשעות קבלה ולקבל תשובות לשאלות שלכם על סוכני AI.

## מקורות

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">סקירה כללית של Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">השוואה בין סוכנים הצהרתיים לסוכני מנוע מותאם אישית של Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">סקירה כללית של Microsoft Foundry Agent Service</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">סוכני הנחיה ב-Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent" target="_blank">פריסת סוכן מתארח</a>
- <a href="https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic" target="_blank">דוגמה לסוכן מתארח של Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">שימוש ב-Microsoft Copilot harness עם סוכני הנחיה (תצוגה מקדימה)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">הכרזה על Microsoft Copilot harness ב-Foundry (28 באוקטובר 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">Microsoft Copilot harness ב-Copilot Studio (תצוגה מקדימה)</a>

## השיעור הקודם

[מבוא לסוכני AI ולמקרי השימוש בסוכנים](../01-intro-to-ai-agents/README.md)

## השיעור הבא

[הבנת דפוסי תכנון סוכניים](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->