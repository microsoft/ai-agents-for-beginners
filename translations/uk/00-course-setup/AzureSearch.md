# Посібник із налаштування Foundry IQ (Azure AI Search)

У цьому посібнику налаштовується служба Azure AI Search та індекс для прикладів прямого пошуку в курсі. Поточна назва продукту — **Foundry IQ (Azure AI Search)**. Підключення індексу як керованого інструмента агента Foundry — це окрема інтеграція; див. [посібник з інструмента Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Попередні вимоги

Перш ніж почати, переконайтеся, що маєте таке:

- Підписка Azure. Якщо у вас немає підписки Azure, створіть безкоштовний обліковий запис на сторінці [Безкоштовний обліковий запис Azure](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## Крок 1: Створення облікового запису сховища Azure

1. Виконайте інструкції зі сторінки [Створення облікового запису сховища Azure](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal), щоб створити новий обліковий запис сховища Azure.
   **ПРИМІТКА**: Переконайтеся, що тип облікового запису сховища — Standard General Purpose V2.

## Крок 2: Створення служби Foundry IQ (Azure AI Search)

1. Увійдіть на [портал Azure](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. На панелі навігації ліворуч натисніть **Створити ресурс**.
3. У полі пошуку введіть "Azure AI Search" і виберіть **Azure AI Search** зі списку результатів.
4. Натисніть кнопку **Створити**.
5. На вкладці **Основні відомості** вкажіть таку інформацію:
   - **Підписка**: Виберіть свою підписку Azure.
   - **Група ресурсів**: Створіть нову групу ресурсів або виберіть наявну.
   - **Ім'я ресурсу**: Введіть унікальне ім'я для служби пошуку.
   - **Регіон**: Виберіть регіон, найближчий до ваших користувачів.
   - **Ціновий рівень**: Виберіть ціновий рівень, що відповідає вашим вимогам. Для тестування можна почати з безкоштовного рівня.
6. Натисніть **Переглянути й створити**.
7. Перевірте параметри й натисніть **Створити**, щоб створити службу пошуку.

## Крок 3: Початок роботи з Foundry IQ (Azure AI Search)

1. Після завершення розгортання перейдіть до служби пошуку на порталі Azure.
2. На панелі огляду служби пошуку скопіюйте URL-адресу. Вона має виглядати так: `https://<service-name>.search.windows.net`.
3. **(Рекомендовано)** Увімкніть доступ без ключа за допомогою Microsoft Entra ID (RBAC), як показано нижче в кроці 4 — ключ не потрібен. Зразки в цьому посібнику створюють/оновлюють індекси та передають документи, для чого потрібні ролі **Search Service Contributor** і **Search Index Data Contributor** (або, для автентифікації на основі ключа, **первинний ключ адміністратора** — не ключ запиту). Лише якщо ви не можете використовувати RBAC, відкрийте панель **Параметри > Ключі** та скопіюйте **первинний ключ адміністратора**.
4. Виконайте кроки на сторінці [Посібника з короткого початку роботи](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new), щоб створити індекс, передати дані та виконати пошук.

## Крок 4: Використання інструментів Azure AI Search

Azure AI Search інтегрується з різними інструментами, щоб розширити можливості пошуку. Для розширеного налаштування й операцій можна використовувати Azure CLI, Python SDK, .NET SDK та інші інструменти.

### Використання Azure CLI

1. Установіть Azure CLI, дотримуючись інструкцій на сторінці [Установлення Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. Увійдіть в Azure CLI за допомогою команди:

   ```bash
   az login
   ```
3. **(Рекомендовано) Увімкніть доступ без ключа за допомогою Microsoft Entra ID (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    Якщо RBAC увімкнено, наведені нижче зразки для Python і .NET автентифікуються за допомогою `DefaultAzureCredential`, який використовує ваш сеанс `az login` під час локальної розробки — ключ адміністратора не потрібен. Див. [Підключення до Azure AI Search за допомогою ролей](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Запасний варіант) Автентифікація на основі ключа** — лише якщо ви не можете використовувати RBAC, також збережіть ключ адміністратора:

#### Збережіть кінцеву точку та ключ API екземпляра Azure AI Search у змінних середовища.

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

### Використання Python SDK

1. Установіть клієнтську бібліотеку Azure Cognitive Search і Azure Identity для Python:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. Скористайтеся наведеним нижче кодом Python, щоб створити індекс і передати документи:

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

### Використання .NET SDK

1. За допомогою .NET 10 SDK виконайте наведену нижче команду, щоб створити індекс і передати документи:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    У зразку .NET використовується `DefaultAzureCredential`, який може використовувати ваш вхід в Azure CLI з `az login` під час локальної розробки.

2. Див. [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs), щоб ознайомитися із закріпленими пакетами, схемою індексу, передаванням документів і необов'язковою автентифікацією на основі ключа.

Докладніші відомості див. у такій документації:

- [Створення служби Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Початок роботи з Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Інструмент Foundry IQ (Azure AI Search) для агентів](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Висновок

Ви успішно налаштували Azure AI Search за допомогою порталу Azure та інтегрованих інструментів. Тепер можна дослідити додаткові функції та можливості Azure AI Search, щоб удосконалити свої пошукові рішення.

Щоб отримати додаткову допомогу, відвідайте [документацію Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->