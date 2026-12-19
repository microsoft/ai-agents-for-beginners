# Foundry IQ (Azure AI Search) راهنمای راه‌اندازی

این راهنما یک سرویس و شاخص Azure AI Search را برای نمونه‌های جست‌وجوی مستقیم دوره پیکربندی می‌کند. نام فعلی محصول **Foundry IQ (Azure AI Search)**. اتصال یک شاخص به‌عنوان ابزار مدیریت‌شدهٔ عامل Foundry، یکپارچه‌سازی جداگانه‌ای است؛ به [راهنمای ابزار Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## پیش‌نیازها

پیش از شروع، مطمئن شوید موارد زیر را در اختیار دارید:

- اشتراک Azure. اگر اشتراک Azure ندارید، می‌توانید در [حساب رایگان Azure](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## مرحلهٔ ۱: ایجاد یک حساب ذخیره‌سازی Azure

1. برای ایجاد یک حساب ذخیره‌سازی Azure جدید، این دستورالعمل را دنبال کنید: [ایجاد حساب ذخیره‌سازی Azure](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal).
   **توجه**: مطمئن شوید نوع حساب ذخیره‌سازی Standard General Purpose V2 باشد.

## مرحلهٔ ۲: ایجاد یک سرویس (Azure AI Search) با Foundry IQ

1. وارد [پورتال Azure](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. در پنل پیمایش سمت چپ، روی **ایجاد منبع**.
3. در کادر جست‌وجو، «Azure AI Search» را وارد کنید و از فهرست نتایج، **Azure AI Search** را انتخاب کنید.
4. روی دکمهٔ **ایجاد** کلیک کنید.
5. در زبانهٔ **مبانی** اطلاعات زیر را وارد کنید:
   - **اشتراک**: اشتراک Azure خود را انتخاب کنید.
   - **گروه منابع**: یک گروه منابع جدید ایجاد کنید یا گروهی موجود را انتخاب کنید.
   - **نام منبع**: یک نام منحصربه‌فرد برای سرویس جست‌وجوی خود وارد کنید.
   - **منطقه**: منطقه‌ای را انتخاب کنید که به کاربران شما نزدیک‌تر است.
   - **ردهٔ قیمت‌گذاری**: ردهٔ قیمت‌گذاری متناسب با نیازهای خود را انتخاب کنید. برای آزمایش می‌توانید از ردهٔ رایگان شروع کنید.
6. روی **بازبینی + ایجاد**.
7. تنظیمات را بازبینی کنید و روی **ایجاد** کلیک کنید تا سرویس جست‌وجو ایجاد شود.

## مرحلهٔ ۳: شروع به کار با (Azure AI Search)

1. پس از تکمیل استقرار، در پورتال Azure به سرویس جست‌وجوی خود بروید.
2. در پنل نمای کلی سرویس جست‌وجو، نشانی اینترنتی را کپی کنید. قالب آن باید شبیه این باشد: `https://<service-name>.search.windows.net`.
3. **(پیشنهاد می‌شود)** دسترسی بدون کلید را با Microsoft Entra ID فعال کنید (RBAC) همان‌طور که در مرحلهٔ ۴ در ادامه نشان داده شده است — نیازی به کلید نیست. نمونه‌های این راهنما شاخص‌ها را ایجاد/و به‌روزرسانی می‌کنند و اسناد را بارگذاری می‌کنند؛ این کارها به نقش‌های **Search Service Contributor** و **Search Index Data Contributor** نیاز دارند (یا برای احراز هویت مبتنی بر کلید، به **کلید اصلی مدیر** نیاز دارید — نه کلید پرس‌وجو). فقط اگر نمی‌توانید از RBAC استفاده کنید، پنل **تنظیمات > کلیدها** را باز کنید و **کلید اصلی مدیر**.
4. مراحل صفحهٔ [راهنمای شروع سریع](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) را برای ایجاد شاخص، بارگذاری داده‌ها و اجرای جست‌وجو دنبال کنید.

## مرحلهٔ ۴: استفاده از ابزارهای Azure AI Search

Azure AI Search با ابزارهای مختلفی یکپارچه می‌شود تا قابلیت‌های جست‌وجوی شما را افزایش دهد. برای پیکربندی‌ها و عملیات پیشرفته می‌توانید از Azure CLI، ‏Python SDK، ‏.NET SDK و ابزارهای دیگر استفاده کنید.

### استفاده از Azure CLI

1. با دنبال کردن دستورالعمل‌های [نصب Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. ، با استفاده از این فرمان به Azure CLI وارد شوید:

   ```bash
   az login
   ```
3. **(پیشنهاد می‌شود) دسترسی بدون کلید را با Microsoft Entra ID فعال کنید (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    با فعال بودن RBAC، نمونه‌های Python و .NET در ادامه با استفاده از `DefaultAzureCredential`احراز هویت می‌کنند؛ این احراز هویت از `az login` نشست شما در حین توسعهٔ محلی استفاده می‌کند — نیازی به کلید مدیر نیست. به [اتصال به Azure AI Search با استفاده از نقش‌ها](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(روش جایگزین) احراز هویت مبتنی بر کلید** — فقط اگر نمی‌توانید از RBAC استفاده کنید، کلید مدیر را نیز ذخیره کنید:

#### هر دو موردِ نقطهٔ پایانی و کلید API مربوط به نمونهٔ Azure AI Search را در متغیرهای محیطی ذخیره کنید.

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

2. برای ایجاد شاخص و بارگذاری اسناد، از کد Python زیر استفاده کنید:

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

1. با .NET 10 SDK، فرمان زیر را برای ایجاد شاخص و بارگذاری اسناد اجرا کنید:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    نمونهٔ .NET از `DefaultAzureCredential`استفاده می‌کند که می‌تواند در حین توسعهٔ محلی از ورود شما به Azure CLI از طریق `az login` استفاده کند.

2. برای [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) و مشاهدهٔ بسته‌های تثبیت‌شده، شِمای شاخص، بارگذاری اسناد و احراز هویت اختیاری مبتنی بر کلید، مراجعه کنید.

برای اطلاعات دقیق‌تر، به مستندات زیر مراجعه کنید:

- [ایجاد یک سرویس (Azure AI Search) با Foundry IQ](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [شروع به کار با (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [ابزار (Azure AI Search) برای عامل‌ها](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## جمع‌بندی

با موفقیت Azure AI Search را از طریق پورتال Azure راه‌اندازی کرده و ابزارها را یکپارچه کرده‌اید. اکنون می‌توانید قابلیت‌ها و ویژگی‌های پیشرفته‌تر Azure AI Search را برای بهبود راهکارهای جست‌وجوی خود بررسی کنید.

برای دریافت راهنمایی بیشتر، به [Foundry IQ (Azure AI Search) مستندات](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->