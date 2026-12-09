# Configuração do curso

## Introdução

Esta lição aborda como executar os exemplos de código deste curso.

## Conecte-se com outros alunos e obtenha ajuda

Antes de começar a clonar seu repositório, entre no canal do [Discord do AI Agents For Beginners](https://aka.ms/ai-agents/discord) para obter ajuda com a configuração, tirar dúvidas sobre o curso ou se conectar com outros alunos.

## Clone ou faça um fork deste repositório

Para começar, clone ou faça um fork do repositório no GitHub. Isso criará sua própria versão do material do curso, que você poderá executar, testar e modificar!

Você pode fazer isso clicando no link para <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">fazer fork do repositório</a>

Agora você deve ter sua própria versão bifurcada deste curso no seguinte link:

![Repositório bifurcado](../../../translated_images/pt-BR/forked-repo.33f27ca1901baa6a.webp)

### Clone superficial (recomendado para o workshop / Codespaces)

  >O repositório completo pode ser grande (~3 GB) ao baixar todo o histórico e todos os arquivos. Se você participar apenas do workshop ou precisar somente de algumas pastas das lições, um clone superficial (ou um clone esparso) baixa bem menos dados.

#### Clone superficial rápido — histórico mínimo, todos os arquivos

Substitua `<your-username>` nos comandos abaixo pela URL do seu fork (ou pela URL do repositório upstream, se preferir).

Para clonar apenas o histórico do commit mais recente (download pequeno):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Para clonar uma ramificação específica:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Clone (esparso) parcial — blobs mínimos e apenas as pastas selecionadas

Isso usa clone parcial e sparse-checkout (requer Git 2.25+; recomenda-se uma versão moderna do Git com suporte a clone parcial):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Entre na pasta do repositório:

```bash
cd ai-agents-for-beginners
```

Depois, especifique quais pastas você quer (o exemplo abaixo mostra duas pastas):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Depois de clonar e verificar os arquivos, se você só precisar dos arquivos e quiser liberar espaço (sem histórico do Git), exclua os metadados do repositório (💀 irreversível — você perderá todas as funcionalidades do Git):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Usar o GitHub Codespaces (recomendado para evitar downloads grandes para sua máquina)

- Crie um novo Codespace para este repositório pela [interface do GitHub](https://github.com/codespaces).  

- No terminal do Codespace recém-criado, execute um dos comandos de clone superficial/ou clone esparso acima para trazer somente as pastas das lições necessárias para o espaço de trabalho do Codespace.
- Opcional: depois de clonar no Codespaces, remova .git para liberar espaço adicional (consulte os comandos de remoção acima).
- Observação: se preferir abrir o repositório diretamente no Codespaces (sem um clone adicional), lembre-se de que o Codespaces criará o ambiente devcontainer e ainda poderá provisionar mais recursos do que você precisa.

#### Dicas

- Sempre substitua a URL de clone pela do seu fork se quiser editar/e fazer commit.
- Se depois precisar de mais histórico ou arquivos, você poderá buscá-los ou ajustar o sparse-checkout para incluir pastas adicionais.

## Executar o código

Este curso oferece uma série de notebooks Jupyter que você pode executar para adquirir experiência prática na criação de agentes de IA.

Os notebooks do Foundry usam o **Microsoft Agent Framework (MAF)**. `FoundryChatClient` envia solicitações à **Responses API do seu projeto do Foundry**. O agente e suas ferramentas Python são executados no kernel; chamar `as_agent()` não publica um agente hospedado.

As instruções abaixo se aplicam aos `*-python-agent-framework.ipynb` notebooks. Outros exemplos em Python, incluindo os notebooks separados do Azure OpenAI e de modelos locais, têm seus próprios pré-requisitos.

## Requisitos

- Python 3.12 ou superior
  - **OBSERVAÇÃO**: Se você não tiver o Python 3.12 instalado, instale-o. Em seguida, crie seu ambiente virtual usando python3.12 para garantir que as versões corretas sejam instaladas do arquivo requirements.txt.
  
    >Exemplo

    Crie o diretório do ambiente virtual Python:

    ```bash
    python -m venv venv
    ```

    Depois, ative o ambiente virtual para:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10 ou superior: para os exemplos de código que usam .NET, instale o [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ou posterior. Depois, verifique a versão do SDK do .NET instalada:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Necessária para autenticação. Instale-a em [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Assinatura do Azure** — Necessária para acessar o Microsoft Foundry e o Microsoft Foundry Agent Service.
- **Projeto do Microsoft Foundry** — Um projeto com um modelo implantado (por exemplo, `gpt-5-mini`). Consulte a [Etapa 1](#step-1-create-a-microsoft-foundry-project) abaixo.

Incluímos um arquivo `requirements.txt` na raiz deste repositório que contém todos os pacotes Python necessários para executar os exemplos de código.

Você pode instalá-los executando o seguinte comando no terminal, na raiz do repositório:

```bash
pip install -r requirements.txt
```

Recomendamos criar um ambiente virtual Python para evitar conflitos e problemas.

## Configurar o VSCode

Verifique se você está usando a versão correta do Python no VSCode.

![imagem](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Configurar o Microsoft Foundry e o Microsoft Foundry Agent Service

### Etapa 1: criar um projeto do Microsoft Foundry

Você precisa de um **projeto** do Microsoft Foundry com um modelo implantado para executar os notebooks. Se você já tiver acesso a um, pule para a Etapa 2. Caso contrário, crie o projeto na experiência atual do Microsoft Foundry; não é necessário um hub.

1. Acesse [ai.azure.com](https://ai.azure.com) e entre com sua conta do Azure.
2. Selecione **Criar projeto** e siga as instruções para criar seu projeto.
3. No projeto, acesse **Criar** → **Modelos**, selecione um modelo compatível e implante-o.

### Etapa 2: obter o endpoint do projeto e o nome da implantação do modelo

No projeto, no portal do Microsoft Foundry:

- **Endpoint do projeto** — Acesse a página **Visão geral** e copie a URL do endpoint.

![Cadeia de conexão do projeto](../../../translated_images/pt-BR/project-endpoint.8cf04c9975bbfbf1.webp)

- **Nome da implantação do modelo** — Acesse **Criar** → **Modelos**, selecione o modelo implantado e anote o nome da implantação.

### Etapa 3: entrar no Azure com `az login`

Execute `az login` em um terminal **na máquina ou no Codespace que executa seu kernel Jupyter**. Escolha a assinatura que contém o projeto da Etapa 1.

#### Contas pessoais da Microsoft

Uma conta pessoal da Microsoft (como `@hotmail.com` ou `@outlook.com`) com uma assinatura gratuita ou pré-paga do Azure pode usar estes notebooks. Você **não** precisa de uma conta corporativa ou escolar nem de um novo locatário. Sua assinatura já está associada a um locatário do Microsoft Entra, geralmente chamado de **Diretório padrão**. Você ainda precisa de uma implantação de modelo disponível e de cota; as chamadas ao modelo podem gerar cobranças.

No portal do Azure, mude para o diretório que contém sua assinatura e copie o **ID do locatário em Microsoft Entra ID → Visão geral**. Se a assinatura correta já estiver selecionada na CLI, `az account show --query tenantId -o tsv` retorna o mesmo ID. Substitua os marcadores abaixo (incluindo os sinais de maior e menor):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Por quê? `az login`?** Estes notebooks usam `AzureCliCredential` e, portanto, usam a identidade da CLI que você escolheu, não outra conta armazenada em cache pelo editor. Não é necessária uma chave de API do modelo. Normalmente, você **não** informa `--scope`: o SDK solicita um token para o serviço. Se a CLI pedir explicitamente que você entre novamente para o público do Foundry, use `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Mantenha o prefixo `https://` .

#### Conceder ao aluno acesso ao projeto

Para executar estes notebooks usando uma implantação existente, use **Foundry User** (anteriormente **Azure AI User**) no **projeto do Foundry**, ou permissões equivalentes do plano de dados herdadas do recurso pai. Esta função permite inferência no projeto e criação de agentes. A permissão para visualizar ou gerenciar o recurso do Azure não concede, por si só, acesso ao plano de dados. Criar um projeto e implantar um modelo na Etapa 1 são tarefas administrativas separadas.

Em **Controle de acesso (IAM)**, do projeto, verifique o acesso do aluno antes de adicionar uma função. Se necessário, peça a alguém com permissão para atribuir funções nesse escopo (por exemplo, um **Owner** nesse escopo) para executar o seguinte comando. Use o **ID de objeto do usuário do aluno no locatário do projeto**, e não o e-mail, o ID do locatário ou o ID da assinatura. O aluno pode obtê-lo depois de entrar usando `az ad signed-in-user show --query id -o tsv`. Copie o **ID do recurso** (completo do Azure do projeto, que termina em `/accounts/<account>/projects/<project>`) nas propriedades do portal; ele **não é** o endpoint HTTPS.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Este é o ID estável da função recomendado em [Microsoft Learn: controle de acesso baseado em função para o Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Aguarde alguns minutos para que uma nova atribuição entre em vigor.

### Etapa 4: criar seu arquivo `.env` de configuração

Copie o arquivo de exemplo:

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

| Variável | Onde encontrar |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Portal do Foundry → seu projeto → página **Visão geral** → URL |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Portal do Foundry → **Criar** → **Modelos** → nome da implantação do modelo implantado |
| `AZURE_TENANT_ID` (opcional) | Defina como o ID do locatário da Etapa 3 para direcionar as solicitações de token ao diretório do projeto. Deixe sem definir para usar o diretório ativo da CLI. |

Isso é tudo para a maioria das lições! Os notebooks serão autenticados automaticamente por meio da sua sessão `az login` do Azure CLI.

### Etapa 5: instalar dependências do Python

```bash
pip install -r requirements.txt
```

Execute isto no ambiente virtual criado anteriormente e, em seguida, selecione esse ambiente como kernel Jupyter do notebook.

### Verificar sua configuração

- [ ] Execute `az account show` no ambiente do kernel. Verifique `tenantId` e a assinatura `id` em relação ao diretório e à assinatura exibidos para o projeto do Foundry no portal do Azure.
- [ ] Execute `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. Um registro de data e hora indica que o Entra emitiu um token do Foundry; a consulta evita exibir o próprio token. Isso **não** testa as permissões do projeto.
- [ ] Abra o recurso e o projeto do Foundry dessa assinatura. Compare o **Visão geral → Endpoint do projeto** com `AZURE_AI_PROJECT_ENDPOINT` no seu `.env`, incluindo o nome do host da conta e `/api/projects/<project-name>`. Verifique o nome da implantação no mesmo projeto. A URL, por si só, não identifica a assinatura nem o locatário.
- [ ] Após `az login`, `az account set` ou uma `.env` edição, reinicie o kernel Jupyter e execute o notebook desde a primeira célula. As verificações preliminares validam a configuração e a obtenção do token; a primeira execução do agente verifica o acesso ao serviço. Não compartilhe tokens nem a saída da conta sem redigir informações ao pedir ajuda.

## Configuração opcional: Foundry IQ (Azure AI Search; lições 5 e 16)

As lições 5 e 16 usam uma **base de conhecimento na memória** por padrão. A lição 5 nunca se conecta a um serviço do Search. A lição 16 usa um índice existente somente quando **ambos** `AZURE_SEARCH_SERVICE_ENDPOINT` e `AZURE_SEARCH_API_KEY` estão definidos. Ela apenas consulta o índice; portanto, use uma **chave de consulta**, e não uma chave de administrador. Consulte os [pré-requisitos da lição 16](../16-deploying-scalable-agents/README.md#prerequisites) para ver os campos do índice.

As etapas de RBAC abaixo se aplicam ao guia separado de criação de índice e ao seu próprio código. Ignore-as para os notebooks das lições; elas não habilitam o Search sem chave na lição 16.

1. **Habilite o acesso baseado em função** no serviço de pesquisa:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Atribua a si mesmo as funções necessárias para** (criar/carregar índices e consultar):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Adicione o endpoint** ao seu `.env` arquivo:

| Variável | Onde encontrar |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Portal do Azure → seu recurso do **Azure AI Search** → **Visão geral** → URL |
| `AZURE_SEARCH_API_KEY` | Para a integração opcional da lição 16: Portal do Azure → seu serviço de pesquisa → **Configurações** → **Chaves** → **Gerenciar chaves de consulta** |

> **Por que não usar chave??** As chaves de administrador concedem acesso total de gravação ao serviço de pesquisa e podem vazar por meio de arquivos `.env` . Com RBAC, sua `az login` identidade é usada — o mesmo padrão sem chave do Microsoft Entra ID que os notebooks do curso usam (por meio de `AzureCliCredential` / `DefaultAzureCredential`). Consulte [Conectar-se ao Azure AI Search usando funções](https://learn.microsoft.com/azure/search/search-security-rbac).

Consulte o [guia de configuração do Azure AI Search](./AzureSearch.md) para ver exemplos completos de criação de índice em Python e .NET.

## Configuração adicional para notebooks que chamam o Azure OpenAI diretamente

A variante do Azure OpenAI na Lição 2 e o notebook de mensagens do sistema na Lição 6 chamam o **Azure OpenAI** diretamente, em vez de passar por um projeto do Foundry. Defina as seguintes variáveis somente para os exemplos que as usam; elas não são necessárias para `*-python-agent-framework.ipynb`.

| Variável | Onde encontrá-la |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Portal do Azure → seu recurso **Azure OpenAI** → **Chaves e Ponto de Extremidade** → Ponto de extremidade (por exemplo, `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | O nome do modelo implantado (por exemplo, `gpt-5-mini`) compatível com a API Responses |
| `AZURE_OPENAI_API_KEY` | Opcional — somente se você usar autenticação baseada em chave em vez de `az login` / ID do Entra |

> A API Responses usa o ponto de extremidade estável `/openai/v1/`, portanto não é necessário usar `api-version`. Entre com `az login` para usar a autenticação do Entra ID sem chave.

## Provedor alternativo: MiniMax (compatível com OpenAI)

[MiniMax](https://platform.minimaxi.com/) oferece modelos com contexto amplo (até 204K tokens) por meio de uma API compatível com OpenAI. Como o `OpenAIChatClient` do Microsoft Agent Framework funciona com qualquer ponto de extremidade compatível com OpenAI, você pode usar o MiniMax como alternativa direta nas lições que usam `OpenAIChatClient`.

Adicione estas variáveis ao seu arquivo `.env`:

| Variável | Onde encontrá-la |
|----------|-----------------|
| `MINIMAX_API_KEY` | [Plataforma MiniMax](https://platform.minimaxi.com/) → Chaves de API |
| `MINIMAX_BASE_URL` | Use `https://api.minimax.io/v1` (valor padrão) |
| `MINIMAX_MODEL_ID` | Nome do modelo a ser usado (por exemplo, `MiniMax-M3`) |

**Exemplos de modelos**: `MiniMax-M3` (recomendado), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (respostas mais rápidas). Os nomes e a disponibilidade dos modelos podem mudar com o tempo, e o acesso a um determinado modelo pode depender da sua conta.

Os exemplos de código que usam `OpenAIChatClient` (por exemplo, o fluxo de trabalho de reserva de hotel da Lição 14) detectarão e usarão automaticamente sua configuração do MiniMax quando `MINIMAX_API_KEY` estiver definido.

## Provedor alternativo: Novita AI (compatível com OpenAI)

[Novita AI](https://novita.ai/llm-api) oferece uma API compatível com OpenAI para LLMs de código aberto e de ponta (DeepSeek, Llama, Qwen e outros). Como o `OpenAIChatClient` do Microsoft Agent Framework funciona com qualquer ponto de extremidade compatível com OpenAI, você pode usar a Novita AI como alternativa direta ao Azure OpenAI ou OpenAI.

Adicione estas variáveis ao seu arquivo `.env`:

| Variável | Onde encontrá-la |
|----------|-----------------|
| `NOVITA_API_KEY` | [Painel da Novita AI](https://novita.ai/settings/key-management) → Chaves de API |
| `NOVITA_BASE_URL` | Use `https://api.novita.ai/openai/v1` (valor padrão) |
| `NOVITA_MODEL_ID` | Nome do modelo a ser usado (por exemplo, `moonshotai/kimi-k3`) |

**Exemplos de modelos**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. A Novita AI também hospeda muitas outras famílias de modelos de código aberto (Llama, Qwen, GLM e outros) — consulte a [biblioteca de modelos da Novita AI](https://novita.ai/llm-api) para ver a lista atual de modelos disponíveis e seus IDs.

Os exemplos atuais não usam automaticamente as variáveis `NOVITA_*`. Para usar a Novita AI, passe esses valores explicitamente ao construir `OpenAIChatClient` no exemplo que estiver executando.

## Provedor alternativo: Foundry Local (execute modelos no dispositivo)

[Foundry Local](https://foundrylocal.ai) é um ambiente de execução leve que baixa, gerencia e disponibiliza modelos de linguagem **inteiramente em sua própria máquina** por meio de uma API compatível com OpenAI — sem necessidade de nuvem.

Como o `OpenAIChatClient` do Microsoft Agent Framework funciona com qualquer ponto de extremidade compatível com OpenAI, o Foundry Local é uma alternativa local direta ao Azure OpenAI.

**1. Instale o Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Baixe e execute um modelo** (isso também inicia o serviço local):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Instale o SDK do Python** usado para carregar o modelo e iniciar o ponto de extremidade local:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Aponte o Microsoft Agent Framework para seu modelo local:**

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

> **Observação:** O Foundry Local disponibiliza um ponto de extremidade de **Chat Completions** compatível com OpenAI. Use-o para desenvolvimento local e cenários offline. Para ter acesso a todos os recursos da **API Responses** (conversas com estado etc.), use o Azure OpenAI ou um projeto do Microsoft Foundry.

## Configuração adicional para a Lição 8 (fluxo de trabalho de fundamentação com o Bing)

O exemplo de fluxo de trabalho condicional da Lição 8 usa **Grounding com o Bing Search**. Ele exige um recurso Bing separado e pago, conectado ao seu projeto do Foundry, além de uma implantação de modelo compatível com a ferramenta. Peça a um administrador do projeto para provisionar e conectar o recurso; os usuários que usam os notebooks no dia a dia só precisam de permissão para usar a conexão existente do projeto. Consulte [Fundamente agentes com ferramentas do Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) para ver as etapas de configuração atuais.

Defina esta variável em `.env` se planeja executar o exemplo:

| Variável | Onde encontrá-la |
|----------|-----------------|
| `BING_CONNECTION_ID` | No projeto do Foundry, abra **Conexões**, selecione a conexão do Bing Search e copie a ID completa da conexão do projeto. Consulte o [guia de configuração do Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Solução de problemas

### “Falha na autenticação no locatário” ou erros AADSTS

Verifique o diretório do projeto, execute `az login --tenant "<tenant-id>"` e selecione novamente a assinatura. Se você definiu `AZURE_TENANT_ID`, ela deve corresponder. Conclua qualquer solicitação interativa de MFA ou consentimento. Se o erro persistir, use o código AADSTS específico para diagnosticá-lo; criar um novo diretório não concede acesso ao projeto existente.

### PermissionDenied 401 ou 403

Um **401** geralmente significa que o serviço não aceitou o token: verifique o login, o locatário, o ponto de extremidade do projeto e o público-alvo do token em [Verifique sua configuração](#verify-your-setup). Um **403** após a obtenção bem-sucedida do token geralmente significa que a entidade autenticada não tem a função **Foundry User** nesse projeto. Verifique a atribuição efetiva, o escopo e o tempo de propagação antes de tentar novamente. Uma chamada direta bem-sucedida a um modelo do Azure OpenAI não comprova o acesso ao Foundry Agent Service.

### O terminal funciona, mas o notebook não

No VS Code, use **Selecionar Kernel** para escolher o ambiente Python em que você instalou `requirements.txt`. Se não tiver certeza, verifique `import sys; print(sys.executable)` no notebook. Um terminal local, um kernel remoto e um Codespace podem ter sessões CLI diferentes. Entre no ambiente em que o kernel é executado, verifique se há variáveis de shell antigas sobrescrevendo `.env`, reinicie o kernel e execute novamente desde a primeira célula. A conta do Azure no VS Code pode ser diferente de `az account show`; estes notebooks usam deliberadamente esta última.

Se outro exemplo usar `DefaultAzureCredential`, [a cadeia de credenciais](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) poderá selecionar uma entidade de serviço configurada no ambiente, uma identidade gerenciada ou uma identidade em cache do VS Code antes da CLI. Verifique qual identidade tem a função no projeto. Para um exercício local baseado na CLI, use `AzureCliCredential` em vez de atribuir permissões a uma identidade não pretendida.

### A janela de login falha no Windows ou não abre remotamente

Em caso de erro do Windows Web Account Manager (WAM), tente entrar pelo navegador: execute `az config set core.enable_broker_on_windows=false` e depois `az login --tenant "<tenant-id>"`. Redefina a opção para `true` para restaurar o WAM. No Codespaces, SSH ou em outro ambiente sem navegador, execute `az login --tenant "<tenant-id>" --use-device-code` **no terminal remoto** e siga as instruções. Consulte [login interativo na CLI do Azure](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### Erros de verificação de certificado SSL no macOS

Se você estiver no macOS e encontrar um erro como:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Este é um problema conhecido do Python no macOS, em que os certificados SSL do sistema não são confiáveis automaticamente. Tente as soluções a seguir, nesta ordem:

**Opção 1: Execute o script de instalação de certificados do Python (recomendado)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Opção 2: Instale e use `truststore`**

```bash
pip install truststore
```

Em seguida, adicione o seguinte no início do notebook ou script, antes de fazer qualquer chamada de rede:

```python
import truststore
truststore.inject_into_ssl()
```

## Está com dificuldades?

Se tiver algum problema ao executar esta configuração, entre no nosso <a href="https://discord.gg/kzRShWzttr" target="_blank">Discord da Comunidade Azure AI</a> ou <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">crie um problema</a>.

## Próxima lição

Agora você está pronto para executar o código deste curso. Divirta-se aprendendo mais sobre o mundo dos agentes de IA!

[Introdução aos agentes de IA e casos de uso de agentes](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->