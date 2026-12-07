[![חקירת מסגרות סוכני בינה מלאכותית](../../../translated_images/he/lesson-2-thumbnail.c65f44c93b8558df.webp)](https://youtu.be/ODwF-EZo_O8?si=1xoy_B9RNQfrYdF7)

> _(לחצו על התמונה למעלה לצפייה בסרטון של השיעור הזה)_

# חקירת מסגרות סוכני בינה מלאכותית

מסגרות סוכני בינה מלאכותית הן פלטפורמות תוכנה שנועדו לפשט את יצירת, פריסת וניהול סוכני בינה מלאכותית. מסגרות אלה מספקות למפתחים רכיבים, הפשטות וכלים מוכנים מראש שמייעלים את הפיתוח של מערכות בינה מלאכותית מורכבות.

מסגרות אלה עוזרות למפתחים להתמקד בהיבטים הייחודיים ליישומים שלהם על ידי מתן גישות סטנדרטיות לאתגרים נפוצים בפיתוח סוכני בינה מלאכותית. הן משפרות את הסקלביליות, הנגישות והיעילות בבניית מערכות בינה מלאכותית.

## הקדמה

שיעור זה יכסה:

- מהן מסגרות סוכני בינה מלאכותית ומה הן מאפשרות למפתחים להשיג?
- כיצד צוותים יכולים להשתמש בהן כדי לבצע פרוטוטייפ, לאתחל ולשפר במהירות את יכולות הסוכן שלהם?
- מהן ההבדלים בין המסגרות והכלים שיצרה מיקרוסופט (<a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">Microsoft Foundry Agent Service</a> ו- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a>)?
- האם ניתן לשלב את כלי האקו-סיסטם של Azure הקיימים שלי ישירות, או שאני זקוק לפתרונות עצמאיים?
- מהו שירות סוכני Foundry של מיקרוסופט וכיצד זה עוזר לי?
- אילו סוגי סוכנים של מיקרוסופט מתאימים לצרכים שלך, וכיצד ארכיטקטורת Microsoft Copilot (בטרם-גרסה) משנה את סביבת הריצה?

## מטרות הלמידה

מטרות שיעור זה הן לעזור לך להבין:

- את תפקיד מסגרות סוכני בינה מלאכותית בפיתוח בינה מלאכותית.
- כיצד לנצל מסגרות סוכני בינה מלאכותית כדי לבנות סוכנים אינטיליגנטים.
- יכולות מרכזיות שמסגרות סוכני בינה מלאכותית מאפשרות.
- ההבדלים בין Microsoft Agent Framework לשירות Microsoft Foundry Agent.
- כיצד לבחור סוגי סוכנים של מיקרוסופט לפי מי בעל האורקסטרציה וסביבת הריצה, ואיך להבחין בין סוג סוכן לבין ארכיטקטורת ה-Microsoft Copilot (בטרם-גרסה).

## מהן מסגרות סוכני בינה מלאכותית ומה הן מאפשרות למפתחים לעשות?

מסגרות בינה מלאכותית מסורתיות יכולות לעזור לך לשלב בינה מלאכותית באפליקציות שלך ולשפר אותן בדרכים הבאות:

- **התאמה אישית**: בינה מלאכותית יכולה לנתח התנהגות והעדפות משתמש כדי לספק המלצות, תוכן וחוויות מותאמות אישית.
דוגמה: שירותי סטרימינג כמו נטפליקס משתמשים בבינה מלאכותית כדי להציע סרטים ותכניות בהתבסס על היסטוריית הצפייה, מה שמגביר את המעורבות והסיפוק של המשתמש.
- **אוטומציה ויעילות**: בינה מלאכותית יכולה לאוטומט משימות חוזרות, לייעל תהליכי עבודה ולשפר את היעילות התפעולית.
דוגמה: אפליקציות שירות לקוחות משתמשות בצ׳אטבוטים המופעלים בבינה מלאכותית כדי להתמודד עם פניות נפוצות, לקצר זמני תגובה ולהפנות סוכנים אנושיים לעניינים מורכבים יותר.
- **שיפור חוויית המשתמש**: בינה מלאכותית יכולה לשפר את חוויית המשתמש הכוללת על ידי מתן תכונות אינטיליגנטיות כגון זיהוי קולי, עיבוד שפה טבעית, וטקסט חיזוי.
דוגמה: עוזרים וירטואליים כמו סירי וגוגל אסיסטנט משתמשים בבינה מלאכותית כדי להבין ולהגיב לפקודות קוליות, מה שמקל על המשתמשים באינטראקציה עם המכשירים שלהם.

### כל זה נשמע נהדר, אז למה אנחנו צריכים את מסגרת סוכני בינה מלאכותית?

מסגרות סוכני בינה מלאכותית מייצגות משהו מעבר למסגרות בינה מלאכותית בלבד. הן נועדו לאפשר יצירה של סוכנים אינטיליגנטים שיכולים לקיים אינטראקציה עם משתמשים, סוכנים אחרים והסביבה כדי להשיג מטרות ספציפיות. סוכנים אלה יכולים להראות התנהגות אוטונומית, לקבל החלטות ולהסתגל לתנאים משתנים. בואו נסתכל על כמה יכולות מפתח שמאפשרות מסגרות סוכני בינה מלאכותית:

- **שיתוף פעולה ותיאום בין סוכנים**: מאפשר יצירה של סוכנים רבים שיכולים לעבוד יחד, לתקשר ולהתאם על מנת לפתור משימות מורכבות.
- **אוטומציה וניהול משימות**: מספק מנגנונים לאוטומציה של תהליכי עבודה מרובי שלבים, ייפוי משימות וניהול דינמי ביניהם.
- **הבנה הקשרית והסתגלות**: מצייד סוכנים ביכולת להבין הקשר, להסתגל לסביבות משתנות ולקבל החלטות בהתבסס על מידע בזמן אמת.

לסיכום, סוכנים מאפשרים לך לעשות יותר, לקחת את האוטומציה לרמה הבאה, וליצור מערכות חכמות יותר שיכולות להסתגל וללמוד מהסביבה שלהן.

## כיצד לבצע פרוטוטיפ במהירות, לאתחל ולשפר את יכולות הסוכן?

זה תחום שמתפתח במהירות, אבל יש כמה דברים שמשותפים לרוב מסגרות סוכני הבינה המלאכותית שיכולים לעזור לך לבצע פרוטוטייפ במהירות ולבצע איטרציות, כלומר רכיבים מודולריים, כלים שיתופיים ולמידה בזמן אמת. בוא נצלול אליהם:

- **להשתמש ברכיבים מודולריים**: SDKs של בינה מלאכותית מציעים רכיבים מוכנים כגון מחוברים לבינה מלאכותית ולזיכרון, קריאת פונקציות בשפה טבעית או תוספים מבוססי קוד, תבניות פקודות, ועוד.
- **לנצל כלים שיתופיים**: לעצב סוכנים עם תפקידים ומשימות ספציפיים, כך שיוכלו לבדוק ולשפר תהליכים שיתופיים.
- **ללמוד בזמן אמת**: ליישם לולאות משוב שבהן סוכנים לומדים מאינטראקציות ומתאימים את התנהגותם באופן דינמי.

### להשתמש ברכיבים מודולריים

SDKs כמו Microsoft Agent Framework מציעים רכיבים מוכנים כגון מחוברים לבינה מלאכותית, הגדרות כלים וניהול סוכנים.

**כיצד צוותים יכולים להשתמש בהם**: צוותים יכולים להרכיב במהירות את הרכיבים האלה כדי ליצור פרוטוטייפ פונקציונלי ללא התחלה מאפס, מה שמאפשר ניסויים מהירים ואיטרציה.

**כיצד זה עובד בפועל**: ניתן להשתמש בפארסר מוכן מראש כדי לחלץ מידע מהכנסת המשתמש, במודול זיכרון לאחסון ושליפת נתונים, ובגנרטור פקודות לאינטראקציה עם משתמשים, הכל בלי לבנות את הרכיבים הללו מאפס.

**קוד לדוגמה**. בואו נסתכל על דוגמה כיצד להשתמש ב-Microsoft Agent Framework עם `FoundryChatClient` כדי שהמודל יגיב לקלט משתמש עם קריאת כלים:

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

מה שניתן לראות מהדוגמה הזו הוא איך ניתן להשתמש בפארסר מוכן מראש כדי לחלץ מידע חשוב מתוך הקלט של המשתמש, כגון מקור, יעד ותאריך של בקשת הזמנת טיסה. הגישה המודולרית הזו מאפשרת לך להתמקד בלוגיקה ברמת גבוהה.

### לנצל כלים שיתופיים

מסגרות כמו Microsoft Agent Framework מטפלות ביצירת סוכנים מרובים שיכולים לעבוד יחד.

**כיצד צוותים יכולים להשתמש בהם**: צוותים יכולים לעצב סוכנים עם תפקידים ומשימות מוגדרים, כדי לבדוק ולשפר תהליכים שיתופיים ולשפר את יעילות המערכת הכוללת.

**כיצד זה עובד בפועל**: ניתן ליצור צוות של סוכנים שכל סוכן אחראי לפונקציה מסוימת, כמו אחזור מידע, ניתוח או קבלת החלטות. הסוכנים יכולים לתקשר ולשתף מידע כדי להשיג מטרה משותפת, כמו מענה לשאלה של משתמש או השלמת משימה.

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

מה שאתה רואה בקוד הקודם הוא כיצד ליצור משימה שכוללת סוכנים מרובים העובדים יחד לניתוח נתונים. כל סוכן מבצע פונקציה ספציפית, והמשימה מתבצעת בתיאום בין הסוכנים כדי להשיג את התוצאה הרצויה. על ידי יצירת סוכנים ייעודיים עם תפקידים מיוחדים, ניתן לשפר את יעילות וביצועי המשימה.

### ללמוד בזמן אמת

מסגרות מתקדמות מספקות יכולות להבנה הקשרית בזמן אמת והסתגלות.

**כיצד צוותים יכולים להשתמש בהם**: צוותים יכולים ליישם לולאות משוב שבהן סוכנים לומדים מאינטראקציות ומותאמים את התנהגותם באופן דינמי, מה שמוביל לשיפור רציף ודיוק של יכולות.

**כיצד זה עובד בפועל**: סוכנים יכולים לנתח משוב משתמש, נתוני סביבה ותוצאות משימה כדי לעדכן את בסיס הידע שלהם, להתאים אלגוריתמים לקבלת החלטות ולשפר ביצועים לאורך זמן. תהליך למידה איטרטיבי זה מאפשר לסוכנים להסתגל לתנאים משתנים ולהעדפות משתמש, ומשפר את יעילות המערכת הכוללת.

## מהם ההבדלים בין Microsoft Agent Framework לשירות Microsoft Foundry Agent?

ישנן דרכים רבות להשוות בין הגישות האלו, אך בואו נבחן כמה הבדלים מרכזיים בעיצוב, יכולות ומקרי שימוש ממוקדים:

## Microsoft Agent Framework (MAF)

מסגרת סוכני מיקרוסופט מספקת SDK פשוט לבניית סוכני בינה מלאכותית באמצעות `FoundryChatClient`. היא מאפשרת למפתחים ליצור סוכנים המנצלים דגמי Azure OpenAI עם קריאת כלים מובנית, ניהול שיחות, ואבטחה ברמת ארגונית באמצעות זהות Azure.

**שימושים נפוצים**: בנייה של סוכני בינה מלאכותית מוכנים לייצור עם שימוש בכלים, זרימות עבודה מרובות שלבים ותרחישי אינטגרציה ארגוניים.

הנה כמה מושגים מרכזיים חשובים במסגרת סוכני מיקרוסופט:

- **סוכנים**. סוכן נוצר דרך `FoundryChatClient` ומוגדר עם שם, הוראות וכלים. הסוכן יכול:
  - **לעבד הודעות משתמש** ולייצר תגובות באמצעות דגמי Azure OpenAI.
  - **לקרא לכלים** אוטומטית על בסיס הקשר השיחה.
  - **לשמור על מצב השיחה** לאורך אינטראקציות מרובות.

  הנה קטע קוד שמראה איך ליצור סוכן:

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

    response = await agent.run("Hello, World!")
    print(response)
    ```

- **כלים**. המסגרת תומכת בהגדרת כלים כפונקציות פייתון שהסוכן יכול להפעיל אוטומטית. הכלים נרשמים כאשר יוצרים את הסוכן:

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

- **תיאום בין סוכנים**. ניתן ליצור מספר סוכנים עם התמחות שונה ולתאם את עבודתם:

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

- **אינטגרציית זהות Azure**. המסגרת משתמשת ב-`AzureCliCredential` (או `DefaultAzureCredential`) לאימות מאובטח ללא מפתחות, מה שמבטל את הצורך לנהל מפתחות API ישירות.

## שירות סוכני Microsoft Foundry

שירות סוכני Microsoft Foundry (לשעבר Azure AI Agent Service) הוא פלטפורמה מנוהלת לבניית, פריסה והרחבת סוכנים. הוא תומך בסוכני פרומפט, סוכני פרומפט מבוססי קול, וסוכנים מתארחים, עם דגמים וכלים נתמכים מתוך Microsoft Foundry.

Foundry מספקת זהות, הרחבה ויכולת נראות. בחירת סוג הסוכן שלך תקבע האם Foundry מנהלת את האורקסטרציה או מריצה את קוד הסוכן שלך.

הקורס הזה משתמש במסגרת סוכני Microsoft Agent עם שירות סוכני Foundry V2. פרוס את קוד המסגרת שלך כסוכן מתארח כשאתה רוצה אירוח מנוהל על ידי Foundry.

מצב תצוגה מקדימה תלוי ביכולת. מנוע Microsoft Copilot (בתצוגה מקדימה) הוא ריצת זמן אופציונלית, לא מצב של כל השירות.

קטעי ה-SDK ומושגי התהליכים/הריצה למטה ממחישים את ה-API הישן של שירות הסוכנים, לא ערימת ה-API של תגובות V2 של הקורס. השתמש בתיעוד [הנוכחי של סוכני פרומפט](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents) עבור דגם זה. הדוגמה הישנה יוצרת סוכן עם כלי שהוגדר על ידי המשתמש:

```python
import asyncio
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

# Define tool functions
def get_specials() -> str:
    """Provides a list of specials from the menu."""
    return """
    Special Soup: Clam Chowder
    Special Salad: Cobb Salad
    Special Drink: Chai Tea
    """

def get_item_price(menu_item: str) -> str:
    """Provides the price of the requested menu item."""
    return "$9.99"


async def main() -> None:
    credential = DefaultAzureCredential()
    project_client = AIProjectClient.from_connection_string(
        credential=credential,
        conn_str="your-connection-string",
    )

    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="Host",
        instructions="Answer questions about the menu.",
        tools=[get_specials, get_item_price],
    )

    thread = project_client.agents.create_thread()

    user_inputs = [
        "Hello",
        "What is the special soup?",
        "How much does that cost?",
        "Thank you",
    ]

    for user_input in user_inputs:
        print(f"# User: '{user_input}'")
        message = project_client.agents.create_message(
            thread_id=thread.id,
            role="user",
            content=user_input,
        )
        run = project_client.agents.create_and_process_run(
            thread_id=thread.id, agent_id=agent.id
        )
        messages = project_client.agents.list_messages(thread_id=thread.id)
        print(f"# Agent: {messages.data[0].content[0].text.value}")


if __name__ == "__main__":
    asyncio.run(main())
```

### מושגים מרכזיים

שירות סוכני Microsoft Foundry כולל את המושגים המרכזיים הבאים:

- **סוכן**. שירות סוכני Microsoft Foundry משתלב עם Microsoft Foundry. בתוך Microsoft Foundry, סוכן AI פועל כמיקרו-שירות "חכם" שניתן להשתמש בו למתן תשובות (RAG), ביצוע פעולות או אוטומציה מלאה של זרימות עבודה. הוא משיג זאת על ידי שילוב כוחם של דגמי בינה מלאכותית גנרטיביים עם כלים שמאפשרים לו לגשת לאינטראקציה עם מקורות נתונים אמיתיים. הנה דוגמה לסוכן:

    ```python
    agent = project_client.agents.create_agent(
        model="gpt-5-mini",
        name="my-agent",
        instructions="You are helpful agent",
        tools=code_interpreter.definitions,
        tool_resources=code_interpreter.resources,
    )
    ```

    בדוגמה זו, סוכן נוצר עם הדגם `gpt-5-mini`, שם `my-agent`, והוראות `You are helpful agent`. הסוכן מצויד בכלים ובמשאבים לביצוע משימות פירוש קוד.

- **שרשור והודעות**. השרשור הוא מושג חשוב נוסף. הוא מייצג שיחה או אינטראקציה בין סוכן למשתמש. ניתן להשתמש בשרשורים למעקב אחר התקדמות שיחה, אחסון מידע קונטקסטואלי וניהול מצב האינטראקציה. הנה דוגמה לשרשור:

    ```python
    thread = project_client.agents.create_thread()
    message = project_client.agents.create_message(
        thread_id=thread.id,
        role="user",
        content="Could you please create a bar chart for the operating profit using the following data and provide the file to me? Company A: $1.2 million, Company B: $2.5 million, Company C: $3.0 million, Company D: $1.8 million",
    )
    
    # Ask the agent to perform work on the thread
    run = project_client.agents.create_and_process_run(thread_id=thread.id, agent_id=agent.id)
    
    # Fetch and log all messages to see the agent's response
    messages = project_client.agents.list_messages(thread_id=thread.id)
    print(f"Messages: {messages}")
    ```

    בקוד הקודם, נוצר שרשור. לאחר מכן, נשלחת הודעה לשרשור. באמצעות קריאה ל-`create_and_process_run`, מבקשים מהסוכן לבצע עבודה על השרשור. לבסוף, ההודעות נאספות ומתועדות לצפייה בתגובת הסוכן. ההודעות מצביעות על התקדמות השיחה בין המשתמש לסוכן. חשוב גם להבין שההודעות יכולות להיות מסוגים שונים כמו טקסט, תמונה או קובץ, זאת אומרת שעבודת הסוכן הביאה לתמונה או לתגובה טקסטואלית לדוגמה. כמפתח, אז תוכל להשתמש במידע זה לעיבוד נוסף של התגובה או להצגתה למשתמש.

- **משתלב עם מסגרת סוכני מיקרוסופט**. שירות סוכני Microsoft Foundry עובד בצורה חלקה עם מסגרת סוכני מיקרוסופט, כלומר ניתן לבנות סוכנים באמצעות `FoundryChatClient` ולפרוס אותם דרך שירות הסוכנים לתרחישים פרודקשן.

**שימושים נפוצים**: שירות סוכני Microsoft Foundry מיועד ליישומים ארגוניים הדורשים פריסה בטוחה, ניתנת להרחבה וגמישה של סוכני AI.

## מה ההבדל בין הגישות האלה?
 
זה נשמע שיש חפיפה, אבל יש כמה הבדלים מרכזיים מבחינת העיצוב, היכולות ותרחישי היעד שלהם:
 
- **מסגרת סוכני מיקרוסופט (MAF)**: היא SDK מוכנה לייצור לבניית סוכני AI. היא מספקת API פשוט ליצירת סוכנים עם קריאת כלים, ניהול שיחות ואינטגרציית זהות Azure.
- **שירות סוכני Microsoft Foundry**: היא פלטפורמה ושירות פריסה ב- Microsoft Foundry לסוכנים. היא מציעה חיבור מובנה לשירותים כמו Azure OpenAI, Azure AI Search, Bing Search וביצוע קוד.
 
עדיין לא בטוח איזו לבחור?

### שימושים נפוצים
 
בוא ננסה לעזור לך דרך כמה מקרים נפוצים:
 
> שאלה: אני בונה אפליקציות סוכן AI לייצור ורוצה להתחיל מהר
>

> תשובה: מסגרת סוכני מיקרוסופט היא בחירה מצוינת. היא מספקת API פשוט, פייתוני דרך `FoundryChatClient` שמאפשר להגדיר סוכנים עם כלים והוראות בכמה שורות קוד בלבד.

> שאלה: אני צריך פריסה ברמה ארגונית עם אינטגרציות Azure כמו חיפוש וביצוע קוד
>
> תשובה: שירות סוכני Microsoft Foundry מתאים ביותר. זהו שירות פלטפורמה המספק יכולות מובנות לריבוי דגמים, Azure AI Search, Bing Search ופונקציות Azure. הוא מקל על בניית הסוכנים שלך בפורטל Foundry ופריסתם בקנה מידה.
 
> שאלה: אני עדיין מבולבל, תן לי אפשרות אחת בלבד
>
> תשובה: התחל עם מסגרת סוכני מיקרוסופט לבניית הסוכנים שלך, ואז השתמש בשירות סוכני Microsoft Foundry כשאתה צריך לפרוס ולהרחיב אותם בפרודקשן. גישה זו מאפשרת לך לחזר במהירות על הלוגיקה של הסוכן שלך תוך כדי שיש דרך ברורה לפריסה ארגונית.
 
בוא נסכם את ההבדלים העיקריים בטבלה:

| Framewark | מיקוד | מושגים מרכזיים | שימושים נפוצים |
| --- | --- | --- | --- |
| מסגרת סוכן של מיקרוסופט | SDK לסוכנים פשוט עם קריאת כלים | סוכנים, כלים, זהות Azure | בניית סוכני AI, שימוש בכלים, זרימות עבודה רב-שלביות |
| שירות סוכן Foundry של מיקרוסופט | מודלים גמישים, אבטחה ארגונית, יצירת קוד, קריאת כלים | מודולריות, שיתוף פעולה, תזמור תהליכים | פריסה מאובטחת, מדרגת, וגמישה של סוכני AI |

## סוגי סוכנים של מיקרוסופט במבט חטוף

מיקרוסופט מסווגת סוכנים לפי פלטפורמה, כך שהמילה זהה יכולה לתאר אפשרויות שונות. התחל בשאלה אחת: **מי שולט בתזמור ובסביבת הריצה — מיקרוסופט או אתה?** תזמור פירושו לקבוע מה קורה הלאה: לקרוא למודל, להשתמש בכלי או להסמיך עבודה. סביבת הריצה היא הסביבה שמבצעת את אותם צעדים.

שמור את השאלה הזו נפרדת מסוגי הסוכנים המבוססים על התנהגות בשיעור 01. עוזר נסיעות מבוסס מטרה עשוי להשתמש בכמה פלטפורמות מיקרוסופט שונות. כאן, אתה בוחר כיצד לבנות ולהפעיל אותו, לא משנה את המטרה שלו. קודם כל החלט כמה מהביצוע של הסוכן אתה צריך לבעלות, ואז השווה בין אפשרויות הפלטפורמה.

### Microsoft 365 Copilot

אם המשתמשים שלך עובדים ב-Microsoft 365 Copilot, בחר בין הרחבת מנוע Copilot עצמו לחיבור סוכן עם המנוע שלו. שתי הגישות יכולות למקם סוכן במקום שבו אנשים עובדים; ההבדל החשוב הוא מי שולט במודלים ובתזמור שלו.

| סוג | מה זה | מי מפעיל את זה | בנייה עם |
| --- | --- | --- | --- |
| סוכן דקלרטיבי | מוסיף את ההוראות, הידע והפעולות שלך למאחר תזמור ומודלים של Copilot. יורש את דרישות האבטחה, התאימות וה-AI האחראי של Microsoft 365. | מיקרוסופט מפעילה את המנוע ב-Microsoft 365. אין שירות אחסון נוסף לסוכן. | Agent Builder או Copilot Studio; Work IQ Dev Tools היא ההמלצה הנוכחית לתרחישי קוד מקצועיים נתמכים. |
| סוכן עם מנוע מותאם אישית | מאפשר לך לבחור מודלים, תזמור, ידע וכישורים לתרחישים מורכבים, אוטונומיים או בין-סוכניים. | המנוע הנבחר שלך פועל מחוץ לתזמור המובנה של Copilot. פתרונות מותאמים דורשים אחסון מחוץ ל-Microsoft 365; Copilot Studio מספקת אפשרות מנוהלת. | Copilot Studio, Microsoft 365 Agents SDK/Toolkit, Microsoft Agent Framework. |

אל תבחר רק לפי האפליקציה שבה הסוכן מופיע. חוויית Teams או Outlook אינה בהכרח סוכן דקלרטיבי. אם אתה צריך מודלים ותזמור משלך מאחורי החוויה, שקול סוכן עם מנוע מותאם אישית במקום זאת. עם מנוע מותאם אישית, אתה גם אחראי להבטיח שהפתרון שלך עומד בדרישות האבטחה, התאימות ו-AI האחראי.

### שירות סוכן Foundry של מיקרוסופט

ב-Azure, שירות סוכן Foundry מציע בחירה דומה בין הגדרה לקוד. בחר סוכן הוראות כשהוראות, מודל וכלים מתארים את מה שאתה צריך. בחר סוכן מאוחסן כשהאפליקציה שלך צריכה לספק את המסגרת וההתזמור.

| סוג | מה זה | מי מפעיל את זה | מתי לבחור בו |
| --- | --- | --- | --- |
| סוכן הוראות | קונפיגורציה בגרסה של מודל, הוראות וכלים, שנקרא דרך Responses API. | Foundry מנהלת את התזמור וסביבת הריצה. | רוצה את הנתיב המהיר ביותר בלי לפרוס קוד תזמור. |
| סוכן הוראות מבוסס קול | סוכן קול בזמן אמת שמחובר דרך Voice Live. | Foundry מנהלת תזמור קול. | אתה צריך אינטראקציות מדוברות בלי לארח תזמור קול. |
| סוכן מאוחסן | הקוד והמסגרת שלך, כגון Microsoft Agent Framework או LangGraph, הרצים במכולה. | אתה הבעלים של הלוגיקה של הסוכן; Foundry מספקת את נקודת הקצה, זהות, מידור וניטור. | אתה צריך מסגרת משלך, מצב, middleware, או תזמור מרובה סוכנים. זהו נתיב הפריסה לקוד Agent Framework בקורס. |

קריאה ל-Foundry אינה דורשת סוכן שמור. קרא ישירות ל-Responses API אם האפליקציה שלך מספקת את המודל, ההוראות והכלים בכל בקשה. שמור על אפשרות זו נפרדת מסוכן הוראות שמור: הגדרת הסוכן נמצאת באפליקציה שלך ולא במשאב סוכן Foundry בגרסה.

> [!NOTE]
> זרימות עבודה דקלרטיביות של Foundry (תצוגה מקדימה) הוסרו ב-1 בדצמבר 2026. השתמש בתזמור מבוסס קוד עם Microsoft Agent Framework במקום זאת. הסרה זו אינה משפיעה על תזמור מבוסס קוד בסוכנים מאוחסנים. ראה את [ההנחיות למיגרציה של זרימות עבודה](https://learn.microsoft.com/azure/foundry/how-to/develop/vs-code-agents-workflow-low-code).

### מסגרת Microsoft Copilot — סביבת ריצה, לא סוג סוכן חדש

המסגרת היא המנוע סביב המודל שמריץ את לולאת הסוכן. ה**מסגרת Microsoft Copilot (תצוגה מקדימה)** מחליטה את הצעד הבא בזמן הריצה, קוראת לכלים, מיישמת כישורים, עובדת עם קבצים בסנדבוקס ומסמיכה משימות לתת-סוכנים. מיקרוסופט מפעילה את הלולאה והסנדבוקס; אתה מספק את הידע, הכישורים והכלים.

**ב-Foundry (תצוגה מקדימה ציבורית)**, שהוכרזה ב-28 באוקטובר 2026, המסגרת היא סביבת ריצה אופציונלית לסוכני הוראות. המשאב שלך נשאר סוכן הוראות, ואתה עדיין מפעיל אותו דרך Responses API. בחירת סביבת ריצה זו אינה הופכת את הסוכן שלך לסוכן מאוחסן.

היא מוסיפה כלים מובנים למערכת קבצים, שורת פקודה, אחזור ווב, וכלי תת-סוכנים, לצד כלי MCP נתמכים וכישורים ניתנים לשימוש חוזר, הארוזים כתיקיות עם `SKILL.md`. כל שיחה מקבלת סביבת עבודה מבודדת נפרדת. קשר את הרעיון הזה ל[הנדסת הקשר בשיעור 12](../12-context-engineering/README.md): כישורים נותנים לסוכן פרוצדורות ניתנות לשימוש חוזר והקשר תומך בעבודתו.

**ב-Copilot Studio (תצוגה מקדימה)**, המסגרת היא חלופה למסגרת הסטנדרטית. תאר את הסוכן בשפה טבעית במקום לנסח נושאי שיחה מפורשים. כישורים מחליפים כלי הוראות, ווים מחליפים נושאים, ומפרש קוד מובנה. זיכרון (תצוגה מקדימה) מוסיף הקשר מאינטרקציות קודמות; עיין ב[שיעור 13](../13-agent-memory/README.md) למושגי זיכרון בסיסיים. בנייה, בדיקה, הערכה ושימוש בסוכנים אלה עשויים לצרוך קרדיטים של Copilot דרך חיוב מבוסס שימוש.

בדוק את גבולות התצוגות המקדימות לפני הבחירה. ב-Foundry, בחר במסגרת רק בעת יצירת הסוכן; אינך יכול להחליף סוכן קיים, ו-bring-your-own-model אינו נתמך. ב-Copilot Studio, גם אתה בוחר ביצירה, אך התיעוד הנוכחי תומך ביצירת סוכן מופעל במסגרת ממסגרת סטנדרטית; העברה חזרה אינה נתמכת. אל תסיק שהפלטפורמות זהות מבחינת אפשרויות המיגרציה. מיקרוסופט אינה ממליצה על תצוגת המקדימה של המסגרת Foundry לעומסי עבודה בייצור.

### איזו לבחור?

> ש: הסוכן שלי חי ב-Teams או ב-Outlook, ואני רוצה שמיקרוסופט תפעיל הכול.
>
> ת: בחר סוכן דקלרטיבי המשתמש במנוע Microsoft 365 Copilot.

> ש: אני רוצה את הסוכן המנוהל המהיר ביותר ב-Azure.
>
> ת: התחל עם סוכן הוראות Foundry.

> ש: סוכן ההוראות שלי צריך עבודה רב-שלבית עם קבצים, כלים וכישורים, ותצוגת המקדימה מקובלת.
>
> ת: שקול סוכן הוראות עם מסגרת Microsoft Copilot (תצוגה מקדימה).

> ש: אני צריך מסגרת, מצב, middleware או תזמור רב-סוכני משל עצמי.
>
> ת: בחר סוכן מאוחסן של Foundry.

> ש: אני צריך מודלים ותזמור משל עצמי, אבל המשתמשים פוגשים את הסוכן ב-Microsoft 365 Copilot.
>
> ת: בחר סוכן עם מנוע מותאם אישית.

כלל אצבע: **רוצה שמיקרוסופט תנהל את המוח? סוכן דקלרטיבי או הוראות. צריך להיות הבעלים של המוח? מנוע מותאם אישית או סוכן מאוחסן.** כאן, "מוח" פירושו תזמור, לא רק בחירת מודל.

### בדיקת ידע

**1. האם מסגרת Microsoft Copilot היא סוג סוכן חדש?**

<details>
<summary>תשובה</summary>

לא. זו בחירת סביבת ריצה; סוכן הוראות Foundry נשאר סוכן הוראות.
</details>

**2. איזה סוג סוכן Foundry מפעיל קוד Microsoft Agent Framework?**

<details>
<summary>תשובה</summary>

סוכן מאוחסן.
</details>

**3. איזה סוג סוכן Microsoft 365 משתמש במאחר התזמור של Copilot?**

<details>
<summary>תשובה</summary>

סוכן דקלרטיבי.
</details>

## האם אני יכול לשלב את כלי האקוסיסטם הקיימים שלי ב-Azure ישירות, או שצריך פתרונות עצמאיים?

התשובה היא כן, אתה יכול לשלב את כלי האקוסיסטם הקיימים שלך ב-Azure ישירות עם Microsoft Foundry Agent Service במיוחד, משום שהיא נבנתה לעבוד ללא תקלות עם שירותי Azure אחרים. אפשר למשל לשלב Bing, Azure AI Search, ו-Azure Functions. יש גם אינטגרציה עמוקה עם Microsoft Foundry.

מסגרת Microsoft Agent Framework משתלבת גם עם שירותי Azure דרך `FoundryChatClient` וזהות Azure, ומאפשרת לך לקרוא לשירותי Azure ישירות מכלי הסוכן שלך.

## דוגמאות קוד

- Python: [Agent Framework (Microsoft Foundry)](./code_samples/02-python-agent-framework.ipynb)
- Python: [Agent Framework (Azure OpenAI Responses API)](./code_samples/02-python-agent-framework-azure-openai.ipynb)
- .NET: [Agent Framework](./code_samples/02-dotnet-agent-framework.md)

## יש לך עוד שאלות על מסגרות סוכני AI?

הצטרף ל-[Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) לפגוש לומדים אחרים, להשתתף בשעות משרד ולקבל מענה על שאלותיך לגבי סוכני AI.

## מקורות

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">סקירת Microsoft Agent Framework</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview" target="_blank">השוואת סוכנים דקלרטיביים ומנועים מותאמים אישית של Microsoft 365 Copilot</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/overview" target="_blank">סקירת שירות סוכן Foundry של מיקרוסופט</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents" target="_blank">סוכני הוראות ב-Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness" target="_blank">שימוש במסגרת Microsoft Copilot עם סוכני הוראות (תצוגה מקדימה)</a>
- <a href="https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/" target="_blank">הכרזת מסגרת Microsoft Copilot ב-Foundry (28 באוקטובר 2026)</a>
- <a href="https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/overview" target="_blank">מסגרת Microsoft Copilot ב-Copilot Studio (תצוגה מקדימה)</a>

## שיעור קודם

[הקדמה לסוכני AI ומקרי שימוש](../01-intro-to-ai-agents/README.md)

## שיעור הבא

[הבנת תבניות עיצוב סוכן](../03-agentic-design-patterns/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->