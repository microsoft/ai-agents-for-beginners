# בניית יישומים מרובי־סוכנים באמצעות Microsoft Agent Framework Workflow

המדריך הזה יוביל אתכם להבנת יישומים מרובי־סוכנים ולבנייתם באמצעות Microsoft Agent Framework. נבחן את מושגי היסוד של מערכות מרובות־סוכנים, נעמיק בארכיטקטורה של רכיב Workflow במסגרת, ונעבור על דוגמאות מעשיות ב-Python וב-.NET עבור דפוסי workflow שונים.

### דרישות קדם של Microsoft Foundry ל-workflow מותנה

ה-workflow המותנה בשיעור 8 דורש פרויקט Foundry עם פריסה שתומכת ב-Responses API, בפלט מובנה ובכלים המובנים של הדוגמה. הוא דורש גם משאב בתשלום של **עיגון באמצעות Bing Search** המחובר לפרויקט. לזהות המחוברת נדרשת הרשאת **משתמש Foundry** בפרויקט וכן הרשאה להשתמש בחיבור Bing. בקשו ממנהל פרויקט בעל הרשאת **מנהל פרויקט Foundry** ליצור או לשנות את החיבור. פעלו לפי ההוראות שב [הגדרת הקורס](../../../00-course-setup/README.md) להתחברות ל-Azure ולהגדרת החיבור.

## 1\. הבנת מערכות מרובות־סוכנים

סוכן AI הוא מערכת החורגת מיכולותיו של מודל שפה גדול סטנדרטי (LLM). הוא יכול לתפוס את סביבתו, לקבל החלטות ולפעול כדי להשיג יעדים מסוימים. מערכת מרובת־סוכנים כוללת כמה סוכנים כאלה שמשתפים פעולה כדי לפתור בעיה שסוכן יחיד יתקשה להתמודד איתה לבדו, או שלא יוכל לפתור כלל.

### תרחישי שימוש נפוצים

  * **פתרון בעיות מורכבות**: פירוק משימה גדולה (למשל, תכנון אירוע לכל החברה) לתת־משימות קטנות יותר שמטופלות בידי סוכנים מומחים (למשל, סוכן תקציב, סוכן לוגיסטיקה וסוכן שיווק).
  * **עוזרים וירטואליים**: סוכן עוזר ראשי שמאציל משימות כגון תזמון, מחקר והזמנות לסוכנים מומחים אחרים.
  * **יצירה אוטומטית של תוכן**: תהליך עבודה שבו סוכן אחד מנסח תוכן, אחר בודק את דיוקו ואת הטון שלו, וסוכן שלישי מפרסם אותו.

### דפוסים למערכות מרובות־סוכנים

אפשר לארגן מערכות מרובות־סוכנים בכמה דפוסים, והם קובעים כיצד הסוכנים מקיימים אינטראקציה:

  * **רציף**: הסוכנים פועלים בסדר מוגדר מראש, כמו בפס ייצור. הפלט של סוכן אחד הופך לקלט של הסוכן הבא.
  * **מקבילי**: הסוכנים עובדים במקביל על חלקים שונים של משימה, ובסוף התוצאות שלהם מצטברות.
  * **מותנה**: תהליך העבודה עובר בין מסלולים שונים בהתאם לפלט של סוכן, בדומה להוראת if-then-else.

## 2\. ארכיטקטורת ה-workflow של Microsoft Agent Framework

מערכת ה-workflow של Agent Framework היא מנוע תזמור מתקדם שנועד לנהל אינטראקציות מורכבות בין סוכנים מרובים. היא מבוססת על ארכיטקטורה מבוססת־גרף שמשתמשת ב [מודל ביצוע בסגנון Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf), שבו העיבוד מתבצע בשלבים מסונכרנים שנקראים "supersteps".

### רכיבי ליבה

הארכיטקטורה מורכבת משלושה חלקים עיקריים:

