# Registro de alterações

Todas as alterações significativas no **AI Agents for Beginners** curso estão documentadas neste arquivo.

## [Released] — 2026-12-07

### Adicionado

- **Orientações para entrar com uma conta pessoal do Azure** em [Configuração do curso](./00-course-setup/README.md), incluindo a seleção do locatário, a fixação opcional do locatário, o acesso ao projeto do Foundry, a verificação da configuração e a solução de problemas de autenticação.
- **Exemplos executáveis de agentes de prompt do Foundry e harness do Copilot** na Lição 02, junto com orientações que comparam os tipos de agentes de prompt, hospedados e outros da Microsoft.
- **Dependências A2A remotas opcionais** na [Lição 11](./11-agentic-protocols/README.md), separadas da instalação padrão do curso porque o notebook de fluxo de trabalho demonstra colaboração no mesmo processo.
- **Correção do exemplo de viagens concorrentes da Lição 08** para que o planejador funcione de forma independente, cada resposta transmitida seja identificada com o ID do executor e o guia corresponda ao grafo de fan-out do notebook e explique quando usar uma dependência sequencial.

### Alterado

- **Visão geral do curso e orientações de aprendizagem atualizadas** no README principal e no [Guia de estudo](./STUDY_GUIDE.md), esclarecendo os caminhos do Foundry, do Azure OpenAI direto e dos provedores locais, e incluindo links para os pré-requisitos das lições.
- **Autenticação padronizada para notebooks do Python Agent Framework que usam o Foundry** com credenciais da CLI do Azure, direcionamento opcional ao locatário e verificações prévias práticas. Nenhuma configuração ativa do Azure ou credencial foi incluída.
- **Pins de dependências do SDK padrão atualizados** e o adaptador A2A opcional e o SDK documentados separadamente em `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Servidor MCP da Lição 11 migrado para o MCP SDK 2.x `MCPServer` API**, cliente direto atualizado para `streamable_http_client`, e conjunto de dependências MCP 1.x isolado para a demonstração do Chainlit. O exemplo de protocolo demonstra progresso e elicitação sem notificações obsoletas de amostragem ou registro iniciadas pelo servidor.
- **Orientações de autorização para testes de fumaça corrigidas** para usar a função Foundry Agent Consumer para a identidade da carga de trabalho, em vez da função Foundry User do desenvolvedor.

### Validação e limitações

- Os conjuntos atuais de dependências da raiz e do Chainlit isolado foram resolvidos com sucesso usando `pip install --dry-run`; os índices de pacotes publicados confirmaram que as versões fixadas do Agent Framework, Azure e MCP são as mais recentes.
- Seis testes do armazenamento de eventos MCP foram aprovados. Uma execução de integração em loopback com MCP SDK 2.3.0 listou as ferramentas, aceitou a elicitação, executou todas as três ferramentas do servidor e recebeu retornos de chamada de progresso; o grafo de viagens concorrentes também foi aprovado no Agent Framework Core 1.26.0 usando agentes de teste locais.
- Uma validação ativa anterior abrangeu dez notebooks principais do Python Agent Framework e os exemplos de agentes de prompt e harness da Lição 02, com cinco testes direcionados de autenticação aprovados. Ela antecede a atualização atual das dependências e não comprova que todos os notebooks sejam aprovados com os pins atuais.
- O par de pacotes A2A opcional passou nas verificações de dependências e na construção local do cliente. A interoperabilidade A2A remota não foi testada.
- A entrada com conta pessoal, a execução hospedada no Foundry, as execuções de notebooks com Azure, o fluxo de conexão do Bing da Lição 08 e a implantação de agentes hospedados não foram testados ao vivo; o fluxo de trabalho da Lição 08 foi exercitado com agentes de teste locais.
- Nenhuma configuração ou credencial ativa de projeto foi adicionada, e os arquivos de tradução não foram alterados.

## [Released] — 2026-12-02

### Adicionado

- **Visão geral dos tipos de agentes da Microsoft** na [Lição 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): tabelas comparativas de agentes declarativos do Microsoft 365 Copilot/de mecanismo personalizado e de agentes de prompt, de prompt baseados em voz e hospedados do Microsoft Foundry; orientações de execução do harness do Microsoft Copilot (prévia) ; um guia de escolha e três perguntas de verificação de conhecimento.
- **Links cruzados** da [Lição 01](./01-intro-to-ai-agents/README.md), [Lição 14](./14-microsoft-agent-framework/README.md), e da [Lição 16](./16-deploying-scalable-agents/README.md), além de links para engenharia de contexto e memória nas Lições 12 e 13.

### Alterado

- **Orientações de serviço da Lição 02** agora usam o Microsoft Foundry Agent Service (anteriormente Azure AI Agent Service), removem a declaração genérica de que tudo está em versão prévia pública, distinguem a pilha V2 do curso dos exemplos legados do SDK de thread/run e incluem links para a documentação atual.
- **As orientações de hospedagem da Lição 16** agora distinguem a orquestração controlada por você em um agente hospedado da orquestração gerenciada pelo Foundry em um agente de prompt. A prévia do harness do Microsoft Copilot não é recomendada para cargas de trabalho de produção.
- **As correções com base nas fontes atuais** incluem o Work IQ Dev Tools como caminho recomendado de código profissional para cenários compatíveis de agentes declarativos do Microsoft 365 e a opção do Copilot Studio de criar um agente com harness a partir de um agente com harness padrão.

### Observações e limitações conhecidas

- Os fluxos de trabalho declarativos do Foundry (em versão prévia) foram descontinuados em **1º de dezembro de 2026**; a visão geral aponta para a orquestração baseada em código do Microsoft Agent Framework e para as orientações de migração.
- Fontes verificadas em **2 de dezembro de 2026**. Os exemplos de código, notebooks, dependências e CI não foram alterados. As traduções e imagens traduzidas ficam a cargo do Co-op Translator após a mesclagem.

## [Released] — 2026-07-14

Esta versão transfere o curso para longe de dois modelos recém-obsoletos, migra os notebooks restantes das lições para a API estável do Microsoft Agent Framework e valida os notebooks Python em uma implantação ativa do Microsoft Foundry.

### Alterado

- **Migração dos modelos obsoletos (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Ambos `gpt-4.1` e `gpt-4.1-mini` agora estão obsoletos (data de descontinuação publicada **14 de outubro de 2026**). Todas as referências do curso foram substituídas (documentação, `.env.example`, notebooks e exemplos Python/.NET) pelo modelo não obsoleto `gpt-5-mini`. O exemplo de roteamento de modelos da Lição 16 mantém um pequeno/contraste com um grande usando `gpt-5-nano` (pequeno) e `gpt-5-mini` (grande). Arquivos de terceiros incluídos no repositório ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), texto histórico do GitHub Models e as `azure-openai-to-responses` notas de recursos da skill foram intencionalmente deixados inalterados.
- **Notebook de transferência da Lição 14 migrado para a API estável.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) agora usa `agent_framework.orchestrations.HandoffBuilder` com transmissão baseada em `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, `event.type`e `FoundryChatClient` (substituindo os símbolos removidos anteriores à versão 1.0 `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` símbolos).
- **Notebook human-in-the-loop da Lição 14 migrado para a API estável.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) agora pausa por meio de `ctx.request_info(...)` + `@response_handler` (substituindo o removido `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`), compila com `WorkflowBuilder(start_executor=..., output_executors=[...])`, conduz a saída estruturada por meio de `default_options={"response_format": ...}`e usa uma resposta roteirizada para que o notebook seja executado sem supervisão (sem bloqueio `input()`).
- **Configuração do ambiente** ([.env.example](../../.env.example)): nomes de implantação do modelo alterados para `gpt-5-mini`; adicionado `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (roteamento da Lição 16) e o que antes estava ausente na `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (Lição 15, uso do navegador).
- **Dependências** ([requirements.txt](../../requirements.txt)): fixado `agent-framework`, `agent-framework-foundry`, e `agent-framework-openai` para `~=1.10.0` um conjunto coerente e validado (a versão 1.11.0 traz alterações experimentais incompatíveis nas interfaces usadas por estas lições).

