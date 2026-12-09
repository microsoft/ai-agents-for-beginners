# Δημιουργία εφαρμογών πολλαπλών πρακτόρων με το Microsoft Agent Framework Workflow

Αυτό το σεμινάριο θα σας καθοδηγήσει στην κατανόηση και τη δημιουργία εφαρμογών πολλαπλών πρακτόρων με χρήση του Microsoft Agent Framework. Θα εξερευνήσουμε τις βασικές έννοιες των συστημάτων πολλαπλών πρακτόρων, θα εμβαθύνουμε στην αρχιτεκτονική του στοιχείου Workflow του framework και θα παρουσιάσουμε πρακτικά παραδείγματα τόσο σε Python όσο και σε .NET για διάφορα μοτίβα ροών εργασίας.

### Προαπαιτούμενα του Microsoft Foundry για τη ροή εργασίας υπό συνθήκη

Η ροή εργασίας υπό συνθήκη του μαθήματος 8 απαιτεί ένα έργο Foundry με μια ανάπτυξη που υποστηρίζει το Responses API, δομημένη έξοδο και τα ενσωματωμένα εργαλεία του δείγματος. Απαιτεί επίσης έναν επί πληρωμή πόρο **Grounding with Bing Search** συνδεδεμένο με το έργο. Η συνδεδεμένη ταυτότητα χρειάζεται τον ρόλο **Foundry User** στο έργο και δικαιώματα χρήσης της σύνδεσης Bing. Ζητήστε από έναν διαχειριστή έργου με τον ρόλο **Foundry Project Manager** να δημιουργήσει ή να αλλάξει τη σύνδεση. Ακολουθήστε τις οδηγίες του [Course Setup](../../../00-course-setup/README.md) για τη σύνδεση στο Azure και τη ρύθμιση της σύνδεσης.

## 1\. Κατανόηση των συστημάτων πολλαπλών πρακτόρων

Ένας πράκτορας τεχνητής νοημοσύνης είναι ένα σύστημα που υπερβαίνει τις δυνατότητες ενός τυπικού Μεγάλου Γλωσσικού Μοντέλου (LLM). Μπορεί να αντιλαμβάνεται το περιβάλλον του, να λαμβάνει αποφάσεις και να εκτελεί ενέργειες για την επίτευξη συγκεκριμένων στόχων. Ένα σύστημα πολλαπλών πρακτόρων περιλαμβάνει αρκετούς τέτοιους πράκτορες που συνεργάζονται για να επιλύσουν ένα πρόβλημα το οποίο θα ήταν δύσκολο ή αδύνατο να αντιμετωπίσει μόνος του ένας πράκτορας.

### Συνήθη σενάρια εφαρμογών

  * **Επίλυση σύνθετων προβλημάτων**: Διάσπαση μιας μεγάλης εργασίας (π.χ. σχεδιασμός μιας εκδήλωσης για ολόκληρη την εταιρεία) σε μικρότερες επιμέρους εργασίες που αναλαμβάνουν εξειδικευμένοι πράκτορες (π.χ. ένας πράκτορας προϋπολογισμού, ένας πράκτορας εφοδιαστικής, ένας πράκτορας μάρκετινγκ).
  * **Εικονικοί βοηθοί**: Ένας κύριος πράκτορας-βοηθός αναθέτει εργασίες όπως τον προγραμματισμό, την έρευνα και τις κρατήσεις σε άλλους εξειδικευμένους πράκτορες.
  * **Αυτοματοποιημένη δημιουργία περιεχομένου**: Μια ροή εργασίας στην οποία ένας πράκτορας συντάσσει περιεχόμενο, ένας άλλος το ελέγχει ως προς την ακρίβεια και τον τόνο και ένας τρίτος το δημοσιεύει.

### Μοτίβα πολλαπλών πρακτόρων

