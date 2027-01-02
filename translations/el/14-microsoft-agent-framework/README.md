# Εξερευνώντας το Microsoft Agent Framework

![Πλαίσιο Agent](../../../translated_images/el/lesson-14-thumbnail.90df0065b9d234ee.webp)

### Εισαγωγή

Σε αυτό το μάθημα θα καλύψουμε:

- Κατανόηση του Microsoft Agent Framework: βασικές δυνατότητες και αξία  
- Εξερεύνηση των βασικών εννοιών του Microsoft Agent Framework
- Προηγμένα μοτίβα MAF: ροές εργασιών, middleware και μνήμη

## Στόχοι μάθησης

Αφού ολοκληρώσετε αυτό το μάθημα, θα γνωρίζετε πώς να:

- Δημιουργείτε έτοιμους για παραγωγή πράκτορες AI χρησιμοποιώντας το Microsoft Agent Framework
- Εφαρμόζετε τις βασικές δυνατότητες του Microsoft Agent Framework στις περιπτώσεις χρήσης με πράκτορες
- Χρησιμοποιείτε προηγμένα μοτίβα, όπως ροές εργασιών, middleware και παρατηρησιμότητα

## Παραδείγματα κώδικα 

Παραδείγματα κώδικα για το [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) θα βρείτε σε αυτό το αποθετήριο, στα αρχεία `xx-python-agent-framework` και `xx-dotnet-agent-framework`.

## Κατανόηση του Microsoft Agent Framework

![Εισαγωγή στο πλαίσιο](../../../translated_images/el/framework-intro.077af16617cf130c.webp)

Το [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python) είναι το ενοποιημένο πλαίσιο της Microsoft για τη δημιουργία πρακτόρων AI. Προσφέρει την ευελιξία να καλύπτει τη μεγάλη ποικιλία περιπτώσεων χρήσης με πράκτορες που συναντώνται τόσο σε περιβάλλοντα παραγωγής όσο και σε περιβάλλοντα έρευνας, όπως:

- **Ενορχήστρωση διαδοχικών πρακτόρων** σε σενάρια όπου απαιτούνται ροές εργασιών βήμα προς βήμα.
- **Παράλληλη ενορχήστρωση** σε σενάρια όπου οι πράκτορες πρέπει να ολοκληρώνουν εργασίες ταυτόχρονα.
- **Ενορχήστρωση ομαδικής συνομιλίας** σε σενάρια όπου οι πράκτορες μπορούν να συνεργάζονται σε μία εργασία.
- **Ενορχήστρωση παράδοσης** σε σενάρια όπου οι πράκτορες παραδίδουν ο ένας στον άλλο την εργασία καθώς ολοκληρώνονται οι επιμέρους εργασίες.
- **Μαγνητική ενορχήστρωση** σε σενάρια όπου ένας διαχειριστής-πράκτορας δημιουργεί και τροποποιεί μια λίστα εργασιών και συντονίζει τους υποπράκτορες για την ολοκλήρωσή τους.

Για την παροχή πρακτόρων AI σε περιβάλλοντα παραγωγής, το MAF περιλαμβάνει επίσης δυνατότητες για:

- **Παρατηρησιμότητα** μέσω της χρήσης του OpenTelemetry, όπου κάθε ενέργεια του πράκτορα AI, συμπεριλαμβανομένων της κλήσης εργαλείων, των βημάτων ενορχήστρωσης, των ροών συλλογισμού και της παρακολούθησης επιδόσεων, καταγράφεται μέσω των πινάκων εργαλείων του Microsoft Foundry.
- **Ασφάλεια** μέσω της εγγενούς φιλοξενίας πρακτόρων στο Microsoft Foundry, η οποία περιλαμβάνει ελέγχους ασφαλείας όπως πρόσβαση βάσει ρόλων, χειρισμό ιδιωτικών δεδομένων και ενσωματωμένη ασφάλεια περιεχομένου.
- **Ανθεκτικότητα** καθώς τα νήματα πρακτόρων και οι ροές εργασιών μπορούν να διακόπτονται, να συνεχίζονται και να ανακάμπτουν από σφάλματα, επιτρέποντας διεργασίες μεγαλύτερης διάρκειας.
- **Έλεγχο** καθώς υποστηρίζονται ροές εργασιών με συμμετοχή ανθρώπου, όπου οι εργασίες επισημαίνονται ως απαιτούσες ανθρώπινη έγκριση.

