# راهنمای راه‌اندازی Foundry IQ (Azure AI Search)

این راهنما یک سرویس و نمایهٔ Azure AI Search را برای نمونه‌های جست‌وجوی مستقیم دوره پیکربندی می‌کند. نام فعلی محصول **Foundry IQ (Azure AI Search)** است. اتصال یک نمایه به‌عنوان ابزار مدیریت‌شدهٔ عامل Foundry، یکپارچه‌سازی جداگانه‌ای است؛ به [راهنمای ابزار Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search) مراجعه کنید.

## پیش‌نیازها

پیش از شروع، مطمئن شوید موارد زیر را دارید:

- یک اشتراک Azure. اگر اشتراک Azure ندارید، می‌توانید در [حساب رایگان Azure](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691) یک حساب رایگان ایجاد کنید.

## مرحلهٔ ۱: ایجاد یک حساب ذخیره‌سازی Azure

1. برای ایجاد یک حساب ذخیره‌سازی جدید Azure، دستورالعمل [ایجاد یک حساب ذخیره‌سازی Azure](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal) را دنبال کنید.
   **توجه**: مطمئن شوید که نوع حساب ذخیره‌سازی Standard General Purpose V2 باشد.

## مرحلهٔ ۲: ایجاد یک سرویس Foundry IQ (Azure AI Search)

1. به [درگاه Azure](https://portal.azure.com/?wt.mc_id=studentamb_258691) وارد شوید.
2. در پنل پیمایش سمت چپ، روی **ایجاد منبع** کلیک کنید.
3. در کادر جست‌وجو، «Azure AI Search» را وارد کنید و از فهرست نتایج، **Azure AI Search** را انتخاب کنید.
4. روی دکمهٔ **ایجاد** کلیک کنید.
5. در زبانهٔ **مبانی**، اطلاعات زیر را وارد کنید:
   - **اشتراک**: اشتراک Azure خود را انتخاب کنید.
   - **گروه منابع**: یک گروه منابع جدید ایجاد کنید یا گروهی موجود را انتخاب کنید.
   - **نام منبع**: یک نام منحصربه‌فرد برای سرویس جست‌وجوی خود وارد کنید.
   - **منطقه**: منطقه‌ای را انتخاب کنید که به کاربران شما نزدیک‌تر است.
   - **ردهٔ قیمت‌گذاری**: ردهٔ قیمت‌گذاری متناسب با نیازهای خود را انتخاب کنید. برای آزمایش می‌توانید با ردهٔ رایگان شروع کنید.
6. روی **بازبینی + ایجاد** کلیک کنید.
7. تنظیمات را بازبینی کنید و برای ایجاد سرویس جست‌وجو روی **ایجاد** کلیک کنید.

## مرحلهٔ ۳: شروع به کار با Foundry IQ (Azure AI Search)

1. پس از تکمیل استقرار، در درگاه Azure به سرویس جست‌وجوی خود بروید.
2. در پنل نمای کلی سرویس جست‌وجو، نشانی اینترنتی را کپی کنید. باید چیزی شبیه به `https://<service-name>.search.windows.net` باشد.
3. **(پیشنهادی)** همان‌طور که در مرحلهٔ ۴ زیر نشان داده شده است، دسترسی بدون کلید را با Microsoft Entra ID (RBAC) فعال کنید — نیازی به کلید نیست. نمونه‌های این راهنما نمایه‌ها را ایجاد/به‌روزرسانی و اسناد را بارگذاری می‌کنند؛ این کارها به نقش‌های **Search Service Contributor** و **Search Index Data Contributor** نیاز دارند (یا برای احراز هویت مبتنی بر کلید، به **کلید اصلی مدیر** — نه کلید جست‌وجو). فقط اگر نمی‌توانید از RBAC استفاده کنید، پنل **تنظیمات > کلیدها** را باز کنید و **کلید اصلی مدیر** را کپی کنید.
4. برای ایجاد نمایه، بارگذاری داده‌ها و انجام جست‌وجو، مراحل صفحهٔ [راهنمای شروع سریع](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) را دنبال کنید.

## مرحلهٔ ۴: استفاده از ابزارهای Azure AI Search

Azure AI Search با ابزارهای گوناگونی یکپارچه می‌شود تا قابلیت‌های جست‌وجوی شما را بهبود دهد. برای پیکربندی‌ها و عملیات پیشرفته می‌توانید از Azure CLI، ‏Python SDK، ‏.NET SDK و ابزارهای دیگر استفاده کنید.

### استفاده از Azure CLI

1. با دنبال‌کردن دستورالعمل‌های [نصب Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691)، ‏Azure CLI را نصب کنید.
2. با استفاده از دستور زیر به Azure CLI وارد شوید:

   ```bash
   az login
   ```
3. **(پیشنهادی) دسترسی بدون کلید را با Microsoft Entra ID (RBAC) فعال کنید:**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    با فعال‌بودن RBAC، نمونه‌های Python و .NET زیر با `DefaultAzureCredential` احراز هویت می‌شوند؛ این روش در زمان توسعهٔ محلی از نشست `az login` شما استفاده می‌کند و نیازی به کلید مدیر ندارد. به [اتصال به Azure AI Search با استفاده از نقش‌ها](https://learn.microsoft.com/azure/search/search-security-rbac) مراجعه کنید.

4. **(جایگزین) احراز هویت مبتنی بر کلید** — فقط اگر نمی‌توانید از RBAC استفاده کنید، کلید مدیر را نیز ذخیره کنید:

#### ذخیرهٔ نقطهٔ پایانی و کلید API نمونهٔ Azure AI Search در متغیرهای محیطی.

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

### استفاده از Python SDK

1. کتابخانهٔ کلاینت Azure Cognitive Search و Azure Identity را برای Python نصب کنید:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. از کد Python زیر برای ایجاد یک نمایه و بارگذاری اسناد استفاده کنید:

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

### استفاده از .NET SDK

1. با .NET 10 SDK، دستور زیر را برای ایجاد یک نمایه و بارگذاری اسناد اجرا کنید:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    نمونهٔ .NET از `DefaultAzureCredential` استفاده می‌کند که هنگام توسعهٔ محلی می‌تواند از ورود شما به Azure CLI در `az login` استفاده کند.

2. برای مشاهدهٔ بسته‌های تثبیت‌شده، طرح‌وارهٔ نمایه، بارگذاری اسناد و احراز هویت اختیاری مبتنی بر کلید، به [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) مراجعه کنید.

برای اطلاعات دقیق‌تر، به مستندات زیر مراجعه کنید:

- [ایجاد یک سرویس Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [شروع به کار با Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [ابزار Foundry IQ (Azure AI Search) برای عامل‌ها](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## نتیجه‌گیری

شما با موفقیت Azure AI Search را با استفاده از درگاه Azure و ابزارهای یکپارچه راه‌اندازی کرده‌اید. اکنون می‌توانید قابلیت‌ها و ویژگی‌های پیشرفته‌تر Azure AI Search را بررسی کنید تا راهکارهای جست‌وجوی خود را بهبود دهید.

برای دریافت راهنمایی بیشتر، به [مستندات Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/) مراجعه کنید.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->