# AGENTS.md

## Descrição geral do projeto

Este repositório contém «AI Agents for Beginners» — um curso educativo abrangente que ensina tudo o que é necessário para criar agentes de IA. O curso é composto por 18 aulas ((numeradas de 00 a 18) que abrangem fundamentos, padrões de conceção, frameworks, implementação em produção, agentes locais/em dispositivos e segurança de agentes de IA.

**Tecnologias principais:**
- Python 3.12 ou superior
- Notebooks Jupyter para aprendizagem interativa
- Frameworks de IA: Microsoft Agent Framework (MAF)
- Plataforma na cloud: Microsoft Foundry e Microsoft Foundry Agent Service

**Arquitetura:**
- Estrutura organizada por aulas (Diretórios 00-18)
- Cada aula inclui: documentação README, exemplos de código (notebooks Jupyter)e imagens
- Suporte multilingue através de um sistema de tradução automatizado
- Notebooks Python ao longo das aulas, que utilizam principalmente o Microsoft Agent Framework nos exemplos para a cloud, com exceções específicas de fornecedores e de ambientes de execução locais

## Comandos de configuração

### Pré-requisitos
- Python 3.12 ou superior
- Subscrição do Azure (para Microsoft Foundry)
- Azure CLI instalado e autenticado (`az login`)

### Configuração inicial

1. **Clone ou crie um fork do repositório:**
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

Para **Microsoft Foundry** (Necessário):
- `AZURE_AI_PROJECT_ENDPOINT` - Ponto final do projeto Microsoft Foundry
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - Nome da implementação do modelo (por exemplo, gpt-5-mini)

Para a **integração de pesquisa opcional na aula 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) ponto final do serviço
- `AZURE_SEARCH_API_KEY` - Chave de consulta para um índice existente. O notebook Python da aula 05 utiliza dados na memória.

Autenticação: execute `az login` antes de executar os notebooks (utiliza `AzureCliCredential`).

## Fluxo de trabalho de desenvolvimento

### Executar notebooks Jupyter

Cada aula inclui vários notebooks Jupyter para diferentes frameworks:

1. **Inicie o Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **Navegue até ao diretório de uma aula** (por exemplo, `01-intro-to-ai-agents/code_samples/`)

