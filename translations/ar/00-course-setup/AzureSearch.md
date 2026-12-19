# Foundry IQ (Azure AI Search) دليل الإعداد

يضبط هذا الدليل خدمة Azure AI Search وفهرسًا لأمثلة البحث المباشر في الدورة. والاسم الحالي للمنتج هو **Foundry IQ (Azure AI Search)**. إن ربط فهرس كأداة مُدارة لوكيل Foundry تكامل منفصل؛ راجع [دليل أداة Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## المتطلبات الأساسية

قبل البدء، تأكد من توفر ما يلي:

- اشتراك Azure. إذا لم يكن لديك اشتراك Azure، يمكنك إنشاء حساب مجاني من خلال [حساب Azure مجاني](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## الخطوة 1: إنشاء حساب تخزين Azure

1. اتبع هذه التعليمات، [إنشاء حساب تخزين Azure](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal)، لإنشاء حساب تخزين Azure جديد.
   **ملاحظة**: تأكد من أن نوع حساب التخزين هو Standard General Purpose V2.

## الخطوة 2: إنشاء خدمة (Azure AI Search) من Foundry IQ

1. سجّل الدخول إلى [مدخل Azure](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. في جزء التنقل الأيسر، انقر فوق **إنشاء مورد**.
3. في مربع البحث، اكتب «Azure AI Search» وحدد **Azure AI Search** من قائمة النتائج.
4. انقر فوق الزر **إنشاء** .
5. في علامة التبويب **الأساسيات** ، أدخل المعلومات التالية:
   - **الاشتراك**: حدد اشتراك Azure الخاص بك.
   - **مجموعة الموارد**: أنشئ مجموعة موارد جديدة أو حدد مجموعة موجودة.
   - **اسم المورد**: أدخل اسمًا فريدًا لخدمة البحث.
   - **المنطقة**: حدد المنطقة الأقرب إلى المستخدمين.
   - **مستوى التسعير**: اختر مستوى تسعير يناسب متطلباتك. يمكنك البدء بالمستوى المجاني للاختبار.
6. انقر فوق **مراجعة + إنشاء**.
7. راجع الإعدادات وانقر فوق **إنشاء** لإنشاء خدمة البحث.

## الخطوة 3: بدء استخدام (Azure AI Search)

1. بعد اكتمال النشر، انتقل إلى خدمة البحث في مدخل Azure.
2. في جزء نظرة عامة على خدمة البحث، انسخ عنوان URL. ويُفترض أن يبدو على النحو التالي `https://<service-name>.search.windows.net`.
3. **(موصى به)** فعّل الوصول دون مفاتيح باستخدام Microsoft Entra ID (عبر RBAC) كما هو موضح في الخطوة 4 أدناه — دون الحاجة إلى مفتاح. تنشئ الأمثلة الواردة في هذا الدليل/الفهارس وتحدّثها وتحمل المستندات، وهذا يتطلب أدوار **Search Service Contributor** و **Search Index Data Contributor** ، (أو، للمصادقة باستخدام مفتاح، **مفتاح المسؤول الأساسي** — وليس مفتاح الاستعلام). وإذا تعذر عليك استخدام RBAC فقط، فافتح جزء **الإعدادات > المفاتيح** وانسخ **مفتاح المسؤول الأساسي**.
4. اتبع الخطوات الواردة في صفحة [دليل البدء السريع](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) لإنشاء فهرس وتحميل البيانات وإجراء بحث.

## الخطوة 4: استخدام أدوات Azure AI Search

يتكامل Azure AI Search مع أدوات متنوعة لتحسين إمكانات البحث لديك. يمكنك استخدام Azure CLI وPython SDK و.NET SDK وغيرها من الأدوات لإجراء تكوينات وعمليات متقدمة.

### استخدام Azure CLI

1. ثبّت Azure CLI باتباع التعليمات الواردة في [تثبيت Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. سجّل الدخول إلى Azure CLI باستخدام الأمر:

   ```bash
   az login
   ```
3. **(موصى به) فعّل الوصول دون مفاتيح باستخدام Microsoft Entra ID (عبر RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    عند تفعيل RBAC، تستخدم أمثلة Python و.NET الواردة أدناه للمصادقة `DefaultAzureCredential`، الذي يستخدم `az login` جلسة العمل أثناء التطوير المحلي — دون الحاجة إلى مفتاح مسؤول. راجع [الاتصال بـ Azure AI Search باستخدام الأدوار](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(بديل) المصادقة باستخدام مفتاح** — لا تستخدم هذا إلا إذا تعذر عليك استخدام RBAC، واحفظ مفتاح المسؤول أيضًا:

#### احفظ كلًا من نقطة النهاية ومفتاح API الخاصين بمثيل Azure AI Search في متغيرات البيئة.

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

### استخدام Python SDK

1. ثبّت مكتبة عميل Azure Cognitive Search وAzure Identity لـ Python:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. استخدم شيفرة Python التالية لإنشاء فهرس وتحميل المستندات:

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

### استخدام .NET SDK

1. باستخدام .NET 10 SDK، شغّل الأمر التالي لإنشاء فهرس وتحميل المستندات:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    يستخدم نموذج .NET `DefaultAzureCredential`، ويمكنه استخدام تسجيل دخولك إلى Azure CLI من `az login` أثناء التطوير المحلي.

2. راجع [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) للاطّلاع على الحزم المحددة ومخطط الفهرس وتحميل المستندات والمصادقة الاختيارية باستخدام مفتاح.

لمزيد من المعلومات التفصيلية، راجع الوثائق التالية:

- [إنشاء خدمة (Azure AI Search) من Foundry IQ](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [بدء استخدام (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [أداة (Azure AI Search) من Foundry IQ للوكلاء](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## الخلاصة

لقد أعددت Azure AI Search بنجاح باستخدام مدخل Azure ودمجت الأدوات. يمكنك الآن استكشاف المزيد من الميزات والإمكانات المتقدمة في Azure AI Search لتحسين حلول البحث لديك.

للحصول على مزيد من المساعدة، تفضل بزيارة [وثائق (Azure AI Search) من Foundry IQ](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->