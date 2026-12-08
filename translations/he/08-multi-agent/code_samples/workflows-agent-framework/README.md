# בניית יישומים מרובי־סוכנים באמצעות Microsoft Agent Framework Workflow

המדריך הזה ילווה אתכם בהבנה ובבניית יישומים מרובי־סוכנים באמצעות Microsoft Agent Framework. נסקור את המושגים המרכזיים של מערכות מרובות־סוכנים, נעמיק בארכיטקטורה של רכיב Workflow במסגרת, ונעבור על דוגמאות מעשיות ב-Python וב-.NET עבור דפוסי זרימת עבודה שונים.

### דרישות קדם של Microsoft Foundry עבור זרימת העבודה המותנית

זרימת העבודה המותנית בשיעור 8 דורשת פרויקט Foundry עם פריסה שתומכת ב-Responses API, בפלט מובנה ובכלים המובנים של הדוגמה. כמו כן נדרש משאב בתשלום של **Grounding with Bing Search** המחובר לפרויקט. לזהות המחוברת נדרשים **Foundry User** בפרויקט והרשאה להשתמש בחיבור Bing. בקשו ממנהל הפרויקט שיש לו **Foundry Project Manager** ליצור את החיבור או לשנות אותו. עקבו אחר [הגדרת הקורס](../../../00-course-setup/README.md) לקבלת הוראות להתחברות ל-Azure ולהגדרת החיבור.

## 1\. הבנת מערכות מרובות־סוכנים

סוכן AI הוא מערכת שמציעה יכולות מעבר לאלה של מודל שפה גדול רגיל (LLM). הוא יכול לקלוט את סביבתו, לקבל החלטות ולפעול כדי להשיג מטרות מסוימות. מערכת מרובת־סוכנים כוללת כמה סוכנים שמשתפים פעולה כדי לפתור בעיה שסוכן יחיד יתקשה או לא יוכל לפתור לבדו.

### תרחישי שימוש נפוצים

  * **פתרון בעיות מורכבות**: פירוק משימה גדולה ((לדוגמה, תכנון אירוע לכלל החברה)) למשימות משנה קטנות יותר שמטופלות בידי סוכנים בעלי התמחות ((לדוגמה, סוכן תקציב, סוכן לוגיסטיקה וסוכן שיווק)).
  * **עוזרים וירטואליים**: סוכן עוזר ראשי שמאציל משימות כמו תזמון, מחקר והזמנות לסוכנים אחרים בעלי התמחות.
  * **יצירת תוכן אוטומטית**: זרימת עבודה שבה סוכן אחד מנסח תוכן, אחר בודק את דיוקו ואת הטון שלו, וסוכן שלישי מפרסם אותו.

### דפוסים של מערכות מרובות־סוכנים

אפשר לארגן מערכות מרובות־סוכנים בכמה דפוסים, הקובעים כיצד הן מתקשרות זו עם זו:

  * **רציף**: הסוכנים פועלים לפי סדר שנקבע מראש, בדומה לפס ייצור. הפלט של סוכן אחד הופך לקלט של הסוכן הבא.
  * **מקבילי**: הסוכנים עובדים במקביל על חלקים שונים של משימה, והתוצאות שלהם מצטברות בסוף.
  * **מותנה**: זרימת העבודה ממשיכה בנתיבים שונים בהתאם לפלט של סוכן, בדומה להצהרת if-then-else.

## 2\. ארכיטקטורת Workflow של Microsoft Agent Framework

מערכת זרימות העבודה של Agent Framework היא מנוע תזמור מתקדם שנועד לנהל אינטראקציות מורכבות בין כמה סוכנים. היא מבוססת על ארכיטקטורה מבוססת גרף ומשתמשת ב [מודל ביצוע בסגנון Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf), שבו העיבוד מתבצע בשלבים מסונכרנים שנקראים "supersteps".

### רכיבי הליבה

הארכיטקטורה מורכבת משלושה חלקים עיקריים:

1.  **מבצעים**: אלה יחידות העיבוד הבסיסיות. בדוגמאות שלנו, `Agent` הוא סוג של מבצע. לכל מבצע יכולים להיות כמה מטפלי הודעות, המופעלים אוטומטית בהתאם לסוג ההודעה שהתקבלה.
2.  **קשתות**: הן מגדירות את הנתיב שעוברות בו הודעות בין מבצעים. אפשר להגדיר תנאים לקשתות, וכך לאפשר ניתוב דינמי של מידע בגרף זרימת העבודה.
3.  **זרימת עבודה**: רכיב זה מתזמר את התהליך כולו, מנהל את המבצעים, הקשתות ואת זרימת הביצוע הכוללת. הוא מוודא שההודעות מעובדות בסדר הנכון ומזרים אירועים לצורכי תצפית.

*תרשים שמציג את רכיבי הליבה של מערכת זרימות העבודה.*

המבנה הזה מאפשר לבנות יישומים חזקים וניתנים להרחבה באמצעות דפוסים בסיסיים, כגון שרשראות רציפות, פיצול-והתכנסות/לעיבוד מקבילי, ולוגיקת switch-case עבור זרימות מותנות.

