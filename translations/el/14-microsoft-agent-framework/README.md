# Εξερευνώντας το Microsoft Agent Framework

![Agent Framework](../../../translated_images/el/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Εισαγωγή

Σε αυτό το μάθημα θα καλύψουμε:

- Κατανόηση του Microsoft Agent Framework: βασικές δυνατότητες και αξία  
- Εξερεύνηση των βασικών εννοιών του Microsoft Agent Framework
- Προηγμένα μοτίβα MAF: ροές εργασιών, middleware και μνήμη

## Μαθησιακοί στόχοι

Μετά την ολοκλήρωση αυτού του μαθήματος, θα γνωρίζετε πώς να:

- Δημιουργείτε έτοιμους για παραγωγή πράκτορες AI χρησιμοποιώντας το Microsoft Agent Framework
- Εφαρμόζετε τις βασικές δυνατότητες του Microsoft Agent Framework στις περιπτώσεις χρήσης agentic AI
- Χρησιμοποιείτε προηγμένα μοτίβα, όπως ροές εργασιών, middleware και παρατηρησιμότητα

## Δείγματα κώδικα 

Μπορείτε να βρείτε δείγματα κώδικα για το [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) σε αυτό το αποθετήριο, στα αρχεία `xx-python-agent-framework` και `xx-dotnet-agent-framework` .

## Κατανόηση του Microsoft Agent Framework

![Εισαγωγή στο Framework](../../../translated_images/el/framework-intro.077af16617cf130c.webp)

[Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) είναι το ενοποιημένο framework της Microsoft για τη δημιουργία πρακτόρων AI. Προσφέρει την ευελιξία να καλύπτει το ευρύ φάσμα περιπτώσεων χρήσης agentic AI που συναντώνται τόσο σε περιβάλλοντα παραγωγής όσο και σε περιβάλλοντα έρευνας, όπως:

- **Ενορχήστρωση διαδοχικών πρακτόρων** σε σενάρια όπου απαιτούνται ροές εργασιών βήμα προς βήμα.
- **Παράλληλη ενορχήστρωση** σε σενάρια όπου οι πράκτορες πρέπει να ολοκληρώνουν εργασίες ταυτόχρονα.
- **Ενορχήστρωση ομαδικής συνομιλίας** σε σενάρια όπου οι πράκτορες μπορούν να συνεργάζονται σε μία εργασία.
- **Ενορχήστρωση με ανάθεση** σε σενάρια όπου οι πράκτορες αναθέτουν την εργασία ο ένας στον άλλο καθώς ολοκληρώνονται οι επιμέρους εργασίες.
- **Μαγνητική ενορχήστρωση** σε σενάρια όπου ένας πράκτορας-διαχειριστής δημιουργεί και τροποποιεί μια λίστα εργασιών και συντονίζει τους υποπράκτορες για την ολοκλήρωσή τους.

Για την υλοποίηση πρακτόρων AI σε περιβάλλον παραγωγής, το MAF περιλαμβάνει επίσης δυνατότητες για:

- **Παρατηρησιμότητα** μέσω της χρήσης του OpenTelemetry, με το οποίο παρακολουθείται κάθε ενέργεια του πράκτορα AI, συμπεριλαμβανομένων των κλήσεων εργαλείων, των βημάτων ενορχήστρωσης, των ροών συλλογισμού και της παρακολούθησης επιδόσεων μέσω των πινάκων εργαλείων του Microsoft Foundry.
- **Ασφάλεια** με τη φιλοξενία των πρακτόρων εγγενώς στο Microsoft Foundry, το οποίο περιλαμβάνει ελέγχους ασφαλείας, όπως πρόσβαση βάσει ρόλων, διαχείριση ιδιωτικών δεδομένων και ενσωματωμένη ασφάλεια περιεχομένου.
- **Ανθεκτικότητα** καθώς τα νήματα και οι ροές εργασιών των πρακτόρων μπορούν να διακόπτονται, να συνεχίζονται και να ανακάμπτουν από σφάλματα, επιτρέποντας διεργασίες μεγαλύτερης διάρκειας.
- **Έλεγχος** καθώς υποστηρίζονται ροές εργασιών με συμμετοχή ανθρώπου, όπου οι εργασίες επισημαίνονται ως απαιτούσες ανθρώπινη έγκριση.

Το Microsoft Agent Framework εστιάζει επίσης στη διαλειτουργικότητα μέσω:

- **Ανεξαρτησίας από το cloud** - Οι πράκτορες μπορούν να εκτελούνται σε κοντέινερ, σε εγκαταστάσεις (on-premises) και σε πολλά διαφορετικά cloud.
- **Ανεξαρτησίας από τον πάροχο** - Οι πράκτορες μπορούν να δημιουργηθούν μέσω του SDK της προτίμησής σας, συμπεριλαμβανομένων των Azure OpenAI και OpenAI.
- **Ενσωμάτωσης ανοικτών προτύπων** - Οι πράκτορες μπορούν να χρησιμοποιούν πρωτόκολλα όπως το Agent-to-Agent(A2A) και το Model Context Protocol (MCP) για να εντοπίζουν και να χρησιμοποιούν άλλους πράκτορες και εργαλεία.
- **Πρόσθετα και συνδέσεις** - Μπορούν να δημιουργηθούν συνδέσεις με υπηρεσίες δεδομένων και μνήμης, όπως το Microsoft Fabric, το SharePoint, το Pinecone και το Qdrant.

Ας δούμε πώς εφαρμόζονται αυτές οι δυνατότητες σε ορισμένες από τις βασικές έννοιες του Microsoft Agent Framework.

Εκτελέστε τον κώδικα του Microsoft Agent Framework τοπικά, αναπτύξτε τον στο Microsoft Foundry ως φιλοξενούμενο πράκτορα ή συνδέστε τον με έναν πράκτορα προτροπών του Foundry. Με έναν πράκτορα προτροπών, το Foundry εκτελεί την ενορχήστρωση του πράκτορα· με την ανάπτυξη φιλοξενούμενου πράκτορα, ο κώδικάς σας αναλαμβάνει την ενορχήστρωση, ενώ το Foundry διαχειρίζεται τη φιλοξενία. Δείτε [Τύποι πρακτόρων της Microsoft με μια ματιά στο Μάθημα 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance) για να διαχωρίσετε την επιλογή framework από τις επιλογές περιβάλλοντος εκτέλεσης και φιλοξενίας.

## Βασικές έννοιες του Microsoft Agent Framework

### Πράκτορες

![Agent Framework](../../../translated_images/el/agent-components.410a06daf87b4fef.webp)

**Δημιουργία πρακτόρων**

Η δημιουργία πράκτορα γίνεται με τον ορισμό της υπηρεσίας συμπερασματολογίας (παρόχου LLM), ενός
συνόλου οδηγιών που πρέπει να ακολουθεί ο πράκτορας AI και ενός καθορισμένου `name`.
Εγκαταστήστε τις εξαρτήσεις του μαθήματος και ρυθμίστε τις παραμέτρους του έργου Microsoft Foundry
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

Για αυτόνομο τελικό σημείο Azure OpenAI, ανατρέξτε στο [δείγμα Azure OpenAI του Μαθήματος 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Το Agent Framework περιλαμβάνει επίσης δύο προγράμματα-πελάτες OpenAI. Διαφέρουν ως προς το
API που καλούν:

• **`OpenAIChatClient`**: Χρησιμοποιεί το Responses API, το νεότερο API που χρησιμοποιεί αυτό το μάθημα για πράκτορες και εργαλεία.

• **`OpenAIChatCompletionClient`**: Χρησιμοποιεί το Chat Completions API, το παλαιότερο API «στείλε μηνύματα, πάρε ένα μήνυμα ως απάντηση» που εξακολουθούν να χρησιμοποιούν πολλές υπάρχουσες εφαρμογές.

Σε αυτό το μάθημα, και οι δύο προγράμματα-πελάτες συνδέονται με μια ανάπτυξη μοντέλου στο Microsoft Foundry. Τους περνάτε
τα `azure_endpoint` και `credential`χρησιμοποιώντας τα `AZURE_OPENAI_ENDPOINT` και
`AZURE_OPENAI_DEPLOYMENT` τις τιμές από τον [οδηγό ρύθμισης του μαθήματος](../00-course-setup/README.md):

```python
from agent_framework.openai import OpenAIChatClient, OpenAIChatCompletionClient

endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
deployment = os.environ["AZURE_OPENAI_DEPLOYMENT"]
credential = AzureCliCredential()

responses_agent = OpenAIChatClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="WeatherBot", instructions="You are a helpful weather assistant.")
chat_agent = OpenAIChatCompletionClient(
    model=deployment, azure_endpoint=endpoint, credential=credential
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Αν δεν είστε βέβαιοι ποιο να επιλέξετε, επιλέξτε `OpenAIChatClient`. Η τιμή `model` είναι το
όνομα της ανάπτυξής σας στο Foundry, επομένως ακολουθεί το
[χρονοδιάγραμμα απόσυρσης μοντέλων του Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
και όχι της OpenAI.

Για τελικό σημείο Chat Completions συμβατό με OpenAI, καθορίστε τη βασική διεύθυνση URL και το μοντέλο του.
Αυτό το [MiniMax](https://platform.minimaxi.com/) παράδειγμα απαιτεί επίσης `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Για απομακρυσμένους πράκτορες που χρησιμοποιούν το πρωτόκολλο A2A, ανατρέξτε στο [δείγμα A2A του Μαθήματος 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Εκτέλεση πρακτόρων**

Χρησιμοποιήστε το `agent.run()` για πλήρη απάντηση. Για να λαμβάνετε ενημερώσεις καθώς καταφθάνουν,
επαναλάβετε τη διαδικασία πάνω στο `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Κάθε εκτέλεση πράκτορα μπορεί επίσης να έχει επιλογές για την προσαρμογή παραμέτρων, όπως το `max_tokens` που χρησιμοποιεί ο πράκτορας, `tools` που μπορεί να καλέσει ο συγκεκριμένος πράκτορας, ακόμη και το ίδιο το `model` που χρησιμοποιείται για τον πράκτορα.

Αυτό είναι χρήσιμο όταν απαιτούνται συγκεκριμένα μοντέλα ή εργαλεία για την ολοκλήρωση μιας εργασίας του χρήστη.

**Εργαλεία**

Τα εργαλεία μπορούν να οριστούν κατά τον ορισμό του πράκτορα:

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

καθώς και κατά την εκτέλεσή του:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Συνεδρίες πρακτόρων**

Χρησιμοποιήστε το `agent.create_session()` και περάστε την ίδια συνεδρία σε κάθε εκτέλεση, ώστε να διατηρείται η
κατάσταση της συνομιλίας μεταξύ των διαδοχικών μηνυμάτων. Μια εκτέλεση χωρίς συνεδρία δεν μοιράζεται το περιβάλλον
με μια μεταγενέστερη εκτέλεση.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Στη συνέχεια, μπορείτε να σειριοποιήσετε τη συνεδρία για να την αποθηκεύσετε και να τη χρησιμοποιήσετε αργότερα:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Middleware πρακτόρων**

Οι πράκτορες αλληλεπιδρούν με εργαλεία και LLM για να ολοκληρώνουν τις εργασίες των χρηστών. Σε ορισμένα σενάρια, θέλουμε να εκτελούμε ενέργειες ή να παρακολουθούμε τι συμβαίνει ενδιάμεσα σε αυτές τις αλληλεπιδράσεις. Το middleware πρακτόρων το επιτρέπει μέσω των εξής:

*Middleware συναρτήσεων*

Αυτό το middleware επιτρέπει την εκτέλεση μιας ενέργειας μεταξύ του πράκτορα και μιας συνάρτησης/εργαλείου που πρόκειται να καλέσει. Για παράδειγμα, μπορεί να χρησιμοποιηθεί για την καταγραφή κλήσεων συναρτήσεων.

Στον παρακάτω κώδικα, το `next` καθορίζει αν θα κληθεί το επόμενο middleware ή η ίδια η συνάρτηση.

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

*Middleware συνομιλίας*

Αυτό το middleware επιτρέπει την εκτέλεση ή την καταγραφή μιας ενέργειας μεταξύ του πράκτορα και των αιτημάτων προς το LLM.

Αυτό περιλαμβάνει σημαντικές πληροφορίες, όπως τα `messages` που αποστέλλονται στην υπηρεσία AI.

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

**Μνήμη πρακτόρων**

Στο μάθημα [Μνήμη πρακτόρων](../13-agent-memory/README.md), είδατε γιατί έχει σημασία η μνήμη:
επιτρέπει σε έναν πράκτορα να θυμάται όσα του είπατε, ώστε να μην χρειάζεται να επαναλαμβάνεστε.
Το Microsoft Agent Framework παρέχει τρία δομικά στοιχεία για τη μνήμη και καθένα
βασίζεται στο προηγούμενο. Δεν χρειάζεται να τα χρησιμοποιήσετε και τα τρία ταυτόχρονα. Ξεκινήστε με τις συνεδρίες και
προσθέστε τα υπόλοιπα όταν τα χρειάζεται ο πράκτοράς σας.

*Βραχυπρόθεσμη μνήμη με συνεδρίες*

Μια **συνεδρία** διατηρεί το ιστορικό μίας συνομιλίας. Σκεφτείτε τη σαν ένα σημειωματάριο που ο πράκτορας
κρατά όσο συνομιλείτε. Γνωρίσατε τις συνεδρίες στην παραπάνω ενότητα «Συνεδρίες πρακτόρων»:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Δεν χρειάζεται καμία επιπλέον ρύθμιση. Το Agent Framework διατηρεί τα μηνύματα στη συνεδρία για
εσάς, χρησιμοποιώντας έναν ενσωματωμένο **πάροχο ιστορικού** (ένα στοιχείο που φορτώνει και αποθηκεύει μηνύματα)
με την ονομασία `InMemoryHistoryProvider`. Αυτό το σημειωματάριο διατηρείται μόνο όσο εκτελείται το πρόγραμμά σας.

*Αποθήκευση συνομιλίας για αργότερα*

Για να συνεχίσετε μια συνομιλία μετά την επανεκκίνηση της εφαρμογής σας, αποθηκεύστε τη συνεδρία και φορτώστε την ξανά.
`to_dict()` μετατρέπει τη συνεδρία, μαζί με το ιστορικό της, σε απλά δεδομένα που μπορείτε να αποθηκεύσετε ως JSON:

```python
import json

from agent_framework import AgentSession

# Save the conversation, for example when the user closes the app.
with open("trip_session.json", "w", encoding="utf-8") as file:
    json.dump(session.to_dict(), file)

# Later, load it and carry on where you left off.
with open("trip_session.json", encoding="utf-8") as file:
    restored_session = AgentSession.from_dict(json.load(file))

response = await agent.run("Where am I going again?", session=restored_session)
print(response.text)
```

Ο πράκτορας μπορεί να απαντήσει «Λισαβόνα», επειδή η επαναφορτωμένη συνεδρία εξακολουθεί να περιέχει τα προηγούμενα
μηνύματα. Μια πραγματική εφαρμογή συνήθως θα διατηρούσε μία αποθηκευμένη συνεδρία ανά χρήστη σε βάση δεδομένων,
αντί για τοπικό αρχείο.

*Μακροπρόθεσμη μνήμη με παρόχους περιβάλλοντος*

Μερικές φορές ένας πράκτορας πρέπει να θυμάται ένα γεγονός και σε *διαφορετικές* συνομιλίες, όπως την
αγαπημένη θέση ενός ταξιδιώτη. Αυτό το αναλαμβάνει ένας **πάροχος περιβάλλοντος** . Είναι μια μικρή κλάση με
δύο σημεία επέκτασης που καλεί το Agent Framework σε κάθε εκτέλεση:

• **`before_run`**: Εκτελείται πριν από την κλήση του μοντέλου. Χρησιμοποιήστε τον για να προσθέσετε όσα πρέπει να θυμάται ο πράκτορας, όπως «Αυτός ο ταξιδιώτης προτιμά θέση δίπλα στο παράθυρο».

• **`after_run`**: Εκτελείται μετά την απάντηση του μοντέλου. Χρησιμοποιήστε τον για να εντοπίζετε νέα γεγονότα που αξίζει να διατηρηθούν.

Ακολουθεί ένας απλός πάροχος που θυμάται ένα είδος προτίμησης:

```python
from agent_framework import ContextProvider


class TravelPreferences(ContextProvider):
    """Remembers seat preferences the traveler mentions."""

    def __init__(self) -> None:
        super().__init__(source_id="travel_preferences")
        self.preferences: set[str] = set()

    async def before_run(self, *, agent, session, context, state) -> None:
        # Tell the model what we already know before it answers.
        if self.preferences:
            context.extend_instructions(
                self.source_id,
                "Traveler preferences: " + ", ".join(sorted(self.preferences)),
            )

    async def after_run(self, *, agent, session, context, state) -> None:
        # Remember a preference if the traveler just mentioned one.
        for message in context.input_messages:
            if "window seat" in message.text.lower():
                self.preferences.add("prefers a window seat")
```

Για να τον χρησιμοποιήσετε, περάστε τον πάροχο στο `as_agent()` με το ίδιο `client` που δημιουργήσατε στην
αρχή αυτού του μαθήματος:

```python
agent = client.as_agent(
    name="TravelAgent",
    instructions="You are a friendly travel assistant.",
    context_providers=[TravelPreferences()],
)

await agent.run("I always book a window seat.", session=agent.create_session())

# A brand-new session has no shared history, but the provider still remembers.
response = await agent.run("Which seat should I choose?", session=agent.create_session())
print(response.text)
```

Η δεύτερη εκτέλεση ξεκινά μια νέα συνεδρία, επομένως δεν έχει πρόσβαση στην πρώτη συνομιλία. Ο
πράκτορας εξακολουθεί να προτείνει θέση δίπλα στο παράθυρο, επειδή το `before_run` πρόσθεσε την αποθηκευμένη προτίμηση
στις οδηγίες του. Οι συνεδρίες εξακολουθούν να λειτουργούν όπως πριν: το Agent Framework προσθέτει αυτόματα τον
ενσωματωμένο πάροχο ιστορικού, εκτός αν ορίσετε δικό σας.

Αυτό το παράδειγμα διατηρεί τις προτιμήσεις στη μνήμη για όλους τους χρήστες, κάτι που είναι εντάξει για εκμάθηση.
Σε μια πραγματική εφαρμογή, θα τις αποθηκεύατε ανά χρήστη σε βάση δεδομένων. Οι έτοιμες υπηρεσίες μνήμης συνδέονται
με τον ίδιο τρόπο. Για παράδειγμα, το προαιρετικό πακέτο `agent-framework-mem0` πακέτο (έκδοση προέκδοσης
κατά τον χρόνο σύνταξης) παρέχει `Mem0ContextProvider`, το οποίο αποθηκεύει μνήμες στο
[Mem0](../13-agent-memory/README.md#mem0).

**Παρατηρησιμότητα πρακτόρων**

Η παρατηρησιμότητα είναι σημαντική για τη δημιουργία αξιόπιστων και εύκολα συντηρήσιμων συστημάτων agentic AI. Το MAF ενσωματώνεται με το OpenTelemetry, παρέχοντας ιχνηλατήσεις και μετρήσεις για καλύτερη παρατηρησιμότητα.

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

Το MAF προσφέρει ροές εργασιών με προκαθορισμένα βήματα για την ολοκλήρωση μιας εργασίας, στα οποία περιλαμβάνονται πράκτορες AI ως στοιχεία.

Οι ροές εργασιών αποτελούνται από διαφορετικά στοιχεία που επιτρέπουν καλύτερο έλεγχο της ροής. Επιπλέον, υποστηρίζουν **ενορχήστρωση πολλών πρακτόρων** και **σημεία ελέγχου** για την αποθήκευση της κατάστασης των ροών εργασιών.

Τα βασικά στοιχεία μιας ροής εργασιών είναι:

**Εκτελεστές**

Οι εκτελεστές λαμβάνουν μηνύματα εισόδου, εκτελούν τις εργασίες που τους έχουν ανατεθεί και, στη συνέχεια, παράγουν ένα μήνυμα εξόδου. Έτσι προχωρά η ροή εργασιών προς την ολοκλήρωση της ευρύτερης εργασίας. Οι εκτελεστές μπορεί να είναι είτε πράκτορες AI είτε προσαρμοσμένη λογική.

**Ακμές**

Οι ακμές καθορίζουν τη ροή των μηνυμάτων σε μια ροή εργασιών. Μπορεί να είναι:

*Άμεσες ακμές* - Απλές συνδέσεις ένα προς ένα μεταξύ εκτελεστών:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder()
builder.add_edge(source_executor, target_executor)
builder.set_start_executor(source_executor)
workflow = builder.build()
```

*Ακμές υπό συνθήκη* - Ενεργοποιούνται όταν ικανοποιείται μια συγκεκριμένη συνθήκη. Για παράδειγμα, όταν δεν υπάρχουν διαθέσιμα δωμάτια ξενοδοχείου, ένας εκτελεστής μπορεί να προτείνει άλλες επιλογές.

*Ακμές switch-case* - Κατευθύνουν μηνύματα σε διαφορετικούς εκτελεστές βάσει καθορισμένων συνθηκών. Για παράδειγμα, αν ένας ταξιδιώτης έχει προτεραιότητα, οι εργασίες του μπορούν να διεκπεραιωθούν μέσω μιας διαφορετικής ροής εργασιών.

*Ακμές fan-out* - Στέλνουν ένα μήνυμα σε πολλούς προορισμούς.

*Ακμές fan-in* - Συλλέγουν πολλά μηνύματα από διαφορετικούς εκτελεστές και τα στέλνουν σε έναν προορισμό.

**Συμβάντα**

Για καλύτερη παρατηρησιμότητα των ροών εργασιών, το MAF προσφέρει ενσωματωμένα συμβάντα εκτέλεσης, όπως:

- `WorkflowStartedEvent`  - Ξεκινά η εκτέλεση της ροής εργασιών
- `WorkflowOutputEvent` - Η ροή εργασιών παράγει έξοδο
- `WorkflowErrorEvent` - Η ροή εργασιών αντιμετωπίζει σφάλμα
- `ExecutorInvokeEvent`  - Ο εκτελεστής ξεκινά την επεξεργασία
- `ExecutorCompleteEvent`  - Ο εκτελεστής ολοκληρώνει την επεξεργασία
- `RequestInfoEvent` - Εκδίδεται ένα αίτημα

## Προηγμένα μοτίβα MAF

Οι παραπάνω ενότητες καλύπτουν τις βασικές έννοιες του Microsoft Agent Framework. Καθώς δημιουργείτε πιο σύνθετους πράκτορες, εξετάστε τα ακόλουθα προηγμένα μοτίβα:

- **Σύνθεση middleware**: Συνδέστε πολλαπλούς χειριστές middleware (καταγραφής, ελέγχου ταυτότητας και περιορισμού ρυθμού αιτημάτων) χρησιμοποιώντας middleware συναρτήσεων και συνομιλίας για λεπτομερή έλεγχο της συμπεριφοράς των πρακτόρων.
- **Σημεία ελέγχου ροών εργασιών**: Χρησιμοποιήστε συμβάντα ροών εργασιών και σειριοποίηση για να αποθηκεύετε και να συνεχίζετε διεργασίες πρακτόρων μεγάλης διάρκειας.
- **Δυναμική επιλογή εργαλείων**: Συνδυάστε RAG πάνω στις περιγραφές των εργαλείων με την καταχώριση εργαλείων του MAF, ώστε να εμφανίζονται μόνο τα σχετικά εργαλεία για κάθε ερώτημα.
- **Ανάθεση μεταξύ πολλών πρακτόρων**: Χρησιμοποιήστε ακμές ροών εργασιών και δρομολόγηση υπό συνθήκη για να ενορχηστρώνετε τις αναθέσεις μεταξύ εξειδικευμένων πρακτόρων.

## Φιλοξενία πρακτόρων LangChain / και LangGraph στο Microsoft Foundry

Το Microsoft Agent Framework είναι **διαλειτουργικό μεταξύ πλαισίων** — δεν περιορίζεστε σε πράκτορες γραμμένους με MAF. Αν έχετε ήδη έναν πράκτορα που έχει δημιουργηθεί με **LangChain** ή **LangGraph**, μπορείτε να τον εκτελέσετε ως **φιλοξενούμενο πράκτορα στο Microsoft Foundry** ώστε το Foundry να διαχειρίζεται για εσάς τον χρόνο εκτέλεσης, τις περιόδους σύνδεσης, την κλιμάκωση, την ταυτότητα και τα τελικά σημεία πρωτοκόλλου, ενώ η λογική του πράκτορά σας παραμένει στο LangGraph.

Αυτό γίνεται με το `langchain_azure_ai.agents.hosting` πακέτο, το οποίο εκθέτει ένα μεταγλωττισμένο γράφημα LangGraph μέσω των ίδιων πρωτοκόλλων που χρησιμοποιούν οι φιλοξενούμενοι πράκτορες του Foundry.

**1. Εγκαταστήστε το πρόσθετο φιλοξενίας:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Το `hosting` πρόσθετο εγκαθιστά τις βιβλιοθήκες πρωτοκόλλου του Foundry: `azure-ai-agentserver-responses` (το συμβατό με OpenAI `/responses` τελικό σημείο) και `azure-ai-agentserver-invocations` (το γενικό `/invocations` τελικό σημείο).

**2. Επιλέξτε ένα πρωτόκολλο φιλοξενίας:**

| Πρωτόκολλο | Κλάση φιλοξενίας | Τελικό σημείο | Χρήση |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Θέλετε συνομιλία συμβατή με OpenAI, ροή δεδομένων, ιστορικό αποκρίσεων και διαχείριση συνομιλιών — η προτεινόμενη προεπιλογή για συνομιλιακούς πράκτορες. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Χρειάζεστε προσαρμοσμένη μορφή JSON, τελικό σημείο τύπου webhook ή μη συνομιλιακή επεξεργασία. |

Επειδή το **API Responses είναι το κύριο API για ανάπτυξη τύπου πράκτορα στο Foundry**, ξεκινήστε με `ResponsesHostServer` για τους περισσότερους πράκτορες.

**3. Διαμορφώστε τις μεταβλητές περιβάλλοντος** (`az login` πρώτα, ώστε να μπορεί το `DefaultAzureCredential` να πραγματοποιήσει έλεγχο ταυτότητας):

```bash
export FOUNDRY_PROJECT_ENDPOINT="https://<resource>.services.ai.azure.com/api/projects/<project>"
export FOUNDRY_MODEL_NAME="gpt-5-mini"
```

Όταν αργότερα ο πράκτορας εκτελείται ως φιλοξενούμενος πράκτορας στο Foundry, η πλατφόρμα εισάγει `FOUNDRY_PROJECT_ENDPOINT` αυτόματα.

**4. Εκθέστε έναν πράκτορα LangGraph μέσω του πρωτοκόλλου Responses:**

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

Εκτελέστε το τοπικά με `python main.py`, και στη συνέχεια στείλτε ένα αίτημα Responses στο `http://localhost:8088/responses`.

**Βασικές συμπεριφορές:**

- **Συνομιλίες**: Οι πελάτες συνεχίζουν μια συνομιλία περνώντας `previous_response_id` ή ένα `conversation` αναγνωριστικό. Εάν το γράφημά σας έχει μεταγλωττιστεί με checkpointer του LangGraph, το Foundry αντιστοιχίζει την κατάσταση της συνομιλίας με το checkpoint (χρησιμοποιήστε έναν μόνιμο checkpointer σε περιβάλλον παραγωγής· `MemorySaver` είναι κατάλληλο για τοπικές δοκιμές).
- **Παρέμβαση ανθρώπου στη διαδικασία**: Εάν το γράφημά σας χρησιμοποιεί το LangGraph `interrupt()`, `ResponsesHostServer` εκθέτει τη διακοπή σε εκκρεμότητα ως στοιχείο Responses, και οι πελάτες συνεχίζουν με αντίστοιχο `function_call` / `mcp_approval_request` στοιχείο και οι πελάτες συνεχίζουν με αντίστοιχο `function_call_output` / `mcp_approval_response`.
- **Ανάπτυξη στο Foundry**: Αυτό το τοπικό `ResponsesHostServer` παράδειγμα δεν αποτελεί από μόνο του πρότυπο ανάπτυξης για το Foundry. Για πραγματική ανάπτυξη, ακολουθήστε τον τρέχοντα [οδηγό γρήγορης εκκίνησης για φιλοξενούμενους πράκτορες](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), επιλέξτε τη διαδρομή LangChain/LangGraph και χρησιμοποιήστε το συντηρούμενο [δείγμα φιλοξενούμενου πράκτορα του Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Η ανάπτυξη απαιτεί τον ρόλο **Υπεύθυνος έργου του Foundry** και πρόσθετες προϋποθέσεις έργου· εξετάστε το πρότυπο πριν από την προμήθεια πόρων.

Μια εκτελέσιμη τοπική έκδοση αυτού του παραδείγματος βρίσκεται στο [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Για τον πλήρη οδηγό φιλοξενίας LangGraph, συμπεριλαμβανομένου του πρωτοκόλλου Invocations, προσαρμοσμένων σχημάτων αιτημάτων και αντιμετώπισης προβλημάτων, ανατρέξτε στο [Φιλοξενία πρακτόρων LangGraph ως φιλοξενούμενων πρακτόρων του Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Δείγματα κώδικα 

Μπορείτε να βρείτε δείγματα κώδικα για το Microsoft Agent Framework σε αυτό το αποθετήριο, στα `xx-python-agent-framework` και `xx-dotnet-agent-framework` αρχεία.

## Έχετε περισσότερες ερωτήσεις σχετικά με το Microsoft Agent Framework;

Συμμετάσχετε στο [Discord του Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) για να γνωρίσετε άλλους εκπαιδευόμενους, να συμμετάσχετε σε ώρες γραφείου και να λάβετε απαντήσεις στις ερωτήσεις σας σχετικά με τους πράκτορες τεχνητής νοημοσύνης.
## Προηγούμενο μάθημα

[Μνήμη για πράκτορες τεχνητής νοημοσύνης](../13-agent-memory/README.md)

## Επόμενο μάθημα

[Δημιουργία πρακτόρων χρήσης υπολογιστή (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->