1.  **מבצעים**: אלה יחידות העיבוד הבסיסיות. בדוגמאות שלנו, `Agent` הוא סוג של מבצע. לכל מבצע יכולים להיות כמה מטפלי הודעות, שמופעלים אוטומטית בהתאם לסוג ההודעה שהתקבלה.
2.  **קשתות**: הן מגדירות את המסלול שההודעות עוברות בין מבצעים. לקשתות יכולים להיות תנאים, שמאפשרים ניתוב דינמי של מידע בגרף ה-workflow.
3.  **Workflow**: רכיב זה מתזמר את התהליך כולו, מנהל את המבצעים והקשתות ואת זרימת הביצוע הכללית. הוא מבטיח שההודעות יעובדו בסדר הנכון ומזרים אירועים לצורך ניטור.

*תרשים המציג את רכיבי הליבה של מערכת ה-workflow.*

מבנה זה מאפשר לבנות יישומים עמידים וניתנים להרחבה באמצעות דפוסים בסיסיים כמו שרשראות רציפות, פיצול/ואיחוד לעיבוד מקבילי ולוגיקת switch-case לזרימות מותנות.

## 3\. דוגמאות מעשיות וניתוח קוד

כעת נבחן כיצד לממש דפוסי workflow שונים באמצעות המסגרת. נעבור על קוד Python ועל קוד .NET עבור כל דוגמה.

### מקרה 1: workflow רציף בסיסי

זהו הדפוס הפשוט ביותר, שבו הפלט של סוכן אחד מועבר ישירות לאחר. בתרחיש שלנו, סוכן מלון `FrontDesk` ממליץ על נסיעה, ולאחר מכן סוכן `Concierge` בודק את ההמלצה.

*תרשים של תהליך העבודה הבסיסי של FrontDesk -\> Concierge.*

#### רקע לתרחיש

מטייל מבקש המלצה בפריז.

1.  סוכן ה `FrontDesk` שמכוון לתשובות תמציתיות, מציע לבקר במוזיאון הלובר.
2.  סוכן ה `Concierge` שנותן עדיפות לחוויות אותנטיות, מקבל את ההצעה. הוא בוחן את ההמלצה ומספק משוב, ומציע חלופה מקומית יותר שפחות מיועדת לתיירים.

#### ניתוח המימוש ב-Python

בדוגמת Python, תחילה מגדירים ויוצרים את שני הסוכנים, שלכל אחד מהם הוראות משלו.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

# Define agent roles and instructions
REVIEWER_NAME = "Concierge"
REVIEWER_INSTRUCTIONS = """
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...
    """

FRONTDESK_NAME = "FrontDesk"
FRONTDESK_INSTRUCTIONS = """
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...
    """

# Create agent instances
reviewer_agent = chat_client.as_agent(
    instructions=(REVIEWER_INSTRUCTIONS),
    name=REVIEWER_NAME,
)

front_desk_agent = chat_client.as_agent(
    instructions=(FRONTDESK_INSTRUCTIONS),
    name=FRONTDESK_NAME,
)
```

לאחר מכן משתמשים ב `WorkflowBuilder` כדי לבנות את הגרף. ה `front_desk_agent` מתחיל את ה-workflow ומעביר את התשובה שלו ל `reviewer_agent`. תגובת הסוקר היא פלט ה-workflow.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

לבסוף, מריצים את ה-workflow עם הנחיית המשתמש הראשונית.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) ניתוח המימוש

המימוש ב-.NET פועל לפי לוגיקה דומה מאוד. תחילה מגדירים קבועים עבור שמות הסוכנים וההוראות שלהם.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

סוכני ה-.NET חולקים לקוח Responses המבוסס על מודל מפרויקט Microsoft Foundry. `WorkflowBuilder` מנתב את ההמלצה של דלפק הקבלה לסוקר.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

// Create AIAgent instances
var chatClient = project.ProjectOpenAIClient.GetProjectResponsesClientForModel(deployment).AsIChatClient(deployment);
AIAgent reviewerAgent = chatClient.AsAIAgent(
    name:ReviewerAgentName,instructions:ReviewerAgentInstructions);
AIAgent frontDeskAgent = chatClient.AsAIAgent(
    name:FrontDeskAgentName,instructions:FrontDeskAgentInstructions);

// Build the workflow
var workflow = new WorkflowBuilder(frontDeskAgent)
            .AddEdge(frontDeskAgent, reviewerAgent)
            .Build();
```

