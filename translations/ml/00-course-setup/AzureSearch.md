# Foundry IQ (Azure AI Search) സജ്ജീകരണ ഗൈഡ്

കോഴ്‌സിലെ നേരിട്ടുള്ള തിരയൽ ഉദാഹരണങ്ങൾക്കായി Azure AI Search സേവനവും ഇൻഡക്സും ഈ ഗൈഡ് കോൺഫിഗർ ചെയ്യുന്നു. നിലവിലെ ഉൽപ്പന്നത്തിന്റെ പേര് **Foundry IQ (Azure AI Search)**. ഇൻഡക്സിനെ നിയന്ത്രിക്കപ്പെടുന്ന Foundry ഏജന്റ് ടൂളായി ബന്ധിപ്പിക്കുന്നത് വേറിട്ടൊരു ഇന്റഗ്രേഷനാണ്; കാണുക [Foundry IQ ടൂൾ ഗൈഡ്](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## മുൻവ്യവസ്ഥകൾ

ആരംഭിക്കുന്നതിന് മുമ്പ്, താഴെപ്പറയുന്നവ ഉണ്ടെന്ന് ഉറപ്പാക്കുക:

- ഒരു Azure സബ്‌സ്‌ക്രിപ്ഷൻ. നിങ്ങൾക്ക് Azure സബ്‌സ്‌ക്രിപ്ഷൻ ഇല്ലെങ്കിൽ, ഇവിടെ സൗജന്യ അക്കൗണ്ട് സൃഷ്ടിക്കാം [Azure സൗജന്യ അക്കൗണ്ട്](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## ഘട്ടം 1: ഒരു Azure Storage അക്കൗണ്ട് സൃഷ്ടിക്കുക

1. ഈ നിർദ്ദേശം പിന്തുടരുക, [ഒരു Azure storage അക്കൗണ്ട് സൃഷ്ടിക്കുക](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal), പുതിയൊരു Azure Storage അക്കൗണ്ട് സൃഷ്ടിക്കാൻ.
   **കുറിപ്പ്**: Storage Account-ന്റെ തരം Standard General Purpose V2 ആണെന്ന് ഉറപ്പാക്കുക.

## ഘട്ടം 2: ഒരു Foundry IQ (Azure AI Search) സേവനം സൃഷ്ടിക്കുക

1. ഇതിലേക്ക് സൈൻ ഇൻ ചെയ്യുക [Azure പോർട്ടൽ](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. ഇടതുവശത്തെ നാവിഗേഷൻ പാനിൽ, ക്ലിക്ക് ചെയ്യുക **ഒരു റിസോഴ്‌സ് സൃഷ്ടിക്കുക**.
3. തിരയൽ ബോക്സിൽ "Azure AI Search" എന്ന് ടൈപ്പ് ചെയ്ത് തിരഞ്ഞെടുക്കുക **Azure AI Search** ഫലങ്ങളുടെ പട്ടികയിൽ നിന്ന്.
4. ക്ലിക്ക് ചെയ്യുക **സൃഷ്ടിക്കുക** ബട്ടൺ.
5. ൽ **അടിസ്ഥാനങ്ങൾ** ടാബിൽ, താഴെപ്പറയുന്ന വിവരങ്ങൾ നൽകുക:
   - **സബ്‌സ്‌ക്രിപ്ഷൻ**: നിങ്ങളുടെ Azure സബ്‌സ്‌ക്രിപ്ഷൻ തിരഞ്ഞെടുക്കുക.
   - **റിസോഴ്‌സ് ഗ്രൂപ്പ്**: ഒരു പുതിയ റിസോഴ്‌സ് ഗ്രൂപ്പ് സൃഷ്ടിക്കുകയോ നിലവിലുള്ള ഒന്ന് തിരഞ്ഞെടുക്കുകയോ ചെയ്യുക.
   - **റിസോഴ്‌സിന്റെ പേര്**: നിങ്ങളുടെ തിരയൽ സേവനത്തിന് തനതായ ഒരു പേര് നൽകുക.
   - **മേഖല**: നിങ്ങളുടെ ഉപയോക്താക്കൾക്ക് ഏറ്റവും അടുത്തുള്ള മേഖല തിരഞ്ഞെടുക്കുക.
   - **വിലനിർണ്ണയ നില**: നിങ്ങളുടെ ആവശ്യങ്ങൾക്ക് അനുയോജ്യമായ ഒരു വിലനിർണ്ണയ നില തിരഞ്ഞെടുക്കുക. പരീക്ഷണത്തിനായി സൗജന്യ നിലയിൽ തുടങ്ങാം.
6. ക്ലിക്ക് ചെയ്യുക **പരിശോധിച്ച് സൃഷ്ടിക്കുക**.
7. ക്രമീകരണങ്ങൾ പരിശോധിച്ച് ക്ലിക്ക് ചെയ്യുക **സൃഷ്ടിക്കുക** തിരയൽ സേവനം സൃഷ്ടിക്കാൻ.

## ഘട്ടം 3: Foundry IQ ഉപയോഗിച്ച് ആരംഭിക്കുക (Azure AI Search)

1. വിന്യാസം പൂർത്തിയായാൽ, Azure പോർട്ടലിലെ നിങ്ങളുടെ തിരയൽ സേവനത്തിലേക്ക് പോകുക.
2. തിരയൽ സേവനത്തിന്റെ അവലോകന പാനിൽ, URL പകർത്തുക. അത് ഇതുപോലെയായിരിക്കും `https://<service-name>.search.windows.net`.
3. **(ശുപാർശ ചെയ്യുന്നത്)** Microsoft Entra ID ഉപയോഗിച്ച് കീലെസ് ആക്‌സസ് പ്രവർത്തനക്ഷമമാക്കുക (RBAC) താഴെ ഘട്ടം 4-ൽ കാണിച്ചിരിക്കുന്നതുപോലെ — കീ ആവശ്യമില്ല. ഈ ഗൈഡിലെ സാമ്പിളുകൾ സൃഷ്ടിക്കുകയും/ഇൻഡക്സുകൾ അപ്‌ഡേറ്റ് ചെയ്യുകയും ഡോക്യുമെന്റുകൾ അപ്‌ലോഡ് ചെയ്യുകയും ചെയ്യുന്നു; അതിന് **Search Service Contributor** കൂടാതെ **Search Index Data Contributor** റോളുകൾ (അല്ലെങ്കിൽ കീ അടിസ്ഥാനമാക്കിയുള്ള ഓതന്റിക്കേഷനായി, **പ്രാഥമിക അഡ്മിൻ കീ** — ക്വറി കീ അല്ല). RBAC ഉപയോഗിക്കാൻ കഴിയാത്ത സാഹചര്യത്തിൽ മാത്രം, തുറക്കുക **ക്രമീകരണങ്ങൾ > കീകൾ** പാൻ തുറന്ന് പകർത്തുക **പ്രാഥമിക അഡ്മിൻ കീ**.
4. യിലെ ഘട്ടങ്ങൾ പിന്തുടരുക [ക്വിക്ക്സ്റ്റാർട്ട് ഗൈഡ്](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) ഇൻഡക്സ് സൃഷ്ടിക്കാനും ഡാറ്റ അപ്‌ലോഡ് ചെയ്യാനും തിരയൽ നടത്താനും.

## ഘട്ടം 4: Azure AI Search ടൂളുകൾ ഉപയോഗിക്കുക

നിങ്ങളുടെ തിരയൽ ശേഷികൾ മെച്ചപ്പെടുത്താൻ Azure AI Search വിവിധ ടൂളുകളുമായി സംയോജിക്കുന്നു. വിപുലമായ കോൺഫിഗറേഷനുകൾക്കും പ്രവർത്തനങ്ങൾക്കുമായി Azure CLI, Python SDK, .NET SDK, മറ്റ് ടൂളുകൾ എന്നിവ ഉപയോഗിക്കാം.

### Azure CLI ഉപയോഗിക്കൽ

1. ഇവിടെയുള്ള നിർദ്ദേശങ്ങൾ പിന്തുടർന്ന് Azure CLI ഇൻസ്റ്റാൾ ചെയ്യുക [Azure CLI ഇൻസ്റ്റാൾ ചെയ്യുക](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. താഴെപ്പറയുന്ന കമാൻഡ് ഉപയോഗിച്ച് Azure CLI-യിൽ സൈൻ ഇൻ ചെയ്യുക:

   ```bash
   az login
   ```
3. **(ശുപാർശ ചെയ്യുന്നത്) Microsoft Entra ID ഉപയോഗിച്ച് കീലെസ് ആക്‌സസ് പ്രവർത്തനക്ഷമമാക്കുക (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    RBAC പ്രവർത്തനക്ഷമമാക്കിയാൽ, താഴെയുള്ള Python, .NET SDK സാമ്പിളുകൾ ഉപയോഗിച്ച് പ്രാമാണീകരിക്കുന്നു `DefaultAzureCredential`, ഇത് നിങ്ങളുടെ `az login` പ്രാദേശിക വികസന വേളയിലെ സെഷൻ ഉപയോഗിക്കുന്നു — അഡ്മിൻ കീ ആവശ്യമില്ല. കാണുക [റോളുകൾ ഉപയോഗിച്ച് Azure AI Search-ലേക്ക് കണക്റ്റുചെയ്യുക](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(പകരമുള്ള മാർഗം) കീ അടിസ്ഥാനമാക്കിയുള്ള ഓതന്റിക്കേഷൻ** — RBAC ഉപയോഗിക്കാൻ കഴിയാത്ത സാഹചര്യത്തിൽ മാത്രം, അഡ്മിൻ കീയും സൂക്ഷിക്കുക:

#### Azure AI Search ഇൻസ്റ്റൻസിന്റെ എൻഡ്‌പോയിന്റും API കീയും പരിസ്ഥിതി വേരിയബിളുകളായി സൂക്ഷിക്കുക.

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

### Python SDK ഉപയോഗിക്കൽ

1. Python-നായി Azure Cognitive Search ക്ലയന്റ് ലൈബ്രറിയും Azure Identity-യും ഇൻസ്റ്റാൾ ചെയ്യുക:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. ഇൻഡക്സ് സൃഷ്ടിക്കാനും ഡോക്യുമെന്റുകൾ അപ്‌ലോഡ് ചെയ്യാനും താഴെയുള്ള Python കോഡ് ഉപയോഗിക്കുക:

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

### .NET SDK ഉപയോഗിക്കൽ

1. .NET 10 SDK ഉപയോഗിച്ച്, ഇൻഡക്സ് സൃഷ്ടിക്കാനും ഡോക്യുമെന്റുകൾ അപ്‌ലോഡ് ചെയ്യാനും താഴെയുള്ള കമാൻഡ് പ്രവർത്തിപ്പിക്കുക:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    .NET സാമ്പിൾ ഉപയോഗിക്കുന്നത് `DefaultAzureCredential`, ഇതിന് നിങ്ങളുടെ Azure CLI സൈൻ-ഇൻ ഉപയോഗിക്കാനാകും `az login` പ്രാദേശിക വികസന വേളയിൽ.

2. കാണുക [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) പിൻ ചെയ്ത പാക്കേജുകൾ, ഇൻഡക്സ് സ്കീമ, ഡോക്യുമെന്റ് അപ്‌ലോഡ്, ഐച്ഛിക കീ അടിസ്ഥാനമാക്കിയുള്ള ഓതന്റിക്കേഷൻ എന്നിവയ്ക്കായി.

കൂടുതൽ വിശദമായ വിവരങ്ങൾക്ക്, താഴെപ്പറയുന്ന ഡോക്യുമെന്റേഷൻ കാണുക:

- [ഒരു Foundry IQ സൃഷ്ടിക്കുക (Azure AI Search) സേവനം](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Foundry IQ ഉപയോഗിച്ച് ആരംഭിക്കുക (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Foundry IQ (Azure AI Search) ഏജന്റുകൾക്കായുള്ള ടൂൾ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## ഉപസംഹാരം

Azure പോർട്ടൽ ഉപയോഗിച്ച് Azure AI Search വിജയകരമായി സജ്ജീകരിക്കുകയും ടൂളുകൾ സംയോജിപ്പിക്കുകയും ചെയ്തു. നിങ്ങളുടെ തിരയൽ പരിഹാരങ്ങൾ മെച്ചപ്പെടുത്തുന്നതിനായി Azure AI Search-ന്റെ കൂടുതൽ വിപുലമായ സവിശേഷതകളും ശേഷികളും ഇപ്പോൾ പരിശോധിക്കാം.

കൂടുതൽ സഹായത്തിനായി, സന്ദർശിക്കുക [Foundry IQ (Azure AI Search) ഡോക്യുമെന്റേഷൻ](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->