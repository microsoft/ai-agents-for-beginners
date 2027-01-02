# Foundry IQ (Azure AI Search) Οδηγός εγκατάστασης

Αυτός ο οδηγός ρυθμίζει μια υπηρεσία και ένα ευρετήριο Azure AI Search για τα παραδείγματα άμεσης αναζήτησης του μαθήματος. Η τρέχουσα ονομασία του προϊόντος είναι **Foundry IQ (Azure AI Search)**. Η σύνδεση ενός ευρετηρίου ως διαχειριζόμενου εργαλείου παράγοντα Foundry είναι ξεχωριστή ενσωμάτωση· δείτε τον [οδηγό εργαλείων του Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Προαπαιτούμενα

Πριν ξεκινήσετε, βεβαιωθείτε ότι διαθέτετε τα εξής:

- Μια συνδρομή Azure. Αν δεν έχετε συνδρομή Azure, μπορείτε να δημιουργήσετε έναν δωρεάν λογαριασμό στη διεύθυνση [Δωρεάν λογαριασμός Azure](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## Βήμα 1: Δημιουργία λογαριασμού Azure Storage

1. Ακολουθήστε αυτή την οδηγία, [Δημιουργία λογαριασμού Azure Storage](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal), για να δημιουργήσετε έναν νέο λογαριασμό Azure Storage.
   **ΣΗΜΕΙΩΣΗ**: Βεβαιωθείτε ότι ο τύπος του λογαριασμού Storage είναι Standard General Purpose V2.

## Βήμα 2: Δημιουργία υπηρεσίας (Azure AI Search) Foundry IQ

1. Συνδεθείτε στην [πύλη Azure](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. Στο αριστερό παράθυρο περιήγησης, κάντε κλικ στην επιλογή **Δημιουργία πόρου**.
3. Στο πλαίσιο αναζήτησης, πληκτρολογήστε «Azure AI Search» και επιλέξτε **Azure AI Search** από τη λίστα αποτελεσμάτων.
4. Κάντε κλικ στο κουμπί **Δημιουργία** .
5. Στην καρτέλα **Βασικά στοιχεία** , συμπληρώστε τις ακόλουθες πληροφορίες:
   - **Συνδρομή**: Επιλέξτε τη συνδρομή σας Azure.
   - **Ομάδα πόρων**: Δημιουργήστε μια νέα ομάδα πόρων ή επιλέξτε μια υπάρχουσα.
   - **Όνομα πόρου**: Εισαγάγετε ένα μοναδικό όνομα για την υπηρεσία αναζήτησης.
   - **Περιοχή**: Επιλέξτε την περιοχή που βρίσκεται πιο κοντά στους χρήστες σας.
   - **Επίπεδο τιμολόγησης**: Επιλέξτε ένα επίπεδο τιμολόγησης που ανταποκρίνεται στις απαιτήσεις σας. Μπορείτε να ξεκινήσετε με το δωρεάν επίπεδο για δοκιμές.
6. Κάντε κλικ στην επιλογή **Έλεγχος + δημιουργία**.
7. Ελέγξτε τις ρυθμίσεις και κάντε κλικ στην επιλογή **Δημιουργία** για να δημιουργήσετε την υπηρεσία αναζήτησης.

## Βήμα 3: Ξεκινήστε με το (Azure AI Search)

1. Όταν ολοκληρωθεί η ανάπτυξη, μεταβείτε στην υπηρεσία αναζήτησης στην πύλη Azure.
2. Στο παράθυρο επισκόπησης της υπηρεσίας αναζήτησης, αντιγράψτε τη διεύθυνση URL. Θα πρέπει να μοιάζει με `https://<service-name>.search.windows.net`.
3. **(Συνιστάται)** Ενεργοποιήστε την πρόσβαση χωρίς κλειδί με το Microsoft Entra ID (RBAC) όπως φαίνεται στο Βήμα 4 παρακάτω — δεν απαιτείται κλειδί. Τα παραδείγματα αυτού του οδηγού δημιουργούν και/ενημερώνουν ευρετήρια και ανεβάζουν έγγραφα, για τα οποία απαιτούνται οι ρόλοι **Search Service Contributor** και **Search Index Data Contributor** ή, για έλεγχο ταυτότητας με κλειδί, οι ρόλοι (ή, για έλεγχο ταυτότητας με κλειδί, το **πρωτεύον κλειδί διαχειριστή** — όχι το κλειδί ερωτήματος). Μόνο αν δεν μπορείτε να χρησιμοποιήσετε RBAC, ανοίξτε το παράθυρο **Ρυθμίσεις > Κλειδιά** και αντιγράψτε το **πρωτεύον κλειδί διαχειριστή**.
4. Ακολουθήστε τα βήματα στη σελίδα του [Οδηγού γρήγορης εκκίνησης](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) για να δημιουργήσετε ένα ευρετήριο, να ανεβάσετε δεδομένα και να εκτελέσετε μια αναζήτηση.

## Βήμα 4: Χρήση εργαλείων Azure AI Search

Το Azure AI Search ενσωματώνεται με διάφορα εργαλεία για να βελτιώσει τις δυνατότητες αναζήτησής σας. Μπορείτε να χρησιμοποιήσετε το Azure CLI, το Python SDK, το .NET SDK και άλλα εργαλεία για σύνθετες ρυθμίσεις και λειτουργίες.

### Χρήση του Azure CLI

1. Εγκαταστήστε το Azure CLI ακολουθώντας τις οδηγίες στη διεύθυνση [Εγκατάσταση του Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. Συνδεθείτε στο Azure CLI χρησιμοποιώντας την εντολή:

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

    Με ενεργοποιημένο το RBAC, τα παραδείγματα SDK για Python και .NET πραγματοποιούν έλεγχο ταυτότητας με `DefaultAzureCredential`, το οποίο χρησιμοποιεί τη `az login` συνεδρία σας κατά την τοπική ανάπτυξη — δεν απαιτείται κλειδί διαχειριστή. Δείτε [Σύνδεση στο Azure AI Search με χρήση ρόλων](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Εναλλακτική λύση) Έλεγχος ταυτότητας με κλειδί** — μόνο αν δεν μπορείτε να χρησιμοποιήσετε RBAC, αποθηκεύστε και το κλειδί διαχειριστή:

#### Αποθηκεύστε το τελικό σημείο και το κλειδί API της παρουσίας Azure AI Search σε μεταβλητές περιβάλλοντος.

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

2. Χρησιμοποιήστε τον ακόλουθο κώδικα Python για να δημιουργήσετε ένα ευρετήριο και να ανεβάσετε έγγραφα:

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

1. Με το .NET 10 SDK, εκτελέστε την ακόλουθη εντολή για να δημιουργήσετε ένα ευρετήριο και να ανεβάσετε έγγραφα:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    Το δείγμα .NET χρησιμοποιεί `DefaultAzureCredential`, το οποίο μπορεί να χρησιμοποιήσει τη σύνδεσή σας στο Azure CLI από `az login` κατά την τοπική ανάπτυξη.

2. Δείτε το [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) για τα κλειδωμένα πακέτα, το σχήμα ευρετηρίου, τη μεταφόρτωση εγγράφων και τον προαιρετικό έλεγχο ταυτότητας με κλειδί.

Για περισσότερες λεπτομέρειες, ανατρέξτε στην ακόλουθη τεκμηρίωση:

- [Δημιουργία υπηρεσίας (Azure AI Search) Foundry IQ](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Ξεκινήστε με το (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Εργαλείο (Azure AI Search) του Foundry IQ για παράγοντες](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Συμπέρασμα

Ρυθμίσατε με επιτυχία το Azure AI Search χρησιμοποιώντας την πύλη Azure και ενσωματώσατε εργαλεία. Τώρα μπορείτε να εξερευνήσετε πιο σύνθετες δυνατότητες του Azure AI Search για να βελτιώσετε τις λύσεις αναζήτησής σας.

Για περαιτέρω βοήθεια, επισκεφθείτε την [τεκμηρίωση του (Azure AI Search) Foundry IQ](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->