## 3\. דוגמאות מעשיות וניתוח קוד

כעת נבדוק כיצד לממש דפוסי זרימת עבודה שונים באמצעות המסגרת. נעיין בקוד Python ובקוד .NET עבור כל דוגמה.

### מקרה 1: זרימת עבודה רציפה בסיסית

זהו הדפוס הפשוט ביותר, שבו הפלט של סוכן אחד מועבר ישירות לסוכן אחר. התרחיש שלנו כולל סוכן מלון `FrontDesk` שממליץ על יעד לטיול, ולאחר מכן ההמלצה נבדקת בידי סוכן `Concierge` .

*תרשים של זרימת העבודה הבסיסית של FrontDesk -\> Concierge.*

#### רקע לתרחיש

מטייל מבקש המלצה בפריז.

1.  סוכן `FrontDesk` , שתוכנן לתשובות תמציתיות, ממליץ לבקר במוזיאון הלובר.
2.  סוכן `Concierge` , שמעדיף חוויות אותנטיות, מקבל את ההצעה. הוא בודק את ההמלצה ומספק משוב, ומציע חלופה מקומית יותר ופחות תיירותית.

#### ניתוח המימוש ב-Python

בדוגמת Python, תחילה נגדיר וניצור את שני הסוכנים, שלכל אחד מהם הוראות ייעודיות.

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

לאחר מכן, `WorkflowBuilder` משמש לבניית הגרף. ה- `front_desk_agent` מוגדר כנקודת ההתחלה, ונוצרת קשת שמחברת את הפלט שלו ל- `reviewer_agent`.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

לבסוף, זרימת העבודה מופעלת עם הנחיית המשתמש הראשונית.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) ניתוח המימוש

מימוש ה-.NET פועל לפי היגיון דומה מאוד. תחילה מוגדרים קבועים עבור שמות הסוכנים וההוראות שלהם.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

סוכני .NET חולקים לקוח Responses הנתמך במודל, מתוך פרויקט Microsoft Foundry. `WorkflowBuilder` מנתב את ההמלצה של דלפק הקבלה אל הבודק.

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

לאחר מכן, זרימת העבודה מופעלת עם הודעת המשתמש, והתוצאות מוזרמות בחזרה.

### מקרה 2: זרימת עבודה רציפה מרובת־שלבים

דפוס זה מרחיב את הרצף הבסיסי וכולל סוכנים נוספים. הוא מתאים במיוחד לתהליכים שדורשים כמה שלבים של שיפור או המרה.

#### רקע לתרחיש

משתמש מספק תמונה של סלון ומבקש הצעת מחיר לרהיטים.

1.  **Sales-Agent**: מזהה את פריטי הריהוט שבתמונה ויוצר רשימה.
2.  **Price-Agent**: מקבל את רשימת הפריטים ומספק פירוט מחירים, כולל אפשרויות חסכוניות, בטווח בינוני ויוקרתיות.
3.  **Quote-Agent**: מקבל את רשימת הפריטים עם המחירים ומעצב אותה כמסמך הצעת מחיר רשמי ב-Markdown.

*תרשים של זרימת העבודה Sales -\> Price -\> Quote.*

#### ניתוח המימוש ב-Python

מוגדרים שלושה סוכנים, שלכל אחד מהם תפקיד ייעודי. זרימת העבודה נבנית באמצעות `add_edge` ליצירת שרשרת: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

הקלט הוא `ChatMessage` שכוללת גם טקסט וגם את ה-URI של התמונה. המסגרת מעבירה את הפלט של כל סוכן לסוכן הבא ברצף, עד להפקת הצעת המחיר הסופית.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# The user message contains both text and an image
message = ChatMessage(
        role=Role.USER,
        contents=[
            TextContent(text="Please find the relevant furniture..."),
            DataContent(uri=image_uri, media_type="image/png")
        ]
)

