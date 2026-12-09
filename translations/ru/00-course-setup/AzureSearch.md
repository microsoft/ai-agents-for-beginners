# Руководство по настройке Foundry IQ (Azure AI Search)

В этом руководстве настраиваются служба и индекс Azure AI Search для примеров прямого поиска в курсе. Текущее название продукта — **Foundry IQ (Azure AI Search)**. Подключение индекса в качестве управляемого инструмента агента Foundry — это отдельная интеграция; см. [руководство по инструменту Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Предварительные требования

Перед началом убедитесь, что у вас есть:

- Подписка Azure. Если у вас нет подписки Azure, вы можете создать бесплатную учетную запись на странице [Бесплатная учетная запись Azure](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## Шаг 1. Создание учетной записи хранения Azure

1. Следуйте этой инструкции: [Создание учетной записи хранения Azure](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal), чтобы создать новую учетную запись хранения Azure.
   **ПРИМЕЧАНИЕ**: Убедитесь, что для учетной записи хранения выбран тип «Стандартная общего назначения V2» (Standard General Purpose V2).

## Шаг 2. Создание службы Foundry IQ (Azure AI Search)

1. Войдите на [портал Azure](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. В области навигации слева нажмите **Создать ресурс**.
3. В поле поиска введите «Azure AI Search» и выберите **Azure AI Search** в списке результатов.
4. Нажмите кнопку **Создать**.
5. На вкладке **Основные сведения** укажите следующие данные:
   - **Подписка**: выберите свою подписку Azure.
   - **Группа ресурсов**: создайте новую группу ресурсов или выберите существующую.
   - **Имя ресурса**: введите уникальное имя службы поиска.
   - **Регион**: выберите регион, ближайший к вашим пользователям.
   - **Ценовая категория**: выберите категорию, соответствующую вашим требованиям. Для тестирования можно начать с бесплатной категории.
6. Нажмите **Проверить и создать**.
7. Проверьте параметры и нажмите **Создать**, чтобы создать службу поиска.

## Шаг 3. Начало работы с Foundry IQ (Azure AI Search)

1. После завершения развертывания перейдите к своей службе поиска на портале Azure.
2. В области обзора службы поиска скопируйте URL-адрес. Он должен выглядеть так: `https://<service-name>.search.windows.net`.
3. **(Рекомендуется)** Включите беспарольный доступ с помощью Microsoft Entra ID (RBAC), как описано ниже в шаге 4 — ключ не требуется. Примеры в этом руководстве создают и обновляют индексы, а также загружают документы, для чего требуются роли **Участник службы поиска** (Search Service Contributor) и **Участник данных индекса поиска** (Search Index Data Contributor) (или, при аутентификации на основе ключа, **первичный ключ администратора** — не ключ запроса). Если вы не можете использовать RBAC, откройте область **Параметры > Ключи** и скопируйте **первичный ключ администратора**.
4. Выполните действия, описанные на странице [Краткое руководство](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new), чтобы создать индекс, загрузить данные и выполнить поиск.

## Шаг 4. Использование средств Azure AI Search

Azure AI Search интегрируется с различными средствами, расширяющими возможности поиска. Для расширенной настройки и выполнения операций можно использовать Azure CLI, Python SDK, .NET SDK и другие средства.

### Использование Azure CLI

1. Установите Azure CLI, следуя инструкциям на странице [Установка Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. Войдите в Azure CLI с помощью команды:

   ```bash
   az login
   ```
3. **(Рекомендуется) Включите беспарольный доступ с помощью Microsoft Entra ID (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    При включенном RBAC приведенные ниже примеры для Python и .NET проходят аутентификацию с помощью `DefaultAzureCredential`, который использует ваш сеанс `az login` при локальной разработке — ключ администратора не требуется. См. [Подключение к Azure AI Search с помощью ролей](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Запасной вариант) Аутентификация на основе ключа** — только если вы не можете использовать RBAC, сохраните также ключ администратора:

#### Сохранение конечной точки и ключа API экземпляра Azure AI Search в переменных среды.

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

### Использование Python SDK

1. Установите клиентскую библиотеку Azure Cognitive Search и Azure Identity для Python:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. Используйте следующий код Python для создания индекса и загрузки документов:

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

### Использование .NET SDK

1. С помощью .NET 10 SDK выполните следующую команду, чтобы создать индекс и загрузить документы:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    В примере для .NET используется `DefaultAzureCredential`, который при локальной разработке может использовать вход в Azure CLI через `az login`.

2. См. [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs): там указаны закрепленные версии пакетов, схема индекса, загрузка документов и необязательная аутентификация на основе ключа.

Более подробную информацию см. в следующей документации:

- [Создание службы Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Начало работы с Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Инструмент Foundry IQ (Azure AI Search) для агентов](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Заключение

Вы успешно настроили Azure AI Search с помощью портала Azure и интегрированных средств. Теперь вы можете изучить более расширенные функции и возможности Azure AI Search, чтобы усовершенствовать свои решения для поиска.

Для получения дополнительной помощи посетите [документацию Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->