# Δημιουργία εφαρμογών πολλαπλών πρακτόρων με το Microsoft Agent Framework Workflow

Αυτό το εκπαιδευτικό υλικό θα σας καθοδηγήσει στην κατανόηση και τη δημιουργία εφαρμογών πολλαπλών πρακτόρων με χρήση του Microsoft Agent Framework. Θα εξερευνήσουμε τις βασικές έννοιες των συστημάτων πολλαπλών πρακτόρων, θα εμβαθύνουμε στην αρχιτεκτονική του στοιχείου Workflow του framework και θα δούμε πρακτικά παραδείγματα σε Python και .NET για διαφορετικά μοτίβα ροής εργασιών.

### Προαπαιτούμενα του Microsoft Foundry για τη ροή εργασιών υπό συνθήκη

Η ροή εργασιών υπό συνθήκη του μαθήματος 8 απαιτεί ένα έργο Foundry με ανάπτυξη που υποστηρίζει το Responses API, δομημένη έξοδο και τα ενσωματωμένα εργαλεία του δείγματος. Απαιτεί επίσης έναν επί πληρωμή **Grounding with Bing Search** πόρο συνδεδεμένο με το έργο. Η συνδεδεμένη ταυτότητα χρειάζεται **Foundry User** στο έργο και δικαίωμα χρήσης της σύνδεσης Bing. Ζητήστε από έναν διαχειριστή έργου με ρόλο **Foundry Project Manager** να δημιουργήσει ή να αλλάξει τη σύνδεση. Ακολουθήστε τις οδηγίες στην ενότητα [Ρύθμιση μαθήματος](../../../00-course-setup/README.md) για σύνδεση στο Azure και ρύθμιση της σύνδεσης.

## 1\. Κατανόηση των συστημάτων πολλαπλών πρακτόρων

Ένας πράκτορας τεχνητής νοημοσύνης είναι ένα σύστημα που υπερβαίνει τις δυνατότητες ενός τυπικού Μεγάλου Γλωσσικού Μοντέλου (LLM). Μπορεί να αντιλαμβάνεται το περιβάλλον του, να λαμβάνει αποφάσεις και να ενεργεί για την επίτευξη συγκεκριμένων στόχων. Ένα σύστημα πολλαπλών πρακτόρων περιλαμβάνει αρκετούς τέτοιους πράκτορες που συνεργάζονται για να επιλύσουν ένα πρόβλημα το οποίο θα ήταν δύσκολο ή αδύνατο να αντιμετωπίσει μόνος του ένας πράκτορας.

### Συνήθη σενάρια εφαρμογής

  * **Επίλυση σύνθετων προβλημάτων**: Διάσπαση μιας μεγάλης εργασίας (π.χ., οργάνωση μιας εταιρικής εκδήλωσης) σε μικρότερες επιμέρους εργασίες που αναλαμβάνουν εξειδικευμένοι πράκτορες (π.χ., ένας πράκτορας προϋπολογισμού, ένας πράκτορας εφοδιαστικής και ένας πράκτορας μάρκετινγκ).
  * **Εικονικοί βοηθοί**: Ένας κύριος πράκτορας-βοηθός αναθέτει εργασίες όπως τον προγραμματισμό, την έρευνα και τις κρατήσεις σε άλλους εξειδικευμένους πράκτορες.
  * **Αυτοματοποιημένη δημιουργία περιεχομένου**: Μια ροή εργασιών όπου ένας πράκτορας συντάσσει περιεχόμενο, ένας άλλος ελέγχει την ακρίβεια και τον τόνο του και ένας τρίτος το δημοσιεύει.

### Μοτίβα πολλαπλών πρακτόρων

Τα συστήματα πολλαπλών πρακτόρων μπορούν να οργανωθούν με διάφορα μοτίβα, τα οποία καθορίζουν τον τρόπο αλληλεπίδρασής τους:

  * **Διαδοχικό**: Οι πράκτορες εργάζονται με προκαθορισμένη σειρά, όπως σε μια γραμμή συναρμολόγησης. Η έξοδος ενός πράκτορα γίνεται είσοδος για τον επόμενο.
  * **Ταυτόχρονο**: Οι πράκτορες εργάζονται παράλληλα σε διαφορετικά τμήματα μιας εργασίας και τα αποτελέσματά τους συγκεντρώνονται στο τέλος.
  * **Υπό συνθήκη**: Η ροή εργασιών ακολουθεί διαφορετικές διαδρομές ανάλογα με την έξοδο ενός πράκτορα, όπως σε μια εντολή if-then-else.

