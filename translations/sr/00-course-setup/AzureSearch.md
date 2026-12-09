# Водич за подешавање услуге Foundry IQ (Azure AI Search)

Овај водич подешава услугу Azure AI Search и индекс за примере директне претраге у курсу. Тренутни назив производа је **Foundry IQ (Azure AI Search)**. Повезивање индекса као алатке којом управља Foundry агент засебна је интеграција; погледајте [водич за алатку Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Предуслови

Пре него што почнете, уверите се да имате следеће:

- Azure претплату. Ако немате Azure претплату, можете да направите бесплатан налог на страници [Бесплатан Azure налог](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## 1. корак: Креирање Azure налога за складиштење

1. Пратите ово упутство, [Креирање Azure налога за складиштење](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal), да бисте направили нови Azure налог за складиштење.
   **НАПОМЕНА**: Уверите се да је тип налога за складиштење Standard General Purpose V2.

## 2. корак: Креирање услуге Foundry IQ (Azure AI Search)

1. Пријавите се на [Azure портал](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. У левом окну за навигацију кликните на **Креирај ресурс**.
3. У поље за претрагу унесите „Azure AI Search“ и са листе резултата изаберите **Azure AI Search**.
4. Кликните на дугме **Креирај**.
5. На картици **Основно** унесите следеће информације:
   - **Претплата**: Изаберите своју Azure претплату.
   - **Група ресурса**: Направите нову групу ресурса или изаберите постојећу.
   - **Назив ресурса**: Унесите јединствен назив за услугу претраге.
   - **Регион**: Изаберите регион који је најближи вашим корисницима.
   - **Ценовни ниво**: Изаберите ценовни ниво који одговара вашим захтевима. За тестирање можете почети са бесплатним нивоом.
6. Кликните на **Прегледај + креирај**.
7. Прегледајте поставке и кликните на **Креирај** да бисте креирали услугу претраге.

## 3. корак: Почетак рада са услугом Foundry IQ (Azure AI Search)

1. Када се примена доврши, у Azure порталу отворите своју услугу претраге.
2. У окну са прегледом услуге претраге копирајте URL. Требало би да изгледа овако: `https://<service-name>.search.windows.net`.
3. **(Препоручено)** Омогућите приступ без кључа помоћу Microsoft Entra ID-а (RBAC), као што је приказано у 4. кораку у наставку — кључ није потребан. Примери у овом водичу креирају/ажурирају индексе и отпремају документе, што захтева улоге **Search Service Contributor** и **Search Index Data Contributor** (или, за потврду идентитета засновану на кључу, **примарни администраторски кључ** — не кључ упита). Само ако не можете да користите RBAC, отворите окно **Поставке > Кључеви** и копирајте **примарни администраторски кључ**.
4. Пратите кораке на страници [Водич за брзи почетак](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) да бисте креирали индекс, отпремили податке и извршили претрагу.

## 4. корак: Коришћење алатки Azure AI Search

Azure AI Search се интегрише са разним алаткама ради унапређења могућности претраге. За напредне конфигурације и операције можете да користите Azure CLI, Python SDK, .NET SDK и друге алатке.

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

    Када је RBAC омогућен, примери за Python и .NET SDK у наставку врше потврду идентитета помоћу `DefaultAzureCredential`, који током локалног развоја користи вашу сесију `az login` — администраторски кључ није потребан. Погледајте [Повезивање са услугом Azure AI Search помоћу улога](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Резервна опција) Потврда идентитета заснована на кључу** — само ако не можете да користите RBAC, сачувајте и администраторски кључ:

#### Чување крајње тачке и API кључа за Azure AI Search инстанцу у променљиве окружења.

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

    .NET пример користи `DefaultAzureCredential`, који током локалног развоја може да користи пријаву у Azure CLI из `az login`.

2. Погледајте [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) за закључане верзије пакета, шему индекса, отпремање докумената и опционалну потврду идентитета засновану на кључу.

Детаљније информације потражите у следећој документацији:

- [Креирање услуге Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Почетак рада са услугом Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Алатка Foundry IQ (Azure AI Search) за агенте](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Закључак

Успешно сте подесили Azure AI Search помоћу Azure портала и интегрисаних алатки. Сада можете да истражите напредније функције и могућности услуге Azure AI Search како бисте унапредили своја решења за претрагу.

За додатну помоћ посетите [документацију за Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->