לאחר מכן מריצים את ה-workflow עם הודעת המשתמש ומזרימים את התוצאות בחזרה.

### מקרה 2: workflow רציף רב־שלבי

דפוס זה מרחיב את הרצף הבסיסי וכולל סוכנים נוספים. הוא אידיאלי לתהליכים הדורשים כמה שלבים של עידון או שינוי.

#### רקע לתרחיש

משתמש מבקש הצעת מחיר לריהוט, על סמך תיאור או תמונה של סלון.

1.  **סוכן מכירות**: מזהה את פריטי הריהוט ויוצר רשימה.
2.  **סוכן תמחור**: מקבל את רשימת הפריטים ומספק פירוט מחירים, כולל אפשרויות בתקציב נמוך, בטווח הביניים ובדרגת פרימיום.
3.  **סוכן הצעות מחיר**: מקבל את הרשימה המתומחרת ומעצב אותה כמסמך הצעת מחיר רשמי ב-Markdown.

*תרשים של תהליך העבודה של מכירות -\> תמחור -\> הצעת מחיר.*

#### ניתוח המימוש ב-Python

מגדירים שלושה סוכנים, שלכל אחד מהם תפקיד ייעודי. בונים את ה-workflow באמצעות `add_edge` ליצירת שרשרת: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = (
    WorkflowBuilder(start_executor=sales_agent, output_from=[quote_agent])
    .add_edge(sales_agent, price_agent)
    .add_edge(price_agent, quote_agent)
    .build()
)
```

הקלט הוא תיאור טקסטואלי של החדר. כל סוכן מעביר את תשובתו לסוכן הבא. תגובת סוכן הצעות המחיר היא פלט ה-workflow.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

message = (
    "I am furnishing a modern living room and want pieces that fit a warm, "
    "inviting style: a comfortable three-seat sofa, two accent armchairs, a "
    "wooden coffee table, a TV stand, a floor lamp, and a soft area rug. "
    "Please find appropriate furniture and give the corresponding price for "
    "each piece, then produce a final purchase quote."
)

# Run the workflow
events = await workflow.run(message)
```

#### .NET (C\#) ניתוח המימוש

דוגמת .NET תואמת לגרסת Python. נוצרים שלושה סוכנים (`salesAgent`, `priceAgent`, `quoteAgent`) . ה `WorkflowBuilder` מחבר ביניהם ברצף.

```csharp
// 02.dotnet-agent-framework-workflow-ghmodel-sequential.ipynb

// Create agent instances
AIAgent salesAgent = chatClient.AsAIAgent(name: SalesAgentName, instructions: SalesAgentInstructions);
AIAgent priceAgent = chatClient.AsAIAgent(name: PriceAgentName, instructions: PriceAgentInstructions);
AIAgent quoteAgent = chatClient.AsAIAgent(name: QuoteAgentName, instructions: QuoteAgentInstructions);

// Build the workflow by adding edges sequentially
var workflow = new WorkflowBuilder(salesAgent)
            .AddEdge(salesAgent, priceAgent)
            .AddEdge(priceAgent, quoteAgent)
            .Build();
```

הודעת המשתמש נבנית עם נתוני התמונה (כבייטים) ועם הנחיית הטקסט. המתודה `InProcessExecution.RunStreamingAsync` מפעילה את ה-workflow, והפלט הסופי נלכד מהזרם.

### מקרה 3: workflow מקבילי

משתמשים בדפוס זה כאשר אפשר לבצע משימות בו־זמנית כדי לחסוך זמן. הוא כולל "פיצול" לכמה סוכנים ו"איחוד" של התוצאות.

#### רקע לתרחיש

משתמש מבקש לתכנן טיול לסיאטל.

