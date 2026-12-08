# היכרות עם Microsoft Agent Framework

![מסגרת הסוכנים](../../../translated_images/he/lesson-14-thumbnail.90df0065b9d234ee.webp)

### מבוא

בשיעור הזה נעסוק בנושאים הבאים:

- הבנת Microsoft Agent Framework: תכונות מרכזיות וערך  
- היכרות עם המושגים המרכזיים של Microsoft Agent Framework
- תבניות מתקדמות של MAF: תהליכי עבודה, תוכנת ביניים וזיכרון

## מטרות הלמידה

לאחר השלמת השיעור, תדעו כיצד:

- לבנות סוכני AI מוכנים לייצור באמצעות Microsoft Agent Framework
- להחיל את התכונות המרכזיות של Microsoft Agent Framework על תרחישי השימוש בסוכנים שלכם
- להשתמש בתבניות מתקדמות, כולל תהליכי עבודה, תוכנת ביניים ויכולת צפייה

## דוגמאות קוד 

אפשר למצוא את דוגמאות הקוד של [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) במאגר הזה, בקבצים `xx-python-agent-framework` ו-`xx-dotnet-agent-framework`.

## הבנת Microsoft Agent Framework

![מבוא למסגרת](../../../translated_images/he/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) היא המסגרת המאוחדת של Microsoft לבניית סוכני AI. היא מציעה את הגמישות הדרושה להתמודדות עם מגוון רחב של תרחישי שימוש בסוכנים, בסביבות ייצור ומחקר כאחד, כולל:

- **תזמור סוכנים רציף** בתרחישים שבהם נדרשים תהליכי עבודה שלב אחר שלב.
- **תזמור במקביל** בתרחישים שבהם סוכנים צריכים להשלים משימות בו-זמנית.
- **תזמור בצ'אט קבוצתי** בתרחישים שבהם סוכנים יכולים לשתף פעולה במשימה אחת.
- **תזמור באמצעות העברת משימות** בתרחישים שבהם סוכנים מעבירים את המשימה זה לזה עם השלמת משימות המשנה.
- **תזמור מגנטי** בתרחישים שבהם סוכן מנהל יוצר ומשנה רשימת משימות ומתאם בין סוכני המשנה להשלמת המשימה.

כדי לספק סוכני AI בסביבת ייצור, MAF כוללת גם תכונות עבור:

- **יכולת צפייה** באמצעות OpenTelemetry, כאשר כל פעולה של סוכן ה-AI, כולל הפעלת כלים, שלבי תזמור, תהליכי הסקה וניטור ביצועים, מוצגת דרך לוחות המחוונים של Microsoft Foundry.
- **אבטחה** באמצעות אירוח סוכנים באופן מקורי ב-Microsoft Foundry, הכולל אמצעי בקרת אבטחה כגון גישה מבוססת תפקידים, טיפול בנתונים פרטיים ובטיחות תוכן מובנית.
- **עמידות** מאחר שניתן להשהות, להמשיך ולשחזר שרשורים ותהליכי עבודה של סוכנים לאחר שגיאות, וכך לאפשר תהליכים ממושכים יותר.
- **בקרה** באמצעות תמיכה בתהליכי עבודה עם מעורבות אדם, שבהם משימות מסומנות ככאלה הדורשות אישור אנושי.

Microsoft Agent Framework מתמקדת גם ביכולת פעולה הדדית באמצעות:

- **אי-תלות בענן** - סוכנים יכולים לפעול במכולות, באופן מקומי ובעננים שונים.
- **אי-תלות בספק** - ניתן ליצור סוכנים באמצעות ערכת ה-SDK המועדפת עליכם, כולל Azure OpenAI ו-OpenAI
- **שילוב תקנים פתוחים** - סוכנים יכולים להשתמש בפרוטוקולים כגון Agent-to-Agent(A2A) ו-Model Context Protocol (MCP) כדי לגלות סוכנים וכלים אחרים ולהשתמש בהם.
- **תוספים ומחברים** - ניתן ליצור חיבורים לנתונים ולשירותי זיכרון כגון Microsoft Fabric, SharePoint, Pinecone ו-Qdrant.

נבחן כיצד התכונות האלה מיושמות בכמה מהמושגים המרכזיים של Microsoft Agent Framework.