3. **Abra e execute os notebooks:**
   - `*-python-agent-framework.ipynb` - Com Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` - Com Microsoft Agent Framework (.NET)

### Trabalhar com Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- Requer uma subscrição do Azure
- Utiliza `FoundryChatClient` para a API Responses do projeto; `as_agent()` cria um agente no processo, não um recurso no portal.
- Pronto para produção, com observabilidade integrada
- Padrão de ficheiro: `*-python-agent-framework.ipynb`

## Instruções de teste

Este é um repositório educativo com código de exemplo, e não código de produção com testes automatizados. Para verificar a configuração e as alterações:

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

### Executar notebooks individuais

Abra os notebooks no Jupyter e execute as células sequencialmente. Cada notebook é autónomo e inclui:
- Instruções de importação
- Carregamento da configuração
- Implementações de agentes de exemplo
- Resultados esperados nas células Markdown

### Testes básicos dos agentes implementados

Nas aulas em que um agente é implementado como agente alojado no Microsoft Foundry (01, 04, 05, 16), o repositório inclui catálogos de testes básicos em `tests/` que são executados pelo `.github/workflows/smoke-test.yml` workflow através da ação [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) . Estes constituem uma verificação ligeira após a implementação (para confirmar se o agente está acessível e segue as expectativas básicas das instruções.), complementando o pipeline de avaliação das aulas 10 e 16. Consulte o [ficheiro README.md de/tests](./tests/README.md) para ver o mapeamento entre catálogo, aula e agente. A aula 17 é executada localmente com Foundry Local e não tem um ponto final alojado, pelo que é validada através da execução direta do respetivo notebook.

## Estilo do código

### Convenções Python

- **Versão do Python**: 3.12+
- **Estilo do código**: Siga as convenções padrão PEP 8 para Python
- **Notebooks**: Utilize células Markdown claras para explicar os conceitos
- **Importações**: Agrupe as importações da biblioteca padrão, de terceiros e locais

### Convenções para notebooks Jupyter

- Inclua células Markdown descritivas antes das células de código
- Adicione exemplos de resultados nos notebooks para consulta
- Utilize nomes de variáveis claros e adequados aos conceitos da aula
- Mantenha a ordem de execução do notebook linear (célula 1 → 2 → 3...)

### Organização dos ficheiros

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
- Ficheiros README.md em cada pasta de aula
- Ficheiro README.md principal na raiz do repositório
- Sistema de tradução automatizado através do GitHub Actions

### Pipeline de CI/CD

Localizado em `.github/workflows/`:

1. **co-op-translator.yml** - Tradução automática para mais de 50 idiomas
2. **welcome-issue.yml** - Dá as boas-vindas a quem cria novas issues
3. **welcome-pr.yml** - Dá as boas-vindas a quem contribui com novos pedidos de pull

### Implementação

Este é um repositório educativo — não existe um processo de implementação. Os utilizadores podem:
1. Criar um fork ou clonar o repositório
2. Executar os notebooks localmente ou no GitHub Codespaces
3. Aprender modificando e experimentando os exemplos

## Orientações para pedidos de pull

### Antes de submeter

1. **Teste as suas alterações:**
   - Execute integralmente os notebooks afetados
   - Verifique se todas as células são executadas sem erros
   - Confirme se os resultados são adequados

2. **Atualizações da documentação:**
   - Atualize README.md se adicionar novos conceitos
   - Adicione comentários nos notebooks para código complexo
   - Certifique-se de que as células Markdown explicam o objetivo

3. **Alterações aos ficheiros:**
   - Evite submeter `.env` ficheiros (utilize `.env.example`)
   - Não submeta `venv/` ou `__pycache__/` diretórios
   - Mantenha os resultados dos notebooks quando demonstrarem conceitos
   - Remova ficheiros temporários e cópias de segurança dos notebooks (`*-backup.ipynb`)

### Formato do título do PR

Utilize títulos descritivos:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### Verificações obrigatórias

- Os notebooks devem ser executados sem erros
- Os ficheiros README devem ser claros e precisos
- Siga os padrões de código existentes no repositório
- Mantenha a consistência com as outras aulas

## Notas adicionais

### Problemas comuns

1. **Incompatibilidade da versão do Python:**
   - Certifique-se de que utiliza Python 3.12 ou superior
   - Alguns pacotes podem não funcionar com versões mais antigas
   - Utilize `python3 -m venv` para especificar explicitamente a versão do Python

2. **Variáveis de ambiente:**
   - Crie sempre `.env` a partir de `.env.example`
   - Não submeta `.env` ficheiro (está em `.gitignore`)
   - Inicie sessão com `az login` para autenticação Entra ID sem chave

3. **Conflitos entre pacotes:**
   - Utilize um ambiente virtual novo
   - Instale a partir de `requirements.txt` em vez de instalar pacotes individualmente
   - Alguns notebooks podem exigir pacotes adicionais indicados nas respetivas células Markdown

4. **Serviços do Azure:**
   - Os serviços de IA do Azure requerem uma subscrição ativa
   - Algumas funcionalidades são específicas de determinadas regiões
   - Certifique-se de que a implementação do modelo Azure OpenAI suporta a API Responses

### Percurso de aprendizagem

Percurso recomendado pelas aulas:
1. **00-course-setup** - Comece aqui para configurar o ambiente
2. **01-intro-to-ai-agents** - Compreenda os fundamentos dos agentes de IA
3. **02-explore-agentic-frameworks** - Conheça diferentes frameworks
4. **03-agentic-design-patterns** - Padrões de conceção fundamentais
5. Continue sequencialmente pelas aulas numeradas

### Seleção de framework

Escolha o framework e o ambiente de execução de acordo com os seus objetivos:
- **A maioria dos exemplos Python para a cloud**: Microsoft Agent Framework (MAF) com `FoundryChatClient`; `as_agent()` cria um agente no processo.
- **Exceções**: Alguns exemplos chamam diretamente o Azure OpenAI e a aula 17 utiliza Foundry Local. Consulte o README da aula para saber quais são os respetivos pré-requisitos.
- **Agentes de instruções do lado do servidor** requerem uma chamada explícita para criar uma versão do agente. Alojar código de um framework é uma etapa de implementação separada; consulte as aulas 02 e 16.

### Obter ajuda

- Junte-se à comunidade [Microsoft Foundry no Discord](https://aka.ms/ai-agents/discord)
- Consulte os ficheiros README das aulas para obter orientações específicas
- Consulte o ficheiro [README.md](./README.md) principal para obter uma visão geral do curso
- Consulte [Configuração do curso](./00-course-setup/README.md) para obter instruções detalhadas de configuração

### Contribuir

Este é um projeto educativo aberto. São bem-vindas contribuições para:
- Melhorar os exemplos de código
- Corrigir gralhas ou erros
- Adicionar comentários esclarecedores
- Sugerir novos temas para as aulas
- Traduzir para mais idiomas

Consulte [GitHub Issues](https://github.com/microsoft/ai-agents-for-beginners/issues) para conhecer as necessidades atuais.

## Contexto específico do projeto

### Suporte multilingue

Este repositório utiliza um sistema de tradução automatizado:
- Suporte para mais de 50 idiomas
- Traduções nos diretórios `/translations/<lang-code>/` de idiomas
- O workflow do GitHub Actions trata das atualizações das traduções
- Os ficheiros de origem estão em inglês na raiz do repositório

### Estrutura das aulas

Cada aula segue um padrão consistente:
1. Miniatura de vídeo com ligação
2. Conteúdo escrito da aula (README.md)
3. Exemplos de código em vários frameworks
4. Objetivos de aprendizagem e pré-requisitos
5. Recursos adicionais de aprendizagem com ligações

### Nomenclatura dos exemplos de código

Formato: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - Aula 1, MAF Python
- `14-sequential.ipynb` - Aula 14, padrões avançados do MAF
- `16-python-agent-framework.ipynb` - Aula 16, agente de suporte ao cliente para produção
- `17-local-agent-foundry-local.ipynb` - Aula 17, agente local com Foundry Local + Qwen

### Diretórios especiais

- `translated_images/` - Imagens localizadas para traduções
- `images/` - Imagens originais para conteúdo em inglês
- `.devcontainer/` - Configuração do contentor de desenvolvimento do VS Code
- `.github/` - Workflows e modelos do GitHub Actions

### Dependências

Pacotes principais de `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework e integrações do curso
- `azure-ai-projects` - Projetos e versões de agentes do Microsoft Foundry
- `azure-identity` - Autenticação do Azure (AzureCliCredential)
- `azure-search-documents` - Integração com Azure AI Search
- `mcp[cli]` - Suporte para Model Context Protocol

Os clientes A2A remotos opcionais utilizam `agent-framework-a2a` e `a2a-sdk`, fixados separadamente em `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->