# AGENTS.md

## Visão geral do projeto

Este repositório contém «AI Agents for Beginners» — um curso educativo abrangente que ensina tudo o que é necessário para criar agentes de IA. O curso é composto por 18 lições (numeradas de 00 a 18) que abrangem os fundamentos, padrões de conceção, frameworks, implementação em produção, agentes locais/no dispositivo e segurança de agentes de IA.

**Tecnologias principais:**
- Python 3.12+
- Notebooks Jupyter para aprendizagem interativa
- Frameworks de IA: Microsoft Agent Framework (MAF)
- Plataforma na cloud: Microsoft Foundry e Microsoft Foundry Agent Service

**Arquitetura:**
- Estrutura baseada em lições (Diretórios 00-18)
- Cada lição inclui: documentação README, exemplos de código (notebooks Jupyter)e imagens
- Suporte multilingue através de um sistema de tradução automatizado
- Notebooks Python ao longo das lições, que usam principalmente o Microsoft Agent Framework para exemplos na cloud, com exceções específicas de fornecedores e de execução local

## Comandos de configuração

### Pré-requisitos
- Python 3.12 ou superior
- Subscrição do Azure (para o Microsoft Foundry)
- Azure CLI instalado e autenticado (`az login`)

### Configuração inicial

1. **Clonar ou criar uma bifurcação do repositório:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **Criar e ativar um ambiente virtual Python:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Instalar as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configurar as variáveis de ambiente:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### Variáveis de ambiente necessárias

Para o **Microsoft Foundry** (Necessárias):
- `AZURE_AI_PROJECT_ENDPOINT` - Ponto final do projeto Microsoft Foundry
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - Nome da implementação do modelo (por exemplo, gpt-5-mini)

Para a **integração de pesquisa opcional na Lição 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) ponto final do serviço
- `AZURE_SEARCH_API_KEY` - Chave de consulta para um índice existente. O notebook Python da Lição 05 utiliza dados em memória.

Autenticação: execute `az login` antes de executar os notebooks (utiliza `AzureCliCredential`).

## Fluxo de trabalho de desenvolvimento

### Executar notebooks Jupyter

Cada lição inclui vários notebooks Jupyter para frameworks diferentes:

1. **Iniciar o Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Aceder ao diretório de uma lição** (por exemplo, `01-intro-to-ai-agents/code_samples/`)

