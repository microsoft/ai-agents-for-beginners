# AGENTS.md

## Visão geral do projeto

Este repositório contém "AI Agents for Beginners" — um curso educacional abrangente que ensina tudo o que é necessário para criar agentes de IA. O curso consiste em 18 lições (numeradas de 00 a 18) que abordam fundamentos, padrões de design, frameworks, implantação em produção, agentes locais/em dispositivos e segurança de agentes de IA.

**Principais tecnologias:**
- Python 3.12+
- Jupyter Notebooks para aprendizado interativo
- Frameworks de IA: Microsoft Agent Framework (MAF)
- Plataforma de nuvem: Microsoft Foundry e Microsoft Foundry Agent Service

**Arquitetura:**
- Estrutura baseada em lições (diretórios de 00 a 18)
- Cada lição contém: documentação README, exemplos de código (Jupyter notebooks), e imagens
- Suporte a vários idiomas por meio de um sistema de tradução automatizado
- Notebooks Python nas lições, usando principalmente o Microsoft Agent Framework para exemplos na nuvem, com exceções específicas de provedores e ambientes de execução locais

## Comandos de configuração

### Pré-requisitos
- Python 3.12 ou superior
- Assinatura do Azure (para o Microsoft Foundry)
- Azure CLI instalada e autenticada (`az login`)

### Configuração inicial

1. **Clone o repositório ou crie um fork:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Crie e ative um ambiente virtual Python:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure as variáveis de ambiente:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### Variáveis de ambiente necessárias

Para **Microsoft Foundry** (Obrigatório):
- `AZURE_AI_PROJECT_ENDPOINT` - Endpoint do projeto Microsoft Foundry
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - Nome da implantação do modelo (por exemplo, gpt-5-mini)

Para a **integração opcional de pesquisa na lição 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Endpoint do serviço Foundry IQ (Azure AI Search) do serviço
- `AZURE_SEARCH_API_KEY` - Chave de consulta para um índice existente. O notebook Python da lição 05 usa dados em memória.

Autenticação: execute `az login` antes de executar os notebooks (usa `AzureCliCredential`).

## Fluxo de trabalho de desenvolvimento

### Executando Jupyter Notebooks

Cada lição contém vários Jupyter notebooks para diferentes frameworks:

1. **Inicie o Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Navegue até o diretório de uma lição** (por exemplo, `01-intro-to-ai-agents/code_samples/`)

