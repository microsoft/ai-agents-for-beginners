# Foundry IQ (Azure AI Search) സജ്ജീകരണ ഗൈഡ്

കോഴ്‌സിലെ ഡയറക്ട്-സെർച്ച് ഉദാഹരണങ്ങൾക്കായി ഒരു Azure AI Search സേവനവും ഇൻഡെക്സും ഈ ഗൈഡ് ക്രമീകരിക്കുന്നു. നിലവിലെ ഉൽപ്പന്നനാമം **Foundry IQ (Azure AI Search)** എന്നാണ്. ഒരു ഇൻഡെക്സിനെ നിയന്ത്രിത Foundry ഏജന്റ് ടൂളായി ബന്ധിപ്പിക്കുന്നത് വേറിട്ട സംയോജനമാണ്; [Foundry IQ ടൂൾ ഗൈഡ്](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search) കാണുക.

## മുൻവ്യവസ്ഥകൾ

ആരംഭിക്കുന്നതിന് മുമ്പ്, ഇനിപ്പറയുന്നവ ഉണ്ടെന്ന് ഉറപ്പാക്കുക:

- ഒരു Azure സബ്‌സ്‌ക്രിപ്‌ഷൻ. നിങ്ങൾക്ക് Azure സബ്‌സ്‌ക്രിപ്‌ഷൻ ഇല്ലെങ്കിൽ, [Azure Free Account](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691) വഴി സൗജന്യ അക്കൗണ്ട് സൃഷ്ടിക്കാം.

## ഘട്ടം 1: ഒരു Azure Storage Account സൃഷ്ടിക്കുക

1. ഒരു പുതിയ Azure Storage Account സൃഷ്ടിക്കാൻ, ഈ നിർദ്ദേശം പിന്തുടരുക: [ഒരു Azure storage account സൃഷ്ടിക്കുക](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal).
   **കുറിപ്പ്**: Storage Account തരം Standard General Purpose V2 ആണെന്ന് ഉറപ്പാക്കുക.

## ഘട്ടം 2: ഒരു Foundry IQ (Azure AI Search) സേവനം സൃഷ്ടിക്കുക