Τα συστήματα πολλαπλών πρακτόρων μπορούν να οργανωθούν με διάφορα μοτίβα, τα οποία καθορίζουν τον τρόπο με τον οποίο αλληλεπιδρούν:

  * **Ακολουθιακό**: Οι πράκτορες εργάζονται με προκαθορισμένη σειρά, όπως σε μια γραμμή συναρμολόγησης. Η έξοδος ενός πράκτορα γίνεται είσοδος για τον επόμενο.
  * **Ταυτόχρονο**: Οι πράκτορες εργάζονται παράλληλα σε διαφορετικά μέρη μιας εργασίας και τα αποτελέσματά τους συγκεντρώνονται στο τέλος.
  * **Υπό συνθήκη**: Η ροή εργασίας ακολουθεί διαφορετικές διαδρομές ανάλογα με την έξοδο ενός πράκτορα, παρόμοια με μια δήλωση if-then-else.

## 2\. Η αρχιτεκτονική Workflow του Microsoft Agent Framework

Το σύστημα ροών εργασίας του Agent Framework είναι μια προηγμένη μηχανή ενορχήστρωσης, σχεδιασμένη για τη διαχείριση σύνθετων αλληλεπιδράσεων μεταξύ πολλών πρακτόρων. Βασίζεται σε μια αρχιτεκτονική γραφήματος που χρησιμοποιεί ένα [μοντέλο εκτέλεσης τύπου Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf), όπου η επεξεργασία πραγματοποιείται σε συγχρονισμένα βήματα που ονομάζονται «supersteps».

### Βασικά στοιχεία

Η αρχιτεκτονική αποτελείται από τρία κύρια μέρη:

1.  **Εκτελεστές**: Αυτές είναι οι θεμελιώδεις μονάδες επεξεργασίας. Στα παραδείγματά μας, ένα `Agent` είναι ένας τύπος εκτελεστή. Κάθε εκτελεστής μπορεί να έχει πολλούς χειριστές μηνυμάτων, οι οποίοι ενεργοποιούνται αυτόματα ανάλογα με τον τύπο του μηνύματος που λαμβάνεται.
2.  **Ακμές**: Καθορίζουν τη διαδρομή που ακολουθούν τα μηνύματα μεταξύ των εκτελεστών. Οι ακμές μπορούν να έχουν συνθήκες, επιτρέποντας τη δυναμική δρομολόγηση πληροφοριών μέσα από το γράφημα της ροής εργασίας.
3.  **Ροή εργασίας**: Αυτό το στοιχείο ενορχηστρώνει ολόκληρη τη διαδικασία, διαχειρίζεται τους εκτελεστές, τις ακμές και τη συνολική ροή εκτέλεσης. Διασφαλίζει ότι τα μηνύματα επεξεργάζονται με τη σωστή σειρά και μεταδίδει συμβάντα για παρατηρησιμότητα.

*Διάγραμμα που απεικονίζει τα βασικά στοιχεία του συστήματος ροών εργασίας.*

Αυτή η δομή επιτρέπει τη δημιουργία ανθεκτικών και επεκτάσιμων εφαρμογών με χρήση θεμελιωδών μοτίβων, όπως ακολουθιακές αλυσίδες, fan-out/fan-in για παράλληλη επεξεργασία και λογική switch-case για ροές υπό συνθήκη.

## 3\. Πρακτικά παραδείγματα και ανάλυση κώδικα

Τώρα, ας εξερευνήσουμε πώς να υλοποιήσουμε διαφορετικά μοτίβα ροών εργασίας με χρήση του framework. Θα εξετάσουμε κώδικα τόσο σε Python όσο και σε .NET για κάθε παράδειγμα.

### Περίπτωση 1: Βασική ακολουθιακή ροή εργασίας

Αυτό είναι το απλούστερο μοτίβο, στο οποίο η έξοδος ενός πράκτορα μεταβιβάζεται απευθείας σε έναν άλλο. Το σενάριό μας αφορά έναν πράκτορα ξενοδοχείου `FrontDesk` που κάνει μια ταξιδιωτική πρόταση, η οποία στη συνέχεια αξιολογείται από έναν πράκτορα `Concierge`.

*Διάγραμμα της βασικής ροής εργασίας FrontDesk -\> Concierge.*

#### Υπόβαθρο σεναρίου

Ένας ταξιδιώτης ζητά μια πρόταση για το Παρίσι.

1.  Ο πράκτορας `FrontDesk`, σχεδιασμένος να είναι σύντομος, προτείνει επίσκεψη στο Μουσείο του Λούβρου.
2.  Ο πράκτορας `Concierge`, ο οποίος δίνει προτεραιότητα στις αυθεντικές εμπειρίες, λαμβάνει αυτή την πρόταση. Την αξιολογεί και παρέχει σχόλια, προτείνοντας μια πιο τοπική, λιγότερο τουριστική εναλλακτική.