1.  **מפיץ (פיצול)**: בקשת המשתמש נשלחת לשני סוכנים בו־זמנית.
2.  **סוכן מחקר**: חוקר את האטרקציות, מזג האוויר והשיקולים המרכזיים לטיול בסיאטל בדצמבר.
3.  **סוכן תכנון**: יוצר באופן עצמאי מסלול טיול מפורט לפי ימים.
4.  **מצרף (איחוד)**: הפלטים של סוכן המחקר ושל המתכנן נאספים ומוצגים יחד כתוצאה הסופית.

*תרשים של תהליך העבודה המקבילי של סוכן המחקר והמתכנן.*

#### ניתוח המימוש ב-Python

המחברת משתמשת ב- `InputDispatcher` כדי לשלוח את אותה בקשה לשני הסוכנים. `WorkflowBuilder` לאחר מכן הרכיב מפצל את ההודעה בין הסוכנים ומגדיר את שניהם כמבצעי פלט:

```python
# 03.python-agent-framework-workflow-ghmodel-concurrent.ipynb

class InputDispatcher(Executor):
    @handler
    async def forward(self, text: str, ctx: WorkflowContext[str]) -> None:
        await ctx.send_message(text)

dispatcher = InputDispatcher(id="dispatcher")
agents = [research_agent, plan_agent]
workflow = (
    WorkflowBuilder(start_executor=dispatcher, output_executors=agents)
    .add_fan_out_edges(dispatcher, agents)
    .build()
)
```

שני הסוכנים מקבלים את הבקשה המקורית באופן עצמאי. המתכנן יוצר ממנה מסלול טיול; בגרף הזה הוא אינו יכול להשתמש בתגובת סוכן המחקר. הזרימו את אירועי הפלט של ה-workflow כדי לתייג כל תשובה באמצעות `event.executor_id`; סדר ההשלמה עשוי להשתנות, לכן אל תייחסו משמעות למיקום התשובה.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

אם המתכנן חייב להשתמש בממצאי סוכן המחקר, השתמשו בקשת רציפה במקום בפיצול:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