# Run the workflow
events = await workflow.run(message)
```

#### .NET (C\#) ניתוח המימוש

דוגמת .NET מקבילה לגרסת Python. נוצרים שלושה סוכנים (`salesAgent`, `priceAgent`, `quoteAgent`) . ה- `WorkflowBuilder` מחבר ביניהם ברצף.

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

הודעת המשתמש נבנית כך שהיא כוללת גם את נתוני התמונה (כבייטים) וגם את הנחיית הטקסט. השיטה `InProcessExecution.RunStreamingAsync` מפעילה את זרימת העבודה, והפלט הסופי נלכד מהזרם.

### מקרה 3: זרימת עבודה מקבילית

משתמשים בדפוס זה כאשר אפשר לבצע משימות בו־זמנית כדי לחסוך זמן. הוא כולל "פיצול" לכמה סוכנים ו"התכנסות" לצבירת התוצאות.

#### רקע לתרחיש

משתמש מבקש לתכנן טיול לסיאטל.

1.  **מפיץ (פיצול)**: בקשת המשתמש נשלחת לשני סוכנים בו־זמנית.
2.  **Researcher-Agent**: חוקר אטרקציות, מזג אוויר ושיקולים מרכזיים לטיול בסיאטל בדצמבר.
3.  **Plan-Agent**: יוצר באופן עצמאי מסלול טיול מפורט, יום אחר יום.
4.  **צובר (התכנסות)**: הפלטים של החוקר ושל מתכנן הטיול נאספים ומוצגים יחד כתוצאה הסופית.

*תרשים של זרימת העבודה המקבילית של Researcher ו-Planner.*

#### ניתוח המימוש ב-Python

המחברת משתמשת ב- `InputDispatcher` כדי לשלוח את אותה בקשה לשני הסוכנים. `WorkflowBuilder` לאחר מכן מפצל את ההודעה לשניהם ומגדיר את שני הסוכנים כמבצעי פלט:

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

שני הסוכנים מקבלים כל אחד את הבקשה המקורית. המתכנן יוצר מסלול על סמך הבקשה, אך אינו יכול להשתמש בתשובת החוקר בגרף הזה. הזרימו את אירועי הפלט של זרימת העבודה כדי לתייג כל תשובה באמצעות ה- `event.executor_id`; סדר ההשלמה עשוי להשתנות, לכן אל תייחסו משמעות למיקום התשובה.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

אם המתכנן צריך להשתמש בממצאי החוקר, השתמשו בקשת רציפה במקום בפיצול:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

הגרף הרציף מעביר את הפלט של החוקר למתכנן לפני שהמתכנן מתחיל לפעול. עיינו ב [דוגמה לזרימת עבודה רציפה](#case-2-multi-step-sequential-workflow) כדי לראות את הדפוס.

#### .NET (C\#) ניתוח המימוש

ב-.NET, הדפוס הזה דורש הגדרה מפורשת יותר. נוצרים מבצעים מותאמים אישית (`ConcurrentStartExecutor` ו- `ConcurrentAggregationExecutor`) כדי לטפל בלוגיקת הפיצול וההתכנסות.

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

ה- `WorkflowBuilder` משתמש לאחר מכן ב- `AddFanOutEdge` וב- `AddFanInBarrierEdge` כדי לבנות את הגרף עם המבצעים המותאמים אישית והסוכנים האלה.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### מקרה 4: זרימת עבודה מותנית

זרימות עבודה מותנות מוסיפות לוגיקת הסתעפות, שמאפשרת למערכת לבחור נתיבים שונים בהתאם לתוצאות ביניים.

#### רקע לתרחיש

זרימת העבודה הזאת הופכת את היצירה והפרסום של מדריך טכני לאוטומטיים.

1.  **Evangelist-Agent**: כותב טיוטה של המדריך על סמך מתווה וכתובות URL נתונות.
2.  **ContentReviewer-Agent**: בודק את הטיוטה. הוא בודק אם אורכה עולה על 200 מילים.
3.  **ענף מותנה**:
      * **אם אושר (`Yes`)**: זרימת העבודה ממשיכה אל ה- `Publisher-Agent`.
      * **אם נדחה (`No`)**: זרימת העבודה נעצרת ומציגה את סיבת הדחייה.
4.  **Publisher-Agent**: אם הטיוטה מאושרת, הסוכן הזה שומר את התוכן בקובץ Markdown.

#### ניתוח המימוש ב-Python

דוגמה זו משתמשת בפונקציה מותאמת אישית, `select_targets`, למימוש הלוגיקה המותנית. פונקציה זו מועברת אל `add_multi_selection_edge_group` ומכוונת את זרימת העבודה בהתאם לשדה `review_result` בפלט של הבודק.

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
    WorkflowBuilder()
        .set_start_executor(evangelist_agent)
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

מבצעים מותאמים אישית כמו `to_reviewer_result` משמשים לניתוח פלט ה-JSON מהסוכנים ולהמרתו לאובייקטים מטיפוס מוגדר, שפונקציית הבחירה יכולה לבדוק.

#### .NET (C\#) ניתוח המימוש

ב-.NET, המנסח משתמש בחיבור Grounding with Bing Search של הפרויקט. התשובה המובנית של הבודק הופכת ל- `ReviewResult`; תנאי קשת מטיפוס מוגדר בוחרים בין מפרסם Code Interpreter לבין הודעת תיקון.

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

רק `Yes` מגיע אל `publishExecutor`; `No` שולח את הסיבה ואת הטיוטה בחזרה לתיקון. המבצע של הבודק דוחה כל ערך אחר.

## סיכום

Microsoft Agent Framework Workflow מספקת בסיס חזק וגמיש לתזמור מערכות מורכבות מרובות־סוכנים. באמצעות הארכיטקטורה מבוססת הגרף ורכיבי הליבה שלה, מפתחים יכולים לתכנן ולממש זרימות עבודה מתוחכמות גם ב-Python וגם ב-.NET. בין אם היישום שלכם דורש עיבוד רציף פשוט, ביצוע מקבילי או לוגיקה מותנית דינמית, המסגרת מספקת את הכלים לבניית פתרונות רבי־עוצמה, ניתנים להרחבה ובטוחים מבחינת טיפוסים, המבוססים על AI.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->