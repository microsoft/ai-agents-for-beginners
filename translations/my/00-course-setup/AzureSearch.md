# Foundry IQ (Azure AI Search) တပ်ဆင်ပြင်ဆင်မှုလမ်းညွှန်

ဤလမ်းညွှန်တွင် သင်တန်း၏ တိုက်ရိုက်ရှာဖွေမှုနမူနာများအတွက် Azure AI Search ဝန်ဆောင်မှုနှင့် အညွှန်းကို ပြင်ဆင်သတ်မှတ်ထားသည်။ လက်ရှိထုတ်ကုန်အမည်မှာ **Foundry IQ (Azure AI Search)**. အညွှန်းကို စီမံခန့်ခွဲထားသော Foundry agent ကိရိယာအဖြစ် ချိတ်ဆက်ခြင်းသည် သီးခြားပေါင်းစည်းမှုတစ်ခုဖြစ်သည်။ ကြည့်ရန် [Foundry IQ ကိရိယာလမ်းညွှန်](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## လိုအပ်ချက်များ

မစတင်မီ အောက်ပါတို့ကို ပြင်ဆင်ထားပါ။

- Azure subscription တစ်ခု။ Azure subscription မရှိပါက အခမဲ့အကောင့်တစ်ခုကို ဤနေရာတွင် ဖန်တီးနိုင်သည် [Azure အခမဲ့အကောင့်](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## အဆင့် ၁: Azure Storage Account တစ်ခုဖန်တီးခြင်း

1. ဤညွှန်ကြားချက်ကို လိုက်နာပါ၊ [Azure storage account တစ်ခုဖန်တီးရန်](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal)Azure Storage Account အသစ်တစ်ခု ဖန်တီးရန်။
   **မှတ်ချက်**: Storage Account အမျိုးအစားသည် Standard General Purpose V2 ဖြစ်ကြောင်း သေချာပါစေ။

## အဆင့် ၂: Foundry IQ (Azure AI Search) ဝန်ဆောင်မှုတစ်ခု ဖန်တီးခြင်း

1. တွင် ဝင်ရောက်ပါ [Azure portal](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. ဘယ်ဘက်ရှိ လမ်းညွှန်အကန့်တွင် **ရင်းမြစ်တစ်ခု ဖန်တီးရန်**.
3. ရှာဖွေရေးအကွက်တွင် "Azure AI Search" ဟု ရိုက်ထည့်ပြီး **Azure AI Search** ရလဒ်စာရင်းမှ ရွေးချယ်ပါ။
4. ကို နှိပ်ပါ **ဖန်တီးရန်** ခလုတ်ကို။
5. ရှိ **အခြေခံများ** တဘ်တွင် အောက်ပါအချက်အလက်များကို ဖြည့်ပါ။
   - **စာရင်းသွင်းမှု**: သင်၏ Azure subscription ကို ရွေးချယ်ပါ။
   - **ရင်းမြစ်အုပ်စု**: ရင်းမြစ်အုပ်စုအသစ်တစ်ခု ဖန်တီးပါ သို့မဟုတ် ရှိပြီးသားတစ်ခုကို ရွေးချယ်ပါ။
   - **ရင်းမြစ်အမည်**: သင်၏ ရှာဖွေရေးဝန်ဆောင်မှုအတွက် ထူးခြားသောအမည်တစ်ခု ထည့်ပါ။
   - **ဒေသ**: သင်၏အသုံးပြုသူများနှင့် အနီးဆုံးဒေသကို ရွေးချယ်ပါ။
   - **စျေးနှုန်းအဆင့်**: သင့်လိုအပ်ချက်နှင့် ကိုက်ညီသော စျေးနှုန်းအဆင့်ကို ရွေးချယ်ပါ။ စမ်းသပ်ရန်အတွက် Free အဆင့်ဖြင့် စတင်နိုင်သည်။
6. ကို နှိပ်ပါ **ပြန်လည်စစ်ဆေးပြီး ဖန်တီးရန်**.
7. ဆက်တင်များကို ပြန်လည်စစ်ဆေးပြီး **ဖန်တီးရန်** ရှာဖွေရေးဝန်ဆောင်မှုကို ဖန်တီးရန်။

## အဆင့် ၃: Foundry IQ ကို စတင်အသုံးပြုခြင်း (Azure AI Search)

1. ဖြန့်ကျက်မှု ပြီးဆုံးသည်နှင့် Azure portal ရှိ သင်၏ရှာဖွေရေးဝန်ဆောင်မှုသို့ သွားပါ။
2. ရှာဖွေရေးဝန်ဆောင်မှု၏ ခြုံငုံသုံးသပ်ချက်အကန့်တွင် URL ကို ကူးယူပါ။ ၎င်းသည် အောက်ပါပုံစံမျိုး ဖြစ်သင့်သည် `https://<service-name>.search.windows.net`.
3. **(အကြံပြုထားသည်)** Microsoft Entra ID ဖြင့် ကီးမလိုသော ဝင်ရောက်မှုကို ဖွင့်ပါ (RBAC) ကို အသုံးပြုပါ၊ အောက်ပါ အဆင့် ၄ တွင် ပြထားသည့်အတိုင်း — ကီးမလိုပါ။ ဤလမ်းညွှန်ရှိ နမူနာများသည်/အညွှန်းများကို အပ်ဒိတ်လုပ်ပြီး စာရွက်စာတမ်းများ တင်ပို့မည်ဖြစ်သောကြောင့် အောက်ပါတို့ လိုအပ်သည် **Search Service Contributor** နှင့် **Search Index Data Contributor** အခန်းကဏ္ဍများ (သို့မဟုတ် ကီးကိုအသုံးပြုသည့် အထောက်အထားပြုခြင်းအတွက် **ပင်မစီမံခန့်ခွဲသူကီး** — query key မဟုတ်ပါ). RBAC ကို အသုံးမပြုနိုင်သည့်အခါမှသာ **ဆက်တင်များ > ကီးများ** အကန့်ကို ဖွင့်ပြီး **ပင်မစီမံခန့်ခွဲသူကီး**.
4. ပါရှိသော အဆင့်များကို လိုက်နာပါ [အမြန်စတင်လမ်းညွှန်](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) အညွှန်းတစ်ခုဖန်တီးရန်၊ ဒေတာတင်ပို့ရန်နှင့် ရှာဖွေမှုလုပ်ဆောင်ရန် စာမျက်နှာ။

## အဆင့် ၄: Azure AI Search ကိရိယာများကို အသုံးပြုခြင်း

Azure AI Search သည် သင်၏ရှာဖွေနိုင်စွမ်းများကို မြှင့်တင်ရန် ကိရိယာအမျိုးမျိုးနှင့် ပေါင်းစည်းအသုံးပြုနိုင်သည်။ အဆင့်မြင့်ပြင်ဆင်သတ်မှတ်မှုများနှင့် လုပ်ဆောင်ချက်များအတွက် Azure CLI၊ Python SDK၊ .NET SDK နှင့် အခြားကိရိယာများကို အသုံးပြုနိုင်သည်။

### Azure CLI ကို အသုံးပြုခြင်း

1. အောက်ပါညွှန်ကြားချက်များအတိုင်း လိုက်နာ၍ Azure CLI ကို ထည့်သွင်းပါ [Azure CLI ကို ထည့်သွင်းရန်](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. အောက်ပါ command ကို အသုံးပြု၍ Azure CLI သို့ ဝင်ရောက်ပါ။

   ```bash
   az login
   ```
3. **(အကြံပြုထားသည်) Microsoft Entra ID ဖြင့် ကီးမလိုသော ဝင်ရောက်မှုကို ဖွင့်ပါ (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    RBAC ကို ဖွင့်ထားပါက အောက်ပါ Python နှင့် .NET SDK နမူနာများသည် အထောက်အထားပြရန် `DefaultAzureCredential`ကို အသုံးပြုပြီး ၎င်းသည် သင်၏ `az login` ကို ဒေသတွင်းဖွံ့ဖြိုးရေးလုပ်ဆောင်စဉ် အသုံးပြုသည် — စီမံခန့်ခွဲသူကီး မလိုပါ။ ကြည့်ရန် [အခန်းကဏ္ဍများကို အသုံးပြု၍ Azure AI Search သို့ ချိတ်ဆက်ရန်](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(အစားထိုးနည်းလမ်း) ကီးကိုအသုံးပြုသည့် အထောက်အထားပြခြင်း** — RBAC ကို အသုံးမပြုနိုင်သည့်အခါမှသာ စီမံခန့်ခွဲသူကီးကိုလည်း သိမ်းဆည်းပါ။

#### Azure AI Search instance အတွက် endpoint နှင့် API key နှစ်ခုလုံးကို environment variable များတွင် သိမ်းဆည်းပါ။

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

1. Python အတွက် Azure Cognitive Search client library နှင့် Azure Identity ကို ထည့်သွင်းပါ။

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. အညွှန်းတစ်ခုဖန်တီးပြီး စာရွက်စာတမ်းများ တင်ပို့ရန် အောက်ပါ Python ကုဒ်ကို အသုံးပြုပါ။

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

1. .NET 10 SDK ဖြင့် အညွှန်းတစ်ခုဖန်တီးပြီး စာရွက်စာတမ်းများ တင်ပို့ရန် အောက်ပါ command ကို လုပ်ဆောင်ပါ။

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    .NET နမူနာသည် `DefaultAzureCredential`ကို အသုံးပြုပြီး ၎င်းသည် သင်၏ Azure CLI ဝင်ရောက်မှုကို `az login` ဒေသတွင်းဖွံ့ဖြိုးရေးလုပ်ဆောင်စဉ် အသုံးပြုနိုင်သည်။

2. ကြည့်ရန် [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) သတ်မှတ်ထားသော package များ၊ အညွှန်း schema၊ စာရွက်စာတမ်းတင်ပို့ခြင်းနှင့် ရွေးချယ်နိုင်သော ကီးအခြေပြု အထောက်အထားပြခြင်းအတွက်။

ပိုမိုအသေးစိတ်သော အချက်အလက်များအတွက် အောက်ပါစာရွက်စာတမ်းများကို ကိုးကားပါ။

- [Foundry IQ (Azure AI Search) ဝန်ဆောင်မှုတစ်ခုဖန်တီးရန်](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Foundry IQ ကို စတင်အသုံးပြုရန် (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Foundry IQ (Azure AI Search) agent များအတွက် ကိရိယာ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## နိဂုံးချုပ်

Azure portal နှင့် ပေါင်းစည်းထားသော ကိရိယာများကို အသုံးပြု၍ Azure AI Search ကို အောင်မြင်စွာ တပ်ဆင်ပြင်ဆင်ပြီးပါပြီ။ ယခုအခါ သင်၏ရှာဖွေရေးဖြေရှင်းချက်များကို မြှင့်တင်ရန် Azure AI Search ၏ ပိုမိုအဆင့်မြင့်သော လုပ်ဆောင်ချက်များနှင့် စွမ်းရည်များကို စူးစမ်းလေ့လာနိုင်ပါပြီ။

နောက်ထပ်အကူအညီအတွက် ဝင်ရောက်ကြည့်ရှုပါ [Foundry IQ (Azure AI Search) စာရွက်စာတမ်းများ](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->