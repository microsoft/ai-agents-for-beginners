# Configuração do curso

## Introdução

Esta lição explica como executar os exemplos de código deste curso.

## Junte-se a outros formandos e obtenha ajuda

Antes de começar a clonar o seu repositório, junte-se ao [canal do Discord AI Agents For Beginners](https://aka.ms/ai-agents/discord) para obter ajuda com a configuração, esclarecer dúvidas sobre o curso ou contactar outros formandos.

## Clone ou crie um fork deste repositório

Para começar, clone o repositório do GitHub ou crie um fork. Assim, terá a sua própria versão dos materiais do curso para executar, testar e adaptar o código!

Pode fazê-lo clicando na ligação para <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">criar um fork do repositório</a>

Deverá agora ter a sua própria versão do fork deste curso na seguinte ligação:

![Fork do repositório](../../../translated_images/pt-PT/forked-repo.33f27ca1901baa6a.webp)

### Clone superficial (recomendado para o workshop / Codespaces)

  >O repositório completo pode ser grande (~3 GB) quando descarrega todo o histórico e todos os ficheiros. Se apenas participar no workshop ou precisar de algumas pastas de lições, um clone superficial (ou um clone esparso) descarrega muito menos dados.

#### Clone superficial rápido — histórico mínimo, todos os ficheiros

Substitua `<your-username>` nos comandos abaixo pelo URL do seu fork (ou pelo URL do repositório de origem, se preferir).

Para clonar apenas o histórico do commit mais recente (transferência pequena):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Para clonar um ramo específico:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Clone parcial (esparso) — blobs mínimos e apenas as pastas selecionadas

Isto utiliza um clone parcial e sparse-checkout (requer Git 2.25+; recomenda-se uma versão moderna do Git com suporte para clone parcial):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Entre na pasta do repositório:

```bash
cd ai-agents-for-beginners
```

Em seguida, especifique as pastas que pretende (o exemplo abaixo mostra duas pastas):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Depois de clonar e verificar os ficheiros, se apenas precisar dos ficheiros e quiser libertar espaço (sem histórico do git), elimine os metadados do repositório (💀irreversível — perderá todas as funcionalidades do Git):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Utilizar o GitHub Codespaces (recomendado para evitar grandes transferências locais)

- Crie um novo Codespace para este repositório através da [interface do GitHub](https://github.com/codespaces).  

- No terminal do codespace recém-criado, execute um dos comandos de clone superficial/esparso acima para trazer apenas as pastas de lições de que precisa para o espaço de trabalho do Codespace.
- Opcional: após a clonagem no Codespaces, remova .git para recuperar espaço adicional (consulte os comandos de remoção acima).
- Nota: se preferir abrir o repositório diretamente no Codespaces (sem um clone adicional), tenha em conta que o Codespaces irá criar o ambiente devcontainer e poderá ainda disponibilizar mais recursos do que os necessários.

#### Sugestões

- Substitua sempre o URL de clonagem pelo do seu fork se quiser editar/fazer commits.
- Se mais tarde precisar de mais histórico ou ficheiros, pode obtê-los ou ajustar sparse-checkout para incluir pastas adicionais.

## Executar o código

Este curso disponibiliza uma série de Jupyter Notebooks que pode executar para ganhar experiência prática na criação de agentes de IA.

Os notebooks do Foundry utilizam **Microsoft Agent Framework (MAF)**. `FoundryChatClient` envia pedidos para a **Responses API no seu projeto Foundry**. O agente e as respetivas ferramentas Python são executados no kernel; chamar `as_agent()` não publica um agente alojado.

As instruções abaixo aplicam-se aos notebooks `*-python-agent-framework.ipynb` . Outros exemplos Python, incluindo os notebooks separados do Azure OpenAI e de modelos locais, têm os seus próprios pré-requisitos.

## Requisitos

- Python 3.12+
  - **NOTA**: Se não tiver o Python3.12 instalado, instale-o. Em seguida, crie o seu venv com python3.12 para garantir que são instaladas as versões corretas a partir do ficheiro requirements.txt.
  
    >Exemplo

    Crie o diretório venv do Python:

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

- .NET 10+: para os exemplos de código que utilizam .NET, instale o [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ou uma versão posterior. Em seguida, verifique a versão do .NET SDK instalado:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Necessária para autenticação. Instale a partir de [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Subscrição do Azure** — Para acesso ao Microsoft Foundry e ao Microsoft Foundry Agent Service.
- **Projeto Microsoft Foundry** — Um projeto com um modelo implementado (por exemplo, `gpt-5-mini`). Consulte o [Passo 1](#step-1-create-a-microsoft-foundry-project) abaixo.

Incluímos um ficheiro `requirements.txt` na raiz deste repositório que contém todos os pacotes Python necessários para executar os exemplos de código.

Pode instalá-los executando o seguinte comando no terminal, na raiz do repositório:

```bash
pip install -r requirements.txt
```

Recomendamos que crie um ambiente virtual Python para evitar conflitos e problemas.

## Configurar o VSCode

Certifique-se de que está a utilizar a versão correta do Python no VSCode.

![imagem](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Configurar o Microsoft Foundry e o Microsoft Foundry Agent Service

### Passo 1: Criar um projeto Microsoft Foundry

Precisa de um **projeto** Microsoft Foundry com um modelo implementado para executar os notebooks. Se já tiver acesso a um, avance para o Passo 2. Caso contrário, crie o projeto na experiência atual do Microsoft Foundry; não é necessário um hub.

1. Aceda a [ai.azure.com](https://ai.azure.com) e inicie sessão com a sua conta Azure.
2. Selecione **Create project** e siga as instruções para criar o seu projeto.
3. No projeto, aceda a **Build** → **Models**, selecione um modelo suportado e implemente-o.

### Passo 2: Obter o endpoint do projeto e o nome da implementação do modelo

No seu projeto no portal Microsoft Foundry:

- **Endpoint do projeto** — Aceda à página **Overview** e copie o URL do endpoint.

![Cadeia de ligação do projeto](../../../translated_images/pt-PT/project-endpoint.8cf04c9975bbfbf1.webp)

- **Nome da implementação do modelo** — Aceda a **Build** → **Models**, selecione o modelo implementado e anote o nome da respetiva implementação.

### Passo 3: Iniciar sessão no Azure com `az login`

Execute `az login` num terminal **na máquina ou no Codespace que executa o kernel Jupyter**. Escolha a subscrição que contém o projeto do Passo 1.

#### Contas Microsoft pessoais

Uma conta Microsoft pessoal (como `@hotmail.com` ou `@outlook.com`) com uma subscrição Azure gratuita ou de pagamento conforme a utilização pode usar estes notebooks. Não precisa **de** uma conta profissional ou escolar nem de um novo inquilino. A sua subscrição já está associada a um inquilino Microsoft Entra, frequentemente chamado **Default Directory**. Continua a precisar de uma implementação de modelo disponível e de quota; as chamadas ao modelo podem implicar custos.

No portal Azure, mude para o diretório que contém a sua subscrição e copie **Microsoft Entra ID → Overview → Tenant ID**. Se a CLI já tiver a subscrição correta selecionada, `az account show --query tenantId -o tsv` devolve o mesmo ID. Substitua os marcadores de posição abaixo (incluindo os parênteses angulares):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Porquê `az login`?** Estes notebooks utilizam `AzureCliCredential` pelo que usam a identidade da CLI que escolheu, e não outra conta em cache no seu editor. Não é necessária uma chave de API do modelo. Normalmente, **não** se passa `--scope`: o SDK pede um token para o serviço. Se a CLI lhe pedir explicitamente para voltar a iniciar sessão para a audiência Foundry, utilize `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Mantenha o prefixo `https://` .

#### Dar ao formando acesso ao projeto

Para executar estes notebooks com uma implementação existente, utilize **Foundry User** (anteriormente **Azure AI User**) no **projeto Foundry**, ou permissões equivalentes no plano de dados herdadas do respetivo recurso principal. Esta função permite a inferência no projeto e a criação de agentes. A permissão para ver ou gerir o recurso Azure não concede, por si só, acesso ao plano de dados. Criar um projeto e implementar um modelo no Passo 1 são tarefas administrativas distintas.

Em **Access control (IAM)**, do projeto, verifique o acesso do formando antes de adicionar uma função. Se necessário, peça a alguém com permissão para atribuir funções nesse âmbito (por exemplo, um **Owner** nesse âmbito) para executar o seguinte comando. Utilize o **ID de objeto do utilizador do formando no inquilino do projeto**, e não o endereço de e-mail, ID do inquilino ou ID da subscrição. O formando pode obtê-lo após iniciar sessão com `az ad signed-in-user show --query id -o tsv`. Copie o **ID de recurso** (que termina em `/accounts/<account>/projects/<project>`) completo do Azure para o projeto, a partir das respetivas propriedades no portal; **não** é o endpoint HTTPS.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Este é o ID de função estável recomendado em [Microsoft Learn: controlo de acesso baseado em funções para Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Aguarde alguns minutos para que uma nova atribuição entre em vigor.

### Passo 4: Criar o ficheiro `.env` de configuração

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
| `AZURE_AI_PROJECT_ENDPOINT` | Portal Foundry → o seu projeto → página **Overview** do projeto |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Portal Foundry → **Build** → **Models** → nome da implementação do modelo implementado |
| `AZURE_TENANT_ID` (opcional) | Defina como o ID do inquilino do Passo 3 para fixar os pedidos de token ao diretório do projeto. Deixe por definir para utilizar o diretório ativo da CLI. |

É tudo para a maioria das lições! Os notebooks serão autenticados automaticamente através da sua sessão `az login` .

### Passo 5: Instalar as dependências Python

```bash
pip install -r requirements.txt
```

Execute isto no ambiente virtual que criou anteriormente e, em seguida, selecione esse ambiente como kernel Jupyter do notebook.

### Verificar a configuração

- [ ] Execute `az account show` no ambiente do kernel. Compare `tenantId` e a subscrição `id` com o diretório e a subscrição apresentados para o projeto Foundry no portal Azure.
- [ ] Execute `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. Um carimbo temporal significa que o Entra emitiu um token Foundry; a consulta evita apresentar o próprio token. Isto **não** testa as permissões do projeto.
- [ ] Abra o recurso Foundry e o projeto dessa subscrição. Compare o respetivo **Overview → Project endpoint** com `AZURE_AI_PROJECT_ENDPOINT` no seu ficheiro `.env`, incluindo o nome do anfitrião da conta e `/api/projects/<project-name>`. Verifique o nome da implementação no mesmo projeto. O URL, por si só, não identifica a subscrição nem o inquilino.
- [ ] Após uma alteração a `az login`, `az account set` ou uma edição de `.env` , reinicie o kernel Jupyter e execute o notebook a partir da primeira célula. As verificações prévias validam a configuração e a obtenção do token; a primeira execução do agente verifica o acesso ao serviço. Não partilhe tokens nem resultados de conta sem dados sensíveis ocultados ao pedir ajuda.

## Configuração opcional: Foundry IQ (Azure AI Search; Lições 5 e 16)

As Lições 5 e 16 utilizam uma **base de conhecimento em memória** por predefinição. A Lição 5 nunca contacta um serviço Search. A Lição 16 só muda para um índice existente quando **ambos** `AZURE_SEARCH_SERVICE_ENDPOINT` e `AZURE_SEARCH_API_KEY` estão definidos. Apenas consulta o índice, pelo que deve utilizar uma **chave de consulta**, e não uma chave de administrador. Consulte os [pré-requisitos da Lição 16](../16-deploying-scalable-agents/README.md#prerequisites) para conhecer os campos do índice.

Os passos de RBAC abaixo aplicam-se ao guia separado de criação de índices e ao seu próprio código. Ignore-os para os notebooks das lições; não ativam o Search sem chave na Lição 16.

1. **Ative o acesso baseado em funções** no seu serviço de pesquisa:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Atribua a si próprio as funções necessárias** (criar/carregar índices e consultar):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Adicione o endpoint** ao seu ficheiro `.env` :

| Variável | Onde a encontrar |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Portal Azure → o seu recurso **Azure AI Search** → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | Para a integração opcional da Lição 16: portal Azure → o seu serviço de pesquisa → **Settings** → **Keys** → **Manage query keys** |

> **Porquê sem chave?** As chaves de administrador concedem acesso de escrita total ao seu serviço de pesquisa e podem ser expostas através de ficheiros `.env` . Com RBAC, é utilizada a sua identidade `az login` — o mesmo padrão sem chave do Entra ID que os notebooks do curso utilizam (através de `AzureCliCredential` / `DefaultAzureCredential`). Consulte [Ligar ao Azure AI Search utilizando funções](https://learn.microsoft.com/azure/search/search-security-rbac).

Consulte o [guia de configuração do Azure AI Search](./AzureSearch.md) para obter exemplos completos de criação de índices em Python e .NET.

## Configuração adicional para notebooks que chamam o Azure OpenAI diretamente

A variante Azure OpenAI da Lição 2 e o bloco de notas sobre mensagens do sistema da Lição 6 chamam diretamente o **Azure OpenAI**, em vez de recorrerem a um projeto Foundry. Defina apenas as seguintes variáveis para os exemplos que as utilizam; não são necessárias para `*-python-agent-framework.ipynb`.

| Variável | Onde a encontrar |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Portal do Azure → o seu recurso **Azure OpenAI** → **Chaves e Ponto Final** → Ponto Final (por exemplo, `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | O nome do modelo implementado (por exemplo, `gpt-5-mini`) que suporta a Responses API |
| `AZURE_OPENAI_API_KEY` | Opcional — apenas se utilizar autenticação baseada em chave em vez de `az login` / Entra ID |

> A Responses API utiliza o ponto final estável `/openai/v1/`, pelo que não é necessário `api-version`. Inicie sessão com `az login` para utilizar a autenticação Entra ID sem chave.

## Fornecedor alternativo: MiniMax (compatível com OpenAI)

[MiniMax](https://platform.minimaxi.com/) disponibiliza modelos de contexto alargado (até 204K tokens) através de uma API compatível com OpenAI. Uma vez que `OpenAIChatClient` do Microsoft Agent Framework funciona com qualquer ponto final compatível com OpenAI, pode utilizar o MiniMax como alternativa direta nas lições que utilizam `OpenAIChatClient`.

Adicione estas variáveis ao seu ficheiro `.env`:

| Variável | Onde a encontrar |
|----------|-----------------|
| `MINIMAX_API_KEY` | [Plataforma MiniMax](https://platform.minimaxi.com/) → Chaves de API |
| `MINIMAX_BASE_URL` | Utilize `https://api.minimax.io/v1` (valor predefinido) |
| `MINIMAX_MODEL_ID` | Nome do modelo a utilizar (por exemplo, `MiniMax-M3`) |

**Exemplos de modelos**: `MiniMax-M3` (recomendado), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (respostas mais rápidas). Os nomes e a disponibilidade dos modelos podem mudar com o tempo, e o acesso a um determinado modelo pode depender da sua conta.

Os exemplos de código que utilizam `OpenAIChatClient` (por exemplo, o fluxo de trabalho de reserva de hotel da Lição 14) detetarão e utilizarão automaticamente a sua configuração MiniMax quando `MINIMAX_API_KEY` estiver definido.

## Fornecedor alternativo: Novita AI (compatível com OpenAI)

[Novita AI](https://novita.ai/llm-api) disponibiliza uma API compatível com OpenAI para LLMs de código aberto e de ponta (DeepSeek, Llama, Qwen, entre outros). Uma vez que `OpenAIChatClient` do Microsoft Agent Framework funciona com qualquer ponto final compatível com OpenAI, pode utilizar a Novita AI como alternativa direta ao Azure OpenAI ou ao OpenAI.

Adicione estas variáveis ao seu ficheiro `.env`:

| Variável | Onde a encontrar |
|----------|-----------------|
| `NOVITA_API_KEY` | [Painel da Novita AI](https://novita.ai/settings/key-management) → Chaves de API |
| `NOVITA_BASE_URL` | Utilize `https://api.novita.ai/openai/v1` (valor predefinido) |
| `NOVITA_MODEL_ID` | Nome do modelo a utilizar (por exemplo, `moonshotai/kimi-k3`) |

**Exemplos de modelos**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. A Novita AI também aloja muitas outras famílias de modelos de código aberto (Llama, Qwen, GLM, entre outras) — consulte a [biblioteca de modelos da Novita AI](https://novita.ai/llm-api) para ver a lista atual de modelos disponíveis e os respetivos IDs.

Os exemplos atuais não utilizam automaticamente as variáveis `NOVITA_*`. Para utilizar a Novita AI, passe estes valores explicitamente ao construir `OpenAIChatClient` no exemplo que está a executar.

## Fornecedor alternativo: Foundry Local (executar modelos no dispositivo)

[Foundry Local](https://foundrylocal.ai) é um runtime leve que transfere, gere e disponibiliza modelos de linguagem **inteiramente na sua própria máquina** através de uma API compatível com OpenAI — sem necessidade da cloud.

Como `OpenAIChatClient` do Microsoft Agent Framework funciona com qualquer ponto final compatível com OpenAI, o Foundry Local é uma alternativa local direta ao Azure OpenAI.

**1. Instale o Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Transfira e execute um modelo** (esta ação também inicia o serviço local):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Instale o SDK do Python** utilizado para carregar o modelo e iniciar o ponto final local:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Aponte o Microsoft Agent Framework para o seu modelo local:**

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

> **Nota:** O Foundry Local disponibiliza um ponto final **Chat Completions** compatível com OpenAI. Utilize-o para desenvolvimento local e cenários offline. Para o conjunto completo de funcionalidades da **Responses API** (conversas com estado, etc.), utilize o Azure OpenAI ou um projeto Microsoft Foundry.

## Configuração adicional para a Lição 8 (fluxo de trabalho de fundamentação no Bing)

O exemplo de fluxo de trabalho condicional da Lição 8 utiliza **Grounding com o Bing Search**. Requer um recurso Bing separado e pago, ligado ao seu projeto Foundry, bem como uma implementação de modelo que suporte a ferramenta. Peça a um administrador do projeto para aprovisionar e ligar o recurso; os utilizadores dos blocos de notas só precisam de autorização para utilizar a ligação existente do projeto. Consulte [Fundamentar agentes com ferramentas do Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) para ver os passos de configuração atuais.

Defina esta variável em `.env` se pretender executar o exemplo:

| Variável | Onde a encontrar |
|----------|-----------------|
| `BING_CONNECTION_ID` | No seu projeto Foundry, abra **Ligações**, selecione a ligação do Bing Search e copie o ID completo da ligação do projeto. Consulte o [guia de configuração do Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Resolução de problemas

### “Falha na autenticação no inquilino” ou erros AADSTS

Verifique o diretório do projeto e, em seguida, execute `az login --tenant "<tenant-id>"` e selecione novamente a respetiva subscrição. Se definir `AZURE_TENANT_ID`, este tem de corresponder. Conclua quaisquer pedidos interativos de MFA ou consentimento. Se o erro persistir, utilize o código AADSTS específico para o diagnosticar; criar um novo diretório não concede acesso ao projeto existente.

### Erro 401 ou 403 PermissionDenied

Um **401** significa normalmente que o serviço não aceitou o token: verifique o início de sessão, o inquilino, o ponto final do projeto e o público-alvo do token em [Verificar a configuração](#verify-your-setup). Um **403** após a obtenção bem-sucedida do token significa normalmente que o principal com sessão iniciada não tem a função **Foundry User** nesse projeto. Verifique a atribuição efetiva, o âmbito e o tempo de propagação antes de tentar novamente. Uma chamada direta bem-sucedida a um modelo do Azure OpenAI não comprova que tem acesso ao Foundry Agent Service.

### O terminal funciona, mas o bloco de notas não

No VS Code, utilize **Selecionar Kernel** para escolher o ambiente Python onde instalou `requirements.txt`. Se tiver dúvidas, verifique `import sys; print(sys.executable)` no bloco de notas. Um terminal local, um kernel remoto e um Codespace podem ter sessões CLI diferentes. Inicie sessão no local onde o kernel é executado, verifique se existem variáveis de shell antigas que substituam `.env`, reinicie o kernel e volte a executar desde a primeira célula. A conta do Azure no VS Code pode ser diferente de `az account show`; estes blocos de notas utilizam deliberadamente a última.

Se outro exemplo utilizar `DefaultAzureCredential`, [a respetiva cadeia de credenciais](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) pode selecionar um principal de serviço configurado no ambiente, uma identidade gerida ou uma identidade em cache do VS Code antes da CLI. Verifique qual das identidades tem a função no projeto. Para um exercício local baseado na CLI, utilize `AzureCliCredential` em vez de atribuir permissões a uma identidade não pretendida.

### A janela de início de sessão falha no Windows ou não consegue abrir remotamente

Se ocorrer um erro do Windows Web Account Manager (WAM), experimente iniciar sessão com o browser: execute `az config set core.enable_broker_on_windows=false` e, em seguida, `az login --tenant "<tenant-id>"`. Volte a definir a opção como `true` para restaurar o WAM. No caso do Codespaces, SSH ou de outro ambiente sem browser, execute `az login --tenant "<tenant-id>" --use-device-code` **no terminal remoto** e siga as instruções. Consulte [início de sessão interativo na CLI do Azure](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### Erros de verificação de certificados SSL no macOS

Se estiver a utilizar o macOS e encontrar um erro semelhante a:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Este é um problema conhecido do Python no macOS, em que os certificados SSL do sistema não são automaticamente considerados fidedignos. Experimente as seguintes soluções pela ordem indicada:

**Opção 1: Execute o script Install Certificates do Python (recomendado)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Opção 2: Instale e utilize `truststore`**

```bash
pip install truststore
```

Em seguida, adicione o seguinte no início do bloco de notas ou script, antes de efetuar quaisquer chamadas de rede:

```python
import truststore
truststore.inject_into_ssl()
```

## Tem alguma dificuldade?

Se tiver algum problema ao executar esta configuração, junte-se ao nosso <a href="https://discord.gg/kzRShWzttr" target="_blank">Discord da comunidade Azure AI</a> ou <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">crie uma issue</a>.

## Próxima lição

Está agora pronto para executar o código deste curso. Boa aprendizagem sobre o mundo dos agentes de IA! 

[Introdução aos agentes de IA e casos de utilização de agentes](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->