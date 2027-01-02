[![Μοτίβο σχεδιασμού πλάνου](../../../translated_images/el/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Κάντε κλικ στην παραπάνω εικόνα για να δείτε το βίντεο αυτού του μαθήματος)_

# Σχεδιασμός πλάνου

## Εισαγωγή

Σε αυτό το μάθημα θα καλύψουμε

* Τον ορισμό ενός σαφούς συνολικού στόχου και τη διάσπαση μιας σύνθετης εργασίας σε διαχειρίσιμες εργασίες.
* Την αξιοποίηση δομημένης εξόδου για πιο αξιόπιστες και αναγνώσιμες από μηχανές απαντήσεις.
* Την εφαρμογή μιας προσέγγισης βασισμένης σε συμβάντα για τη διαχείριση δυναμικών εργασιών και μη αναμενόμενων εισόδων.

## Μαθησιακοί στόχοι

Μετά την ολοκλήρωση αυτού του μαθήματος, θα κατανοείτε πώς να:

* Προσδιορίζετε και ορίζετε έναν συνολικό στόχο για έναν πράκτορα AI, διασφαλίζοντας ότι γνωρίζει με σαφήνεια τι πρέπει να επιτευχθεί.
* Διασπάτε μια σύνθετη εργασία σε διαχειρίσιμες υποεργασίες και να τις οργανώνετε σε λογική σειρά.
* Εξοπλίζετε τους πράκτορες με τα κατάλληλα εργαλεία (π.χ. εργαλεία αναζήτησης ή ανάλυσης δεδομένων), να αποφασίζετε πότε και πώς χρησιμοποιούνται και να διαχειρίζεστε απρόβλεπτες καταστάσεις που προκύπτουν.
* Αξιολογείτε τα αποτελέσματα των υποεργασιών, να μετράτε την απόδοση και να επαναλαμβάνετε τις ενέργειες για να βελτιώνετε το τελικό αποτέλεσμα.

## Ορισμός του συνολικού στόχου και διάσπαση μιας εργασίας

![Ορισμός στόχων και εργασιών](../../../translated_images/el/defining-goals-tasks.d70439e19e37c47a.webp)

Οι περισσότερες εργασίες του πραγματικού κόσμου είναι υπερβολικά σύνθετες για να ολοκληρωθούν με ένα μόνο βήμα. Ένας πράκτορας AI χρειάζεται έναν συνοπτικό στόχο που να καθοδηγεί τον σχεδιασμό και τις ενέργειές του. Για παράδειγμα, ας εξετάσουμε τον στόχο:

    "Generate a 3-day travel itinerary."

Παρότι είναι απλό να διατυπωθεί, χρειάζεται ακόμη βελτίωση. Όσο πιο σαφής είναι ο στόχος, τόσο καλύτερα μπορεί ο πράκτορας (και όσοι άνθρωποι συνεργάζονται μαζί του) να επικεντρωθούν στην επίτευξη του σωστού αποτελέσματος, όπως στη δημιουργία ενός ολοκληρωμένου δρομολογίου με επιλογές πτήσεων, προτάσεις ξενοδοχείων και προτάσεις δραστηριοτήτων.

### Διάσπαση εργασιών

Οι μεγάλες ή περίπλοκες εργασίες γίνονται πιο διαχειρίσιμες όταν διασπώνται σε μικρότερες υποεργασίες προσανατολισμένες σε στόχους.
Για το παράδειγμα του ταξιδιωτικού δρομολογίου, θα μπορούσατε να διασπάσετε τον στόχο ως εξής:

* Κράτηση πτήσης
* Κράτηση ξενοδοχείου
* Ενοικίαση αυτοκινήτου
* Εξατομίκευση

Στη συνέχεια, κάθε υποεργασία μπορεί να ανατεθεί σε εξειδικευμένους πράκτορες ή διαδικασίες. Ένας πράκτορας μπορεί να ειδικεύεται στην αναζήτηση των καλύτερων προσφορών πτήσεων, ένας άλλος να εστιάζει στις κρατήσεις ξενοδοχείων κ.ο.κ. Έπειτα, ένας συντονιστικός ή «κατάντη» πράκτορας μπορεί να συνδυάσει αυτά τα αποτελέσματα σε ένα ενιαίο, συνεκτικό δρομολόγιο για τον τελικό χρήστη.

Αυτή η αρθρωτή προσέγγιση επιτρέπει επίσης σταδιακές βελτιώσεις. Για παράδειγμα, θα μπορούσατε να προσθέσετε εξειδικευμένους πράκτορες για προτάσεις φαγητού ή τοπικές δραστηριότητες και να βελτιώνετε το δρομολόγιο με την πάροδο του χρόνου.

### Δομημένη έξοδος

Τα μεγάλα γλωσσικά μοντέλα (LLM) μπορούν να δημιουργούν δομημένη έξοδο (π.χ. JSON) την οποία οι κατάντη πράκτορες ή υπηρεσίες μπορούν να αναλύουν και να επεξεργάζονται ευκολότερα. Αυτό είναι ιδιαίτερα χρήσιμο σε περιβάλλον πολλών πρακτόρων, όπου μπορούμε να εκτελέσουμε αυτές τις εργασίες αφού λάβουμε την έξοδο του σχεδιασμού.

Το παρακάτω απόσπασμα Python παρουσιάζει έναν απλό πράκτορα σχεδιασμού που διασπά έναν στόχο σε υποεργασίες και δημιουργεί ένα δομημένο πλάνο:

```python
from pydantic import BaseModel
from enum import Enum
from typing import List, Optional, Union
import json
import os
from typing import Optional
from pprint import pprint
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

class AgentEnum(str, Enum):
    FlightBooking = "flight_booking"
    HotelBooking = "hotel_booking"
    CarRental = "car_rental"
    ActivitiesBooking = "activities_booking"
    DestinationInfo = "destination_info"
    DefaultAgent = "default_agent"
    GroupChatManager = "group_chat_manager"

# Travel SubTask Model
class TravelSubTask(BaseModel):
    task_details: str
    assigned_agent: AgentEnum  # we want to assign the task to the agent

class TravelPlan(BaseModel):
    main_task: str
    subtasks: List[TravelSubTask]
    is_greeting: bool

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Define the user message
system_prompt = """You are a planner agent.
    Your job is to decide which agents to run based on the user's request.
    Provide your response in JSON format with the following structure:
{'main_task': 'Plan a family trip from Singapore to Melbourne.',
 'subtasks': [{'assigned_agent': 'flight_booking',
               'task_details': 'Book round-trip flights from Singapore to '
                               'Melbourne.'}
    Below are the available agents specialised in different tasks:
    - FlightBooking: For booking flights and providing flight information
    - HotelBooking: For booking hotels and providing hotel information
    - CarRental: For booking cars and providing car rental information
    - ActivitiesBooking: For booking activities and providing activity information
    - DestinationInfo: For providing information about destinations
    - DefaultAgent: For handling general requests"""

user_message = "Create a travel plan for a family of 2 kids from Singapore to Melbourne"

response = client.create_response(input=user_message, instructions=system_prompt)

response_content = response.output_text
pprint(json.loads(response_content))
```

### Πράκτορας σχεδιασμού με ενορχήστρωση πολλών πρακτόρων

Σε αυτό το παράδειγμα, ένας Semantic Router Agent λαμβάνει ένα αίτημα χρήστη (π.χ. «Χρειάζομαι ένα πλάνο ξενοδοχείων για το ταξίδι μου.»).

Στη συνέχεια, ο σχεδιαστής:

* Λαμβάνει το πλάνο ξενοδοχείου: Ο σχεδιαστής λαμβάνει το μήνυμα του χρήστη και, με βάση μια προτροπή συστήματος (που περιλαμβάνει λεπτομέρειες για τους διαθέσιμους πράκτορες), δημιουργεί ένα δομημένο ταξιδιωτικό πλάνο.
* Καταγράφει τους πράκτορες και τα εργαλεία τους: Το μητρώο πρακτόρων περιέχει μια λίστα πρακτόρων (π.χ. για πτήσεις, ξενοδοχεία, ενοικίαση αυτοκινήτων και δραστηριότητες) μαζί με τις λειτουργίες ή τα εργαλεία που προσφέρουν.
* Δρομολογεί το πλάνο στους αντίστοιχους πράκτορες: Ανάλογα με τον αριθμό των υποεργασιών, ο σχεδιαστής είτε στέλνει το μήνυμα απευθείας σε έναν εξειδικευμένο πράκτορα (για περιπτώσεις με μία μόνο εργασία) είτε συντονίζει τη συνεργασία πολλών πρακτόρων μέσω ενός διαχειριστή ομαδικής συνομιλίας.
* Συνοψίζει το αποτέλεσμα: Τέλος, ο σχεδιαστής συνοψίζει το πλάνο που δημιουργήθηκε, ώστε να είναι σαφές.
Το παρακάτω δείγμα κώδικα Python παρουσιάζει αυτά τα βήματα:

```python

from pydantic import BaseModel

from enum import Enum
from typing import List, Optional, Union

class AgentEnum(str, Enum):
    FlightBooking = "flight_booking"
    HotelBooking = "hotel_booking"
    CarRental = "car_rental"
    ActivitiesBooking = "activities_booking"
    DestinationInfo = "destination_info"
    DefaultAgent = "default_agent"
    GroupChatManager = "group_chat_manager"

# Travel SubTask Model

class TravelSubTask(BaseModel):
    task_details: str
    assigned_agent: AgentEnum # we want to assign the task to the agent

class TravelPlan(BaseModel):
    main_task: str
    subtasks: List[TravelSubTask]
    is_greeting: bool
import json
import os
from typing import Optional

from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

# Create the client

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

from pprint import pprint

# Define the user message

system_prompt = """You are a planner agent.
    Your job is to decide which agents to run based on the user's request.
    Below are the available agents specialized in different tasks:
    - FlightBooking: For booking flights and providing flight information
    - HotelBooking: For booking hotels and providing hotel information
    - CarRental: For booking cars and providing car rental information
    - ActivitiesBooking: For booking activities and providing activity information
    - DestinationInfo: For providing information about destinations
    - DefaultAgent: For handling general requests"""

user_message = "Create a travel plan for a family of 2 kids from Singapore to Melbourne"

response = client.create_response(input=user_message, instructions=system_prompt)

response_content = response.output_text

# Print the response content after loading it as JSON

pprint(json.loads(response_content))
```

Ακολουθεί η έξοδος από τον προηγούμενο κώδικα και μπορείτε στη συνέχεια να χρησιμοποιήσετε αυτήν τη δομημένη έξοδο για να δρομολογήσετε `assigned_agent` και να συνοψίσετε το ταξιδιωτικό πλάνο για τον τελικό χρήστη.

```json
{
    "is_greeting": "False",
    "main_task": "Plan a family trip from Singapore to Melbourne.",
    "subtasks": [
        {
            "assigned_agent": "flight_booking",
            "task_details": "Book round-trip flights from Singapore to Melbourne."
        },
        {
            "assigned_agent": "hotel_booking",
            "task_details": "Find family-friendly hotels in Melbourne."
        },
        {
            "assigned_agent": "car_rental",
            "task_details": "Arrange a car rental suitable for a family of four in Melbourne."
        },
        {
            "assigned_agent": "activities_booking",
            "task_details": "List family-friendly activities in Melbourne."
        },
        {
            "assigned_agent": "destination_info",
            "task_details": "Provide information about Melbourne as a travel destination."
        }
    ]
}
```

Ολοκληρώστε τη [ρύθμιση του σημειωματάριου Foundry](../00-course-setup/README.md#verify-your-setup), έπειτα εκτελέστε το [σημειωματάριο σχεδιασμού](./code_samples/07-python-agent-framework.ipynb). Τα εργαλεία κρατήσεων προσομοιώνονται· δεν χρειάζονται διαπιστευτήρια ταξιδιωτικών υπηρεσιών.

### Επαναληπτικός σχεδιασμός

Ορισμένες εργασίες απαιτούν αλληλεπίδραση ή εκ νέου σχεδιασμό, όπου το αποτέλεσμα μιας υποεργασίας επηρεάζει την επόμενη. Για παράδειγμα, αν ο πράκτορας εντοπίσει μη αναμενόμενη μορφή δεδομένων κατά την κράτηση πτήσεων, ίσως χρειαστεί να προσαρμόσει τη στρατηγική του πριν προχωρήσει στις κρατήσεις ξενοδοχείων.

Επιπλέον, τα σχόλια των χρηστών (π.χ. όταν ένας άνθρωπος αποφασίζει ότι προτιμά μια νωρίτερη πτήση) μπορούν να προκαλέσουν μερικό επανασχεδιασμό. Αυτή η δυναμική, επαναληπτική προσέγγιση διασφαλίζει ότι η τελική λύση ανταποκρίνεται στους περιορισμούς του πραγματικού κόσμου και στις μεταβαλλόμενες προτιμήσεις των χρηστών.

π.χ. δείγμα κώδικα

```python
import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential
#.. same as previous code and pass on the user history, current plan

system_prompt = """You are a planner agent to optimize the
    Your job is to decide which agents to run based on the user's request.
    Below are the available agents specialized in different tasks:
    - FlightBooking: For booking flights and providing flight information
    - HotelBooking: For booking hotels and providing hotel information
    - CarRental: For booking cars and providing car rental information
    - ActivitiesBooking: For booking activities and providing activity information
    - DestinationInfo: For providing information about destinations
    - DefaultAgent: For handling general requests"""

user_message = "Create a travel plan for a family of 2 kids from Singapore to Melbourne"

response = client.create_response(
    input=user_message,
    instructions=system_prompt,
    context=f"Previous travel plan - {TravelPlan}",
)
# .. re-plan and send the tasks to respective agents
```

Για πληρέστερο σχεδιασμό, δείτε το Magnetic One <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">άρθρο ιστολογίου</a> για την επίλυση σύνθετων εργασιών.

## Σύνοψη

Σε αυτό το άρθρο εξετάσαμε ένα παράδειγμα δημιουργίας ενός σχεδιαστή που μπορεί να επιλέγει δυναμικά τους διαθέσιμους ορισμένους πράκτορες. Η έξοδος του σχεδιαστή διασπά τις εργασίες και αναθέτει τους πράκτορες, ώστε να μπορούν να εκτελεστούν. Θεωρείται δεδομένο ότι οι πράκτορες έχουν πρόσβαση στις λειτουργίες/και στα εργαλεία που απαιτούνται για την εκτέλεση της εργασίας. Εκτός από τους πράκτορες, μπορείτε να συμπεριλάβετε και άλλα μοτίβα, όπως αναστοχασμό, σύνοψη και κυκλική συνομιλία, για περαιτέρω προσαρμογή.

## Πρόσθετοι πόροι

Magentic One - Ένα γενικού σκοπού σύστημα πολλών πρακτόρων για την επίλυση σύνθετων εργασιών, το οποίο έχει επιτύχει εντυπωσιακά αποτελέσματα σε πολλά απαιτητικά σημεία αναφοράς για πράκτορες. Αναφορά: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. Σε αυτήν την υλοποίηση, ο ενορχηστρωτής δημιουργεί πλάνα ειδικά για κάθε εργασία και αναθέτει αυτές τις εργασίες στους διαθέσιμους πράκτορες. Εκτός από τον σχεδιασμό, ο ενορχηστρωτής χρησιμοποιεί επίσης έναν μηχανισμό παρακολούθησης της προόδου της εργασίας και επανασχεδιάζει το πλάνο ανάλογα με τις ανάγκες.

### Έχετε περισσότερες ερωτήσεις σχετικά με το μοτίβο σχεδιασμού;

Εγγραφείτε στο [Discord του Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) για να γνωρίσετε άλλους εκπαιδευόμενους, να συμμετάσχετε σε ώρες γραφείου και να λάβετε απαντήσεις στις ερωτήσεις σας για τους πράκτορες AI.

## Προηγούμενο μάθημα

[Δημιουργία αξιόπιστων πρακτόρων AI](../06-building-trustworthy-agents/README.md)

## Επόμενο μάθημα

[Μοτίβο σχεδιασμού πολλών πρακτόρων](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->