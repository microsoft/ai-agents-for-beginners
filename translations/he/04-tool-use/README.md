[![איך לתכנן סוכני AI טובים](../../../translated_images/he/lesson-4-thumbnail.546162853cb3daff.webp)](https://youtu.be/vieRiPRx-gI?si=cEZ8ApnT6Sus9rhn)

> _(לחצו על התמונה למעלה כדי לצפות בסרטון של השיעור)_

# תבנית העיצוב לשימוש בכלים

כלים מעניינים משום שהם מאפשרים לסוכני AI מגוון רחב יותר של יכולות. במקום שלסוכן תהיה קבוצה מוגבלת של פעולות שהוא יכול לבצע, הוספת כלי מאפשרת לו לבצע מגוון רחב של פעולות. בפרק זה נבחן את תבנית העיצוב לשימוש בכלים, המתארת כיצד סוכני AI יכולים להשתמש בכלים מסוימים כדי להשיג את מטרותיהם.

## מבוא

בשיעור זה ננסה לענות על השאלות הבאות:

- מהי תבנית העיצוב לשימוש בכלים?
- לאילו מקרי שימוש אפשר ליישם אותה?
- מהם הרכיבים/אבני הבניין הדרושים ליישום תבנית העיצוב?
- מהם השיקולים המיוחדים לשימוש בתבנית העיצוב לשימוש בכלים כדי לבנות סוכני AI אמינים?

## יעדי למידה

לאחר השלמת השיעור הזה, תוכלו:

- להגדיר את תבנית העיצוב לשימוש בכלים ואת מטרתה.
- לזהות מקרי שימוש שבהם ניתן ליישם את תבנית העיצוב לשימוש בכלים.
- להבין את הרכיבים המרכזיים הדרושים ליישום תבנית העיצוב.
- לזהות שיקולים להבטחת אמינותם של סוכני AI המשתמשים בתבנית עיצוב זו.

## מהי תבנית העיצוב לשימוש בכלים?

תבנית **העיצוב לשימוש בכלים** מתמקדת בהענקת היכולת ל-LLMs לקיים אינטראקציה עם כלים חיצוניים כדי להשיג מטרות מסוימות. כלים הם קוד שסוכן יכול להריץ כדי לבצע פעולות. כלי יכול להיות פונקציה פשוטה, כגון מחשבון, או קריאה ל-API של שירות צד שלישי, כגון חיפוש מחירי מניות או תחזית מזג אוויר. בהקשר של סוכני AI, כלים מיועדים להפעלה על ידי סוכנים בתגובה ל **קריאות לפונקציות שנוצרו על ידי המודל**.

## לאילו מקרי שימוש אפשר ליישם אותה?

סוכני AI יכולים להיעזר בכלים כדי לבצע משימות מורכבות, לאחזר מידע או לקבל החלטות. תבנית העיצוב לשימוש בכלים משמשת לעיתים קרובות בתרחישים הדורשים אינטראקציה דינמית עם מערכות חיצוניות, כגון מסדי נתונים, שירותי אינטרנט או מפרשי קוד. יכולת זו שימושית למגוון מקרי שימוש, ובהם:

- **אחזור מידע דינמי:** סוכנים יכולים לשלוח שאילתות לממשקי API חיצוניים או למסדי נתונים כדי לאחזר נתונים עדכניים (לדוגמה, שליחת שאילתה למסד נתונים של SQLite לצורך ניתוח נתונים, אחזור מחירי מניות או מידע על מזג האוויר).
- **ביצוע ופרשנות של קוד:** סוכנים יכולים להריץ קוד או סקריפטים כדי לפתור בעיות מתמטיות, להפיק דוחות או לבצע סימולציות.
- **אוטומציה של תהליכי עבודה:** אוטומציה של תהליכי עבודה חוזרים או מרובי שלבים באמצעות שילוב כלים כמו מתזמני משימות, שירותי דוא״ל או צינורות נתונים.
- **תמיכת לקוחות:** סוכנים יכולים לקיים אינטראקציה עם מערכות CRM, פלטפורמות לניהול פניות או מאגרי ידע כדי לפתור שאלות של משתמשים.
- **יצירה ועריכה של תוכן:** סוכנים יכולים להיעזר בכלים כמו בודקי דקדוק, מסכמי טקסט או מעריכים של בטיחות תוכן כדי לסייע במשימות יצירת תוכן.

## מהם הרכיבים/אבני הבניין הדרושים ליישום תבנית העיצוב לשימוש בכלים?

אבני בניין אלה מאפשרות לסוכן ה-AI לבצע מגוון רחב של משימות. נבחן את הרכיבים המרכזיים הדרושים ליישום תבנית העיצוב לשימוש בכלים:

- **סכימות/של פונקציות/כלים**: הגדרות מפורטות של הכלים הזמינים, כולל שם הפונקציה, מטרתה, הפרמטרים הנדרשים והפלטים הצפויים. סכימות אלה מאפשרות ל-LLM להבין אילו כלים זמינים וכיצד לבנות בקשות תקינות.

- **לוגיקת ביצוע פונקציות**: קובעת כיצד ומתי מופעלים כלים, בהתאם לכוונת המשתמש ולהקשר השיחה. היא עשויה לכלול מודולי תכנון, מנגנוני ניתוב או זרימות מותנות שקובעים באופן דינמי את השימוש בכלים.

- **מערכת לטיפול בהודעות**: רכיבים המנהלים את זרימת השיחה בין קלטי המשתמש, תגובות ה-LLM, קריאות לכלים ופלטי הכלים.

- **מסגרת לשילוב כלים**: תשתית המחברת את הסוכן לכלים שונים, בין אם מדובר בפונקציות פשוטות ובין אם בשירותים חיצוניים מורכבים.

- **טיפול בשגיאות ובדיקת תקינות**: מנגנונים לטיפול בכשלים בביצוע כלים, לאימות פרמטרים ולניהול תגובות בלתי צפויות.

- **ניהול מצב**: עוקב אחר הקשר השיחה, אינטראקציות קודמות עם כלים ונתונים מתמידים כדי להבטיח עקביות לאורך אינטראקציות מרובות תורות.

כעת נבחן את קריאות/הפונקציות לכלים ביתר פירוט.
 
### פונקציות/קריאה לכלים

קריאה לפונקציה היא הדרך העיקרית שבה מאפשרים למודלי שפה גדולים (‏LLMs) לקיים אינטראקציה עם כלים. לעיתים קרובות תראו שימוש לסירוגין במונחים 'Function' ו-'Tool', משום ש'פונקציות' (הם בלוקים של קוד רב-פעמי) הם ה'כלים' שבהם משתמשים סוכנים לביצוע משימות. כדי להפעיל את קוד הפונקציה, על LLM להשוות בין בקשת המשתמש לתיאור הפונקציה. לשם כך נשלחת ל-LLM סכימה המכילה תיאורים של כל הפונקציות הזמינות. לאחר מכן ה-LLM בוחר את הפונקציה המתאימה ביותר למשימה ומחזיר את שמה ואת הארגומנטים שלה. הפונקציה שנבחרה מופעלת, התגובה שלה נשלחת בחזרה ל-LLM, והוא משתמש במידע כדי להשיב לבקשת המשתמש.

כדי שמפתחים יוכלו לממש קריאות לפונקציות עבור סוכנים, נדרשים:

1. מודל LLM שתומך בקריאות לפונקציות
2. סכימה המכילה תיאורי פונקציות
3. הקוד של כל פונקציה המתוארת

נשתמש בדוגמה של קבלת השעה הנוכחית בעיר כדי להמחיש:

1. **אתחול של LLM שתומך בקריאות לפונקציות:**

    לא כל המודלים תומכים בקריאות לפונקציות, לכן חשוב לבדוק שה-LLM שבו אתם משתמשים אכן תומך בכך.     <a href="https://learn.microsoft.com/azure/ai-services/openai/how-to/function-calling" target="_blank">Azure OpenAI</a> תומך בקריאות לפונקציות. נוכל להתחיל באתחול לקוח OpenAI מול Azure OpenAI **Responses API** (היציב `/openai/v1/` endpoint — אין צורך ב `api_version` הנדרש). 

    ```python
    # Initialize the OpenAI client for Azure OpenAI (Responses API, v1 endpoint)
    client = OpenAI(
        base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
    )
    deployment_name = os.environ["AZURE_OPENAI_DEPLOYMENT"]
    ```

1. **יצירת סכימת פונקציה**:

    בשלב הבא נגדיר סכימת JSON המכילה את שם הפונקציה, תיאור של פעולתה ואת השמות והתיאורים של פרמטרי הפונקציה.
    לאחר מכן נעביר את הסכימה הזו ללקוח שיצרנו קודם, יחד עם בקשת המשתמש למצוא את השעה בסן פרנסיסקו. חשוב לציין ש **קריאה לכלי** היא מה שמוחזר, **ולא** התשובה הסופית לשאלה. כפי שצוין קודם, ה-LLM מחזיר את שם הפונקציה שבחר למשימה ואת הארגומנטים שיועברו אליה.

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
  
1. **קוד הפונקציה הנדרש לביצוע המשימה:**

    כעת, לאחר שה-LLM בחר איזו פונקציה יש להריץ, יש לממש ולהריץ את הקוד שמבצע את המשימה.
    נוכל לממש ב-Python את הקוד לקבלת השעה הנוכחית. נצטרך גם לכתוב קוד לחילוץ השם והארגומנטים מתוך response_message כדי לקבל את התוצאה הסופית.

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

קריאות לפונקציות עומדות בלב רוב, אם לא כל, תבניות העיצוב לשימוש בכלים של סוכנים, אך לפעמים מימוש שלהן מאפס עשוי להיות מאתגר.
כפי שלמדנו ב [שיעור 2](../../../02-explore-agentic-frameworks) מסגרות עבודה לסוכנים מספקות אבני בניין מוכנות מראש ליישום שימוש בכלים.
 
## דוגמאות לשימוש בכלים עם מסגרות עבודה לסוכנים

הנה כמה דוגמאות לאופן שבו אפשר ליישם את תבנית העיצוב לשימוש בכלים באמצעות מסגרות עבודה שונות לסוכנים:

### Microsoft Agent Framework

<a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Microsoft Agent Framework</a> היא מסגרת AI בקוד פתוח לבניית סוכני AI. היא מפשטת את תהליך השימוש בקריאות לפונקציות בכך שהיא מאפשרת להגדיר כלים כפונקציות Python עם ה- `@tool` decorator. המסגרת מטפלת בתקשורת הלוך ושוב בין המודל לקוד שלכם. היא גם מספקת גישה לכלים מוכנים מראש כמו File Search ו-Code Interpreter באמצעות `FoundryChatClient`.

התרשים הבא ממחיש את תהליך הקריאה לפונקציה באמצעות Microsoft Agent Framework:

![קריאה לפונקציה](../../../translated_images/he/functioncalling-diagram.a84006fc287f6014.webp)

ב-Microsoft Agent Framework, מגדירים כלים כפונקציות עם decorator. נוכל להמיר את `get_current_time` הפונקציה שראינו קודם לכלי באמצעות ה- `@tool` decorator. המסגרת תבצע סריאליזציה אוטומטית של הפונקציה והפרמטרים שלה, ותיצור את הסכימה שתישלח ל-LLM.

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

כלים לא חייבים להיות פונקציות בקוד שלכם. שרת התומך ב-Model Context Protocol (‏MCP, שנלמד ב [שיעור 11](../11-agentic-protocols/README.md)) מפרסם את הכלים שלו יחד עם הסכימות שלהם, והמסגרת יכולה לטעון אותם באותו אופן שבו היא מבצעת סריאליזציה של פונקציה עם decorator. `MCPStreamableHTTPTool` מתחברת לשרת כזה באמצעות HTTP, קוראת את סכימות הכלים ומציעה אותן למודל לצד כלים מקומיים.

הדוגמה הבאה משתמשת בשרת חיפוש האינטרנט שמתארח על ידי <a href="https://keenable.ai" target="_blank">Keenable</a>. אפשר להשתמש בו בחינם ללא חשבון או מפתח API (הבקשות מוגבלות בקצב לכל כתובת IP), ולכן פרטי הגישה היחידים הדרושים לכם הם אלה של המודל. כמו בכל כלי מרוחק, השאילתות שהמודל מנסח נשלחות לשרת הזה.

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

השרת מפרסם שני כלים, `search_web_pages` ו `fetch_page_content`. כששאלה דורשת מידע עדכני, המודל קורא ל `search_web_pages`, מקבל כותרות, כתובות URL וקטעי טקסט, ומנסח את תשובתו על סמך המידע הזה, באותו מחזור כמו ב `get_current_time` דוגמה שלמעלה.
  
### Microsoft Foundry Agent Service

[Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) הוא שירות מנוהל, ולא מסגרת עבודה נוספת לסוכנים. חשוב היכן הכלי רץ: Foundry מריץ כלים מתארחים כגון Code Interpreter, ואילו על היישום שלכם להריץ קריאה לפונקציה מותאמת אישית ולהחזיר את התוצאה שלה. שיחה יכולה לאחסן את ההיסטוריה לאורך תורות; אין צורך ב-thread/run API הקלאסי.

דמיינו אנליסט מכירות ב-Contoso. פונקציה מקומית יכולה לאחזר נתוני מכירות מורשים. לאחר מכן, כלי מתארח יכול לנתח את הנתונים האלה בלי להריץ קוד שנוצר על ידי המודל בתחנת העבודה של האנליסט.

![השירות בפעולה](../../../translated_images/he/agent-service-in-action.34fb465c9a84659e.webp)

הדוגמה הבאה מבודדת את שלב הניתוח באמצעות נתונים סינתטיים. היא קוראת ישירות ל-Responses API של הפרויקט, בלי ליצור סוכן מתמיד. [Code Interpreter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/code-interpreter) דורש מודל ואזור נתמכים, ועלול לגרור חיוב נפרד עבור מכל. הוא **אינו** נדרש עבור מחברת השיעור.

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

## מהם השיקולים המיוחדים לשימוש בתבנית העיצוב לשימוש בכלים כדי לבנות סוכני AI אמינים?

חשש נפוץ בנוגע ל-SQL שנוצר באופן דינמי על ידי LLMs הוא אבטחה, ובפרט הסיכון להזרקת SQL או לפעולות זדוניות, כגון מחיקה או שינוי של מסד הנתונים. אף שהחששות האלה מוצדקים, ניתן לצמצם אותם ביעילות באמצעות הגדרה נכונה של הרשאות הגישה למסד הנתונים. ברוב מסדי הנתונים, הדבר כרוך בהגדרת מסד הנתונים לקריאה בלבד. בשירותי מסדי נתונים כמו PostgreSQL או Azure SQL, יש להקצות ליישום תפקיד (‏SELECT) לקריאה בלבד.

הרצת היישום בסביבה מאובטחת משפרת עוד יותר את ההגנה. בתרחישים ארגוניים, נתונים נשלפים בדרך כלל ממערכות תפעוליות ועוברים טרנספורמציה למסד נתונים לקריאה בלבד או למחסן נתונים עם סכימה ידידותית למשתמש. גישה זו מבטיחה שהנתונים מאובטחים ומותאמים לביצועים ולנגישות, ושהיישום מקבל גישה מוגבלת לקריאה בלבד.

## קודי דוגמה

השלימו את הגדרת [מחברת Foundry](../00-course-setup/README.md#verify-your-setup). מחברת ה-Python משתמשת בפונקציות כלים מקומיות; אין צורך בשרת כלים מרוחק או במפתח API של המודל.

- Python: [‏Agent Framework](./code_samples/04-python-agent-framework.ipynb)
- .NET: [‏Agent Framework](./code_samples/04-dotnet-agent-framework.md)

## יש לכם שאלות נוספות על תבניות העיצוב לשימוש בכלים?

הצטרפו ל [שרת Discord של Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) כדי לפגוש לומדים אחרים, להשתתף בשעות קבלה ולקבל תשובות לשאלות שלכם על סוכני AI.

## משאבים נוספים

- <a href="https://microsoft.github.io/build-your-first-agent-with-azure-ai-agent-service-workshop/" target="_blank">סדנת Azure AI Agents Service</a>
- <a href="https://github.com/Azure-Samples/contoso-creative-writer/tree/main/docs/workshop" target="_blank">סדנת Contoso Creative Writer Multi-Agent</a>
- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">סקירה כללית של Microsoft Agent Framework</a>

## בדיקת עשן של הסוכן (אופציונלי)

לאחר שתלמדו לפרוס סוכנים ב [שיעור 16](../16-deploying-scalable-agents/README.md), תוכלו לבצע בדיקת עשן לסוכן של השיעור הזה `TravelToolAgent` (האם הוא עדיין קורא לכלים שלו ועונה?) באמצעות [`tests/lesson-04-smoke-tests.json`](../../../tests/lesson-04-smoke-tests.json). ראו [`tests/README.md`](../tests/README.md) כיצד להריץ אותו.

## השיעור הקודם

[הבנת תבניות עיצוב אג'נטיות](../03-agentic-design-patterns/README.md)

## השיעור הבא

[RAG אג'נטי](../05-agentic-rag/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->