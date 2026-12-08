# Foundry IQ (Azure AI Search) စနစ်ထည့်သွင်းခြင်း လမ်းညွှန်

ဤလမ်းညွှန်တွင် သင်တန်း၏ တိုက်ရိုက်ရှာဖွေမှု နမူနာများအတွက် Azure AI Search ဝန်ဆောင်မှုနှင့် အညွှန်းကိန်းတစ်ခုကို စနစ်ထည့်သွင်းပေးထားသည်။ လက်ရှိထုတ်ကုန်အမည်မှာ **Foundry IQ (Azure AI Search)** ဖြစ်သည်။ အညွှန်းကိန်းတစ်ခုကို စီမံခန့်ခွဲထားသော Foundry agent tool အဖြစ် ချိတ်ဆက်ခြင်းသည် သီးခြားပေါင်းစည်းမှုတစ်ခုဖြစ်သည်။ [Foundry IQ tool လမ်းညွှန်](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search) ကို ကြည့်ပါ။

## ကြိုတင်လိုအပ်ချက်များ

မစတင်မီ အောက်ပါတို့ရှိကြောင်း သေချာပါစေ-

- Azure စာရင်းသွင်းမှုတစ်ခု။ Azure စာရင်းသွင်းမှုမရှိပါက [Azure အခမဲ့အကောင့်](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691) တွင် အခမဲ့အကောင့်တစ်ခု ဖန်တီးနိုင်သည်။

## အဆင့် 1: Azure Storage Account တစ်ခု ဖန်တီးပါ

1. Azure Storage Account အသစ်တစ်ခု ဖန်တီးရန် [Azure storage account တစ်ခု ဖန်တီးခြင်း](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal) လမ်းညွှန်ချက်ကို လိုက်နာပါ။
   **မှတ်ချက်**: Storage Account အမျိုးအစားသည် Standard General Purpose V2 ဖြစ်ကြောင်း သေချာပါစေ။

## အဆင့် 2: Foundry IQ (Azure AI Search) ဝန်ဆောင်မှုတစ်ခု ဖန်တီးပါ

