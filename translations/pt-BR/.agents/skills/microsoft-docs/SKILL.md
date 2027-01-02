---
name: microsoft-docs
---
# Microsoft Docs

Habilidade de pesquisa para o ecossistema de tecnologias da Microsoft. Abrange learn.microsoft.com e documentação hospedada fora dele (repositórios do VS Code, GitHub, Aspire e Agent Framework).

---

## Padrão: Microsoft Learn MCP

Use estas ferramentas para **tudo em learn.microsoft.com** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows e muito mais. Esta é a ferramenta principal para a grande maioria das consultas sobre a documentação da Microsoft.

| Ferramenta | Finalidade |
|------|---------|
| `microsoft_docs_search` | Pesquise em learn.microsoft.com — conceitos, guias, tutoriais e configuração |
| `microsoft_code_sample_search` | Encontre exemplos de código funcionais da documentação do Learn. Informe `language` (`python`, `csharp`etc.) para obter os melhores resultados |
| `microsoft_docs_fetch` | Obtenha o conteúdo completo de uma página a partir de uma URL específica (quando os trechos da pesquisa não forem suficientes) |

Use `microsoft_docs_fetch` após a pesquisa, quando precisar de tutoriais completos, de todas as opções de configuração ou quando os trechos da pesquisa estiverem truncados.

---

## Exceções: quando usar outras ferramentas

As categorias a seguir ficam **fora do** learn.microsoft.com. Use a ferramenta especificada.

### Aspire — use o Aspire MCP Server (preferencial) ou o Context7

A documentação do Aspire fica em **aspire.dev**, e não no Learn. A melhor ferramenta depende da versão da CLI do Aspire:

**CLI 13.2+** (recomendado) — O servidor MCP do Aspire inclui ferramentas integradas de pesquisa na documentação:

| Ferramenta MCP | Descrição |
|----------|-------------|
| `list_docs` | Lista toda a documentação disponível em aspire.dev |
| `search_docs` | Pesquisa lexical ponderada no conteúdo de aspire.dev |
| `get_doc` | Recupera um documento específico pelo slug |

Essas ferramentas são fornecidas no Aspire CLI 13.2 ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). Para atualizar: `aspire update --self --channel daily`.

**CLI 13.1** — O servidor MCP oferece consulta de integrações (`list_integrations`, `get_integration_docs`) mas **não oferece** pesquisa na documentação. Como alternativa, use o Context7:

| ID da biblioteca | Use para |
|---|---|
| `/microsoft/aspire.dev` | Principal — guias, integrações, referência da CLI e implantação |
| `/microsoft/aspire` | Código-fonte do runtime — detalhes internos da API e de implementação |
| `/communitytoolkit/aspire` | Integrações da comunidade — Go, Java, Node.js, Ollama |

### VS Code — use o Context7

A documentação do VS Code fica em **code.visualstudio.com**, e não no Learn.

| ID da biblioteca | Use para |
|---|---|
| `/websites/code_visualstudio` | Documentação do usuário — configurações, recursos, depuração e desenvolvimento remoto |
| `/websites/code_visualstudio_api` | API de extensões — webviews, TreeViews, comandos e pontos de contribuição |

### GitHub — use o Context7

A documentação do GitHub fica em **docs.github.com** e **cli.github.com**.

| ID da biblioteca | Use para |
|---|---|
| `/websites/github_en` | Actions, API, repositórios, segurança, administração e Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) comandos e sinalizadores |

### Agent Framework — use o Learn MCP + Context7

Os tutoriais do Agent Framework estão em learn.microsoft.com (use `microsoft_docs_search`), mas o **repositório do GitHub** contém detalhes no nível da API que muitas vezes estão mais atualizados do que a documentação publicada — especialmente a referência da API REST do DevUI, as opções da CLI e a integração com .NET.

| ID da biblioteca | Use para |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | Tutoriais — guias do DevUI, rastreamento e orquestração de fluxos de trabalho |
| `/microsoft/agent-framework` | Detalhes da API — endpoints REST do DevUI, sinalizadores da CLI, autenticação e .NET `AddDevUI`/`MapDevUI` |

**Dica sobre o DevUI:** Consulte a fonte do site do Learn para guias práticos e, em seguida, a fonte do repositório para detalhes específicos da API (esquemas de endpoint, configuração de proxy e tokens de autenticação).

---

## Configuração do Context7

Para qualquer consulta ao Context7, resolva primeiro o ID da biblioteca (uma vez por sessão):

1. Chame `mcp_context7_resolve-library-id` com o nome da tecnologia
2. Chame `mcp_context7_query-docs` com o ID da biblioteca retornado e uma consulta específica

---

## Como escrever consultas eficazes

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
- **Versão** quando relevante (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **Objetivo da tarefa** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **Linguagem** para documentação multilíngue (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->