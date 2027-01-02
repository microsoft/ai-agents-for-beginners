# Foundry IQ (Azure AI Search) Водич за подешавање

Овај водич описује конфигурисање услуге Azure AI Search и индекса за примере директне претраге у курсу. Тренутни назив производа је **Foundry IQ (Azure AI Search)**. Повезивање индекса као управљаног алата агента Foundry посебна је интеграција; погледајте [водич за алатку Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Предуслови

Пре него што почнете, уверите се да имате следеће:

- Azure претплату. Ако немате Azure претплату, можете бесплатно да отворите налог на [Бесплатни Azure налог](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## 1. корак: Креирање Azure налога за складиште

1. Пратите ова упутства, [Креирање Azure налога за складиште](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal), да бисте креирали нови Azure налог за складиште.
   **НАПОМЕНА**: Уверите се да је тип налога за складиште Standard General Purpose V2.

## 2. корак: Креирање услуге Foundry IQ (Azure AI Search) услуге

1. Пријавите се на [Azure портал](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. У окну за навигацију са леве стране кликните на **Креирање ресурса**.
3. У поље за претрагу унесите „Azure AI Search“ и изаберите **Azure AI Search** са листе резултата.
4. Кликните на дугме **Креирај** .
5. На картици **Основно** унесите следеће информације:
   - **Претплата**: Изаберите Azure претплату.
   - **Група ресурса**: Креирајте нову групу ресурса или изаберите постојећу.
   - **Назив ресурса**: Унесите јединствени назив услуге претраге.
   - **Регион**: Изаберите регион који је најближи вашим корисницима.
   - **Ниво цена**: Изаберите ниво цена који одговара вашим захтевима. За тестирање можете да почнете са бесплатним нивоом.
6. Кликните на **Прегледај + креирај**.
7. Прегледајте подешавања и кликните на **Креирај** да бисте креирали услугу претраге.

## 3. корак: Први кораци са услугом Foundry IQ (Azure AI Search)

1. Када се примена заврши, идите на услугу претраге на Azure порталу.
2. У окну са прегледом услуге претраге копирајте URL. Требало би да изгледа овако `https://<service-name>.search.windows.net`.
3. **(Препоручено)** Омогућите приступ без кључа помоћу Microsoft Entra ID-а (RBAC) као што је приказано у 4. кораку у наставку — кључ није потребан. Примери у овом водичу креирају/и ажурирају индексе и отпремају документе, за шта су потребне улоге **Search Service Contributor** и **Search Index Data Contributor** или, за потврду идентитета помоћу кључа, улоге (примарног администраторског кључа **— а не кључа за упите** . Само ако не можете да користите RBAC, отворите окно)Подешавања **Кључеви > и копирајте** примарни администраторски кључ **.**.
4. Пратите кораке у [водичу за брзи почетак](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) да бисте креирали индекс, отпремили податке и извршили претрагу.

## 4. корак: Коришћење алатки Azure AI Search

Azure AI Search се интегрише са различитим алаткама да би побољшао могућности претраге. Можете да користите Azure CLI, Python SDK, .NET SDK и друге алатке за напредне конфигурације и операције.

### Коришћење Azure CLI-ја

1. Инсталирајте Azure CLI пратећи упутства на страници [Инсталирање Azure CLI-ја](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. Пријавите се у Azure CLI помоћу команде:

   ```bash
   az login
   ```
3. **(Препоручено) Омогућите приступ без кључа помоћу Microsoft Entra ID-а (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    Када је RBAC омогућен, примери за Python и .NET SDK у наставку потврђују идентитет помоћу `DefaultAzureCredential`, који користи вашу `az login` сесију током локалног развоја — администраторски кључ није потребан. Погледајте [Повезивање са Azure AI Search помоћу улога](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Резервна опција) Потврда идентитета помоћу кључа** — само ако не можете да користите RBAC, сачувајте и администраторски кључ:

#### Сачувајте крајњу тачку и API кључ за инстанцу Azure AI Search у променљиве окружења.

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

### Коришћење Python SDK-а

1. Инсталирајте библиотеку клијента Azure Cognitive Search и Azure Identity за Python:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. Користите следећи Python код да бисте креирали индекс и отпремили документе:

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

### Коришћење .NET SDK-а

1. Помоћу .NET 10 SDK-а покрените следећу команду да бисте креирали индекс и отпремили документе:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    Пример за .NET користи `DefaultAzureCredential`, који може да користи вашу пријаву у Azure CLI из `az login` током локалног развоја.

2. Погледајте [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) за пакете са одређеним верзијама, шему индекса, отпремање докумената и опциону потврду идентитета помоћу кључа.

За детаљније информације погледајте следећу документацију:

- [Креирање услуге Foundry IQ (Azure AI Search) услуге](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Први кораци са услугом Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Алатка Foundry IQ (Azure AI Search) за агенте](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Закључак

Успешно сте подесили Azure AI Search помоћу Azure портала и интегрисали алатке. Сада можете да истражите напредније функције и могућности услуге Azure AI Search да бисте побољшали решења за претрагу.

За додатну помоћ посетите [документацију за Foundry IQ (Azure AI Search) документацију](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->