הגרף הרציף מעביר את הפלט של סוכן המחקר למתכנן לפני שהמתכנן מתחיל לפעול. ראו את [דוגמת ה-workflow הרציף](#case-2-multi-step-sequential-workflow) לתבנית הזאת.

#### .NET (C\#) ניתוח המימוש

ב-.NET, הדפוס הזה מחייב הגדרה מפורשת יותר. יוצרים מבצעים מותאמים אישית (`ConcurrentStartExecutor` ו `ConcurrentAggregationExecutor`) כדי לטפל בלוגיקת הפיצול והאיחוד.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

// Custom executor to broadcast the message to all agents
public class ConcurrentStartExecutor() : ...
{
    public override async ValueTask HandleAsync(string message, IWorkflowContext context, CancellationToken cancellationToken = default)
    {
        // Send message to all connected agents
        await context.SendMessageAsync(new ChatMessage(ChatRole.User, message));
        // Send a token to start processing
        await context.SendMessageAsync(new TurnToken(emitEvents: true));
    }
}

// Custom executor to collect results
public class ConcurrentAggregationExecutor() : ...
{
    private readonly List<ChatMessage> _messages = [];
    public override async ValueTask HandleAsync(ChatMessage message, IWorkflowContext context, CancellationToken cancellationToken = default)
    {
        this._messages.Add(message);
        // Once both agents have responded, yield the final output
        if (this._messages.Count == 2)
        {
            ...
            await context.YieldOutputAsync(formattedMessages);
        }
    }
}
```

ה `WorkflowBuilder` משתמש לאחר מכן ב `AddFanOutEdge` וב `AddFanInBarrierEdge` כדי לבנות את הגרף עם המבצעים המותאמים אישית האלה ועם הסוכנים.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### מקרה 4: workflow מותנה

workflows מותנים מוסיפים לוגיקת הסתעפות, ומאפשרים למערכת לבחור מסלולים שונים על סמך תוצאות ביניים.

#### רקע לתרחיש

ה-workflow הזה הופך את היצירה והפרסום של מדריך טכני לאוטומטיים.

1.  **סוכן תוכן**: כותב טיוטה של המדריך על סמך מתווה וכתובות URL שסופקו.
2.  **סוקר תוכן**: סוקר את הטיוטה ובודק אם היא כוללת יותר מ-200 מילים.
3.  **ענף מותנה**:
      * **אם אושר (`Yes`)**: ה-workflow ממשיך אל `Publisher-Agent`.
      * **אם נדחה (`No`)**: ה-workflow נעצר ומציג את סיבת הדחייה.
4.  **סוכן פרסום**: אם הטיוטה אושרה, הסוכן הזה שומר את התוכן בקובץ Markdown.

#### ניתוח המימוש ב-Python

בדוגמה זו משתמשים בפונקציה מותאמת אישית, `select_targets`כדי לממש את הלוגיקה המותנית. הפונקציה הזאת מועברת ל `add_multi_selection_edge_group` ומנתבת את ה-workflow על סמך השדה `review_result` שבפלט הסוקר.

```python
# 04.python-agent-framework-workflow-aifoundry-condition.ipynb

# This function determines the next step based on the review result
def select_targets(review: ReviewResult, target_ids: list[str]) -> list[str]:
    handle_review_id, save_draft_id = target_ids
    if review.review_result == "Yes":
        # If approved, proceed to the 'save_draft' executor
        return [save_draft_id]
    else:
        # If rejected, proceed to the 'handle_review' executor to report failure
        return [handle_review_id]

# The workflow builder uses the selection function for routing
workflow = (
    WorkflowBuilder(
        start_executor=evangelist_agent,
        output_from=[handle_review, publisher_agent],
    )
        .add_edge(evangelist_agent, reviewer_agent)
        .add_edge(reviewer_agent, to_reviewer_result)
        # The multi-selection edge implements the conditional logic
        .add_multi_selection_edge_group(
            to_reviewer_result,
            [handle_review, save_draft],
            selection_func=select_targets,
        )
        .add_edge(save_draft, publisher_agent)
        .build()
)
```

מבצעים מותאמים אישית כמו `to_reviewer_result` משמשים לניתוח פלט ה-JSON של הסוכנים ולהמרתו לאובייקטים מטיפוס חזק, שפונקציית הבחירה יכולה לבדוק.

#### .NET (C\#) ניתוח המימוש

ב-.NET, כותב הטיוטה משתמש בחיבור Grounding with Bing Search של הפרויקט. התגובה המובנית של הסוקר הופכת ל `ReviewResult`; תנאי קשת מטיפוס מוגדר בוחרים במפרסם Code Interpreter או בהודעת הבקשה לתיקון.

```csharp
// 04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb

// The workflow is built with conditional edges
var workflow = new WorkflowBuilder(draftExecutor)
            .AddEdge(draftExecutor, contentReviewerExecutor)
            // Add an edge to the publisher only if the review result is "Yes"
            .AddEdge<ReviewResult>(contentReviewerExecutor, publishExecutor, review => review?.Result == "Yes")
            // Add an edge to the reviewer feedback executor if the result is "No"
            .AddEdge<ReviewResult>(contentReviewerExecutor, sendReviewerExecutor, review => review?.Result == "No")
            .WithOutputFrom(publishExecutor, sendReviewerExecutor)
            .Build();
```

רק `Yes` מגיע אל `publishExecutor`; `No` שולח את הסיבה ואת הטיוטה בחזרה לתיקון. מבצע הסקירה דוחה כל ערך אחר.

## סיכום

Microsoft Agent Framework Workflow מספקת בסיס איתן וגמיש לתזמור של מערכות מורכבות מרובות־סוכנים. באמצעות הארכיטקטורה מבוססת־הגרף ורכיבי הליבה שלה, מפתחים יכולים לתכנן ולממש תהליכי עבודה מתוחכמים הן ב-Python והן ב-.NET. בין אם היישום שלכם דורש עיבוד רציף פשוט, ביצוע מקבילי או לוגיקה מותנית דינמית, המסגרת מספקת את הכלים לבניית פתרונות רבי־עוצמה, ניתנים להרחבה ובטוחים מבחינת טיפוסים, המבוססים על AI.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->