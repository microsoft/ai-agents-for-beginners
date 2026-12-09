# فاؤنڈری IQ (Azure AI Search) سیٹ اپ گائیڈ

یہ گائیڈ کورس کی براہِ راست تلاش کی مثالوں کے لیے Azure AI Search سروس اور انڈیکس ترتیب دیتی ہے۔ موجودہ پروڈکٹ کا نام **Foundry IQ (Azure AI Search)** ہے۔ کسی انڈیکس کو منظم Foundry ایجنٹ ٹول کے طور پر منسلک کرنا ایک الگ انٹیگریشن ہے؛ [Foundry IQ ٹول گائیڈ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search) دیکھیں۔

## پیشگی تقاضے

شروع کرنے سے پہلے، یقینی بنائیں کہ آپ کے پاس درج ذیل موجود ہیں:

- ایک Azure سبسکرپشن۔ اگر آپ کے پاس Azure سبسکرپشن نہیں ہے، تو آپ [Azure Free Account](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691) پر ایک مفت اکاؤنٹ بنا سکتے ہیں۔

## مرحلہ 1: Azure اسٹوریج اکاؤنٹ بنائیں

1. نیا Azure اسٹوریج اکاؤنٹ بنانے کے لیے اس ہدایت پر عمل کریں: [Azure اسٹوریج اکاؤنٹ بنائیں](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal)۔
   **نوٹ**: یقینی بنائیں کہ اسٹوریج اکاؤنٹ کی قسم Standard General Purpose V2 ہو۔

## مرحلہ 2: Foundry IQ (Azure AI Search) سروس بنائیں

