# Εξερεύνηση του Πλαισίου Microsoft Agent

![Agent Framework](../../../translated_images/el/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Εισαγωγή

Αυτό το μάθημα θα καλύψει:

- Κατανόηση του Πλαισίου Microsoft Agent: Κύρια Χαρακτηριστικά και Αξία  
- Εξερεύνηση των Βασικών Εννοιών του Πλαισίου Microsoft Agent
- Προηγμένα Πρότυπα MAF: Ροές εργασίας, Middleware, και Μνήμη

## Μαθησιακοί Στόχοι

Μετά την ολοκλήρωση αυτού του μαθήματος, θα γνωρίζετε πώς να:

- Δημιουργήσετε Παραγωγικούς Πράκτορες AI χρησιμοποιώντας το Πλαίσιο Microsoft Agent
- Εφαρμόσετε τα βασικά χαρακτηριστικά του Πλαισίου Microsoft Agent στις Περιστάσεις Χρήσης Πρακτόρων σας
- Χρησιμοποιήσετε προηγμένα πρότυπα περιλαμβάνοντας ροές εργασίας, middleware και παρατηρησιμότητα

## Παραδείγματα Κώδικα 

Παραδείγματα κώδικα για [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) μπορείτε να βρείτε σε αυτό το αποθετήριο στα αρχεία `xx-python-agent-framework` και `xx-dotnet-agent-framework`.

## Κατανόηση του Πλαισίου Microsoft Agent

![Framework Intro](../../../translated_images/el/framework-intro.077af16617cf130c.webp)

[Το Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) είναι το ενοποιημένο πλαίσιο της Microsoft για τη δημιουργία πρακτόρων τεχνητής νοημοσύνης. Προσφέρει ευελιξία για να ανταποκριθεί στη μεγάλη ποικιλία των πρακτόρων χρήσεων που παρατηρούνται τόσο σε παραγωγικά όσο και σε ερευνητικά περιβάλλοντα, συμπεριλαμβανομένων:

- **Σειριακή ορχήστρωση πρακτόρων** σε σενάρια όπου απαιτούνται εργασίες βήμα προς βήμα.
- **Παράλληλη ορχήστρωση** σε σενάρια όπου οι πράκτορες πρέπει να ολοκληρώνουν εργασίες ταυτόχρονα.
- **Ορχήστρωση ομαδικής συνομιλίας** σε σενάρια όπου οι πράκτορες μπορούν να συνεργαστούν σε μια εργασία.
- **Ορχήστρωση παράδοσης** σε σενάρια όπου οι πράκτορες μεταβιβάζουν την εργασία ο ένας στον άλλον καθώς ολοκληρώνονται οι υπο-εργασίες.
- **Μαγνητική ορχήστρωση** σε σενάρια όπου ένας διαχειριστής πράκτορας δημιουργεί και τροποποιεί μια λίστα εργασιών και χειρίζεται το συντονισμό των υπο-πρακτόρων για την ολοκλήρωση της εργασίας.

Για την παράδοση Πρακτόρων Τ.Ν. σε Παραγωγή, το MAF περιλαμβάνει επίσης δυνατότητες για:

- **Παρατηρησιμότητα** μέσω της χρήσης του OpenTelemetry όπου κάθε ενέργεια του Πράκτορα Τ.Ν., συμπεριλαμβανομένης της κλήσης εργαλείων, των βημάτων ορχήστρωσης, της ροής συλλογισμών και της παρακολούθησης απόδοσης μέσω των πινάκων ελέγχου του Microsoft Foundry.
- **Ασφάλεια** με τη φιλοξενία των πρακτόρων εγγενώς στο Microsoft Foundry, το οποίο περιλαμβάνει ελέγχους ασφαλείας όπως πρόσβαση βάσει ρόλου, χειρισμό ιδιωτικών δεδομένων και ενσωματωμένη ασφάλεια περιεχομένου.
- **Ανθεκτικότητα** καθώς τα νήματα και οι ροές εργασίας των πρακτόρων μπορούν να παύσουν, να επανεκκινηθούν και να ανακάμψουν από σφάλματα, επιτρέποντας μεγαλύτερης διάρκειας διαδικασίες.
- **Έλεγχος** καθώς υποστηρίζονται ροές εργασίας με ανθρώπινη παρέμβαση, όπου οι εργασίες επισημαίνονται ως απαιτούμενες έγκριση από άνθρωπο.

Το Microsoft Agent Framework εστιάζει επίσης στη διαλειτουργικότητα:

- **Να είναι ανεξάρτητο από σύννεφο** - Οι πράκτορες μπορούν να τρέχουν σε κοντέινερ, εντός επιχείρησης και σε πολλαπλά διαφορετικά σύννεφα.
- **Να είναι ανεξάρτητο από πάροχο** - Οι πράκτορες μπορούν να δημιουργούνται μέσω του προτιμώμενου SDK σας, συμπεριλαμβανομένων των Azure OpenAI και OpenAI.
- **Ενσωμάτωση ανοιχτών προτύπων** - Οι πράκτορες μπορούν να χρησιμοποιούν πρωτόκολλα όπως Agent-to-Agent (A2A) και Model Context Protocol (MCP) για την εύρεση και χρήση άλλων πρακτόρων και εργαλείων.
- **Πρόσθετα και Συνδέσεις** - Μπορούν να γίνουν συνδέσεις με υπηρεσίες δεδομένων και μνήμης όπως Microsoft Fabric, SharePoint, Pinecone και Qdrant.

Ας δούμε πως αυτές οι δυνατότητες εφαρμόζονται σε μερικές από τις βασικές έννοιες του Microsoft Agent Framework.

Εκτελέστε τον κώδικά σας Microsoft Agent Framework τοπικά, αναπτύξτε τον στο Microsoft Foundry ως φιλοξενούμενο πράκτορα, ή συνδέστε τον με έναν πράκτορα με prompt Foundry. Η χρήση ενός πράκτορα με prompt σημαίνει ότι το Foundry τρέχει την ορχήστρωση αυτού του πράκτορα· η ανάπτυξη φιλοξενούμενου πράκτορα σημαίνει ότι ο κώδικάς σας κατέχει την ορχήστρωση ενώ το Foundry διαχειρίζεται τη φιλοξενία. Εξετάστε [τους τύπους πρακτόρων Microsoft συνοπτικά στο Μάθημα 02](../../../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) για να διαχωρίσετε την επιλογή πλαισίου σας από τις επιλογές χρόνου εκτέλεσης και φιλοξενίας.

## Βασικές Έννοιες του Microsoft Agent Framework

### Πράκτορες

![Πλαίσιο Πρακτόρων](../../../translated_images/el/agent-components.410a06daf87b4fef.webp)

**Δημιουργία Πρακτόρων**

Η δημιουργία πρακτόρων γίνεται ορίζοντας την υπηρεσία συμπερασμού (Πάροχος LLM), ένα
σύνολο οδηγιών που ο Πράκτορας Τ.Ν. πρέπει να ακολουθήσει, και ένα ανατεθειμένο `name`.
Εγκαταστήστε τις εξαρτήσεις του μαθήματος και διαμορφώστε το έργο σας στο Microsoft Foundry
χρησιμοποιώντας τον [οδηγό ρύθμισης μαθήματος](../00-course-setup/README.md) πριν εκτελέσετε
αυτά τα παραδείγματα.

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

Για ένα αυτόνομο σημείο Azure OpenAI, δείτε το [παράδειγμα Azure OpenAI στο Μάθημα 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Αν χρησιμοποιείτε επίσης OpenAI, ορίστε `OPENAI_API_KEY` στο περιβάλλον σας. `OpenAIChatClient`
χρησιμοποιεί το API Απαντήσεων ενώ το `OpenAIChatCompletionClient` χρησιμοποιεί το API Συμπληρώσεων συνομιλίας.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

Για ένα συμβατό με OpenAI σημείο Συμπληρώσεων συνομιλίας, καθορίστε το βασικό URL και το μοντέλο.
Αυτό το παράδειγμα [MiniMax](https://platform.minimaxi.com/) απαιτεί επίσης `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Για απομακρυσμένους πράκτορες που χρησιμοποιούν το πρωτόκολλο A2A, δείτε το [παράδειγμα A2A στο Μάθημα 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Εκτέλεση Πρακτόρων**

Χρησιμοποιήστε `agent.run()` για μια πλήρη απάντηση. Για να λαμβάνετε ενημερώσεις καθώς φτάνουν,
επαναλάβετε πάνω από `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Κάθε εκτέλεση πράκτορα μπορεί επίσης να έχει επιλογές για προσαρμογή παραμέτρων όπως `max_tokens` που χρησιμοποιεί ο πράκτορας, `tools` που μπορεί να καλέσει ο πράκτορας, ακόμα και το ίδιο `model` που χρησιμοποιείται για τον πράκτορα.

Αυτό είναι χρήσιμο σε περιπτώσεις όπου απαιτούνται συγκεκριμένα μοντέλα ή εργαλεία για την ολοκλήρωση της εργασίας ενός χρήστη.

**Εργαλεία**

Τα εργαλεία μπορούν να οριστούν τόσο κατά τον ορισμό του πράκτορα:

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

όσο και κατά την εκτέλεση του πράκτορα:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Συνεδρίες Πρακτόρων**

Χρησιμοποιήστε `agent.create_session()` και περάστε την ίδια συνεδρία σε κάθε εκτέλεση για να διατηρήσετε
την κατάσταση της συνομιλίας κατά τις εναλλαγές. Μια εκτέλεση χωρίς συνεδρία δεν μοιράζεται το πλαίσιο
με μια μεταγενέστερη εκτέλεση.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Μπορείτε στη συνέχεια να σειριοποιήσετε τη συνεδρία για να την αποθηκεύσετε για μελλοντική χρήση:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Middleware Πρακτόρων**

Οι πράκτορες αλληλεπιδρούν με εργαλεία και LLM για να ολοκληρώσουν εργασίες του χρήστη. Σε ορισμένα σενάρια, θέλουμε να εκτελούμε ή να παρακολουθούμε τις ενδιάμεσες αλληλεπιδράσεις. Το middleware πρακτόρων μας επιτρέπει να το κάνουμε αυτό μέσω:

*Function Middleware*

Αυτό το middleware μας επιτρέπει να εκτελέσουμε μια ενέργεια μεταξύ του πράκτορα και μιας λειτουργίας/εργαλείου που θα καλεί. Ένα παράδειγμα χρήσης είναι όταν θέλετε να κάνετε καταγραφή κλήσης της λειτουργίας.

Στον παρακάτω κώδικα, το `next` ορίζει εάν πρέπει να καλεστεί το επόμενο middleware ή η ίδια η λειτουργία.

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

*Chat Middleware*

Αυτό το middleware μας επιτρέπει να εκτελούμε ή να καταγράφουμε ενέργειες μεταξύ του πράκτορα και των αιτημάτων μεταξύ του LLM.

Αυτό περιέχει σημαντικές πληροφορίες όπως τα `messages` που αποστέλλονται στην υπηρεσία Τ.Ν.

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

**Μνήμη Πρακτόρων**

Όπως καλύφθηκε στο μάθημα `Agentic Memory`, η μνήμη είναι ένα σημαντικό στοιχείο για την ικανότητα του πράκτορα να λειτουργεί σε διαφορετικά πλαίσια. Το MAF προσφέρει διάφορους τύπους μνήμης:

*Αποθήκευση εντός μνήμης*

Αυτή είναι η μνήμη που αποθηκεύεται σε συνεδρίες κατά τη διάρκεια του χρόνου εκτέλεσης της εφαρμογής.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Μόνιμα Μηνύματα*

Αυτή η μνήμη χρησιμοποιείται όταν αποθηκεύεται το ιστορικό συνομιλίας μεταξύ διαφορετικών συνεδριών. Ορίζεται με τη χρήση του `chat_message_store_factory` :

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

*Δυναμική Μνήμη*

Αυτή η μνήμη προστίθεται στο πλαίσιο πριν από την εκκίνηση των πρακτόρων. Αυτές οι μνήμες μπορούν να αποθηκευτούν σε εξωτερικές υπηρεσίες όπως το mem0:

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

**Παρατηρησιμότητα Πρακτόρων**

Η παρατηρησιμότητα είναι σημαντική για την κατασκευή αξιόπιστων και συντηρήσιμων πρακτορικών συστημάτων. Το MAF ενσωματώνεται με το OpenTelemetry για να παρέχει ιχνηλάτηση και μετρητές για καλύτερη παρατηρησιμότητα.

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

### Ροές Εργασίας

Το MAF προσφέρει ροές εργασίας που είναι προκαθορισμένα βήματα για την ολοκλήρωση μιας εργασίας και περιλαμβάνουν πράκτορες τεχνητής νοημοσύνης ως συστατικά στα βήματα αυτά.

Οι ροές εργασίας αποτελούνται από διάφορα συστατικά που επιτρέπουν καλύτερο έλεγχο της ροής. Επιτρέπουν επίσης **πολλαπλή ορχήστρωση πρακτόρων** και **σημεία επαναφοράς** για την αποθήκευση καταστάσεων ροής εργασίας.

Τα βασικά συστατικά μιας ροής εργασίας είναι:

**Εκτελεστές**

Οι εκτελεστές λαμβάνουν εισερχόμενα μηνύματα, εκτελούν τις ανατιθέμενες εργασίες, και παράγουν ένα εξαγόμενο μήνυμα. Αυτό προωθεί τη ροή εργασίας προς την ολοκλήρωση της μεγαλύτερης εργασίας. Οι εκτελεστές μπορεί να είναι είτε πράκτορες Τ.Ν. είτε προσαρμοσμένη λογική.

**Ακμές**

Οι ακμές χρησιμοποιούνται για τον ορισμό της ροής των μηνυμάτων σε μια ροή εργασίας. Αυτές μπορεί να είναι:

*Άμεσες Ακμές* - Απλές συνδέσεις ένα προς ένα μεταξύ εκτελεστών:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Υπό Όρους Ακμές* - Ενεργοποιούνται μετά την εκπλήρωση μιας συγκεκριμένης προϋπόθεσης. Για παράδειγμα, όταν τα δωμάτια ξενοδοχείου δεν είναι διαθέσιμα, ένας εκτελεστής μπορεί να προτείνει άλλες επιλογές.

*Διακόπτης-περίπτωση Ακμές* - Κατευθύνουν μηνύματα σε διαφορετικούς εκτελεστές βάσει ορισμένων συνθηκών. Για παράδειγμα, αν ένας πελάτης ταξιδιού έχει προτεραιότητα πρόσβασης, οι εργασίες του θα χειριστούν μέσω άλλης ροής εργασίας.

*Ακμές διακλάδωσης προς τα έξω* - Στέλνουν ένα μήνυμα σε πολλαπλούς προορισμούς.

*Ακμές διακλάδωσης προς τα μέσα* - Συγκεντρώνουν πολλαπλά μηνύματα από διαφορετικούς εκτελεστές και τα στέλνουν σε έναν προορισμό.

**Γεγονότα**

Για να παρέχει καλύτερη παρατηρησιμότητα στις ροές εργασίας, το MAF προσφέρει ενσωματωμένα γεγονότα για την εκτέλεση, συμπεριλαμβανομένων:

- `WorkflowStartedEvent`  - Η εκτέλεση της ροής εργασίας ξεκινά
- `WorkflowOutputEvent` - Η ροή εργασίας παράγει ένα αποτέλεσμα
- `WorkflowErrorEvent` - Η ροή εργασίας αντιμετωπίζει σφάλμα
- `ExecutorInvokeEvent`  - Ο εκτελεστής ξεκινά την επεξεργασία
- `ExecutorCompleteEvent`  - Ο εκτελεστής ολοκληρώνει την επεξεργασία
- `RequestInfoEvent` - Ένα αίτημα εκδίδεται

## Προχωρημένα Πρότυπα MAF

Τα παραπάνω τμήματα καλύπτουν τις βασικές έννοιες του Microsoft Agent Framework. Καθώς δημιουργείτε πιο πολύπλοκους πράκτορες, εδώ είναι μερικά προχωρημένα πρότυπα προς εξέταση:

- **Σύνθεση Middleware**: Αλυσίδωση πολλών χειριστών middleware (καταγραφή, έλεγχος ταυτότητας, περιορισμός ρυθμού) χρησιμοποιώντας function και chat middleware για λεπτομερή έλεγχο της συμπεριφοράς των πρακτόρων.
- **Σημεία Επαναφοράς Ροής Εργασίας**: Χρησιμοποιήστε γεγονότα ροής εργασίας και σειριοποίηση για την αποθήκευση και επανάληψη μακροχρόνιων διαδικασιών πρακτόρων.
- **Δυναμική Επιλογή Εργαλείων**: Συνδυάστε RAG πάνω σε περιγραφές εργαλείων με την καταχώρηση εργαλείων του MAF για να παρουσιάσετε μόνο σχετικά εργαλεία ανά ερώτημα.
- **Πολυ-πρακτορική Παράδοση**: Χρησιμοποιήστε τις ακμές ροής εργασίας και την υπό όρους δρομολόγηση για να οργανώσετε παραδόσεις μεταξύ εξειδικευμένων πρακτόρων.

## Φιλοξενία Πρακτόρων LangChain / LangGraph στο Microsoft Foundry

Το Microsoft Agent Framework είναι **διαλειτουργικό ως πλαίσιο** — δεν είστε περιορισμένοι μόνο σε πράκτορες γραμμένους με το MAF. Αν έχετε ήδη έναν πράκτορα δημιουργημένο με **LangChain** ή **LangGraph**, μπορείτε να τον τρέξετε ως **φιλοξενούμενο πράκτορα Microsoft Foundry**, ώστε το Foundry να διαχειρίζεται το runtime, τις συνεδρίες, την κλιμάκωση, την ταυτότητα και τα τελικά σημεία πρωτοκόλλου, ενώ η λογική του πράκτορα παραμένει στο LangGraph.

Αυτό επιτυγχάνεται με το πακέτο `langchain_azure_ai.agents.hosting`, το οποίο εκθέτει ένα μεταγλωττισμένο γράφο LangGraph μέσω των ίδιων πρωτοκόλλων που χρησιμοποιούν οι φιλοξενούμενοι πράκτορες του Foundry.

**1. Εγκατάσταση της επιπλέον φιλοξενίας:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Η επιπλέον εγκατάσταση `hosting` εγκαθιστά τις βιβλιοθήκες πρωτοκόλλου Foundry: `azure-ai-agentserver-responses` (το συμβατό με OpenAI `/responses` endpoint) και `azure-ai-agentserver-invocations` (το γενικό `/invocations` endpoint).

**2. Επιλογή πρωτοκόλλου φιλοξενίας:**

| Πρωτόκολλο | Κλάση Υποδοχής | Τελικό Σημείο | Χρήση |
|----------|-----------|----------|----------|
| **Απαντήσεις** | `ResponsesHostServer` | `/responses` | Θέλετε συνομιλία συμβατή με OpenAI, ροή δεδομένων, ιστορικό απαντήσεων και νηματοποίηση συνομιλίας — η προτεινόμενη προκαθορισμένη για συνομιλιακούς πράκτορες. |
| **Κλήσεις** | `InvocationsHostServer` | `/invocations` | Χρειάζεστε προσαρμοσμένο σχήμα JSON, ένα τελικό σημείο τύπου webhook, ή μη συνομιλιακή επεξεργασία. |

Επειδή **το API Απαντήσεων είναι το πρωτεύον API για την ανάπτυξη πρακτόρων στο Foundry**, ξεκινήστε με `ResponsesHostServer` για τους περισσότερους πράκτορες.

**3. Διαμόρφωση μεταβλητών περιβάλλοντος** (`az login` πρώτα ώστε το `DefaultAzureCredential` να μπορεί να ελέγξει ταυτότητα):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Όταν ο πράκτορας τρέξει αργότερα ως φιλοξενούμενος πράκτορας στο Foundry, η πλατφόρμα εισάγει το `FOUNDRY_PROJECT_ENDPOINT` αυτόματα.

**4. Έκθεση πράκτορα LangGraph μέσω του πρωτοκόλλου Απαντήσεων:**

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

Τρέξτε το τοπικά με `python main.py`, και μετά στείλτε ένα αίτημα Απαντήσεων στο `http://localhost:8088/responses`.

**Κύριες συμπεριφορές:**

- **Συνομιλίες**: Οι πελάτες συνεχίζουν μια συνομιλία περνώντας `previous_response_id` ή ταυτότητα `conversation`. Αν ο γράφος σας είναι μεταγλωττισμένος με LangGraph checkpointer, το Foundry συνδέει την κατάσταση συνομιλίας στον σημείο επαναφοράς (χρησιμοποιήστε ανθεκτικό σημείο επαναφοράς σε παραγωγή· το `MemorySaver` είναι κατάλληλο για τοπικές δοκιμές).
- **Ανθρώπινη παρεμβολή**: Αν ο γράφος σας χρησιμοποιεί LangGraph `interrupt()`, το `ResponsesHostServer` εμφανίζει την εκκρεμή διακοπή ως αντικείμενο `function_call` / `mcp_approval_request` στο API Απαντήσεων, και οι πελάτες συνεχίζουν με το αντίστοιχο `function_call_output` / `mcp_approval_response`.
- **Ανάπτυξη σε Foundry**: Χρησιμοποιήστε το Azure Developer CLI — `azd ext install azure.ai.agents`, `azd ai agent init -m <manifest>`, `azd ai agent run` (τοπικά, απαιτεί Docker), μετά `azd provision` και `azd deploy`. Η ανάπτυξη φιλοξενούμενου πράκτορα απαιτεί το ρόλο **Foundry Project Manager**.

Μία εκτελέσιμη έκδοση αυτού του παραδείγματος βρίσκεται στο [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Για την πλήρη παρουσίαση (πρωτόκολλο Κλήσεων, προσαρμοσμένα σχήματα αιτημάτων, και αντιμετώπιση προβλημάτων), δείτε [Φιλοξενία πρακτόρων LangGraph ως φιλοξενούμενων πρακτόρων Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Παραδείγματα Κώδικα 

Παραδείγματα κώδικα για το Microsoft Agent Framework μπορούν να βρεθούν σε αυτό το αποθετήριο στα αρχεία `xx-python-agent-framework` και `xx-dotnet-agent-framework`.

## Έχετε Περισσότερες Ερωτήσεις για το Microsoft Agent Framework;

Συμμετάσχετε στο [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) για να συναντήσετε άλλους μαθητές, να παρακολουθήσετε ώρες γραφείου και να λάβετε απαντήσεις στις ερωτήσεις σας για τους AI Agents.
## Προηγούμενο Μάθημα

[Μνήμη για AI Agents](../13-agent-memory/README.md)

## Επόμενο Μάθημα

[Κατασκευή Πρακτόρων Χρήσης Υπολογιστή (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->