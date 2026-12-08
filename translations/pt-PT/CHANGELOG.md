# Registo de alterações

Todas as alterações relevantes ao curso **AI Agents for Beginners** estão documentadas neste ficheiro.

## [Lançado] — 2026-12-07

### Adicionado

- **Orientações para iniciar sessão no Azure com uma conta pessoal** em [Configuração do curso](./00-course-setup/README.md), incluindo a seleção do inquilino, a fixação opcional do inquilino, o acesso ao projeto Foundry, a verificação da configuração e a resolução de problemas de autenticação.
- **Exemplos executáveis de agentes de prompt do Foundry e de harness do Copilot** na Lição 02, juntamente com orientações que comparam agentes de prompt, alojados e outros tipos de agentes da Microsoft.
- **Dependências A2A remotas opcionais** na [Lição 11](./11-agentic-protocols/README.md), separadas da instalação predefinida do curso porque o respetivo notebook de fluxo de trabalho demonstra colaboração no mesmo processo.
- **Corrigido o exemplo de viagens concorrentes da Lição 08** para que o planeador funcione de forma independente, cada resposta transmitida seja identificada com o ID do respetivo executor e o guia corresponda ao grafo de fan-out do notebook e explique quando utilizar uma dependência sequencial.

### Alterado

- **Atualização da visão geral do curso e das orientações de aprendizagem** no README principal e no [Guia de estudo](./STUDY_GUIDE.md), esclarecendo os percursos Foundry, Azure OpenAI direto e fornecedor local e incluindo ligações aos pré-requisitos das lições.
- **Autenticação normalizada para notebooks do Python Agent Framework com suporte do Foundry** com credenciais do Azure CLI, direcionamento opcional do inquilino e verificações prévias práticas. Não são incluídas definições nem credenciais reais do Azure.
- **Atualizados os pins de dependências predefinidos do SDK** e documentados separadamente o adaptador A2A e o SDK opcionais em `11-agentic-protocols/code_samples/requirements-a2a.txt`.
- **Migrado o servidor MCP da Lição 11 para a API `MCPServer` do MCP SDK 2.x**, atualizado o cliente direto para `streamable_http_client` e isolado o conjunto de dependências MCP 1.x da demonstração Chainlit. O exemplo de protocolo demonstra progresso e solicitação de informação sem notificações de amostragem ou registo iniciadas pelo servidor, entretanto descontinuadas.
- **Corrigidas as orientações de autorização dos testes rápidos**, para utilizar Foundry Agent Consumer para a identidade da carga de trabalho, em vez da função Foundry User do programador.

### Validação e limitações

- Os conjuntos de dependências atuais da raiz e do Chainlit isolado foram resolvidos com sucesso com `pip install --dry-run`; os índices de pacotes publicados confirmaram que as versões fixadas do Agent Framework, Azure e MCP são as atuais.
- Foram aprovados seis testes do arquivo de eventos MCP. Um teste de integração em loopback no MCP SDK 2.3.0 apresentou as ferramentas, aceitou a solicitação de informação, executou as três ferramentas do servidor e recebeu callbacks de progresso; o grafo de viagens concorrentes também foi aprovado no Agent Framework Core 1.26.0 com agentes de teste locais.
- A validação em direto anterior abrangeu dez notebooks principais do Python Agent Framework e os exemplos de agente de prompt e harness da Lição 02, tendo sido aprovados cinco testes de autenticação específicos. É anterior à atualização atual das dependências e não comprova que todos os notebooks sejam aprovados com os pins atuais.
- O par de pacotes A2A opcional passou as verificações de dependências e a construção local do cliente. A interoperabilidade A2A remota não foi testada.
- O início de sessão com conta pessoal, a execução alojada no Foundry, as execuções de notebooks com suporte do Azure, o fluxo de trabalho de ligação ao Bing da Lição 08 e a implementação de agentes alojados não foram testados em direto; o fluxo de trabalho da Lição 08 foi exercitado com agentes de teste locais.
- Não foram adicionadas definições nem credenciais de projetos reais, e os ficheiros de tradução não foram alterados.

## [Lançado] — 2026-12-02

### Adicionado

