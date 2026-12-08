# Registro de alterações

Todas as alterações importantes no curso **AI Agents for Beginners** estão documentadas neste arquivo.

## [Lançado] — 2026-12-07

### Adicionado

- **Orientações para entrar no Azure com uma conta pessoal** em [Configuração do curso](./00-course-setup/README.md), incluindo seleção de locatário, fixação opcional de locatário, acesso ao projeto Foundry, verificação da configuração e solução de problemas de autenticação.
- **Exemplos executáveis de agente de prompt do Foundry e de harness do Copilot** na Lição 02, além de orientações que comparam agentes de prompt, hospedados e outros tipos de agente da Microsoft.
- **Dependências opcionais de A2A remoto** na [Lição 11](./11-agentic-protocols/README.md), separadas da instalação padrão do curso porque o notebook de fluxo de trabalho demonstra colaboração em processo.
- **Exemplo de viagem concorrente da Lição 08 corrigido** para que o planejador funcione de forma independente, cada resposta transmitida seja identificada com o ID do executor e o guia corresponda ao grafo de fan-out do notebook e explique quando usar uma dependência sequencial.

### Alterado

- **Visão geral do curso e orientações de aprendizado atualizadas** no README principal e no [Guia de estudo](./STUDY_GUIDE.md), esclarecendo os caminhos do Foundry, do Azure OpenAI direto e do provedor local, e adicionando links para os pré-requisitos das lições.
- **Autenticação padronizada para notebooks do Python Agent Framework com suporte do Foundry** usando credenciais da CLI do Azure, com direcionamento opcional de locatário e verificações prévias práticas. Nenhuma configuração ativa do Azure ou credencial está incluída.
- **Pins de dependências padrão do SDK atualizados** e adaptador e SDK opcionais de A2A documentados separadamente em `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Servidor MCP da Lição 11 migrado para a API `MCPServer` do MCP SDK 2.x**, cliente direto atualizado para `streamable_http_client`, e conjunto de dependências MCP 1.x da demonstração Chainlit isolado. O exemplo de protocolo demonstra progresso e elicitação sem notificações obsoletas de amostragem ou registro iniciadas pelo servidor.
- **Orientações de autorização de teste de fumaça corrigidas** para usar Foundry Agent Consumer para a identidade da carga de trabalho, em vez da função Foundry User do desenvolvedor.

### Validação e limitações

- Os conjuntos atuais de dependências raiz e isolado do Chainlit foram resolvidos com êxito com `pip install --dry-run`; os índices de pacotes publicados confirmaram que as versões fixadas do Agent Framework, do Azure e do MCP estão atualizadas.
- Seis testes do armazenamento de eventos MCP passaram. Uma execução de integração em loopback com o MCP SDK 2.3.0 listou as ferramentas, aceitou a elicitação, executou as três ferramentas do servidor e recebeu retornos de chamada de progresso; o grafo de viagem concorrente também passou no Agent Framework Core 1.26.0 usando agentes de teste locais.
- Uma validação ativa anterior cobriu dez notebooks principais do Python Agent Framework e os exemplos de agente de prompt e harness da Lição 02, com cinco testes de autenticação direcionados aprovados. Ela antecede a atualização atual das dependências e não comprova que todos os notebooks passem com os pins atuais.
- O par de pacotes A2A opcional passou nas verificações de dependência e na construção do cliente local. A interoperabilidade A2A remota não foi testada.
- O login com conta pessoal, a execução hospedada do Foundry, as execuções de notebooks com suporte do Azure, o fluxo de trabalho de conexão do Bing da Lição 08 e a implantação de agente hospedado não foram testados ao vivo; o fluxo de trabalho da Lição 08 foi exercitado com agentes de teste locais.
- Nenhuma configuração ativa de projeto ou credencial foi adicionada, e os arquivos de tradução não foram alterados.

## [Lançado] — 2026-12-02

### Adicionado

- **Visão geral dos tipos de agente da Microsoft** na [Lição 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): tabelas comparativas para agentes declarativos/de mecanismo personalizado do Microsoft 365 Copilot e agentes de prompt, de prompt com voz e hospedados do Microsoft Foundry; orientações sobre o runtime do Microsoft Copilot harness (versão prévia); um guia de escolha e três perguntas para verificar o conhecimento.
- **Links cruzados** da [Lição 01](./01-intro-to-ai-agents/README.md), da [Lição 14](./14-microsoft-agent-framework/README.md) e da [Lição 16](./16-deploying-scalable-agents/README.md), além de links para engenharia de contexto e memória nas Lições 12 e 13.

### Alterado

- **As orientações sobre serviços da Lição 02** agora usam Microsoft Foundry Agent Service (anteriormente Azure AI Agent Service), removem a declaração geral de que o serviço está em versão prévia pública, distinguem a pilha V2 do curso dos exemplos legados de SDK thread/run e incluem links para a documentação atual.
- **As orientações de hospedagem da Lição 16** agora distinguem a orquestração controlada em um agente hospedado da orquestração gerenciada pelo Foundry em um agente de prompt. A versão prévia do Microsoft Copilot harness não é recomendada para cargas de trabalho de produção.
- **As correções com base em fontes atuais** incluem o Work IQ Dev Tools como caminho pro-code recomendado para cenários compatíveis de agentes declarativos do Microsoft 365 e a opção do Copilot Studio de criar um agente com harness a partir de um agente com harness padrão.

### Observações e limitações conhecidas

- Os fluxos de trabalho declarativos do Foundry (versão prévia) foram descontinuados em **1 de dezembro de 2026**; a visão geral aponta para a orquestração baseada em código do Microsoft Agent Framework e as orientações de migração.
- Fontes verificadas em **2 de dezembro de 2026**. Exemplos de código, notebooks, dependências e CI não foram alterados. As traduções e imagens traduzidas ficam a cargo do Co-op Translator após a mesclagem.

## [Lançado] — 2026-07-14

Esta versão atualiza o curso para deixar de usar dois modelos recém-descontinuados, migra os notebooks restantes das lições para a API estável do Microsoft Agent Framework e valida os notebooks Python em uma implantação ativa do Microsoft Foundry.

### Alterado

- **Migração para deixar de usar modelos descontinuados (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Tanto `gpt-4.1` quanto `gpt-4.1-mini` agora estão descontinuados (data de desativação publicada: **14 de outubro de 2026**). Todas as referências do curso (documentos, `.env.example`, notebooks e exemplos Python/.NET) foram substituídas por `gpt-5-mini`, que não está descontinuado. O exemplo de roteamento de modelos da Lição 16 mantém o contraste entre modelo pequeno/grande usando `gpt-5-nano` (pequeno) e `gpt-5-mini` (grande). Arquivos de terceiros incluídos no repositório ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), texto histórico do GitHub Models e notas sobre os recursos da habilidade `azure-openai-to-responses` foram intencionalmente mantidos sem alterações.
- **Notebook de transferência da Lição 14 migrado para a API estável.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) agora usa `agent_framework.orchestrations.HandoffBuilder` com `.with_start_agent(...)`, streaming baseado em `HandoffAgentUserRequest.create_response(...)` e `event.type`, e `FoundryChatClient` (substituindo os símbolos `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent` removidos antes da versão 1.0).
- **Notebook com interação humana da Lição 14 migrado para a API estável.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) agora pausa via `ctx.request_info(...)` + `@response_handler` (substituindo `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`, que foram removidos), cria com `WorkflowBuilder(start_executor=..., output_executors=[...])`, direciona a saída estruturada por meio de `default_options={"response_format": ...}` e usa uma resposta roteirizada para que o notebook seja executado sem supervisão (sem `input()` bloqueante).
- **Configuração do ambiente** ([.env.example](../../.env.example)): os nomes das implantações de modelo foram alterados para `gpt-5-mini`; foram adicionados `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (roteamento da Lição 16) e `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` (uso do navegador na Lição 15), que estava faltando.
- **Dependências** ([requirements.txt](../../requirements.txt)): `agent-framework`, `agent-framework-foundry` e `agent-framework-openai` foram fixados em `~=1.10.0` para formar um conjunto consistente e validado (a versão 1.11.0 inclui alterações experimentais incompatíveis nas interfaces usadas por estas lições).