1. [Azure പോർട്ടലിൽ](https://portal.azure.com/?wt.mc_id=studentamb_258691) സൈൻ ഇൻ ചെയ്യുക.
2. ഇടതുവശത്തെ നാവിഗേഷൻ പാളിയിൽ, **ഒരു റിസോഴ്‌സ് സൃഷ്ടിക്കുക** ക്ലിക്ക് ചെയ്യുക.
3. തിരയൽ ബോക്സിൽ "Azure AI Search" എന്ന് ടൈപ്പ് ചെയ്ത് ഫലങ്ങളുടെ പട്ടികയിൽ നിന്ന് **Azure AI Search** തിരഞ്ഞെടുക്കുക.
4. **സൃഷ്ടിക്കുക** ബട്ടൺ ക്ലിക്ക് ചെയ്യുക.
5. **അടിസ്ഥാനങ്ങൾ** ടാബിൽ, ഇനിപ്പറയുന്ന വിവരങ്ങൾ നൽകുക:
   - **സബ്‌സ്‌ക്രിപ്‌ഷൻ**: നിങ്ങളുടെ Azure സബ്‌സ്‌ക്രിപ്‌ഷൻ തിരഞ്ഞെടുക്കുക.
   - **റിസോഴ്‌സ് ഗ്രൂപ്പ്**: ഒരു പുതിയ റിസോഴ്‌സ് ഗ്രൂപ്പ് സൃഷ്ടിക്കുക അല്ലെങ്കിൽ നിലവിലുള്ളത് തിരഞ്ഞെടുക്കുക.
   - **റിസോഴ്‌സിന്റെ പേര്**: നിങ്ങളുടെ തിരയൽ സേവനത്തിന് തനതായ ഒരു പേര് നൽകുക.
   - **മേഖല**: നിങ്ങളുടെ ഉപയോക്താക്കൾക്ക് ഏറ്റവും അടുത്തുള്ള മേഖല തിരഞ്ഞെടുക്കുക.
   - **വിലനിർണ്ണയ നിര**: നിങ്ങളുടെ ആവശ്യങ്ങൾക്ക് അനുയോജ്യമായ ഒരു വിലനിർണ്ണയ നിര തിരഞ്ഞെടുക്കുക. പരിശോധനയ്ക്കായി Free നിരയിൽ നിന്ന് ആരംഭിക്കാം.
6. **പരിശോധിക്കുക + സൃഷ്ടിക്കുക** ക്ലിക്ക് ചെയ്യുക.
7. ക്രമീകരണങ്ങൾ പരിശോധിച്ച് തിരയൽ സേവനം സൃഷ്ടിക്കാൻ **സൃഷ്ടിക്കുക** ക്ലിക്ക് ചെയ്യുക.

## ഘട്ടം 3: Foundry IQ (Azure AI Search) ഉപയോഗിച്ച് ആരംഭിക്കുക

1. വിന്യാസം പൂർത്തിയായിക്കഴിഞ്ഞാൽ, Azure പോർട്ടലിൽ നിങ്ങളുടെ തിരയൽ സേവനത്തിലേക്ക് പോകുക.
2. തിരയൽ സേവനത്തിന്റെ അവലോകന പാളിയിൽ, URL പകർത്തുക. അത് `https://<service-name>.search.windows.net` എന്നതുപോലെ കാണപ്പെടണം.
3. **(ശുപാർശ ചെയ്യുന്നു)** താഴെയുള്ള ഘട്ടം 4-ൽ കാണിച്ചിരിക്കുന്നതുപോലെ Microsoft Entra ID (RBAC) ഉപയോഗിച്ച് കീ ഇല്ലാത്ത ആക്‌സസ് പ്രവർത്തനക്ഷമമാക്കുക — കീ ആവശ്യമില്ല. ഈ ഗൈഡിലെ സാമ്പിളുകൾ ഇൻഡെക്സുകൾ സൃഷ്ടിക്കുകയും/അപ്‌ഡേറ്റ് ചെയ്യുകയും ഡോക്യുമെന്റുകൾ അപ്‌ലോഡ് ചെയ്യുകയും ചെയ്യുന്നു; ഇതിന് **Search Service Contributor**, **Search Index Data Contributor** റോളുകൾ ആവശ്യമാണ് (അല്ലെങ്കിൽ കീ അടിസ്ഥാനമാക്കിയുള്ള ഓത്ത് ഉപയോഗിക്കുമ്പോൾ, ക്വറി കീ അല്ലാത്ത **പ്രാഥമിക അഡ്മിൻ കീ**). നിങ്ങൾക്ക് RBAC ഉപയോഗിക്കാൻ കഴിയാത്തപ്പോൾ മാത്രം, **ക്രമീകരണങ്ങൾ > കീകൾ** പാളി തുറന്ന് **പ്രാഥമിക അഡ്മിൻ കീ** പകർത്തുക.
4. ഒരു ഇൻഡെക്സ് സൃഷ്ടിക്കാനും ഡാറ്റ അപ്‌ലോഡ് ചെയ്യാനും തിരയൽ നടത്താനും [ദ്രുതാരംഭ ഗൈഡ്](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) പേജിലെ ഘട്ടങ്ങൾ പിന്തുടരുക.

## ഘട്ടം 4: Azure AI Search ടൂളുകൾ ഉപയോഗിക്കുക

നിങ്ങളുടെ തിരയൽ ശേഷികൾ മെച്ചപ്പെടുത്തുന്നതിനായി Azure AI Search വിവിധ ടൂളുകളുമായി സംയോജിക്കുന്നു. വിപുലമായ ക്രമീകരണങ്ങൾക്കും പ്രവർത്തനങ്ങൾക്കുമായി നിങ്ങൾക്ക് Azure CLI, Python SDK, .NET SDK, മറ്റ് ടൂളുകൾ എന്നിവ ഉപയോഗിക്കാം.

### Azure CLI ഉപയോഗിക്കുന്നത്

1. [Azure CLI ഇൻസ്റ്റാൾ ചെയ്യുക](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691) എന്നതിലെ നിർദ്ദേശങ്ങൾ പാലിച്ച് Azure CLI ഇൻസ്റ്റാൾ ചെയ്യുക.
2. താഴെക്കൊടുത്തിരിക്കുന്ന കമാൻഡ് ഉപയോഗിച്ച് Azure CLI-യിൽ സൈൻ ഇൻ ചെയ്യുക:

   ```bash
   az login
   ```
3. **(ശുപാർശ ചെയ്യുന്നു) Microsoft Entra ID (RBAC) ഉപയോഗിച്ച് കീ ഇല്ലാത്ത ആക്‌സസ് പ്രവർത്തനക്ഷമമാക്കുക:**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    RBAC പ്രവർത്തനക്ഷമമാക്കിയാൽ, താഴെയുള്ള Python, .NET SDK സാമ്പിളുകൾ `DefaultAzureCredential` ഉപയോഗിച്ച് ഓത്ത് ചെയ്യുന്നു; പ്രാദേശിക വികസനത്തിനിടെ ഇത് നിങ്ങളുടെ `az login` സെഷൻ ഉപയോഗിക്കുന്നു — അഡ്മിൻ കീ ആവശ്യമില്ല. [റോളുകൾ ഉപയോഗിച്ച് Azure AI Search-ലേക്ക് കണക്റ്റ് ചെയ്യുക](https://learn.microsoft.com/azure/search/search-security-rbac) കാണുക.

4. **(പകരം) കീ അടിസ്ഥാനമാക്കിയുള്ള ഓത്ത്** — നിങ്ങൾക്ക് RBAC ഉപയോഗിക്കാൻ കഴിയാത്തപ്പോൾ മാത്രം, അഡ്മിൻ കീയും സംഭരിക്കുക:

#### Azure AI Search ഇൻസ്റ്റൻസിനായുള്ള എൻഡ്‌പോയിന്റും API കീയും പരിസ്ഥിതി വേരിയബിളുകളായി സംഭരിക്കുക.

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

### Python SDK ഉപയോഗിക്കുന്നത്

1. Python-നായി Azure Cognitive Search ക്ലയന്റ് ലൈബ്രറിയും Azure Identity-യും ഇൻസ്റ്റാൾ ചെയ്യുക:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. ഒരു ഇൻഡെക്സ് സൃഷ്ടിക്കാനും ഡോക്യുമെന്റുകൾ അപ്‌ലോഡ് ചെയ്യാനും താഴെക്കൊടുത്തിരിക്കുന്ന Python കോഡ് ഉപയോഗിക്കുക:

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

### .NET SDK ഉപയോഗിക്കുന്നത്

1. .NET 10 SDK ഉപയോഗിച്ച്, ഒരു ഇൻഡെക്സ് സൃഷ്ടിക്കാനും ഡോക്യുമെന്റുകൾ അപ്‌ലോഡ് ചെയ്യാനും താഴെക്കൊടുത്തിരിക്കുന്ന കമാൻഡ് പ്രവർത്തിപ്പിക്കുക:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    .NET സാമ്പിൾ `DefaultAzureCredential` ഉപയോഗിക്കുന്നു; പ്രാദേശിക വികസനത്തിനിടെ `az login`-ൽ നിന്നുള്ള നിങ്ങളുടെ Azure CLI സൈൻ-ഇൻ ഇത് ഉപയോഗിച്ചേക്കാം.

പിൻ ചെയ്‌ത പാക്കേജുകൾ, ഇൻഡെക്സ് സ്കീമ, ഡോക്യുമെന്റ് അപ്‌ലോഡ്, ഐച്ഛിക കീ അടിസ്ഥാനമാക്കിയുള്ള ഓത്ത് എന്നിവയ്ക്കായി [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) കാണുക.

കൂടുതൽ വിശദമായ വിവരങ്ങൾക്ക്, ഇനിപ്പറയുന്ന ഡോക്യുമെന്റേഷൻ കാണുക:

- [ഒരു Foundry IQ (Azure AI Search) സേവനം സൃഷ്ടിക്കുക](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Foundry IQ (Azure AI Search) ഉപയോഗിച്ച് ആരംഭിക്കുക](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [ഏജന്റുകൾക്കായുള്ള Foundry IQ (Azure AI Search) ടൂൾ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## ഉപസംഹാരം

Azure പോർട്ടലും സംയോജിത ടൂളുകളും ഉപയോഗിച്ച് നിങ്ങൾ Azure AI Search വിജയകരമായി സജ്ജീകരിച്ചു. നിങ്ങളുടെ തിരയൽ പരിഹാരങ്ങൾ മെച്ചപ്പെടുത്തുന്നതിനായി Azure AI Search-ന്റെ കൂടുതൽ വിപുലമായ സവിശേഷതകളും ശേഷികളും ഇപ്പോൾ നിങ്ങൾക്ക് പരിശോധിക്കാം.

കൂടുതൽ സഹായത്തിന്, [Foundry IQ (Azure AI Search) ഡോക്യുമെന്റേഷൻ](https://learn.microsoft.com/azure/search/) സന്ദർശിക്കുക.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->