3. **Abra e execute os notebooks:**
   - `*-python-agent-framework.ipynb` - Usando o Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` - Usando o Microsoft Agent Framework (.NET)

### Trabalhando com o Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- Requer uma assinatura do Azure
- Usa `FoundryChatClient` para a Responses API do projeto; `as_agent()` cria um agente no próprio processo, não um recurso no portal.
- Pronto para produção, com observabilidade integrada
- Padrão de arquivo: `*-python-agent-framework.ipynb`

## Instruções de teste

Este é um repositório educacional com exemplos de código, e não código de produção com testes automatizados. Para verificar sua configuração e suas alterações:

### Testes manuais

1. **Teste o ambiente Python:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **Teste a execução dos notebooks:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **Verifique as variáveis de ambiente:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Executando notebooks individualmente

Abra os notebooks no Jupyter e execute as células em sequência. Cada notebook é independente e inclui:
- Instruções de importação
- Carregamento de configurações
- Exemplos de implementações de agentes
- Saídas esperadas em células Markdown

### Testes de verificação inicial de agentes implantados

Para as lições em que um agente é implantado como agente hospedado no Microsoft Foundry (01, 04, 05, 16), o repositório fornece catálogos de testes de verificação inicial em `tests/` que são executados pelo fluxo de trabalho `.github/workflows/smoke-test.yml` por meio da ação [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) . Eles são uma verificação leve após a implantação (o agente está acessível e atende às expectativas básicas dos prompts?), complementando o pipeline de avaliação das lições 10 e 16. Consulte [tests/README.md](./tests/README.md) para ver o mapeamento entre catálogos, lições e agentes. A lição 17 é executada localmente com o Foundry Local e não tem endpoint hospedado, por isso é validada pela execução direta do notebook.

## Estilo de código

### Convenções de Python

- **Versão do Python**: 3.12+
- **Estilo de código**: Siga as convenções padrão PEP 8 do Python
- **Notebooks**: Use células Markdown claras para explicar os conceitos
- **Importações**: Agrupe as importações por biblioteca padrão, terceiros e locais

### Convenções de Jupyter Notebook

- Inclua células Markdown descritivas antes das células de código
- Adicione exemplos de saída nos notebooks para referência
- Use nomes de variáveis claros que correspondam aos conceitos da lição
- Mantenha a ordem de execução do notebook linear (célula 1 → 2 → 3...)

### Organização de arquivos

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## Build e implantação

### Geração da documentação

Este repositório usa Markdown para documentação:
- Arquivos README.md em cada pasta de lição
- README.md principal na raiz do repositório
- Sistema de tradução automatizado via GitHub Actions

### CI/Pipeline de CD

Localizado em `.github/workflows/`:

1. **co-op-translator.yml** - Tradução automática para mais de 50 idiomas
2. **welcome-issue.yml** - Dá boas-vindas a quem cria novas issues
3. **welcome-pr.yml** - Dá boas-vindas a quem contribui com novos pull requests

### Implantação

Este é um repositório educacional, sem processo de implantação. Os usuários:
1. Criam um fork ou clonam o repositório
2. Executam notebooks localmente ou no GitHub Codespaces
3. Aprendem modificando e experimentando os exemplos

## Diretrizes para pull requests

### Antes de enviar

1. **Teste suas alterações:**
   - Execute completamente os notebooks afetados
   - Verifique se todas as células são executadas sem erros
   - Verifique se as saídas são adequadas

2. **Atualizações da documentação:**
   - Atualize o README.md ao adicionar novos conceitos
   - Adicione comentários nos notebooks para códigos complexos
   - Certifique-se de que as células Markdown expliquem o propósito

3. **Alterações de arquivos:**
   - Evite fazer commit de arquivos `.env` gerados (use `.env.example`)
   - Não faça commit dos diretórios `venv/` ou `__pycache__/` gerados
   - Mantenha as saídas dos notebooks quando demonstrarem conceitos
   - Remova arquivos temporários e notebooks de backup (`*-backup.ipynb`)

### Formato do título do PR

Use títulos descritivos:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Verificações obrigatórias

- Os notebooks devem ser executados sem erros
- Os arquivos README devem ser claros e precisos
- Siga os padrões de código existentes no repositório
- Mantenha a consistência com as outras lições

## Observações adicionais

### Problemas comuns

1. **Versão incompatível do Python:**
   - Certifique-se de usar Python 3.12+
   - Alguns pacotes podem não funcionar com versões mais antigas
   - Use `python3 -m venv` para especificar explicitamente a versão do Python

2. **Variáveis de ambiente:**
   - Sempre crie `.env` a partir de `.env.example`
   - Não faça commit do arquivo `.env` de configuração (ele está em `.gitignore`)
   - Autentique-se com `az login` para autenticação do Entra ID sem chave

3. **Conflitos de pacotes:**
   - Use um ambiente virtual novo
   - Instale a partir de `requirements.txt` em vez de instalar pacotes individualmente
   - Alguns notebooks podem exigir pacotes adicionais mencionados em suas células Markdown

4. **Serviços do Azure:**
   - Os serviços de IA do Azure exigem uma assinatura ativa
   - Alguns recursos são específicos de determinadas regiões
   - Certifique-se de que a implantação do modelo Azure OpenAI ofereça suporte à Responses API

### Trilha de aprendizado

Progressão recomendada pelas lições:
1. **00-course-setup** - Comece aqui para configurar o ambiente
2. **01-intro-to-ai-agents** - Entenda os fundamentos dos agentes de IA
3. **02-explore-agentic-frameworks** - Conheça diferentes frameworks
4. **03-agentic-design-patterns** - Principais padrões de design
5. Continue pelas lições numeradas em sequência

### Escolha do framework

Escolha o framework e o ambiente de execução de acordo com seus objetivos:
- **Maioria dos exemplos Python na nuvem**: Microsoft Agent Framework (MAF) com `FoundryChatClient`; `as_agent()` cria um agente no próprio processo.
- **Exceções**: Alguns exemplos chamam o Azure OpenAI diretamente, e a lição 17 usa o Foundry Local. Consulte o README da lição para conhecer seus pré-requisitos.
- **Agentes de prompt no servidor** exigem uma chamada explícita para criar uma versão do agente. Hospedar o código do framework é uma etapa separada de implantação; consulte as lições 02 e 16.

### Como obter ajuda

- Participe do [Microsoft Foundry Community Discord](https://aka.ms/ai-agents/discord)
- Consulte os arquivos README das lições para obter orientações específicas
- Consulte o [README.md](./README.md) principal para uma visão geral do curso
- Consulte [Course Setup](./00-course-setup/README.md) para instruções detalhadas de configuração

### Como contribuir

Este é um projeto educacional aberto. Contribuições são bem-vindas:
- Melhore os exemplos de código
- Corrija erros de digitação ou outros erros
- Adicione comentários explicativos
- Sugira novos tópicos para lições
- Traduza para outros idiomas

Consulte [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) para conhecer as necessidades atuais.

## Contexto específico do projeto

### Suporte a vários idiomas

Este repositório usa um sistema de tradução automatizado:
- Mais de 50 idiomas disponíveis
- Traduções nos diretórios `/translations/<lang-code>/` correspondentes
- O fluxo de trabalho do GitHub Actions gerencia as atualizações das traduções
- Os arquivos de origem estão em inglês na raiz do repositório

### Estrutura das lições

Cada lição segue um padrão consistente:
1. Miniatura do vídeo com link
2. Conteúdo escrito da lição (README.md)
3. Exemplos de código em vários frameworks
4. Objetivos de aprendizado e pré-requisitos
5. Links para recursos adicionais de aprendizado

### Nomenclatura dos exemplos de código

Formato: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - Lição 1, MAF Python
- `14-sequential.ipynb` - Lição 14, padrões avançados do MAF
- `16-python-agent-framework.ipynb` - Lição 16, agente de atendimento ao cliente em produção
- `17-local-agent-foundry-local.ipynb` - Lição 17, agente local com Foundry Local + Qwen

### Diretórios especiais

- `translated_images/` - Imagens localizadas para traduções
- `images/` - Imagens originais para o conteúdo em inglês
- `.devcontainer/` - Configuração do contêiner de desenvolvimento do VS Code
- `.github/` - Fluxos de trabalho e modelos do GitHub Actions

### Dependências

Principais pacotes de `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework e integrações do curso
- `azure-ai-projects` - Projetos e versões de agentes do Microsoft Foundry
- `azure-identity` - Autenticação do Azure (AzureCliCredential)
- `azure-search-documents` - Integração com o Azure AI Search
- `mcp[cli]` - Suporte ao Model Context Protocol

Clientes A2A remotos opcionais usam `agent-framework-a2a` e `a2a-sdk`, com versões fixadas separadamente em `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->