3. **Abrir e executar os notebooks:**
   - `*-python-agent-framework.ipynb` - Com o Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` - Com o Microsoft Agent Framework (.NET)

### Trabalhar com o Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- Requer uma subscrição do Azure
- Utiliza `FoundryChatClient` para a Responses API do projeto; `as_agent()` cria um agente no processo, não um recurso no portal.
- Pronto para produção, com observabilidade integrada
- Padrão de ficheiro: `*-python-agent-framework.ipynb`

## Instruções de teste

Este é um repositório educativo com código de exemplo, e não código de produção com testes automatizados. Para verificar a configuração e as alterações:

### Testes manuais

1. **Testar o ambiente Python:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **Testar a execução dos notebooks:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **Verificar as variáveis de ambiente:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### Executar notebooks individuais

Abra os notebooks no Jupyter e execute as células sequencialmente. Cada notebook é autónomo e inclui:
- Instruções de importação
- Carregamento da configuração
- Implementações de agentes de exemplo
- Resultados esperados em células Markdown

### Testar rapidamente os agentes implementados

Para as lições em que um agente é implementado como agente alojado no Microsoft Foundry (01, 04, 05, 16), o repositório inclui catálogos de testes rápidos em `tests/` que são executados pelo `.github/workflows/smoke-test.yml` fluxo de trabalho através da ação [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) . Estes constituem uma verificação ligeira após a implementação: (o agente está acessível e a cumprir as expectativas básicas das instruções?), complementando o pipeline de avaliação das Lições 10 e 16. Consulte [o/README.md](./tests/README.md) dos testes para ver o mapeamento entre o catálogo, a lição e o agente. A Lição 17 é executada localmente com o Foundry Local e não tem um ponto final alojado, pelo que é validada através da execução direta do respetivo notebook.

## Estilo de código

### Convenções de Python

- **Versão do Python**: 3.12+
- **Estilo de código**: Siga as convenções padrão do Python PEP 8
- **Notebooks**: Utilize células Markdown claras para explicar os conceitos
- **Importações**: Agrupe as importações da biblioteca padrão, de terceiros e locais

### Convenções para notebooks Jupyter

- Inclua células Markdown descritivas antes das células de código
- Adicione exemplos de resultados nos notebooks como referência
- Utilize nomes de variáveis claros e relacionados com os conceitos da lição
- Mantenha a ordem de execução do notebook linear (célula 1 → 2 → 3...)

### Organização de ficheiros

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## Compilação e implementação

### Compilar a documentação

Este repositório utiliza Markdown para a documentação:
- Ficheiros README.md em cada pasta de lição
- README.md principal na raiz do repositório
- Sistema de tradução automatizado através do GitHub Actions

### Pipeline de CI/CD

Localizado em `.github/workflows/`:

1. **co-op-translator.yml** - Tradução automática para mais de 50 idiomas
2. **welcome-issue.yml** - Dá as boas-vindas a quem cria novas issues
3. **welcome-pr.yml** - Dá as boas-vindas a quem contribui com novos pull requests

### Implementação

Este é um repositório educativo — não existe um processo de implementação. Os utilizadores podem:
1. Criar uma bifurcação ou clonar o repositório
2. Executar os notebooks localmente ou no GitHub Codespaces
3. Aprender modificando e experimentando os exemplos

## Orientações para pull requests

### Antes de submeter

1. **Teste as suas alterações:**
   - Execute integralmente os notebooks afetados
   - Verifique se todas as células são executadas sem erros
   - Confirme se os resultados são adequados

2. **Atualizações da documentação:**
   - Atualize o README.md se adicionar novos conceitos
   - Adicione comentários aos notebooks para explicar código complexo
   - Certifique-se de que as células Markdown explicam o objetivo

3. **Alterações aos ficheiros:**
   - Evite submeter ficheiros `.env` de (utilize `.env.example`)
   - Não submeta `venv/` nem `__pycache__/` diretórios
   - Mantenha os resultados dos notebooks quando demonstrarem conceitos
   - Remova ficheiros temporários e cópias de segurança de notebooks (`*-backup.ipynb`)

### Formato dos títulos dos PR

Utilize títulos descritivos:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Verificações obrigatórias

- Os notebooks devem ser executados sem erros
- Os ficheiros README devem ser claros e rigorosos
- Siga os padrões de código existentes no repositório
- Mantenha a consistência com as outras lições

## Notas adicionais

### Problemas frequentes

1. **Incompatibilidade da versão do Python:**
   - Certifique-se de que utiliza Python 3.12+
   - Alguns pacotes podem não funcionar com versões mais antigas
   - Utilize `python3 -m venv` para especificar explicitamente a versão do Python

2. **Variáveis de ambiente:**
   - Crie sempre `.env` a partir de `.env.example`
   - Não submeta o `.env` ficheiro (que está em `.gitignore`)
   - Inicie sessão com `az login` para autenticação Entra ID sem chave

3. **Conflitos entre pacotes:**
   - Utilize um ambiente virtual novo
   - Instale a partir de `requirements.txt` em vez de instalar pacotes individualmente
   - Alguns notebooks podem exigir pacotes adicionais mencionados nas respetivas células Markdown

4. **Serviços do Azure:**
   - Os serviços do Azure AI requerem uma subscrição ativa
   - Algumas funcionalidades são específicas de determinadas regiões
   - Certifique-se de que a implementação do modelo do Azure OpenAI suporta a Responses API

### Percurso de aprendizagem

Progressão recomendada pelas lições:
1. **00-course-setup** - Comece aqui para configurar o ambiente
2. **01-intro-to-ai-agents** - Compreenda os fundamentos dos agentes de IA
3. **02-explore-agentic-frameworks** - Conheça diferentes frameworks
4. **03-agentic-design-patterns** - Padrões de conceção fundamentais
5. Continue sequencialmente pelas lições numeradas

### Seleção de framework

Escolha o framework e o ambiente de execução de acordo com os seus objetivos:
- **A maioria dos exemplos Python na cloud**: Microsoft Agent Framework (MAF) com `FoundryChatClient`; `as_agent()` cria um agente no processo.
- **Exceções**: Alguns exemplos chamam diretamente o Azure OpenAI, e a Lição 17 utiliza o Foundry Local. Consulte o README da lição para conhecer os pré-requisitos.
- **Agentes de instruções do lado do servidor** requerem uma chamada explícita para criar uma versão do agente. O alojamento do código do framework é uma etapa de implementação separada; consulte as Lições 02 e 16.

### Obter ajuda

- Junte-se à [comunidade Microsoft Foundry no Discord](https://aka.ms/ai-agents/discord)
- Consulte os ficheiros README das lições para obter orientações específicas
- Consulte o [README.md](./README.md) principal para obter uma visão geral do curso
- Consulte [a configuração do curso](./00-course-setup/README.md) para instruções de configuração detalhadas

### Contribuir

Este é um projeto educativo aberto. São bem-vindas contribuições para:
- Melhorar os exemplos de código
- Corrigir gralhas ou erros
- Adicionar comentários esclarecedores
- Sugerir novos temas para as lições
- Traduzir para outros idiomas

Consulte [as issues do GitHub](https://github.com/microsoft/ai-agents-for-beginners/issues) para conhecer as necessidades atuais.

## Contexto específico do projeto

### Suporte multilingue

Este repositório utiliza um sistema de tradução automatizado:
- Suporte para mais de 50 idiomas
- Traduções nos diretórios `/translations/<lang-code>/` de
- O fluxo de trabalho do GitHub Actions trata das atualizações de tradução
- Os ficheiros de origem estão em inglês, na raiz do repositório

### Estrutura das lições

Cada lição segue um padrão consistente:
1. Miniatura de vídeo com ligação
2. Conteúdo escrito da lição (README.md)
3. Exemplos de código em vários frameworks
4. Objetivos de aprendizagem e pré-requisitos
5. Ligações para recursos de aprendizagem adicionais

### Convenção de nomes dos exemplos de código

Formato: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - Lição 1, MAF Python
- `14-sequential.ipynb` - Lição 14, padrões avançados do MAF
- `16-python-agent-framework.ipynb` - Lição 16, agente de suporte ao cliente para produção
- `17-local-agent-foundry-local.ipynb` - Lição 17, agente local com Foundry Local + Qwen

### Diretórios especiais

- `translated_images/` - Imagens localizadas para traduções
- `images/` - Imagens originais para o conteúdo em inglês
- `.devcontainer/` - Configuração do contentor de desenvolvimento do VS Code
- `.github/` - Fluxos de trabalho e modelos do GitHub Actions

### Dependências

Pacotes principais de `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework e integrações do curso
- `azure-ai-projects` - Projetos Microsoft Foundry e versões de agentes
- `azure-identity` - Autenticação do Azure (AzureCliCredential)
- `azure-search-documents` - Integração do Azure AI Search
- `mcp[cli]` - Suporte para Model Context Protocol

Os clientes A2A remotos opcionais utilizam `agent-framework-a2a` e `a2a-sdk`, fixados separadamente em `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->