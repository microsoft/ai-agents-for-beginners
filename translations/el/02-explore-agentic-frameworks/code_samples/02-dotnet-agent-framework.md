# 🔍 Εξερευνώντας το Microsoft Agent Framework - Βασικός agent (.NET)

## 📋 Μαθησιακοί στόχοι

Αυτό το παράδειγμα εξερευνά τις θεμελιώδεις έννοιες του Microsoft Agent Framework μέσω μιας βασικής υλοποίησης agent σε .NET. Θα μάθετε βασικά μοτίβα agentic και θα κατανοήσετε πώς λειτουργούν οι ευφυείς agents στο παρασκήνιο, χρησιμοποιώντας C# και το οικοσύστημα .NET.

### Τι θα ανακαλύψετε

- 🏗️ **Αρχιτεκτονική agent**: Κατανόηση της βασικής δομής των AI agents σε .NET
- 🛠️ **Ενσωμάτωση εργαλείων**: Πώς οι agents χρησιμοποιούν εξωτερικές συναρτήσεις για να επεκτείνουν τις δυνατότητές τους  
- 💬 **Ροή συνομιλίας**: Διαχείριση συνομιλιών πολλαπλών γύρων και περιβάλλοντος με διαχείριση συνεδριών
- 🔧 **Μοτίβα ρύθμισης παραμέτρων**: Βέλτιστες πρακτικές για τη ρύθμιση και διαχείριση agent σε .NET

## 🎯 Βασικές έννοιες που καλύπτονται

### Αρχές agentic framework

- **Αυτονομία**: Πώς οι agents λαμβάνουν ανεξάρτητες αποφάσεις χρησιμοποιώντας αφαιρέσεις AI του .NET
- **Αντιδραστικότητα**: Ανταπόκριση σε αλλαγές του περιβάλλοντος και εισόδους χρηστών
- **Προδραστικότητα**: Ανάληψη πρωτοβουλίας με βάση στόχους και περιβάλλον
- **Κοινωνική ικανότητα**: Αλληλεπίδραση μέσω φυσικής γλώσσας με συνεδρίες agent

### Τεχνικά στοιχεία

- **AIAgent**: Βασική ενορχήστρωση agent και διαχείριση συνομιλιών (.NET)
- **Συναρτήσεις εργαλείων**: Επέκταση των δυνατοτήτων του agent με μεθόδους και χαρακτηριστικά C#
- **Ενσωμάτωση Microsoft Foundry**: Αξιοποίηση γλωσσικών μοντέλων μέσω του Responses API του Microsoft Foundry
- **Ασφαλής ρύθμιση παραμέτρων**: Διαχείριση τελικών σημείων βάσει περιβάλλοντος

## 🔧 Τεχνολογική στοίβα

### Βασικές τεχνολογίες

- Microsoft Agent Framework (.NET)
- Ενσωμάτωση Microsoft Foundry (Responses API)
- Μοτίβα προγράμματος-πελάτη Azure.AI.Projects
- Ρύθμιση παραμέτρων βάσει του περιβάλλοντος διεργασίας

### Δυνατότητες agent

- Κατανόηση και παραγωγή φυσικής γλώσσας
- Κλήση συναρτήσεων και χρήση εργαλείων με χαρακτηριστικά C#
- Απαντήσεις με επίγνωση του περιβάλλοντος μέσω συνεδριών συνομιλίας
- Επεκτάσιμη αρχιτεκτονική με μοτίβα έγχυσης εξαρτήσεων

## 📚 Σύγκριση framework

Αυτό το παράδειγμα παρουσιάζει την προσέγγιση του Microsoft Agent Framework σε σύγκριση με άλλα agentic frameworks:

| Δυνατότητα | Microsoft Agent Framework | Άλλα frameworks |
|---------|-------------------------|------------------|
| **Ενσωμάτωση** | Εγγενές οικοσύστημα Microsoft | Διαφορετική συμβατότητα |
| **Απλότητα** | Καθαρό, διαισθητικό API | Συχνά σύνθετη ρύθμιση |
| **Επεκτασιμότητα** | Εύκολη ενσωμάτωση εργαλείων | Εξαρτάται από το framework |
| **Έτοιμο για επιχειρησιακή χρήση** | Δημιουργήθηκε για παραγωγική χρήση | Διαφέρει ανά framework |

## 🚀 Ξεκινώντας

Οι agents σε αυτό το δείγμα εκτελούνται εντός της διεργασίας. Καλούν το Responses API του έργου για εξαγωγή συμπερασμάτων από το μοντέλο· δεν είναι καταχωρισμένες εκδόσεις agent στο Foundry. Τα καρφιτσωμένα πακέτα SDK χαρακτηρίζουν ορισμένους τύπους Responses και εργαλείων ως πειραματικούς· τα παραδείγματα επιλέγουν ρητά να ενεργοποιούν αυτούς τους διαγνωστικούς ελέγχους.

### Προαπαιτούμενα

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ή νεότερη έκδοση
- Μια [συνδρομή Azure](https://azure.microsoft.com/free/) με έργο Microsoft Foundry και ανάπτυξη μοντέλου που υποστηρίζει το Responses API
- Το [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) — συνδεθείτε με `az login`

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

### Κώδικας δείγματος

Για να εκτελέσετε το παράδειγμα κώδικα,

```bash
# zsh/bash
chmod +x ./02-dotnet-agent-framework.cs
./02-dotnet-agent-framework.cs
```

Ή χρησιμοποιώντας το dotnet CLI:

```bash
dotnet run ./02-dotnet-agent-framework.cs
```

Δείτε το [`02-dotnet-agent-framework.cs`](../../../../02-explore-agentic-frameworks/code_samples/02-dotnet-agent-framework.cs) για τον πλήρη κώδικα.

## 🎓 Βασικά συμπεράσματα

1. **Αρχιτεκτονική agent**: Το Microsoft Agent Framework παρέχει μια καθαρή προσέγγιση με ασφάλεια τύπων για τη δημιουργία AI agents σε .NET
2. **Ενσωμάτωση εργαλείων**: Οι συναρτήσεις με χαρακτηριστικά `[Description]` γίνονται διαθέσιμα εργαλεία για τον agent
3. **Περιβάλλον συνομιλίας**: Η διαχείριση συνεδριών επιτρέπει συνομιλίες πολλαπλών γύρων με πλήρη επίγνωση του περιβάλλοντος
4. **Διαχείριση ρύθμισης παραμέτρων**: Οι μεταβλητές περιβάλλοντος και ο ασφαλής χειρισμός διαπιστευτηρίων ακολουθούν τις βέλτιστες πρακτικές του .NET
5. **Responses API του Microsoft Foundry**: Ο agent χρησιμοποιεί το Responses API του Microsoft Foundry μέσω του SDK Azure.AI.Projects

## 🔗 Πρόσθετοι πόροι

- [Τεκμηρίωση Microsoft Agent Framework](https://learn.microsoft.com/agent-framework)
- [SDK του Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
- [Microsoft.Extensions.AI](https://learn.microsoft.com/dotnet/ai/microsoft-extensions-ai)
- [Εφαρμογές ενός αρχείου .NET](https://devblogs.microsoft.com/dotnet/announcing-dotnet-run-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->