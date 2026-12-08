# Ρύθμιση μαθήματος

## Εισαγωγή

Σε αυτό το μάθημα θα δούμε πώς να εκτελείτε τα παραδείγματα κώδικα του μαθήματος.

## Γνωρίστε άλλους εκπαιδευόμενους και ζητήστε βοήθεια

Πριν ξεκινήσετε την κλωνοποίηση του αποθετηρίου σας, συμμετάσχετε στο [κανάλι Discord AI Agents For Beginners](https://aka.ms/ai-agents/discord) για βοήθεια με τη ρύθμιση, ερωτήσεις σχετικά με το μάθημα ή επικοινωνία με άλλους εκπαιδευόμενους.

## Κλωνοποιήστε ή δημιουργήστε fork αυτού του αποθετηρίου

Για να ξεκινήσετε, κλωνοποιήστε ή δημιουργήστε fork του αποθετηρίου GitHub. Έτσι θα αποκτήσετε τη δική σας έκδοση του εκπαιδευτικού υλικού, ώστε να μπορείτε να εκτελείτε, να δοκιμάζετε και να προσαρμόζετε τον κώδικα!

Μπορείτε να το κάνετε κάνοντας κλικ στον σύνδεσμο για να <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">δημιουργήσετε fork του αποθετηρίου</a>

Θα πρέπει τώρα να έχετε τη δική σας έκδοση fork αυτού του μαθήματος στον ακόλουθο σύνδεσμο:

![Αποθετήριο fork](../../../translated_images/el/forked-repo.33f27ca1901baa6a.webp)

### Ρηχή κλωνοποίηση (συνιστάται για το εργαστήριο / Codespaces)

  >Το πλήρες αποθετήριο μπορεί να είναι μεγάλο (~3 GB) όταν κάνετε λήψη ολόκληρου του ιστορικού και όλων των αρχείων. Αν παρακολουθείτε μόνο το εργαστήριο ή χρειάζεστε μόνο λίγους φακέλους μαθημάτων, μια ρηχή κλωνοποίηση (ή μια επιλεκτική κλωνοποίηση) κατεβάζει πολύ λιγότερα δεδομένα.

#### Γρήγορη ρηχή κλωνοποίηση — ελάχιστο ιστορικό, όλα τα αρχεία

Αντικαταστήστε το `<your-username>` στις παρακάτω εντολές με τη διεύθυνση URL του fork σας (ή τη διεύθυνση URL του αρχικού αποθετηρίου, αν προτιμάτε).

Για να κλωνοποιήσετε μόνο το πιο πρόσφατο ιστορικό commit (μικρή λήψη):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Για να κλωνοποιήσετε ένα συγκεκριμένο branch:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Μερική (επιλεκτική) κλωνοποίηση — ελάχιστα blobs και μόνο επιλεγμένοι φάκελοι

Αυτό χρησιμοποιεί μερική κλωνοποίηση και sparse-checkout (απαιτεί Git 2.25+ και συνιστάται σύγχρονη έκδοση Git με υποστήριξη μερικής κλωνοποίησης):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Μεταβείτε στον φάκελο του αποθετηρίου:

```bash
cd ai-agents-for-beginners
```

Στη συνέχεια, καθορίστε τους φακέλους που θέλετε (το παρακάτω παράδειγμα δείχνει δύο φακέλους):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Μετά την κλωνοποίηση και την επαλήθευση των αρχείων, αν χρειάζεστε μόνο τα αρχεία και θέλετε να ελευθερώσετε χώρο (χωρίς ιστορικό git), διαγράψτε τα μεταδεδομένα του αποθετηρίου (💀μη αναστρέψιμο — θα χάσετε όλες τις λειτουργίες Git):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Χρήση GitHub Codespaces (συνιστάται για να αποφύγετε μεγάλες τοπικές λήψεις)

- Δημιουργήστε ένα νέο Codespace για αυτό το αποθετήριο μέσω του [περιβάλλοντος χρήστη του GitHub](https://github.com/codespaces).  

- Στο τερματικό του νέου codespace, εκτελέστε μία από τις παραπάνω εντολές ρηχής/επιλεκτικής κλωνοποίησης για να μεταφέρετε μόνο τους φακέλους μαθημάτων που χρειάζεστε στον χώρο εργασίας του Codespace.
- Προαιρετικά: μετά την κλωνοποίηση στο Codespaces, αφαιρέστε το .git για να ανακτήσετε επιπλέον χώρο (δείτε τις παραπάνω εντολές αφαίρεσης).
- Σημείωση: Αν προτιμάτε να ανοίξετε το αποθετήριο απευθείας στο Codespaces (χωρίς επιπλέον κλωνοποίηση), έχετε υπόψη ότι το Codespaces θα δημιουργήσει το περιβάλλον devcontainer και ενδέχεται να δεσμεύσει περισσότερους πόρους από όσους χρειάζεστε.

#### Συμβουλές

- Αντικαθιστάτε πάντα τη διεύθυνση URL κλωνοποίησης με εκείνη του fork σας αν θέλετε να επεξεργαστείτε αρχεία/να κάνετε commit.
- Αν χρειαστείτε αργότερα περισσότερο ιστορικό ή αρχεία, μπορείτε να τα ανακτήσετε ή να προσαρμόσετε το sparse-checkout ώστε να περιλαμβάνει επιπλέον φακέλους.

## Εκτέλεση του κώδικα

Αυτό το μάθημα προσφέρει μια σειρά από Jupyter Notebooks που μπορείτε να εκτελέσετε για να αποκτήσετε πρακτική εμπειρία στη δημιουργία AI Agents.

Τα notebooks του Foundry χρησιμοποιούν το **Microsoft Agent Framework (MAF)**. `FoundryChatClient` στέλνει αιτήματα στο **Responses API του έργου σας στο Foundry**. Ο agent και τα εργαλεία Python του εκτελούνται στον πυρήνα· η κλήση του `as_agent()` δεν δημοσιεύει φιλοξενούμενο agent.

Οι παρακάτω οδηγίες ισχύουν για τα notebooks `*-python-agent-framework.ipynb` Άλλα παραδείγματα Python, συμπεριλαμβανομένων των ξεχωριστών notebooks Azure OpenAI και τοπικών μοντέλων, έχουν δικές τους προϋποθέσεις.

## Απαιτήσεις

- Python 3.12+
  - **ΣΗΜΕΙΩΣΗ**: Αν δεν έχετε εγκαταστήσει την Python3.12, φροντίστε να την εγκαταστήσετε. Στη συνέχεια, δημιουργήστε το venv σας με την python3.12, ώστε να εγκατασταθούν οι σωστές εκδόσεις από το αρχείο requirements.txt.
  
    >Παράδειγμα

    Δημιουργήστε τον κατάλογο Python venv:

    ```bash
    python -m venv venv
    ```

    Στη συνέχεια, ενεργοποιήστε το περιβάλλον venv για:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: Για τα παραδείγματα κώδικα που χρησιμοποιούν .NET, φροντίστε να εγκαταστήσετε το [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ή νεότερο. Στη συνέχεια, ελέγξτε την εγκατεστημένη έκδοση του .NET SDK:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Απαιτείται για έλεγχο ταυτότητας. Εγκαταστήστε το από το [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Συνδρομή Azure** — Για πρόσβαση στο Microsoft Foundry και στο Microsoft Foundry Agent Service.
- **Έργο Microsoft Foundry** — Ένα έργο με ανεπτυγμένο μοντέλο (π.χ., `gpt-5-mini`). Δείτε το [Βήμα 1](#step-1-create-a-microsoft-foundry-project) παρακάτω.

Έχουμε συμπεριλάβει ένα αρχείο `requirements.txt` στη ρίζα αυτού του αποθετηρίου που περιέχει όλα τα πακέτα Python που απαιτούνται για την εκτέλεση των παραδειγμάτων κώδικα.

Μπορείτε να τα εγκαταστήσετε εκτελώντας την παρακάτω εντολή στο τερματικό σας, στη ρίζα του αποθετηρίου:

```bash
pip install -r requirements.txt
```

Συνιστούμε να δημιουργήσετε ένα εικονικό περιβάλλον Python για να αποφύγετε συγκρούσεις και προβλήματα.

## Ρύθμιση του VSCode

Βεβαιωθείτε ότι χρησιμοποιείτε τη σωστή έκδοση της Python στο VSCode.

![εικόνα](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Ρύθμιση του Microsoft Foundry και του Microsoft Foundry Agent Service

### Βήμα 1: Δημιουργήστε ένα έργο Microsoft Foundry

Χρειάζεστε ένα **έργο** Microsoft Foundry με ανεπτυγμένο μοντέλο για να εκτελέσετε τα notebooks. Αν έχετε ήδη πρόσβαση σε ένα, προχωρήστε στο Βήμα 2. Διαφορετικά, δημιουργήστε το έργο στο τρέχον περιβάλλον του Microsoft Foundry· δεν απαιτείται hub.

1. Μεταβείτε στο [ai.azure.com](https://ai.azure.com) και συνδεθείτε με τον λογαριασμό σας Azure.
2. Επιλέξτε **Create project** και ακολουθήστε τις οδηγίες για να δημιουργήσετε το έργο σας.
3. Στο έργο, μεταβείτε στα **Build** → **Models**, επιλέξτε ένα υποστηριζόμενο μοντέλο και αναπτύξτε το.

### Βήμα 2: Βρείτε το endpoint του έργου και το όνομα ανάπτυξης του μοντέλου

Από το έργο σας στην πύλη Microsoft Foundry:

- **Endpoint έργου** — Μεταβείτε στη σελίδα **Overview** και αντιγράψτε τη διεύθυνση URL του endpoint.

![Συμβολοσειρά σύνδεσης έργου](../../../translated_images/el/project-endpoint.8cf04c9975bbfbf1.webp)

- **Όνομα ανάπτυξης μοντέλου** — Μεταβείτε στα **Build** → **Models**, επιλέξτε το ανεπτυγμένο μοντέλο σας και σημειώστε το όνομα ανάπτυξής του.

### Βήμα 3: Συνδεθείτε στο Azure με `az login`

Εκτελέστε το `az login` σε ένα τερματικό **στο μηχάνημα ή στο Codespace που εκτελεί τον πυρήνα Jupyter**. Επιλέξτε τη συνδρομή που περιέχει το έργο από το Βήμα 1.

#### Προσωπικοί λογαριασμοί Microsoft

Ένας προσωπικός λογαριασμός Microsoft (όπως `@hotmail.com` ή `@outlook.com`) με δωρεάν συνδρομή Azure ή συνδρομή χρέωσης βάσει χρήσης μπορεί να χρησιμοποιήσει αυτά τα notebooks. **Δεν** χρειάζεστε εταιρικό ή σχολικό λογαριασμό ή νέο tenant. Η συνδρομή σας είναι ήδη συσχετισμένη με έναν tenant Microsoft Entra, που συχνά ονομάζεται **Default Directory**. Εξακολουθείτε να χρειάζεστε διαθέσιμη ανάπτυξη μοντέλου και όριο χρήσης· οι κλήσεις μοντέλου ενδέχεται να επιφέρουν χρεώσεις.

Στην πύλη Azure, μεταβείτε στον κατάλογο που περιέχει τη συνδρομή σας και αντιγράψτε το **Microsoft Entra ID → Overview → Tenant ID**. Αν στο CLI έχει ήδη επιλεγεί η σωστή συνδρομή, το `az account show --query tenantId -o tsv` δίνει το ίδιο αναγνωριστικό. Αντικαταστήστε τα παρακάτω σύμβολα κράτησης θέσης (συμπεριλαμβανομένων των γωνιακών αγκυλών):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Γιατί `az login`?** Αυτά τα notebooks χρησιμοποιούν το `AzureCliCredential` ώστε να χρησιμοποιούν την ταυτότητα CLI που επιλέξατε και όχι άλλον λογαριασμό που έχει αποθηκεύσει προσωρινά ο επεξεργαστής σας. Δεν απαιτείται κλειδί API μοντέλου. Κανονικά **δεν** περνάτε το `--scope`: το SDK ζητά ένα token για την υπηρεσία. Αν το CLI σας ζητήσει ρητά να συνδεθείτε ξανά για το audience του Foundry, χρησιμοποιήστε το `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Διατηρήστε το πρόθεμα `https://` ως έχει.

#### Παραχωρήστε στον εκπαιδευόμενο πρόσβαση στο έργο

Για να εκτελέσετε αυτά τα notebooks με μια υπάρχουσα ανάπτυξη, χρησιμοποιήστε τον ρόλο **Foundry User** (πρώην **Azure AI User**) στο **έργο Foundry**, ή ισοδύναμα δικαιώματα επιπέδου δεδομένων που κληρονομούνται από τον γονικό πόρο του. Αυτός ο ρόλος υποστηρίζει την εξαγωγή συμπερασμάτων στο έργο και τη δημιουργία agents. Το δικαίωμα προβολής ή διαχείρισης του πόρου Azure δεν παρέχει από μόνο του πρόσβαση στο επίπεδο δεδομένων. Η δημιουργία έργου και η ανάπτυξη μοντέλου στο Βήμα 1 είναι ξεχωριστές διαχειριστικές εργασίες.

Στο **Access control (IAM)**, του έργου, ελέγξτε την πρόσβαση του εκπαιδευόμενου πριν προσθέσετε έναν ρόλο. Αν χρειάζεται, ζητήστε από κάποιον με δικαίωμα ανάθεσης ρόλων σε αυτό το πεδίο (για παράδειγμα, έναν **Owner** εκεί) να εκτελέσει την ακόλουθη εντολή. Χρησιμοποιήστε το **αναγνωριστικό αντικειμένου χρήστη του εκπαιδευόμενου στον tenant του έργου**, όχι το email, το αναγνωριστικό tenant ή το αναγνωριστικό συνδρομής του. Ο εκπαιδευόμενος μπορεί να το λάβει μετά τη σύνδεση με `az ad signed-in-user show --query id -o tsv`. Αντιγράψτε το πλήρες Azure **αναγνωριστικό πόρου** (που τελειώνει σε `/accounts/<account>/projects/<project>`) από τις ιδιότητές του στην πύλη· **δεν** είναι το endpoint HTTPS.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Αυτό είναι το σταθερό αναγνωριστικό ρόλου που συνιστάται στο [Microsoft Learn: έλεγχος πρόσβασης βάσει ρόλων για το Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Αφήστε λίγα λεπτά για να τεθεί σε ισχύ μια νέα ανάθεση.

### Βήμα 4: Δημιουργήστε το αρχείο `.env` σας

Αντιγράψτε το αρχείο παραδείγματος:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

Ανοίξτε το `.env` και συμπληρώστε αυτές τις δύο τιμές:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Μεταβλητή | Πού θα τη βρείτε |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Πύλη Foundry → το έργο σας → σελίδα **Overview** του έργου |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Πύλη Foundry → **Build** → **Models** → το όνομα ανάπτυξης του ανεπτυγμένου μοντέλου σας |
| `AZURE_TENANT_ID` (προαιρετικό) | Ορίστε το στο αναγνωριστικό tenant από το Βήμα 3 για να περιορίσετε τα αιτήματα token στον κατάλογο του έργου. Αφήστε το απροσδιόριστο για να χρησιμοποιηθεί ο ενεργός κατάλογος CLI. |

Αυτά αρκούν για τα περισσότερα μαθήματα! Τα notebooks θα κάνουν αυτόματα έλεγχο ταυτότητας μέσω της συνεδρίας `az login` σας.

### Βήμα 5: Εγκαταστήστε τις εξαρτήσεις Python

```bash
pip install -r requirements.txt
```

Εκτελέστε το μέσα στο εικονικό περιβάλλον που δημιουργήσατε νωρίτερα και στη συνέχεια επιλέξτε αυτό το περιβάλλον ως πυρήνα Jupyter του notebook.

### Επαληθεύστε τη ρύθμισή σας

- [ ] Εκτελέστε το `az account show` στο περιβάλλον του πυρήνα. Ελέγξτε το `tenantId` και τη συνδρομή `id` σε σύγκριση με τον κατάλογο και τη συνδρομή που εμφανίζονται για το έργο Foundry στην πύλη Azure.
- [ ] Εκτελέστε το `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. Μια χρονική σήμανση σημαίνει ότι το Entra εξέδωσε token Foundry· το ερώτημα αποφεύγει την εμφάνιση του ίδιου του token. Αυτό **δεν** ελέγχει τα δικαιώματα του έργου.
- [ ] Ανοίξτε τον πόρο Foundry και το έργο αυτής της συνδρομής. Συγκρίνετε το **Overview → Project endpoint** με το `AZURE_AI_PROJECT_ENDPOINT` στο `.env`σας, συμπεριλαμβανομένου του ονόματος κεντρικού υπολογιστή του λογαριασμού και του `/api/projects/<project-name>`. Ελέγξτε το όνομα ανάπτυξης στο ίδιο έργο. Η διεύθυνση URL από μόνη της δεν προσδιορίζει τη συνδρομή ή τον tenant.
- [ ] Μετά από `az login`, `az account set` ή μια επεξεργασία του `.env` , επανεκκινήστε τον πυρήνα Jupyter και εκτελέστε το notebook από το πρώτο κελί. Οι προκαταρκτικοί έλεγχοι επαληθεύουν τη διαμόρφωση και τη λήψη token· η πρώτη εκτέλεση του agent ελέγχει την πρόσβαση στην υπηρεσία. Μην κοινοποιείτε tokens ή πλήρη στοιχεία λογαριασμού χωρίς απόκρυψη ευαίσθητων δεδομένων όταν ζητάτε βοήθεια.

## Προαιρετική ρύθμιση: Foundry IQ (Azure AI Search· Μαθήματα 5 και 16)

Τα Μαθήματα 5 και 16 χρησιμοποιούν από προεπιλογή μια **βάση γνώσεων στη μνήμη** . Το Μάθημα 5 δεν επικοινωνεί ποτέ με υπηρεσία Search. Το Μάθημα 16 μεταβαίνει σε υπάρχον ευρετήριο μόνο όταν έχουν οριστεί **και τα δύο** `AZURE_SEARCH_SERVICE_ENDPOINT` και `AZURE_SEARCH_API_KEY` . Εκτελεί μόνο ερωτήματα στο ευρετήριο, οπότε χρησιμοποιήστε ένα **κλειδί ερωτημάτων**, όχι κλειδί διαχειριστή. Δείτε τις [προϋποθέσεις του Μαθήματος 16](../16-deploying-scalable-agents/README.md#prerequisites) για τα πεδία του ευρετηρίου.

Τα παρακάτω βήματα RBAC ισχύουν για τον ξεχωριστό οδηγό δημιουργίας ευρετηρίου και τον δικό σας κώδικα. Παραλείψτε τα για τα notebooks των μαθημάτων· δεν ενεργοποιούν Search χωρίς κλειδί στο Μάθημα 16.

1. **Ενεργοποιήστε την πρόσβαση βάσει ρόλων** στην υπηρεσία αναζήτησής σας:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Αναθέστε στον εαυτό σας τους απαιτούμενους ρόλους** (δημιουργία/φόρτωση ευρετηρίων και εκτέλεση ερωτημάτων):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Προσθέστε το endpoint** στο αρχείο `.env` σας:

| Μεταβλητή | Πού θα τη βρείτε |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Πύλη Azure → ο πόρος **Azure AI Search** σας → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | Για την προαιρετική ενσωμάτωση του Μαθήματος 16: πύλη Azure → η υπηρεσία αναζήτησής σας → **Settings** → **Keys** → **Manage query keys** |

> **Γιατί χωρίς κλειδί?** Τα κλειδιά διαχειριστή παρέχουν πλήρη πρόσβαση εγγραφής στην υπηρεσία αναζήτησής σας και μπορούν να διαρρεύσουν μέσω αρχείων `.env` . Με το RBAC, χρησιμοποιείται αντί αυτών η ταυτότητα `az login` σας — το ίδιο μοτίβο Entra ID χωρίς κλειδί που χρησιμοποιούν τα notebooks του μαθήματος (μέσω `AzureCliCredential` / `DefaultAzureCredential`). Δείτε το [Σύνδεση στο Azure AI Search με χρήση ρόλων](https://learn.microsoft.com/azure/search/search-security-rbac).

Δείτε τον [οδηγό ρύθμισης Azure AI Search](./AzureSearch.md) για πλήρη παραδείγματα δημιουργίας ευρετηρίου σε Python και .NET.

## Πρόσθετη ρύθμιση για notebooks που καλούν απευθείας το Azure OpenAI

Η παραλλαγή Azure OpenAI στο Μάθημα 2 και το σημειωματάριο system-message στο Μάθημα 6 καλούν απευθείας το **Azure OpenAI**, αντί να περνούν μέσα από ένα έργο Foundry. Ορίστε τις παρακάτω μεταβλητές μόνο για τα δείγματα που τις χρησιμοποιούν· δεν απαιτούνται για το `*-python-agent-framework.ipynb`.

| Μεταβλητή | Πού θα τη βρείτε |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Πύλη Azure → ο πόρος σας **Azure OpenAI** → **Κλειδιά και τελικό σημείο** → Τελικό σημείο (π.χ. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Το όνομα του αναπτυγμένου μοντέλου σας (π.χ. `gpt-5-mini`) που υποστηρίζει το Responses API |
| `AZURE_OPENAI_API_KEY` | Προαιρετικό — μόνο αν χρησιμοποιείτε έλεγχο ταυτότητας βάσει κλειδιού αντί για `az login` / Entra ID |

> Το Responses API χρησιμοποιεί το σταθερό τελικό σημείο `/openai/v1/`, επομένως δεν απαιτείται `api-version`. Συνδεθείτε με το `az login` για να χρησιμοποιήσετε έλεγχο ταυτότητας Entra ID χωρίς κλειδί.

## Εναλλακτικός πάροχος: MiniMax (συμβατό με OpenAI)

Το [MiniMax](https://platform.minimaxi.com/) παρέχει μοντέλα με μεγάλο παράθυρο περιβάλλοντος (έως 204K tokens) μέσω ενός API συμβατού με το OpenAI. Καθώς το `OpenAIChatClient` του Microsoft Agent Framework λειτουργεί με οποιοδήποτε τελικό σημείο συμβατό με OpenAI, μπορείτε να χρησιμοποιήσετε το MiniMax ως άμεση εναλλακτική για τα μαθήματα που χρησιμοποιούν το `OpenAIChatClient`.

Προσθέστε αυτές τις μεταβλητές στο αρχείο `.env`:

| Μεταβλητή | Πού θα τη βρείτε |
|----------|-----------------|
| `MINIMAX_API_KEY` | [Πλατφόρμα MiniMax](https://platform.minimaxi.com/) → Κλειδιά API |
| `MINIMAX_BASE_URL` | Χρησιμοποιήστε το `https://api.minimax.io/v1` (προεπιλεγμένη τιμή) |
| `MINIMAX_MODEL_ID` | Όνομα μοντέλου προς χρήση (π.χ., `MiniMax-M3`) |

**Παραδείγματα μοντέλων**: `MiniMax-M3` (συνιστάται), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (ταχύτερες αποκρίσεις). Τα ονόματα και η διαθεσιμότητα μοντέλων ενδέχεται να αλλάξουν με την πάροδο του χρόνου, ενώ η πρόσβαση σε ένα συγκεκριμένο μοντέλο μπορεί να εξαρτάται από τον λογαριασμό σας.

Τα δείγματα κώδικα που χρησιμοποιούν το `OpenAIChatClient` (π.χ., ροή εργασιών κρατήσεων ξενοδοχείων στο Μάθημα 14) θα εντοπίσουν και θα χρησιμοποιήσουν αυτόματα τη διαμόρφωση MiniMax όταν οριστεί το `MINIMAX_API_KEY`.

## Εναλλακτικός πάροχος: Novita AI (συμβατό με OpenAI)

Το [Novita AI](https://novita.ai/llm-api) παρέχει ένα API συμβατό με το OpenAI για μοντέλα LLM ανοιχτού κώδικα και προηγμένα μοντέλα (DeepSeek, Llama, Qwen και άλλα). Καθώς το `OpenAIChatClient` του Microsoft Agent Framework λειτουργεί με οποιοδήποτε τελικό σημείο συμβατό με OpenAI, μπορείτε να χρησιμοποιήσετε το Novita AI ως άμεση εναλλακτική του Azure OpenAI ή του OpenAI.

Προσθέστε αυτές τις μεταβλητές στο αρχείο `.env`:

| Μεταβλητή | Πού θα τη βρείτε |
|----------|-----------------|
| `NOVITA_API_KEY` | [Πίνακας εργαλείων Novita AI](https://novita.ai/settings/key-management) → Κλειδιά API |
| `NOVITA_BASE_URL` | Χρησιμοποιήστε το `https://api.novita.ai/openai/v1` (προεπιλεγμένη τιμή) |
| `NOVITA_MODEL_ID` | Όνομα μοντέλου προς χρήση (π.χ., `moonshotai/kimi-k3`) |

**Παραδείγματα μοντέλων**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Το Novita AI φιλοξενεί επίσης πολλές άλλες οικογένειες μοντέλων ανοιχτού κώδικα (Llama, Qwen, GLM και άλλα) — ανατρέξτε στη [βιβλιοθήκη μοντέλων Novita AI](https://novita.ai/llm-api) για την τρέχουσα λίστα των διαθέσιμων μοντέλων και των αναγνωριστικών τους.

Τα τρέχοντα δείγματα δεν χρησιμοποιούν αυτόματα τις μεταβλητές `NOVITA_*`. Για να χρησιμοποιήσετε το Novita AI, περάστε ρητά αυτές τις τιμές κατά τη δημιουργία του `OpenAIChatClient` στο δείγμα που εκτελείτε.

## Εναλλακτικός πάροχος: Foundry Local (εκτέλεση μοντέλων στη συσκευή)

Το [Foundry Local](https://foundrylocal.ai) είναι ένα ελαφρύ περιβάλλον εκτέλεσης που λαμβάνει, διαχειρίζεται και διαθέτει γλωσσικά μοντέλα **εξ ολοκλήρου στον δικό σας υπολογιστή** μέσω ενός API συμβατού με OpenAI — χωρίς να απαιτείται cloud.

Επειδή το `OpenAIChatClient` του Microsoft Agent Framework λειτουργεί με οποιοδήποτε τελικό σημείο συμβατό με OpenAI, το Foundry Local αποτελεί μια άμεση τοπική εναλλακτική του Azure OpenAI.

**1. Εγκαταστήστε το Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Κατεβάστε και εκτελέστε ένα μοντέλο** (αυτό εκκινεί επίσης την τοπική υπηρεσία):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Εγκαταστήστε το Python SDK** που χρησιμοποιείται για τη φόρτωση του μοντέλου και την εκκίνηση του τοπικού τελικού σημείου:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Κατευθύνετε το Microsoft Agent Framework στο τοπικό σας μοντέλο:**

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from agent_framework.openai import OpenAIChatCompletionClient

# Downloads (if needed) and loads the model, then starts the local OpenAI-compatible web service.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("phi-4-mini")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()

# Foundry Local serves the Chat Completions API, so use the Chat Completions client.
chat_client = OpenAIChatCompletionClient(
    base_url=manager.urls[0].rstrip("/") + "/v1",   # e.g. http://127.0.0.1:<port>/v1
    api_key="not-required",                          # Foundry Local does not check the key
    model=model.id,
)

agent = chat_client.as_agent(
    name="LocalAgent",
    instructions="You are a helpful assistant running fully on-device.",
)
```

> **Σημείωση:** Το Foundry Local διαθέτει ένα τελικό σημείο **Chat Completions** συμβατό με OpenAI. Χρησιμοποιήστε το για τοπική ανάπτυξη και σενάρια χωρίς σύνδεση. Για το πλήρες σύνολο δυνατοτήτων του **Responses API** (συνομιλίες με διατήρηση κατάστασης κ.λπ.), χρησιμοποιήστε το Azure OpenAI ή ένα έργο Microsoft Foundry.

## Πρόσθετη ρύθμιση για το Μάθημα 8 (ροή εργασιών Bing Grounding)

Το δείγμα ροής εργασιών υπό συνθήκη στο Μάθημα 8 χρησιμοποιεί το **Grounding με Bing Search**. Απαιτεί ξεχωριστό, επί πληρωμή πόρο Bing συνδεδεμένο με το έργο Foundry σας, καθώς και ανάπτυξη μοντέλου που υποστηρίζει το εργαλείο. Ζητήστε από έναν διαχειριστή έργου να διαθέσει και να συνδέσει τον πόρο· οι χρήστες των σημειωματάριων για καθημερινή χρήση χρειάζονται μόνο άδεια χρήσης της υπάρχουσας σύνδεσης έργου. Ανατρέξτε στο [Grounding agents with Bing Search tools](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) για τα τρέχοντα βήματα ρύθμισης.

Ορίστε αυτήν τη μεταβλητή στο `.env` αν σκοπεύετε να εκτελέσετε το δείγμα:

| Μεταβλητή | Πού θα τη βρείτε |
|----------|-----------------|
| `BING_CONNECTION_ID` | Στο έργο Foundry, ανοίξτε τις **Συνδέσεις**, επιλέξτε τη σύνδεση Bing Search και αντιγράψτε το πλήρες αναγνωριστικό σύνδεσης έργου. Δείτε τον [οδηγό ρύθμισης Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Αντιμετώπιση προβλημάτων

### «Ο έλεγχος ταυτότητας απέτυχε έναντι του tenant» ή σφάλματα AADSTS

Ελέγξτε τον κατάλογο του έργου και, στη συνέχεια, εκτελέστε το `az login --tenant "<tenant-id>"` και επιλέξτε ξανά τη συνδρομή του. Αν ορίσετε το `AZURE_TENANT_ID`, πρέπει να αντιστοιχεί. Ολοκληρώστε οποιαδήποτε διαδραστική προτροπή MFA ή συγκατάθεσης. Αν το σφάλμα παραμένει, χρησιμοποιήστε τον συγκεκριμένο κωδικό AADSTS για να το διαγνώσετε· η δημιουργία νέου καταλόγου δεν παρέχει πρόσβαση στο υπάρχον έργο.

### 401 ή 403 PermissionDenied

Ένα **401** συνήθως σημαίνει ότι η υπηρεσία δεν αποδέχτηκε το διακριτικό: ελέγξτε τη σύνδεση, τον tenant, το τελικό σημείο του έργου και το κοινό του διακριτικού στην ενότητα [Επαλήθευση της ρύθμισής σας](#verify-your-setup). Ένα **403** μετά την επιτυχή απόκτηση διακριτικού συνήθως σημαίνει ότι από την ταυτότητα που έχει συνδεθεί λείπει ο ρόλος **Foundry User** στο συγκεκριμένο έργο. Ελέγξτε την ισχύουσα εκχώρηση, το εύρος και τον χρόνο διάδοσης πριν δοκιμάσετε ξανά. Μια επιτυχής απευθείας κλήση μοντέλου Azure OpenAI δεν αποδεικνύει πρόσβαση στο Foundry Agent Service.

### Το τερματικό λειτουργεί, αλλά το σημειωματάριο όχι

Στο VS Code, χρησιμοποιήστε την επιλογή **Select Kernel** για να επιλέξετε το περιβάλλον Python όπου εγκαταστήσατε το `requirements.txt`. Αν δεν είστε βέβαιοι, ελέγξτε το `import sys; print(sys.executable)` στο σημειωματάριο. Ένα τοπικό τερματικό, ένας απομακρυσμένος πυρήνας και το Codespace ενδέχεται να έχουν διαφορετικές συνεδρίες CLI. Συνδεθείτε εκεί όπου εκτελείται ο πυρήνας, ελέγξτε για παλιές μεταβλητές κελύφους που παρακάμπτουν το `.env`, επανεκκινήστε τον πυρήνα και εκτελέστε ξανά από το πρώτο κελί. Ο λογαριασμός Azure του VS Code μπορεί να διαφέρει από το `az account show`· αυτά τα σημειωματάρια χρησιμοποιούν σκόπιμα το τελευταίο.

Αν ένα διαφορετικό δείγμα χρησιμοποιεί το `DefaultAzureCredential`, [η αλυσίδα διαπιστευτηρίων του](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) μπορεί να επιλέξει ένα service principal που έχει ρυθμιστεί στο περιβάλλον, μια διαχειριζόμενη ταυτότητα ή μια προσωρινά αποθηκευμένη ταυτότητα VS Code πριν από το CLI. Ελέγξτε ποια ταυτότητα έχει τον ρόλο έργου. Για μια τοπική άσκηση που βασίζεται στο CLI, χρησιμοποιήστε το `AzureCliCredential` αντί να εκχωρήσετε δικαιώματα σε μια ανεπιθύμητη ταυτότητα.

### Το παράθυρο σύνδεσης αποτυγχάνει στα Windows ή δεν ανοίγει απομακρυσμένα

Για ένα σφάλμα Windows Web Account Manager (WAM), δοκιμάστε τη σύνδεση μέσω προγράμματος περιήγησης: εκτελέστε το `az config set core.enable_broker_on_windows=false` και, στη συνέχεια, το `az login --tenant "<tenant-id>"`. Επαναφέρετε την επιλογή σε `true` για να επαναφέρετε το WAM. Για Codespaces, SSH ή άλλο περιβάλλον χωρίς πρόγραμμα περιήγησης, εκτελέστε το `az login --tenant "<tenant-id>" --use-device-code` **στο απομακρυσμένο τερματικό** και ακολουθήστε τις οδηγίες του. Δείτε τη [διαδραστική σύνδεση στο Azure CLI](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### Σφάλματα επαλήθευσης πιστοποιητικού SSL στο macOS

Αν χρησιμοποιείτε macOS και αντιμετωπίσετε ένα σφάλμα όπως:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Αυτό είναι γνωστό πρόβλημα της Python στο macOS, όπου τα πιστοποιητικά SSL του συστήματος δεν θεωρούνται αυτόματα αξιόπιστα. Δοκιμάστε τις παρακάτω λύσεις με τη σειρά:

**Επιλογή 1: Εκτελέστε το σενάριο Install Certificates της Python (συνιστάται)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Επιλογή 2: Εγκαταστήστε και χρησιμοποιήστε το `truststore`**

```bash
pip install truststore
```

Στη συνέχεια, προσθέστε τα παρακάτω στην αρχή του σημειωματάριου ή του σεναρίου σας, πριν από οποιεσδήποτε κλήσεις δικτύου:

```python
import truststore
truststore.inject_into_ssl()
```

## Κολλήσατε κάπου;

Αν αντιμετωπίζετε προβλήματα κατά την εκτέλεση αυτής της ρύθμισης, επισκεφτείτε την κοινότητα <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord</a> ή <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">δημιουργήστε ένα ζήτημα</a>.

## Επόμενο μάθημα

Τώρα είστε έτοιμοι να εκτελέσετε τον κώδικα αυτού του μαθήματος. Καλή συνέχεια στην εξερεύνηση του κόσμου των πρακτόρων τεχνητής νοημοσύνης!

[Εισαγωγή στους πράκτορες τεχνητής νοημοσύνης και στις περιπτώσεις χρήσης πρακτόρων](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->