#### Ανάλυση υλοποίησης σε Python

Στο παράδειγμα Python, πρώτα ορίζουμε και δημιουργούμε τους δύο πράκτορες, καθέναν με συγκεκριμένες οδηγίες.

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

Στη συνέχεια, χρησιμοποιείται το `WorkflowBuilder` για την κατασκευή του γραφήματος. Το `front_desk_agent` ορίζεται ως σημείο εκκίνησης και δημιουργείται μια ακμή που συνδέει την έξοδό του με το `reviewer_agent`.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = WorkflowBuilder(start_executor=front_desk_agent).add_edge(front_desk_agent, reviewer_agent).build()
```

Τέλος, η ροή εργασίας εκτελείται με την αρχική προτροπή του χρήστη.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### Ανάλυση υλοποίησης σε .NET (C\#)

Η υλοποίηση σε .NET ακολουθεί πολύ παρόμοια λογική. Αρχικά, ορίζονται σταθερές για τα ονόματα και τις οδηγίες των πρακτόρων.

```csharp
// 01.dotnet-agent-framework-workflow-ghmodel-basic.ipynb

const string ReviewerAgentName = "Concierge";
const string ReviewerAgentInstructions = @"
    You are a hotel concierge who has opinions about providing the most local and authentic experiences for travelers...";

const string FrontDeskAgentName = "FrontDesk";
const string FrontDeskAgentInstructions = @"
    You are a Front Desk Travel Agent with ten years of experience and are known for brevity...";
```

Οι πράκτορες .NET χρησιμοποιούν από κοινού ένα πρόγραμμα-πελάτη Responses που βασίζεται σε μοντέλο από το έργο Microsoft Foundry. Το `WorkflowBuilder` δρομολογεί την πρόταση της ρεσεψιόν στον αξιολογητή.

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

Στη συνέχεια, η ροή εργασίας εκτελείται με το μήνυμα του χρήστη και τα αποτελέσματα μεταδίδονται πίσω.

### Περίπτωση 2: Πολυσταδιακή ακολουθιακή ροή εργασίας

Αυτό το μοτίβο επεκτείνει τη βασική ακολουθία ώστε να περιλαμβάνει περισσότερους πράκτορες. Είναι ιδανικό για διαδικασίες που απαιτούν πολλαπλά στάδια βελτίωσης ή μετασχηματισμού.

#### Υπόβαθρο σεναρίου

Ένας χρήστης παρέχει μια εικόνα σαλονιού και ζητά μια προσφορά επίπλων.

1.  **Sales-Agent**: Εντοπίζει τα έπιπλα στην εικόνα και δημιουργεί μια λίστα.
2.  **Price-Agent**: Λαμβάνει τη λίστα των αντικειμένων και παρέχει αναλυτική διάσπαση τιμών, συμπεριλαμβανομένων οικονομικών, μεσαίων και premium επιλογών.
3.  **Quote-Agent**: Λαμβάνει τη λίστα με τις τιμές και τη μορφοποιεί ως επίσημο έγγραφο προσφοράς σε Markdown.

*Διάγραμμα της ροής εργασίας Sales -\> Price -\> Quote.*

#### Ανάλυση υλοποίησης σε Python

Ορίζονται τρεις πράκτορες, καθένας με εξειδικευμένο ρόλο. Η ροή εργασίας κατασκευάζεται με χρήση του `add_edge` για τη δημιουργία μιας αλυσίδας: `sales_agent` -\> `price_agent` -\> `quote_agent`.

```python
# 02.python-agent-framework-workflow-ghmodel-sequential.ipynb

# Create three specialized agents
sales_agent = chat_client.as_agent(...)
price_agent = chat_client.as_agent(...)
quote_agent = chat_client.as_agent(...)

