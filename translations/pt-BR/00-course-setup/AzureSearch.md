# Guia de configuração do Foundry IQ (Azure AI Search)

Este guia configura um serviço e um índice do Azure AI Search para os exemplos de pesquisa direta do curso. O nome atual do produto é **Foundry IQ (Azure AI Search)**. Conectar um índice como uma ferramenta gerenciada de agente do Foundry é uma integração separada; consulte o [guia da ferramenta Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Pré-requisitos

Antes de começar, verifique se você tem o seguinte:

- Uma assinatura do Azure. Se você não tiver uma assinatura do Azure, poderá criar uma conta gratuita em [Conta gratuita do Azure](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## Etapa 1: Criar uma conta de armazenamento do Azure

1. Siga estas instruções, [Criar uma conta de armazenamento do Azure](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal), para criar uma nova conta de armazenamento do Azure.
   **NOTE**: Certifique-se de que o tipo da conta de armazenamento seja Standard General Purpose V2.

## Etapa 2: Criar um serviço do Foundry IQ (Azure AI Search)

1. Entre no [portal do Azure](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. No painel de navegação à esquerda, clique em **Criar um recurso**.
3. Na caixa de pesquisa, digite "Azure AI Search" e selecione **Azure AI Search** na lista de resultados.
4. Clique no botão **Criar**.
5. Na guia **Noções básicas**, forneça as seguintes informações:
   - **Assinatura**: selecione sua assinatura do Azure.
   - **Grupo de recursos**: crie um novo grupo de recursos ou selecione um existente.
   - **Nome do recurso**: insira um nome exclusivo para seu serviço de pesquisa.
   - **Região**: selecione a região mais próxima dos seus usuários.
   - **Nível de preço**: escolha um nível de preço adequado às suas necessidades. Você pode começar com o nível Gratuito para testes.
6. Clique em **Examinar + criar**.
7. Revise as configurações e clique em **Criar** para criar o serviço de pesquisa.

## Etapa 3: Começar a usar o Foundry IQ (Azure AI Search)

1. Após a conclusão da implantação, navegue até seu serviço de pesquisa no portal do Azure.
2. No painel de visão geral do serviço de pesquisa, copie a URL. Ela deve ser semelhante a `https://<service-name>.search.windows.net`.
3. **(Recomendado)** Habilite o acesso sem chave com o Microsoft Entra ID (RBAC), conforme mostrado na Etapa 4 abaixo — nenhuma chave é necessária. Os exemplos deste guia criam/atualizam índices e carregam documentos, o que exige as funções **Search Service Contributor** e **Search Index Data Contributor** (ou, para autenticação baseada em chave, a **chave de administrador primária** — não a chave de consulta). Somente se você não puder usar o RBAC, abra o painel **Configurações > Chaves** e copie a **chave de administrador primária**.
4. Siga as etapas na página do [guia de início rápido](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) para criar um índice, carregar dados e realizar uma pesquisa.

## Etapa 4: Usar ferramentas do Azure AI Search

O Azure AI Search se integra a várias ferramentas para aprimorar seus recursos de pesquisa. Você pode usar a CLI do Azure, o SDK do Python, o SDK do .NET e outras ferramentas para configurações e operações avançadas.

### Usando a CLI do Azure

1. Instale a CLI do Azure seguindo as instruções em [Instalar a CLI do Azure](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. Entre na CLI do Azure usando o comando:

   ```bash
   az login
   ```
3. **(Recomendado) Habilite o acesso sem chave com o Microsoft Entra ID (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    Com o RBAC habilitado, os exemplos do SDK do Python e do .NET abaixo são autenticados com `DefaultAzureCredential`, que usa sua sessão `az login` durante o desenvolvimento local — nenhuma chave de administrador é necessária. Consulte [Conectar-se ao Azure AI Search usando funções](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Alternativa) Autenticação baseada em chave** — somente se você não puder usar o RBAC, armazene também a chave de administrador:

#### Armazene o ponto de extremidade e a chave de API da instância do Azure AI Search em variáveis de ambiente.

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

### Usando o SDK do Python

1. Instale a biblioteca cliente do Azure Cognitive Search e o Azure Identity para Python:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. Use o seguinte código Python para criar um índice e carregar documentos:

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

### Usando o SDK do .NET

1. Com o SDK do .NET 10, execute o seguinte comando para criar um índice e carregar documentos:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    O exemplo do .NET usa `DefaultAzureCredential`, que pode usar seu login da CLI do Azure de `az login` durante o desenvolvimento local.

2. Consulte [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) para ver os pacotes fixados, o esquema do índice, o carregamento de documentos e a autenticação opcional baseada em chave.

Para obter informações mais detalhadas, consulte a seguinte documentação:

- [Criar um serviço do Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Começar a usar o Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Ferramenta Foundry IQ (Azure AI Search) para agentes](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Conclusão

Você configurou com sucesso o Azure AI Search usando o portal do Azure e integrou ferramentas. Agora você pode explorar recursos e funcionalidades mais avançados do Azure AI Search para aprimorar suas soluções de pesquisa.

Para obter mais assistência, visite a [documentação do Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->