הפעילו את קוד Microsoft Agent Framework שלכם באופן מקומי, פרסו אותו ב-Microsoft Foundry כסוכן מתארח, או חברו אותו לסוכן הנחיה של Foundry. שימוש בסוכן הנחיה פירושו ש-Foundry מפעילה את התזמור של אותו סוכן; פריסת סוכן מתארח פירושה שהקוד שלכם אחראי לתזמור, בעוד Foundry מנהלת את האירוח. עיינו ב-[סוגי סוכנים של Microsoft במבט חטוף בשיעור 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) כדי להבחין בין הבחירה במסגרת לבין הבחירות בסביבת ההרצה ובאירוח.

## מושגים מרכזיים של Microsoft Agent Framework

### סוכנים

![מסגרת הסוכנים](../../../translated_images/he/agent-components.410a06daf87b4fef.webp)

**יצירת סוכנים**

יצירת סוכן מתבצעת באמצעות הגדרת שירות ההסקה (ספק LLM),
קבוצת הוראות שעל סוכן ה-AI לפעול לפיהן, והקצאה של `name`.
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

לנקודת קצה עצמאית של Azure OpenAI, עיינו ב-[דוגמת Azure OpenAI של שיעור 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
אם אתם משתמשים גם ב-OpenAI, הגדירו את `OPENAI_API_KEY` בסביבה שלכם. `OpenAIChatClient`
משתמשת ב-Responses API ו-`OpenAIChatCompletionClient` משתמשת ב-Chat Completions API.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

עבור נקודת קצה תואמת OpenAI מסוג Chat Completions, ציינו את כתובת ה-URL הבסיסית ואת המודל.
הדוגמה הזו של [MiniMax](https://platform.minimaxi.com/) דורשת גם את `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

לסוכנים מרוחקים המשתמשים בפרוטוקול A2A, עיינו ב-[דוגמת A2A של שיעור 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**הפעלת סוכנים**

השתמשו ב-`agent.run()` כדי לקבל תגובה מלאה. כדי לקבל עדכונים עם הגעתם,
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

לכל הרצה של סוכן אפשר גם להגדיר אפשרויות להתאמה אישית של פרמטרים, כגון `max_tokens` שבו משתמש הסוכן, `tools` שהסוכן יכול לקרוא לו, ואפילו ה-`model` עצמו שבו משתמש הסוכן.

הדבר שימושי במקרים שבהם נדרשים מודלים או כלים מסוימים להשלמת המשימה של המשתמש.

**כלים**

אפשר להגדיר כלים גם בעת הגדרת הסוכן:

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

השתמשו ב-`agent.create_session()` והעבירו את אותה הפעלה לכל הרצה כדי לשמור על
מצב השיחה בין תורות. הרצה ללא הפעלה אינה משתפת הקשר
עם הרצה מאוחרת יותר.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

לאחר מכן תוכלו לסדר את ההפעלה כדי לאחסן אותה לשימוש מאוחר יותר:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**תוכנת ביניים של סוכנים**

סוכנים מקיימים אינטראקציה עם כלים ועם LLM כדי להשלים את משימות המשתמש. בתרחישים מסוימים, נרצה לבצע פעולות או לעקוב אחריהן במהלך האינטראקציות האלה. תוכנת ביניים של סוכנים מאפשרת לנו לעשות זאת באמצעות:

*תוכנת ביניים לפונקציות*

תוכנת ביניים זו מאפשרת לנו לבצע פעולה בין הסוכן לבין פונקציה או כלי שהוא עומד לקרוא להם. דוגמה לשימוש כזה היא כאשר רוצים לרשום ביומן מידע על קריאה לפונקציה.

בקוד שלהלן, `next` קובע אם יש לקרוא לתוכנת הביניים הבאה או לפונקציה עצמה.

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

*תוכנת ביניים לצ'אט*

תוכנת ביניים זו מאפשרת לנו לבצע פעולה או לתעד אותה בין הסוכן לבין הבקשות שנשלחות ל-LLM.

היא מכילה מידע חשוב כגון `messages` שנשלחים לשירות ה-AI.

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

כפי שנלמד בשיעור `Agentic Memory`, הזיכרון הוא רכיב חשוב שמאפשר לסוכן לפעול בהקשרים שונים. MAF מציעה כמה סוגי זיכרון:

*אחסון בזיכרון*

זהו הזיכרון שנשמר בהפעלות במהלך זמן הריצה של היישום.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*הודעות מתמשכות*

זיכרון זה משמש לאחסון היסטוריית שיחות בין הפעלות שונות. הוא מוגדר באמצעות `chat_message_store_factory` :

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

זיכרון זה נוסף להקשר לפני הפעלת הסוכנים. ניתן לאחסן זיכרונות כאלה בשירותים חיצוניים כגון mem0:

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

**יכולת צפייה בסוכנים**

יכולת צפייה חשובה לבניית מערכות סוכנים אמינות וקלות לתחזוקה. MAF משתלבת עם OpenTelemetry כדי לספק מעקב ומדדים לשיפור יכולת הצפייה.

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

MAF מציעה תהליכי עבודה הכוללים שלבים מוגדרים מראש להשלמת משימה, ובהם סוכני AI משמשים כרכיבים בשלבים האלה.

תהליכי עבודה מורכבים מרכיבים שונים שמאפשרים שליטה טובה יותר בזרימת הבקרה. תהליכי עבודה מאפשרים גם **תזמור רב-סוכני** ו-**יצירת נקודות ביקורת** לשמירת מצבי תהליך העבודה.

הרכיבים המרכזיים של תהליך עבודה הם:

**מבצעים**

מבצעים מקבלים הודעות קלט, מבצעים את המשימות שהוקצו להם ולאחר מכן מפיקים הודעת פלט. כך תהליך העבודה מתקדם לקראת השלמת המשימה הרחבה יותר. מבצעים יכולים להיות סוכני AI או לוגיקה מותאמת אישית.

**קשתות**

קשתות משמשות להגדרת זרימת ההודעות בתהליך עבודה. סוגי הקשתות הם:

*קשתות ישירות* - חיבורים פשוטים של אחד לאחד בין מבצעים:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*קשתות מותנות* - מופעלות לאחר שמתקיים תנאי מסוים. לדוגמה, כאשר חדרי המלון אינם זמינים, מבצע יכול להציע אפשרויות אחרות.

*קשתות מסוג Switch-case* - מנתבות הודעות למבצעים שונים על סמך תנאים שהוגדרו. לדוגמה, אם ללקוח הנוסע יש גישת עדיפות, המשימות שלו יטופלו באמצעות תהליך עבודה אחר.

*קשתות הסתעפות* - שולחות הודעה אחת ליעדים מרובים.

*קשתות איחוד* - אוספות הודעות מרובות ממבצעים שונים ושולחות אותן ליעד אחד.

**אירועים**

כדי לשפר את יכולת הצפייה בתהליכי עבודה, MAF מציעה אירועים מובנים לביצוע, כולל:

- `WorkflowStartedEvent`  - תחילת ביצוע תהליך העבודה
- `WorkflowOutputEvent` - תהליך העבודה מפיק פלט
- `WorkflowErrorEvent` - תהליך העבודה נתקל בשגיאה
- `ExecutorInvokeEvent`  - המבצע מתחיל בעיבוד
- `ExecutorCompleteEvent`  - המבצע מסיים את העיבוד
- `RequestInfoEvent` - נשלחת בקשה

## תבניות MAF מתקדמות

הסעיפים שלעיל מכסים את המושגים המרכזיים של Microsoft Agent Framework. ככל שתבנו סוכנים מורכבים יותר, כדאי לשקול את התבניות המתקדמות הבאות:

- **הרכבת תוכנת ביניים**: שרשרו כמה מטפלי תוכנת ביניים (רישום ביומן, אימות, הגבלת קצב) באמצעות תוכנת ביניים לפונקציות ולצ'אט, כדי לשלוט בהתנהגות הסוכן באופן מדויק.
- **יצירת נקודות ביקורת בתהליכי עבודה**: השתמשו באירועי תהליך עבודה ובסידור נתונים כדי לשמור תהליכי סוכן ממושכים ולהמשיך אותם.
- **בחירת כלים דינמית**: שלבו RAG על תיאורי כלים עם רישום כלים של MAF, כדי להציג רק כלים רלוונטיים לכל שאילתה.
- **העברת משימות בין סוכנים**: השתמשו בקשתות של תהליך העבודה ובניתוב מותנה כדי לתזמר העברת משימות בין סוכנים מומחים.

## אירוח סוכני LangChain / LangGraph ב-Microsoft Foundry

Microsoft Agent Framework **תומכת בפעולה הדדית בין מסגרות** — אינכם מוגבלים לסוכנים שנכתבו באמצעות MAF. אם כבר יש לכם סוכן שנבנה באמצעות **LangChain** או **LangGraph**, תוכלו להפעיל אותו כ-**סוכן מתארח של Microsoft Foundry**, כך ש-Foundry תנהל עבורכם את סביבת ההרצה, ההפעלות, ההתאמה לקנה מידה, הזהות ונקודות הקצה של הפרוטוקולים, בעוד שהלוגיקה של הסוכן נשארת ב-LangGraph.

הדבר מתבצע באמצעות החבילה `langchain_azure_ai.agents.hosting`, שחושפת גרף LangGraph מקומפל דרך אותם פרוטוקולים שבהם משתמשים סוכנים מתארחים של Foundry.

**1. התקינו את תוספת האירוח:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

התוספת `hosting` מתקינה את ספריות הפרוטוקולים של Foundry: `azure-ai-agentserver-responses` (נקודת הקצה `/responses` התואמת ל-OpenAI) ו-`azure-ai-agentserver-invocations` (נקודת הקצה `/invocations` הכללית).

**2. בחרו פרוטוקול אירוח:**

| פרוטוקול | מחלקת מארח | נקודת קצה | מתי להשתמש |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | אם דרושים לכם צ'אט תואם ל-OpenAI, הזרמה, היסטוריית תגובות ושרשור שיחות — זוהי ברירת המחדל המומלצת לסוכני שיחה. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | אם דרושה לכם תבנית JSON מותאמת אישית, נקודת קצה בסגנון webhook או עיבוד שאינו שיחתי. |

מכיוון ש-**Responses API הוא ה-API הראשי לפיתוח בסגנון סוכנים ב-Foundry**, התחילו עם `ResponsesHostServer` עבור רוב הסוכנים.

**3. הגדירו משתני סביבה** (`az login` תחילה כדי לאפשר ל-`DefaultAzureCredential` לבצע אימות):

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

הפעילו אותו באופן מקומי באמצעות `python main.py`, ולאחר מכן שלחו בקשת Responses אל `http://localhost:8088/responses`.

**התנהגויות מרכזיות:**

- **שיחות**: לקוחות ממשיכים שיחה באמצעות העברת `previous_response_id` או מזהה `conversation`. אם הגרף שלכם קומפל עם LangGraph checkpointer, Foundry מקשרת את מצב השיחה לנקודת הביקורת (השתמשו בסביבת ייצור ב-checkpointer עמיד; `MemorySaver` מתאים לבדיקות מקומיות).
- **מעורבות אדם**: אם הגרף שלכם משתמש ב-`interrupt()` של LangGraph, ‏`ResponsesHostServer` חושפת את ההפרעה הממתינה כפריט `function_call` / `mcp_approval_request`, ולקוחות ממשיכים באמצעות `function_call_output` / `mcp_approval_response` תואם.
- **פריסה ב-Foundry**: דוגמת `ResponsesHostServer` המקומית הזו אינה, כשלעצמה, תבנית פריסה של Foundry. לפריסה בפועל, פעלו לפי [מדריך ההתחלה המהירה הנוכחי לסוכנים מתארחים](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), בחרו במסלול LangChain/LangGraph והשתמשו ב-[דוגמה המתוחזקת לסוכנים מתארחים של Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). הפריסה דורשת את התפקיד **Foundry Project Manager** ואת תנאי הסף הנוספים של הפרויקט; עיינו בתבנית לפני הקצאת המשאבים.

גרסה מקומית שניתן להריץ של הדוגמה הזו נמצאת ב-[code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). למדריך המלא לאירוח LangGraph, כולל פרוטוקול Invocations, סכמות בקשות מותאמות אישית ופתרון בעיות, ראו [אירוח סוכני LangGraph כסוכנים מתארחים של Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## דוגמאות קוד 

ניתן למצוא דוגמאות קוד עבור Microsoft Agent Framework במאגר הזה, בקבצים `xx-python-agent-framework` ו-`xx-dotnet-agent-framework`.

## יש לכם שאלות נוספות על Microsoft Agent Framework?

הצטרפו ל-[שרת Discord של Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) כדי להכיר לומדים אחרים, להשתתף בשעות קבלה ולקבל תשובות לשאלות שלכם על סוכני AI.
## השיעור הקודם

[זיכרון עבור סוכני AI](../13-agent-memory/README.md)

## השיעור הבא

[בניית סוכנים לשימוש במחשב (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->