Το Microsoft Agent Framework εστιάζει επίσης στη διαλειτουργικότητα μέσω:

- **Ανεξαρτησίας από το cloud** - Οι πράκτορες μπορούν να εκτελούνται σε κοντέινερ, σε εγκαταστάσεις και σε διάφορα νέφη.
- **Ανεξαρτησίας από τον πάροχο** - Οι πράκτορες μπορούν να δημιουργηθούν μέσω του SDK που προτιμάτε, συμπεριλαμβανομένων των Azure OpenAI και OpenAI
- **Ενσωμάτωσης ανοικτών προτύπων** - Οι πράκτορες μπορούν να χρησιμοποιούν πρωτόκολλα όπως τα Agent-to-Agent(A2A) και Model Context Protocol (MCP), για να ανακαλύπτουν και να χρησιμοποιούν άλλους πράκτορες και εργαλεία.
- **Προσθηκών και συνδέσεων** - Μπορούν να δημιουργηθούν συνδέσεις με υπηρεσίες δεδομένων και μνήμης όπως τα Microsoft Fabric, SharePoint, Pinecone και Qdrant.

Ας δούμε πώς εφαρμόζονται αυτές οι δυνατότητες σε μερικές από τις βασικές έννοιες του Microsoft Agent Framework.

Εκτελέστε τον κώδικα του Microsoft Agent Framework τοπικά, αναπτύξτε τον στο Microsoft Foundry ως φιλοξενούμενο πράκτορα ή συνδέστε τον με έναν πράκτορα προτροπών του Foundry. Η χρήση ενός πράκτορα προτροπών σημαίνει ότι το Foundry εκτελεί την ενορχήστρωση αυτού του πράκτορα· η ανάπτυξη ενός φιλοξενούμενου πράκτορα σημαίνει ότι ο κώδικάς σας αναλαμβάνει την ενορχήστρωση, ενώ το Foundry διαχειρίζεται τη φιλοξενία. Δείτε την ενότητα [Τύποι πρακτόρων της Microsoft με μια ματιά στο Μάθημα 02](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance), για να διακρίνετε την επιλογή πλαισίου από τις επιλογές περιβάλλοντος εκτέλεσης και φιλοξενίας.

## Βασικές έννοιες του Microsoft Agent Framework

### Πράκτορες

![Πλαίσιο Agent](../../../translated_images/el/agent-components.410a06daf87b4fef.webp)

**Δημιουργία πρακτόρων**

Η δημιουργία ενός πράκτορα γίνεται ορίζοντας την υπηρεσία συμπερασμού (πάροχο LLM), ένα
σύνολο οδηγιών που πρέπει να ακολουθεί ο πράκτορας AI και ένα εκχωρημένο `name`.
Εγκαταστήστε τις εξαρτήσεις του μαθήματος και ρυθμίστε το έργο σας στο Microsoft Foundry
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

Για ένα αυτόνομο τελικό σημείο Azure OpenAI, δείτε το [παράδειγμα Azure OpenAI του Μαθήματος 2](../02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb).

Το Agent Framework περιλαμβάνει επίσης δύο πελάτες OpenAI. Η διαφορά τους είναι το API
που καλούν:

• **`OpenAIChatClient`**: Χρησιμοποιεί το Responses API, το νεότερο API που χρησιμοποιεί αυτό το μάθημα για πράκτορες και εργαλεία.

• **`OpenAIChatCompletionClient`**: Χρησιμοποιεί το Chat Completions API, το παλαιότερο API «στέλνεις μηνύματα, λαμβάνεις ένα μήνυμα», το οποίο εξακολουθούν να χρησιμοποιούν πολλές υπάρχουσες εφαρμογές.

Σε αυτό το μάθημα, και οι δύο πελάτες συνδέονται με μια ανάπτυξη μοντέλου στο Microsoft Foundry. Τους περνάτε
τα `azure_endpoint` και `credential`, χρησιμοποιώντας τις τιμές `AZURE_OPENAI_ENDPOINT` και
`AZURE_OPENAI_DEPLOYMENT` από τον [οδηγό ρύθμισης του μαθήματος](../00-course-setup/README.md):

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