1. [Azure portal](https://portal.azure.com/?wt.mc_id=studentamb_258691) သို့ ဝင်ရောက်ပါ။
2. ဘယ်ဘက်ရှိ လမ်းညွှန်ဘောင်တွင် **အရင်းအမြစ်တစ်ခု ဖန်တီးရန်** ကို နှိပ်ပါ။
3. ရှာဖွေရေးဘောက်စ်တွင် "Azure AI Search" ဟု ရိုက်ထည့်ပြီး ရလဒ်များစာရင်းမှ **Azure AI Search** ကို ရွေးပါ။
4. **ဖန်တီးရန်** ခလုတ်ကို နှိပ်ပါ။
5. **အခြေခံများ** တက်ဘ်တွင် အောက်ပါအချက်အလက်များကို ဖြည့်ပါ-
   - **စာရင်းသွင်းမှု**: သင်၏ Azure စာရင်းသွင်းမှုကို ရွေးပါ။
   - **အရင်းအမြစ်အုပ်စု**: အရင်းအမြစ်အုပ်စုအသစ်တစ်ခု ဖန်တီးပါ သို့မဟုတ် ရှိပြီးသားတစ်ခုကို ရွေးပါ။
   - **အရင်းအမြစ်အမည်**: သင်၏ရှာဖွေရေးဝန်ဆောင်မှုအတွက် သီးသန့်အမည်တစ်ခု ထည့်ပါ။
   - **ဒေသ**: သင့်အသုံးပြုသူများနှင့် အနီးဆုံးဒေသကို ရွေးပါ။
   - **စျေးနှုန်းအဆင့်**: သင်၏လိုအပ်ချက်နှင့်ကိုက်ညီသော စျေးနှုန်းအဆင့်တစ်ခုကို ရွေးပါ။ စမ်းသပ်ရန်အတွက် အခမဲ့အဆင့်ဖြင့် စတင်နိုင်သည်။
6. **စစ်ဆေးရန် + ဖန်တီးရန်** ကို နှိပ်ပါ။
7. ဆက်တင်များကို စစ်ဆေးပြီး ရှာဖွေရေးဝန်ဆောင်မှုဖန်တီးရန် **ဖန်တီးရန်** ကို နှိပ်ပါ။

## အဆင့် 3: Foundry IQ (Azure AI Search) ကို စတင်အသုံးပြုပါ

1. ဖြန့်ကျက်မှု ပြီးဆုံးသည်နှင့် Azure portal ရှိ သင်၏ရှာဖွေရေးဝန်ဆောင်မှုသို့ သွားပါ။
2. ရှာဖွေရေးဝန်ဆောင်မှု၏ အကျဉ်းချုပ်ဘောင်တွင် URL ကို ကူးယူပါ။ ၎င်းသည် `https://<service-name>.search.windows.net` ကဲ့သို့ ဖြစ်သင့်သည်။
3. **(အကြံပြုထားသည်)** အောက်ပါ အဆင့် 4 တွင် ပြထားသည့်အတိုင်း Microsoft Entra ID (RBAC) ဖြင့် သော့မဲ့ဝင်ရောက်ခွင့်ကို ဖွင့်ပါ — သော့မလိုအပ်ပါ။ ဤလမ်းညွှန်ရှိ နမူနာများသည် အညွှန်းကိန်းများကို ဖန်တီး/အပ်ဒိတ်လုပ်ပြီး စာရွက်စာတမ်းများကို အပ်လုဒ်လုပ်သည်။ ထိုလုပ်ဆောင်ချက်များအတွက် **Search Service Contributor** နှင့် **Search Index Data Contributor** အခန်းကဏ္ဍများ (သို့မဟုတ် သော့အခြေပြု အထောက်အထားစိစစ်ခြင်းအတွက် **မူလစီမံခန့်ခွဲသူသော့** — မေးမြန်းမှုသော့မဟုတ်ပါ) လိုအပ်သည်။ RBAC ကို အသုံးမပြုနိုင်မှသာ **Settings > Keys** ဘောင်ကို ဖွင့်ပြီး **မူလစီမံခန့်ခွဲသူသော့** ကို ကူးယူပါ။
4. အညွှန်းကိန်းဖန်တီးခြင်း၊ ဒေတာအပ်လုဒ်လုပ်ခြင်းနှင့် ရှာဖွေမှုလုပ်ဆောင်ခြင်းတို့အတွက် [အမြန်စတင်လမ်းညွှန်](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) စာမျက်နှာရှိ အဆင့်များကို လိုက်နာပါ။

## အဆင့် 4: Azure AI Search ကိရိယာများကို အသုံးပြုပါ

Azure AI Search သည် ရှာဖွေနိုင်စွမ်းကို မြှင့်တင်ရန် ကိရိယာအမျိုးမျိုးနှင့် ပေါင်းစပ်အသုံးပြုနိုင်သည်။ အဆင့်မြင့်ပြင်ဆင်သတ်မှတ်မှုများနှင့် လုပ်ဆောင်ချက်များအတွက် Azure CLI၊ Python SDK၊ .NET SDK နှင့် အခြားကိရိယာများကို အသုံးပြုနိုင်သည်။

### Azure CLI ကို အသုံးပြုခြင်း

1. [Azure CLI ထည့်သွင်းခြင်း](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691) ရှိ ညွှန်ကြားချက်များကို လိုက်နာ၍ Azure CLI ကို ထည့်သွင်းပါ။
2. အောက်ပါ command ကို အသုံးပြု၍ Azure CLI သို့ ဝင်ရောက်ပါ-

   ```bash
   az login
   ```
3. **(အကြံပြုထားသည်) Microsoft Entra ID (RBAC) ဖြင့် သော့မဲ့ဝင်ရောက်ခွင့်ကို ဖွင့်ပါ-**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    RBAC ကို ဖွင့်ထားပါက အောက်ပါ Python နှင့် .NET SDK နမူနာများသည် `DefaultAzureCredential` ဖြင့် အထောက်အထားစိစစ်ပြီး၊ ၎င်းသည် စက်တွင်းဖွံ့ဖြိုးရေးလုပ်ဆောင်နေစဉ် သင်၏ `az login` စက်ရှင်ကို အသုံးပြုသည် — စီမံခန့်ခွဲသူသော့ မလိုအပ်ပါ။ [အခန်းကဏ္ဍများကို အသုံးပြု၍ Azure AI Search သို့ ချိတ်ဆက်ခြင်း](https://learn.microsoft.com/azure/search/search-security-rbac) ကို ကြည့်ပါ။

4. **(အစားထိုးနည်း) သော့အခြေပြု အထောက်အထားစိစစ်ခြင်း** — RBAC ကို အသုံးမပြုနိုင်မှသာ စီမံခန့်ခွဲသူသော့ကိုလည်း သိမ်းဆည်းပါ-

#### Azure AI Search instance အတွက် endpoint နှင့် API key နှစ်ခုစလုံးကို ပတ်ဝန်းကျင်ပြောင်းလဲကိန်းများတွင် သိမ်းဆည်းပါ။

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

### Python SDK ကို အသုံးပြုခြင်း

1. Python အတွက် Azure Cognitive Search client library နှင့် Azure Identity ကို ထည့်သွင်းပါ-

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. အညွှန်းကိန်းတစ်ခုဖန်တီးပြီး စာရွက်စာတမ်းများအပ်လုဒ်လုပ်ရန် အောက်ပါ Python ကုဒ်ကို အသုံးပြုပါ-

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

### .NET SDK ကို အသုံးပြုခြင်း

1. .NET 10 SDK ဖြင့် အညွှန်းကိန်းတစ်ခုဖန်တီးပြီး စာရွက်စာတမ်းများအပ်လုဒ်လုပ်ရန် အောက်ပါ command ကို လုပ်ဆောင်ပါ-

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    .NET နမူနာသည် `DefaultAzureCredential` ကို အသုံးပြုပြီး၊ စက်တွင်းဖွံ့ဖြိုးရေးလုပ်ဆောင်နေစဉ် `az login` မှတစ်ဆင့် သင်၏ Azure CLI ဝင်ရောက်မှုကို အသုံးပြုနိုင်သည်။

2. သတ်မှတ်ထားသော packages၊ အညွှန်းကိန်း schema၊ စာရွက်စာတမ်းအပ်လုဒ်လုပ်ခြင်းနှင့် ရွေးချယ်နိုင်သော သော့အခြေပြု အထောက်အထားစိစစ်ခြင်းတို့အတွက် [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) ကို ကြည့်ပါ။

ပိုမိုအသေးစိတ်သိရှိလိုပါက အောက်ပါစာရွက်စာတမ်းများကို ကိုးကားပါ-

- [Foundry IQ (Azure AI Search) ဝန်ဆောင်မှုတစ်ခု ဖန်တီးခြင်း](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Foundry IQ (Azure AI Search) ကို စတင်အသုံးပြုခြင်း](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [အေးဂျင့်များအတွက် Foundry IQ (Azure AI Search) ကိရိယာ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## နိဂုံးချုပ်

Azure portal နှင့် ပေါင်းစပ်ကိရိယာများကို အသုံးပြု၍ Azure AI Search ကို အောင်မြင်စွာ စနစ်ထည့်သွင်းပြီးဖြစ်သည်။ ရှာဖွေရေးဖြေရှင်းချက်များကို ပိုမိုကောင်းမွန်စေရန် Azure AI Search ၏ ပိုမိုအဆင့်မြင့်သော လုပ်ဆောင်ချက်များနှင့် စွမ်းဆောင်ရည်များကို ယခု စူးစမ်းလေ့လာနိုင်ပါပြီ။

ထပ်မံအကူအညီလိုအပ်ပါက [Foundry IQ (Azure AI Search) စာရွက်စာတမ်းများ](https://learn.microsoft.com/azure/search/) သို့ ဝင်ရောက်ကြည့်ရှုပါ။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->