- **Visão geral dos tipos de agentes da Microsoft** na [Lição 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance): tabelas de comparação para agentes declarativos e de motor personalizado do Microsoft 365 Copilot e para agentes de prompt, de prompt com voz e alojados do Microsoft Foundry; orientações sobre o runtime do harness do Microsoft Copilot (pré-visualização); um guia de seleção e três perguntas de verificação de conhecimentos.
- **Ligações cruzadas** da [Lição 01](./01-intro-to-ai-agents/README.md), [Lição 14](./14-microsoft-agent-framework/README.md) e [Lição 16](./16-deploying-scalable-agents/README.md), além de ligações à engenharia de contexto e à memória nas Lições 12 e 13.

### Alterado

- **As orientações sobre serviços da Lição 02** utilizam agora o Microsoft Foundry Agent Service (anteriormente Azure AI Agent Service), removem a afirmação generalizada de pré-visualização pública, distinguem a pilha V2 do curso dos exemplos legados do SDK de threads/execuções e incluem ligações à documentação atual.
- **As orientações de alojamento da Lição 16** distinguem agora a responsabilidade pela orquestração num agente alojado da orquestração gerida pelo Foundry num agente de prompt. A pré-visualização do harness do Microsoft Copilot não é recomendada para cargas de trabalho de produção.
- **As correções com base em fontes atuais** incluem o Work IQ Dev Tools como percurso recomendado com código para cenários compatíveis de agentes declarativos do Microsoft 365 e a opção do Copilot Studio para criar um agente baseado em harness a partir de um agente com harness padrão.

### Notas e limitações conhecidas

- Os fluxos de trabalho declarativos do Foundry (pré-visualização) foram descontinuados em **1 de dezembro de 2026**; a visão geral remete para a orquestração baseada em código do Microsoft Agent Framework e para as orientações de migração.
- Fontes verificadas em **2 de dezembro de 2026**. Os exemplos de código, notebooks, dependências e CI não foram alterados. As traduções e as imagens traduzidas ficam a cargo do Co-op Translator após a integração.

## [Lançado] — 2026-07-14

Esta versão deixa de utilizar dois modelos recentemente descontinuados, migra os restantes notebooks de Lição para a API estável do Microsoft Agent Framework e valida os notebooks Python com uma implementação ativa do Microsoft Foundry.

### Alterado

