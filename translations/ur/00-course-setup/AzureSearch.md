# Foundry IQ (Azure AI Search) ترتیبی رہنما

یہ رہنما کورس کی براہِ راست تلاش کی مثالوں کے لیے Azure AI Search سروس اور انڈیکس ترتیب دیتا ہے۔ موجودہ پروڈکٹ کا نام **Foundry IQ (Azure AI Search)**. انڈیکس کو منظم کردہ Foundry ایجنٹ ٹول کے طور پر منسلک کرنا ایک الگ انضمام ہے؛ دیکھیں [Foundry IQ ٹول گائیڈ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## پیشگی تقاضے

شروع کرنے سے پہلے، یقینی بنائیں کہ آپ کے پاس درج ذیل چیزیں موجود ہیں:

- Azure سبسکرپشن۔ اگر آپ کے پاس Azure سبسکرپشن نہیں ہے، تو آپ یہاں مفت اکاؤنٹ بنا سکتے ہیں [Azure کا مفت اکاؤنٹ](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## مرحلہ 1: Azure Storage اکاؤنٹ بنائیں

1. نئی Azure Storage اکاؤنٹ بنانے کے لیے اس ہدایت پر عمل کریں، [Azure اسٹوریج اکاؤنٹ بنائیں](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal)۔
   **نوٹ**: یقینی بنائیں کہ Storage Account کی قسم Standard General Purpose V2 ہو۔

## مرحلہ 2: Foundry IQ (Azure AI Search) سروس بنائیں

1. سائن ان کریں [Azure پورٹل](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. بائیں جانب نیویگیشن پین میں، کلک کریں **وسیلہ بنائیں**.
3. تلاش کے خانے میں، "Azure AI Search" ٹائپ کریں اور منتخب کریں **Azure AI Search** نتائج کی فہرست میں سے۔
4. کلک کریں **بنائیں** بٹن پر۔
5. میں **بنیادی ترتیبات** ٹیب پر، درج ذیل معلومات فراہم کریں:
   - **سبسکرپشن**: اپنی Azure سبسکرپشن منتخب کریں۔
   - **وسائل کا گروپ**: نیا وسائل کا گروپ بنائیں یا پہلے سے موجود گروپ منتخب کریں۔
   - **وسیلے کا نام**: اپنی سرچ سروس کے لیے ایک منفرد نام درج کریں۔
   - **علاقہ**: اپنے صارفین کے قریب ترین علاقہ منتخب کریں۔
   - **قیمت کا درجہ**: اپنی ضروریات کے مطابق قیمت کا درجہ منتخب کریں۔ آزمائش کے لیے آپ Free درجہ استعمال کر سکتے ہیں۔
6. کلک کریں **جائزہ لیں + بنائیں**.
7. ترتیبات کا جائزہ لیں اور کلک کریں **بنائیں** تاکہ سرچ سروس بنائی جا سکے۔

## مرحلہ 3: Foundry IQ کے ساتھ آغاز کریں (Azure AI Search)

1. تعیناتی مکمل ہونے کے بعد، Azure پورٹل میں اپنی سرچ سروس پر جائیں۔
2. سرچ سروس کے جائزہ پین میں، URL نقل کریں۔ یہ کچھ اس طرح دکھائی دینا چاہیے `https://<service-name>.search.windows.net`.
3. **(تجویز کردہ)** Microsoft Entra ID کے ساتھ کلید کے بغیر رسائی فعال کریں (RBAC) جیسا کہ نیچے مرحلہ 4 میں دکھایا گیا ہے — کسی کلید کی ضرورت نہیں۔ اس گائیڈ کے نمونے انڈیکس بناتے،/انڈیکس اپ ڈیٹ کرتے اور دستاویزات اپ لوڈ کرتے ہیں، جن کے لیے **Search Service Contributor** اور **Search Index Data Contributor** کردار درکار ہیں (یا، کلید پر مبنی توثیق کے لیے، **بنیادی ایڈمن کلید** — کوئری کلید نہیں)۔ صرف اس صورت میں جب آپ RBAC استعمال نہ کر سکیں، تو **ترتیبات > کلیدیں** پین کھولیں اور نقل کریں **بنیادی ایڈمن کلید**.
4. میں دیے گئے مراحل پر عمل کریں [فوری آغاز کی گائیڈ](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) صفحہ، تاکہ انڈیکس بنایا جا سکے، ڈیٹا اپ لوڈ کیا جا سکے اور تلاش کی جا سکے۔

## مرحلہ 4: Azure AI Search ٹولز استعمال کریں

Azure AI Search آپ کی تلاش کی صلاحیتوں کو بہتر بنانے کے لیے مختلف ٹولز کے ساتھ ضم ہوتا ہے۔ آپ جدید ترتیبات اور کارروائیوں کے لیے Azure CLI، Python SDK، .NET SDK اور دیگر ٹولز استعمال کر سکتے ہیں۔

### Azure CLI استعمال کرنا

1. یہاں دی گئی ہدایات پر عمل کرتے ہوئے Azure CLI انسٹال کریں [Azure CLI انسٹال کریں](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. اس کمانڈ کے ذریعے Azure CLI میں سائن ان کریں:

   ```bash
   az login
   ```
3. **(تجویز کردہ) Microsoft Entra ID کے ساتھ کلید کے بغیر رسائی فعال کریں (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    RBAC فعال ہونے پر، ذیل میں Python اور .NET SDK کے نمونے توثیق کے لیے استعمال کرتے ہیں `DefaultAzureCredential`، جو آپ کا استعمال کرتا ہے `az login` مقامی ترقی کے دوران سیشن — کسی ایڈمن کلید کی ضرورت نہیں۔ دیکھیں [کرداروں کے ذریعے Azure AI Search سے جڑیں](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(متبادل طریقہ) کلید پر مبنی توثیق** — صرف اس صورت میں جب آپ RBAC استعمال نہ کر سکیں، ایڈمن کلید بھی محفوظ کریں:

#### Azure AI Search کی مثال کے لیے اینڈ پوائنٹ اور API کلید دونوں کو ماحول کے متغیرات میں محفوظ کریں۔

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

    .NET نمونہ استعمال کرتا ہے `DefaultAzureCredential`، جو مقامی ترقی کے دوران آپ کے Azure CLI سائن اِن کو استعمال کر سکتا ہے `az login` سے۔

2. دیکھیں [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) متعین کردہ پیکجز، انڈیکس اسکیما، دستاویزات اپ لوڈ کرنے اور اختیاری کلید پر مبنی توثیق کے لیے۔

مزید تفصیلی معلومات کے لیے، درج ذیل دستاویزات دیکھیں:

- [Foundry IQ (Azure AI Search) سروس بنائیں](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Foundry IQ کے ساتھ آغاز کریں (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Foundry IQ (Azure AI Search) ایجنٹس کے لیے ٹول](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## نتیجہ

آپ نے Azure پورٹل استعمال کرتے ہوئے Azure AI Search کامیابی سے ترتیب دے لیا ہے اور ٹولز کو اس کے ساتھ ضم کر لیا ہے۔ اب آپ اپنے تلاش کے حل بہتر بنانے کے لیے Azure AI Search کی مزید جدید خصوصیات اور صلاحیتیں دریافت کر سکتے ہیں۔

مزید مدد کے لیے، ملاحظہ کریں [Foundry IQ (Azure AI Search) دستاویزات](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->