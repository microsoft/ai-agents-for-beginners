[![איך לתכנן סוכני בינה מלאכותית טובים](../../../translated_images/he/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(לחצו על התמונה למעלה כדי לצפות בסרטון של השיעור הזה)_

# דפוס התכנון של שימוש בכלים

כלים מעניינים משום שהם מאפשרים לסוכני בינה מלאכותית מגוון רחב יותר של יכולות. במקום שהסוכן יוכל לבצע רק קבוצה מוגבלת של פעולות, הוספת כלי מאפשרת לו לבצע מגוון רחב של פעולות. בפרק הזה נבחן את דפוס התכנון של שימוש בכלים, שמתאר כיצד סוכני בינה מלאכותית יכולים להשתמש בכלים מסוימים כדי להשיג את מטרותיהם.

## מבוא

בשיעור הזה ננסה לענות על השאלות הבאות:

- מהו דפוס התכנון של שימוש בכלים?
- לאילו מקרי שימוש אפשר ליישם אותו?
- מהם הרכיבים/אבני הבניין הדרושים ליישום דפוס התכנון?
- אילו שיקולים מיוחדים יש להביא בחשבון כשמשתמשים בדפוס התכנון של שימוש בכלים כדי לבנות סוכני בינה מלאכותית אמינים?

## מטרות הלמידה

לאחר השלמת השיעור הזה תוכלו:

- להגדיר את דפוס התכנון של שימוש בכלים ואת מטרתו.
- לזהות מקרי שימוש שבהם ניתן ליישם את דפוס התכנון של שימוש בכלים.
- להבין את הרכיבים העיקריים הדרושים ליישום דפוס התכנון.
- לזהות שיקולים להבטחת אמינותם של סוכני בינה מלאכותית המשתמשים בדפוס התכנון הזה.

## מהו דפוס התכנון של שימוש בכלים?

דפוס התכנון של **שימוש בכלים** מתמקד בהקניית היכולת ל־LLM ליצור אינטראקציה עם כלים חיצוניים כדי להשיג מטרות מסוימות. כלים הם קוד שסוכן יכול להריץ כדי לבצע פעולות. כלי יכול להיות פונקציה פשוטה, כמו מחשבון, או קריאה ל־API של שירות צד שלישי, כמו שירות לבדיקת מחירי מניות או תחזית מזג האוויר. בהקשר של סוכני בינה מלאכותית, הכלים מיועדים להרצה בידי סוכנים בתגובה ל־ **קריאות לפונקציות שנוצרו על ידי המודל**.

## לאילו מקרי שימוש אפשר ליישם את הדפוס?

סוכני בינה מלאכותית יכולים להיעזר בכלים כדי לבצע משימות מורכבות, לאחזר מידע או לקבל החלטות. דפוס התכנון של שימוש בכלים נפוץ בתרחישים הדורשים אינטראקציה דינמית עם מערכות חיצוניות, כגון מסדי נתונים, שירותי אינטרנט או מפרשי קוד. יכולת זו שימושית למגוון מקרי שימוש, ובהם:

- **אחזור מידע דינמי:** סוכנים יכולים לבצע שאילתות מול APIs חיצוניים או מסדי נתונים כדי לקבל נתונים עדכניים (לדוגמה, ביצוע שאילתות מול מסד נתונים של SQLite לצורך ניתוח נתונים, אחזור מחירי מניות או מידע על מזג האוויר).
- **הרצה ופירוש של קוד:** סוכנים יכולים להריץ קוד או סקריפטים כדי לפתור בעיות מתמטיות, ליצור דוחות או לבצע סימולציות.
- **אוטומציה של תהליכי עבודה:** אוטומציה של תהליכי עבודה חוזרים או מרובי שלבים באמצעות שילוב כלים כמו מתזמני משימות, שירותי דואר אלקטרוני או צינורות נתונים.
- **תמיכת לקוחות:** סוכנים יכולים ליצור אינטראקציה עם מערכות CRM, פלטפורמות לניהול פניות או מאגרי ידע כדי לפתור שאלות של משתמשים.
- **יצירה ועריכה של תוכן:** סוכנים יכולים להיעזר בכלים כמו בודקי דקדוק, מסכמי טקסט או מעריכים של בטיחות תוכן כדי לסייע במשימות של יצירת תוכן.

## מהם הרכיבים/אבני הבניין הדרושים ליישום דפוס התכנון של שימוש בכלים?

אבני הבניין האלה מאפשרות לסוכן הבינה המלאכותית לבצע מגוון רחב של משימות. נבחן את הרכיבים העיקריים הדרושים ליישום דפוס התכנון של שימוש בכלים:

- **סכמות/פונקציות וכלים**: הגדרות מפורטות של הכלים הזמינים, כולל שם הפונקציה, מטרתה, הפרמטרים הנדרשים והפלטים הצפויים. הסכמות האלה מאפשרות ל־LLM להבין אילו כלים זמינים וכיצד ליצור בקשות תקינות.

- **לוגיקת ביצוע של פונקציות**: קובעת כיצד ומתי מופעלים כלים בהתאם לכוונת המשתמש ולהקשר השיחה. הדבר עשוי לכלול מודולים לתכנון, מנגנוני ניתוב או זרימות מותנות שקובעות באופן דינמי את השימוש בכלים.

- **מערכת לטיפול בהודעות**: רכיבים המנהלים את זרימת השיחה בין קלט המשתמש, תגובות ה־LLM, קריאות לכלים ופלטי הכלים.

- **מסגרת לשילוב כלים**: תשתית שמחברת את הסוכן לכלים שונים, בין אם מדובר בפונקציות פשוטות ובין אם בשירותים חיצוניים מורכבים.

- **טיפול בשגיאות ואימות**: מנגנונים לטיפול בכשלים בהרצת כלים, לאימות פרמטרים ולניהול תגובות בלתי צפויות.

- **ניהול מצב**: עוקב אחר ההקשר של השיחה, אינטראקציות קודמות עם כלים ונתונים מתמשכים, כדי להבטיח עקביות לאורך אינטראקציות מרובות תורות.

כעת נבחן את/קריאות לפונקציות ולכלים בפירוט.
 
### קריאות/לפונקציות ולכלים

קריאה לפונקציות היא הדרך העיקרית שמאפשרת למודלי שפה גדולים (LLM) לתקשר עם כלים. לעיתים קרובות תראו שמשתמשים במונחים 'פונקציה' ו'כלי' לסירוגין, משום ש'פונקציות' (בלוקים של קוד לשימוש חוזר) הם ה'כלים' שסוכנים משתמשים בהם לביצוע משימות. כדי להריץ את הקוד של פונקציה, ה־LLM צריך להשוות את בקשת המשתמש לתיאור הפונקציה. לשם כך נשלחת ל־LLM סכֵמה הכוללת את התיאורים של כל הפונקציות הזמינות. לאחר מכן ה־LLM בוחר את הפונקציה המתאימה ביותר למשימה ומחזיר את שמה ואת הארגומנטים שלה. הפונקציה שנבחרה מופעלת, התגובה שלה נשלחת בחזרה ל־LLM, והוא משתמש במידע כדי להשיב לבקשת המשתמש.

כדי שמפתחים יוכלו לממש קריאה לפונקציות עבור סוכנים, נדרשים:

1. מודל LLM שתומך בקריאה לפונקציות
2. סכמה הכוללת תיאורים של פונקציות
3. הקוד של כל פונקציה שמתוארת

נשתמש בדוגמה של קבלת השעה הנוכחית בעיר כדי להמחיש זאת:

1. **אתחלו LLM שתומך בקריאה לפונקציות:**

    לא כל המודלים תומכים בקריאה לפונקציות, לכן חשוב לוודא שה־LLM שבו אתם משתמשים אכן תומך בכך.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> תומך בקריאה לפונקציות. נוכל להתחיל באתחול לקוח OpenAI מול Azure OpenAI **Responses API** (נקודת הקצה היציבה `/openai/v1/` — ללא נקודת קצה `api_version` נדרשת). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **יצירת סכמת פונקציה**:

    בשלב הבא נגדיר סכמת JSON שתכלול את שם הפונקציה, תיאור של פעולתה ואת השמות והתיאורים של פרמטרי הפונקציה.
    לאחר מכן נעביר את הסכמה הזאת ללקוח שיצרנו קודם, יחד עם בקשת המשתמש לקבלת השעה בסן פרנסיסקו. חשוב לשים לב שמה שמוחזר הוא **קריאה לכלי** ולא **התשובה הסופית** לשאלה. כפי שצוין קודם, ה־LLM מחזיר את שם הפונקציה שבחר למשימה ואת הארגומנטים שיועברו אליה.

    ```python
    # Function description for the model to read (Responses API flat tool format)
    tools = [
        {
            "type": "function",
            "name": "get_current_time",
            "description": "Get the current time in a given location",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "The city name, e.g. San Francisco",
                    },
                },
                "required": ["location"],
            },
        }
    ]
    ```
   
    ```python
  
    # Initial user message
    messages = [{"role": "user", "content": "What's the current time in San Francisco"}]

    # First API call: Ask the model to use the function
    response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        tool_choice="auto",
        store=False,
    )

    # The Responses API returns tool calls as function_call items in response.output.
    # Append them to the conversation so the model has full context on the next turn.
    messages += response.output

    print("Model's response:")
    print(response.output)
  
    ```

    ```bash
    Model's response:
    [ResponseFunctionToolCall(arguments='{"location":"San Francisco"}', call_id='call_pOsKdUlqvdyttYB67MOj434b', name='get_current_time', type='function_call')]
    ```
  
1. **קוד הפונקציה הדרוש לביצוע המשימה:**

    כעת, לאחר שה־LLM בחר איזו פונקציה יש להריץ, צריך לממש ולהריץ את הקוד שמבצע את המשימה.
    נוכל לממש ב־Python את הקוד לקבלת השעה הנוכחית. נצטרך גם לכתוב קוד שיחלץ את השם ואת הארגומנטים מתוך response_message כדי לקבל את התוצאה הסופית.

    ```python
      def get_current_time(location):
        """Get the current time for a given location"""
        print(f"get_current_time called with location: {location}")  
        location_lower = location.lower()
        
        for key, timezone in TIMEZONE_DATA.items():
            if key in location_lower:
                print(f"Timezone found for {key}")  
                current_time = datetime.now(ZoneInfo(timezone)).strftime("%I:%M %p")
                return json.dumps({
                    "location": location,
                    "current_time": current_time
                })
      
        print(f"No timezone data found for {location_lower}")  
        return json.dumps({"location": location, "current_time": "unknown"})
    ```

     ```python
    # Handle function calls
    tool_calls = [item for item in response.output if item.type == "function_call"]
    if tool_calls:
        for tool_call in tool_calls:
            if tool_call.name == "get_current_time":

                function_args = json.loads(tool_call.arguments)

                time_response = get_current_time(
                    location=function_args.get("location")
                )

                # Return the tool result as a function_call_output item
                messages.append({
                    "type": "function_call_output",
                    "call_id": tool_call.call_id,
                    "output": time_response,
                })
    else:
        print("No tool calls were made by the model.")

    # Second API call: Get the final response from the model
    final_response = client.responses.create(
        model=deployment_name,
        input=messages,
        tools=tools,
        store=False,
    )

    return final_response.output_text
     ```

     ```bash
      get_current_time called with location: San Francisco
      Timezone found for san francisco
      The current time in San Francisco is 09:24 AM.
     ```

קריאה לפונקציות היא לב ליבו של רוב, אם לא כל, התכנון של שימוש בכלים בסוכנים, אך לעיתים המימוש שלה מאפס עשוי להיות מאתגר.
כפי שלמדנו ב [שיעור 2](../../../02-explore-agentic-frameworks) מסגרות עבודה לסוכנים מספקות אבני בניין מוכנות מראש למימוש שימוש בכלים.
 
## דוגמאות לשימוש בכלים עם מסגרות עבודה לסוכנים

הנה כמה דוגמאות למימוש דפוס התכנון של שימוש בכלים באמצעות מסגרות עבודה שונות לסוכנים:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> היא מסגרת עבודה בקוד פתוח לבניית סוכני בינה מלאכותית. היא מפשטת את תהליך השימוש בקריאה לפונקציות בכך שהיא מאפשרת להגדיר כלים כפונקציות Python עם ה־ `@tool` דקורטור. המסגרת מטפלת בתקשורת הלוך ושוב בין המודל לקוד שלכם. היא גם מספקת גישה לכלים מוכנים מראש, כמו File Search ו־Code Interpreter, באמצעות `FoundryChatClient`.

התרשים הבא ממחיש את תהליך הקריאה לפונקציות באמצעות Microsoft Agent Framework:

![קריאה לפונקציות](../../../translated_images/he/functioncalling-diagram.a84006fc287f6014.webp)

ב־Microsoft Agent Framework, הכלים מוגדרים כפונקציות עם דקורטור. נוכל להפוך את ה־ `get_current_time` פונקציה שראינו קודם לכלי באמצעות ה־ `@tool` דקורטור. המסגרת תבצע סריאליזציה אוטומטית של הפונקציה והפרמטרים שלה, ותיצור את הסכמה שתישלח ל־LLM.

```python
import os
from agent_framework import tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

@tool(approval_mode="never_require")
def get_current_time(location: str) -> str:
    """Get the current time for a given location"""
    ...

# Create the client
provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Create an agent and run with the tool
agent = provider.as_agent(name="TimeAgent", instructions="Use available tools to answer questions.", tools=get_current_time)
response = await agent.run("What time is it?")
```

#### כלים משרת MCP

הכלים אינם חייבים להיות פונקציות בקוד שלכם. שרת שתומך ב־Model Context Protocol (MCP, שנלמד עליו ב [שיעור 11](../11-agentic-protocols/README.md)) מפרסם את הכלים שלו יחד עם הסכמות שלהם, והמסגרת יכולה לטעון אותם באותה דרך שבה היא מבצעת סריאליזציה של פונקציה עם דקורטור. `MCPStreamableHTTPTool` מתחבר לשרת כזה באמצעות HTTP, קורא את סכמות הכלים ומציע אותם למודל לצד כלים מקומיים.

הדוגמה שלהלן משתמשת בשרת חיפוש האינטרנט שמתארח על ידי <a href="https://keenable.ai" target="_blank">Keenable</a>. אפשר להשתמש בו בחינם, ללא חשבון או מפתח API (הבקשות מוגבלות לפי כתובת IP), ולכן פרטי ההתחברות היחידים שתצטרכו הם אלה של המודל שלכם. כמו בכל כלי מרוחק, השאילתות שהמודל יוצר נשלחות לשרת הזה.

```python
from agent_framework import MCPStreamableHTTPTool

web_search = MCPStreamableHTTPTool(
    name="Keenable web search",
    url="https://api.keenable.ai/mcp",
)

# Connecting loads the server's tool schemas; the agent decides when to call them
async with web_search:
    agent = provider.as_agent(
        name="ResearchAgent",
        instructions="Use available tools to answer questions.",
        tools=[web_search],
    )
    response = await agent.run("What is new in the latest Python release?")
    print(response.text)
```

השרת מפרסם שני כלים, `search_web_pages` וגם `fetch_page_content`. כששאלה דורשת מידע עדכני, המודל קורא ל־ `search_web_pages`, מקבל כותרות, כתובות URL וקטעי טקסט, וכותב מהם את התשובה — באותה לולאה כמו בדוגמה `get_current_time` שלמעלה.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) הוא שירות מנוהל, לא מסגרת עבודה נוספת לסוכנים. חשוב היכן הכלי רץ: Foundry מריץ כלים מתארחים, כגון Code Interpreter, ואילו על היישום שלכם להריץ קריאה לפונקציה מותאמת אישית ולהחזיר את התוצאה שלה. שיחה יכולה לשמור את ההיסטוריה לאורך תורות; אין צורך ב־thread/וב־run API הקלאסי.

דמיינו אנליסט מכירות ב־Contoso. פונקציה מקומית יכולה לאחזר נתוני מכירות מורשים. לאחר מכן, כלי מתארח יכול לנתח את הנתונים האלה בלי להריץ קוד שנוצר על ידי המודל בתחנת העבודה של האנליסט.

![השירות לסוכנים בפעולה](../../../translated_images/he/agent-service-in-action.34fb465c9a84659e.webp)

הדוגמה הבאה מבודדת את שלב הניתוח באמצעות נתונים סינתטיים. היא קוראת ישירות ל־Responses API של הפרויקט, בלי ליצור סוכן מתמשך. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) דורש מודל ואזור נתמכים, ועשוי להיות כרוך בחיוב נפרד עבור קונטיינר. הוא **אינו** נדרש למחברת של השיעור.

