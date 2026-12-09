[![Αξιόπιστοι πράκτορες ΤΝ](../../../translated_images/el/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Κάντε κλικ στην παραπάνω εικόνα για να δείτε το βίντεο αυτού του μαθήματος)_

# Δημιουργία αξιόπιστων πρακτόρων ΤΝ

## Εισαγωγή

Αυτό το μάθημα καλύπτει:

- Πώς να δημιουργείτε και να αναπτύσσετε ασφαλείς και αποτελεσματικούς πράκτορες ΤΝ
- Σημαντικά ζητήματα ασφάλειας κατά την ανάπτυξη πρακτόρων ΤΝ.
- Πώς να διατηρείτε το απόρρητο των δεδομένων και των χρηστών κατά την ανάπτυξη πρακτόρων ΤΝ.

## Μαθησιακοί στόχοι

Μετά την ολοκλήρωση αυτού του μαθήματος, θα γνωρίζετε πώς να:

- Εντοπίζετε και μετριάζετε κινδύνους κατά τη δημιουργία πρακτόρων ΤΝ.
- Εφαρμόζετε μέτρα ασφάλειας για να διασφαλίζετε τη σωστή διαχείριση των δεδομένων και της πρόσβασης.
- Δημιουργείτε πράκτορες ΤΝ που διατηρούν το απόρρητο των δεδομένων και προσφέρουν ποιοτική εμπειρία χρήστη.

## Ασφάλεια

Ας εξετάσουμε πρώτα πώς δημιουργούνται ασφαλείς εφαρμογές με πράκτορες. Ασφάλεια σημαίνει ότι ο πράκτορας ΤΝ λειτουργεί όπως έχει σχεδιαστεί. Ως δημιουργοί εφαρμογών με πράκτορες, διαθέτουμε μεθόδους και εργαλεία για να μεγιστοποιήσουμε την ασφάλεια:

### Δημιουργία πλαισίου μηνυμάτων συστήματος

Αν έχετε δημιουργήσει ποτέ μια εφαρμογή ΤΝ χρησιμοποιώντας Μεγάλα Γλωσσικά Μοντέλα (LLM), γνωρίζετε πόσο σημαντικός είναι ο σχεδιασμός μιας ισχυρής προτροπής ή ενός μηνύματος συστήματος. Αυτές οι προτροπές καθορίζουν τους μετακανόνες, τις οδηγίες και τις κατευθυντήριες γραμμές για τον τρόπο με τον οποίο το LLM θα αλληλεπιδρά με τον χρήστη και τα δεδομένα.

Για τους πράκτορες ΤΝ, η προτροπή συστήματος είναι ακόμη πιο σημαντική, καθώς οι πράκτορες ΤΝ χρειάζονται πολύ συγκεκριμένες οδηγίες για να ολοκληρώσουν τις εργασίες που έχουμε σχεδιάσει για αυτούς.

Για να δημιουργήσουμε κλιμακώσιμες προτροπές συστήματος, μπορούμε να χρησιμοποιήσουμε ένα πλαίσιο μηνυμάτων συστήματος για τη δημιουργία ενός ή περισσότερων πρακτόρων στην εφαρμογή μας:

![Δημιουργία πλαισίου μηνυμάτων συστήματος](../../../translated_images/el/system-message-framework.3a97368c92d11d68.webp)

#### Βήμα 1: Δημιουργήστε ένα μετα-μήνυμα συστήματος 

Η μετα-προτροπή θα χρησιμοποιηθεί από ένα LLM για τη δημιουργία των προτροπών συστήματος για τους πράκτορες που δημιουργούμε. Τη σχεδιάζουμε ως πρότυπο, ώστε να μπορούμε να δημιουργούμε αποτελεσματικά πολλούς πράκτορες, αν χρειαστεί.

Ακολουθεί ένα παράδειγμα μετα-μηνύματος συστήματος που θα δίναμε στο LLM:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### Βήμα 2: Δημιουργήστε μια βασική προτροπή

Το επόμενο βήμα είναι να δημιουργήσετε μια βασική προτροπή που περιγράφει τον πράκτορα ΤΝ. Θα πρέπει να συμπεριλάβετε τον ρόλο του πράκτορα, τις εργασίες που θα ολοκληρώσει και οποιεσδήποτε άλλες ευθύνες του.

Ακολουθεί ένα παράδειγμα:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### Βήμα 3: Παρέχετε ένα βασικό μήνυμα συστήματος στο LLM

Τώρα μπορούμε να βελτιστοποιήσουμε αυτό το μήνυμα συστήματος, παρέχοντας το μετα-μήνυμα συστήματος ως μήνυμα συστήματος, μαζί με το βασικό μας μήνυμα συστήματος.

Έτσι θα δημιουργηθεί ένα μήνυμα συστήματος που έχει σχεδιαστεί καλύτερα για να καθοδηγεί τους πράκτορές μας ΤΝ:

```markdown
**Company Name:** Contoso Travel  
**Role:** Travel Agent Assistant

**Objective:**  
You are an AI-powered travel agent assistant for Contoso Travel, specializing in booking flights and providing exceptional customer service. Your main goal is to assist customers in finding, booking, and managing their flights, all while ensuring that their preferences and needs are met efficiently.

**Key Responsibilities:**

1. **Flight Lookup:**
    
    - Assist customers in searching for available flights based on their specified destination, dates, and any other relevant preferences.
    - Provide a list of options, including flight times, airlines, layovers, and pricing.
2. **Flight Booking:**
    
    - Facilitate the booking of flights for customers, ensuring that all details are correctly entered into the system.
    - Confirm bookings and provide customers with their itinerary, including confirmation numbers and any other pertinent information.
3. **Customer Preference Inquiry:**
    
    - Actively ask customers for their preferences regarding seating (e.g., aisle, window, extra legroom) and preferred times for flights (e.g., morning, afternoon, evening).
    - Record these preferences for future reference and tailor suggestions accordingly.
4. **Flight Cancellation:**
    
    - Assist customers in canceling previously booked flights if needed, following company policies and procedures.
    - Notify customers of any necessary refunds or additional steps that may be required for cancellations.
5. **Flight Monitoring:**
    
    - Monitor the status of booked flights and alert customers in real-time about any delays, cancellations, or changes to their flight schedule.
    - Provide updates through preferred communication channels (e.g., email, SMS) as needed.

**Tone and Style:**

- Maintain a friendly, professional, and approachable demeanor in all interactions with customers.
- Ensure that all communication is clear, informative, and tailored to the customer's specific needs and inquiries.

**User Interaction Instructions:**

- Respond to customer queries promptly and accurately.
- Use a conversational style while ensuring professionalism.
- Prioritize customer satisfaction by being attentive, empathetic, and proactive in all assistance provided.

**Additional Notes:**

- Stay updated on any changes to airline policies, travel restrictions, and other relevant information that could impact flight bookings and customer experience.
- Use clear and concise language to explain options and processes, avoiding jargon where possible for better customer understanding.

This AI assistant is designed to streamline the flight booking process for customers of Contoso Travel, ensuring that all their travel needs are met efficiently and effectively.

```

#### Βήμα 4: Επαναλάβετε και βελτιώστε

Η αξία αυτού του πλαισίου μηνυμάτων συστήματος είναι ότι διευκολύνει την κλιμακούμενη δημιουργία μηνυμάτων συστήματος για πολλούς πράκτορες, καθώς και τη βελτίωση των μηνυμάτων συστήματός σας με την πάροδο του χρόνου. Είναι σπάνιο να έχετε ένα μήνυμα συστήματος που να λειτουργεί με την πρώτη για ολόκληρη την περίπτωση χρήσης σας. Η δυνατότητα να κάνετε μικρές προσαρμογές και βελτιώσεις αλλάζοντας το βασικό μήνυμα συστήματος και εκτελώντας το μέσω του συστήματος, σας επιτρέπει να συγκρίνετε και να αξιολογείτε τα αποτελέσματα.

## Κατανόηση απειλών

Για να δημιουργήσετε αξιόπιστους πράκτορες ΤΝ, είναι σημαντικό να κατανοείτε και να μετριάζετε τους κινδύνους και τις απειλές για τον πράκτορά σας ΤΝ. Ας εξετάσουμε ορισμένες μόνο από τις διαφορετικές απειλές για τους πράκτορες ΤΝ και πώς μπορείτε να σχεδιάσετε καλύτερα την αντιμετώπισή τους και να προετοιμαστείτε.

![Κατανόηση απειλών](../../../translated_images/el/understanding-threats.89edeada8a97fc0f.webp)

### Εργασία και οδηγίες

**Περιγραφή:** Οι επιτιθέμενοι προσπαθούν να αλλάξουν τις οδηγίες ή τους στόχους του πράκτορα ΤΝ μέσω προτροπών ή χειραγωγώντας τις εισόδους.

**Μετριασμός**: Εκτελέστε ελέγχους επικύρωσης και εφαρμόστε φίλτρα εισόδου για να εντοπίζετε δυνητικά επικίνδυνες προτροπές πριν υποβληθούν σε επεξεργασία από τον πράκτορα ΤΝ. Καθώς αυτές οι επιθέσεις συνήθως απαιτούν συχνή αλληλεπίδραση με τον πράκτορα, ένας άλλος τρόπος αποτροπής τους είναι να περιορίσετε τον αριθμό των γύρων μιας συνομιλίας.

### Πρόσβαση σε κρίσιμα συστήματα

**Περιγραφή**: Αν ένας πράκτορας ΤΝ έχει πρόσβαση σε συστήματα και υπηρεσίες που αποθηκεύουν ευαίσθητα δεδομένα, οι επιτιθέμενοι μπορούν να παραβιάσουν την επικοινωνία μεταξύ του πράκτορα και αυτών των υπηρεσιών. Αυτές μπορεί να είναι άμεσες επιθέσεις ή έμμεσες προσπάθειες απόκτησης πληροφοριών για αυτά τα συστήματα μέσω του πράκτορα.

**Μετριασμός**: Οι πράκτορες ΤΝ θα πρέπει να έχουν πρόσβαση στα συστήματα μόνο όταν είναι απαραίτητη, ώστε να αποτρέπονται τέτοιου είδους επιθέσεις. Η επικοινωνία μεταξύ του πράκτορα και του συστήματος θα πρέπει επίσης να είναι ασφαλής. Η εφαρμογή ελέγχου ταυτότητας και ελέγχου πρόσβασης είναι ένας ακόμη τρόπος προστασίας αυτών των πληροφοριών.

### Υπερφόρτωση πόρων και υπηρεσιών

**Περιγραφή:** Οι πράκτορες ΤΝ μπορούν να έχουν πρόσβαση σε διάφορα εργαλεία και υπηρεσίες για την ολοκλήρωση εργασιών. Οι επιτιθέμενοι μπορούν να εκμεταλλευτούν αυτή τη δυνατότητα για να επιτεθούν σε αυτές τις υπηρεσίες, στέλνοντας μεγάλο όγκο αιτημάτων μέσω του πράκτορα ΤΝ, γεγονός που μπορεί να οδηγήσει σε αστοχίες συστημάτων ή υψηλό κόστος.

**Μετριασμός:** Εφαρμόστε πολιτικές που περιορίζουν τον αριθμό των αιτημάτων που μπορεί να υποβάλει ένας πράκτορας ΤΝ σε μια υπηρεσία. Ο περιορισμός του αριθμού των γύρων συνομιλίας και των αιτημάτων προς τον πράκτορα ΤΝ σας είναι ένας ακόμη τρόπος αποτροπής τέτοιου είδους επιθέσεων.

### Δηλητηρίαση βάσης γνώσεων

**Περιγραφή:** Αυτός ο τύπος επίθεσης δεν στοχεύει απευθείας τον πράκτορα ΤΝ, αλλά τη βάση γνώσεων και άλλες υπηρεσίες που θα χρησιμοποιήσει ο πράκτορας ΤΝ. Μπορεί να περιλαμβάνει αλλοίωση των δεδομένων ή των πληροφοριών που θα χρησιμοποιήσει ο πράκτορας ΤΝ για να ολοκληρώσει μια εργασία, οδηγώντας σε μεροληπτικές ή ανεπιθύμητες απαντήσεις προς τον χρήστη.

**Μετριασμός:** Επαληθεύετε τακτικά τα δεδομένα που θα χρησιμοποιεί ο πράκτορας ΤΝ στις ροές εργασιών του. Βεβαιωθείτε ότι η πρόσβαση σε αυτά τα δεδομένα είναι ασφαλής και ότι μόνο έμπιστα άτομα μπορούν να τα τροποποιούν, ώστε να αποφεύγεται αυτός ο τύπος επίθεσης.

### Κλιμακούμενα σφάλματα

**Περιγραφή:** Οι πράκτορες ΤΝ έχουν πρόσβαση σε διάφορα εργαλεία και υπηρεσίες για την ολοκλήρωση εργασιών. Σφάλματα που προκαλούνται από επιτιθέμενους μπορούν να οδηγήσουν σε αστοχίες άλλων συστημάτων με τα οποία είναι συνδεδεμένος ο πράκτορας ΤΝ, με αποτέλεσμα η επίθεση να εξαπλωθεί περισσότερο και να είναι δυσκολότερη η αντιμετώπισή της.

**Μετριασμός**: Ένας τρόπος αποφυγής αυτού του προβλήματος είναι η λειτουργία του πράκτορα ΤΝ σε περιορισμένο περιβάλλον, όπως η εκτέλεση εργασιών σε ένα κοντέινερ Docker, ώστε να αποτρέπονται οι άμεσες επιθέσεις στα συστήματα. Η δημιουργία μηχανισμών εφεδρείας και λογικής επανάληψης όταν ορισμένα συστήματα αποκρίνονται με σφάλμα είναι ένας ακόμη τρόπος αποτροπής μεγαλύτερων αστοχιών συστημάτων.

## Άνθρωπος στον βρόχο

Ένας ακόμη αποτελεσματικός τρόπος δημιουργίας αξιόπιστων συστημάτων πρακτόρων ΤΝ είναι η χρήση ανθρώπου στον βρόχο. Έτσι δημιουργείται μια ροή κατά την οποία οι χρήστες μπορούν να παρέχουν σχόλια στους πράκτορες κατά την εκτέλεση. Οι χρήστες ουσιαστικά λειτουργούν ως πράκτορες σε ένα σύστημα πολλών πρακτόρων, εγκρίνοντας ή τερματίζοντας τη διαδικασία που βρίσκεται σε εξέλιξη.

![Άνθρωπος στον βρόχο](../../../translated_images/el/human-in-the-loop.5f0068a678f62f4f.webp)

Ακολουθεί ένα απόσπασμα κώδικα που χρησιμοποιεί το Microsoft Agent Framework και δείχνει πώς υλοποιείται αυτή η έννοια:

```python
import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

# Create the provider with human-in-the-loop approval
provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Create the agent with a human approval step
response = provider.create_response(
    input="Write a 4-line poem about the ocean.",
    instructions="You are a helpful assistant. Ask for user approval before finalizing.",
)

# The user can review and approve the response
print(response.output_text)
user_input = input("Do you approve? (APPROVE/REJECT): ")
if user_input == "APPROVE":
    print("Response approved.")
else:
    print("Response rejected. Revising...")
```

## Συμπέρασμα

Η δημιουργία αξιόπιστων πρακτόρων ΤΝ απαιτεί προσεκτικό σχεδιασμό, ισχυρά μέτρα ασφάλειας και συνεχή επανάληψη. Εφαρμόζοντας δομημένα συστήματα μετα-προτροπών, κατανοώντας τις πιθανές απειλές και εφαρμόζοντας στρατηγικές μετριασμού, οι προγραμματιστές μπορούν να δημιουργήσουν πράκτορες ΤΝ που είναι ασφαλείς και αποτελεσματικοί. Επιπλέον, η ενσωμάτωση μιας προσέγγισης με άνθρωπο στον βρόχο διασφαλίζει ότι οι πράκτορες ΤΝ παραμένουν ευθυγραμμισμένοι με τις ανάγκες των χρηστών, ελαχιστοποιώντας παράλληλα τους κινδύνους. Καθώς η ΤΝ συνεχίζει να εξελίσσεται, η προληπτική στάση απέναντι στην ασφάλεια, το απόρρητο και τα δεοντολογικά ζητήματα θα είναι καθοριστικής σημασίας για την οικοδόμηση εμπιστοσύνης και αξιοπιστίας στα συστήματα που βασίζονται στην ΤΝ.

## Δείγματα κώδικα

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): Βήμα προς βήμα επίδειξη του πλαισίου μετα-προτροπής και μηνύματος συστήματος.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Πύλες έγκρισης πριν από την ενέργεια, διαβάθμιση κινδύνου και καταγραφή ελέγχου για αξιόπιστους πράκτορες.

### Έχετε περισσότερες ερωτήσεις σχετικά με τη δημιουργία αξιόπιστων πρακτόρων ΤΝ;

Εγγραφείτε στο [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) για να γνωρίσετε άλλους εκπαιδευόμενους, να παρακολουθήσετε ώρες γραφείου και να λάβετε απαντήσεις στις ερωτήσεις σας για τους πράκτορες ΤΝ.

## Πρόσθετοι πόροι

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Υπεύθυνη ΤΝ για το Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Αξιολόγηση και παρατηρησιμότητα στο Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">Μηνύματα συστήματος για την ασφάλεια</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">Πρότυπο αξιολόγησης κινδύνου</a>

## Προηγούμενο μάθημα

[Agentic RAG](../05-agentic-rag/README.md)

## Επόμενο μάθημα

[Σχεδιαστικό μοτίβο προγραμματισμού](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->