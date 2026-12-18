# Configuração do curso

## Introdução

Esta lição explica como executar os exemplos de código deste curso.

## Junte-se a outros formandos e obtenha ajuda

Antes de começar a clonar o seu repositório, junte-se ao canal [AI Agents For Beginners no Discord](https://aka.ms/ai-agents/discord) para obter ajuda com a configuração, esclarecer dúvidas sobre o curso ou contactar outros formandos.

## Clone ou bifurque este repositório

Para começar, clone ou bifurque o repositório do GitHub. Isto criará a sua própria versão dos materiais do curso, para que possa executar, testar e ajustar o código!

Pode fazê-lo clicando na ligação para <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">bifurcar o repositório</a>

Deverá agora ter a sua própria cópia bifurcada deste curso na seguinte ligação:

![Repositório bifurcado](../../../translated_images/pt-PT/forked-repo.33f27ca1901baa6a.webp)

### Clonagem superficial (recomendado para o workshop / Codespaces)

  >O repositório completo pode ser grande (~3 GB) quando transfere o histórico completo e todos os ficheiros. Se só participar no workshop ou precisar apenas de algumas pastas das lições, uma clonagem superficial (ou uma clonagem esparsa) transfere muito menos dados.

#### Clonagem superficial rápida — histórico mínimo, todos os ficheiros

Substitua `<your-username>` nos comandos abaixo pelo URL da sua bifurcação (ou pelo URL upstream, se preferir).

Para clonar apenas o histórico do commit mais recente (transferência pequena):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Para clonar um ramo específico:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Clonagem (esparsa) parcial — blobs mínimos e apenas as pastas selecionadas

Isto utiliza a clonagem parcial e sparse-checkout (requer o Git 2.25 ou posterior; recomenda-se uma versão moderna do Git com suporte para clonagem parcial):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Aceda à pasta do repositório:

```bash
cd ai-agents-for-beginners
```

Em seguida, especifique as pastas pretendidas (o exemplo abaixo mostra duas pastas):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Depois de clonar e verificar os ficheiros, se só precisar dos ficheiros e quiser libertar espaço (sem histórico do Git), elimine os metadados do repositório (💀irreversível — perderá todas as funcionalidades do Git):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Utilizar o GitHub Codespaces (recomendado para evitar transferências locais de grandes dimensões)

- Crie um novo Codespace para este repositório através da [interface do GitHub](https://github.com/codespaces).  

- No terminal do Codespace recém-criado, execute um dos comandos de clonagem superficial ou/esparsa acima para adicionar ao espaço de trabalho do Codespace apenas as pastas das lições de que precisa.
- Opcional: depois de clonar no Codespaces, remova .git para libertar espaço adicional (consulte acima os comandos de remoção).
- Nota: se preferir abrir o repositório diretamente no Codespaces (sem uma clonagem adicional), tenha em conta que o Codespaces irá criar o ambiente devcontainer e poderá ainda aprovisionar mais recursos do que precisa.

#### Sugestões

- Substitua sempre o URL de clonagem pela sua bifurcação se pretender editar e/consolidar alterações.
- Se mais tarde precisar de mais histórico ou ficheiros, pode obtê-los ou ajustar o sparse-checkout para incluir pastas adicionais.

## Executar o código

Este curso disponibiliza uma série de Jupyter Notebooks que pode executar para adquirir experiência prática na criação de agentes de IA.

Os notebooks do Foundry utilizam o **Microsoft Agent Framework (MAF)**. `FoundryChatClient` envia pedidos à **Responses API do seu projeto Foundry**. O agente e as respetivas ferramentas Python são executados no kernel; chamar `as_agent()` não publica um agente alojado.

As instruções abaixo aplicam-se aos `*-python-agent-framework.ipynb` notebooks. As outras amostras de Python, incluindo os notebooks separados do Azure OpenAI e dos modelos locais, têm os seus próprios pré-requisitos.

## Requisitos

- Python 3.12 ou posterior
  - **NOTA**: Se não tiver o Python 3.12 instalado, certifique-se de que o instala. Em seguida, crie o seu venv com python3.12 para garantir que são instaladas as versões corretas do ficheiro requirements.txt.
  
    >Exemplo

    Criar a pasta do ambiente virtual Python:

    ```bash
    python -m venv venv
    ```

    Em seguida, ative o ambiente venv para:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10 ou posterior: para os exemplos de código que utilizam .NET, certifique-se de que instala o [SDK do .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) ou posterior. Em seguida, verifique a versão do SDK .NET instalada:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Necessário para autenticação. Instale a partir de [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Subscrição do Azure** — Para aceder ao Microsoft Foundry e ao Microsoft Foundry Agent Service.
- **Projeto do Microsoft Foundry** — Um projeto com um modelo implementado (por exemplo, `gpt-5-mini`). Consulte o [Passo 1](#step-1-create-a-microsoft-foundry-project) abaixo.

Incluímos um `requirements.txt` ficheiro na raiz deste repositório que contém todos os pacotes Python necessários para executar os exemplos de código.

Pode instalá-los executando o seguinte comando no terminal, na raiz do repositório:

```bash
pip install -r requirements.txt
```

Recomendamos que crie um ambiente virtual Python para evitar conflitos e problemas.

## Configurar o VSCode

Certifique-se de que está a utilizar a versão correta do Python no VSCode.

![imagem](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Configurar o Microsoft Foundry e o Microsoft Foundry Agent Service

### Passo 1: criar um projeto do Microsoft Foundry

Precisa de um projeto do Microsoft Foundry **projeto** com um modelo implementado para executar os notebooks. Se já tiver acesso a um, avance para o Passo 2. Caso contrário, crie o projeto na experiência atual do Microsoft Foundry; não é necessário um hub.

1. Aceda a [ai.azure.com](https://ai.azure.com) e inicie sessão com a sua conta do Azure.
2. Selecione **Criar projeto** e siga as instruções para criar o projeto.
3. No projeto, aceda a **Criar** → **Modelos**, selecione um modelo compatível e implemente-o.

### Passo 2: obter o ponto final do projeto e o nome da implementação do modelo

No seu projeto, no portal do Microsoft Foundry:

- **Ponto final do projeto** — Aceda à página **Descrição geral** e copie o URL do ponto final.

![Cadeia de ligação do projeto](../../../translated_images/pt-PT/project-endpoint.8cf04c9975bbfbf1.webp)

- **Nome da implementação do modelo** — Aceda a **Criar** → **Modelos**, selecione o modelo implementado e anote o respetivo nome de implementação.

### Passo 3: iniciar sessão no Azure com `az login`

Execute `az login` num terminal **no computador ou no Codespace que executa o seu kernel Jupyter**. Escolha a subscrição que contém o projeto do Passo 1.

#### Contas Microsoft pessoais

Uma conta Microsoft pessoal (como `@hotmail.com` ou `@outlook.com`) com uma subscrição gratuita ou pré-paga do Azure pode utilizar estes notebooks. Não **é** necessária uma conta escolar ou profissional nem um novo inquilino. A sua subscrição já está associada a um inquilino do Microsoft Entra, muitas vezes denominado **Diretório predefinido**. Continua a precisar de uma implementação de modelo e de quota disponíveis; as chamadas ao modelo podem implicar custos.

No portal do Azure, mude para o diretório que contém a sua subscrição e copie o **ID do inquilino em Microsoft Entra ID → Descrição geral**. Se a subscrição correta já estiver selecionada na CLI, `az account show --query tenantId -o tsv` fornece o mesmo ID. Substitua os valores de marcador abaixo (incluindo os parênteses angulares):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Porquê `az login`?** Estes notebooks utilizam `AzureCliCredential` para usar a identidade da CLI que escolheu, e não outra conta em cache no editor. Não é necessária uma chave de API do modelo. Normalmente, não **é** necessário passar `--scope`: o SDK pede um token para o serviço. Se a CLI lhe pedir explicitamente para voltar a iniciar sessão para o público do Foundry, utilize `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Mantenha o `https://` prefixo.

#### Conceder ao formando acesso ao projeto

Para executar estes notebooks com uma implementação existente, utilize **Foundry User** (anteriormente **Azure AI User**) no **projeto Foundry**, ou permissões equivalentes do plano de dados herdadas do recurso principal. Esta função permite fazer inferência no projeto e criar agentes. A permissão para ver ou gerir o recurso do Azure não concede, por si só, acesso ao plano de dados. A criação de um projeto e a implementação de um modelo no Passo 1 são tarefas administrativas separadas.

Em **Controlo de acesso (IAM)**, do projeto, verifique o acesso do formando antes de adicionar uma função. Se necessário, peça a alguém com permissão para atribuir funções nesse âmbito (por exemplo, um **Owner** nesse âmbito) para executar o seguinte comando. Utilize o **ID de objeto de utilizador do formando no inquilino do projeto**, e não o endereço de e-mail, o ID do inquilino ou o ID da subscrição. O formando pode obtê-lo depois de iniciar sessão com `az ad signed-in-user show --query id -o tsv`. Copie o ID de recurso do Azure completo do projeto, que termina em **ID de recurso** (e termina em `/accounts/<account>/projects/<project>`) nas propriedades do portal; não é **o** ponto final HTTPS.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Este é o ID de função estável recomendado em [Microsoft Learn: controlo de acesso baseado em funções para o Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Aguarde alguns minutos até que uma nova atribuição entre em vigor.

### Passo 4: criar o seu ficheiro `.env` File

Copie o ficheiro de exemplo:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

Abra `.env` e preencha estes dois valores:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Variável | Onde a encontrar |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Portal do Foundry → o seu projeto → página **Descrição geral** página |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Portal do Foundry → **Criar** → **Modelos** → nome de implementação do modelo implementado |
| `AZURE_TENANT_ID` (opcional) | Defina o ID do inquilino do Passo 3 para fixar os pedidos de token no diretório do projeto. Deixe-o por definir para utilizar o diretório ativo da CLI. |

Isto é suficiente para a maioria das lições! Os notebooks irão autenticar-se automaticamente através da sua `az login` sessão.

### Passo 5: instalar as dependências de Python

```bash
pip install -r requirements.txt
```

Execute este comando no ambiente virtual que criou anteriormente e, em seguida, selecione esse ambiente como kernel Jupyter do notebook.

### Verificar a configuração

- [ ] Execute `az account show` no ambiente do kernel. Verifique `tenantId` e a subscrição `id` em relação ao diretório e à subscrição apresentados para o projeto Foundry no portal do Azure.
- [ ] Execute `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. Uma data/hora significa que o Entra emitiu um token do Foundry; a consulta evita imprimir o próprio token. Isto não **testa** as permissões do projeto.
- [ ] Abra o recurso Foundry e o projeto dessa subscrição. Compare o seu **Ponto final do projeto em Descrição geral** com `AZURE_AI_PROJECT_ENDPOINT` no seu `.env`, incluindo o nome de anfitrião da conta e `/api/projects/<project-name>`. Verifique o nome da implementação nesse mesmo projeto. O URL, por si só, não identifica a subscrição nem o inquilino.
- [ ] Depois de `az login`, `az account set` ou de uma `.env` edição, reinicie o kernel Jupyter e, em seguida, execute o notebook desde a primeira célula. As verificações preliminares validam a configuração e a obtenção do token; a primeira execução do agente verifica o acesso ao serviço. Não partilhe tokens nem informações da conta sem ocultar dados ao pedir ajuda.

## Configuração opcional: Foundry IQ (Azure AI Search; lições 5 e 16)

As lições 5 e 16 utilizam uma **base de conhecimento em memória** por predefinição. A lição 5 nunca contacta um serviço Search. A lição 16 só utiliza um índice existente quando **ambos** `AZURE_SEARCH_SERVICE_ENDPOINT` e `AZURE_SEARCH_API_KEY` estão definidos. Apenas consulta o índice, por isso utilize uma **chave de consulta**, e não uma chave de administrador. Consulte os [pré-requisitos da lição 16](../16-deploying-scalable-agents/README.md#prerequisites) para ver os campos do índice.

Os passos de RBAC abaixo aplicam-se ao guia separado de criação de índices e ao seu próprio código. Ignore-os nos notebooks das lições; não permitem utilizar o Search sem chave na lição 16.

1. **Ativar o acesso baseado em funções** no serviço de pesquisa:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Atribua as funções necessárias a si próprio** (criar/carregar índices e consultar):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Adicione o ponto final** ao seu ficheiro `.env` :

| Variável | Onde a encontrar |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Portal do Azure → o seu recurso **Azure AI Search** → **Descrição geral** → URL |
| `AZURE_SEARCH_API_KEY` | Para a integração opcional da lição 16: Portal do Azure → o seu serviço de pesquisa → **Definições** → **Chaves** → **Gerir chaves de consulta** |

> **Porquê não utilizar uma chave?** As chaves de administrador concedem acesso total de escrita ao serviço de pesquisa e podem ser expostas através de `.env` ficheiros. Com RBAC, é utilizada a sua `az login` identidade — o mesmo padrão sem chave com o Entra ID utilizado pelos notebooks do curso (através de `AzureCliCredential` / `DefaultAzureCredential`). Consulte [Ligar ao Azure AI Search com funções](https://learn.microsoft.com/azure/search/search-security-rbac).

Consulte o [guia de configuração do Azure AI Search](./AzureSearch.md) para ver exemplos completos de criação de índices em Python e .NET.

## Configuração adicional para notebooks que chamam diretamente o Azure OpenAI

A variante Azure OpenAI da Lição 2 e o bloco de notas de mensagens de sistema da Lição 6 chamam **Azure OpenAI** diretamente em vez de recorrerem a um projeto Foundry. Defina apenas as seguintes variáveis para os exemplos que as utilizam; não são necessárias para `*-python-agent-framework.ipynb`.

| Variável | Onde a encontrar |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Portal do Azure → o seu recurso **Azure OpenAI** → **Chaves e Ponto final** → Ponto final (por ex. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | O nome do modelo implementado (por ex. `gpt-5-mini`) que suporte a API Responses |
| `AZURE_OPENAI_API_KEY` | Opcional — apenas se utilizar autenticação baseada em chaves em vez do `az login` / Entra ID |

> A API Responses utiliza o ponto final estável `/openai/v1/` pelo que não é necessário um `api-version` . Inicie sessão com `az login` para utilizar a autenticação Entra ID sem chave.

## Fornecedor alternativo: MiniMax (Compatível com OpenAI)

[MiniMax](https://platform.minimaxi.com/) disponibiliza modelos com janelas de contexto extensas (até 204 mil tokens) através de uma API compatível com OpenAI. Uma vez que o `OpenAIChatClient` do Microsoft Agent Framework funciona com qualquer ponto final compatível com OpenAI, pode utilizar o MiniMax como alternativa direta nas lições que usam `OpenAIChatClient`.

Adicione estas variáveis ao seu ficheiro `.env` :

| Variável | Onde a encontrar |
|----------|-----------------|
| `MINIMAX_API_KEY` | [Plataforma MiniMax](https://platform.minimaxi.com/) → Chaves de API |
| `MINIMAX_BASE_URL` | Utilize o `https://api.minimax.io/v1` (valor predefinido) |
| `MINIMAX_MODEL_ID` | Nome do modelo a utilizar (por ex., `MiniMax-M3`) |

**Modelos de exemplo**: `MiniMax-M3` (recomendado), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (respostas mais rápidas). Os nomes e a disponibilidade dos modelos podem mudar ao longo do tempo, e o acesso a um determinado modelo pode depender da sua conta.

Os exemplos de código que utilizam `OpenAIChatClient` (por ex., o fluxo de trabalho de reservas de hotel da Lição 14) detetarão e utilizarão automaticamente a sua configuração MiniMax quando `MINIMAX_API_KEY` estiver definido.

## Fornecedor alternativo: Novita AI (Compatível com OpenAI)

[Novita AI](https://novita.ai/llm-api) disponibiliza uma API compatível com OpenAI para LLMs de código aberto e de última geração (DeepSeek, Llama, Qwen e outros). Uma vez que o `OpenAIChatClient` do Microsoft Agent Framework funciona com qualquer ponto final compatível com OpenAI, pode utilizar a Novita AI como alternativa direta ao Azure OpenAI ou ao OpenAI.

Adicione estas variáveis ao seu ficheiro `.env` :

| Variável | Onde a encontrar |
|----------|-----------------|
| `NOVITA_API_KEY` | [Painel da Novita AI](https://novita.ai/settings/key-management) → Chaves de API |
| `NOVITA_BASE_URL` | Utilize o `https://api.novita.ai/openai/v1` (valor predefinido) |
| `NOVITA_MODEL_ID` | Nome do modelo a utilizar (por ex., `moonshotai/kimi-k3`) |

**Modelos de exemplo**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. A Novita AI também aloja muitas outras famílias de modelos de código aberto (Llama, Qwen, GLM e outros) — consulte a [biblioteca de modelos da Novita AI](https://novita.ai/llm-api) para ver a lista atual de modelos disponíveis e os respetivos IDs.

Os exemplos atuais não utilizam automaticamente as variáveis `NOVITA_*` . Para utilizar a Novita AI, transmita estes valores explicitamente ao construir `OpenAIChatClient` no exemplo que está a executar.

## Fornecedor alternativo: Foundry Local (Execute modelos no dispositivo)

[Foundry Local](https://foundrylocal.ai) é um ambiente de execução leve que transfere, gere e disponibiliza modelos de linguagem **inteiramente no seu próprio computador** através de uma API compatível com OpenAI — sem necessidade de serviços na nuvem.

Uma vez que o `OpenAIChatClient` do Microsoft Agent Framework funciona com qualquer ponto final compatível com OpenAI, o Foundry Local é uma alternativa local direta ao Azure OpenAI.

**1. Instalar o Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Transferir e executar um modelo** (isto também inicia o serviço local):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Instalar o SDK do Python** utilizado para carregar o modelo e iniciar o ponto final local:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Direcionar o Microsoft Agent Framework para o modelo local:**

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from agent_framework.openai import OpenAIChatCompletionClient

# Downloads (if needed) and loads the model, then starts the local OpenAI-compatible web service.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("phi-4-mini")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()

# Foundry Local serves the Chat Completions API, so use the Chat Completions client.
chat_client = OpenAIChatCompletionClient(
    base_url=manager.urls[0].rstrip("/") + "/v1",   # e.g. http://127.0.0.1:<port>/v1
    api_key="not-required",                          # Foundry Local does not check the key
    model=model.id,
)

agent = chat_client.as_agent(
    name="LocalAgent",
    instructions="You are a helpful assistant running fully on-device.",
)
```

> **Nota:** O Foundry Local disponibiliza um ponto final compatível com OpenAI de **Conclusões de chat** . Utilize-o para desenvolvimento local e cenários offline. Para o conjunto completo de funcionalidades da **API Responses** (conversas com estado, etc.) (conversas com estado, etc.), utilize o Azure OpenAI ou um projeto Microsoft Foundry.

## Configuração adicional para a Lição 8 (Fluxo de trabalho com Grounding no Bing)

O exemplo de fluxo de trabalho condicional da Lição 8 utiliza o **Grounding com a Pesquisa do Bing**. Requer um recurso Bing pago separado, associado ao seu projeto Foundry, bem como uma implementação de modelo que suporte a ferramenta. Peça a um administrador do projeto que provisione e associe o recurso; os utilizadores dos blocos de notas apenas precisam de permissão para utilizar a ligação existente do projeto. Consulte [Agentes de grounding com ferramentas de Pesquisa do Bing](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) para ver os passos de configuração atuais.

Defina esta variável em `.env` se pretender executar o exemplo:

| Variável | Onde a encontrar |
|----------|-----------------|
| `BING_CONNECTION_ID` | No seu projeto Foundry, abra **Ligações**, selecione a ligação de Pesquisa do Bing e copie o ID completo da ligação do projeto. Consulte o [guia de configuração da Pesquisa do Bing](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Resolução de problemas

### «Falha na autenticação com o inquilino» ou erros AADSTS

Verifique o diretório do projeto e, em seguida, execute `az login --tenant "<tenant-id>"` e selecione novamente a respetiva subscrição. Se definir `AZURE_TENANT_ID`, tem de corresponder. Conclua qualquer pedido interativo de MFA ou consentimento. Se o erro persistir, utilize o código AADSTS específico para o diagnosticar; criar um novo diretório não concede acesso ao projeto existente.

### Erro 401 ou 403 PermissionDenied

Um **401** normalmente significa que o serviço não aceitou o token: verifique o início de sessão, o inquilino, o ponto final do projeto e o público-alvo do token em [Verificar a configuração](#verify-your-setup). Um **403** após a obtenção bem-sucedida do token normalmente significa que a entidade principal com sessão iniciada não tem a função **Foundry User** nesse projeto. Verifique a atribuição efetiva, o âmbito e o tempo de propagação antes de tentar novamente. Uma chamada direta bem-sucedida a um modelo do Azure OpenAI não comprova o acesso ao Foundry Agent Service.

### O terminal funciona, mas o bloco de notas não

No VS Code, utilize **Selecionar Kernel** para escolher o ambiente Python onde instalou `requirements.txt`. Se tiver dúvidas, verifique `import sys; print(sys.executable)` no bloco de notas. Um terminal local, um kernel remoto e um Codespace podem ter sessões CLI diferentes. Inicie sessão onde o kernel é executado, verifique se há variáveis de shell antigas a substituir `.env`, reinicie o kernel e execute novamente desde a primeira célula. A conta Azure do VS Code pode ser diferente de `az account show`; estes blocos de notas utilizam deliberadamente esta última.

Se outro exemplo utilizar `DefaultAzureCredential`, [a respetiva cadeia de credenciais](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) pode selecionar uma entidade de serviço configurada no ambiente, uma identidade gerida ou uma identidade em cache do VS Code antes da CLI. Verifique que identidade tem a função no projeto. Para um exercício local baseado na CLI, utilize `AzureCliCredential` em vez de atribuir permissões a uma identidade não pretendida.

### A janela de início de sessão falha no Windows ou não consegue abrir remotamente

No caso de um erro do Windows Web Account Manager (WAM) tente iniciar sessão através do browser: execute `az config set core.enable_broker_on_windows=false`, e depois `az login --tenant "<tenant-id>"`. Reponha a opção em `true` para voltar a utilizar o WAM. No Codespaces, por SSH ou noutro ambiente sem browser, execute `az login --tenant "<tenant-id>" --use-device-code` **no terminal remoto** e siga as instruções. Consulte [início de sessão interativo na CLI do Azure](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### Erros de verificação de certificados SSL no macOS

Se estiver a utilizar o macOS e encontrar um erro semelhante a:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Este é um problema conhecido do Python no macOS, em que os certificados SSL do sistema não são considerados fidedignos automaticamente. Experimente as seguintes soluções pela ordem indicada:

**Opção 1: Executar o script Install Certificates do Python (recomendado)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Opção 2: Instalar e utilizar `truststore`**

```bash
pip install truststore
```

Em seguida, adicione o seguinte no início do bloco de notas ou do script, antes de efetuar quaisquer chamadas de rede:

```python
import truststore
truststore.inject_into_ssl()
```

## Precisa de ajuda?

Se tiver algum problema ao executar esta configuração, junte-se à nossa <a href="https://discord.gg/kzRShWzttr" target="_blank">comunidade Azure AI no Discord</a> ou <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">crie um problema</a>.

## Lição seguinte

Já está pronto para executar o código deste curso. Boa aprendizagem sobre o mundo dos agentes de IA! 

[Introdução aos agentes de IA e respetivos casos de utilização](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->