### Observações e limitações conhecidas

- **Validado em Microsoft Foundry ativo.** Os notebooks Python foram executados sem interface gráfica com `nbconvert` em um projeto do Microsoft Foundry usando `gpt-5-mini` (e `gpt-5-nano` para o roteamento da Lição 16). Implante modelos equivalentes que não estejam descontinuados em seu próprio projeto; os notebooks leem o nome da implantação de `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Algumas lições ainda exigem recursos adicionais.** A Lição 05 requer Azure AI Search; o fluxo de trabalho de aterramento no Bing da Lição 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) requer uma conexão do Bing e ferramentas hospedadas do Microsoft Foundry Agent Service; a Lição 13 (Cognee) e a Lição 17 (Foundry Local) requerem seus próprios runtimes.

## [Lançado] — 2026-07-13

Esta versão adiciona duas novas lições que completam o percurso de implantação — ampliando a escala dos agentes até o Microsoft Foundry e reduzindo-a até uma única estação de trabalho —, além de um pipeline de teste de fumaça, navegação do curso atualizada, novas habilidades para alunos e identidade visual atualizada.

### Adicionado

- **Lição 16 — Implantação de agentes escaláveis com o Microsoft Foundry.** Nova lição [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) e notebook executável [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) que cria um agente de suporte ao cliente para produção (ferramentas, RAG, memória, roteamento de modelos, armazenamento em cache de respostas, aprovação humana, uma etapa de avaliação e rastreamento com OpenTelemetry), com diagramas Mermaid de desenvolvimento/implantação/runtime, uma verificação de conhecimento, uma tarefa e um desafio.
- **Lição 17 — Criação de agentes de IA locais com Foundry Local e Qwen.** Nova lição [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) e notebook [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) que cria um assistente de engenharia totalmente no dispositivo (chamada de funções do Qwen via Foundry Local, ferramentas de arquivos isoladas em sandbox, RAG local com Chroma, MCP local opcional), com diagramas somente local / RAG local / chamada de ferramentas, uma verificação de conhecimento, uma tarefa e um desafio.
- **Pipeline de teste de fumaça.** Novo fluxo de trabalho [Teste de fumaça de IA](https://github.com/marketplace/actions/ai-smoke-test) [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml), além de catálogos por lição em [tests/](./tests/README.md) para os agentes implantáveis das Lições 01, 04, 05 e 16, com um README de índice que associa cada catálogo à respectiva lição e ao nome do agente hospedado. A Lição 16 ganha uma seção "Validando um agente implantado com testes de fumaça"; as Lições 01/04/05 ganham uma referência opcional a testes de fumaça.
- **Habilidades para alunos.** Novas habilidades de agente em `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (que reúne as orientações das Lições 16 e 17) e [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (como validar os exemplos de notebook em uma configuração ativa do Microsoft Foundry / Azure OpenAI).
- **Executor de validação de notebooks.** Novo [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1), que executa todos os notebooks Python sem interface gráfica com `nbconvert` e imprime uma matriz de APROVADO/REPROVADO (além de `results.json`). Detecta automaticamente a raiz do repositório e o Python, exclui por padrão notebooks que não fazem parte do curso (`.venv`, `site-packages`, `translations`, recursos de modelos de habilidades) e notebooks `.NET`, e dá suporte a `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet` e `-Python`.
- **Navegação do curso.** Foram adicionados links para a lição anterior/seguinte às Lições 11–15 (que antes estavam ausentes), conectando todo o curso de 00 → 18 nos dois sentidos.
- **Novas miniaturas.** Miniaturas para as Lições 16 e 17, além de uma imagem social atualizada para o repositório [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (que agora divulga as duas novas lições e a URL `aka.ms/ai-agents-beginners`).
- **Dependências** ([requirements.txt](../../requirements.txt)): foram adicionados `foundry-local-sdk` e `chromadb` para a Lição 17.

### Alterado

- Tabela de lições do **[README.md](./README.md) principal**: as Lições 16 e 17 agora têm links para seu conteúdo (antes aparecia "Em breve"); imagem do repositório atualizada para `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: foram adicionadas as Lições 16 e 17 ao guia lição por lição e aos percursos de aprendizagem, além de uma seção "Validando agentes implantados com testes de fumaça".
- **[AGENTS.md](./AGENTS.md)**: contagem/descrição das lições atualizada (00–18), seção de validação de testes de fumaça adicionada e exemplos de nomenclatura de amostras das Lições 16/17 adicionados.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: "Lição anterior" agora aponta para a Lição 17 (antes apontava para a Lição 15), completando a sequência.
- **Referências padronizadas a modelos não obsoletos.** Substituímos todas as referências a `gpt-4o` / `gpt-4o-mini` em todo o curso (documentação, `.env.example`, notebooks e exemplos de Python/.NET) por `gpt-4.1-mini` — `gpt-4o` (todas as versões) será descontinuado em 2026. O exemplo de roteamento de modelos da Lição 16 mantém o contraste entre modelos pequeno/grande usando `gpt-4.1-mini` (pequeno) e `gpt-4.1` (grande). Os notebooks de Python agora selecionam o modelo por meio de variáveis de ambiente (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`), em vez de definir um nome de modelo diretamente no código.

### Observações e limitações conhecidas

- **Autorização do teste de fumaça.** Configure os segredos do Azure OIDC (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) e atribua a identidade da carga de trabalho **Foundry Agent Consumer** em cada agente de destino ou no escopo do projeto ao testar vários agentes. A identidade do fluxo de trabalho não precisa da função **Foundry User** do desenvolvedor. Consulte [tests/README.md](./tests/README.md).
- **A Lição 17 é somente local.** Ela não tem um endpoint Foundry Responses, portanto, a ação de teste de fumaça não se aplica; valide-a executando o notebook em sua estação de trabalho.

## [Lançamento] — 2026-07-06

Este lançamento migra o curso para a **Azure OpenAI Responses API**, padroniza os nomes dos produtos como **Microsoft Foundry** e **Microsoft Agent Framework (MAF)**, descontinua o GitHub Models, atualiza as versões dos SDKs e adiciona conteúdo novo sobre modelos locais e hospedagem de outros frameworks no Foundry.

### Adicionado

- **Habilidade de migração** — Instalamos a Agent Skill [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) (de [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) em `.agents/skills/`, incluindo suas referências e o script de verificação.
- **Foundry Local (executar modelos no dispositivo)** — Nova seção "Provedor alternativo: Foundry Local" em [00-course-setup/README.md](./00-course-setup/README.md), cobrindo a instalação (`winget` / `brew`), `foundry model run`, o `foundry-local-sdk` e a conexão de `FoundryLocalManager` ao Microsoft Agent Framework por meio de `OpenAIChatClient`.
- **Hospedagem de agentes LangChain / LangGraph no Microsoft Foundry** — Nova seção em [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md), além de um exemplo executável [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) usando `langchain-azure-ai[hosting]` e `ResponsesHostServer` (o protocolo `/responses`), com base em [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Nova seção "Exemplo do mundo real: Microsoft Project Opal" em [15-browser-use/README.md](./15-browser-use/README.md), que apresenta o Opal como um agente empresarial de interação com computadores e o relaciona aos conceitos do curso (interação humana no ciclo, confiança/segurança, planejamento, Skills).
- **Segundo exemplo de Python da Lição 02** — Adicionado [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (consulte "Alterado" — migrado do antigo notebook do Semantic Kernel) e incluído um link para ele no README da lição.
- Seção **Modelos e provedores** adicionada a [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Alterado

- **Chat Completions → Responses API (Python).** Os exemplos que chamavam o modelo diretamente foram migrados de Chat Completions para a Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), usando o cliente `OpenAI` com o endpoint estável `/openai/v1/` do Azure OpenAI (sem `api_version`). Os exemplos afetados incluem:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — o passo a passo completo de chamada de funções (esquema da ferramenta adaptado ao formato Responses, resultados das ferramentas retornados como `function_call_output`, `max_output_tokens` etc.).
- **GitHub Models → Azure OpenAI.** O GitHub Models está obsoleto (será descontinuado em **julho de 2026**) e não dá suporte à Responses API. Todos os caminhos de código do GitHub Models foram convertidos para Azure OpenAI / Microsoft Foundry nos exemplos de Python e .NET:
  - Python: notebooks de fluxo de trabalho da Lição 08 (`01`–`03`), Lição 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + documentação complementar `.md`, e os notebooks/`.md` do fluxo de trabalho dotNET da Lição 08 (`01`–`03`) agora usam `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` com `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** O antigo `02-semantic-kernel.ipynb` foi reescrito para usar o Microsoft Agent Framework com Azure OpenAI (Responses API) e renomeado para `02-python-agent-framework-azure-openai.ipynb`.
- **Padronização em `FoundryChatClient` + `as_agent`.** O código dos READMEs e notebooks que fazia referência a `AzureAIProjectAgentProvider` foi padronizado de acordo com o padrão canônico usado na Lição 01 e nos próprios exemplos do framework: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` com `provider.as_agent(...)`. Atualizado nos READMEs e notebooks das Lições 02–14 (por exemplo, memória da Lição 13, todos os notebooks da Lição 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Nomes dos produtos.** Renomeados em todo o conteúdo em inglês:
  - "Azure AI Foundry" / "Azure AI Studio" → **Microsoft Foundry**
  - "Azure AI Agent Service" → **Microsoft Foundry Agent Service**
  - (Sem alterações: "Azure OpenAI", "Azure AI Search", "Azure AI Inference" e nomes de variáveis de ambiente.)
- **Dependências** ([requirements.txt](../../requirements.txt)):
  - Fixadas as versões de `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Fixada a versão de `openai>=1.108.1` (mínimo necessário para a Responses API).
  - Removido `azure-ai-inference` (usado apenas pelos exemplos migrados do GitHub Models).
- **Configuração do ambiente** ([.env.example](../../.env.example)): removidas as variáveis do GitHub Models (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); adicionadas `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT` e `AZURE_OPENAI_API_KEY` opcional; nomes atualizados para Microsoft Foundry.
- **Documentação** — Atualizados [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md) e [STUDY_GUIDE.md](./STUDY_GUIDE.md) para refletir as mudanças acima (variáveis de ambiente da configuração, trecho de verificação, orientações sobre provedores, nomes).

### Removido

- Etapas de integração ao GitHub Models e variáveis de ambiente removidas da documentação de configuração (substituídas por Azure OpenAI / Microsoft Foundry).

### Segurança / Privacidade (limpeza para compartilhamento público)

- Limpamos as saídas de execução dos notebooks Jupyter que expunham um **ID de assinatura do Azure** real, nomes de grupos de recursos / recursos e ID de conexão do Bing, além de **caminhos de arquivos locais e nomes de usuário** do desenvolvedor, em:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Verificamos que não restam chaves de API, tokens, IDs de assinatura ou caminhos pessoais no conteúdo em inglês acompanhado pelo controle de versão (as referências a `GITHUB_TOKEN` que permanecem são o token do GitHub Actions nos fluxos de trabalho e o PAT do servidor GitHub MCP na configuração da Lição 11 — ambos legítimos e sem relação com o GitHub Models).

### Observações e limitações conhecidas

- **Não executado/compilado.** Estes são exemplos educacionais atualizados para garantir a correção da API e dos nomes; eles não foram executados com recursos ativos do Azure, e os exemplos de .NET não foram compilados neste ambiente. Valide-os em sua própria implantação do Microsoft Foundry / Azure OpenAI.
- **A implantação do modelo deve dar suporte à Responses API.** Use uma implantação como `gpt-4.1-mini`, `gpt-4.1` ou um modelo `gpt-5.x`. Modelos mais antigos dão suporte às funcionalidades principais do Responses, mas não a todos os recursos.
- **Versão do framework de agentes.** Os exemplos usam a versão mais recente do MAF (`>=1.10.0`). A chamada canônica de criação de agente é `client.as_agent(...)`; as APIs foram validadas com base na documentação publicada do framework e em uma versão instalada. Se você fixar uma versão diferente, confirme a disponibilidade dos métodos (`as_agent` vs `create_agent`).
- **O notebook 04 do fluxo de trabalho da Lição 08** mantém intencionalmente `AzureAIAgentClient` (de `agent-framework-azure-ai`), pois usa ferramentas hospedadas do Microsoft Foundry Agent Service (fundamentação com Bing, interpretador de código); ele já se baseia em Responses.
- **Implantação padrão do .NET.** Dois exemplos de fluxo de trabalho dotNET da Lição 08 antes definiam diretamente um modelo específico; agora usam `AZURE_OPENAI_DEPLOYMENT` por padrão (`gpt-4.1-mini`). Se um exemplo depender de entrada multimodal/visual, defina `AZURE_OPENAI_DEPLOYMENT` como um modelo adequado.
- **Foundry Local** expõe um endpoint **Chat Completions** compatível com OpenAI e é destinado ao desenvolvimento local; use Azure OpenAI / Microsoft Foundry para ter o conjunto completo de recursos da Responses API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->