# Δημιουργία agent στο Microsoft Foundry

Σε αυτή την άσκηση, δημιουργείτε έναν agent προτροπών σε ένα έργο του Microsoft Foundry και τον δοκιμάζετε με φανταστικές πληροφορίες πτήσεων. Το Foundry αποθηκεύει μια έκδοση του μοντέλου, τις οδηγίες και τα εργαλεία και, στη συνέχεια, εκτελεί τον κύκλο λειτουργίας του agent προτροπών όταν τον καλείτε. Αυτή η άσκηση δεν συνδέεται με πραγματική αεροπορική εταιρεία ούτε κάνει κράτηση πτήσεων.

## Προαπαιτούμενα

- Μια συνδρομή Azure και ένα έργο του Microsoft Foundry με αναπτυγμένο μοντέλο συνομιλίας.
- Ο ρόλος **Foundry User** στο έργο. Ακολουθήστε τις οδηγίες στην ενότητα [Ρύθμιση μαθήματος](../00-course-setup/README.md) για να συνδεθείτε και να επαληθεύσετε την πρόσβαση.
- Μια ανάπτυξη μοντέλου διαθέσιμη στην περιοχή του έργου σας. Οι κλήσεις μοντέλου ενδέχεται να επιφέρουν χρεώσεις.

## Δημιουργία agent προτροπών

1. Ανοίξτε το [Microsoft Foundry](https://ai.azure.com) και επιλέξτε το έργο σας.
2. Στην αρχική σελίδα του έργου, στην ενότητα **Δημιουργία agent**, επιλέξτε **Δημιουργία agent**.
3. Εισαγάγετε ένα μοναδικό όνομα agent, όπως `flight-assistant-demo`.
4. Επιλέξτε ένα αναπτυγμένο μοντέλο.
5. Προσθέστε οδηγίες, όπως:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Επιλέξτε **Δημιουργία** για να ανοίξετε το περιβάλλον δοκιμών του agent. Ελέγξτε και αποθηκεύστε τον ορισμό του agent, αν σας ζητηθεί.

## Δοκιμή συνομιλίας πολλών γύρων

1. Ρωτήστε: `What time does Northstar 204 depart?`
2. Κάντε μια συμπληρωματική ερώτηση: `Which cities does it connect?`
3. Επιβεβαιώστε ότι ο agent απαντά με βάση τις φανταστικές οδηγίες και κατανοεί τη συμπληρωματική ερώτηση στην ίδια συνομιλία.

Ο agent δεν έχει δεδομένα πτήσεων σε πραγματικό χρόνο. Οι απαντήσεις του δείχνουν πώς συμπεριφέρεται ένας agent προτροπών που βασίζεται σε οδηγίες· δεν αποτελούν ταξιδιωτικές πληροφορίες.

## Δοκιμή της προεπισκόπησης του Microsoft Copilot harness

Το Microsoft Copilot harness είναι ένα προαιρετικό περιβάλλον εκτέλεσης για έναν **νέο agent προτροπών**, και όχι ξεχωριστός τύπος agent. Για να το δοκιμάσετε στην πύλη, δημιουργήστε έναν ακόμη agent προτροπών και επιλέξτε **Χρήση του Microsoft Copilot harness** κατά τη δημιουργία. Στην τρέχουσα προεπισκόπηση, δεν μπορείτε να αλλάξετε το περιβάλλον εκτέλεσης ενός υπάρχοντος agent.

Το έργο πρέπει να βρίσκεται σε υποστηριζόμενη περιοχή και να διαθέτει μοντέλο που υποστηρίζει συλλογισμό και κλήση εργαλείων. Από προεπιλογή, η προεπισκόπηση ενεργοποιεί απομονωμένα εργαλεία χώρου εργασίας, με την επιφύλαξη των πολιτικών υπηρεσίας και οργανισμού. Δοκιμάστε με φανταστικά δεδομένα, ελέγξτε τους περιορισμούς της προεπισκόπησης στον [οδηγό του Copilot harness](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness), και μην χρησιμοποιείτε αυτή την προεπισκόπηση για φόρτους εργασίας παραγωγής.

Για τη διαδρομή SDK, δείτε το εκτελέσιμο [παράδειγμα prompt-agent harness](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). Δημιουργεί έναν agent με μοναδικό όνομα, τον καλεί μέσω ενός τελικού σημείου Responses με εμβέλεια agent και διαγράφει τη συνομιλία και τον agent.

## Επιλέξτε hosted agent όταν χρειάζεστε τον δικό σας κώδικα

Ένας hosted agent ακολουθεί διαφορετική διαδρομή ανάπτυξης: παρέχετε τον κώδικα και το πλαίσιο εφαρμογής, και το Foundry εκτελεί την υπηρεσία που προκύπτει. Η ανάπτυξη απαιτεί πρόσθετα δικαιώματα έργου και ρύθμιση υπηρεσίας· ένας ορισμός agent προτροπών ή ένα τοπικό `ResponsesHostServer` από μόνο του δεν αναπτύσσει κώδικα.

Ακολουθήστε τον τρέχοντα [οδηγό γρήγορης εκκίνησης για hosted agent](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) και το [παράδειγμα Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Περιγράφει τα δικαιώματα έργου, τις προϋποθέσεις για μοντέλο και ιχνηλάτηση, την ανάπτυξη, την κλήση και τον καθαρισμό. Για τη διάκριση μεταξύ τοπικών agent πλαισίου και αναπτυγμένων agent, δείτε το [Μάθημα 16](../16-deploying-scalable-agents/README.md).

## Καθαρισμός

Διαγράψτε μόνο τον agent επίδειξης που δημιουργήσατε, αν δεν τον χρειάζεστε πλέον. Διατηρήστε το κοινόχρηστο έργο και την ανάπτυξη μοντέλου, αν χρησιμοποιούνται από άλλα μαθήματα ή εκπαιδευόμενους. Το δείγμα SDK harness καταργεί αυτόματα την έκδοση και τη συνομιλία που δημιούργησε.

## Περαιτέρω ανάγνωση

- [Δημιουργία agent προτροπών](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Agent προτροπών στο Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [Χρήση του Microsoft Copilot harness με agent προτροπών (προεπισκόπηση)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Ανάπτυξη hosted agent](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Έλεγχος πρόσβασης βάσει ρόλων του Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->