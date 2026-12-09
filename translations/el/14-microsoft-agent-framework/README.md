# Εξερευνώντας το Microsoft Agent Framework

![Πλαίσιο Agent](../../../translated_images/el/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Εισαγωγή

Σε αυτό το μάθημα θα καλύψουμε:

- Κατανόηση του Microsoft Agent Framework: βασικά χαρακτηριστικά και αξία  
- Εξερεύνηση των βασικών εννοιών του Microsoft Agent Framework
- Προηγμένα μοτίβα MAF: ροές εργασιών, ενδιάμεσο λογισμικό και μνήμη

## Στόχοι μάθησης

Μετά την ολοκλήρωση αυτού του μαθήματος, θα γνωρίζετε πώς να:

- Δημιουργείτε AI Agent έτοιμους για παραγωγή χρησιμοποιώντας το Microsoft Agent Framework
- Εφαρμόζετε τα βασικά χαρακτηριστικά του Microsoft Agent Framework στις περιπτώσεις χρήσης agentic συστημάτων σας
- Χρησιμοποιείτε προηγμένα μοτίβα, όπως ροές εργασιών, ενδιάμεσο λογισμικό και παρατηρησιμότητα

## Δείγματα κώδικα 

Τα δείγματα κώδικα για το [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) βρίσκονται σε αυτό το αποθετήριο, στα αρχεία `xx-python-agent-framework` και `xx-dotnet-agent-framework`.

## Κατανόηση του Microsoft Agent Framework

![Εισαγωγή στο πλαίσιο](../../../translated_images/el/framework-intro.077af16617cf130c.webp)

Το [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) είναι το ενοποιημένο πλαίσιο της Microsoft για τη δημιουργία AI agent. Προσφέρει την ευελιξία να καλύψει το ευρύ φάσμα περιπτώσεων χρήσης agentic συστημάτων που συναντώνται τόσο σε περιβάλλοντα παραγωγής όσο και σε ερευνητικά περιβάλλοντα, συμπεριλαμβανομένων των εξής:

- **Ενορχήστρωση διαδοχικών Agent** σε σενάρια όπου απαιτούνται ροές εργασιών βήμα προς βήμα.
- **Παράλληλη ενορχήστρωση** σε σενάρια όπου οι agent πρέπει να ολοκληρώνουν εργασίες ταυτόχρονα.
- **Ενορχήστρωση ομαδικής συνομιλίας** σε σενάρια όπου οι agent μπορούν να συνεργαστούν σε μία εργασία.
- **Ενορχήστρωση παράδοσης** σε σενάρια όπου οι agent παραδίδουν την εργασία ο ένας στον άλλο καθώς ολοκληρώνονται οι υποεργασίες.
- **Μαγνητική ενορχήστρωση** σε σενάρια όπου ένας διαχειριστής agent δημιουργεί και τροποποιεί μια λίστα εργασιών και συντονίζει τους υπο-agent για την ολοκλήρωση της εργασίας.

Για την παροχή AI Agent σε περιβάλλον παραγωγής, το MAF περιλαμβάνει επίσης λειτουργίες για:

- **Παρατηρησιμότητα** μέσω της χρήσης του OpenTelemetry, όπου κάθε ενέργεια του AI Agent, συμπεριλαμβανομένων της κλήσης εργαλείων, των βημάτων ενορχήστρωσης, των ροών συλλογισμού και της παρακολούθησης επιδόσεων, καταγράφεται μέσω των πινάκων εργαλείων του Microsoft Foundry.
- **Ασφάλεια** με τη φυσική φιλοξενία των agent στο Microsoft Foundry, το οποίο περιλαμβάνει ελέγχους ασφαλείας όπως πρόσβαση βάσει ρόλων, χειρισμό ιδιωτικών δεδομένων και ενσωματωμένη ασφάλεια περιεχομένου.
- **Ανθεκτικότητα** καθώς τα νήματα Agent και οι ροές εργασιών μπορούν να διακόπτονται, να συνεχίζονται και να ανακάμπτουν από σφάλματα, επιτρέποντας μεγαλύτερης διάρκειας διεργασίες.
- **Έλεγχο** καθώς υποστηρίζονται ροές εργασιών με συμμετοχή ανθρώπου, όπου οι εργασίες επισημαίνονται ως απαιτούσες ανθρώπινη έγκριση.

Το Microsoft Agent Framework εστιάζει επίσης στη διαλειτουργικότητα μέσω των εξής:

- **Ανεξαρτησία από το νέφος** - Οι agent μπορούν να εκτελούνται σε κοντέινερ, σε εγκαταστάσεις εσωτερικής φιλοξενίας και σε πολλά διαφορετικά νέφη.
- **Ανεξαρτησία από τον πάροχο** - Οι agent μπορούν να δημιουργηθούν μέσω του SDK της επιλογής σας, συμπεριλαμβανομένων των Azure OpenAI και OpenAI
- **Ενσωμάτωση ανοιχτών προτύπων** - Οι agent μπορούν να χρησιμοποιούν πρωτόκολλα όπως τα Agent-to-Agent(A2A) και Model Context Protocol (MCP), για να ανακαλύπτουν και να χρησιμοποιούν άλλους agent και εργαλεία.
- **Πρόσθετα και συνδέσεις** - Μπορούν να δημιουργηθούν συνδέσεις με υπηρεσίες δεδομένων και μνήμης, όπως τα Microsoft Fabric, SharePoint, Pinecone και Qdrant.

Ας δούμε πώς εφαρμόζονται αυτές οι λειτουργίες σε μερικές από τις βασικές έννοιες του Microsoft Agent Framework.

Εκτελέστε τον κώδικα του Microsoft Agent Framework τοπικά, αναπτύξτε τον στο Microsoft Foundry ως φιλοξενούμενο agent ή συνδέστε τον με έναν agent προτροπών του Foundry. Η χρήση ενός agent προτροπών σημαίνει ότι το Foundry εκτελεί την ενορχήστρωση του συγκεκριμένου agent· η ανάπτυξη ενός φιλοξενούμενου agent σημαίνει ότι ο κώδικάς σας αναλαμβάνει την ενορχήστρωση, ενώ το Foundry διαχειρίζεται τη φιλοξενία. Διαβάστε την ενότητα [Τύποι agent της Microsoft με μια ματιά στο Μάθημα 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance), για να διαχωρίσετε την επιλογή πλαισίου από τις επιλογές χρόνου εκτέλεσης και φιλοξενίας.

## Βασικές έννοιες του Microsoft Agent Framework

### Agent

![Πλαίσιο Agent](../../../translated_images/el/agent-components.410a06daf87b4fef.webp)

**Δημιουργία Agent**

Η δημιουργία agent γίνεται με τον ορισμό της υπηρεσίας εξαγωγής συμπερασμάτων (πάροχος LLM), ενός
συνόλου οδηγιών που πρέπει να ακολουθήσει ο AI Agent και ενός εκχωρημένου `name`.
Εγκαταστήστε τις εξαρτήσεις του μαθήματος και ρυθμίστε τις παραμέτρους του έργου σας στο Microsoft Foundry
χρησιμοποιώντας τον [οδηγό ρύθμισης του μαθήματος](../00-course-setup/README.md) πριν εκτελέσετε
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

Για ένα αυτόνομο τελικό σημείο Azure OpenAI, ανατρέξτε στο [δείγμα Azure OpenAI του Μαθήματος 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).
Αν χρησιμοποιείτε επίσης το OpenAI, ορίστε το `OPENAI_API_KEY` στο περιβάλλον σας. Το `OpenAIChatClient`
χρησιμοποιεί το Responses API και το `OpenAIChatCompletionClient` χρησιμοποιεί το Chat Completions API.

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

responses_agent = OpenAIChatClient(model="gpt-5-mini").as_agent(
    name="WeatherBot", instructions="You are a helpful weather assistant."
)
chat_agent = OpenAIChatCompletionClient(model="gpt-5-mini").as_agent(
    name="HelpfulAssistant", instructions="You are a helpful assistant."
)
```

Για ένα τελικό σημείο Chat Completions συμβατό με το OpenAI, καθορίστε τη βασική διεύθυνση URL και το μοντέλο του.
Αυτό το παράδειγμα [MiniMax](https://platform.minimaxi.com/) απαιτεί επίσης το `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Για απομακρυσμένους agent που χρησιμοποιούν το πρωτόκολλο A2A, ανατρέξτε στο [δείγμα A2A του Μαθήματος 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Εκτέλεση Agent**

Χρησιμοποιήστε το `agent.run()` για πλήρη απόκριση. Για να λαμβάνετε ενημερώσεις καθώς φτάνουν,
επαναλάβετε την επεξεργασία του `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Κάθε εκτέλεση agent μπορεί επίσης να έχει επιλογές για την προσαρμογή παραμέτρων, όπως το `max_tokens` που χρησιμοποιείται από τον agent, το `tools` που μπορεί να καλέσει ο agent, ακόμη και το ίδιο το `model` που χρησιμοποιείται για τον agent.

Αυτό είναι χρήσιμο σε περιπτώσεις όπου απαιτούνται συγκεκριμένα μοντέλα ή εργαλεία για την ολοκλήρωση της εργασίας ενός χρήστη.

**Εργαλεία**

Τα εργαλεία μπορούν να οριστούν κατά τον ορισμό του agent:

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

αλλά και κατά την εκτέλεση του agent:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Συνεδρίες Agent**

Χρησιμοποιήστε το `agent.create_session()` και περάστε την ίδια συνεδρία σε κάθε εκτέλεση, για να διατηρείται
η κατάσταση της συνομιλίας μεταξύ των γύρων. Μια εκτέλεση χωρίς συνεδρία δεν μοιράζεται το περιβάλλον
με μια μεταγενέστερη εκτέλεση.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Στη συνέχεια, μπορείτε να σειριοποιήσετε τη συνεδρία για να την αποθηκεύσετε για μελλοντική χρήση:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Ενδιάμεσο λογισμικό Agent**

Οι agent αλληλεπιδρούν με εργαλεία και LLM για να ολοκληρώνουν τις εργασίες των χρηστών. Σε ορισμένα σενάρια, θέλουμε να εκτελέσουμε ή να παρακολουθήσουμε ενέργειες ενδιάμεσα. Το ενδιάμεσο λογισμικό agent μάς επιτρέπει να το κάνουμε αυτό μέσω των εξής:

*Ενδιάμεσο λογισμικό συναρτήσεων*

Αυτό το ενδιάμεσο λογισμικό μάς επιτρέπει να εκτελούμε μια ενέργεια μεταξύ του agent και μιας συνάρτησης/ενός εργαλείου που πρόκειται να καλέσει. Ένα παράδειγμα χρήσης είναι όταν θέλετε να καταγράψετε την κλήση της συνάρτησης.

Στον παρακάτω κώδικα, το `next` καθορίζει αν θα πρέπει να κληθεί το επόμενο ενδιάμεσο λογισμικό ή η ίδια η συνάρτηση.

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

*Ενδιάμεσο λογισμικό συνομιλίας*

Αυτό το ενδιάμεσο λογισμικό μάς επιτρέπει να εκτελούμε ή να καταγράφουμε μια ενέργεια μεταξύ του agent και των αιτημάτων προς το LLM.

Περιέχει σημαντικές πληροφορίες, όπως το `messages` που αποστέλλονται στην υπηρεσία AI.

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

**Μνήμη Agent**

Όπως αναφέρθηκε στο μάθημα `Agentic Memory`, η μνήμη είναι ένα σημαντικό στοιχείο που επιτρέπει στον agent να λειτουργεί σε διαφορετικά περιβάλλοντα. Το MAF προσφέρει διάφορους τύπους μνήμης:

*Αποθήκευση στη μνήμη*

Αυτή είναι η μνήμη που αποθηκεύεται στις συνεδρίες κατά τον χρόνο εκτέλεσης της εφαρμογής.

```python
session = agent.create_session()
response = await agent.run("Hello, I am here to help you book travel. Where would you like to go?", session=session)
```

*Μόνιμα μηνύματα*

Αυτή η μνήμη χρησιμοποιείται για την αποθήκευση του ιστορικού συνομιλιών μεταξύ διαφορετικών συνεδριών. Ορίζεται χρησιμοποιώντας το `chat_message_store_factory` :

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

*Δυναμική μνήμη*

Αυτή η μνήμη προστίθεται στο περιβάλλον πριν από την εκτέλεση των agent. Αυτές οι μνήμες μπορούν να αποθηκεύονται σε εξωτερικές υπηρεσίες όπως το mem0:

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

**Παρατηρησιμότητα Agent**

Η παρατηρησιμότητα είναι σημαντική για τη δημιουργία αξιόπιστων και συντηρήσιμων agentic συστημάτων. Το MAF ενσωματώνεται με το OpenTelemetry για την παροχή ιχνηλατήσεων και μετρήσεων, ώστε να βελτιώνεται η παρατηρησιμότητα.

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

### Ροές εργασιών

Το MAF προσφέρει ροές εργασιών με προκαθορισμένα βήματα για την ολοκλήρωση μιας εργασίας, στα οποία περιλαμβάνονται AI agent ως στοιχεία.

Οι ροές εργασιών αποτελούνται από διαφορετικά στοιχεία που επιτρέπουν καλύτερο έλεγχο της ροής. Οι ροές εργασιών επιτρέπουν επίσης **ενορχήστρωση πολλών agent** και **δημιουργία σημείων ελέγχου** για την αποθήκευση των καταστάσεών τους.

Τα βασικά στοιχεία μιας ροής εργασιών είναι:

**Εκτελεστές**

Οι εκτελεστές λαμβάνουν μηνύματα εισόδου, εκτελούν τις εργασίες που τους έχουν ανατεθεί και στη συνέχεια παράγουν ένα μήνυμα εξόδου. Με αυτόν τον τρόπο, η ροή εργασιών προχωρά προς την ολοκλήρωση της ευρύτερης εργασίας. Οι εκτελεστές μπορεί να είναι είτε AI agent είτε προσαρμοσμένη λογική.

**Ακμές**

Οι ακμές χρησιμοποιούνται για τον ορισμό της ροής των μηνυμάτων σε μια ροή εργασιών. Μπορεί να είναι:

*Άμεσες ακμές* - Απλές συνδέσεις ένας προς έναν μεταξύ εκτελεστών:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Ακμές υπό συνθήκη* - Ενεργοποιούνται όταν ικανοποιηθεί μια συγκεκριμένη συνθήκη. Για παράδειγμα, όταν δεν υπάρχουν διαθέσιμα δωμάτια ξενοδοχείου, ένας εκτελεστής μπορεί να προτείνει άλλες επιλογές.

*Ακμές switch-case* - Δρομολογούν μηνύματα σε διαφορετικούς εκτελεστές με βάση καθορισμένες συνθήκες. Για παράδειγμα, αν ένας ταξιδιώτης έχει πρόσβαση προτεραιότητας, οι εργασίες του θα διεκπεραιωθούν μέσω μιας άλλης ροής εργασιών.

*Ακμές fan-out* - Στέλνουν ένα μήνυμα σε πολλούς προορισμούς.

*Ακμές fan-in* - Συλλέγουν πολλά μηνύματα από διαφορετικούς εκτελεστές και τα στέλνουν σε έναν προορισμό.

**Συμβάντα**

Για καλύτερη παρατηρησιμότητα των ροών εργασιών, το MAF προσφέρει ενσωματωμένα συμβάντα εκτέλεσης, όπως:

- `WorkflowStartedEvent`  - Αρχίζει η εκτέλεση της ροής εργασιών
- `WorkflowOutputEvent` - Η ροή εργασιών παράγει μια έξοδο
- `WorkflowErrorEvent` - Η ροή εργασιών αντιμετωπίζει σφάλμα
- `ExecutorInvokeEvent`  - Ο εκτελεστής αρχίζει την επεξεργασία
- `ExecutorCompleteEvent`  -  Ο εκτελεστής ολοκληρώνει την επεξεργασία
- `RequestInfoEvent` - Εκδίδεται ένα αίτημα

## Προηγμένα μοτίβα MAF

Οι παραπάνω ενότητες καλύπτουν τις βασικές έννοιες του Microsoft Agent Framework. Καθώς δημιουργείτε πιο σύνθετους agent, ακολουθούν ορισμένα προηγμένα μοτίβα που μπορείτε να εξετάσετε:

- **Σύνθεση ενδιάμεσου λογισμικού**: Συνδέστε πολλαπλούς χειριστές ενδιάμεσου λογισμικού (καταγραφή, έλεγχος ταυτότητας, περιορισμός ρυθμού) χρησιμοποιώντας ενδιάμεσο λογισμικό συναρτήσεων και συνομιλίας, για λεπτομερή έλεγχο της συμπεριφοράς των agent.
- **Δημιουργία σημείων ελέγχου ροής εργασιών**: Χρησιμοποιήστε συμβάντα ροής εργασιών και σειριοποίηση για να αποθηκεύετε και να συνεχίζετε διεργασίες agent μεγάλης διάρκειας.
- **Δυναμική επιλογή εργαλείων**: Συνδυάστε RAG πάνω στις περιγραφές εργαλείων με την καταχώριση εργαλείων του MAF, ώστε να παρουσιάζονται μόνο τα σχετικά εργαλεία ανά ερώτημα.
- **Παράδοση μεταξύ πολλών agent**: Χρησιμοποιήστε ακμές ροής εργασιών και δρομολόγηση υπό συνθήκη για την ενορχήστρωση παραδόσεων μεταξύ εξειδικευμένων agent.

## Φιλοξενία agent LangChain / LangGraph στο Microsoft Foundry

Το Microsoft Agent Framework είναι **διαλειτουργικό με πλαίσια** — δεν περιορίζεστε σε agent που έχουν γραφτεί με MAF. Αν έχετε ήδη δημιουργήσει έναν agent με **LangChain** ή **LangGraph**, μπορείτε να τον εκτελέσετε ως **φιλοξενούμενο agent του Microsoft Foundry**, ώστε το Foundry να διαχειρίζεται για εσάς τον χρόνο εκτέλεσης, τις συνεδρίες, την κλιμάκωση, την ταυτότητα και τα τελικά σημεία πρωτοκόλλου, ενώ η λογική του agent σας παραμένει στο LangGraph.

Αυτό γίνεται με το πακέτο `langchain_azure_ai.agents.hosting`, το οποίο εκθέτει ένα μεταγλωττισμένο γράφημα LangGraph μέσω των ίδιων πρωτοκόλλων που χρησιμοποιούν οι φιλοξενούμενοι agent του Foundry.

**1. Εγκαταστήστε το πρόσθετο φιλοξενίας:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Το πρόσθετο `hosting` εγκαθιστά τις βιβλιοθήκες πρωτοκόλλων του Foundry: το `azure-ai-agentserver-responses` (το τελικό σημείο `/responses` που είναι συμβατό με το OpenAI) και το `azure-ai-agentserver-invocations` (το γενικό τελικό σημείο `/invocations`).

**2. Επιλέξτε πρωτόκολλο φιλοξενίας:**

| Πρωτόκολλο | Κλάση φιλοξενίας | Τελικό σημείο | Χρήση |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Θέλετε συνομιλία συμβατή με το OpenAI, ροή δεδομένων, ιστορικό αποκρίσεων και δημιουργία νημάτων συνομιλίας — η προτεινόμενη προεπιλογή για συνομιλιακούς agent. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Χρειάζεστε προσαρμοσμένη μορφή JSON, ένα τελικό σημείο τύπου webhook ή μη συνομιλιακή επεξεργασία. |

Επειδή το **Responses API είναι το κύριο API για ανάπτυξη agent στο Foundry**, ξεκινήστε με το `ResponsesHostServer` για τους περισσότερους agent.

**3. Ρυθμίστε τις μεταβλητές περιβάλλοντος** (`az login` πρώτα, ώστε το `DefaultAzureCredential` να μπορεί να πραγματοποιήσει έλεγχο ταυτότητας):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Όταν ο agent εκτελεστεί αργότερα ως φιλοξενούμενος agent στο Foundry, η πλατφόρμα εισάγει αυτόματα το `FOUNDRY_PROJECT_ENDPOINT`.

**4. Εκθέστε έναν agent LangGraph μέσω του πρωτοκόλλου Responses:**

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

Εκτελέστε τον τοπικά με το `python main.py` και, στη συνέχεια, στείλτε ένα αίτημα Responses στο `http://localhost:8088/responses`.

**Βασικές συμπεριφορές:**

- **Συνομιλίες**: Οι πελάτες συνεχίζουν μια συνομιλία περνώντας το `previous_response_id` ή ένα αναγνωριστικό `conversation`. Αν το γράφημά σας έχει μεταγλωττιστεί με ένα checkpointer του LangGraph, το Foundry αντιστοιχίζει την κατάσταση της συνομιλίας στο σημείο ελέγχου (χρησιμοποιήστε έναν μόνιμο checkpointer στην παραγωγή· το `MemorySaver` είναι κατάλληλο για τοπικές δοκιμές).
- **Συμμετοχή ανθρώπου στον βρόχο**: Αν το γράφημά σας χρησιμοποιεί το `interrupt()` του LangGraph, το `ResponsesHostServer` εμφανίζει τη διακοπή σε εκκρεμότητα ως στοιχείο `function_call` / `mcp_approval_request` και οι πελάτες συνεχίζουν με το αντίστοιχο `function_call_output` / `mcp_approval_response`.
- **Ανάπτυξη στο Foundry**: Αυτό το τοπικό παράδειγμα `ResponsesHostServer` δεν αποτελεί από μόνο του πρότυπο ανάπτυξης στο Foundry. Για πραγματική ανάπτυξη, ακολουθήστε τον τρέχοντα [οδηγό γρήγορης εκκίνησης φιλοξενούμενων agent](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), επιλέξτε τη διαδρομή LangChain/LangGraph και χρησιμοποιήστε το συντηρούμενο [δείγμα φιλοξενούμενου agent του Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Για την ανάπτυξη απαιτείται ο ρόλος **Foundry Project Manager** και πρόσθετες προϋποθέσεις έργου· εξετάστε το πρότυπο πριν από την παροχή πόρων.

Μια εκτελέσιμη τοπική έκδοση αυτού του παραδείγματος βρίσκεται στο [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Για τον πλήρη οδηγό φιλοξενίας του LangGraph, συμπεριλαμβανομένου του πρωτοκόλλου Invocations, προσαρμοσμένων σχημάτων αιτημάτων και αντιμετώπισης προβλημάτων, δείτε [Φιλοξενία agents του LangGraph ως φιλοξενούμενων agents του Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Παραδείγματα κώδικα 

Μπορείτε να βρείτε παραδείγματα κώδικα για το Microsoft Agent Framework σε αυτό το αποθετήριο, στα αρχεία `xx-python-agent-framework` και `xx-dotnet-agent-framework`.

## Έχετε περισσότερες ερωτήσεις σχετικά με το Microsoft Agent Framework;

Γίνετε μέλος του [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) για να γνωρίσετε άλλους εκπαιδευόμενους, να συμμετάσχετε σε ώρες συνεργασίας και να λάβετε απαντήσεις στις ερωτήσεις σας σχετικά με τους AI Agents.
## Προηγούμενο μάθημα

[Μνήμη για AI Agents](../13-agent-memory/README.md)

## Επόμενο μάθημα

[Δημιουργία agents χρήσης υπολογιστή (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->