```python
import os

from azure.ai.projects import AIProjectClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()
credential = AzureCliCredential(tenant_id=os.getenv("AZURE_TENANT_ID") or "")
with AIProjectClient(endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"], credential=credential) as project:
    with project.get_openai_client() as client:
        response = client.responses.create(
            model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
            tools=[{"type": "code_interpreter", "container": {"type": "auto"}}],
            input="Use Python to calculate the mean of these quarterly sales figures: 120, 135, 128, 157.",
        )
        print(response.output_text)
```

## אילו שיקולים מיוחדים יש להביא בחשבון כשמשתמשים בדפוס התכנון של שימוש בכלים כדי לבנות סוכני בינה מלאכותית אמינים?

חשש נפוץ בנוגע ל־SQL שנוצר באופן דינמי על ידי LLMs הוא אבטחה, ובפרט הסיכון להזרקת SQL או לפעולות זדוניות, כגון מחיקת מסד הנתונים או שינוי שלו. החששות האלה מוצדקים, אך אפשר לצמצם אותם ביעילות באמצעות הגדרה נכונה של הרשאות הגישה למסד הנתונים. ברוב מסדי הנתונים הדבר כולל הגדרת מסד הנתונים לקריאה בלבד. בשירותי מסדי נתונים כמו PostgreSQL או Azure SQL, יש להקצות ליישום תפקיד לקריאה בלבד מסוג (SELECT) .