- **Substituição dos modelos descontinuados (`gpt-4.1` / `gpt-4.1-mini` → `gpt-5-mini`).** Tanto `gpt-4.1` como `gpt-4.1-mini` estão agora descontinuados (data de retirada publicada: **14 de outubro de 2026**). Todas as referências do curso (documentação, `.env.example`, notebooks e exemplos Python/.NET) foram substituídas por `gpt-5-mini`, que não está descontinuado. O exemplo de encaminhamento de modelos da Lição 16 mantém o contraste entre modelo pequeno e grande usando `gpt-5-nano` (pequeno) e `gpt-5-mini` (grande). Os ficheiros de terceiros incluídos no repositório ([15-browser-use/llms.txt](../../15-browser-use/llms.txt)), o texto histórico do GitHub Models e as notas de capacidades da competência `azure-openai-to-responses` foram deixados intencionalmente inalterados.
- **O notebook de transferência da Lição 14 foi migrado para a API estável.** [14-handoff.ipynb](./14-microsoft-agent-framework/code-samples/14-handoff.ipynb) utiliza agora `agent_framework.orchestrations.HandoffBuilder` com `.with_start_agent(...)`, `HandoffAgentUserRequest.create_response(...)`, transmissão baseada em `event.type` e `FoundryChatClient` (em substituição dos símbolos `HandoffBuilder`/`ChatMessage`/`RequestInfoEvent`, removidos antes da versão 1.0).
- **O notebook com intervenção humana da Lição 14 foi migrado para a API estável.** [14-human-loop.ipynb](./14-microsoft-agent-framework/code-samples/14-human-loop.ipynb) faz agora uma pausa através de `ctx.request_info(...)` + `@response_handler` (em substituição de `RequestInfoExecutor` / `RequestInfoMessage` / `RequestResponse`, removidos), é criado com `WorkflowBuilder(start_executor=..., output_executors=[...])`, conduz a saída estruturada através de `default_options={"response_format": ...}` e utiliza uma resposta programada para que o notebook seja executado sem supervisão (sem `input()` bloqueante).
- **Configuração do ambiente** ([.env.example](../../.env.example)): os nomes de implementação dos modelos foram alterados para `gpt-5-mini`; foram adicionados `AZURE_AI_SMALL_MODEL` / `AZURE_AI_LARGE_MODEL` (encaminhamento da Lição 16) e o `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, anteriormente em falta (browser-use da Lição 15).
- **Dependências** ([requirements.txt](../../requirements.txt)): `agent-framework`, `agent-framework-foundry` e `agent-framework-openai` foram fixados em `~=1.10.0` para obter um conjunto coerente e validado (a versão 1.11.0 inclui alterações incompatíveis experimentais nas interfaces utilizadas por estas lições).

### Notas e limitações conhecidas

- **Validado com o Microsoft Foundry ativo.** Os notebooks Python foram executados sem interface, com `nbconvert`, num projeto Microsoft Foundry usando `gpt-5-mini` (e `gpt-5-nano` para o encaminhamento de modelos da Lição 16). Implemente modelos equivalentes não descontinuados no seu próprio projeto; os notebooks leem o nome da implementação de `AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`.
- **Algumas lições continuam a exigir recursos adicionais.** A Lição 05 precisa do Azure AI Search; o fluxo de trabalho com fundamentação no Bing da Lição 08 (`04.python-agent-framework-workflow-aifoundry-condition.ipynb`) precisa de uma ligação ao Bing e das ferramentas alojadas do Microsoft Foundry Agent Service; a Lição 13 (Cognee) e a Lição 17 (Foundry Local) precisam dos seus próprios runtimes.

## [Lançado] — 2026-07-13

Esta versão acrescenta duas novas lições que completam o percurso de implementação — ampliando os agentes até ao Microsoft Foundry e reduzindo-os a uma única estação de trabalho —, além de um pipeline de testes rápidos, navegação do curso atualizada, novas competências para os formandos e identidade visual atualizada.

### Adicionado

- **Lição 16 — Implementar agentes escaláveis com o Microsoft Foundry.** Nova lição [16-deploying-scalable-agents/README.md](./16-deploying-scalable-agents/README.md) e notebook executável [16-python-agent-framework.ipynb](./16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb) que cria um agente de apoio ao cliente pronto para produção (ferramentas, RAG, memória, encaminhamento de modelos, cache de respostas, aprovação humana, uma fase de avaliação e rastreio OpenTelemetry), com diagramas Mermaid de desenvolvimento/implementação/runtime, uma verificação de conhecimentos, um trabalho e um desafio.
- **Lição 17 — Criar agentes de IA locais com o Foundry Local e o Qwen.** Nova lição [17-creating-local-ai-agents/README.md](./17-creating-local-ai-agents/README.md) e notebook [17-local-agent-foundry-local.ipynb](./17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) que cria um assistente de engenharia totalmente local (chamada de funções do Qwen através do Foundry Local, ferramentas de ficheiros em sandbox, RAG local com Chroma, MCP local opcional), com diagramas de execução apenas local / RAG local / chamada de ferramentas, uma verificação de conhecimentos, um trabalho e um desafio.
- **Pipeline de testes rápidos.** Novo fluxo de trabalho [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) [.github/workflows/smoke-test.yml](../../.github/workflows/smoke-test.yml) e catálogos por lição em [tests/](./tests/README.md) para os agentes implementáveis das Lições 01, 04, 05 e 16, com um README de índice que associa cada catálogo à respetiva lição e ao nome do agente alojado. A Lição 16 inclui uma secção «Validar um agente implementado com testes rápidos»; as Lições 01/04/05 incluem uma referência opcional a testes rápidos.
- **Competências para os formandos.** Novas competências de agente em `.agents/skills/`: [deploying-scalable-agents](./.agents/skills/deploying-scalable-agents/SKILL.md), [local-ai-agents](./.agents/skills/local-ai-agents/SKILL.md) (reúnem as orientações das Lições 16 e 17) e [testing-course-samples](./.agents/skills/testing-course-samples/SKILL.md) (como validar os exemplos de notebook com uma configuração ativa do Microsoft Foundry / Azure OpenAI).
- **Programa de validação de notebooks.** Novo [scripts/validate-notebooks.ps1](../../scripts/validate-notebooks.ps1) que executa todos os notebooks Python sem interface com `nbconvert` e apresenta uma matriz PASS/FAIL (além de `results.json`). Deteta automaticamente a raiz do repositório e o Python, exclui por predefinição os notebooks que não pertencem ao curso (`.venv`, `site-packages`, `translations`, recursos de modelos de competências) e os notebooks `.NET`, e suporta `-Filter`, `-Timeout`, `-List`, `-IncludeDotnet` e `-Python`.
- **Navegação do curso.** Foram adicionadas ligações para as lições anterior/seguinte às Lições 11–15 (em falta anteriormente), para que todo o curso encadeie da 00 à 18 em ambas as direções.
- **Novas miniaturas.** Miniaturas das Lições 16 e 17, além de uma imagem social do repositório atualizada [images/repo-thumbnailv3.png](./images/repo-thumbnailv3.png) (que anuncia agora as duas novas lições e o URL `aka.ms/ai-agents-beginners`).
- **Dependências** ([requirements.txt](../../requirements.txt)): foram adicionados `foundry-local-sdk` e `chromadb` para a Lição 17.

### Alterado

- **Tabela de lições do [README.md](./README.md) principal**: as Lições 16 e 17 ligam agora ao respetivo conteúdo (anteriormente «Em breve»); a imagem do repositório foi atualizada para `repo-thumbnailv3.png`.
- **[STUDY_GUIDE.md](./STUDY_GUIDE.md)**: as Lições 16 e 17 foram adicionadas ao guia lição a lição e aos percursos de aprendizagem, bem como uma secção «Validar agentes implementados com testes rápidos».
- **[AGENTS.md](./AGENTS.md)**: foram atualizados o número de lições e a descrição (00–18), adicionada uma secção de validação com testes rápidos e acrescentados exemplos de nomenclatura de exemplos para as Lições 16/17.
- **[18-securing-ai-agents/README.md](./18-securing-ai-agents/README.md)**: «Lição anterior» aponta agora para a Lição 17 (antes apontava para a Lição 15), fechando a sequência.
- **Referências a modelos normalizadas para modelos não obsoletos.** Substituíram-se todas as referências a `gpt-4o` / `gpt-4o-mini` ao longo do curso (documentação, `.env.example`, notebooks e exemplos Python/.NET) por `gpt-4.1-mini` — `gpt-4o` (todas as versões) será descontinuado em 2026. O exemplo de encaminhamento de modelos da Lição 16 mantém o contraste entre modelos pequeno/grande usando `gpt-4.1-mini` (pequeno) e `gpt-4.1` (grande). Os notebooks Python selecionam agora o modelo a partir de variáveis de ambiente (`AZURE_AI_MODEL_DEPLOYMENT_NAME` / `AZURE_OPENAI_DEPLOYMENT`), em vez de codificarem diretamente o nome de um modelo.

### Notas e limitações conhecidas

- **Autorização dos testes de fumo.** Configure os segredos OIDC do Azure (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`) e atribua a identidade da carga de trabalho **Foundry Agent Consumer** em cada agente de destino, ou ao nível do projeto quando testar vários agentes. A identidade do fluxo de trabalho não precisa da função **Foundry User** do programador. Consulte [tests/README.md](./tests/README.md).
- **A Lição 17 é apenas local.** Não tem um ponto de acesso Foundry Responses, pelo que a ação de teste de fumo não se aplica; valide-a executando o notebook na sua estação de trabalho.

