# 🌍 Ταξιδιωτικός πράκτορας AI με το Microsoft Agent Framework (.NET)

## 📋 Επισκόπηση σεναρίου

Αυτό το παράδειγμα δείχνει πώς να δημιουργήσετε έναν έξυπνο πράκτορα σχεδιασμού ταξιδιών χρησιμοποιώντας το Microsoft Agent Framework για .NET. Ο πράκτορας μπορεί να δημιουργεί αυτόματα εξατομικευμένα προγράμματα ημερήσιων εκδρομών για τυχαίους προορισμούς σε όλο τον κόσμο.

### Βασικές δυνατότητες:

- 🎲 **Επιλογή τυχαίου προορισμού**: Χρησιμοποιεί ένα προσαρμοσμένο εργαλείο για να επιλέγει μέρη διακοπών
- 🗺️ **Έξυπνος σχεδιασμός ταξιδιού**: Δημιουργεί λεπτομερή προγράμματα ανά ημέρα
- 🔄 **Ροή σε πραγματικό χρόνο**: Υποστηρίζει τόσο άμεσες αποκρίσεις όσο και αποκρίσεις σε ροή
- 🛠️ **Ενσωμάτωση προσαρμοσμένων εργαλείων**: Δείχνει πώς να επεκτείνετε τις δυνατότητες του πράκτορα

## 🔧 Τεχνική αρχιτεκτονική

### Βασικές τεχνολογίες

- **Microsoft Agent Framework**: Η πιο πρόσφατη υλοποίηση .NET για ανάπτυξη πρακτόρων AI
- **Microsoft Foundry (Responses API)**: Χρησιμοποιεί το Microsoft Foundry Responses API για την εξαγωγή συμπερασμάτων από το μοντέλο
- **Azure Identity**: Ασφαλής σύνδεση μέσω του `AzureCliCredential` (`az login`)
- **Ασφαλής ρύθμιση παραμέτρων**: Διαχείριση τελικών σημείων βάσει περιβάλλοντος

### Βασικά στοιχεία

1. **AIAgent**: Ο κύριος ενορχηστρωτής του πράκτορα που διαχειρίζεται τη ροή της συνομιλίας
2. **Προσαρμοσμένα εργαλεία**: Η συνάρτηση `GetRandomDestination()` είναι διαθέσιμη στον πράκτορα
3. **Πελάτης Responses**: Διεπαφή συνομιλίας που βασίζεται στο Microsoft Foundry Responses
4. **Υποστήριξη ροής**: Δυνατότητες δημιουργίας αποκρίσεων σε πραγματικό χρόνο

### Μοτίβο ενσωμάτωσης

```mermaid
graph LR
    A[User Request] --> B[AI Agent]
    B --> C[Microsoft Foundry (Responses API)]
    B --> D[GetRandomDestination Tool]
    C --> E[Travel Itinerary]
    D --> E
```

## 🚀 Ξεκινώντας

Οι πράκτορες αυτού του δείγματος εκτελούνται εντός της διεργασίας. Καλούν το Responses API του έργου για την εξαγωγή συμπερασμάτων από το μοντέλο· δεν είναι καταχωρισμένες εκδόσεις πρακτόρων στο Foundry. Τα καρφιτσωμένα πακέτα SDK χαρακτηρίζουν ορισμένους τύπους Responses και εργαλείων ως πειραματικούς· τα παραδείγματα δηλώνουν ρητά τη συγκατάθεσή τους για αυτές τις διαγνωστικές ενδείξεις.

### Προαπαιτούμενα

- [SDK .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) ή νεότερη έκδοση
- Μια [συνδρομή Azure](https://azure.microsoft.com/free/) με ένα έργο Microsoft Foundry και μια ανάπτυξη μοντέλου που υποστηρίζει το Responses
- Το [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — συνδεθείτε με το `az login`

### Απαιτούμενες μεταβλητές περιβάλλοντος

```bash
# zsh/bash
export AZURE_AI_PROJECT_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>"
export AZURE_AI_MODEL_DEPLOYMENT_NAME="<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

```powershell
# PowerShell
$env:AZURE_AI_PROJECT_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>"
$env:AZURE_AI_MODEL_DEPLOYMENT_NAME = "<deployment>"
# Then sign in so AzureCliCredential can get a token
az login
```

### Δείγμα κώδικα

Για να εκτελέσετε το παράδειγμα κώδικα,

```bash
# zsh/bash
chmod +x ./01-dotnet-agent-framework.cs
./01-dotnet-agent-framework.cs
```

Ή χρησιμοποιώντας το dotnet CLI:

```bash
dotnet run ./01-dotnet-agent-framework.cs
```

Ανατρέξτε στο [`01-dotnet-agent-framework.cs`](../../../../01-intro-to-ai-agents/code_samples/01-dotnet-agent-framework.cs) για τον πλήρη κώδικα.

## 🎓 Βασικά συμπεράσματα

1. **Αρχιτεκτονική πράκτορα**: Το Microsoft Agent Framework παρέχει μια καθαρή, ασφαλή ως προς τους τύπους προσέγγιση για τη δημιουργία πρακτόρων AI σε .NET
2. **Ενσωμάτωση εργαλείων**: Οι συναρτήσεις που έχουν διακοσμηθεί με χαρακτηριστικά `[Description]` γίνονται διαθέσιμα εργαλεία για τον πράκτορα
3. **Διαχείριση ρυθμίσεων**: Οι μεταβλητές περιβάλλοντος και ο ασφαλής χειρισμός διαπιστευτηρίων ακολουθούν τις βέλτιστες πρακτικές του .NET
4. **Microsoft Foundry Responses API**: Ο πράκτορας χρησιμοποιεί το Microsoft Foundry Responses API μέσω του SDK Azure.AI.Projects

## 🔗 Πρόσθετοι πόροι

- [Τεκμηρίωση Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [SDK Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [Εφαρμογές .NET ενός αρχείου](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->