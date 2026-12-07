# Foundry IQ (Azure AI Search) 설정 가이드

이 가이드에서는 과정의 직접 검색 예제를 위해 Azure AI Search 서비스와 인덱스를 구성합니다. 현재 제품 이름은 <strong>Foundry IQ (Azure AI Search)</strong>입니다. 인덱스를 관리형 Foundry 에이전트 도구로 연결하는 것은 별도의 통합입니다. [Foundry IQ 도구 가이드](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)를 참조하세요.

## 사전 요구 사항

시작하기 전에 다음 항목이 있는지 확인하세요.

- Azure 구독. Azure 구독이 없는 경우 [Azure 무료 계정](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691)에서 무료 계정을 만들 수 있습니다.

## 1단계: Azure Storage 계정 만들기

1. [Azure Storage 계정 만들기](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal)의 지침에 따라 새 Azure Storage 계정을 만듭니다.
   <strong>참고</strong>: Storage 계정 유형이 Standard General Purpose V2인지 확인하세요.

## 2단계: Foundry IQ (Azure AI Search) 서비스 만들기

1. [Azure 포털](https://portal.azure.com/?wt.mc_id=studentamb_258691)에 로그인합니다.
2. 왼쪽 탐색 창에서 <strong>리소스 만들기</strong>를 클릭합니다.
3. 검색 상자에 "Azure AI Search"를 입력하고 결과 목록에서 <strong>Azure AI Search</strong>를 선택합니다.
4. <strong>만들기</strong> 버튼을 클릭합니다.
5. **기본 사항** 탭에서 다음 정보를 입력합니다.
   - <strong>구독</strong>: Azure 구독을 선택합니다.
   - **리소스 그룹**: 새 리소스 그룹을 만들거나 기존 리소스 그룹을 선택합니다.
   - **리소스 이름**: 검색 서비스의 고유한 이름을 입력합니다.
   - <strong>지역</strong>: 사용자와 가장 가까운 지역을 선택합니다.
   - **가격 책정 계층**: 요구 사항에 적합한 가격 책정 계층을 선택합니다. 테스트를 위해 무료 계층으로 시작할 수 있습니다.
6. <strong>검토 + 만들기</strong>를 클릭합니다.
7. 설정을 검토한 다음 <strong>만들기</strong>를 클릭하여 검색 서비스를 만듭니다.

## 3단계: Foundry IQ (Azure AI Search) 시작하기

1. 배포가 완료되면 Azure 포털에서 검색 서비스로 이동합니다.
2. 검색 서비스 개요 창에서 URL을 복사합니다. 다음과 같은 형식이어야 합니다: `https://<service-name>.search.windows.net`.
3. **(권장)** 아래 4단계에 표시된 것처럼 Microsoft Entra ID(RBAC)를 사용하여 키 없는 액세스를 사용하도록 설정합니다. 키가 필요하지 않습니다. 이 가이드의 샘플은 인덱스를 만들고 업데이트하고 문서를 업로드하므로 **Search Service Contributor** 및 **Search Index Data Contributor** 역할이 필요합니다(키 기반 인증을 사용하는 경우에는 쿼리 키가 아닌 <strong>기본 관리자 키</strong>가 필요합니다). RBAC를 사용할 수 없는 경우에만 **설정 > 키** 창을 열고 <strong>기본 관리자 키</strong>를 복사합니다.
4. [빠른 시작 가이드](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) 페이지의 단계에 따라 인덱스를 만들고, 데이터를 업로드하고, 검색을 수행합니다.

## 4단계: Azure AI Search 도구 사용하기

Azure AI Search는 검색 기능을 향상하기 위해 다양한 도구와 통합됩니다. 고급 구성 및 작업을 위해 Azure CLI, Python SDK, .NET SDK 및 기타 도구를 사용할 수 있습니다.

### Azure CLI 사용하기

1. [Azure CLI 설치](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691)의 지침에 따라 Azure CLI를 설치합니다.
2. 다음 명령을 사용하여 Azure CLI에 로그인합니다.

   ```bash
   az login
   ```
3. **(권장) Microsoft Entra ID(RBAC)를 사용하여 키 없는 액세스를 사용하도록 설정합니다.**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    RBAC를 사용하도록 설정하면 아래의 Python 및 .NET SDK 샘플은 `DefaultAzureCredential`을 사용해 인증합니다. 이 방식은 로컬 개발 중에 `az login` 세션을 사용하므로 관리자 키가 필요하지 않습니다. [역할을 사용하여 Azure AI Search에 연결](https://learn.microsoft.com/azure/search/search-security-rbac)을 참조하세요.

4. **(대체 방법) 키 기반 인증** — RBAC를 사용할 수 없는 경우에만 관리자 키도 저장합니다.

#### Azure AI Search 인스턴스의 엔드포인트와 API 키를 환경 변수에 모두 저장합니다.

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

### Python SDK 사용하기

1. Azure Cognitive Search 클라이언트 라이브러리와 Python용 Azure Identity를 설치합니다.

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. 다음 Python 코드를 사용하여 인덱스를 만들고 문서를 업로드합니다.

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

### .NET SDK 사용하기

1. .NET 10 SDK를 사용하여 다음 명령을 실행하면 인덱스가 만들어지고 문서가 업로드됩니다.

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    .NET 샘플은 `DefaultAzureCredential`을 사용합니다. 이 방식은 로컬 개발 중에 `az login`의 Azure CLI 로그인을 사용할 수 있습니다.

2. 고정된 패키지, 인덱스 스키마, 문서 업로드 및 선택적 키 기반 인증은 [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs)를 참조하세요.

자세한 내용은 다음 문서를 참조하세요.

- [Foundry IQ (Azure AI Search) 서비스 만들기](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Foundry IQ (Azure AI Search) 시작하기](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [에이전트용 Foundry IQ (Azure AI Search) 도구](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## 결론

Azure 포털과 통합 도구를 사용하여 Azure AI Search를 성공적으로 설정했습니다. 이제 Azure AI Search의 고급 기능을 살펴보고 검색 솔루션을 향상할 수 있습니다.

추가 지원이 필요하면 [Foundry IQ (Azure AI Search) 문서](https://learn.microsoft.com/azure/search/)를 방문하세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->