## [Lançada] — 2026-07-06

Esta versão migra o curso para a **Azure OpenAI Responses API**, normaliza os nomes dos produtos para **Microsoft Foundry** e **Microsoft Agent Framework (MAF)**, descontinua o GitHub Models, atualiza as versões dos SDK e acrescenta novos conteúdos sobre modelos locais e alojamento de outras frameworks no Foundry.

### Adicionado

- **Competência de migração** — Instalou-se a Agent Skill [`azure-openai-to-responses`](./.agents/skills/azure-openai-to-responses/SKILL.md) (de [Azure-Samples/azure-openai-to-responses](https://github.com/Azure-Samples/azure-openai-to-responses)) em `.agents/skills/`, incluindo as respetivas referências e o script de análise.
- **Foundry Local (executar modelos no dispositivo)** — Nova secção «Fornecedor alternativo: Foundry Local» em [00-course-setup/README.md](./00-course-setup/README.md) que aborda a instalação (`winget` / `brew`), `foundry model run`, o `foundry-local-sdk` e a ligação de `FoundryLocalManager` ao Microsoft Agent Framework através de `OpenAIChatClient`.
- **Alojar agentes LangChain / LangGraph no Microsoft Foundry** — Nova secção em [14-microsoft-agent-framework/README.md](./14-microsoft-agent-framework/README.md), além de um exemplo executável [14-langchain-hosted-agent.py](../../14-microsoft-agent-framework/code-samples/14-langchain-hosted-agent.py) que utiliza `langchain-azure-ai[hosting]` e `ResponsesHostServer` (o protocolo `/responses`), baseado no [Microsoft Learn](https://learn.microsoft.com/azure/foundry/how-to/develop/langchain-hosted-agents).
- **Microsoft Project Opal** — Nova secção «Exemplo do mundo real: Microsoft Project Opal» em [15-browser-use/README.md](./15-browser-use/README.md), que apresenta o Opal como um agente empresarial de utilização do computador e estabelece a correspondência com os conceitos do curso (intervenção humana, confiança/segurança, planeamento, Skills).
- **Segundo exemplo Python da Lição 02** — Adicionado [02-python-agent-framework-azure-openai.ipynb](./02-explore-agentic-frameworks/code_samples/02-python-agent-framework-azure-openai.ipynb) (consulte «Alterado» — migrado do antigo notebook Semantic Kernel) e incluída uma ligação no README da lição.
- Adicionada a secção **Modelos e fornecedores** a [STUDY_GUIDE.md](./STUDY_GUIDE.md).

### Alterado

- **Chat Completions → Responses API (Python).** Os exemplos que chamavam diretamente o modelo foram migrados de Chat Completions para a Responses API (`client.responses.create(input=..., store=False)`, `resp.output_text`), utilizando o cliente `OpenAI` no ponto de acesso estável do Azure OpenAI `/openai/v1/` (sem `api_version`). Os exemplos afetados incluem:
  - [06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb](./06-building-trustworthy-agents/code_samples/06-system-message-framework.ipynb)
  - [06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb](./06-building-trustworthy-agents/code_samples/06-human-in-the-loop.ipynb)
  - [04-tool-use/README.md](./04-tool-use/README.md) — o percurso completo de chamadas de funções (esquema das ferramentas adaptado ao formato Responses, resultados das ferramentas devolvidos como `function_call_output`, `max_output_tokens`, etc.).
- **GitHub Models → Azure OpenAI.** O GitHub Models foi descontinuado (será retirado em **julho de 2026**) e não suporta a Responses API. Todos os caminhos de código do GitHub Models foram convertidos para Azure OpenAI / Microsoft Foundry nos exemplos Python e .NET:
  - Python: notebooks de fluxos de trabalho da Lição 08 (`01`–`03`), Lição 14 (`14-handoff`, `14-human-loop`, `hotel_booking_workflow_sample.py`).
  - .NET: `01`–`04`, `07`, `08` `*-dotnet-agent-framework.cs` + documentação complementar `.md`, e os notebooks/`.md` dos fluxos de trabalho dotNET da Lição 08 (`01`–`03`) utilizam agora `AzureOpenAIClient(...).GetOpenAIResponseClient(deployment).CreateAIAgent(...)` com `AzureCliCredential`.
- **Semantic Kernel → Microsoft Agent Framework.** O antigo `02-semantic-kernel.ipynb` foi reescrito para utilizar o Microsoft Agent Framework com Azure OpenAI (Responses API) e passou a chamar-se `02-python-agent-framework-azure-openai.ipynb`.
- **Normalização para `FoundryChatClient` + `as_agent`.** O código dos README e notebooks que fazia referência a `AzureAIProjectAgentProvider` foi normalizado segundo o padrão canónico utilizado na Lição 01 e nos exemplos da própria framework: `FoundryChatClient(project_endpoint=..., model=..., credential=AzureCliCredential())` com `provider.as_agent(...)`. Atualizado nos README e notebooks das Lições 02–14 (por exemplo, memória da Lição 13, todos os notebooks da Lição 14, `11-agentic-protocols/code_samples/github-mcp/app.py`).
- **Nomes dos produtos.** Renomeados em todo o conteúdo em inglês:
  - «Azure AI Foundry» / «Azure AI Studio» → **Microsoft Foundry**
  - «Azure AI Agent Service» → **Microsoft Foundry Agent Service**
  - (Sem alterações: «Azure OpenAI», «Azure AI Search», «Azure AI Inference» e nomes de variáveis de ambiente.)
- **Dependências** ([requirements.txt](../../requirements.txt)):
  - Fixadas as versões de `agent-framework>=1.10.0`, `agent-framework-foundry>=1.10.0`, `agent-framework-openai>=1.10.0`.
  - Fixada a versão de `openai>=1.108.1` (mínima para a Responses API).
  - Removido `azure-ai-inference` (era utilizado apenas pelos exemplos do GitHub Models migrados).
- **Configuração do ambiente** ([.env.example](../../.env.example)): removidas as variáveis do GitHub Models (`GITHUB_TOKEN`, `GITHUB_ENDPOINT`, `GITHUB_MODEL_ID`); adicionadas `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_DEPLOYMENT` e `AZURE_OPENAI_API_KEY` opcional; nomenclatura atualizada para Microsoft Foundry.
- **Documentação** — Atualizados [00-course-setup/README.md](./00-course-setup/README.md), [AGENTS.md](./AGENTS.md), [README.md](./README.md) e [STUDY_GUIDE.md](./STUDY_GUIDE.md) com as alterações acima (variáveis de ambiente de configuração, fragmento de verificação, orientações sobre fornecedores, nomenclatura).

### Removido

- Passos de integração com o GitHub Models e variáveis de ambiente removidos da documentação de configuração (substituídos por Azure OpenAI / Microsoft Foundry).

### Segurança / Privacidade (limpeza para partilha pública)

- Limpos os resultados de execução dos notebooks Jupyter que expunham um **ID de subscrição do Azure** real, nomes de grupos de recursos / recursos e um ID de ligação do Bing, além de **caminhos de ficheiros locais e nomes de utilizador** do programador, em:
  - `08-multi-agent/code_samples/workflows-agent-framework/dotNET/04.dotnet-agent-framework-workflow-aifoundry-condition.ipynb`
  - `08-multi-agent/code_samples/workflows-agent-framework/python/04.python-agent-framework-workflow-aifoundry-condition.ipynb`
  - `15-browser-use/15-browser-user.ipynb`
- Confirmado que não restam chaves de API, tokens, IDs de subscrição ou caminhos pessoais no conteúdo em inglês controlado pelo controlo de versões (as referências a `GITHUB_TOKEN` que permanecem são o token do GitHub Actions nos fluxos de trabalho e o PAT do servidor GitHub MCP na configuração da Lição 11 — ambos legítimos e sem relação com o GitHub Models).

### Notas e limitações conhecidas

- **Não executado/compilado.** Estes são exemplos educativos atualizados para garantir a correção da API/nomenclatura; não foram executados com recursos Azure ativos, e os exemplos .NET não foram compilados neste ambiente. Valide-os com a sua própria implementação do Microsoft Foundry / Azure OpenAI.
- **A implementação do modelo tem de suportar a Responses API.** Utilize uma implementação como `gpt-4.1-mini`, `gpt-4.1` ou um modelo `gpt-5.x`. Os modelos mais antigos suportam as funcionalidades essenciais de Responses, mas não todas as funcionalidades.
- **Versão do agent-framework.** Os exemplos destinam-se à versão mais recente do MAF (`>=1.10.0`). A chamada canónica para criar um agente é `client.as_agent(...)`; as APIs foram validadas com a documentação publicada da framework e uma compilação instalada. Se fixar uma versão diferente, confirme a disponibilidade dos métodos (`as_agent` vs `create_agent`).
- **O notebook 04 do fluxo de trabalho da Lição 08** mantém intencionalmente `AzureAIAgentClient` (de `agent-framework-azure-ai`), porque utiliza ferramentas alojadas no Microsoft Foundry Agent Service (fundamentação com Bing, interpretador de código); já se baseia em Responses.
- **Implementação predefinida do .NET.** Dois exemplos de fluxos de trabalho dotNET da Lição 08 tinham anteriormente um modelo específico codificado diretamente; agora utilizam `AZURE_OPENAI_DEPLOYMENT` por predefinição (`gpt-4.1-mini`). Se um exemplo depender de entrada multimodal/visual, defina `AZURE_OPENAI_DEPLOYMENT` para um modelo adequado.
- **O Foundry Local** expõe um ponto de acesso **Chat Completions** compatível com OpenAI e destina-se ao desenvolvimento local; utilize Azure OpenAI / Microsoft Foundry para ter acesso ao conjunto completo de funcionalidades da Responses API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->