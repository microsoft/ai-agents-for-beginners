# חקר מסגרת סוכני Microsoft

![Agent Framework](../../../translated_images/he/lesson-14-thumbnail.90df0065b9d234ee.webp)

### מבוא

השיעור הזה יעסוק ב:

- הבנת מסגרת סוכני Microsoft: תכונות מפתח וערך  
- חקר המושגים המרכזיים במסגרת סוכני Microsoft
- דפוסי MAF מתקדמים: תהליכי עבודה, תיווך וזיכרון

## מטרות לימוד

לאחר השלמת השיעור הזה, תדעו כיצד:

- לבנות סוכני AI מוכנים לייצור באמצעות מסגרת סוכני Microsoft
- להחיל את התכונות המרכזיות של מסגרת סוכני Microsoft על מקרי שימוש סוכניים שלכם
- להשתמש בדפוסים מתקדמים כולל תהליכי עבודה, תיווך ותצפית

## דוגמאות קוד 

דוגמאות קוד ל[מסגרת סוכני Microsoft (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) נמצאות במאגר זה תחת הקבצים `xx-python-agent-framework` ו-`xx-dotnet-agent-framework`.

## הבנת מסגרת סוכני Microsoft

![Framework Intro](../../../translated_images/he/framework-intro.077af16617cf130c.webp)

[מסגרת סוכני Microsoft (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) היא המסגרת המאוחדת של מיקרוסופט לבניית סוכני AI. היא מציעה גמישות לטפל במגוון רחב של מקרי שימוש סוכניים שנראים בסביבות ייצור ומחקר, כולל:

- **תיאום סוכנים סדרתי** במצבים שבהם נדרשים תהליכי עבודה שלב אחרי שלב.
- **תיאום בו-זמני** במצבים בהם סוכנים צריכים להשלים משימות באותו זמן.
- **תיאום צ'אט קבוצתי** במצבים בהם סוכנים יכולים לשתף פעולה יחד על משימה אחת.
- **תיאום העברה** במצבים בהם סוכנים מעבירים ביניהם את המשימה ככל שהמשימות המשניות מושלמות.
- **תיאום מגנטי** במצבים בהם סוכן מנהל יוצר ומעדכן רשימת משימות ומתאם בין סוכנים משניים להשלמת המשימה.

כדי לספק סוכני AI בייצור, ל-MAF יש גם תכונות עבור:

- **תצפית** באמצעות שימוש ב-OpenTelemetry כאשר כל פעולה של סוכן ה-AI כולל קריאת כלים, שלבים בתיאום, זרמי ניתוח ומעקב ביצועים דרך לוחות מחוונים של Microsoft Foundry.
- **אבטחה** על ידי אירוח סוכנים באופן מקורי ב-Microsoft Foundry הכולל בקרות אבטחה כמו גישה מבוססת תפקיד, טיפול בנתונים פרטיים ובטיחות תוכן מובנית.
- **עמידות** כאשר תהליכי סוכנים וזרמי עבודה יכולים להשהות, להמשיך ולהתאושש משגיאות, מה שמאפשר תהליכים ארוכי טווח.
- **בקרה** כאשר תהליכים עם התערבות אדם נתמכים, שבהם משימות מסומנות כדורשות אישור אנושי.

מסגרת סוכני Microsoft מתמקדת גם ביכולת האינטרופרטביליות באמצעות:

- **חוסר תלות בענן** - סוכנים יכולים לפעול במכולות, מקומית ועל פני עננים שונים.
- **חוסר תלות בספק** - סוכנים ניתנים ליצירה דרך ערכות הפיתוח המועדפות עליכם כולל Azure OpenAI ו-OpenAI
- **שילוב תקנים פתוחים** - סוכנים משתמשים בפרוטוקולים כגון Agent-to-Agent (A2A) ו-Model Context Protocol (MCP) לגילוי ושימוש בסוכנים וכלים אחרים.
- **תוספים וקונקטורים** - חיבורים לנתונים ולשירותי זיכרון כגון Microsoft Fabric, SharePoint, Pinecone ו-Qdrant.

נבחן כיצד תכונות אלו מיושמות על כמה מהמושגים המרכזיים במסגרת סוכני Microsoft.

הריצו את קוד מסגרת סוכני Microsoft מקומית, פרסמו אותו כסוכן מאוחסן ב-Microsoft Foundry, או חברו אותו לסוכן מבוסס פרומפט Foundry. שימוש בסוכן מבוסס פרומפט אומר ש-Foundry מנהלת את התיאום של אותו סוכן; פריסה כסוכן מאוחסן פירושה שהקוד שלכם בעל התיאום בזמן ש-Foundry מנהלת את האירוח. עיינו ב[סוגי סוכנים של מיקרוסופט בקצרה בשיעור 02](../../../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) להפרדת הבחירה במסגרת ממרוץ ההפעלה ואירוח.

## מושגים מרכזיים במסגרת סוכני Microsoft

### סוכנים

![Agent Framework](../../../translated_images/he/agent-components.410a06daf87b4fef.webp)

**יצירת סוכנים**

יצירת סוכן נעשית על ידי הגדרת שירות המסקנות (ספק LLM), 
סט הוראות לסוכן ה-AI לעקוב אחריהן, ו-`name` משויך.
התקינו את התלויות של הקורס ולקנפג את פרויקט Microsoft Foundry שלכם
באמצעות [מדריך הגדרת הקורס](../00-course-setup/README.md) לפני הרצת
הדוגמאות הללו.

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

עבור נקודת קצה עצמאית של Azure OpenAI, ראו את [דוגמת Azure OpenAI משיעור 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
אם אתם משתמשים גם ב-OpenAI, הגדירו `OPENAI_API_KEY` בסביבתכם. `OpenAIChatClient`
משתמש ב-Responses API ו-`OpenAIChatCompletionClient` משתמש ב-Chat Completions API.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

עבור נקודת קצה תואמת OpenAI של Chat Completions, ציינו את כתובת הבסיס והדגם.
הדוגמה [MiniMax](https://platform.minimaxi.com/) דורשת גם `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

עבור סוכנים מרוחקים המשתמשים בפרוטוקול A2A, ראו את [דוגמת A2A משיעור 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**הרצת סוכנים**

השתמשו ב-`agent.run()` לתגובה מלאה. לקבלת עדכונים בזמן אמת,
עברו על `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

להרצת כל סוכן קיימות גם אפשרויות להתאמת פרמטרים כמו `max_tokens` שבו הסוכן משתמש, `tools` שהסוכן מסוגל לקרוא לו, ואפילו `model` עצמו שמשמש לסוכן.

זה שימושי במקרים בהם נדרשים דגמים או כלים ספציפיים להשלמת משימת המשתמש.

**כלים**

כלים ניתן להגדיר הן ביצירת הסוכן:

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

וגם בזמן הרצת הסוכן:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**פגישות סוכן**

השתמשו ב-`agent.create_session()` והעבירו את אותה פגישה לכל הרצה כדי לשמור
על מצב השיחה בין סבבים. הרצה ללא פגישה לא משתפת הקשר
עם הרצה מאוחרת יותר.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

אז תוכלו לסרייל את הפגישה כדי לשמור אותה לשימוש מאוחר יותר:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**תיווך סוכן**

סוכנים מתקשרים עם כלים ו-LLM להשלמת משימות משתמש. בתרחישים מסוימים, אנו רוצים לבצע או לעקוב אחרי פעולות ביניהם. תיווך סוכן מאפשר לנו לעשות זאת באמצעות:

*תיווך פונקציה*

תיווך זה מאפשר לבצע פעולה בין הסוכן והפונקציה/הכלי אותו הוא יקרא. דוגמה לשימוש הוא ביצוע רישום בשיחת הפונקציה.

בקוד למטה `next` מגדיר אם התיווך הבא או הפונקציה אמורים להיות נקראים.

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

*תיווך צ'אט*

תיווך זה מאפשר ביצוע או רישום פעולה בין הסוכן ובקשות LLM .

זה כולל מידע חשוב כמו `messages` שנשלחים לשירות ה-AI.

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

**זיכרון סוכן**

כפי שנלמד בשיעור `Agentic Memory`, זיכרון הוא מרכיב חשוב לאפשר לסוכן לפעול בהקשרים שונים. ל-MAF יש כמה סוגי זיכרונות שונים:

*אחסון בזיכרון*

זהו הזיכרון הנשמר בפגישות בזמן ריצת האפליקציה.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*הודעות מתמשכות*

זיכרון זה משמש לאחסון היסטוריית שיחה בין פגישות שונות. הוא מוגדר באמצעות `chat_message_store_factory` :

```python
from agent_framework import ChatMessageStore

# Create a custom message store
def create_message_store():
    return ChatMessageStore()

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a Travel assistant.",
    chat_message_store_factory=create_message_store
)

```

*זיכרון דינמי*

זיכרון זה מתווסף להקשר לפני הרצת סוכנים. זיכרונות אלו יכולים להישמר בשירותים חיצוניים כגון mem0:

```python
from agent_framework.mem0 import Mem0Provider

# Using Mem0 for advanced memory capabilities
memory_provider = Mem0Provider(
    api_key="your-mem0-api-key",
    user_id="user_123",
    application_id="my_app"
)

agent = ChatAgent(
    chat_client=OpenAIChatClient(),
    instructions="You are a helpful assistant with memory.",
    context_providers=memory_provider
)

```

**תצפית סוכן**

תצפית חשובה לבניית מערכות סוכנים אמינות וניתנות לתחזוקה. MAF משתלב עם OpenTelemetry כדי לספק עקיבות ומדידות לתצפית משופרת.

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

MAF מציעה תהליכי עבודה שהן שלבים מוגדרים מראש להשלמת משימה וכוללות סוכני AI כמרכיבים בשלבים אלו.

תהליכי עבודה מורכבים מרכיבים שונים המאפשרים זרימת בקרה טובה יותר. תהליכי עבודה מאפשרים גם **תיאום רב-סוכני** ו**checkpointing** לשמירת מצבי תהליך.

הרכיבים המרכזיים של תהליך עבודה הם:

**מבצעים**

המבצעים מקבלים הודעות קלט, מבצעים את משימותיהם המוקצו, ואז מייצרים הודעת פלט. זה מקדם את תהליך העבודה לקראת השלמת המשימה הגדולה יותר. מבצעים יכולים להיות סוכן AI או לוגיקה מותאמת.

**קצוות**

קצוות משמשים להגדרת זרימת ההודעות בתהליך עבודה. אלה יכולים להיות:

*קצוות ישירים* - חיבורים פשוטים אחד לאחד בין מבצעים:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*קצוות מותנים* - מופעלים לאחר שמתקיים תנאי מסוים. למשל, כשחדרי מלון אינם זמינים, מבצע יכול להציע אפשרויות אחרות.

*קצוות מקרה-מתג* - מנתבים הודעות למבצעים שונים על בסיס תנאים מוגדרים. למשל אם ללקוח טיולים יש גישה עדיפות ומשימותיו יטופלו דרך תהליך עבודה אחר.

*קצוות פיזור* - שולחים הודעה אחת למספר יעדים.

*קצוות איסוף* - אוספים מספר הודעות ממבצעים שונים ושולחים ליעד אחד.

**אירועים**

כדי לספק תצפית טובה יותר לתהליכי עבודה, MAF מציעה אירועים מובנים לביצוע כולל:

- `WorkflowStartedEvent`  - תחילת ביצוע תהליך עבודה
- `WorkflowOutputEvent` - תהליך העבודה מייצר פלט
- `WorkflowErrorEvent` - תהליך העבודה נתקל בשגיאה
- `ExecutorInvokeEvent`  - המבצע מתחיל לעבד
- `ExecutorCompleteEvent`  - המבצע מסיים עיבוד
- `RequestInfoEvent` - מתבצעת בקשה

## דפוסי MAF מתקדמים

הסעיפים לעיל מכסים את המושגים המרכזיים במסגרת סוכני Microsoft. ככל שתבנו סוכנים מורכבים יותר, הנה דפוסי מתקדמים לשקול:

- **הרכבת תיווך**: שרשרת של מטפלי תיווך מרובים (רישום, אימות, הגבלת קצב) באמצעות תיווך פונקציות וצ'אט לשליטה מדויקת בהתנהגות הסוכן.
- **Checkpointing של תהליכי עבודה**: שימוש באירועי תהליך עבודה וסריאליזציה לשמירה והמשך תהליכי סוכן ארוכי טווח.
- **בחירת כלים דינמית**: שילוב RAG על תיאורי כלים עם רישום כלים של MAF להצגה רק של כלים רלוונטיים לשאילתה.
- **העברת סוכנים רב-סוכנית**: שימוש בקצוות תהליך עבודה וניתוב מותנה לתיאום העברות בין סוכנים מתמחים.

## אירוח סוכני LangChain / LangGraph ב-Microsoft Foundry

מסגרת סוכני Microsoft היא **מסגרת-אינטרופרטבילית** — אינכם מוגבלים לסוכנים שנכתבו עם MAF. אם כבר יש לכם סוכן שנבנה עם **LangChain** או **LangGraph**, תוכלו להריץ אותו כסוכן **מאוחסן ב-Microsoft Foundry** כך ש-Foundry תנהל את זמן הריצה, הפגישות, ההיקפים, הזיהוי ונקודות הסיום של הפרוטוקול, בעוד שהלוגיקה של הסוכן שלכם נשארת ב-LangGraph.

זה נעשה עם חבילת `langchain_azure_ai.agents.hosting`, שחשפה גרף LangGraph מקומפייל על אותם פרוטוקולים שסוכני Foundry המאוחסנים משתמשים בהם.

**1. התקנת תוסף האירוח:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

תוסף `hosting` מתקין את ספריות פרוטוקול Foundry: `azure-ai-agentserver-responses` (נקודת הקצה תואמת OpenAI `/responses`) ו-`azure-ai-agentserver-invocations` (נקודת הקצה הגנרית `/invocations`).

**2. בחרו פרוטוקול אירוח:**

| פרוטוקול | מחלקת אירוח | נקודת קצה | שימוש מתי |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | אתם רוצים צ'אט תואם OpenAI, סטרימינג, היסטוריית תגובות ושרשור שיחה — ברירת המחדל המומלצת לסוכנים שיחתיים. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | אתם זקוקים למבנה JSON מותאם אישית, נקודת קצה בסגנון webhook, או עיבוד לא שיחתי. |

מכיוון ש**Responses API הוא ה-API הראשי לפיתוח מסוג סוכן ב-Foundry**, התחילו עם `ResponsesHostServer` עבור רוב הסוכנים.

**3. קונפיגורציה של משתני סביבה** (`az login` קודם כדי ש-`DefaultAzureCredential` יוכל לאמת):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

כאשר הסוכן יורץ מאוחר יותר כסוכן מאוחסן ב-Foundry, הפלטפורמה תזריק אוטומטית את `FOUNDRY_PROJECT_ENDPOINT`.

**4. חשפו סוכן LangGraph על פרוטוקול Responses:**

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

הריצו אותו מקומית עם `python main.py`, ואז שלחו בקשת Responses ל-`http://localhost:8088/responses`.

**התנהגויות מפתח:**

- **שיחות**: לקוחות ממשיכים שיחה על ידי העברת `previous_response_id` או מזהה `conversation`. אם הגרף שלכם מקומפייל עם דיפולטור LangGraph, Foundry מקשרת את מצב השיחה לנקודת הביקורת (השתמשו בדיפולטור עמיד בייצור; `MemorySaver` טוב לבדיקות מקומיות).
- **התערבות אדם בלולאה**: אם הגרף שלכם משתמש ב-`interrupt()` של LangGraph, `ResponsesHostServer` מציג את ההפסקה המתקרבת כאייטם Responses `function_call` / `mcp_approval_request`, והלקוחות ממשיכים עם `function_call_output` / `mcp_approval_response` תואם.
- **פריסה ל-Foundry**: השתמשו ב-Azure Developer CLI — `azd ext install azure.ai.agents`, `azd ai agent init -m <manifest>`, `azd ai agent run` (מקומי, דורש Docker), ואז `azd provision` ו-`azd deploy`. פריסת סוכן מאוחסן דורשת תפקיד **Foundry Project Manager**.

גרסה רצה של הדוגמה הזו נמצאת ב-[code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). למעבר מלא (פרוטוקול Invocations, סכמות בקשה מותאמות בשליפה, וטיפול תקלות), ראו [אירוח סוכני LangGraph כסוכנים מאוחסנים ב-Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## דוגמאות קוד 

דוגמאות קוד ל-Microsoft Agent Framework ניתן למצוא במאגר זה תחת הקבצים `xx-python-agent-framework` ו-`xx-dotnet-agent-framework`.

## יש לך שאלות נוספות על Microsoft Agent Framework?

הצטרף ל-[Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) כדי לפגוש לומדים אחרים, להשתתף בשעות פתוחות ולקבל מענה לשאלותיך על סוכני AI.
## שיעור קודם

[זיכרון עבור סוכני AI](../13-agent-memory/README.md)

## שיעור הבא

[בניית סוכני שימוש במחשב (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->