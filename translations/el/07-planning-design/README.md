[![Μοτίβο σχεδίασης σχεδιασμού](../../../translated_images/el/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(Κάντε κλικ στην παραπάνω εικόνα για να δείτε το βίντεο αυτού του μαθήματος)_

# Σχεδιασμός

## Εισαγωγή

Σε αυτό το μάθημα θα καλύψουμε

* Τον ορισμό ενός σαφούς συνολικού στόχου και τη διάσπαση μιας σύνθετης εργασίας σε διαχειρίσιμες εργασίες.
* Την αξιοποίηση δομημένης εξόδου για πιο αξιόπιστες και αναγνώσιμες από μηχανές απαντήσεις.
* Την εφαρμογή μιας προσέγγισης βάσει συμβάντων για τη διαχείριση δυναμικών εργασιών και μη αναμενόμενων εισόδων.

## Στόχοι μάθησης

Μετά την ολοκλήρωση αυτού του μαθήματος, θα κατανοείτε τα εξής:

* Να προσδιορίζετε και να ορίζετε έναν συνολικό στόχο για έναν παράγοντα AI, διασφαλίζοντας ότι γνωρίζει με σαφήνεια τι πρέπει να επιτευχθεί.
* Να αναλύετε μια σύνθετη εργασία σε διαχειρίσιμες υποεργασίες και να τις οργανώνετε σε μια λογική ακολουθία.
* Να εξοπλίζετε τους παράγοντες με τα κατάλληλα εργαλεία (π.χ. εργαλεία αναζήτησης ή ανάλυσης δεδομένων), να αποφασίζετε πότε και πώς χρησιμοποιούνται και να διαχειρίζεστε τις μη αναμενόμενες καταστάσεις που προκύπτουν.
* Να αξιολογείτε τα αποτελέσματα των υποεργασιών, να μετράτε την απόδοση και να επαναλαμβάνετε ενέργειες για τη βελτίωση του τελικού αποτελέσματος.

## Ορισμός του συνολικού στόχου και διάσπαση μιας εργασίας

![Ορισμός στόχων και εργασιών](../../../translated_images/el/defining-goals-tasks.d70439e19e37c47a.webp)

Οι περισσότερες εργασίες στον πραγματικό κόσμο είναι υπερβολικά σύνθετες για να αντιμετωπιστούν σε ένα μόνο βήμα. Ένας παράγοντας AI χρειάζεται έναν συνοπτικό στόχο που να καθοδηγεί τον σχεδιασμό και τις ενέργειές του. Για παράδειγμα, εξετάστε τον στόχο:

    "Generate a 3-day travel itinerary."

Αν και είναι απλό να διατυπωθεί, εξακολουθεί να χρειάζεται περαιτέρω επεξεργασία. Όσο σαφέστερος είναι ο στόχος, τόσο καλύτερα μπορούν ο παράγοντας (και τυχόν ανθρώπινοι συνεργάτες) να εστιάσουν στην επίτευξη του σωστού αποτελέσματος, όπως η δημιουργία ενός ολοκληρωμένου δρομολογίου με επιλογές πτήσεων, προτάσεις ξενοδοχείων και προτάσεις δραστηριοτήτων.

### Ανάλυση εργασιών

Οι μεγάλες ή περίπλοκες εργασίες γίνονται πιο διαχειρίσιμες όταν διασπώνται σε μικρότερες υποεργασίες προσανατολισμένες σε στόχους.
Για το παράδειγμα του ταξιδιωτικού δρομολογίου, θα μπορούσατε να αναλύσετε τον στόχο ως εξής:

* Κράτηση πτήσης
* Κράτηση ξενοδοχείου
* Ενοικίαση αυτοκινήτου
* Εξατομίκευση

Κάθε υποεργασία μπορεί στη συνέχεια να αναληφθεί από ειδικευμένους παράγοντες ή διεργασίες. Ένας παράγοντας μπορεί να ειδικεύεται στην αναζήτηση των καλύτερων προσφορών πτήσεων, ένας άλλος να επικεντρώνεται στις κρατήσεις ξενοδοχείων και ούτω καθεξής. Ένας συντονιστικός παράγοντας ή παράγοντας «επόμενου σταδίου» μπορεί στη συνέχεια να συγκεντρώσει αυτά τα αποτελέσματα σε ένα ενιαίο, συνεκτικό δρομολόγιο για τον τελικό χρήστη.

Αυτή η αρθρωτή προσέγγιση επιτρέπει επίσης σταδιακές βελτιώσεις. Για παράδειγμα, θα μπορούσατε να προσθέσετε εξειδικευμένους παράγοντες για προτάσεις φαγητού ή προτάσεις τοπικών δραστηριοτήτων και να βελτιώνετε το δρομολόγιο με την πάροδο του χρόνου.

### Δομημένη έξοδος

Τα Μεγάλα Γλωσσικά Μοντέλα (LLM) μπορούν να δημιουργήσουν δομημένη έξοδο (π.χ. JSON), την οποία οι παράγοντες ή οι υπηρεσίες επόμενου σταδίου μπορούν να αναλύσουν και να επεξεργαστούν ευκολότερα. Αυτό είναι ιδιαίτερα χρήσιμο σε ένα πλαίσιο πολλαπλών παραγόντων, όπου μπορούμε να εκτελέσουμε αυτές τις εργασίες αφού λάβουμε την έξοδο σχεδιασμού.

Το ακόλουθο απόσπασμα κώδικα Python παρουσιάζει έναν απλό παράγοντα σχεδιασμού που αναλύει έναν στόχο σε υποεργασίες και δημιουργεί ένα δομημένο σχέδιο:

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

### Παράγοντας σχεδιασμού με ενορχήστρωση πολλαπλών παραγόντων

Σε αυτό το παράδειγμα, ένας παράγοντας σημασιολογικής δρομολόγησης λαμβάνει ένα αίτημα χρήστη (π.χ. «Χρειάζομαι ένα σχέδιο ξενοδοχείου για το ταξίδι μου»).

Στη συνέχεια, ο σχεδιαστής:

* Λαμβάνει το σχέδιο ξενοδοχείου: Ο σχεδιαστής λαμβάνει το μήνυμα του χρήστη και, με βάση ένα μήνυμα συστήματος (που περιλαμβάνει λεπτομέρειες για τους διαθέσιμους παράγοντες), δημιουργεί ένα δομημένο ταξιδιωτικό σχέδιο.
* Παραθέτει τους παράγοντες και τα εργαλεία τους: Το μητρώο παραγόντων περιέχει μια λίστα παραγόντων (π.χ. για πτήσεις, ξενοδοχεία, ενοικίαση αυτοκινήτων και δραστηριότητες), μαζί με τις συναρτήσεις ή τα εργαλεία που προσφέρουν.
* Δρομολογεί το σχέδιο στους αντίστοιχους παράγοντες: Ανάλογα με τον αριθμό των υποεργασιών, ο σχεδιαστής είτε στέλνει το μήνυμα απευθείας σε έναν εξειδικευμένο παράγοντα (για σενάρια μίας εργασίας) είτε συντονίζει μέσω ενός διαχειριστή ομαδικής συνομιλίας για συνεργασία πολλαπλών παραγόντων.
* Συνοψίζει το αποτέλεσμα: Τέλος, ο σχεδιαστής συνοψίζει το σχέδιο που δημιουργήθηκε για λόγους σαφήνειας.
Το ακόλουθο δείγμα κώδικα Python παρουσιάζει αυτά τα βήματα:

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

Ακολουθεί η έξοδος από τον προηγούμενο κώδικα. Στη συνέχεια, μπορείτε να χρησιμοποιήσετε αυτή τη δομημένη έξοδο για να δρομολογήσετε στο `assigned_agent` και να συνοψίσετε το ταξιδιωτικό σχέδιο για τον τελικό χρήστη.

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

Ολοκληρώστε τη [ρύθμιση του σημειωματάριου Foundry](../00-course-setup/README.md#verify-your-setup) και, στη συνέχεια, εκτελέστε το [σημειωματάριο σχεδιασμού](./code_samples/07-python-agent-framework.ipynb). Τα εργαλεία κράτησης είναι προσομοιωμένα· δεν χρειάζονται διαπιστευτήρια ταξιδιωτικών υπηρεσιών.

### Επαναληπτικός σχεδιασμός

Ορισμένες εργασίες απαιτούν αλληλεπίδραση ή επανασχεδιασμό, όπου το αποτέλεσμα μιας υποεργασίας επηρεάζει την επόμενη. Για παράδειγμα, αν ο παράγοντας εντοπίσει μια μη αναμενόμενη μορφή δεδομένων κατά την κράτηση πτήσεων, μπορεί να χρειαστεί να προσαρμόσει τη στρατηγική του πριν προχωρήσει στις κρατήσεις ξενοδοχείων.

Επιπλέον, τα σχόλια του χρήστη (π.χ. αν ένας άνθρωπος αποφασίσει ότι προτιμά μια πρωιμότερη πτήση) μπορούν να ενεργοποιήσουν έναν μερικό επανασχεδιασμό. Αυτή η δυναμική, επαναληπτική προσέγγιση διασφαλίζει ότι η τελική λύση ευθυγραμμίζεται με τους περιορισμούς του πραγματικού κόσμου και τις εξελισσόμενες προτιμήσεις του χρήστη.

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

Για πιο ολοκληρωμένο σχεδιασμό, ανατρέξτε στο <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">άρθρο ιστολογίου</a> για το Magnetic One, σχετικά με την επίλυση σύνθετων εργασιών.

## Σύνοψη

Σε αυτό το άρθρο εξετάσαμε ένα παράδειγμα δημιουργίας ενός σχεδιαστή που μπορεί να επιλέγει δυναμικά τους διαθέσιμους καθορισμένους παράγοντες. Η έξοδος του Σχεδιαστή αναλύει τις εργασίες και αναθέτει τους παράγοντες, ώστε να μπορούν να εκτελεστούν. Θεωρείται δεδομένο ότι οι παράγοντες έχουν πρόσβαση στις συναρτήσεις/στα εργαλεία που απαιτούνται για την εκτέλεση της εργασίας. Εκτός από τους παράγοντες, μπορείτε να συμπεριλάβετε και άλλα μοτίβα, όπως αναστοχασμό, σύνοψη και κυκλική συνομιλία, για περαιτέρω προσαρμογή.

## Πρόσθετοι πόροι

Magentic One - Ένα γενικής χρήσης σύστημα πολλαπλών παραγόντων για την επίλυση σύνθετων εργασιών, το οποίο έχει επιτύχει εντυπωσιακά αποτελέσματα σε πολλαπλά απαιτητικά σημεία αναφοράς παραγόντων. Αναφορά: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. Σε αυτή την υλοποίηση, ο ενορχηστρωτής δημιουργεί σχέδια ειδικά για κάθε εργασία και αναθέτει αυτές τις εργασίες στους διαθέσιμους παράγοντες. Εκτός από τον σχεδιασμό, ο ενορχηστρωτής χρησιμοποιεί επίσης έναν μηχανισμό παρακολούθησης για να ελέγχει την πρόοδο της εργασίας και να επανασχεδιάζει όπου χρειάζεται.

### Έχετε περισσότερες ερωτήσεις σχετικά με το μοτίβο σχεδίασης σχεδιασμού;

Γίνετε μέλος του [Discord του Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) για να γνωρίσετε άλλους εκπαιδευόμενους, να παρακολουθήσετε ώρες γραφείου και να λάβετε απαντήσεις στις ερωτήσεις σας σχετικά με τους παράγοντες AI.

## Προηγούμενο μάθημα

[Δημιουργία αξιόπιστων παραγόντων AI](../06-building-trustworthy-agents/README.md)

## Επόμενο μάθημα

[Μοτίβο σχεδίασης πολλαπλών παραγόντων](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->