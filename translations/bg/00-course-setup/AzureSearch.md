# Foundry IQ (Azure AI Search) Ръководство за настройка

Това ръководство описва конфигурирането на услуга и индекс на Azure AI Search за примерите в курса за директно търсене. Текущото име на продукта е **Foundry IQ (Azure AI Search)**. Свързването на индекс като управляван инструмент за агент на Foundry е отделна интеграция; вижте [Ръководството за инструмента Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Предварителни изисквания

Преди да започнете, уверете се, че разполагате със следното:

- Абонамент за Azure. Ако нямате абонамент за Azure, можете да създадете безплатен акаунт на [Безплатен акаунт в Azure](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## Стъпка 1: Създаване на акаунт за съхранение в Azure

1. Следвайте тези инструкции, [Създаване на акаунт за съхранение в Azure](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal), за да създадете нов акаунт за съхранение в Azure.
   **ЗАБЕЛЕЖКА**: Уверете се, че типът на акаунта за съхранение е Standard General Purpose V2.

## Стъпка 2: Създаване на Foundry IQ (Azure AI Search) услуга

1. Влезте в [портала на Azure](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. В навигационния панел вляво щракнете върху **Създаване на ресурс**.
3. В полето за търсене въведете „Azure AI Search“ и изберете **Azure AI Search** от списъка с резултати.
4. Щракнете върху **Създаване** бутона.
5. В раздела **Основни параметри** въведете следната информация:
   - **Абонамент**: Изберете абонамента си за Azure.
   - **Група ресурси**: Създайте нова група ресурси или изберете съществуваща.
   - **Име на ресурс**: Въведете уникално име за услугата си за търсене.
   - **Регион**: Изберете региона, който е най-близо до потребителите ви.
   - **Ценови план**: Изберете ценови план, който отговаря на изискванията ви. За тестване можете да започнете с безплатния план.
6. Щракнете върху **Преглед + създаване**.
7. Прегледайте настройките и щракнете върху **Създаване** за да създадете услугата за търсене.

## Стъпка 3: Първи стъпки с Foundry IQ (Azure AI Search)

1. След като разполагането приключи, отворете услугата си за търсене в портала на Azure.
2. В панела за общ преглед на услугата за търсене копирайте URL адреса. Той трябва да изглежда така `https://<service-name>.search.windows.net`.
3. **(Препоръчително)** Активирайте достъп без ключ с Microsoft Entra ID (RBAC) както е показано в Стъпка 4 по-долу — не е необходим ключ. Примерите в това ръководство създават и/актуализират индекси и качват документи, за което са необходими ролите **Сътрудник на услугата за търсене** и **Сътрудник на данните в индекса за търсене** или ролите (или, при удостоверяване с ключ, **първичният ключ на администратора** — не ключът за заявки). Само ако не можете да използвате RBAC, отворете панела **Настройки > Ключове** и копирайте **първичния ключ на администратора**.
4. Следвайте стъпките в [ръководството за бърз старт](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) за да създадете индекс, качите данни и извършите търсене.

## Стъпка 4: Използване на инструментите на Azure AI Search

Azure AI Search се интегрира с различни инструменти, за да подобри възможностите ви за търсене. Можете да използвате Azure CLI, Python SDK, .NET SDK и други инструменти за разширени конфигурации и операции.

### Използване на Azure CLI

1. Инсталирайте Azure CLI, като следвате инструкциите на [Инсталиране на Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. Влезте в Azure CLI с командата:

   ```bash
   az login
   ```
3. **(Препоръчително) Активирайте достъп без ключ с Microsoft Entra ID (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    Когато е активиран RBAC, примерите за Python и .NET SDK по-долу се удостоверяват с `DefaultAzureCredential`, който използва вашата `az login` сесия по време на локалната разработка — не е необходим ключ на администратора. Вижте [Свързване към Azure AI Search с помощта на роли](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Резервен вариант) Удостоверяване чрез ключ** — съхранявайте и ключа на администратора само ако не можете да използвате RBAC:

#### Съхранете крайната точка и ключа на API за екземпляра на Azure AI Search в променливи на средата.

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

### Използване на Python SDK

1. Инсталирайте клиентската библиотека Azure Cognitive Search и Azure Identity за Python:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. Използвайте следния код на Python, за да създадете индекс и да качите документи:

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

### Използване на .NET SDK

1. С .NET 10 SDK изпълнете следната команда, за да създадете индекс и да качите документи:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    Примерът за .NET използва `DefaultAzureCredential`, който може да използва вашето влизане в Azure CLI от `az login` по време на локалната разработка.

2. Вижте [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) за фиксираните версии на пакетите, схемата на индекса, качването на документи и незадължителното удостоверяване с ключ.

За по-подробна информация вижте следната документация:

- [Създаване на услуга Foundry IQ (Azure AI Search) услуга](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Първи стъпки с Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Foundry IQ (Azure AI Search) инструмент за агенти](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Заключение

Успешно настроихте Azure AI Search с помощта на портала на Azure и интегрирахте инструменти. Вече можете да разгледате по-разширените функции и възможности на Azure AI Search, за да подобрите решенията си за търсене.

За допълнителна помощ посетете [Foundry IQ (Azure AI Search) документацията](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->