# Build the sequential workflow
workflow = WorkflowBuilder(start_executor=sales_agent).add_edge(sales_agent, price_agent).add_edge(price_agent, quote_agent).build()
```

Η είσοδος είναι ένα `ChatMessage` που περιλαμβάνει τόσο κείμενο όσο και το URI της εικόνας. Το framework αναλαμβάνει να μεταβιβάζει την έξοδο κάθε πράκτορα στον επόμενο της ακολουθίας, μέχρι να δημιουργηθεί η τελική προσφορά.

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

#### Ανάλυση υλοποίησης σε .NET (C\#)

Το παράδειγμα .NET αντικατοπτρίζει την έκδοση Python. Δημιουργούνται τρεις πράκτορες (`salesAgent`, `priceAgent`, `quoteAgent`). Το `WorkflowBuilder` τους συνδέει διαδοχικά.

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

Το μήνυμα του χρήστη κατασκευάζεται με τα δεδομένα της εικόνας (ως bytes) και την προτροπή κειμένου. Η μέθοδος `InProcessExecution.RunStreamingAsync` ξεκινά τη ροή εργασίας και η τελική έξοδος καταγράφεται από τη ροή.

### Περίπτωση 3: Ταυτόχρονη ροή εργασίας

Αυτό το μοτίβο χρησιμοποιείται όταν οι εργασίες μπορούν να εκτελεστούν ταυτόχρονα για εξοικονόμηση χρόνου. Περιλαμβάνει «fan-out» προς πολλούς πράκτορες και «fan-in» για τη συγκέντρωση των αποτελεσμάτων.

#### Υπόβαθρο σεναρίου

Ένας χρήστης ζητά να σχεδιαστεί ένα ταξίδι στο Σιάτλ.

1.  **Διανομέας (Fan-Out)**: Το αίτημα του χρήστη αποστέλλεται ταυτόχρονα σε δύο πράκτορες.
2.  **Πράκτορας-Ερευνητής**: Ερευνά αξιοθέατα, τον καιρό και σημαντικά ζητήματα για ένα ταξίδι στο Σιάτλ τον Δεκέμβριο.
3.  **Πράκτορας-Σχεδιαστής**: Δημιουργεί ανεξάρτητα ένα λεπτομερές ταξιδιωτικό πρόγραμμα ανά ημέρα.
4.  **Συγκεντρωτής (Fan-In)**: Οι έξοδοι τόσο του ερευνητή όσο και του σχεδιαστή συλλέγονται και παρουσιάζονται μαζί ως το τελικό αποτέλεσμα.

*Διάγραμμα της ταυτόχρονης ροής εργασίας του Ερευνητή και του Σχεδιαστή.*

#### Ανάλυση υλοποίησης σε Python

Το notebook χρησιμοποιεί έναν εκτελεστή `InputDispatcher` για να στείλει το ίδιο αίτημα και στους δύο πράκτορες. Στη συνέχεια, το `WorkflowBuilder` διανέμει αυτό το μήνυμα και ορίζει και τους δύο πράκτορες ως εκτελεστές εξόδου:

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

Και οι δύο πράκτορες λαμβάνουν ανεξάρτητα το αρχικό αίτημα. Ο σχεδιαστής δημιουργεί ένα πρόγραμμα από αυτό το αίτημα· δεν μπορεί να χρησιμοποιήσει την απάντηση του ερευνητή σε αυτό το γράφημα. Μεταδώστε τα συμβάντα εξόδου της ροής εργασίας για να επισημάνετε κάθε απάντηση με το `event.executor_id` της· η σειρά ολοκλήρωσης μπορεί να διαφέρει, επομένως μην αποδίδετε σημασία με βάση τη θέση της απάντησης.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Αν ο σχεδιαστής πρέπει να χρησιμοποιήσει τα ευρήματα του ερευνητή, χρησιμοποιήστε μια ακολουθιακή ακμή αντί για fan-out:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Το ακολουθιακό γράφημα μεταβιβάζει την έξοδο του ερευνητή στον σχεδιαστή πριν ξεκινήσει η εκτέλεσή του. Ανατρέξτε στο [παράδειγμα ακολουθιακής ροής εργασίας](#case-2-multi-step-sequential-workflow) για το σχετικό μοτίβο.

#### Ανάλυση υλοποίησης σε .NET (C\#)

Σε .NET, αυτό το μοτίβο απαιτεί πιο ρητό ορισμό. Δημιουργούνται προσαρμοσμένοι εκτελεστές (`ConcurrentStartExecutor` και `ConcurrentAggregationExecutor`) για τη διαχείριση της λογικής fan-out και fan-in.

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

Στη συνέχεια, το `WorkflowBuilder` χρησιμοποιεί τα `AddFanOutEdge` και `AddFanInBarrierEdge` για να κατασκευάσει το γράφημα με αυτούς τους προσαρμοσμένους εκτελεστές και τους πράκτορες.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Περίπτωση 4: Ροή εργασίας υπό συνθήκη

Οι ροές εργασίας υπό συνθήκη εισάγουν λογική διακλάδωσης, επιτρέποντας στο σύστημα να ακολουθεί διαφορετικές διαδρομές ανάλογα με τα ενδιάμεσα αποτελέσματα.

#### Υπόβαθρο σεναρίου

Αυτή η ροή εργασίας αυτοματοποιεί τη δημιουργία και τη δημοσίευση ενός τεχνικού σεμιναρίου.

1.  **Evangelist-Agent**: Συντάσσει ένα προσχέδιο του σεμιναρίου με βάση ένα δοσμένο περίγραμμα και διευθύνσεις URL.
2.  **ContentReviewer-Agent**: Ελέγχει το προσχέδιο. Ελέγχει αν ο αριθμός λέξεων υπερβαίνει τις 200.
3.  **Διακλάδωση υπό συνθήκη**:
      * **Αν εγκριθεί (`Yes`)**: Η ροή εργασίας συνεχίζεται προς το `Publisher-Agent`.
      * **Αν απορριφθεί (`No`)**: Η ροή εργασίας διακόπτεται και εμφανίζεται ο λόγος απόρριψης.
4.  **Publisher-Agent**: Αν εγκριθεί το προσχέδιο, αυτός ο πράκτορας αποθηκεύει το περιεχόμενο σε ένα αρχείο Markdown.

#### Ανάλυση υλοποίησης σε Python

Αυτό το παράδειγμα χρησιμοποιεί μια προσαρμοσμένη συνάρτηση, `select_targets`, για την υλοποίηση της λογικής υπό συνθήκη. Αυτή η συνάρτηση μεταβιβάζεται στο `add_multi_selection_edge_group` και κατευθύνει τη ροή εργασίας με βάση το πεδίο `review_result` από την έξοδο του αξιολογητή.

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

Προσαρμοσμένοι εκτελεστές όπως το `to_reviewer_result` χρησιμοποιούνται για την ανάλυση της εξόδου JSON από τους πράκτορες και τη μετατροπή της σε αντικείμενα ισχυρού τύπου, τα οποία μπορεί να εξετάσει η συνάρτηση επιλογής.

#### Ανάλυση υλοποίησης σε .NET (C\#)

Σε .NET, ο συντάκτης χρησιμοποιεί μια σύνδεση έργου Grounding with Bing Search. Η δομημένη απόκριση του αξιολογητή γίνεται `ReviewResult`· οι συνθήκες ακμών με τύπους επιλέγουν τον εκδότη Code Interpreter ή την ειδοποίηση για αναθεώρηση.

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

Μόνο το `Yes` φτάνει στο `publishExecutor`· το `No` στέλνει τον λόγο και το προσχέδιο πίσω για αναθεώρηση. Ο εκτελεστής αξιολόγησης απορρίπτει οποιαδήποτε άλλη τιμή.

## Συμπέρασμα

Το Microsoft Agent Framework Workflow παρέχει μια ανθεκτική και ευέλικτη βάση για την ενορχήστρωση σύνθετων συστημάτων πολλαπλών πρακτόρων. Αξιοποιώντας την αρχιτεκτονική γραφήματος και τα βασικά του στοιχεία, οι προγραμματιστές μπορούν να σχεδιάζουν και να υλοποιούν προηγμένες ροές εργασίας τόσο σε Python όσο και σε .NET. Είτε η εφαρμογή σας απαιτεί απλή ακολουθιακή επεξεργασία, παράλληλη εκτέλεση ή δυναμική λογική υπό συνθήκη, το framework προσφέρει τα εργαλεία για τη δημιουργία ισχυρών, επεκτάσιμων λύσεων τεχνητής νοημοσύνης με ασφάλεια τύπων.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->