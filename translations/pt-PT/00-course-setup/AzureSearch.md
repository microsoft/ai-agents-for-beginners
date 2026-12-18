# Foundry IQ (Azure AI Search) Guia de configuração

Este guia configura um serviço e um índice do Azure AI Search para os exemplos de pesquisa direta do curso. O nome atual do produto é **Foundry IQ (Azure AI Search)**. A ligação de um índice como ferramenta gerida de um agente do Foundry é uma integração separada; consulte o [guia da ferramenta Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search).

## Pré-requisitos

Antes de começar, certifique-se de que tem o seguinte:

- Uma subscrição do Azure. Se não tiver uma subscrição do Azure, pode criar uma conta gratuita em [Conta gratuita do Azure](https://azure.microsoft.com/free/?wt.mc_id=studentamb_258691).

## Passo 1: Criar uma conta de armazenamento do Azure

1. Siga esta instrução, [Criar uma conta de armazenamento do Azure](https://learn.microsoft.com/azure/storage/common/storage-account-create?tabs=azure-portal), para criar uma nova conta de armazenamento do Azure.
   **NOTA**: Certifique-se de que o tipo de conta de armazenamento é Standard General Purpose V2.

## Passo 2: Criar um serviço Foundry IQ (Azure AI Search) service

1. Inicie sessão no [portal do Azure](https://portal.azure.com/?wt.mc_id=studentamb_258691).
2. No painel de navegação à esquerda, clique em **Criar um recurso**.
3. Na caixa de pesquisa, escreva «Azure AI Search» e selecione **Azure AI Search** na lista de resultados.
4. Clique no botão **Criar** .
5. No separador **Noções básicas** , forneça as seguintes informações:
   - **Subscrição**: Selecione a sua subscrição do Azure.
   - **Grupo de recursos**: Crie um novo grupo de recursos ou selecione um existente.
   - **Nome do recurso**: Introduza um nome exclusivo para o seu serviço de pesquisa.
   - **Região**: Selecione a região mais próxima dos seus utilizadores.
   - **Escalão de preços**: Escolha um escalão de preços adequado às suas necessidades. Pode começar com o escalão Gratuito para efeitos de teste.
6. Clique em **Rever + criar**.
7. Reveja as definições e clique em **Criar** para criar o serviço de pesquisa.

## Passo 3: Começar a utilizar o Foundry IQ (Azure AI Search)

1. Quando a implementação estiver concluída, aceda ao serviço de pesquisa no portal do Azure.
2. No painel de descrição geral do serviço de pesquisa, copie o URL. Deve ter um aspeto semelhante a `https://<service-name>.search.windows.net`.
3. **(Recomendado)** Ative o acesso sem chave com o Microsoft Entra ID (RBAC) conforme indicado no Passo 4 abaixo — não é necessária nenhuma chave. Os exemplos deste guia criam/e atualizam índices e carregam documentos, o que requer as funções **Search Service Contributor** e **Search Index Data Contributor** funções (ou, para autenticação baseada em chave, a **chave de administrador principal** — não a chave de consulta). Apenas se não puder utilizar RBAC, abra o painel **Definições > Chaves** e copie a **chave de administrador principal**.
4. Siga os passos na página do [Guia de início rápido](https://learn.microsoft.com/azure/search/search-get-started-portal?pivots=import-data-new) para criar um índice, carregar dados e efetuar uma pesquisa.

## Passo 4: Utilizar as ferramentas do Azure AI Search

O Azure AI Search integra-se com várias ferramentas para melhorar as suas capacidades de pesquisa. Pode utilizar a CLI do Azure, o SDK do Python, o SDK do .NET e outras ferramentas para configurações e operações avançadas.

### Utilizar a CLI do Azure

1. Instale a CLI do Azure seguindo as instruções em [Instalar a CLI do Azure](https://learn.microsoft.com/cli/azure/install-azure-cli?wt.mc_id=studentamb_258691).
2. Inicie sessão na CLI do Azure com o comando:

   ```bash
   az login
   ```
3. **(Recomendado) Ative o acesso sem chave com o Microsoft Entra ID (RBAC):**

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    # az search service show has no "endpoint" field; build the URL from the service name.
    export AZURE_SEARCH_SERVICE_ENDPOINT="https://<service-name>.search.windows.net"
    ```

    Com o RBAC ativado, os exemplos do SDK do Python e do .NET abaixo autenticam-se com `DefaultAzureCredential`, que utiliza a sua `az login` sessão durante o desenvolvimento local — não é necessária uma chave de administrador. Consulte [Ligar ao Azure AI Search com funções](https://learn.microsoft.com/azure/search/search-security-rbac).

4. **(Alternativa) Autenticação baseada em chave** — apenas se não puder utilizar RBAC, guarde também a chave de administrador:

#### Armazene o ponto final e a chave da API da instância do Azure AI Search em variáveis de ambiente.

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

### Utilizar o SDK do Python

1. Instale a biblioteca cliente Azure Cognitive Search e o Azure Identity para Python:

   ```bash
   pip install azure-search-documents azure-identity
   ```

2. Utilize o seguinte código Python para criar um índice e carregar documentos:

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

### Utilizar o SDK do .NET

1. Com o SDK do .NET 10, execute o seguinte comando para criar um índice e carregar documentos:

    ```bash
    dotnet run ./AzureSearch.cs
    ```

    O exemplo do .NET utiliza `DefaultAzureCredential`, que pode utilizar o seu início de sessão na CLI do Azure a partir de `az login` durante o desenvolvimento local.

2. Consulte [AzureSearch.cs](../../../00-course-setup/AzureSearch.cs) para ver os pacotes fixados, o esquema do índice, o carregamento de documentos e a autenticação opcional baseada em chave.

Para obter informações mais detalhadas, consulte a seguinte documentação:

- [Criar um serviço (Azure AI Search) do Foundry IQ](https://learn.microsoft.com/azure/search/search-create-service-portal)
- [Começar a utilizar o Foundry IQ (Azure AI Search)](https://learn.microsoft.com/azure/search/search-get-started-portal)
- [Ferramenta do Foundry IQ (Azure AI Search) para agentes](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search)

## Conclusão

Configurou com êxito o Azure AI Search através do portal do Azure e integrou ferramentas. Pode agora explorar funcionalidades e capacidades mais avançadas do Azure AI Search para melhorar as suas soluções de pesquisa.

Para obter mais assistência, visite a [documentação do Foundry IQ (Azure AI Search) documentation](https://learn.microsoft.com/azure/search/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->