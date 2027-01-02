# Foundry IQ (Azure AI Search) មគ្គុទ្ទេសក៍រៀបចំ

មគ្គុទ្ទេសក៍នេះកំណត់រចនាសម្ព័ន្ធសេវាកម្ម និងសន្ទស្សន៍ Azure AI Search សម្រាប់ឧទាហរណ៍ស្វែងរកដោយផ្ទាល់របស់វគ្គសិក្សា។ ឈ្មោះផលិតផលបច្ចុប្បន្នគឺ **Foundry IQ (Azure AI Search)**. ការតភ្ជាប់សន្ទស្សន៍ជាឧបករណ៍គ្រប់គ្រងរបស់ភ្នាក់ងារ Foundry គឺជាការរួមបញ្ចូលដាច់ដោយឡែក សូមមើល [មគ្គុទ្ទេសក៍ឧបករណ៍ Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## តម្រូវការជាមុន

មុនពេលចាប់ផ្តើម សូមប្រាកដថាអ្នកមានដូចខាងក្រោម៖

- ការជាវ Azure។ ប្រសិនបើអ្នកមិនមានការជាវ Azure ទេ អ្នកអាចបង្កើតគណនីឥតគិតថ្លៃនៅ [គណនី Azure ឥតគិតថ្លៃ](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## ជំហានទី ១៖ បង្កើតគណនី Azure Storage

1. អនុវត្តតាមការណែនាំនេះ [បង្កើតគណនី Azure Storage](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal)ដើម្បីបង្កើតគណនី Azure Storage ថ្មី។
   **ចំណាំ**: សូមប្រាកដថាប្រភេទគណនី Storage គឺ Standard General Purpose V2។

## ជំហានទី ២៖ បង្កើត (Azure AI Search) សេវាកម្ម

1. ចូលទៅកាន់ [វិបផតថល Azure](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. ក្នុងផ្ទាំងរុករកនៅខាងឆ្វេង ចុច **បង្កើតធនធាន**.
3. ក្នុងប្រអប់ស្វែងរក វាយ "Azure AI Search" ហើយជ្រើសរើស **Azure AI Search** ពីបញ្ជីលទ្ធផល។
4. ចុចប៊ូតុង **បង្កើត** ។
5. ក្នុងផ្ទាំង **មូលដ្ឋាន** ផ្តល់ព័ត៌មានដូចខាងក្រោម៖
   - **ការជាវ**: ជ្រើសរើសការជាវ Azure របស់អ្នក។
   - **ក្រុមធនធាន**: បង្កើតក្រុមធនធានថ្មី ឬជ្រើសរើសក្រុមដែលមានស្រាប់។
   - **ឈ្មោះធនធាន**: បញ្ចូលឈ្មោះតែមួយគត់សម្រាប់សេវាកម្មស្វែងរករបស់អ្នក។
   - **តំបន់**: ជ្រើសរើសតំបន់ដែលនៅជិតអ្នកប្រើប្រាស់របស់អ្នកបំផុត។
   - **កម្រិតតម្លៃ**: ជ្រើសរើសកម្រិតតម្លៃដែលសមស្របនឹងតម្រូវការរបស់អ្នក។ អ្នកអាចចាប់ផ្តើមជាមួយកម្រិតឥតគិតថ្លៃសម្រាប់ការសាកល្បង។
6. ចុច **ពិនិត្យឡើងវិញ + បង្កើត**.
7. ពិនិត្យការកំណត់ ហើយចុច **បង្កើត** ដើម្បីបង្កើតសេវាកម្មស្វែងរក។

## ជំហានទី ៣៖ ចាប់ផ្តើមប្រើ (Azure AI Search)

1. នៅពេលការដាក់ពង្រាយបានបញ្ចប់ សូមចូលទៅកាន់សេវាកម្មស្វែងរករបស់អ្នកនៅក្នុងវិបផតថល Azure។
2. ក្នុងផ្ទាំងទិដ្ឋភាពទូទៅនៃសេវាកម្មស្វែងរក សូមចម្លង URL។ វាគួរតែមានទម្រង់ដូច `https://<service-name>.search.windows.net`.
3. **(ណែនាំ)** បើកការចូលប្រើដោយមិនប្រើសោ តាមរយៈ Microsoft Entra ID (RBAC) ដូចដែលបានបង្ហាញនៅជំហានទី ៤ ខាងក្រោម — មិនចាំបាច់ប្រើសោទេ។ គំរូក្នុងមគ្គុទ្ទេសក៍នេះបង្កើត/ធ្វើបច្ចុប្បន្នភាពសន្ទស្សន៍ និងផ្ទុកឯកសារឡើង ដែលតម្រូវឱ្យមានតួនាទី **Search Service Contributor** និង **Search Index Data Contributor** ឬ បើប្រើការផ្ទៀងផ្ទាត់តាមសោ តួនាទី (ឬ ក្នុងករណីការផ្ទៀងផ្ទាត់តាមសោ គឺ **សោអ្នកគ្រប់គ្រងចម្បង** — មិនមែនសោសំណួរទេ)។ ប្រសិនបើអ្នកមិនអាចប្រើ RBAC បានទេ សូមបើកផ្ទាំង **ការកំណត់ > សោ** ហើយចម្លង **សោអ្នកគ្រប់គ្រងចម្បង**.
4. អនុវត្តតាមជំហាននៅក្នុង [មគ្គុទ្ទេសក៍ចាប់ផ្តើមរហ័ស](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) ដើម្បីបង្កើតសន្ទស្សន៍ ផ្ទុកទិន្នន័យឡើង និងធ្វើការស្វែងរក។

## ជំហានទី ៤៖ ប្រើឧបករណ៍ Azure AI Search

Azure AI Search អាចរួមបញ្ចូលជាមួយឧបករណ៍ផ្សេងៗ ដើម្បីពង្រឹងសមត្ថភាពស្វែងរករបស់អ្នក។ អ្នកអាចប្រើ Azure CLI, Python SDK, .NET SDK និងឧបករណ៍ផ្សេងទៀតសម្រាប់ការកំណត់រចនាសម្ព័ន្ធ និងប្រតិបត្តិការកម្រិតខ្ពស់។

### ប្រើ Azure CLI

1. ដំឡើង Azure CLI ដោយអនុវត្តតាមការណែនាំនៅ [ដំឡើង Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. ចូល Azure CLI ដោយប្រើពាក្យបញ្ជា៖

   ```bash
   az login
   ```
3. **(ណែនាំ) បើកការចូលប្រើដោយមិនប្រើសោ តាមរយៈ Microsoft Entra ID (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    នៅពេលបើក RBAC ឧទាហរណ៍ Python និង .NET SDK ខាងក្រោមផ្ទៀងផ្ទាត់អត្តសញ្ញាណដោយប្រើ `DefaultAzureCredential`ដែលប្រើ `az login` សម័យរបស់អ្នកក្នុងអំឡុងពេលអភិវឌ្ឍក្នុងតំបន់ — មិនចាំបាច់ប្រើសោអ្នកគ្រប់គ្រងទេ។ សូមមើល [ភ្ជាប់ទៅ Azure AI Search ដោយប្រើតួនាទី](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(ជម្រើសបម្រុង) ការផ្ទៀងផ្ទាត់តាមសោ** — ប្រើតែប្រសិនបើអ្នកមិនអាចប្រើ RBAC បានទេ ដោយរក្សាទុកសោអ្នកគ្រប់គ្រងផងដែរ៖

#### រក្សាទុកទាំងចំណុចបញ្ចប់ និងសោ API របស់សេវាកម្ម Azure AI Search ជាអថេរបរិស្ថាន។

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

### ប្រើ Python SDK

1. ដំឡើងបណ្ណាល័យកម្មវិធីភ្ញៀវ Azure Cognitive Search និង Azure Identity សម្រាប់ Python៖

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. ប្រើកូដ Python ខាងក្រោមដើម្បីបង្កើតសន្ទស្សន៍ និងផ្ទុកឯកសារឡើង៖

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

### ប្រើ .NET SDK

1. ជាមួយ .NET 10 SDK សូមដំណើរការពាក្យបញ្ជាខាងក្រោមដើម្បីបង្កើតសន្ទស្សន៍ និងផ្ទុកឯកសារឡើង៖

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    គំរូ .NET ប្រើ `DefaultAzureCredential`ដែលអាចប្រើការចូល Azure CLI របស់អ្នកពី `az login` ក្នុងអំឡុងពេលអភិវឌ្ឍក្នុងតំបន់។

2. សូមមើល [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) សម្រាប់កញ្ចប់ដែលបានកំណត់ជាក់លាក់ គ្រោងការណ៍សន្ទស្សន៍ ការផ្ទុកឯកសារឡើង និងការផ្ទៀងផ្ទាត់តាមសោជាជម្រើស។

សម្រាប់ព័ត៌មានលម្អិតបន្ថែម សូមយោងទៅឯកសារខាងក្រោម៖

- [បង្កើតសេវាកម្ម (Azure AI Search) Foundry IQ](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [ចាប់ផ្តើមប្រើ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Foundry IQ (Azure AI Search) ជាឧបករណ៍សម្រាប់ភ្នាក់ងារ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## សេចក្តីសន្និដ្ឋាន

អ្នកបានដំឡើង Azure AI Search ដោយជោគជ័យតាមរយៈវិបផតថល Azure និងបានរួមបញ្ចូលឧបករណ៍រួចហើយ។ ឥឡូវនេះ អ្នកអាចស្វែងយល់អំពីលក្ខណៈពិសេស និងសមត្ថភាពកម្រិតខ្ពស់បន្ថែមទៀតរបស់ Azure AI Search ដើម្បីពង្រឹងដំណោះស្រាយស្វែងរករបស់អ្នក។

សម្រាប់ជំនួយបន្ថែម សូមចូលទៅកាន់ [Foundry IQ (Azure AI Search) ឯកសារ](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->