1. [Azure پورٹل](https://portal.azure.com/?wt.mc_id=studentamb_258691) میں سائن ان کریں۔
2. بائیں جانب کے نیویگیشن پین میں، **وسیلہ بنائیں** پر کلک کریں۔
3. تلاش کے خانے میں "Azure AI Search" ٹائپ کریں اور نتائج کی فہرست سے **Azure AI Search** منتخب کریں۔
4. **بنائیں** بٹن پر کلک کریں۔
5. **بنیادی معلومات** ٹیب میں، درج ذیل معلومات فراہم کریں:
   - **سبسکرپشن**: اپنی Azure سبسکرپشن منتخب کریں۔
   - **وسائل کا گروپ**: نیا وسائل کا گروپ بنائیں یا پہلے سے موجود گروپ منتخب کریں۔
   - **وسائل کا نام**: اپنی سرچ سروس کے لیے ایک منفرد نام درج کریں۔
   - **علاقہ**: اپنے صارفین کے قریب ترین علاقہ منتخب کریں۔
   - **قیمت کا درجہ**: اپنی ضروریات کے مطابق قیمت کا درجہ منتخب کریں۔ آپ آزمائش کے لیے مفت درجہ استعمال کر سکتے ہیں۔
6. **جائزہ لیں + بنائیں** پر کلک کریں۔
7. ترتیبات کا جائزہ لیں اور سرچ سروس بنانے کے لیے **بنائیں** پر کلک کریں۔

## Foundry IQ (Azure AI Search) کے ساتھ شروعات

1. تعیناتی مکمل ہونے کے بعد، Azure پورٹل میں اپنی سرچ سروس پر جائیں۔
2. سرچ سروس کے جائزہ پین میں، URL کاپی کریں۔ یہ `https://<service-name>.search.windows.net` جیسا نظر آنا چاہیے۔
3. **(تجویز کردہ)** ذیل کے مرحلہ 4 میں دکھائے گئے طریقے کے مطابق Microsoft Entra ID (RBAC) کے ساتھ بغیر کلید رسائی فعال کریں — کسی کلید کی ضرورت نہیں۔ اس گائیڈ کے نمونے انڈیکس بناتے/اپ ڈیٹ کرتے اور دستاویزات اپ لوڈ کرتے ہیں، جس کے لیے **Search Service Contributor** اور **Search Index Data Contributor** کردار درکار ہیں (یا، کلید پر مبنی توثیق کے لیے، **primary admin key** — استفسار کی کلید نہیں)۔ صرف اسی صورت میں جب آپ RBAC استعمال نہ کر سکیں، **Settings > Keys** پین کھولیں اور **primary admin key** کاپی کریں۔
4. انڈیکس بنانے، ڈیٹا اپ لوڈ کرنے اور تلاش کرنے کے لیے [فوری آغاز کی گائیڈ](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) کے صفحے میں دیے گئے مراحل پر عمل کریں۔

## Azure AI Search ٹولز استعمال کریں

Azure AI Search آپ کی تلاش کی صلاحیتوں کو بہتر بنانے کے لیے مختلف ٹولز کے ساتھ انٹیگریٹ ہوتا ہے۔ آپ جدید ترتیبات اور کارروائیوں کے لیے Azure CLI، Python SDK، .NET SDK اور دیگر ٹولز استعمال کر سکتے ہیں۔

### Azure CLI استعمال کرنا

1. [Azure CLI انسٹال کریں](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691) پر دی گئی ہدایات پر عمل کرتے ہوئے Azure CLI انسٹال کریں۔
2. اس کمانڈ کے ذریعے Azure CLI میں سائن ان کریں:

   ```bash
   az login
   ```
3. **(تجویز کردہ) Microsoft Entra ID (RBAC) کے ساتھ بغیر کلید رسائی فعال کریں:**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    RBAC فعال ہونے پر، ذیل کے Python اور .NET SDK نمونے `DefaultAzureCredential` کے ساتھ توثیق کرتے ہیں، جو مقامی ڈیولپمنٹ کے دوران آپ کا `az login` سیشن استعمال کرتا ہے — کسی ایڈمن کلید کی ضرورت نہیں۔ [کرداروں کے ذریعے Azure AI Search سے جڑیں](https://learn.microsoft.com/azure/search/search-security-rbac) دیکھیں۔

4. **(متبادل) کلید پر مبنی توثیق** — صرف اسی صورت میں جب آپ RBAC استعمال نہ کر سکیں، ایڈمن کلید بھی محفوظ کریں:

#### Azure AI Search انسٹینس کے اینڈ پوائنٹ اور API کلید دونوں کو ماحول کے متغیرات میں محفوظ کریں۔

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

### Python SDK استعمال کرنا

1. Python کے لیے Azure Cognitive Search کلائنٹ لائبریری اور Azure Identity انسٹال کریں:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. انڈیکس بنانے اور دستاویزات اپ لوڈ کرنے کے لیے درج ذیل Python کوڈ استعمال کریں:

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

### .NET SDK استعمال کرنا

1. .NET 10 SDK کے ساتھ، انڈیکس بنانے اور دستاویزات اپ لوڈ کرنے کے لیے درج ذیل کمانڈ چلائیں:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    .NET نمونہ `DefaultAzureCredential` استعمال کرتا ہے، جو مقامی ڈیولپمنٹ کے دوران `az login` سے آپ کا Azure CLI سائن اِن استعمال کر سکتا ہے۔

2. پن کیے گئے پیکیجز، انڈیکس اسکیمہ، دستاویزات اپ لوڈ کرنے اور اختیاری کلید پر مبنی توثیق کے لیے [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) دیکھیں۔

مزید تفصیلی معلومات کے لیے، درج ذیل دستاویزات دیکھیں:

- [Foundry IQ (Azure AI Search) سروس بنائیں](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Foundry IQ (Azure AI Search) کے ساتھ شروعات کریں](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [ایجنٹس کے لیے Foundry IQ (Azure AI Search) ٹول](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## نتیجہ

آپ نے Azure پورٹل اور انٹیگریٹڈ ٹولز کا استعمال کرتے ہوئے Azure AI Search کامیابی سے سیٹ اپ کر لیا ہے۔ اب آپ اپنے تلاش کے حل کو بہتر بنانے کے لیے Azure AI Search کی مزید جدید خصوصیات اور صلاحیتیں دریافت کر سکتے ہیں۔

مزید مدد کے لیے، [Foundry IQ (Azure AI Search) دستاویزات](https://learn.microsoft.com/azure/search/) ملاحظہ کریں۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->