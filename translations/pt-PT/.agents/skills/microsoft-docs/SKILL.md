---
name: microsoft-docs
description: Consultar a documentação oficial da Microsoft para encontrar conceitos,
  tutoriais e exemplos de código sobre Azure, .NET, Agent Framework, Aspire, VS Code,
  GitHub e muito mais. Utiliza o Microsoft Learn MCP por predefinição, e o Context7
  e o Aspire MCP para conteúdos disponíveis fora de learn.microsoft.com.
---
# Microsoft Docs

Competência de investigação para o ecossistema tecnológico da Microsoft. Abrange learn.microsoft.com e documentação alojada fora desse site (VS Code, GitHub, Aspire, repositórios do Agent Framework).

---

## Predefinição: Microsoft Learn MCP

Utilize estas ferramentas para **tudo o que está em learn.microsoft.com** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows e muito mais. Esta é a ferramenta principal para a grande maioria das consultas sobre documentação da Microsoft.

| Ferramenta | Finalidade |
|------|---------|
| `microsoft_docs_search` | Pesquisar em learn.microsoft.com — conceitos, guias, tutoriais, configuração |
| `microsoft_code_sample_search` | Encontrar exemplos de código funcionais na documentação do Learn. Passe `language` (`python`, `csharp`, etc.) para obter os melhores resultados |
| `microsoft_docs_fetch` | Obter o conteúdo integral de uma página a partir de um URL específico (quando os excertos da pesquisa não forem suficientes) |

Utilize `microsoft_docs_fetch` após a pesquisa, quando precisar de tutoriais completos, de todas as opções de configuração ou quando os excertos da pesquisa estiverem truncados.

---

## Exceções: quando utilizar outras ferramentas

As seguintes categorias encontram-se **fora de** learn.microsoft.com. Utilize a ferramenta indicada em alternativa.

### Aspire — Utilize o servidor MCP do Aspire (preferencial) ou Context7

A documentação do Aspire está em **aspire.dev**, e não no Learn. A melhor ferramenta depende da versão da CLI do Aspire:

**CLI 13.2+** (recomendado) — O servidor MCP do Aspire inclui ferramentas integradas de pesquisa na documentação:

| Ferramenta MCP | Descrição |
|----------|-------------|
| `list_docs` | Apresenta toda a documentação disponível em aspire.dev |
| `search_docs` | Pesquisa lexical ponderada no conteúdo de aspire.dev |
| `get_doc` | Obtém um documento específico pelo slug |

Estas funcionalidades estão incluídas no Aspire CLI 13.2 ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). Para atualizar: `aspire update --self --channel daily`.

**CLI 13.1** — O servidor MCP disponibiliza pesquisa de integrações (`list_integrations`, `get_integration_docs`) mas **não** pesquisa na documentação. Em alternativa, utilize o Context7:

| ID da biblioteca | Utilização |
|---|---|
| `/microsoft/aspire.dev` | Principal — guias, integrações, referência da CLI, implementação |
| `/microsoft/aspire` | Código-fonte do runtime — detalhes internos da API e da implementação |
| `/communitytoolkit/aspire` | Integrações da comunidade — Go, Java, Node.js, Ollama |

### VS Code — Utilize o Context7

A documentação do VS Code está em **code.visualstudio.com**, e não no Learn.

| ID da biblioteca | Utilização |
|---|---|
| `/websites/code_visualstudio` | Documentação para utilizadores — definições, funcionalidades, depuração, desenvolvimento remoto |
| `/websites/code_visualstudio_api` | API de extensões — webviews, TreeViews, comandos, pontos de extensão |

### GitHub — Utilize o Context7

A documentação do GitHub está em **docs.github.com** e **cli.github.com**.

| ID da biblioteca | Utilização |
|---|---|
| `/websites/github_en` | Actions, API, repositórios, segurança, administração, Copilot |
| `/websites/cli_github` | CLI do GitHub (`gh`) comandos e opções |

### Agent Framework — Utilize Learn MCP + Context7

Os tutoriais do Agent Framework estão em learn.microsoft.com (utilize `microsoft_docs_search`), mas o **repositório do GitHub** contém detalhes ao nível da API que muitas vezes estão mais atualizados do que a documentação publicada — em particular a referência da API REST do DevUI, as opções da CLI e a integração com .NET.

| ID da biblioteca | Utilização |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | Tutoriais — guias do DevUI, rastreio, orquestração de fluxos de trabalho |
| `/microsoft/agent-framework` | Detalhes da API — pontos finais REST do DevUI, opções da CLI, autenticação, .NET `AddDevUI`/`MapDevUI` |

**Sugestão sobre o DevUI:** Consulte o código-fonte do site Learn para obter guias práticos e, em seguida, o código-fonte do repositório para detalhes específicos ao nível da API (esquemas dos pontos finais, configuração do proxy, tokens de autenticação).

---

## Configuração do Context7

Para qualquer consulta ao Context7, resolva primeiro o ID da biblioteca (uma vez por sessão):

1. Chame `mcp_context7_resolve-library-id` com o nome da tecnologia
2. Chame `mcp_context7_query-docs` com o ID da biblioteca devolvido e uma consulta específica

---

## Como formular consultas eficazes

Seja específico — inclua a versão, o objetivo e a linguagem:

```
# ❌ Too broad
"Azure Functions"
"agent framework"

# ✅ Specific
"Azure Functions Python v2 programming model"
"Cosmos DB partition key design best practices"
"GitHub Actions workflow_dispatch inputs matrix strategy"
"Aspire AddUvicornApp Python FastAPI integration"
"DevUI serve agents tracing OpenTelemetry directory discovery"
"Agent Framework workflow conditional edges branching handoff"
```

Inclua o contexto:
- **Versão** quando for relevante (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **Objetivo da tarefa** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **Linguagem** para documentação multilingue (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->