## 2\. Η αρχιτεκτονική Workflow του Microsoft Agent Framework

Το σύστημα ροών εργασιών του Agent Framework είναι μια προηγμένη μηχανή ενορχήστρωσης, σχεδιασμένη για τη διαχείριση σύνθετων αλληλεπιδράσεων μεταξύ πολλών πρακτόρων. Βασίζεται σε αρχιτεκτονική γράφου που χρησιμοποιεί ένα [μοντέλο εκτέλεσης τύπου Pregel](https://kowshik.github.io/JPregel/pregel_paper.pdf), όπου η επεξεργασία γίνεται σε συγχρονισμένα βήματα που ονομάζονται «υπερβήματα».

### Βασικά στοιχεία

Η αρχιτεκτονική αποτελείται από τρία κύρια μέρη:

1.  **Εκτελεστές**: Αυτές είναι οι θεμελιώδεις μονάδες επεξεργασίας. Στα παραδείγματά μας, ένα `Agent` είναι ένας τύπος εκτελεστή. Κάθε εκτελεστής μπορεί να έχει πολλούς χειριστές μηνυμάτων, οι οποίοι καλούνται αυτόματα ανάλογα με τον τύπο του μηνύματος που λαμβάνεται.
2.  **Ακμές**: Καθορίζουν τη διαδρομή που ακολουθούν τα μηνύματα μεταξύ των εκτελεστών. Οι ακμές μπορούν να έχουν συνθήκες, επιτρέποντας τη δυναμική δρομολόγηση πληροφοριών μέσα από τον γράφο της ροής εργασιών.
3.  **Ροή εργασιών**: Αυτό το στοιχείο ενορχηστρώνει ολόκληρη τη διαδικασία, διαχειρίζεται τους εκτελεστές, τις ακμές και τη συνολική ροή εκτέλεσης. Εξασφαλίζει ότι τα μηνύματα επεξεργάζονται με τη σωστή σειρά και μεταδίδει συμβάντα για παρατηρησιμότητα.

*Διάγραμμα που απεικονίζει τα βασικά στοιχεία του συστήματος ροών εργασιών.*

Αυτή η δομή επιτρέπει τη δημιουργία ισχυρών και κλιμακώσιμων εφαρμογών με χρήση βασικών μοτίβων όπως οι διαδοχικές αλυσίδες, η διακλάδωση/και η συγκέντρωση για παράλληλη επεξεργασία, καθώς και η λογική switch-case για ροές υπό συνθήκη.

## 3\. Πρακτικά παραδείγματα και ανάλυση κώδικα

Ας εξερευνήσουμε τώρα πώς υλοποιούνται διαφορετικά μοτίβα ροής εργασιών με χρήση του framework. Για κάθε παράδειγμα θα δούμε κώδικα τόσο σε Python όσο και σε .NET.

### Παράδειγμα 1: Βασική διαδοχική ροή εργασιών

Αυτό είναι το απλούστερο μοτίβο, όπου η έξοδος ενός πράκτορα μεταβιβάζεται απευθείας σε έναν άλλο. Στο σενάριό μας, ένας πράκτορας ξενοδοχειακής υποδοχής `FrontDesk` προτείνει έναν προορισμό ταξιδιού και στη συνέχεια η πρόταση εξετάζεται από έναν πράκτορα `Concierge` .

*Διάγραμμα της βασικής ροής εργασιών Υποδοχής -\> Θυρωρού.*

#### Ιστορικό σεναρίου

Ένας ταξιδιώτης ζητά μια πρόταση για το Παρίσι.

1.  Ο `FrontDesk` πράκτορας, σχεδιασμένος να είναι σύντομος, προτείνει επίσκεψη στο Μουσείο του Λούβρου.
2.  Ο `Concierge` πράκτορας, που δίνει προτεραιότητα στις αυθεντικές εμπειρίες, λαμβάνει αυτή την πρόταση. Την εξετάζει και παρέχει σχόλια, προτείνοντας μια πιο τοπική εναλλακτική με λιγότερους τουρίστες.

#### Ανάλυση υλοποίησης σε Python

Στο παράδειγμα Python, αρχικά ορίζουμε και δημιουργούμε τους δύο πράκτορες, καθέναν με συγκεκριμένες οδηγίες.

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

Στη συνέχεια, το `WorkflowBuilder` χρησιμοποιείται για την κατασκευή του γράφου. Το `front_desk_agent` εκκινεί τη ροή εργασιών και μεταβιβάζει την απόκρισή του στον `reviewer_agent`. Η απόκριση του αξιολογητή είναι η έξοδος της ροής εργασιών.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

workflow = (
    WorkflowBuilder(start_executor=front_desk_agent, output_from=[reviewer_agent])
    .add_edge(front_desk_agent, reviewer_agent)
    .build()
)
```

Τέλος, η ροή εργασιών εκτελείται με την αρχική προτροπή του χρήστη.

```python
# 01.python-agent-framework-workflow-ghmodel-basic.ipynb

result =''
# run executes the workflow; get_outputs() returns the output executor's result.
events = await workflow.run('I would like to go to Paris.')
outputs = events.get_outputs()
result = outputs[0].text if outputs else ''
```

#### .NET (C\#) Ανάλυση υλοποίησης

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

Οι πράκτορες .NET μοιράζονται έναν πελάτη Responses που υποστηρίζεται από μοντέλο, από το έργο Microsoft Foundry. `WorkflowBuilder` δρομολογεί την πρόταση της υποδοχής στον αξιολογητή.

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

Στη συνέχεια εκτελείται η ροή εργασιών με το μήνυμα του χρήστη και τα αποτελέσματα μεταδίδονται πίσω.

### Παράδειγμα 2: Διαδοχική ροή εργασιών πολλών βημάτων

Αυτό το μοτίβο επεκτείνει τη βασική ακολουθία, συμπεριλαμβάνοντας περισσότερους πράκτορες. Είναι ιδανικό για διαδικασίες που απαιτούν πολλαπλά στάδια βελτίωσης ή μετασχηματισμού.

#### Ιστορικό σεναρίου

Ένας χρήστης ζητά προσφορά επίπλων με βάση περιγραφή ή εικόνα ενός καθιστικού.

1.  **Πράκτορας πωλήσεων**: Εντοπίζει τα έπιπλα και δημιουργεί μια λίστα.
2.  **Πράκτορας τιμολόγησης**: Λαμβάνει τη λίστα των ειδών και παρέχει λεπτομερή ανάλυση τιμών, με οικονομικές, μεσαίες και premium επιλογές.
3.  **Πράκτορας προσφορών**: Λαμβάνει τη λίστα με τις τιμές και τη μορφοποιεί ως επίσημο έγγραφο προσφοράς σε Markdown.

*Διάγραμμα της ροής εργασιών Πωλήσεων -\> Τιμολόγησης -\> Προσφοράς.*

#### Ανάλυση υλοποίησης σε Python

Ορίζονται τρεις πράκτορες, καθένας με εξειδικευμένο ρόλο. Η ροή εργασιών κατασκευάζεται με χρήση του `add_edge` για τη δημιουργία μιας αλυσίδας: `sales_agent` -\> `price_agent` -\> `quote_agent`.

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

Η είσοδος είναι μια περιγραφή του δωματίου σε μορφή κειμένου. Κάθε πράκτορας μεταβιβάζει την απόκρισή του στον επόμενο. Η απόκριση του πράκτορα προσφορών είναι η έξοδος της ροής εργασιών.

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

#### .NET (C\#) Ανάλυση υλοποίησης

Το παράδειγμα .NET αντικατοπτρίζει την έκδοση Python. Δημιουργούνται τρεις πράκτορες (`salesAgent`, `priceAgent`, `quoteAgent`) . Το `WorkflowBuilder` τους συνδέει διαδοχικά.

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

Το μήνυμα του χρήστη δημιουργείται με τα δεδομένα εικόνας (ως byte) και την προτροπή κειμένου. Η μέθοδος `InProcessExecution.RunStreamingAsync` εκκινεί τη ροή εργασιών και η τελική έξοδος λαμβάνεται από τη ροή.

### Παράδειγμα 3: Ταυτόχρονη ροή εργασιών

Αυτό το μοτίβο χρησιμοποιείται όταν οι εργασίες μπορούν να εκτελεστούν ταυτόχρονα για εξοικονόμηση χρόνου. Περιλαμβάνει «διακλάδωση» προς πολλούς πράκτορες και «συγκέντρωση» των αποτελεσμάτων.

#### Ιστορικό σεναρίου

Ένας χρήστης ζητά να οργανωθεί ένα ταξίδι στο Σιάτλ.

1.  **Πράκτορας δρομολόγησης (Διακλάδωση)**: Το αίτημα του χρήστη αποστέλλεται ταυτόχρονα σε δύο πράκτορες.
2.  **Πράκτορας έρευνας**: Ερευνά αξιοθέατα, τον καιρό και βασικά ζητήματα για ένα ταξίδι στο Σιάτλ τον Δεκέμβριο.
3.  **Πράκτορας σχεδιασμού**: Δημιουργεί ανεξάρτητα ένα λεπτομερές ημερήσιο πρόγραμμα ταξιδιού.
4.  **Συγκεντρωτής (Συγκέντρωση)**: Οι έξοδοι τόσο του ερευνητή όσο και του σχεδιαστή συλλέγονται και παρουσιάζονται μαζί ως το τελικό αποτέλεσμα.

*Διάγραμμα της ταυτόχρονης ροής εργασιών Ερευνητή και Σχεδιαστή.*

#### Ανάλυση υλοποίησης σε Python

Το σημειωματάριο χρησιμοποιεί έναν `InputDispatcher` εκτελεστή για να στείλει το ίδιο αίτημα και στους δύο πράκτορες. `WorkflowBuilder` στη συνέχεια διακλαδώνει αυτό το μήνυμα και ορίζει και τους δύο πράκτορες ως εκτελεστές εξόδου:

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

Και οι δύο πράκτορες λαμβάνουν ανεξάρτητα το αρχικό αίτημα. Ο σχεδιαστής δημιουργεί ένα πρόγραμμα βάσει αυτού του αιτήματος· σε αυτόν τον γράφο δεν μπορεί να χρησιμοποιήσει την απόκριση του ερευνητή. Μεταδώστε τα συμβάντα εξόδου της ροής εργασιών για να επισημάνετε κάθε απάντηση με τον `event.executor_id`της· η σειρά ολοκλήρωσης μπορεί να διαφέρει, επομένως μην αποδίδετε σημασία με βάση τη θέση της απόκρισης.

```python
async for event in workflow.run("Plan a trip to Seattle in December", stream=True):
    if event.type == "output":
        print(f"{event.executor_id}: {event.data.text}")
```

Αν ο σχεδιαστής πρέπει να χρησιμοποιεί τα ευρήματα του ερευνητή, χρησιμοποιήστε διαδοχική ακμή αντί για διακλάδωση:

```python
workflow = (
    WorkflowBuilder(start_executor=research_agent, output_executors=[plan_agent])
    .add_edge(research_agent, plan_agent)
    .build()
)
```

Ο διαδοχικός γράφος μεταβιβάζει την έξοδο του ερευνητή στον σχεδιαστή πριν αυτός εκτελεστεί. Δείτε το [παράδειγμα διαδοχικής ροής εργασιών](#case-2-multi-step-sequential-workflow) για το μοτίβο.

#### .NET (C\#) Ανάλυση υλοποίησης

Στο .NET, αυτό το μοτίβο απαιτεί πιο ρητό ορισμό. Δημιουργούνται προσαρμοσμένοι εκτελεστές (`ConcurrentStartExecutor` και `ConcurrentAggregationExecutor`) για τη διαχείριση της λογικής διακλάδωσης και συγκέντρωσης.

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

Το `WorkflowBuilder` στη συνέχεια χρησιμοποιεί τα `AddFanOutEdge` και `AddFanInBarrierEdge` για να κατασκευάσει τον γράφο με αυτούς τους προσαρμοσμένους εκτελεστές και τους πράκτορες.

```csharp
// 03.dotnet-agent-framework-workflow-ghmodel-concurrent.ipynb

var workflow = new WorkflowBuilder(startExecutor)
            .AddFanOutEdge(startExecutor, targets: [researcherAgent, plannerAgent])
            .AddFanInBarrierEdge(sources: [researcherAgent, plannerAgent], target: aggregationExecutor)
            .WithOutputFrom(aggregationExecutor)
            .Build();
```

### Παράδειγμα 4: Ροή εργασιών υπό συνθήκη

Οι ροές εργασιών υπό συνθήκη εισάγουν λογική διακλάδωσης, επιτρέποντας στο σύστημα να ακολουθεί διαφορετικές διαδρομές με βάση ενδιάμεσα αποτελέσματα.

#### Ιστορικό σεναρίου

Αυτή η ροή εργασιών αυτοματοποιεί τη δημιουργία και τη δημοσίευση ενός τεχνικού εκπαιδευτικού οδηγού.

1.  **Πράκτορας ευαγγελισμού**: Συντάσσει ένα προσχέδιο του οδηγού με βάση μια δεδομένη διάρθρωση και διευθύνσεις URL.
2.  **Πράκτορας ελέγχου περιεχομένου**: Εξετάζει το προσχέδιο και ελέγχει αν έχει περισσότερες από 200 λέξεις.
3.  **Κλάδος υπό συνθήκη**:
      * **Αν εγκριθεί (`Yes`)**: Η ροή εργασιών συνεχίζεται προς τον `Publisher-Agent`.
      * **Αν απορριφθεί (`No`)**: Η ροή εργασιών σταματά και εμφανίζει τον λόγο απόρριψης.
4.  **Πράκτορας δημοσίευσης**: Αν το προσχέδιο εγκριθεί, αυτός ο πράκτορας αποθηκεύει το περιεχόμενο σε αρχείο Markdown.

#### Ανάλυση υλοποίησης σε Python

Αυτό το παράδειγμα χρησιμοποιεί μια προσαρμοσμένη συνάρτηση, `select_targets`, για την υλοποίηση της λογικής υπό συνθήκη. Αυτή η συνάρτηση μεταβιβάζεται στο `add_multi_selection_edge_group` και κατευθύνει τη ροή εργασιών με βάση το πεδίο `review_result` από την έξοδο του αξιολογητή.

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

Προσαρμοσμένοι εκτελεστές όπως ο `to_reviewer_result` χρησιμοποιούνται για την ανάλυση της εξόδου JSON των πρακτόρων και τη μετατροπή της σε αντικείμενα με ισχυρή τυποποίηση, τα οποία μπορεί να ελέγξει η συνάρτηση επιλογής.

#### .NET (C\#) Ανάλυση υλοποίησης

Στο .NET, ο συντάκτης χρησιμοποιεί μια σύνδεση Grounding with Bing Search του έργου. Η δομημένη απόκριση του αξιολογητή γίνεται ένα `ReviewResult`· οι συνθήκες ακμών με τυποποιημένα δεδομένα επιλέγουν τον εκδότη Code Interpreter ή την ειδοποίηση για αναθεώρηση.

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

Μόνο το `Yes` φτάνει στο `publishExecutor`; `No` στέλνει τον λόγο και το προσχέδιο πίσω για αναθεώρηση. Ο εκτελεστής ελέγχου απορρίπτει οποιαδήποτε άλλη τιμή.

## Συμπέρασμα

Το Microsoft Agent Framework Workflow παρέχει μια ισχυρή και ευέλικτη βάση για την ενορχήστρωση σύνθετων συστημάτων πολλαπλών πρακτόρων. Αξιοποιώντας την αρχιτεκτονική γράφου και τα βασικά του στοιχεία, οι προγραμματιστές μπορούν να σχεδιάσουν και να υλοποιήσουν εξελιγμένες ροές εργασιών τόσο σε Python όσο και σε .NET. Είτε η εφαρμογή σας απαιτεί απλή διαδοχική επεξεργασία, παράλληλη εκτέλεση ή δυναμική λογική υπό συνθήκη, το framework προσφέρει τα εργαλεία για τη δημιουργία ισχυρών, κλιμακώσιμων και ασφαλών ως προς τους τύπους λύσεων που υποστηρίζονται από τεχνητή νοημοσύνη.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->