הרצת היישום בסביבה מאובטחת מגבירה עוד יותר את ההגנה. בתרחישים ארגוניים, נתונים נשלפים בדרך כלל ממערכות תפעוליות ומעובדים למסד נתונים לקריאה בלבד או למחסן נתונים עם סכֵמה ידידותית למשתמש. גישה זו מבטיחה שהנתונים מאובטחים, מותאמים לביצועים ולנגישות, ושגישת היישום מוגבלת לקריאה בלבד.

## קודים לדוגמה

השלימו את [הגדרת מחברת Foundry](../00-course-setup/README.md#verify-your-setup). מחברת Python משתמשת בפונקציות כלים מקומיות; אין צורך בשרת כלים מרוחק או במפתח API של מודל.

- Python: [Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## יש לכם שאלות נוספות על דפוסי התכנון של שימוש בכלים?

הצטרפו לשרת ה־ [Discord של Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) כדי לפגוש לומדים אחרים, להשתתף בשעות קבלה ולקבל תשובות לשאלות שלכם על סוכני בינה מלאכותית.

## משאבים נוספים

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">סדנה בנושא Azure AI Agents Service</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">סדנה בנושא סוכני כתיבה יצירתית מרובים של Contoso</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">סקירה כללית של Microsoft Agent Framework</a>

## בדיקת עשן של הסוכן הזה (רשות)

אחרי שתלמדו לפרוס סוכנים ב [שיעור 16](../16-deploying-scalable-agents/README.md), תוכלו לבצע בדיקת עשן של הסוכן מהשיעור הזה: `TravelToolAgent` (האם הוא עדיין קורא לכלים שלו ומשיב?) באמצעות [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). ראו [`tests/README.md`](../tests/README.md) כיצד להריץ אותו.

## השיעור הקודם

[היכרות עם דפוסי תכנון של סוכנים](../03-agentic-design-patterns/README.md)

## השיעור הבא

[RAG סוכני](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->