### Observações e limitações conhecidas

- **Validado em um Microsoft Foundry ativo.** Os notebooks Python foram executados sem interface gráfica com `nbconvert` em um projeto do Microsoft Foundry usando `gpt-5-mini` (e `gpt-5-nano` para o roteamento da Lição 16). Implante modelos equivalentes não obsoletos no seu próprio projeto; os notebooks leem o nome da implantação de `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Algumas lições ainda exigem recursos adicionais.** A Lição 05 precisa do Azure AI Search; o fluxo de fundamentação com Bing da Lição 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) precisa de uma conexão do Bing e das ferramentas hospedadas do Microsoft Foundry Agent Service; a Lição 13 (Cognee) e a Lição 17 (Foundry Local) precisam de seus próprios ambientes de execução.

## [Released] — 2026-07-13

Esta versão adiciona duas novas lições que completam o percurso de implantação — ampliando os agentes para o Microsoft Foundry e reduzindo-os a uma única estação de trabalho — além de um pipeline de teste de fumaça, navegação do curso atualizada, novas skills para estudantes e identidade visual renovada.

### Adicionado

- **Lição 16 — Implantação de agentes escaláveis com o Microsoft Foundry.** Nova lição [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) e notebook executável [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) que cria um agente de suporte ao cliente pronto para produção (com ferramentas, RAG, memória, roteamento de modelos, cache de respostas, aprovação humana, uma etapa de avaliação e rastreamento com OpenTelemetry), com diagramas Mermaid do ambiente de desenvolvimento/de implantação/e de execução, uma verificação de conhecimento, uma tarefa e um desafio.
- **Lição 17 — Criação de agentes de IA locais com Foundry Local e Qwen.** Nova lição [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) e notebook [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) que cria um assistente de engenharia totalmente executado no dispositivo (com chamadas de função do Qwen via Foundry Local, ferramentas de arquivos em sandbox, RAG local com Chroma e MCP local opcional), com diagramas exclusivos para execução local / RAG local / e chamada de ferramentas, uma verificação de conhecimento, uma tarefa e um desafio.
- **Pipeline de teste de fumaça.** Novo [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) fluxo de trabalho [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) além de catálogos por lição em [tests/](./tests/README.md) para os agentes implantáveis das Lições 01, 04, 05 e 16, com um README de índice que associa cada catálogo à respectiva lição e ao nome do agente hospedado. A Lição 16 ganha uma seção "Validando um agente implantado com testes de fumaça"; as Lições 01/04/e 05 ganham uma referência opcional a testes de fumaça.
- **Skills para estudantes.** Novas Agent Skills em `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (que empacotam as orientações das Lições 16 e 17), e [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (sobre como validar os exemplos de notebook em relação a um Microsoft Foundry ativo / configuração do Azure OpenAI).
- **Executor de validação de notebooks.** Novo [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) que executa todos os notebooks Python sem interface gráfica com `nbconvert` e imprime uma matriz de APROVADO/REPROVADO (além de `results.json`). Detecta automaticamente a raiz do repositório e o Python, exclui notebooks que não são do curso (`.venv`, `site-packages`, `translations`e recursos de modelo de skills) e `.NET` notebooks por padrão, e oferece suporte a `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet`, e `-Python`.
- **Navegação do curso.** Adicionados links para a lição anterior/e a próxima lição nas Lições 11–15 (que antes estavam ausentes) para que todo o curso tenha uma sequência encadeada de 00 → 18 nos dois sentidos.
- **Novas miniaturas.** Miniaturas para as Lições 16 e 17, além de uma imagem social do repositório atualizada [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (agora divulgando as duas novas lições e a `aka.ms/ai-agents-beginners` URL).
- **Dependências** ([requirements.txt](../../requirements.txt)): adicionados `foundry-local-sdk` e `chromadb` para a Lição 17.

### Alterado

- **README [principal.md](./README.md)** tabela de lições: as Lições 16 e 17 agora têm links para seu conteúdo (antes indicadas como "Em breve"); imagem do repositório atualizada para `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: adicionadas as Lições 16 e 17 ao guia lição por lição e aos percursos de aprendizagem, além de uma seção "Validando agentes implantados com testes de fumaça".
- **[AGENTS.md](./AGENTS.md)**: contagem de lições atualizada/descrição (00–18), adicionada uma seção de validação com testes de fumaça e exemplos de nomenclatura para as amostras das Lições 16/e 17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "A "Lição anterior" agora aponta para a Lição 17 (antes apontava para a Lição 15), completando a sequência.
- **Referências de modelos padronizadas para modelos não obsoletos.** Substituímos todas as `gpt-4o` / `gpt-4o-mini` referências em todo o curso (documentos, `.env.example`notebooks Python/notebooks e exemplos .NET) por `gpt-4.1-mini` — `gpt-4o` (todas as versões) está sendo descontinuado em 2026. O exemplo de roteamento de modelos da Lição 16 mantém um contraste entre modelos pequeno/e grande usando `gpt-4.1-mini` (pequeno) e `gpt-4.1` (grande). Os notebooks Python agora selecionam o modelo usando variáveis de ambiente (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`) em vez de definir o nome do modelo diretamente no código.

### Observações e limitações conhecidas

- **Teste rápido de autorização.** Configure os segredos OIDC do Azure (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) e atribua a identidade da carga de trabalho **Foundry Agent Consumer** em cada agente de destino ou no escopo do projeto ao testar vários agentes. A identidade do fluxo de trabalho não precisa da função **Foundry User** . Consulte [o README dos testes/README.md](./tests/README.md).
- **A Lição 17 é apenas local.** Ela não tem um endpoint Foundry Responses; portanto, a ação de teste rápido não se aplica. Valide-a executando o notebook em sua estação de trabalho.

## [Released] — 2026-07-06

Esta versão migra o curso para a **Azure OpenAI Responses API**, padroniza os nomes dos produtos como **Microsoft Foundry** e **Microsoft Agent Framework (MAF)**, descontinua GitHub Models, atualiza as versões do SDK e adiciona conteúdo sobre modelos locais e hospedagem de outras estruturas no Foundry.

### Adicionado

- **Habilidade de migração** — Instalada a [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) Agent Skill (de [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) em `.agents/skills/`, incluindo suas referências e o script do scanner.
- **Foundry Local (executar modelos no dispositivo)** — Nova seção "Provedor alternativo: Foundry Local" em [00-course-setup/README.md](./00-course-setup/README.md) que aborda a instalação (`winget` / `brew`), `foundry model run`, o `foundry-local-sdk`e a integração `FoundryLocalManager` com o Microsoft Agent Framework por meio de `OpenAIChatClient`.
- **Hospedagem de agentes LangChain / e LangGraph no Microsoft Foundry** — Nova seção em [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md) além de um exemplo executável [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) que usa `langchain-azure-ai[hosting]` e `ResponsesHostServer` (o `/responses` protocolo), com base no [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Nova seção "Exemplo do mundo real: Microsoft Project Opal" em [15-browser-use/README.md](./15-browser-use/README.md) que apresenta o Opal como um agente corporativo para interação com computadores e o relaciona aos conceitos do curso (human-in-the-loop, confiança/segurança, planejamento, Skills).
- **Segundo exemplo Python da Lição 02** — Adicionado [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (consulte "Alterado" — migrado do antigo notebook do Semantic Kernel) e vinculado no README da lição.
- **Modelos e provedores** seção adicionada a [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Alterado

- **Chat Completions → Responses API (Python).** Os exemplos que chamavam o modelo diretamente foram migrados de Chat Completions para a Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), usando o cliente `OpenAI` com o endpoint estável do Azure OpenAI `/openai/v1/` endpoint (não `api_version`). Os exemplos afetados incluem:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — o passo a passo completo de chamadas de função (esquema da ferramenta convertido para o formato Responses, resultados das ferramentas retornados como `function_call_output`, `max_output_tokens`, etc.).
- **GitHub Models → Azure OpenAI.** GitHub Models foi descontinuado (com encerramento previsto para **julho de 2026**) e não é compatível com a Responses API. Todos os caminhos de código do GitHub Models foram convertidos para Azure OpenAI / e Microsoft Foundry nos exemplos Python e .NET:
  - Python: notebooks de fluxo de trabalho da Lição 08 (`01`–`03`), Lição 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + documentos complementares `.md` e notebooks de fluxo de trabalho dotNET da Lição 08/`.md` (`01`–`03`) agora usam `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` com `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** O antigo `02-semantic-kernel.ipynb` foi reescrito para usar o Microsoft Agent Framework com Azure OpenAI (Responses API) e renomeado para `02-python-agent-framework-azure-openai.ipynb`.
- **Padronização em `FoundryChatClient` + `as_agent`.** O código dos READMEs e notebooks que fazia referência a `AzureAIProjectAgentProvider` foi padronizado conforme o padrão canônico usado na Lição 01 e nos próprios exemplos da estrutura: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` com `provider.as_agent(...)`. Atualizado nos READMEs e notebooks das Lições 02 a 14 (por exemplo, memória da Lição 13, todos os notebooks da Lição 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Nomes de produtos.** Renomeados em todo o conteúdo em inglês:
  - "Azure AI Foundry" / "Azure AI Studio" → **Microsoft Foundry**
  - "Azure AI Agent Service" → **Microsoft Foundry Agent Service**
  - (Mantidos sem alterações: "Azure OpenAI", "Azure AI Search", "Azure AI Inference" e nomes de variáveis de ambiente.)
- **Dependências** ([requirements.txt](../../requirements.txt)):
  - Versão fixada de `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Versão mínima fixada de `openai>=1.108.1` (necessária para a Responses API).
  - Removido `azure-ai-inference` (era usado apenas pelos exemplos migrados do GitHub Models).
- **Configuração do ambiente** ([.env.example](../../.env.example)): removidas as variáveis do GitHub Models (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); adicionados `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT`e opcionais `AZURE_OPENAI_API_KEY`; nomes atualizados para Microsoft Foundry.
- **Documentação** — Atualizados [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md)e [STUDY_GUIDE.md](./STUDY_GUIDE.md) para refletir o que foi descrito acima (variáveis de ambiente de configuração, trecho de verificação, orientação sobre provedores, nomes).

### Removido

- Etapas de integração ao GitHub Models e variáveis de ambiente da documentação de configuração (substituídos por Azure OpenAI / e Microsoft Foundry).

### Segurança / Privacidade (limpeza de compartilhamento público)

- Saídas de execução dos notebooks Jupyter que expunham um **ID de assinatura do Azure**, grupo de recursos, / nomes de recursos e ID de conexão do Bing, além de **caminhos de arquivos locais e nomes de usuário dos desenvolvedores**, em:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Verificado: não restam chaves de API, tokens, IDs de assinatura nem caminhos pessoais no conteúdo em inglês acompanhado pelo controle de versão (as `GITHUB_TOKEN` referências restantes são o token do GitHub Actions nos fluxos de trabalho e o PAT do servidor GitHub MCP na configuração da Lição 11 — ambos legítimos e sem relação com GitHub Models).

### Observações e limitações conhecidas

- **Não executados/nem compilados.** Estes são exemplos educacionais atualizados para corrigir a API/e os nomes; eles não foram executados com recursos do Azure ativos, e os exemplos .NET não foram compilados neste ambiente. Valide-os com sua própria implantação do Microsoft Foundry / ou do Azure OpenAI.
- **A implantação do modelo deve ser compatível com a Responses API.** Use uma implantação como `gpt-4.1-mini`, `gpt-4.1`ou um `gpt-5.x` modelo. Modelos mais antigos são compatíveis com as funcionalidades básicas do Responses, mas não com todos os recursos.
- **Versão do agent framework.** Os exemplos usam a versão mais recente do MAF (`>=1.10.0`). A chamada canônica para criação de agentes é `client.as_agent(...)`; as APIs foram validadas com a documentação publicada da estrutura e uma compilação instalada. Se você fixar uma versão diferente, confirme a disponibilidade dos métodos (`as_agent` em comparação com `create_agent`).
- **O notebook 04 do fluxo de trabalho da Lição 08** mantém intencionalmente `AzureAIAgentClient` (de `agent-framework-azure-ai`) porque usa ferramentas hospedadas do Microsoft Foundry Agent Service (fundamentação do Bing, interpretador de código); ele já é baseado em Responses.
- **.Implantação padrão do .NET.** Dois exemplos de fluxo de trabalho dotNET da Lição 08 tinham anteriormente um modelo específico definido diretamente no código; agora usam por padrão `AZURE_OPENAI_DEPLOYMENT` (`gpt-4.1-mini`). Se um exemplo depender de entrada multimodal de/visão, defina `AZURE_OPENAI_DEPLOYMENT` como um modelo adequado.
- **Foundry Local** expõe um endpoint compatível com OpenAI **Chat Completions** e destina-se ao desenvolvimento local; use Azure OpenAI / ou Microsoft Foundry para ter o conjunto completo de recursos da Responses API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->