Αν δεν είστε βέβαιοι ποιο να επιλέξετε, διαλέξτε το `OpenAIChatClient`. Η τιμή `model` είναι το
όνομα της ανάπτυξης στο Foundry, επομένως ακολουθεί το
[χρονοδιάγραμμα απόσυρσης μοντέλων του Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
και όχι αυτό της OpenAI.

Για ένα τελικό σημείο Chat Completions συμβατό με OpenAI, καθορίστε τη βασική διεύθυνση URL και το μοντέλο του.
Αυτό το παράδειγμα [MiniMax](https://platform.minimaxi.com/) απαιτεί επίσης το `MINIMAX_API_KEY`.

```python
minimax_agent = OpenAIChatCompletionClient(
    base_url="https://api.minimax.io/v1",
    api_key=os.environ["MINIMAX_API_KEY"],
    model="MiniMax-M3",
).as_agent(name="HelpfulAssistant", instructions="You are a helpful assistant.")
```

Για απομακρυσμένους πράκτορες που χρησιμοποιούν το πρωτόκολλο A2A, δείτε το [παράδειγμα A2A του Μαθήματος 11](../11-agentic-protocols/code_samples/11-a2a-agent-framework.ipynb).

**Εκτέλεση πρακτόρων**

Χρησιμοποιήστε το `agent.run()` για μια πλήρη απόκριση. Για να λαμβάνετε ενημερώσεις καθώς φτάνουν,
επαναλάβετε τα στοιχεία του `agent.run(..., stream=True)`.

```python
result = await agent.run("What are good places to visit in Amsterdam?")
print(result.text)
```

```python
async for update in agent.run("What are good places to visit in Amsterdam?", stream=True):
    if update.text:
        print(update.text, end="", flush=True)
```

Κάθε εκτέλεση πράκτορα μπορεί επίσης να έχει επιλογές για την προσαρμογή παραμέτρων, όπως το `max_tokens` που χρησιμοποιεί ο πράκτορας, το `tools` που μπορεί να καλέσει ο πράκτορας, ακόμη και το ίδιο το `model` που χρησιμοποιείται για τον πράκτορα.

Αυτό είναι χρήσιμο σε περιπτώσεις όπου απαιτούνται συγκεκριμένα μοντέλα ή εργαλεία για την ολοκλήρωση της εργασίας ενός χρήστη.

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

αλλά και κατά την εκτέλεση του πράκτορα:

```python
result = await agent.run("What's the best place to visit in Seattle?", tools=[get_attractions])
print(result.text)
```

**Συνεδρίες πρακτόρων**

Χρησιμοποιήστε το `agent.create_session()` και περάστε την ίδια συνεδρία σε κάθε εκτέλεση, ώστε να διατηρείται
η κατάσταση της συνομιλίας από τη μία σειρά στην επόμενη. Μια εκτέλεση χωρίς συνεδρία δεν μοιράζεται το περιεχόμενό της
με μια μεταγενέστερη εκτέλεση.

```python
session = agent.create_session()
await agent.run("I am planning a trip to Amsterdam.", session=session)
response = await agent.run("What should I see on the first day?", session=session)
print(response.text)
```

Έπειτα, μπορείτε να σειριοποιήσετε τη συνεδρία για να την αποθηκεύσετε και να τη χρησιμοποιήσετε αργότερα:

```python
from agent_framework import AgentSession

saved_session = session.to_dict()
resumed_session = AgentSession.from_dict(saved_session)
```

**Middleware πρακτόρων**

Οι πράκτορες αλληλεπιδρούν με εργαλεία και LLM για να ολοκληρώνουν τις εργασίες των χρηστών. Σε ορισμένα σενάρια, θέλουμε να εκτελούμε ή να παρακολουθούμε ενέργειες ανάμεσα σε αυτές τις αλληλεπιδράσεις. Το middleware πρακτόρων μάς επιτρέπει να το κάνουμε μέσω:

*Middleware συναρτήσεων*

Αυτό το middleware μάς επιτρέπει να εκτελούμε μια ενέργεια ανάμεσα στον πράκτορα και μια συνάρτηση/ένα εργαλείο που πρόκειται να καλέσει. Για παράδειγμα, μπορεί να χρησιμοποιηθεί όταν θέλετε να καταγράψετε την κλήση μιας συνάρτησης.

Στον παρακάτω κώδικα, το `next` ορίζει αν θα κληθεί το επόμενο middleware ή η ίδια η συνάρτηση.

```python
from collections.abc import Awaitable, Callable

from agent_framework import FunctionInvocationContext


async def logging_function_middleware(
    context: FunctionInvocationContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Function middleware that logs function execution."""
    # Pre-processing: Log before function execution
    print(f"[Function] Calling {context.function.name}")

    # Continue to next middleware or function execution
    await next()

    # Post-processing: Log after function execution
    print(f"[Function] {context.function.name} completed")
```

*Middleware συνομιλίας*

Αυτό το middleware μάς επιτρέπει να εκτελούμε ή να καταγράφουμε μια ενέργεια ανάμεσα στον πράκτορα και στα αιτήματα προς το LLM.

Περιέχει σημαντικές πληροφορίες, όπως τα `messages` που αποστέλλονται στην υπηρεσία AI.

```python
from collections.abc import Awaitable, Callable

from agent_framework import ChatContext


async def logging_chat_middleware(
    context: ChatContext,
    next: Callable[[], Awaitable[None]],
) -> None:
    """Chat middleware that logs AI interactions."""
    # Pre-processing: Log before AI call
    print(f"[Chat] Sending {len(context.messages)} messages to AI")

    # Continue to next middleware or AI service
    await next()

    # Post-processing: Log when the AI call ends (a failed response also ends the call)
    if context.stream:
        # The caller reads the stream later, so log when it ends
        context.stream_result_hooks.append(lambda _: print("[Chat] AI call finished"))
    else:
        print("[Chat] AI call finished")

```

**Μνήμη πρακτόρων**

Στο [μάθημα Μνήμη πρακτόρων](../13-agent-memory/README.md), είδατε γιατί είναι σημαντική η μνήμη:
επιτρέπει σε έναν πράκτορα να θυμάται όσα του είπατε, ώστε να μην χρειάζεται να επαναλαμβάνεστε.
Το Microsoft Agent Framework σάς παρέχει τρία δομικά στοιχεία για τη μνήμη, και το καθένα
βασίζεται στο προηγούμενο. Δεν χρειάζεται να τα χρησιμοποιήσετε και τα τρία ταυτόχρονα. Ξεκινήστε με τις συνεδρίες και
προσθέστε τα υπόλοιπα όταν τα χρειαστεί ο πράκτοράς σας.

*Βραχυπρόθεσμη μνήμη με συνεδρίες*

Μια **συνεδρία** διατηρεί το ιστορικό μίας συνομιλίας. Σκεφτείτε την σαν ένα σημειωματάριο που ο πράκτορας
κρατά όσο συνομιλείτε. Γνωρίσατε τις συνεδρίες στην παραπάνω ενότητα «Συνεδρίες πρακτόρων»:

```python
session = agent.create_session()
await agent.run("Hi, I'd like to plan a trip to Lisbon.", session=session)
```

Δεν χρειάζεται να ρυθμίσετε κάτι επιπλέον. Το Agent Framework διατηρεί τα μηνύματα στη συνεδρία για
εσάς, χρησιμοποιώντας έναν ενσωματωμένο **πάροχο ιστορικού** (ένα στοιχείο που φορτώνει και αποθηκεύει μηνύματα)
με όνομα `InMemoryHistoryProvider`. Αυτό το σημειωματάριο διατηρείται μόνο όσο εκτελείται το πρόγραμμά σας.

*Αποθήκευση μιας συνομιλίας για αργότερα*

Για να συνεχίσετε μια συνομιλία μετά την επανεκκίνηση της εφαρμογής σας, αποθηκεύστε τη συνεδρία και φορτώστε την ξανά.
Το `to_dict()` μετατρέπει τη συνεδρία, μαζί με το ιστορικό της, σε απλά δεδομένα που μπορείτε να αποθηκεύσετε ως JSON:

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

Ο πράκτορας μπορεί να απαντήσει «Λισαβόνα», επειδή η επαναφερθείσα συνεδρία εξακολουθεί να περιέχει τα προηγούμενα
μηνύματα. Μια πραγματική εφαρμογή συνήθως θα διατηρούσε μία αποθηκευμένη συνεδρία ανά χρήστη σε μια βάση δεδομένων
αντί για ένα τοπικό αρχείο.

*Μακροπρόθεσμη μνήμη με παρόχους περιβάλλοντος*

Μερικές φορές ένας πράκτορας πρέπει να θυμάται ένα γεγονός σε *διαφορετικές* συνομιλίες, όπως την αγαπημένη θέση ενός
ταξιδιώτη. Αυτό το χειρίζεται ένας **πάροχος περιβάλλοντος**. Πρόκειται για μια μικρή κλάση με
δύο άγκιστρα που καλεί το Agent Framework σε κάθε εκτέλεση:

• **`before_run`**: Εκτελείται πριν από την κλήση του μοντέλου. Χρησιμοποιήστε το για να προσθέσετε όσα πρέπει να θυμάται ο πράκτορας, όπως «Αυτός ο ταξιδιώτης προτιμά θέση στο παράθυρο».

• **`after_run`**: Εκτελείται αφού απαντήσει το μοντέλο. Χρησιμοποιήστε το για να εντοπίζετε νέα γεγονότα που αξίζει να αποθηκευτούν.

Ακολουθεί ένας απλός πάροχος που θυμάται έναν τύπο προτίμησης:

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

Για να τον χρησιμοποιήσετε, περάστε τον πάροχο στο `as_agent()` μαζί με το ίδιο `client` που δημιουργήσατε στην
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

Η δεύτερη εκτέλεση ξεκινά μια νέα συνεδρία, επομένως δεν μπορεί να δει την πρώτη συνομιλία. Ο
πράκτορας εξακολουθεί να προτείνει θέση στο παράθυρο, επειδή το `before_run` πρόσθεσε την αποθηκευμένη προτίμηση
στις οδηγίες του. Οι συνεδρίες εξακολουθούν επίσης να λειτουργούν όπως πριν: το Agent Framework προσθέτει αυτόματα τον
ενσωματωμένο πάροχο ιστορικού, εκτός αν ορίσετε τον δικό σας.

Αυτό το παράδειγμα διατηρεί τις προτιμήσεις στη μνήμη για κάθε χρήστη, κάτι που είναι κατάλληλο για εκμάθηση.
Σε μια πραγματική εφαρμογή, θα τις αποθηκεύατε ανά χρήστη σε μια βάση δεδομένων. Οι έτοιμες υπηρεσίες μνήμης συνδέονται
με τον ίδιο τρόπο. Για παράδειγμα, το προαιρετικό πακέτο `agent-framework-mem0` (σε προέκδοση
κατά τη στιγμή της σύνταξης) παρέχει το `Mem0ContextProvider`, το οποίο αποθηκεύει μνήμες στο
[Mem0](../13-agent-memory/README.md#mem0).

**Παρατηρησιμότητα πρακτόρων**

Η παρατηρησιμότητα είναι σημαντική για τη δημιουργία αξιόπιστων και συντηρήσιμων συστημάτων με πράκτορες. Το MAF ενσωματώνεται με το OpenTelemetry, παρέχοντας ιχνηλάτηση και μετρήσεις για καλύτερη παρατηρησιμότητα.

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

Οι ροές εργασιών αποτελούνται από διαφορετικά στοιχεία που επιτρέπουν καλύτερο έλεγχο της ροής. Οι ροές εργασιών υποστηρίζουν επίσης **ενορχήστρωση πολλών πρακτόρων** και **σημεία ελέγχου** για την αποθήκευση της κατάστασής τους.

Τα βασικά στοιχεία μιας ροής εργασιών είναι:

**Εκτελεστές**

Οι εκτελεστές λαμβάνουν μηνύματα εισόδου, εκτελούν τις εργασίες που τους έχουν ανατεθεί και, στη συνέχεια, παράγουν ένα μήνυμα εξόδου. Έτσι, η ροή εργασιών προχωρά προς την ολοκλήρωση της ευρύτερης εργασίας. Οι εκτελεστές μπορεί να είναι είτε πράκτορες AI είτε προσαρμοσμένη λογική.

**Ακμές**

Οι ακμές χρησιμοποιούνται για τον ορισμό της ροής των μηνυμάτων σε μια ροή εργασιών. Μπορεί να είναι:

*Άμεσες ακμές* - Απλές συνδέσεις ένα προς ένα μεταξύ εκτελεστών:

```python
from agent_framework import WorkflowBuilder

builder = WorkflowBuilder(start_executor=source_executor)
builder.add_edge(source_executor, target_executor)
workflow = builder.build()
```

*Ακμές υπό συνθήκη* - Ενεργοποιούνται όταν ικανοποιηθεί μια συγκεκριμένη συνθήκη. Για παράδειγμα, όταν δεν υπάρχουν διαθέσιμα δωμάτια ξενοδοχείου, ένας εκτελεστής μπορεί να προτείνει άλλες επιλογές.

*Ακμές switch-case* - Δρομολογούν μηνύματα σε διαφορετικούς εκτελεστές βάσει καθορισμένων συνθηκών. Για παράδειγμα, αν ένας ταξιδιώτης έχει προνομιακή πρόσβαση, οι εργασίες του θα διεκπεραιώνονται μέσω άλλης ροής εργασιών.

*Ακμές διακλάδωσης* - Στέλνουν ένα μήνυμα σε πολλούς προορισμούς.

*Ακμές συγχώνευσης* - Συλλέγουν πολλά μηνύματα από διαφορετικούς εκτελεστές και τα στέλνουν σε έναν προορισμό.

**Συμβάντα**

Ελέγξτε το `event.type` σε κάθε `WorkflowEvent` για να δείτε τι συνέβη:

- `started` - Η εκτέλεση της ροής εργασιών ξεκινά
- `output` - Η ροή εργασιών παράγει έξοδο στο `event.data`
- `failed` - Η ροή εργασιών τερματίζεται με σφάλμα
- `executor_invoked` - Ένας εκτελεστής ξεκινά την επεξεργασία
- `executor_completed` - Ένας εκτελεστής ολοκληρώνει την επεξεργασία
- `request_info` - Ένας εκτελεστής ζητά είσοδο. Χρησιμοποιήστε το `event.request_id` για να στείλετε την απάντηση.

## Προηγμένα μοτίβα MAF

Οι παραπάνω ενότητες καλύπτουν τις βασικές έννοιες του Microsoft Agent Framework. Καθώς δημιουργείτε πιο σύνθετους πράκτορες, λάβετε υπόψη τα εξής προηγμένα μοτίβα:

- **Σύνθεση middleware**: Συνδέστε διαδοχικά πολλούς χειριστές middleware (καταγραφή, έλεγχο ταυτότητας, περιορισμό ρυθμού) χρησιμοποιώντας middleware συναρτήσεων και συνομιλίας, για λεπτομερή έλεγχο της συμπεριφοράς των πρακτόρων.
- **Σημεία ελέγχου ροών εργασιών**: Χρησιμοποιήστε συμβάντα ροής εργασιών και σειριοποίηση, για να αποθηκεύετε και να συνεχίζετε διεργασίες πρακτόρων μεγάλης διάρκειας.
- **Δυναμική επιλογή εργαλείων**: Συνδυάστε RAG πάνω σε περιγραφές εργαλείων με την καταχώριση εργαλείων του MAF, ώστε να παρουσιάζετε μόνο τα σχετικά εργαλεία για κάθε ερώτημα.
- **Παράδοση μεταξύ πολλών πρακτόρων**: Χρησιμοποιήστε ακμές ροής εργασιών και δρομολόγηση υπό συνθήκη, για να ενορχηστρώνετε παραδόσεις μεταξύ εξειδικευμένων πρακτόρων.

## Φιλοξενία πρακτόρων LangChain / LangGraph στο Microsoft Foundry

Το Microsoft Agent Framework είναι **διαλειτουργικό μεταξύ frameworks** — δεν περιορίζεστε σε agents που έχουν δημιουργηθεί με MAF. Αν έχετε ήδη έναν agent που έχει δημιουργηθεί με **LangChain** ή **LangGraph**, μπορείτε να τον εκτελέσετε ως **φιλοξενούμενο agent του Microsoft Foundry**, ώστε το Foundry να διαχειρίζεται για εσάς το περιβάλλον εκτέλεσης, τις συνεδρίες, την κλιμάκωση, την ταυτότητα και τα τελικά σημεία πρωτοκόλλου, ενώ η λογική του agent σας παραμένει στο LangGraph.

Αυτό γίνεται με το πακέτο `langchain_azure_ai.agents.hosting`, το οποίο εκθέτει ένα μεταγλωττισμένο γράφημα LangGraph μέσω των ίδιων πρωτοκόλλων που χρησιμοποιούν οι φιλοξενούμενοι agents του Foundry.

**1. Εγκαταστήστε το πρόσθετο φιλοξενίας:**

```bash
pip install -U "langchain-azure-ai[hosting]>=1.2.4" azure-identity
```

Το πρόσθετο `hosting` εγκαθιστά τις βιβλιοθήκες πρωτοκόλλων του Foundry: `azure-ai-agentserver-responses` (το τελικό σημείο `/responses` που είναι συμβατό με το OpenAI) και `azure-ai-agentserver-invocations` (το γενικό τελικό σημείο `/invocations`).

**2. Επιλέξτε ένα πρωτόκολλο φιλοξενίας:**

| Πρωτόκολλο | Κλάση φιλοξενίας | Τελικό σημείο | Χρήση όταν |
|----------|-----------|----------|----------|
| **Responses** | `ResponsesHostServer` | `/responses` | Θέλετε συνομιλία συμβατή με το OpenAI, ροή δεδομένων, ιστορικό απαντήσεων και διαχείριση νημάτων συνομιλίας — η προτεινόμενη προεπιλογή για συνομιλιακούς agents. |
| **Invocations** | `InvocationsHostServer` | `/invocations` | Χρειάζεστε προσαρμοσμένη μορφή JSON, τελικό σημείο τύπου webhook ή μη συνομιλιακή επεξεργασία. |

Καθώς το **Responses API είναι το κύριο API για ανάπτυξη agent στο Foundry**, ξεκινήστε με το `ResponsesHostServer` για τους περισσότερους agents.

**3. Ρυθμίστε τις μεταβλητές περιβάλλοντος** (`az login` πρώτα, ώστε να μπορεί να πραγματοποιήσει έλεγχο ταυτότητας το `DefaultAzureCredential`):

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

- **Συνομιλίες**: Οι πελάτες συνεχίζουν μια συνομιλία περνώντας το `previous_response_id` ή ένα αναγνωριστικό `conversation`. Αν το γράφημά σας έχει μεταγλωττιστεί με ένα checkpointer του LangGraph, το Foundry συσχετίζει την κατάσταση της συνομιλίας με το σημείο ελέγχου (χρησιμοποιήστε ένα μόνιμο checkpointer στην παραγωγή· το `MemorySaver` είναι κατάλληλο για τοπικές δοκιμές).
- **Συμμετοχή ανθρώπου στη διαδικασία**: Αν το γράφημά σας χρησιμοποιεί το `interrupt()` του LangGraph, το `ResponsesHostServer` εμφανίζει τη εκκρεμή διακοπή ως στοιχείο Responses `function_call` / `mcp_approval_request` και οι πελάτες συνεχίζουν με ένα αντίστοιχο `function_call_output` / `mcp_approval_response`.
- **Ανάπτυξη στο Foundry**: Αυτό το τοπικό παράδειγμα `ResponsesHostServer` δεν αποτελεί από μόνο του πρότυπο ανάπτυξης στο Foundry. Για πραγματική ανάπτυξη, ακολουθήστε τον τρέχοντα [οδηγό γρήγορης εκκίνησης για φιλοξενούμενους agents](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent), επιλέξτε τη διαδρομή LangChain/LangGraph και χρησιμοποιήστε το συντηρούμενο [δείγμα φιλοξενούμενου agent του Foundry](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Για την ανάπτυξη απαιτείται ο ρόλος **Foundry Project Manager** και πρόσθετες προϋποθέσεις έργου· ελέγξτε το πρότυπο πριν από την προμήθεια πόρων.

Μια εκτελέσιμη τοπική έκδοση αυτού του παραδείγματος βρίσκεται στο [code-samples/14-langchain-hosted-agent.py](../../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py). Για την πλήρη αναλυτική παρουσίαση της φιλοξενίας LangGraph, συμπεριλαμβανομένου του πρωτοκόλλου Invocations, των προσαρμοσμένων σχημάτων αιτημάτων και της αντιμετώπισης προβλημάτων, ανατρέξτε στο [Φιλοξενία agents LangGraph ως φιλοξενούμενων agents του Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).

## Δείγματα κώδικα 

Μπορείτε να βρείτε δείγματα κώδικα για το Microsoft Agent Framework σε αυτό το αποθετήριο, στα αρχεία `xx-python-agent-framework` και `xx-dotnet-agent-framework`.

## Έχετε περισσότερες ερωτήσεις σχετικά με το Microsoft Agent Framework;

Εγγραφείτε στο [Discord του Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) για να γνωρίσετε άλλους εκπαιδευόμενους, να συμμετάσχετε σε ώρες γραφείου και να λάβετε απαντήσεις στις ερωτήσεις σας σχετικά με τους AI Agents.
## Προηγούμενο μάθημα

[Μνήμη για AI Agents](../13-agent-memory/README.md)

## Επόμενο μάθημα

[Δημιουργία agents για χρήση υπολογιστή (CUA)](../15-browser-use/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->