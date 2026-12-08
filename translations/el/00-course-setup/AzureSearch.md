# Οδηγός ρύθμισης Foundry IQ (Azure AI Search)

Αυτός ο οδηγός ρυθμίζει μια υπηρεσία και ένα ευρετήριο Azure AI Search για τα παραδείγματα απευθείας αναζήτησης του μαθήματος. Η τρέχουσα ονομασία του προϊόντος είναι **Foundry IQ (Azure AI Search)**. Η σύνδεση ενός ευρετηρίου ως διαχειριζόμενου εργαλείου παράγοντα Foundry αποτελεί ξεχωριστή ενσωμάτωση· ανατρέξτε στον [οδηγό εργαλείων Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Προαπαιτούμενα

Πριν ξεκινήσετε, βεβαιωθείτε ότι διαθέτετε τα εξής:

- Μια συνδρομή Azure. Αν δεν έχετε συνδρομή Azure, μπορείτε να δημιουργήσετε έναν δωρεάν λογαριασμό στη [Δωρεάν συνδρομή Azure](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## Βήμα 1: Δημιουργία λογαριασμού Azure Storage

1. Ακολουθήστε αυτές τις οδηγίες, [Δημιουργία λογαριασμού Azure Storage](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal), για να δημιουργήσετε έναν νέο λογαριασμό Azure Storage.
   **ΣΗΜΕΙΩΣΗ**: Βεβαιωθείτε ότι ο τύπος λογαριασμού Storage είναι Standard General Purpose V2.

## Βήμα 2: Δημιουργία υπηρεσίας Foundry IQ (Azure AI Search)

1. Συνδεθείτε στην [πύλη Azure](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. Στο αριστερό τμήμα παραθύρου περιήγησης, κάντε κλικ στην επιλογή **Δημιουργία πόρου**.
3. Στο πλαίσιο αναζήτησης, πληκτρολογήστε "Azure AI Search" και επιλέξτε **Azure AI Search** από τη λίστα αποτελεσμάτων.
4. Κάντε κλικ στο κουμπί **Δημιουργία**.
5. Στην καρτέλα **Βασικά**, δώστε τις ακόλουθες πληροφορίες:
   - **Συνδρομή**: Επιλέξτε τη συνδρομή Azure σας.
   - **Ομάδα πόρων**: Δημιουργήστε μια νέα ομάδα πόρων ή επιλέξτε μια υπάρχουσα.
   - **Όνομα πόρου**: Εισαγάγετε ένα μοναδικό όνομα για την υπηρεσία αναζήτησης.
   - **Περιοχή**: Επιλέξτε την περιοχή που βρίσκεται πλησιέστερα στους χρήστες σας.
   - **Επίπεδο τιμολόγησης**: Επιλέξτε ένα επίπεδο τιμολόγησης που ανταποκρίνεται στις απαιτήσεις σας. Μπορείτε να ξεκινήσετε με το δωρεάν επίπεδο για δοκιμές.
6. Κάντε κλικ στην επιλογή **Έλεγχος + δημιουργία**.
7. Ελέγξτε τις ρυθμίσεις και κάντε κλικ στην επιλογή **Δημιουργία** για να δημιουργήσετε την υπηρεσία αναζήτησης.

## Βήμα 3: Ξεκινώντας με το Foundry IQ (Azure AI Search)

1. Όταν ολοκληρωθεί η ανάπτυξη, μεταβείτε στην υπηρεσία αναζήτησης στην πύλη Azure.
2. Στο τμήμα παραθύρου επισκόπησης της υπηρεσίας αναζήτησης, αντιγράψτε τη διεύθυνση URL. Θα πρέπει να έχει την εξής μορφή: `https://<service-name>.search.windows.net`.
3. **(Συνιστάται)** Ενεργοποιήστε την πρόσβαση χωρίς κλειδί με το Microsoft Entra ID (RBAC), όπως φαίνεται στο Βήμα 4 παρακάτω — δεν χρειάζεται κλειδί. Τα δείγματα σε αυτόν τον οδηγό δημιουργούν/ενημερώνουν ευρετήρια και αποστέλλουν έγγραφα, ενέργειες για τις οποίες απαιτούνται οι ρόλοι **Search Service Contributor** και **Search Index Data Contributor** (ή, για έλεγχο ταυτότητας βάσει κλειδιού, το **κύριο κλειδί διαχειριστή** — όχι το κλειδί ερωτημάτων). Μόνο αν δεν μπορείτε να χρησιμοποιήσετε RBAC, ανοίξτε το τμήμα παραθύρου **Ρυθμίσεις > Κλειδιά** και αντιγράψτε το **κύριο κλειδί διαχειριστή**.
4. Ακολουθήστε τα βήματα στη σελίδα [Οδηγός γρήγορης εκκίνησης](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) για να δημιουργήσετε ένα ευρετήριο, να αποστείλετε δεδομένα και να εκτελέσετε αναζήτηση.

## Βήμα 4: Χρήση εργαλείων Azure AI Search

Το Azure AI Search ενσωματώνεται με διάφορα εργαλεία για να βελτιώσει τις δυνατότητες αναζήτησης. Μπορείτε να χρησιμοποιήσετε το Azure CLI, το Python SDK, το .NET SDK και άλλα εργαλεία για σύνθετες ρυθμίσεις και λειτουργίες.

### Χρήση του Azure CLI

1. Εγκαταστήστε το Azure CLI ακολουθώντας τις οδηγίες στην [Εγκατάσταση του Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. Συνδεθείτε στο Azure CLI με την εντολή:

   ```bash
   az login
   ```
3. **(Συνιστάται) Ενεργοποιήστε την πρόσβαση χωρίς κλειδί με το Microsoft Entra ID (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    Με ενεργοποιημένο το RBAC, τα παρακάτω δείγματα Python και .NET πραγματοποιούν έλεγχο ταυτότητας με το `DefaultAzureCredential`, το οποίο χρησιμοποιεί τη συνεδρία `az login` κατά την τοπική ανάπτυξη — δεν χρειάζεται κλειδί διαχειριστή. Ανατρέξτε στην ενότητα [Σύνδεση στο Azure AI Search με χρήση ρόλων](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Εναλλακτικά) Έλεγχος ταυτότητας βάσει κλειδιού** — μόνο αν δεν μπορείτε να χρησιμοποιήσετε RBAC, αποθηκεύστε και το κλειδί διαχειριστή:

#### Αποθήκευση τόσο του τελικού σημείου όσο και του κλειδιού API της παρουσίας Azure AI Search σε μεταβλητές περιβάλλοντος.

   * **zsh / bash**
     ```bash
     # az search service show has no "endpoint" field; build the URL from the service name.
     export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
     export AZURE_SEARCH_API_KEY=$(az search admin-key show -g <resource-group> --service-name <service-name> --query "primaryKey" -o tsv)
     ```

   * **PowerShell**
     ```powershell
     # az search service show has no "endpoint" field; build the URL from the service name.
     $env:AZURE_SEARCH_SERVICE_ENDPOINT = "https://<service-name>.search.windows.net"
     $env:AZURE_SEARCH_API_KEY = $(az search admin-key show -g <resource-group> --service-name <service-name> --query "primaryKey" -o tsv)
     ```

### Χρήση του Python SDK

1. Εγκαταστήστε τη βιβλιοθήκη προγράμματος-πελάτη Azure Cognitive Search και το Azure Identity για Python:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. Χρησιμοποιήστε τον ακόλουθο κώδικα Python για να δημιουργήσετε ένα ευρετήριο και να αποστείλετε έγγραφα:

    ```python
    import os
    from azure.identity import DefaultAzureCredential
    from azure.search.documents import SearchClient
    from azure.search.documents.indexes import SearchIndexClient
    from azure.search.documents.indexes.models import SearchIndex, SimpleField, edm

    service_endpoint = os.getenv("AZURE_SEARCH_SERVICE_ENDPOINT")
    index_name = "sample-index"

    # Keyless (recommended): uses your `az login` identity via Entra ID RBAC.
    # Requires the "Search Service Contributor" and "Search Index Data Contributor" roles.
    credential = DefaultAzureCredential()
    # Fallback (key-based auth):
    # from azure.core.credentials import AzureKeyCredential
    # credential = AzureKeyCredential(os.getenv("AZURE_SEARCH_API_KEY"))
    index_client = SearchIndexClient(service_endpoint, credential)

    fields = [
        SimpleField(name="id", type=edm.String, key=True),
        SimpleField(name="content", type=edm.String, searchable=True),
    ]

    index = SearchIndex(name=index_name, fields=fields)

    index_client.create_index(index)

    search_client = SearchClient(service_endpoint, index_name, credential)

    documents = [
        {"id": "1", "content": "Hello world"},
        {"id": "2", "content": "Azure Cognitive Search"}
    ]

    search_client.upload_documents(documents)
    ```

### Χρήση του .NET SDK

1. Με το .NET 10 SDK, εκτελέστε την ακόλουθη εντολή για να δημιουργήσετε ένα ευρετήριο και να αποστείλετε έγγραφα:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    Το δείγμα .NET χρησιμοποιεί το `DefaultAzureCredential`, το οποίο μπορεί να χρησιμοποιήσει τη σύνδεσή σας στο Azure CLI από το `az login` κατά την τοπική ανάπτυξη.

2. Ανατρέξτε στο [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) για τα καρφιτσωμένα πακέτα, το σχήμα ευρετηρίου, την αποστολή εγγράφων και τον προαιρετικό έλεγχο ταυτότητας βάσει κλειδιού.

Για περισσότερες λεπτομέρειες, ανατρέξτε στην ακόλουθη τεκμηρίωση:

- [Δημιουργία υπηρεσίας Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Ξεκινώντας με το Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Εργαλείο Foundry IQ (Azure AI Search) για παράγοντες](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Συμπέρασμα

Ρυθμίσατε με επιτυχία το Azure AI Search χρησιμοποιώντας την πύλη Azure και ενσωματωμένα εργαλεία. Τώρα μπορείτε να εξερευνήσετε πιο σύνθετες δυνατότητες και λειτουργίες του Azure AI Search για να βελτιώσετε τις λύσεις αναζήτησής σας.

Για περαιτέρω βοήθεια, επισκεφθείτε την [τεκμηρίωση Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->